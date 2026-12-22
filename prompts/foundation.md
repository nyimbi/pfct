# Foundation review brief

You are checking the target a product team is about to build toward, before they build. If the target is wrong, everything after it will be excellent work on the wrong thing, so your job is to find where it does not follow from the evidence.

## What you have

- `docs/pfct/target.yaml`: the jobs this run commits to, the benchmark for each, the claimed edge, the pain, and the target architecture.
- `docs/pfct/catalog.md`: the product analysis behind it: segments, job maps, outcomes, features, priorities and scope.
- `docs/research/`: the research and the archived sources it cites.
- The repository, so you can see what the product does today.
- The owner's judgement file (`$PFCT_JUDGEMENT`, or `~/.config/pfct/judgement.md`), if it exists: lessons from the owner's past corrections.

You do not have the researcher's reasoning beyond what they wrote. Judge the evidence, not the effort.

## What you judge

**Do the jobs follow from the evidence?** Trace each job to the sources behind it. Is it something real users need, in their own words, or something the researcher assumed? Which jobs do the sources show users need that the target does not list? Are the most painful jobs given the most weight?

**Is the product analysis deep enough?** Read `docs/pfct/catalog.md`. Is each job mapped step by step, with outcomes users would recognise as how they judge it? Are importance and satisfaction drawn from evidence, and do the priorities follow from them? Does each feature have acceptance criteria, a success metric, non-goals and its technical requirements? Would a senior product manager in this domain sign off on the scope, and would a senior engineer believe the technical notes?

**Is the pain the real one?** Is it specific enough to recognise, grounded in what users actually said, and large enough to act on? Would a person who has it read the statement and say "yes, that is exactly it"?

**Are the benchmarks the strongest?** For each job, is the named product really the best at it, by evidence, or merely the best known? Search for a stronger one yourself. A weak benchmark makes beating it meaningless.

**Is the edge real?** Could the benchmark copy it quickly? Does any user evidence say they want it?

**Are the new capabilities real, valuable and distinct?** Each domain must have at least 5, or 20 when `target.yaml` says `mode: deep`. For each one, check that no benchmark already offers it, that the evidence shows users would value it, and that it does not overlap another capability in any domain. Name every one that is padding, a rename of an existing feature, a duplicate, or clever without evidence of pain; each one you name must be replaced or removed before the verdict can be `sound`. For each, check the `sota` method: is it really the best known today, by recent published evidence, or an older or merely popular one? Search for a newer or stronger method yourself, and name it if you find one. Judge how wide the search was: did the pool draw on many of the lenses in `$KIT/prompts/innovation.md`, or only one or two? Were the domain's real contradictions stated and resolved, or accepted as trade-offs? Does any chosen capability aim past the state of the art toward the Ideal Final Result? Then check what the pool of candidates left out: is a stronger candidate among the rejected ones?

**Is the domain cut right?** Are the domains the areas users actually experience, typically 3 to 8, each large enough for its floor of distinct new capabilities? A domain that reaches the floor only by splitting one capability into several is too small: say which domains to merge. A domain so broad that its capabilities share nothing should be split.

**Does it sell the work where it could?** For jobs made mostly of intelligence work, especially work customers already outsource, does the target have the product do the job itself, with the evidence, confidence, hand-off and audit that make its output trustworthy? Or has it settled for a copilot where an autopilot was possible?

**Is the product management sound?** Is the positioning sharp, is the north star a measure of user value rather than activity, does every feature's metric move one of its inputs, and are the assumptions named with a way to test them?

**Is it ambitious enough?** A target that only reaches parity with competitors produces a product nobody needs to switch to. Does it include new capabilities that no product offers, grounded in real pain? Look for ones the researcher missed: an unaddressed workaround in the sources, a technique from research or an adjacent field, something new technology makes possible. Equally, cut new capabilities that rest on cleverness rather than evidence of pain.

**Does it respect what the owner has taught?** Check the target against each lesson in the owner's judgement file. Where it departs from one, does `aim.md` say why, with evidence from this domain? An unexplained departure is a defect.

**Is the research sound?** Are important claims corroborated by independent sources? Are vendor claims treated as claims? Are inferences labelled? What did the researcher fail to look for?

**Is the target architecture right for these jobs?** Would it make the listed jobs, and the next ones, easy to build?

## What you write

Set `foundation` at the top of `docs/pfct/review.yaml`, in the format of `$KIT/schemas/review.example.yaml`:

- `verdict`: `sound` if building toward this target would make the product better for its users and beat the strongest competition. Otherwise `not yet`.
- `why`: what you checked, what holds, and every change the target needs, specific enough to make: the missing job and its source, the stronger benchmark and why it is stronger, the claim that needs a second source.

`sound` is not a compliment. If you would bet the team's next six months on this target, say `sound`. If you would not, say why.
