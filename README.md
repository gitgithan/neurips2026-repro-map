# NeurIPS 2026 Reproduction Paper Map

An evidence map of the 2,075 papers listed in the [NeurIPS 2026 ML Intern reproduction hackathon Space](https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/papers), built to answer one question before you commit a week to a paper: **what am I stepping into?**

For each paper it shows what the paper links to, what its repository contains, and what is likely to get in your way — with the file and line behind every finding.

- **Open the map:** https://huggingface.co/spaces/gitgithan/neurips2026-repro-map (works in any browser; no account, no install, nothing is sent anywhere)
- **Or offline:** download `index.html` **and `data.js`** from this repository, keep them in the same folder, and open `index.html`. (The data is in a second file because Hugging Face serves any page file over 10 MB as a download instead of showing it.)
- **Or as data:** the [evidence dataset on the Hugging Face Hub](https://huggingface.co/datasets/gitgithan/neurips2026-repro-map-evidence) (browse it as a table, or `load_dataset("gitgithan/neurips2026-repro-map-evidence")`). The same files are in this repository as `data/papers_evidence.csv` and `data/papers_evidence.json`.

## What this is, and what it is not

- It **reads**; it does not run. Scripts read each paper's PDF and a shallow copy of its GitHub repository. No code from any paper was executed to produce these numbers.
- It **does not rank papers for you**. The page opens with equal weights. You set the weights, type what you are interested in, and star papers you like; the order is recomputed in your browser.
- It **does not predict reproducibility**. Nobody has measured how well these scores predict whether a paper reproduces. Treat a score as a pointer to evidence worth reading, not a verdict. A low score often means "expect setup work", and someone with the hardware or the patience may be exactly the right person for that paper.

## Using the page

The page is laid out as four steps.

| Step | What you do | What happens |
|---|---|---|
| 1 · Your interests | Type words or phrases separated by commas (`healthcare, brain decoding, LoRA`), or a whole sentence (`I want something on tutoring systems that trains on one small GPU`). Suggestions appear as you type | The list re-orders live. A line under the box says, for each word, how many papers match **exactly** and how many are **related by meaning** |
| 2 · Hide papers where… | Tick the things you cannot work around: no repository, a blocker, gated access, a hosted model, a native build, manual downloads, "harder than most", claim in the appendix, posters | Those papers disappear. Each switch shows how many papers it hides. These are yes/no facts, not preferences |
| 3 · Read the evidence | Click a dot or a row | A panel lists every link, every scan finding with its file and line, hardware sentences, and the most similar papers |
| 4 · Shortlist and compare | Press **+** on up to five papers (the hackathon limit), then "Compare side by side" | A table with one column per paper and one row per question you would ask before committing |
| 5 · Ask ML Intern | Press **Ask ML Intern ↗** next to the shortlist | A question is written from your interests exactly as you typed them and your shortlisted papers (your top five if the shortlist is empty), with each paper's claim, repository status and flagged issues, in as much detail as fits in a link. [ML Intern in HuggingChat](https://huggingface.co/chat/?mode=ml-intern) opens in a new tab with the question already typed into its message box, under your own Hugging Face account; read it, edit it if you like, and send. If the message box is ever empty, a note on the map offers **Copy the full question** to paste in by hand. Details: [Ask ML Intern](#ask-ml-intern) |

Also on the page:

- **Similarity lines** are off by default; the button in the header turns them on.
- **Weights for "my score"** (collapsed by default): six sliders. The coloured bar next to each score shows how much each one contributed. There is no built-in ranking; the default is equal weights.
- **☆ Star ("more like this")**: ranks papers with similar text higher. Separate from the shortlist. Up to 12 papers. Your starred papers are listed in the **★ Starred** row above the shortlist, which stays put however the ranking below changes; click a name there to open the paper. Unstar with the ✕ on its name, with the ★ button in its row of the ranking, or in the paper's panel; "Clear stars" removes them all.
- **Suggestions**: "Close to what you asked for", and "Something different" — runnable papers from topics your interests do not touch, for people who want to explore.
- **Map**: scroll to zoom, drag to pan, hover for a title, double-click to reset. Papers matching your interests get a white ring; shortlisted papers a square. Click a legend entry to isolate a group.
- **Resizing**: drag the bar between the map and the right-hand side, or the bar above the table.
- **Sharing**: "Copy link to these settings" stores interests, switches, weights, stars and shortlist in the URL.
- It works on a phone, with the map above the list.

### Where each label comes from, and why it may be missing

The hackathon publishes its papers in two places, both by the same organisation. Throughout this document, **"the hackathon Space"** means the organisers' Space linked above (`Neurips-2026-MLIntern-Repro/papers`), not this project's own map, which is also a Space. This project reads both sources, each pinned to one revision, and never mixes two versions of a claim: **every claim field comes only from the hackathon Space**; the dataset adds only the columns the hackathon Space lacks.

| Source | Format | Papers | Pinned revision |
|---|---|---|---|
| [The hackathon Space](https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/papers) (`data/p/*.json`, `data/x/p/*.json`, `tasks.json`) | JSON, one file per paper | 2,075 (1,747 + 325 + 3) | `7f8d16cd` |
| [The hackathon dataset](https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/papers) (`data/*.parquet`) | parquet, one row per paper | 1,046 (1,000 of them also in the hackathon Space) | `8187c351` |

The map lists exactly the hackathon Space's papers. The 46 papers that are in the dataset but no longer in the hackathon Space are left out.

| Label | Who assigned it | Where this project got it | Why it may be missing |
|---|---|---|---|
| Oral / spotlight / poster, track | The NeurIPS 2026 programme committee | The dataset | Only the 1,000 papers in the dataset have it; the hackathon Space's own files do not. No badge is shown for the other 1,075, and on the "my score" weight they get the middle value (not the lowest) |
| Standard / "harder than most" | The hackathon organisers | The dataset | Same 1,000 papers. (An older version of the organisers' build script also used a verdict `borderline`; it is not a field in the current data) |
| Paper list, claim, where it is in the paper, task | The hackathon Space. Its README says they come from the claim atlas ([AdithyaSK/paper2env-claim-atlas](https://huggingface.co/spaces/AdithyaSK/paper2env-claim-atlas)), one reviewed "central" claim per paper | The hackathon Space | Always present. The table-or-figure label stays empty when the claim location names neither (for example "Section 5"): 99 papers |
| Metric | The hackathon Space (atlas) | The hackathon Space's per-paper `details` | Missing for 20 papers: the 17 that are in both the hackathon Space's extra list and the dataset, and the 3 hand-written ones |
| Compared against, falsified if | The hackathon Space (atlas) | `details` | Present only for the 983 papers that were in the dataset's first batch and in the hackathon Space's main list. The hackathon Space does not give them for the other 1,092 |
| Counts as reproduced if, the paper reports | The hackathon Space (atlas) | `details` | Only for the papers added to the hackathon Space after the first batch (the other 1,089 in the main and extra lists; hand-written ones have "the paper reports" only) |
| Compute the authors report | The hackathon Space (atlas) | `details` | Missing for 104 papers; the hackathon Space does not say why |
| Caption | The hackathon Space | The hackathon Space | Missing for the 325 papers in the extra list, which have no cropped table or figure |
| Atlas review (`continue` / `revise` / `blocked`) | The claim atlas, via the hackathon Space | The hackathon Space's `review` field | Given for 983 papers (272 continue, 502 revise, 209 blocked). The hackathon Space gives none for the other 1,092. The atlas does not define the three words, so this map shows them as a filter and **never scores them**; a `blocked` paper is not hidden and gets no penalty |
| Area and tags | Papers with Code tasks, via the hackathon Space | The hackathon Space | Kept in the data tables only, not used on the page (see below) |
| Topics and areas (shown dashed and italic, prefixed "Auto") | Nobody — computed by this tool. Topics come from clustering the papers' text; areas from a hand-written list of field names in `search_glossary.toml` | This tool | Automatic and rough; a paper can carry several, or none |
| Turnkey, checkable, read time, match, my score | Nobody — heuristics of this tool | Rules are below | Turnkey needs a found repository |

Where the hackathon Space says things come from (its own README and `build_tasks.py`): `data/p` papers take their claim, task and review from the claim atlas and their image from the dataset's `site/img` or from a crop of the arXiv PDF; `data/x` papers are atlas papers whose crop was not used, so they have no image; `tasks.json` papers are written by hand. Each paper's `origin.provenance` field in the JSON records this. The hackathon Space's README also mentions "claim extractions" without describing them; where they come from is not confirmed here.

Nothing comes from the authors' own keywords. The hackathon Space's area and tags come from Papers with Code tasks; they are kept in the data tables but not used on the page, because that site does not permit automated collection.

## What you get for each paper

Every paper has one record in `data/papers_evidence.json`. The page's detail panel shows the same content.

| Section | Fields | Where it comes from |
|---|---|---|
| `labels` | oral / spotlight / poster, track, difficulty (null when the paper is not in the dataset), table-or-figure claim | The dataset; the table-or-figure label is read from the claim's location in the hackathon Space |
| `claim_source` | Where the organisers say the claim is, e.g. "Table 2, page 6" | The organisers' dataset |
| `source_text` | Authors, background and method (dataset only); the claim and its caption, metric, comparison, falsification criterion, task and the other Space details, each only where the source gives it | The hackathon Space (claim text) and the dataset (background, method), unchanged |
| `origin` | Which sources and Space list the paper is in, the atlas review, area and tags, a plain-language provenance sentence, and the revisions copied from | The hackathon Space |
| `links.repo` | The repository judged to be the paper's own, how it was found (PDF or project page), confidence, whether it is alive, the commit that was scanned | PDF link extraction + an HTTP check + a shallow clone |
| `links.github_in_pdf`, `huggingface_in_pdf`, `project_pages`, `anonymous_code` | Every other link of that kind in the PDF, with page numbers, surrounding text, and whether it looks like the authors' own or cited third-party work | PDF link extraction |
| `links.openreview`, `arxiv`, `papers_with_code` | Where to read reviews and reach the authors | The dataset (only for papers in it) |
| `paper` | Page counts, the page the claim is on, whether it is in the appendix, estimated reading time, sentences that mention hardware, whether the text names a hosted model | PDF text |
| `repo_scan` | File counts, dependency files, and three lists — good signs, friction, blockers — each entry with the `file:line: text` that triggered it; plus keyword matches that were judged harmless | Reading the cloned files |
| `scores` | `turnkey`, `checkability`, `readability`, each with its basis | Heuristics below |
| `auto_labels` | `topics` (one to three) and `areas` (zero to three), with a `source` note | Computed by this tool: text clustering, and closeness to the glossary descriptions |
| `map` | 2D position, main topic, 4 most similar papers with their similarity | Text embedding of title + claim |

**When a paper shows "no repo found"** (954 papers), it means no GitHub link was found in the PDF or on its project page. The code may still exist. The detail panel gives you the Hugging Face links and project pages we did see, one-click searches for the title on GitHub and Hugging Face, and the OpenReview page, where authors can be asked directly. Author e-mail addresses are deliberately not collected.

## The two data files

`data/papers_evidence.json` and `data/papers_evidence.csv` describe the same 2,075 papers and cannot disagree.

- **The JSON is the full record**: every link with its page and context, every scan finding with the quoted `file:line`, the map position and neighbours.
- **The CSV is a flat view of the JSON.** Each of its columns is computed from one JSON record by a fixed rule (a value, a count, or a list joined with `;`). The rules are listed in `data/csv_columns.json` as `csv_column → json_path`.
- **This is checked on every build.** After writing both files, the pipeline reads them back and compares every cell of the CSV with the value computed from the JSON; the build fails if any differ.
- **The text columns are the hackathon's, not ours.** Authors, the background and method summaries (dataset only), and the claim, caption, metric, comparison, falsification criterion, task and the other Space `details` (the `source_text` block in the JSON) are copied unchanged from the sources above, at the revisions recorded in `origin.space_revision` and `origin.dataset_revision`. The `origin` block also records which Space list each paper is in, its atlas review, and a plain-language `provenance` sentence. Only the pictures of the claimed tables and figures are not copied; `hackathon_record` links to them (a row of the dataset when the paper is in it, otherwise the paper's page in the hackathon Space). The hackathon's data is the authority: if it is corrected later, these copies are out of date until the pipeline is re-run.

The page (`index.html`) is built from the JSON alone and contains the same text, since a page can only show what it holds.

## Reading the table: every column, every blank

`data/papers_evidence.csv` has one row per paper. This section says what each column means, how it was measured, why it can be empty, and what you can do about it. The JSON file holds the same information in full, with the quoted evidence (see "The two data files").

**A blank or a low number is a statement about what a script could see, not about what exists.** Many gaps can be closed by a person: following a project page, signing in to a gated dataset, or asking the authors.

### From the hackathon's data (blank where the source does not give it)

| Column | Meaning | How to use it |
|---|---|---|
| `arxiv_id`, `title` | The paper | |
| `claim_source` | Where the claim is in the paper, e.g. "Table 2, page 6" (the hackathon Space's wording) | Open that page first |
| `authors` | The paper's authors | Recognise a group whose code you trust; know who to ask |
| `background`, `method` | The organisers' plain-language summary of the problem and of what the paper does | The quickest way to decide whether a paper is in your area before opening the PDF |
| `claim` | The result you are asked to reproduce, in the organisers' words | This, not the abstract, is what your verdict is about |
| `claim_caption` | The caption of the claimed table or figure | Confirms you are looking at the right table |
| `metric` | What is measured and how it is reported (seeds, spread) | Tells you what number to produce and what tolerance is fair |
| `comparison` | What the method is compared against | Tells you which baselines you would have to run as well |
| `falsification_criterion` | What result would count as overturning the claim | Read it before choosing: it often reveals the real cost, such as "after retraining" |
| `presentation` | `oral`, `spotlight` or `poster` | The conference's own selection; it says nothing about how easy the paper is to reproduce |
| `track` | `main`, `evaluations_datasets`, or a journal track | Benchmark and dataset papers often need data access more than GPUs |
| `difficulty` | `standard` or `harder` — the organisers' label for claims that are harder than most to reproduce | Not a reason to avoid a paper if you have the resources; a reason to read its evidence first |
| `claim_kind` | `table` or `figure` | See `checkability` |

### Did we find the code?

| Column | Meaning | Blank / special values | What you can do |
|---|---|---|---|
| `repo_url` | The GitHub repository judged to be the paper's own | **Blank for 954 papers**: no GitHub link was found in the PDF or on a `github.io` project page | The code may still exist. Check `project_page`, `huggingface_links_in_pdf` and `other_github_links_in_pdf` (258 of these papers have a Hugging Face link or project page; 265 link some other GitHub repository). Then search the title on GitHub and Hugging Face, look at the OpenReview page, or ask the authors there |
| `repo_status` | `cloned` (1,089): alive and scanned. `dead` (32): the link in the PDF returns 404. `no_link_found` (954) | Never blank | For `dead`: the repository may have been renamed, moved to an organisation, or made private. Search for the name, or ask the authors |
| `other_github_links_in_pdf` | How many other GitHub repositories the PDF links | 0 = none | Usually baselines and tools the paper depends on. The JSON lists each with its page and surrounding sentence; sometimes the paper's real code is one of them |
| `huggingface_links_in_pdf` | How many Hugging Face links (models, datasets, demos) the PDF contains | 0 = none | Released weights or data often live here even when there is no code repository |
| `project_page` | The paper's project page, if the PDF links one | Blank for 1,655 papers: none linked | Project pages often carry the newest links to code, data and demos |
| `openreview` | The paper's OpenReview page | Blank for 1,085 papers: the 1,075 not in the hackathon dataset (it is the only source of this link), and 10 that are in it but have none | Reviews often discuss reproducibility; signed-in users can post a comment to reach the authors |

### What the repository looks like

All of these are `not scanned` (or blank, for `turnkey`) when there was no live repository to read. That means "unknown", not "bad".

| Column | Meaning and measurement | Blank means | How to decide with it |
|---|---|---|---|
| `turnkey` | 0–10: how runnable the repository looks from its files. Starts at 3, +1 per good sign, −1 or −2 per friction; 0 if there is a blocker. Full rules under "The heuristics" | No repository was scanned (986 papers). On the page these count as 0 in "my score"; use the "Has repo" filter if you do not want them mixed in | 7 or more: the entry point, the environment and the downloads are probably all spelled out. 3–6: expect to write some glue. 0: read `blockers` — one specific thing stands in the way |
| `turnkey_basis` | `repo scan`, `no repo link found`, or `dead` | Never blank | Tells you whether `turnkey` is a measurement or an absence |
| `good_signs` | Which positive signals were found (for example `load_dataset(`, `from_pretrained(`, `Dockerfile`, `eval.py`, `reproduce.sh`, `uv.lock`) | Blank = scanned, none found. `not scanned` = no repository | None found does not mean broken: plenty of working research code has none of these. It means you will be reading the README to find the entry point |
| `friction` | Things that cost time but can be worked through: `google_drive_download`, `baidu_pan_download`, `native_build`, `gated_access`, `partial_release_pending`, `yt-dlp`, `youtube.com`, `ffmpeg` | Blank = scanned, none found | `gated_access`: you can usually get in by signing in and accepting terms, or by filling in a form — do it on day one, approval can take days. `google_drive_download` / `baidu_pan_download`: budget time for manual downloads. `native_build`: check your CUDA and compiler versions against the repository's first. `partial_release_pending`: read the README to see which part is missing — it may not be the part your claim needs. Video tooling: check the videos still exist |
| `licence` | Licence detected from a top-level `LICENSE` file (`MIT`, `Apache-2.0`, `GPL`, `CC BY-NC`, …). `none found` = scanned, no licence file | No licence means you cannot assume you may redistribute a modified copy — relevant if you plan to publish a derived tool, model or dataset. Ask the authors |
| `has_tests`, `demo_code`, `environment_code` | Whether the repository has a tests folder, imports Gradio or Streamlit, or imports a Gym-style environment library | Not scored. They are building blocks: an existing demo shortens the way to an app or an explainer; environment code shortens the way to an RL environment |
| `repo_last_commit` | Date of the commit that was read | An old date on a 2026 paper can mean the code predates the final paper |
| `blockers` | The reason `turnkey` is 0: `no_code_files` (the repository is a placeholder), `code_not_released` (the README says the code is coming), `closed_api_target` (the method under test is a hosted closed model) | Blank = scanned, no blocker | `no_code_files` / `code_not_released`: check the repository again — it was read at one commit and may have been filled in since — or ask the authors for a timeline. `closed_api_target`: reproducible only with paid API access to the same model version, which may have changed |

### How hard is the claim to check and to read?

| Column | Meaning and measurement | How to decide with it |
|---|---|---|
| `checkability` | 0–10: how cleanly you can tell whether your result matches. Starts at 4; +2 if the claim is a table; +2 if the metric reports a spread or a number of runs; +1 if the claim sentence states numbers; −2 if it aggregates over five or more benchmarks; an appendix claim is not penalised. Never blank | High: you will get a clear yes or no. Low: decide beforehand what "matched" will mean — which benchmarks you will run, and what tolerance you accept |
| `checkability_why` | The adjustments that were applied, in words | Blank = none applied (score 4) |
| `readability` | 0–10. Starts at 10 and falls with reading time (5 minutes costs nothing, 45 minutes costs 6 points); −0.75 for two or more theorems in the main body, −1.5 for five or more; +0.5 or +1 when a long appendix documents hyperparameters or prompts. Never blank | A rough guide to how long it takes before you can start running anything. Low is not bad: theory-heavy papers score low and may still have trivial experiments |
| `read_mins` | Estimated minutes to read the abstract, method and experimental setup: words ÷ 200 per minute, up to +50% for equation-dense papers, clamped to 5–45. For 40 papers whose sections could not be detected it is estimated from the main-body length | Use it to budget your first sitting with a paper |
| `pages` | Total PDF pages, appendix included | |
| `code_statements` | Which kinds of statement about code the paper makes: `in_supplementary_material`, `promised_for_later`, `on_request`, `on_openreview`. Blank = none found. The quoted sentences are in the JSON | See "Blockers, and ways round them". Most useful for papers with no repository |
| `claim_location_check` | Whether the table or figure label named by the hackathon Space was found on the stated page of the arXiv PDF (see "Where the claimed table or figure is in the paper") | If it is not "found on the stated page", open `official_claim_record` and go by the picture there |
| `hackathon_record` | Link to this paper's row in the hackathon dataset, with the picture of the claim, or to its page in the hackathon Space when it is not in the dataset | The authority for what you must reproduce |
| `claim_page`, `claim_in_appendix` | Where the claimed table or figure is (221 claims are in an appendix) | Shown as a fact only. It does not change any score |
| `names_hosted_model` | `True` (218 papers) if the claim text names a hosted model such as GPT, Claude or Gemini | Check whether it is the method under test (you will need API access), only a judge (you may be able to substitute an open model, at the cost of comparability), or just a baseline you can skip |
| `hardware_mentions` | How many sentences in the PDF mention GPUs or GPU-hours (0 for 633 papers) | 0 means the paper does not say, not that it is cheap. The sentences are quoted in the JSON and on the page; read them — they may describe a baseline rather than the method |
| `reference_count` | Approximate number of references: the highest `[n]` in a numbered list, otherwise the number of reference lines ending in a year. Blank when the reference list was not found | A weak signal. A long list often means a benchmark or survey-style paper with many baselines to understand; it says nothing about whether the code runs |
| `auto_topics`, `auto_areas` | Automatic labels, several per paper possible. Topics come from clustering all papers; areas are glossary terms whose description is unusually close to the paper. `auto_areas` is blank when nothing was close enough | Rough. Use them to browse, and the interest box to search |

## How it was built

Four steps, plain Python, no API keys and no language-model calls.

1. **`pipeline/1_fetch_claims.py`** downloads the hackathon Space's JSON files and the dataset's parquet (each pinned to one revision) and writes one table, `data/claims.json`. `FIELD_MAP` in that file is the single place where the two sources' field names are matched (`source` ↔ `claim_source`, `details` labels ↔ metric / comparison / falsification criterion); a Space label it does not know stops the run instead of being dropped.
2. **`pipeline/2_scan_pdfs_and_repos.py`** runs in stages:
   - `download`: fetch each arXiv PDF from `export.arxiv.org`, the host arXiv asks automated users to use (its [bulk data guide](https://info.arxiv.org/help/bulk_data.html) suggests at most bursts of 4 requests per second with a 1 second sleep per burst). By default this project starts at most two requests per second, with up to six in flight at once (`--workers`, `--min-gap`), and backs off on HTTP 429/5xx. Use `--workers 1 --min-gap 1.0` for the old one-at-a-time behaviour.
   - `parse`: extract page structure, section word counts, and every link with its page and surrounding text.
   - `pages`: for papers with a project page but no GitHub link, read the project page for a repository link by the same owner.
   - `head`: check each repository link is alive.
   - `clone`: shallow partial clone — latest commit only, files over 2 MB skipped.
   - `scan`: match the patterns in `signals.toml` against the cloned files. Read-only.
   - `merge`: one row per paper.
3. **`pipeline/3_build_evidence.py`** assembles the evidence records, computes the three scores, embeds title + claim, lays out the map, assigns automatic topics and areas, and builds the search vocabulary.
4. **`pipeline/4_build_map.py`** writes `index.html` (the page, about 4.5 MB) and `data.js` (the paper data and search vocabulary, about 11 MB; the page loads it).

Coverage of this snapshot (2,075 papers): all 2,075 PDFs were downloaded and parsed; 981 papers state a page number in the claim's location text ("Table 2, page 6"), which is the only source of `claim_page` — it is not searched for in the PDF, so the other papers have it blank; a code link was found for 1,121 papers, 1,089 of those repositories were cloned and scanned, and 32 links were dead (GitHub returned 404 — they are marked `dead` in the data); 80 papers have at least one blocker found in their code (see "blockers" below).

## The heuristics

All patterns and weights are in [`signals.toml`](signals.toml).

### Choosing the paper's own repository

A PDF usually links several GitHub repositories, most of them baselines and tools. Each link is scored on where it appears (first page, abstract or a "code is available at" sentence score high; the reference list scores low), whether the repository name resembles the paper's title, and whether the owner is a well-known infrastructure organisation. The top link is used only above a threshold and is reported with a confidence. All the others stay visible under "Other GitHub links in the PDF".

*When it is wrong:* a paper that releases code under an unrelated repository name, or links it only from a project page that is not on `github.io`, shows as "no repo found".

### Turnkey (0–10): how runnable the repository looks

Starts at **3**.

| Signal | Effect | Why |
|---|---|---|
| `load_dataset(`, `from_pretrained(`, a `huggingface.co/` link in code or docs | +1 each | Data and weights download themselves |
| `uv.lock`, a Dockerfile, an eval script, a `reproduce.sh`-style script | +1 each | The environment or the entry point is pinned down |
| Google Drive download | −1 | Manual or rate-limited downloads |
| Baidu Pan download | −1 to −2 | Hard to use outside China; −1 if a Drive alternative exists |
| C++/CUDA extension to build | −1 to −2 | Compiler and CUDA version friction; −1 if only in a nested folder |
| "request access" / form / agreement in top-level docs | −2 | A person has to approve you |
| Video scraping tools (`yt-dlp`, YouTube links, `ffmpeg`) | −1 each | Data may have disappeared |
| No dependency file; README under 500 characters; closed-API key referenced | −1 each | |

The score is set to **0** in only three cases: the repository has no code files; its main README says the code is not released yet; or the method under test is itself a hosted closed model.

### How a keyword becomes a blocker (and mostly does not)

A keyword match on its own is weak evidence, and the scan is built around that:

- **"Coming soon" rarely means the code is missing.** In this corpus the phrase matched in 63 repositories. In 11 of them the main README says the code itself is not released, and the rule's requirement of almost no code was met. In the rest it refers to something else: a future feature of a bundled library, a paper link, a citation, one optional checkpoint. So the rule fires only when the phrase sits next to "code" or "implementation" in the top-level README *and* the repository has almost no code. A pending partial release (weights, training code) costs 1 point instead.
- **Nested folders are usually someone else's code.** Repositories often bundle whole copies of other projects, and their documentation matches everything. Access requirements and build steps count fully only at the top level.
- **"TODO:" in documentation says nothing about runnability** and is ignored.
- **A download link is friction, not a wall.** A Google Drive link costs a point; it does not zero the score.

The blockers that can be set (a blocker sets turnkey to 0; each is recorded with the text that triggered it):

| Blocker | Fires when | Why it blocks |
|---|---|---|
| `no_code_files` | the repository has no code files | nothing to run |
| `code_not_released` | the top-level README says the code is not released *and* the repository has under 10 Python files | nothing to run yet |
| `closed_api_target` | the method under test is a hosted closed model (not a judge or an optional model) | paid access to that exact model is needed |
| `needs_kvm_or_qemu` | the repository's own top-level README mentions `/dev/kvm` or `qemu` | the code boots its own emulated machine, which needs hardware virtualisation that hosted GPU jobs usually do not give you. It is **not** a statement that a paper needs a machine to run on. Only the top-level README is read, and other emulators (VirtualBox, VMware, Android emulators) are not detected, so this undercounts |

Every match that was judged harmless is still listed in the record under `ignored_matches`, so you can disagree.

### Checkable (0–10): can you tell whether you matched the claim?

Starts at 4. +2 if the claim is a table (exact numbers rather than a curve to read off). +2 if the metric text reports a spread or a number of runs (you know the tolerance). +1 if the claim sentence states numbers. −2 if the claim aggregates over five or more benchmarks. A claim in the appendix is shown as a fact and is not penalised. The reasons are stored in `checkability_why`.

### Reading time and readability

Reading time = words in the abstract, method and experimental-setup sections ÷ 200 words per minute, increased by up to 50% for equation-dense papers, clamped to 5–45 minutes. When sections cannot be detected, the main-body word count is scaled by the corpus-median ratio, and `read_basis` says so. Readability (0–10) falls with reading time and with theorem count, and rises slightly when a long appendix documents hyperparameters or prompts.

### Hardware mentions

There is no compute score. Sentences from the PDF that mention GPUs, GPU-hours or specific accelerators are shown verbatim, because a keyword-based "how expensive is this" number was not reliable enough to publish, and because what counts as expensive depends on what you have.

### Interest match

Each word or phrase you type is matched in two ways.

- **Exact**: the word appears at the start of a word in the title (100%) or in the claim, method or background text (70%); several hits add a little.
- **Related by meaning** (up to 60%): the paper's text is unusually close to your word in the embedding space — more than 2.5 standard deviations above the average paper for that word. This runs without any model in your browser: a vector for each of about 6,500 search terms was computed when the page was built. Phrases that are not in that vocabulary are composed from their words.

**Sentences.** An entry of four or more words is treated as a sentence, not one phrase. Filler words (`I`, `want`, `something`, `that`…) are dropped, known two-word phrases are kept together, and any remaining word that appears in more than 30 papers (`small`, `systems`, `weights`) is ignored because it says little about what you want — unless it is a glossary term. The status line under the box shows exactly which words were used. The word or known phrase straight after `not`, `no`, `without` or `except` is left out (`brain decoding but not vision` searches for brain decoding only). No language model reads the sentence, so anything subtler — a condition such as `on one GPU`, or "something like X but cheaper" — is not understood: use the hide-switches and weights for hard limits, and the Ask ML Intern button, which passes your sentence on word for word.

Field names and jargon that papers rarely use literally (`edtech`, `healthcare`, `bci`, `rag`…) are listed in [`search_glossary.toml`](search_glossary.toml) with a plain-language description, and are searched by that description. Add your own terms there.

*When it is wrong:* "related" is approximate. If the collection has few papers on a subject, the nearest ones may be only loosely connected; their percentages will be low. The status line always tells you how many matches were exact.

With "list matching papers first" ticked, exact matches come first, then related ones (closest first), then everything else; within a group the order is your score.

### "My score"

The weighted average of the six components you gave weight to, scaled to 0–100. Papers with no scanned repository count as 0 on turnkey. The coloured bar shows each component's share.

### Similarity

The "sim" numbers, the lines on the map and "more like this" all use the cosine similarity between text embeddings of two papers (title + claim). In this collection two random papers score about 0.68, and a paper's four nearest neighbours typically 0.80–0.90. High similarity means similar wording and subject. It does not mean shared code, data or authors. In the compare view, a shortlist whose papers are all very similar (above 0.85) covers one area several times.

### Suggestions

"Close to what you asked for" lists the best matches not yet on your shortlist. "Something different" takes topics that none of your top matches belong to and offers, from each, the highest-scoring paper (ignoring the interest weight) that has a scanned repository with no blocker.

### Ask ML Intern

The button opens ML Intern, Hugging Face's research agent, which now lives inside HuggingChat: https://huggingface.co/chat/?mode=ml-intern . The map does not run ML Intern and has no account or key of its own; you use ML Intern under your own Hugging Face account, on whatever terms it offers you. If you are signed out, you are asked to sign in first.

Nothing leaves the page until you press the button. When you do, the question travels inside the link that opens, and ML Intern shows it in its message box, ready for you to edit or send. A link can only carry so much: a long one fails with "414 URI Too Long" when a signed-out visitor is sent through the sign-in page. So the question is kept under about 2,000 link characters, in two ways:

- **It shrinks to fit.** With one or two papers it carries every detail below; with five it carries one compact line per paper.
- **It points to the rest.** Every question ends with the address of the [evidence dataset](https://huggingface.co/datasets/gitgithan/neurips2026-repro-map-evidence), where the full scan record for each paper is stored by `arxiv_id`, so ML Intern can look up what did not fit. Whether it does so is up to ML Intern.

**If the message box is empty.** The link is the only thing that carries the question across, and it depends on HuggingChat continuing to read it. So after you press the button, a note appears on the map, under the shortlist, with **Copy the full question** and **Show the question**. These give the full-detail version for all your papers, since the clipboard has no length limit; paste it into ML Intern, or into any other assistant.

What goes into the question:

| What you did on the map | What the question contains |
|---|---|
| Typed in the interests box | Your text, word for word (`My interests: …`). Left out if the box is empty |
| Ticked hide-switches | Not written into the question. They are applied on the map: with an empty shortlist, the five papers sent have already passed them |
| Shortlisted papers with **+** | Exactly those papers, up to five |
| Shortlisted nothing | The five highest papers by your score that pass your hide-switches and filters. This is the score order, even if you re-sorted the table by another column |
| Moved weights, chose a preset, starred papers | Not written into the question, but they decide which five papers are highest |

For each paper, at full detail: the title and arXiv link; the claim to verify and where it is in the paper (first 260 characters); the organisers' falsification criterion (first 200 characters); the repository link with its turnkey score, or "no repository found"; and up to four flagged issues. In the compact form: the title, arXiv id, where the claim is in the paper, the repository status and one or two flagged issues. The question ends by asking which paper to reproduce first and why, the first three steps, what is most likely to block you, and what reduced-scale version of the claim would still be a fair test.

Not included: the weight values, the map view, the compare table, and each paper's metric, comparison baseline, hardware sentences and reading time. Add those by hand if they matter to your question.

*When it is wrong:* the notes in the question are this map's scan results, with the same limits as the rest of the page. ML Intern's answer is its own; check it against the paper and the repository.

### Blockers, and ways round them

Each paper's panel starts with "What stands in your way, and a way round it". These are the things it can list, how each is detected, and how many papers it affects in this snapshot.

| What stands in the way | How it is detected | Papers | A way round it |
|---|---|---|---|
| No code repository found | No GitHub link in the PDF or on its `github.io` project page | 954 | Look for a supplementary file on the paper's OpenReview page; search the title on GitHub and Hugging Face; check the paper's other links; ask the authors |
| Code is in the supplementary material | The paper says so in a sentence (quoted on the page), and no repository was found | 28 | Download the supplementary file from OpenReview; a free OpenReview account may be needed |
| Code was promised for later | The paper says "will be released" or "upon acceptance", and no repository was found | 63 | It may be out now: search by title, check the project page, ask the authors |
| Something is available only on request | The paper says "upon request" about code, data or weights | 6 | Write to the authors early |
| Repository link is dead | The link returns 404 | 32 | It may have been renamed or moved; search for it, or ask |
| Repository has no code, or the README says code is coming | No code files; or "code coming soon" in the main README | 62 + 18 | Check it again — it was read at one commit — or ask for a timeline |
| The method under test is a hosted closed model | Closed-API keys in code, no local model code, and the paper names a hosted model | 16 | Paid API access to the same model version |
| Gated data or weights | "request access", a form or an agreement in top-level docs | 22 | Sign in and accept the terms, or apply, on day one |
| Manual downloads | Google Drive or Baidu Pan links | 122 (9 of them with Baidu Pan) | Budget time; Baidu Pan needs an account |
| Native build | C++/CUDA extension in the repository | 53 | Match CUDA and compiler versions first, or use a container |
| A hosted model is named in the text | GPT, Claude, Gemini… in the claim, method or metric text; not shown when the hosted model is the method under test (the 16 above) | 202 | Work out whether it is the method, a judge or a baseline |
| Part of the release is still pending | A "partial release" notice next to code, weights or data in the main README | 13 | Read the README to see which part is pending |
| Data comes from video sites | `yt-dlp`, YouTube links or similar in the repository | 55 | Check the videos still exist before committing |
| The paper points to OpenReview for code | The paper says the code is on OpenReview, and no repository was cloned | 1 | Look on the OpenReview page |
| The claimed table or figure was not on the stated page | See "Location check" below | 25 | The arXiv version may differ from the organisers' |
| Claim is in the appendix (a fact, not listed in the panel's "in your way" section) | Stated page is past the start of the appendix | 221 | No score is lowered for it |

**About OpenReview.** OpenReview does not allow automated checks, so this tool cannot tell which papers have a supplementary file there, or whether downloading it needs a login. The only signal is what the paper itself says. For any paper with no repository, treat the OpenReview page as the first place to look, and expect that you may have to sign in.

### How the claim is kept faithful to the hackathon's text

The claim, its source ("Table 2, page 6"), the metric, the comparison and the falsification criterion are **copied, not rewritten**, and only from the hackathon Space, so a paper never carries two versions of its claim. (258 of the 1,000 papers that are in both sources have different claim text in the dataset and in the hackathon Space; the map follows the hackathon Space, which is what the hackathon shows today.) If the hackathon updates the hackathon Space, this snapshot is behind until step 1 is re-run with the new revision.

Every paper carries two links:

- **hackathon record** — that paper's row in the hackathon dataset (with the organisers' picture of the claimed table or figure) when the paper is in it; otherwise its page in the hackathon Space. This is the authority; if anything here disagrees with it, it is right.
- **claim it** — the hackathon's claim page, where you register that you are taking a paper. That page has no per-paper address, so the link copies the arXiv id for you to paste into its search. It needs a hackathon login.

### Where the claimed table or figure is in the paper

This tool does **not** locate the table or figure itself. The hackathon's Space states it ("Table 2, page 6") and the page number is read from that text. Two things are then derived:

- **In the appendix?** The stated page is compared with the page where the appendix starts in the arXiv PDF.
- **Location check.** The stated page of the arXiv PDF is searched for the stated label ("Table 2"). The result is in `claim_location_check`:

| Result | Papers | What it means for you |
|---|---|---|
| found on the stated page | 975 | The arXiv PDF agrees with the hackathon Space's claim location |
| found one page away | 18 | Usually a different arXiv version or a float that moved; look at the neighbouring page |
| found on a different page | 7 | The arXiv PDF differs more from the version the organisers used; go by the picture in the hackathon record |
| not checked | 1,075 | The source names no table or figure number, or no page, so there is nothing to look up |

The PDFs are the current arXiv versions, which may not be the version the organisers read. When the check does not say "found on the stated page", trust the picture in the official record over the page number.

### Where the topics and areas come from

The claim list has no subject categories, so the two kinds of category on the page are **made by this tool**. They are not NeurIPS subject areas, not author keywords, not Papers with Code categories and not Hugging Face tags.

| Category | Source | How a paper gets it | How many per paper |
|---|---|---|---|
| **Topic** (for example "quantization / decoding / accuracy") | Computed from the papers themselves. Nobody wrote the list | Title + claim of every paper is embedded with `BAAI/bge-small-en-v1.5`, and the embeddings are grouped into 14 clusters with k-means. Each cluster is named by its three most distinctive words (TF-IDF), which is why the names read like word lists. Words that appear in nearly every claim ("reaches", "versus", "best", "outperforms", "baseline"…) are left out of the names; the list is `CLAIM_WORDS` in `pipeline/3_build_evidence.py`, and it changes names only, not which paper is in which cluster | One main topic, plus a second or third when the paper sits almost as close to that cluster's centre (within 0.02 cosine similarity). more than one for many papers (see `auto_topics`) |
| **Area** (for example "healthcare", "robotics", "bci") | A hand-written list of 76 field names in [`search_glossary.toml`](search_glossary.toml), each with a one-line plain-language description. The list was written for this project and can be edited | The paper's text (title + claim + method summary) is compared with each description; an area is attached when the paper is unusually close to it (2.5 standard deviations above the average paper for that area) | Zero to three. 571 papers have none, because nothing in the list was close enough; 208 have two or three |

Both are rough. These are all choices, and different choices give different categories: the number of topics (14) is set in `signals.toml`, the list of areas in `search_glossary.toml`, and the two closeness thresholds in `pipeline/3_build_evidence.py`. On the page they are drawn with a dashed outline and the prefix "Auto" so they cannot be mistaken for official labels.

### The map

Each paper's position comes from the same title + claim embedding, projected to 2D with UMAP. Position reflects text similarity only. Two papers being close does not mean they share code, data or authors.

## Known limits

- The hackathon Space gives some fields for only part of the papers (see "Where each label comes from"). A paper that lacks falsification text or a presentation label is not worse; the source simply does not say.
- The scan sees the default branch at one commit, without files over 2 MB. A repository may have changed since.
- A README can promise more than the code delivers. A high turnkey score means the right files and calls are present, not that they work.
- Papers without a found repository have no turnkey value at all. On the page they count as 0 in "my score"; use the "Has repo" filter to keep the two groups apart.
- Hardware sentences are picked by keyword and can refer to a baseline rather than the paper's own method.
- The rules were tuned by reading matches in this corpus. They will misjudge repositories that are unusual in ways this corpus is not.

## Changing the heuristics

Edit `signals.toml` — every pattern and weight is there — or `search_glossary.toml` for search terms, then re-run from the `scan` stage (for a glossary change, only the last two commands):

```bash
uv run python pipeline/2_scan_pdfs_and_repos.py scan --force
uv run python pipeline/2_scan_pdfs_and_repos.py merge
uv run --group embed python pipeline/3_build_evidence.py --no-embed
uv run python pipeline/4_build_map.py
```

To change only how the page scores or displays, edit `pipeline/4_build_map.py` and run the last command. To change the weights for yourself, you do not need any of this: use the sliders.

## Running the pipeline yourself

**You do not need to do this to use the map** (the 2,075-paper snapshot was scanned in a GitHub Codespace, so no special hardware is needed; the PDF download is the slow part) — the hosted page, and `index.html` with `data.js` already contain everything. Run it if you want to change the heuristics, add search terms, or check the work.

### Set up

You need [uv](https://docs.astral.sh/uv/) and git. No GPU, no API keys, no accounts.

```bash
git clone https://github.com/gitgithan/neurips2026-repro-map
cd neurips2026-repro-map
uv sync --group embed      # creates .venv from uv.lock (Python 3.11+); the "embed" group adds the text-embedding libraries
```

`uv run …` uses that environment automatically; there is nothing to activate.

### The cheap path: change something and rebuild the page (about 20 seconds)

The repository ships everything the page builder needs, so this works straight after cloning:

```bash
uv run python pipeline/4_build_map.py        # rebuilds index.html and data.js from data/ (about 1 second)
```

Changing `search_glossary.toml`, the checkability weights or anything else in step 3 needs step 2's intermediate files (`data/audit/`), which are not shipped because they are large. For that, run the full path once.

### The full path: rebuild everything

> **Size and time warning.** A full rebuild for 2,075 papers downloads about **8.6 GB of PDFs** and **6 GB of repository clones**, and the Python environment with the embedding libraries (PyTorch plus the CUDA libraries it pulls in) is about **6 GB** — roughly **21 GB** on disk in the run we measured, which filled a 32 GB GitHub Codespace once the environment was added, so delete `data/pdfs/` and `data/repos/` as soon as `merge` has run. On a 2-core Codespace we expect about **1.5–2 hours** from an empty `data/pdfs/`. This is an estimate, not a timed run: the download share (about 65–100 minutes) comes from a throughput measured on part of the papers (see the download row below), and the other stages were not re-timed for 2,075 papers. Installing the embedding environment took 16 minutes. Use `--only <arxiv_id>,<arxiv_id>` on the step-2 stages to try a handful of papers first.

```bash
uv run python pipeline/1_fetch_claims.py
for stage in download parse pages head clone scan merge; do
  uv run python pipeline/2_scan_pdfs_and_repos.py $stage
done
uv run --group embed python pipeline/3_build_evidence.py
uv run python pipeline/4_build_map.py        # writes index.html and data.js
```

The times below were measured on an earlier run of **1,046 papers** on a 6-core cloud machine with a fast connection. Only the paper and repository counts have been updated for the 2,075-paper snapshot; the times have **not** been re-measured (the later run was not timed per stage), so expect roughly double for the parse, scan and clone stages, and treat them as scaled estimates:

| Step | Stage | What it does | Time |
|---|---|---|---|
| 1 | | Download the claim list | about 5 s |
| 2 | `download` | Fetch the PDFs from `export.arxiv.org`, at most two request starts per second, six in flight | **estimate: about 45–100 min for 2,075 papers, and it varies.** *Measured, one worker:* one run pulled 362 PDFs at 20.0 a minute from `export.arxiv.org` (916 PDFs at 19.1 a minute from `arxiv.org` earlier). *Measured, one laptop connection, only the worker count varied, 2 request starts a second at most (about 95 PDFs each, every response from arXiv's cache):* 1 worker 0.24 PDFs a second, 4 workers 0.75, 6 workers 0.85, 8 workers 0.99. *Estimated:* 2,075 ÷ 0.85 per second ≈ 41 minutes with 6 workers on that connection; 2,075 ÷ 20 per minute ≈ 100 minutes at the old speed. *Caveats:* arXiv answers from a cache, so the rate depends on cache state, time of day and network, and no cold (uncached) paper has been tested with several workers. The two-per-second target was not reached on that connection. See [docs/download_speed.md](docs/download_speed.md) |
| 2 | `parse` | Read 2,075 PDFs | about 1 min |
| 2 | `pages` | Read project pages for repository links | about 2 min |
| 2 | `head` | Check repository links are alive | about 2 min |
| 2 | `clone` | Shallow-clone 1,089 repositories | about 2 min |
| 2 | `scan` | Match the patterns against the cloned files | about 2 min |
| 2 | `merge` | One row per paper | 1 s |
| 3 | | Embed papers and search terms on the CPU, lay out the map | about 2 min (15 s with `--no-embed` once embeddings exist) |
| 4 | | Write `index.html` and `data.js` | 1 s |

Every stage is resumable: re-running it skips what is already done, and `--force` redoes it. After editing `signals.toml` you only need `scan --force`, `merge`, step 3 with `--no-embed`, and step 4 — about 3 minutes. PDFs and cloned repositories are not redistributed here; the scripts fetch them.

## Contributing

Corrections and improvements are welcome, especially:

- a paper whose repository was missed or chosen wrongly (open an issue with the arXiv id and the right link);
- a rule in `signals.toml` that misjudges a repository, with the example that shows it;
- fixes to the page.

This is a spare-time project reviewed on a best-effort basis, so small, focused changes with a concrete example are the ones most likely to be merged. Large automated rewrites are unlikely to be reviewed. If you want to take it in a different direction, fork it: it is MIT-licensed so that you do not need permission, and `signals.toml` plus the sliders are designed for exactly that.

## Sources and licence

**What this project publishes**

| What | Where | Licence |
|---|---|---|
| The interactive map | https://huggingface.co/spaces/gitgithan/neurips2026-repro-map | MIT |
| The evidence data (CSV + JSON, one row per paper) | https://huggingface.co/datasets/gitgithan/neurips2026-repro-map-evidence | MIT for the columns this project adds; text columns copied from the hackathon remain under the hackathon's terms |
| Code, rules and this documentation | https://github.com/gitgithan/neurips2026-repro-map | MIT |

The three are published together from one build, so they always describe the same snapshot.

**What it is built from**

| Source | What is taken from it | How |
|---|---|---|
| The hackathon Space, https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/papers (revision `7f8d16cd29c94c37103bc2b27519541e60d62792`) | The list of 2,075 papers, the claims, where they are, metric, comparison, falsification criterion, task, atlas review | Copied unchanged into the `source_text` / `origin` fields; every row links back to its record |
| The hackathon dataset, https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/papers (revision `8187c351d8201824c2e606d9fb8e299b4709a98c`) | Presentation, track, difficulty, background, method, authors and OpenReview links for the 1,000 papers it shares with the hackathon Space | Copied unchanged |
| The claim atlas, https://huggingface.co/spaces/AdithyaSK/paper2env-claim-atlas | Where the hackathon Space says its claims and review status come from | Not read directly; reached through the hackathon Space |
| arXiv, https://arxiv.org/abs/<id> | Each paper's PDF | Read by script for links, page structure, hardware sentences and statements about code. PDFs are not redistributed |
| The authors' public GitHub repositories | File lists and text files of each repository at one commit (recorded per paper) | Read by script, never executed. Repositories are not redistributed; only short quoted lines are kept as evidence |
| `BAAI/bge-small-en-v1.5` (text-embedding model) | Nothing from the papers; it is the tool that turns text into vectors | Used for the map layout, topics, areas and search by meaning |

Nothing comes from Papers with Code or OpenReview beyond the links to each paper's page there.
