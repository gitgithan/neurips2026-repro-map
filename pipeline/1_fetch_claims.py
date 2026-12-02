"""Step 1: read the hackathon's two public claim sources and write ONE table, data/claims.json (one row per paper).

Sources (both public, no token needed, each pinned to one commit so that a re-run gives the same rows):
  official   dataset  Neurips-2026-MLIntern-Repro/papers   parquet, one row per paper (the organisers' text)
  atlas      Space    Neurips-2026-MLIntern-Repro/papers   data/p/*.json, data/x/p/*.json and tasks.json (the papers the hackathon Space lists)

The paper list is the set of papers the hackathon Space shows (every paper in data/p, data/x/p and tasks.json). The official dataset is only
used to add its columns to the papers that are also in it. A paper in the official dataset that the hackathon Space does not list is not
included. Nothing is overwritten: each source keeps its own block, and the top-level fields the rest of the pipeline reads
(claim, metric, ...) are filled by one explicit rule, with the field that decided it recorded in `text_basis`.

Field names differ between the sources. FIELD_MAP below is the single place where they are matched; a label in a Space
`details` list that is in neither FIELD_MAP nor KNOWN_DETAIL_LABELS stops the run, so a renamed field cannot be dropped silently.
Usage: uv run python pipeline/1_fetch_claims.py"""
import json, os, re, tomllib, collections
os.environ.setdefault("PYTHONHASHSEED", "0")
from pathlib import Path
from huggingface_hub import snapshot_download
ROOT = Path(__file__).resolve().parent.parent
OFFICIAL_REPO, OFFICIAL_REV = "Neurips-2026-MLIntern-Repro/papers", "8187c351d8201824c2e606d9fb8e299b4709a98c"
SPACE_REPO, SPACE_REV = "Neurips-2026-MLIntern-Repro/papers", "7f8d16cd29c94c37103bc2b27519541e60d62792"
CLOSED = re.compile(tomllib.loads((ROOT / "signals.toml").read_text())["closed_api"]["pattern"], re.I)

# official column (our name)  <-  where the hackathon Space keeps it. "details:<label>" is an entry of the hackathon Space's [label, value] list.
FIELD_MAP = {"claim": "claim", "claim_source": "source", "caption": "caption", "metric": "details:Metric",
             "comparison": "details:Compared against", "falsification_criterion": "details:The claim is falsified if"}
# Space details labels that have no official column; kept under atlas.details so nothing is lost
EXTRA_DETAIL_LABELS = {"Author code": "author_code", "Compute the authors report": "compute_reported", "The paper reports": "paper_reports",
                       "Counts as reproduced if": "reproduced_if",
                       # the next six appear only in the 3 hand-written papers
                       "Data": "data_note", "Compute": "compute_note", "Full reproduction": "full_reproduction", "Author artifact": "author_artifact",
                       "Code": "code_note", "Scope": "scope_note"}
KNOWN_DETAIL_LABELS = {"Metric", "Compared against", "The claim is falsified if"} | set(EXTRA_DETAIL_LABELS)
# Claim text (claim, claim_source, metric, comparison, falsification_criterion, caption) comes ONLY from the hackathon Space, so that no paper
# carries two versions of its claim. From the official dataset we take just the columns the hackathon Space does not have.
PROVENANCE = {   # where the hackathon Space says each kind of record comes from (Space README + build_tasks.py); shown in the app and README
    "main": "Space data/p: claim, task and review from the claim atlas (AdithyaSK/paper2env-claim-atlas); image from the dataset's site/img or cropped from the arXiv PDF; area and tags from Papers with Code",
    "extra": "Space data/x: claim and task from the claim atlas; no cropped image used; area and tags from Papers with Code",
    "handwritten": "Space tasks.json: written by hand by the hackathon Space authors"}
OFFICIAL_COLS = ["arxiv_id", "title", "authors", "presentation", "track", "difficulty", "background", "method", "image_kind"]

def official_rows():
    import pyarrow.parquet as pq
    d = Path(snapshot_download(OFFICIAL_REPO, repo_type="dataset", revision=OFFICIAL_REV, allow_patterns=["data/*.parquet"]))
    rows, pos = {}, 0
    for f in sorted((d / "data").glob("*.parquet")):
        t = pq.read_table(f, columns=[c for c in OFFICIAL_COLS + ["arxiv_url", "openreview_url", "papers_with_code_url"] if c in pq.read_schema(f).names])
        for r in t.to_pylist():
            r["row"] = pos; pos += 1
            rows[r["arxiv_id"]] = r
    return rows

def space_rows():
    d = Path(snapshot_download(SPACE_REPO, repo_type="space", revision=SPACE_REV, allow_patterns=["data/p/*.json", "data/x/p/*.json", "data/x/picked.json", "data/skipped.json", "tasks.json"]))
    out = {}
    for origin, pat in (("main", "data/p/*.json"), ("extra", "data/x/p/*.json")):
        for f in sorted(d.glob(pat)):
            j = json.loads(f.read_text()); j["_origin"] = origin; assert j["id"] == f.stem; out[j["id"]] = j
    for j in json.loads((d / "tasks.json").read_text()):
        j["_origin"] = "handwritten"; assert j["id"] not in out; out[j["id"]] = j
    picked = json.loads((d / "x/picked.json").read_text()) if (d / "x/picked.json").exists() else json.loads((d / "data/x/picked.json").read_text())
    return out, picked

def details_of(j):
    out = {}
    for label, value in j.get("details") or []:
        if label not in KNOWN_DETAIL_LABELS: raise SystemExit(f"unmapped Space details label {label!r} in {j['id']}: add it to FIELD_MAP or EXTRA_DETAIL_LABELS")
        out[label] = value
    return out

def kind_of(source):
    """table or figure, read from the first of those words in the claim's location ("Section 4.2 Table 3" -> table); None for "Section 5" alone"""
    m = re.search(r"\b(tables?|figures?|fig\.?)\b", source or "", re.I)
    return None if not m else "table" if m.group(1).lower().startswith("table") else "figure"

off = official_rows(); sp, picked = space_rows()
rows = []
for aid in sorted(sp):
    j, o = sp[aid], off.get(aid)
    det = details_of(j)
    ver = re.search(r"v(\d+)$", j.get("arxiv") or "")
    atlas = {"origin": j["_origin"], "arxiv_version": f"v{ver.group(1)}" if ver else None, "review": j.get("review"),
             "area": j.get("area"), "tags": j.get("tags") or [], "has_author_code_flag": j.get("code") if isinstance(j.get("code"), bool) else None,
             "claim": j.get("claim"), "claim_source": j.get("source"), "caption": j.get("caption"), "task": j.get("task"),
             "metric": det.get("Metric"), "comparison": det.get("Compared against"), "falsification_criterion": det.get("The claim is falsified if"),
             "has_figure": bool(j.get("image")), "pdf_page": j.get("page"), "atlas_claim_id": j.get("atlas_claim"),
             "extra": {EXTRA_DETAIL_LABELS[k]: v for k, v in det.items() if k in EXTRA_DETAIL_LABELS}}
    if aid in picked: atlas["picked"] = picked[aid]      # extra papers only: the atlas's own bookkeeping for the chosen claim
    official = None if o is None else {k: o.get(k) for k in OFFICIAL_COLS if k != "arxiv_id"} | {"row": o["row"]}
    authors = (list(o["authors"]) if o is not None and not isinstance(o["authors"], str) else None) or [a.strip() for a in str(j.get("authors") or "").split(", ") if a.strip()]
    # rule for the top-level fields: the hackathon Space's value (it is the list people see); the official dataset adds only its own extra columns
    top, basis = {}, {}
    for f in ("claim", "claim_source", "caption", "metric", "comparison", "falsification_criterion"):
        top[f], basis[f] = atlas.get(f), ("space" if atlas.get(f) else None)
    for f in ("presentation", "track", "difficulty", "background", "method"): top[f] = (official or {}).get(f)
    top["image_kind"] = (official or {}).get("image_kind") or kind_of(top["claim_source"]); basis["image_kind"] = "official" if (official or {}).get("image_kind") else ("derived from claim_source" if top["image_kind"] else None)
    text = " ".join(str(x or "") for x in (j.get("title"), top["background"], top["method"], top["claim"], top["metric"], top["comparison"], atlas["task"]))
    rows.append({"arxiv_id": aid, "title": j["title"] if not o else (o.get("title") or j["title"]), "authors": authors,
                 "provenance": PROVENANCE[j["_origin"]], "sources": (["dataset_parquet"] if o is not None else []) + [f"space_json_{j['_origin']}"],
                 "official": official, "atlas": atlas, **top, "text_basis": basis, "closed_api_hint": bool(CLOSED.search(text)),
                 "openreview_url": (o or {}).get("openreview_url"), "papers_with_code_url": (o or {}).get("papers_with_code_url"),
                 "arxiv_url": f"https://arxiv.org/abs/{aid}", "source_revisions": {"dataset_parquet": OFFICIAL_REV if o is not None else None, "space": SPACE_REV}})
assert len({r["arxiv_id"] for r in rows}) == len(rows)
(ROOT / "data").mkdir(exist_ok=True)
(ROOT / "data/claims.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False))
c = collections.Counter(tuple(r["sources"]) for r in rows)
print(f"wrote data/claims.json: {len(rows)} papers; official dataset @{OFFICIAL_REV[:8]}, Space @{SPACE_REV[:8]}")
for k, v in c.most_common(): print(f"  {v:5d}  {' + '.join(k)}")
print("closed-API hint on", sum(r["closed_api_hint"] for r in rows), "| not in the hackathon Space, left out:", len(set(off) - set(sp)))
