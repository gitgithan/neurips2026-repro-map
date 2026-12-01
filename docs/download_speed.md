# Lesson: the "right" arXiv host was not faster, and my first benchmark lied

**Setting.** Step 2 downloads about 1,290 arXiv PDFs from a GitHub Codespace (2 cores, 8 GB). The script waited 3 seconds between requests, so the download was the slowest stage of the whole rebuild.

**What I changed.** arXiv's [bulk data guide](https://info.arxiv.org/help/bulk_data.html) asks people who harvest programmatically to use `export.arxiv.org` (not the main site) and suggests at most bursts of 4 requests per second with a 1-second sleep per burst. I had been using `arxiv.org/pdf/…` with a 3-second wait. I switched to `export.arxiv.org/pdf/…` with a 1-second wait and expected roughly a 3× speed-up.

**How much the guide allows.** Bursts of 4 requests in one second followed by a 1-second break make 4 requests per 2 seconds, so a sustained **2 requests per second at most**. One request per second, our default, is half of that.

## What was measured

Rate = PDFs written per minute, from the file modification times of the PDFs the scan wrote (the same method for both hosts, same machine, same list of papers, run one after the other).

| | main site, 3 s wait | `export.arxiv.org`, 1 s wait |
|---|---|---|
| PDFs measured | 916 | 362 (whole run, 18:35:37 to 18:53:42) |
| **Throughput** | **19.1 / min** | **20.0 / min** (15.3 in the first 6 minutes) |
| Median gap between PDFs | 3.0 s | 2.2 s |
| 90th percentile gap | 4.2 s | 10.6 s |
| Longest gap | 14.6 s | 20.0 s |
| Mean gap | 3.2 s | 4.1 s |

**Result: no meaningful speed-up (1.05× over the whole run; the first 6 minutes had suggested 0.8×, a reminder not to trust a short sample).** Typical PDFs did arrive faster (median gap 2.2 s against 3.0 s), but `export.arxiv.org` has a long tail of slow responses (10–20 s), and the tail kept the total close to the main site's. The wait between requests was never the limit once it was below the time a response takes.

## Second test: contiguous blocks, same wait, 1 vs 4 workers

`--workers N` lets N requests wait for their responses at once, while request *starts* stay spaced by `--min-gap` in total. I ran 8 blocks of 40 consecutive arXiv ids (`2611.00500`–`2611.00819`, never fetched by us, all 40 existing in every block), two rounds with the condition order reversed:

| Host | Workers | Wait | Blocks | PDFs / min |
|---|---|---|---|---|
| arxiv.org | 1 | 3 s | 2 | 20.5, 19.5 |
| arxiv.org | 1 | 1 s | 2 | 55.6, 57.2 |
| export.arxiv.org | 1 | 1 s | 2 | 49.6, 35.3 |
| export.arxiv.org | 4 | 1 s | 2 | 49.3, 57.4 |

**Caveat that decides how to read this:** every one of the 320 responses carried an `Age` header above zero, meaning arXiv served them from its cache, even though we had never requested them. So this test measured the cached path, where a response takes 0.01–0.5 s and our own wait is the limit (about 60 per minute at 1 request/s). It cannot show whether parallel workers help when responses take 3–5 s, which is what the real run saw. Workers also changed nothing here, because with fast responses one worker already fills every 1-second slot.

**What is and is not established.** On papers the server had to fetch cold, one worker at a 1 s wait reached about 20 PDFs/min on both hosts. Whether 4 or more workers lift that toward the 1 request/s pacing limit (about 60/min) is untested on cold papers. The default stays at 1 worker.

## Why my first benchmark was wrong

I downloaded the same 10 papers from both hosts one after the other and found `arxiv.org` at 0.07 s per PDF against 3.2 s for `export.arxiv.org`, "45× faster". Two mistakes:

1. **`curl` without `-L` does not follow redirects.** `arxiv.org/pdf/<id>` redirects to a versioned URL, so I had timed a redirect, not a download.
2. **Caching.** With redirects followed, the second request for any paper took 0.07 s on both hosts (72 MB in 0.7 s). The first request pays the cost; repeats come from a cache. Because I had already fetched those papers from the main site, the main site looked far faster.

A fair comparison needs papers nobody has fetched yet, alternating hosts, and a long enough run to include the slow tail. Even the 12-paper fresh test I ran afterwards was too small to say anything about the tail (all 12 finished in under 3 s), which is why the throughput table above comes from the real run, not from the benchmark.

## Takeaways

- Follow the host a service asks automated users to use. It is the polite choice and costs nothing, but do not assume it is faster.
- Measure throughput on the real workload, from timestamps of the work done, and look at percentiles and the maximum, not only the median.
- Before comparing two sources, check what is cached. Fetch each paper at most once per condition.
- When a delay is deliberate (a politeness wait), check whether it is really the bottleneck before lowering it: the per-request response time can be larger than the wait.
- Repeat a measurement that surprises you before writing a conclusion. The first number I got was off by a factor of 45.
