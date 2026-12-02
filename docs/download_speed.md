# Lesson: the "right" arXiv host was not faster, and download timings depend on arXiv's cache

**Setting.** Step 2 downloads about 1,290 arXiv PDFs from a GitHub Codespace (2 cores, 8 GB). The script waited 3 seconds between requests, so the download was the slowest stage of the whole rebuild.

**What I changed.** arXiv's [bulk data guide](https://info.arxiv.org/help/bulk_data.html) asks people who harvest programmatically to use `export.arxiv.org` (not the main site) and suggests at most bursts of 4 requests per second with a 1-second sleep per burst. I had been using `arxiv.org/pdf/…` with a 3-second wait. I switched to `export.arxiv.org/pdf/…` with a 1-second wait and expected roughly a 3× speed-up.

**How much the guide allows.** Bursts of 4 requests in one second followed by a 1-second break make 4 requests per 2 seconds, so a sustained **2 requests per second at most**. One request per second, our default, is half of that.

## Read this first: what the numbers can and cannot tell you

- arXiv serves PDFs through a cache (responses carry an `Age` header when they come from it). Two things show the cache is **shared and often already warm**: in one test I fetched 320 PDFs nobody on our side had requested, and every one came from the cache; in another I fetched 39 random 2026 papers outside this project's list, and all 39 did too. They were warmed by someone else, or the cache is filled in advance. I cannot tell which.
- In the real download runs below I **did not record `Age`**, so I do not know how many of those PDFs were cold. Every timing here is therefore an uncontrolled observation of one run on one day, not a benchmark. Time of day, other visitors and the network between the machine and arXiv all change it.
- The numbers are still consistent with mostly-cached responses. With one worker, the rate is about 60 ÷ (response time + wait). A median gap of 2.2 s with a 1 s wait means a typical response took about 1.2 s, which is what a cached PDF takes, while the 10–20 s gaps are probably the cold or slow ones.
- Re-running on papers already fetched will mostly hit the cache, so the same test cannot be repeated cleanly.

## What was measured (one run, cache state unknown)

Rate = PDFs written per minute, from the file modification times of the PDFs the scan wrote (the same method for both hosts, same machine, same list of papers, run one after the other).

| | main site, 3 s wait | `export.arxiv.org`, 1 s wait |
|---|---|---|
| PDFs measured | 916 | 362 (whole run, 18:35:37 to 18:53:42) |
| **Throughput** | **19.1 / min** | **20.0 / min** (15.3 in the first 6 minutes) |
| Median gap between PDFs | 3.0 s | 2.2 s |
| 90th percentile gap | 4.2 s | 10.6 s |
| Longest gap | 14.6 s | 20.0 s |
| Mean gap | 3.2 s | 4.1 s |

**Result for this run: no meaningful speed-up (1.05× over the whole run; the first 6 minutes had suggested 0.8×, a reminder not to trust a short sample).** Typical PDFs did arrive faster (median gap 2.2 s against 3.0 s), but `export.arxiv.org` has a long tail of slow responses (10–20 s), and the tail kept the total close to the main site's. The wait between requests was never the limit once it was below the time a response takes.

## Second test: contiguous blocks, 1 vs 4 workers (cached responses only)

`--workers N` lets N requests wait for their responses at once, while request *starts* stay spaced by `--min-gap` in total. I ran 8 blocks of 40 consecutive arXiv ids (`2611.00500`–`2611.00819`, never fetched by us, all 40 existing in every block), two rounds with the condition order reversed:

*Every response in this table came from arXiv's cache, so it says nothing about slow, cold responses.*

| Host | Workers | Wait | Blocks | PDFs / min |
|---|---|---|---|---|
| arxiv.org | 1 | 3 s | 2 | 20.5, 19.5 |
| arxiv.org | 1 | 1 s | 2 | 55.6, 57.2 |
| export.arxiv.org | 1 | 1 s | 2 | 49.6, 35.3 |
| export.arxiv.org | 4 | 1 s | 2 | 49.3, 57.4 |

**Caveat that decides how to read this:** every one of the 320 responses carried an `Age` header above zero, meaning arXiv served them from its cache, even though we had never requested them. So this test measured the cached path, where a response takes 0.01–0.5 s and our own wait is the limit (about 60 per minute at 1 request/s). It cannot show whether parallel workers help when responses take 3–5 s, which is what the real run saw. Workers also changed nothing here, because with fast responses one worker already fills every 1-second slot.

**What is and is not established.** In the real runs, one worker reached about 20 PDFs/min on both hosts; whether those responses were cold is unknown. Whether 4 or more workers help when responses are slow is **not tested**. A clean test would interleave the one-worker and several-worker arms on the same list of papers at the same time and record `Age` and response time for every request, then compare cold and cached responses separately. The test in the next section is that interleaved comparison (cached responses only).

**Later checks on a different network (a laptop, 1 worker, 1 request/s).** 40 papers from 2023 ran at 25.4 PDFs/min (35 of 38 from the cache); 39 papers from 2026 ran at 18.4/min (all 39 from the cache, median response 1.7 s). Both are small samples and only show that cached responses are not instant from every machine.

## Third test: interleaved settings, same period (cached responses only)

I alternated three settings in short batches of 30 PDFs on random, different papers from the 2,075-paper list, four rounds, with the order shuffled each round, from one laptop connection. PDFs were kept in memory and not saved. Every request logged its start time, duration, size and `Age` header.

| Setting | PDFs | Time | PDFs / second | Median / 90th percentile response |
|---|---|---|---|---|
| 1 worker, a start every 1.0 s (the old default) | 118 | 427 s | 0.28 | 1.9 s / 8.3 s |
| 4 workers, a start every 1.0 s | 119 | 245 s | 0.49 | 2.9 s / 16.0 s |
| 6 workers, a start every 0.5 s | 118 | 147 s | 0.80 | 2.4 s / 12.6 s |

- *This test changed the worker count and the gap together for its last row, and gave each row different papers; the fourth test below varies only the workers.*
- **Interleaving helps**: 4 workers were about 1.7 times as fast as 1, and 6 workers with a 0.5 s gap about 2.9 times, on the same request-start rate or a doubled one.
- **It did not reach 2 PDFs a second.** Six workers need each request to take about 3 s for that, but the slow tail (90th percentile 8–16 s, longest 34 s) kept the average well above it.
- **A bandwidth ceiling is a likely reason, not proven.** The two parallel settings both moved about 2.5 MB a second (0.49 × 5.1 MB and 0.80 × 3.2 MB per PDF), which looks like a limit of this connection rather than of arXiv. Two PDFs a second would need about 6 MB a second. A faster machine may do better.
- **Every one of the 355 responses carried an `Age` header above zero** (median about 5 days), so all were cached. Whether parallel workers help, or get slowed down, on uncached papers is still untested.
- Five requests ended with a dropped connection (`RemoteProtocolError`): two with 1 worker, one with 4 and two with 6, so parallelism did not obviously cause them. The pipeline retries these.
- Defaults changed after this test: `--workers 6` and `--min-gap 0.5`. Use `--workers 1 --min-gap 1.0` for the old behaviour.

## Fourth test: only the worker count varies (cached responses only)

The third test changed two things at once for its fastest setting (workers 4 → 6 and the gap 1.0 → 0.5 s), and gave each setting different papers. This one fixes the gap at 0.5 s (a cap of 2 request starts a second) and changes only the number of workers. Every request is a different paper, none fetched by us before; five settings alternate in batches of 24 over four rounds, order shuffled each round, same laptop connection. (A first attempt that gave every setting the same papers was discarded: repeats of a paper returned in about 0.05 s, so it measured a hot cache.)

| Workers | PDFs | PDFs / second | Mean response | 90th percentile | Failed requests |
|---|---|---|---|---|---|
| 1 | 96 | 0.24 | 4.1 s | 9.2 s | 0 |
| 2 | 93 | 0.36 | 3.9 s | 10.2 s | 3 |
| 4 | 93 | 0.75 | 3.7 s | 10.5 s | 3 |
| 6 | 96 | 0.85 | 3.9 s | 9.1 s | 0 |
| 8 | 96 | 0.99 | 4.2 s | 10.6 s | 0 |

- **More workers means more PDFs a second, with diminishing returns after 4.** One worker's rate matches 1 ÷ mean response time (1 ÷ 4.1 s = 0.24), so the wait between starts is not its limit.
- **Mean response time did not grow with workers**, so parallel requests did not slow each other down much.
- **2 a second was still not reached** (best 0.99 with 8 workers). Eight workers at a 4 s mean would allow about 2 a second, so the shortfall is not explained by response time. The batches are only 24 PDFs, and each ends by waiting for its slowest request (up to 27 s here), which lowers every rate in the table. A longer continuous run would show the steady rate; this one did not.
- **Every response had an `Age` header above zero**, so all were cached somewhere. Uncached papers are untested.
- The failed requests were not counted as PDFs. The pipeline retries failures.

## Why my first benchmark was wrong

I downloaded the same 10 papers from both hosts one after the other and found `arxiv.org` at 0.07 s per PDF against 3.2 s for `export.arxiv.org`, "45× faster". Two mistakes:

1. **`curl` without `-L` does not follow redirects.** `arxiv.org/pdf/<id>` redirects to a versioned URL, so I had timed a redirect, not a download.
2. **Caching.** With redirects followed, the second request for any paper took 0.07 s on both hosts (72 MB in 0.7 s). The first request pays the cost; repeats come from a cache. Because I had already fetched those papers from the main site, the main site looked far faster.

A fair comparison needs papers nobody has fetched yet, alternating hosts, and a long enough run to include the slow tail. Even the 12-paper fresh test I ran afterwards was too small to say anything about the tail (all 12 finished in under 3 s), which is why the throughput table above comes from the real run, not from the benchmark.

## Takeaways

- Follow the host a service asks automated users to use. It is the polite choice and costs nothing, but do not assume it is faster.
- Measure throughput on the real workload, from timestamps of the work done, and look at percentiles and the maximum, not only the median.
- Before comparing two sources, check what is cached, and record the cache header on every response. Fetch each paper at most once per condition. Another visitor can warm a shared cache, so even papers you never requested may be cached.
- When a delay is deliberate (a politeness wait), check whether it is really the bottleneck before lowering it: the per-request response time can be larger than the wait.
- Repeat a measurement that surprises you before writing a conclusion. The first number I got was off by a factor of 45.
