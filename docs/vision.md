# What a PFCT run must deliver

After a run, the repository is at least ten times better. It covers its whole domain, beats the best products in it, is well architected, works, and is a pleasure to use.

The run itself is `prompt.md`. Its definition of done is `pfct_check.py score`, which runs every check (`probe.md`), compares it with the baseline, and requires the latest independent review to prefer ours on every job.

## The shift

PFCT today produces analysis: lanes, headings, diagrams, plans. A repository gets better only when its code changes, so a run should spend most of its effort building, and every claim of "better" should be something a command or an independent reviewer can check.

## What is measured, and what is judged

Facts are executed, and quality is judged. Whether a user can complete a job, or whether a failed action reports success, is settled by running it. Whether the product is beautiful, pleasant or well built is settled by intelligence: a reviewer that did not build it, giving a verdict and its reasons. Executed checks record a baseline before anything changes; the first review is the baseline for the judgements.

| Dimension | The question | How a check is made |
|---|---|---|
| `coverage` | Can a user do everything this domain requires? | Research the domain and its best products, list every job a user needs done, and write one end-to-end test per job. A missing feature is a failing test. |
| `correctness` | Does it do what it says, safely? | Invariants: authorization, failure handling, data integrity, safety actions. |
| `architecture` | Can it keep improving cheaply? | Judged: the reviewer reads the code and says whether the next ten features would be easy to add, and why. |
| `use` | Do people enjoy using it? | Judged: the reviewer drives each journey and compares it blind with the benchmark. |
| `look` | Is it beautiful? | Judged: the reviewer compares each screen blind with the benchmark and the best interfaces it knows, against the design direction set before building. |

## Ten times, measured

"10x" is not one number, so a run states it per journey: jobs a user can complete (6 of 40 to 40 of 40), steps and seconds per job, open defects by severity. The report shows baseline against result. Where a figure did not improve, it says so.

## Beating the state of the art

For each core job, name the best existing product and what it does well. The job is done when ours matches that and the blind comparison prefers ours, with at least one thing the competitor cannot do. Without a named benchmark, "better than SOTA" cannot be checked and is not claimed.

## The loop

1. **Understand.** Read the code and run the product. Research the domain.
2. **Aim.** Write the job list, the benchmarks and the target architecture. This is the one point where the owner's judgment matters most.
3. **Measure.** Turn all of it into checks and record the baseline. Most will fail.
4. **Build.** Take the largest gap to the user, build it, watch its check go from failing to passing.
5. **Judge.** A reviewer with fresh context tries to break it and compares it with the benchmark. What it finds becomes new checks.
6. Repeat 4 and 5 until every check passes and a fresh review adds nothing important.

## What changes in the kit

- Lanes become inputs to step 2: short, and only where they produce checks.
- Length floors, mandatory headings and mandatory diagrams go.
- A run is judged by the scores, not by whether its documents exist.

## What cannot be automated

Taste and priority. The blind comparison catches ugly and clumsy, but whether the product is the one its owner wants needs the owner to look at it, at the end of step 2 and after the first few journeys are built.
