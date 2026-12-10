# Measuring Maintainability

**Measuring maintainability** means rating properties of the source code that make changes cheap or expensive; the SIG model rates eight such properties against a benchmark of real systems, and SQALE prices the work needed to fix what falls short [1], [2].

## 1. The SIG model: eight properties

The Software Improvement Group (SIG) rates eight source code properties, chosen to be largely independent of each other [1]: volume, duplication, unit size, unit complexity (a **unit** is the smallest piece of code that can be executed and tested on its own, such as a method or function), unit interfacing (parameters per unit), module coupling (incoming dependencies per module, where a SIG module is a grouping of related units in the code, such as a class or file, not a design-level module; pydeps’s module is a file), component balance (number and size spread of top-level components, a component being a top-level grouping of modules) and component independence (share of code with no incoming calls from other components). Each property feeds the ISO/IEC 25010 sub-characteristics it affects:

| Property | Analysability | Modifiability | Testability | Modularity | Reusability |
|---|---|---|---|---|---|
| Volume | X | X | |||
| Duplication | X | X | |||
| Unit size | X | X | |||
| Unit complexity | X | X | |||
| Unit interfacing | X | ||||
| Module coupling | X | X | |||
| Component balance | X | X | |||
| Component independence | X | X |

Every rating is 1 to 5 stars, calibrated on SIG’s benchmark so that 5% of systems get 5 stars, 30% get 4, 30% get 3, 30% get 2 and 5% get 1 star. A certificate needs at least 3 stars overall and at least 2 for every sub-characteristic [1].

## 2. Worked example: rating unit complexity with a quality profile

SIG does not average unit complexity. It sorts every unit into a risk category by its cyclomatic complexity. It then adds up the lines of code in each category and compares each category’s share of all lines with a maximum [3]. The shares are per category, not cumulative:

| Rating | Moderate (CC 11–20), at most | High (CC 21–50), at most | Very high (CC above 50), at most |
|---|---|---|---|
| 5 stars | 25% | 0% | 0% |
| 4 stars | 30% | 5% | 0% |
| 3 stars | 40% | 10% | 0% |
| 2 stars | 50% | 15% | 5% |
| 1 star | anything worse |

Units with CC 1–10 are low risk and fill the rest. Suppose a system’s code splits 70% low, 20% moderate, 8% high and 2% very high. Five stars fails on high (8% > 0%), four stars fails on high (8% > 5%), three stars fails on very high (2% > 0%), and two stars holds: **2 stars**. The 2% of very complex code decides the rating, while an average over all units would barely move. Duplication is rated more simply, by thresholds of 3%, 5%, 10% and 20% duplicated code for 5 to 2 stars, counting fragments longer than 6 lines; in Python, `pylint --disable=all --enable=duplicate-code --min-similarity-lines=7 mypackage`

reports such blocks (tested with pylint 4.1.3); the duplication share is the sum of the reported block lengths divided by all lines of code. Ratings are interpolated on a continuous scale from 0.5 to 5.5, so n stars means a value from n − 0.5 up to n + 0.5; the exact interpolation cannot be reproduced without SIG’s benchmark data [3]. Each sub-characteristic’s rating is then the average of the ratings of the properties mapped to it, and the sub-characteristics combine into one maintainability rating [3]. So SIG never averages measurements of units, which would hide the worst ones, but does average star ratings, which are already judgements on whole profiles.

The ratings predict maintenance work: in SIG’s validation, issues in 4-star systems were resolved 3 times faster than in 2-star systems [3].

**Where the inputs come from on a real system.** For Python, `radon cc -j`

gives each unit’s complexity and line span (the recipe on Rating Python Code with Radon turns them into profiles), pylint’s duplicate-code check gives duplication, and `pydeps --show-deps`

gives each module’s imports, from which incoming dependencies are counted. SQALE’s remediation costs come from the static-analysis server that applies its rules, such as SonarQube.

## 3. SQALE: pricing the debt

SQALE turns each rule violation found by static analysis into a remediation cost, and rates the code by the **technical debt ratio**, remediation cost divided by development cost [2]. Costs are in **work units**, an effort unit the user chooses, such as hours; the method’s example assumes 1,000 lines cost 100 work units to develop [2]. So 5,000 lines cost 500 work units, and if fixing their violations costs 15, the ratio is 3%. The rating grid is a choice. On the grid in the SQALE method (A up to 1%, B 2%, C 4%, D 8%, E above) the code is rated C [2]. Applied to the same 3% ratio, SonarQube’s default grid (A up to 5%, B under 10%, C under 20%, D under 50%) rates the code A [4], [5].

## 4. And the Maintainability Index?

The Maintainability Index (MI) combines Halstead volume, cyclomatic complexity and lines of code into one number; Coleman et al. proposed cut-offs of 85 and 65 on its 0–171 scale [6]. Formula on the radon page, Rating Python Code with Radon; the inputs are defined on the Maintainability Index page under Measurement. Letter grades are not comparable: radon’s CC letters, radon’s MI letters, SQALE’s and SonarQube’s each use their own bands. How radon computes and grades it, and how its output gives the unit-complexity and unit-size profiles (not the other six properties), is on Rating Python Code with Radon. Across three open-source projects, Molnar and Motogna found MI influenced by system size, while SQALE was not; at class level MI and technical debt had a Spearman rank correlation of ρ ≈ −0.6 [5]. It is negative because a high MI means easy to maintain and high debt means hard; 0.6 is moderate by the usual rule of thumb, which calls values between about 0.4 and 0.7 moderate, so the two measures overlap but do not replace each other.

## When to use it — and when not

Use SIG profiles to compare systems or track one over time, and SQALE to prioritise fixes by cost. Do not compare SQALE letters across tools without checking the grid, and do not read any of these ratings as a measure of architecture: they see units and files, not the dependency structure.

## Limitations

SIG’s thresholds come from its own benchmark, which outsiders cannot inspect. SQALE costs are estimates per rule, set by the tool vendor.

## How solid is this?

**Where it comes from.**SIG’s evaluation criteria and its calibration method [1], [3]; the SQALE method definition [2].**What is contested.**Which metrics matter at all: a systematic review found 174 maintainability metrics, most used once [7].

### References

- J. Visser,“SIG/TUViT Evaluation Criteria: Trusted Product Maintainability,” Software Improvement Group, 2016.
- J.-L. Letouzey and T. Ilkiewicz,“Managing Technical Debt with the SQALE Method,” in
*Proceedings of the 3rd International Workshop on Managing Technical Debt (MTD)*, 2012, pp. 22–28. doi: 10.1109/MTD.2012.6225999. - R. Baggen, J. P. Correia, K. Schill, and J. Visser,“Standardized Code Quality Benchmarking for Improving Software Maintainability,”
*Software Quality Journal*, vol. 20, no. 2, pp. 287–307, 2012, doi: 10.1007/s11219-011-9144-9. - SonarSource,“SonarQube Server Documentation: Metric Definitions (Maintainability Rating).” 2025. [Online]. Available: https://docs.sonarsource.com/sonarqube-server/latest/user-guide/code-metrics/metrics-definition/
- A.-J. Molnar and S. Motogna,“A Study of Maintainability in Evolving Open-Source Software,” in
*Evaluation of Novel Approaches to Software Engineering (ENASE 2020), Revised Selected Papers*, vol. 1375, R. Ali, H. Kaindl, and L. A. Maciaszek, Eds., in Communications in Computer and Information Science, vol. 1375. , Springer, 2021, pp. 261–282. doi: 10.1007/978-3-030-70006-5_11. - D. Coleman, D. Ash, B. Lowther, and P. Oman,“Using Metrics to Evaluate Software System Maintainability,”
*Computer*, vol. 27, no. 8, pp. 44–49, 1994, doi: 10.1109/2.303623. - L. Ardito, R. Coppola, L. Barbato, and D. Verga,“A Tool-Based Perspective on Software Code Maintainability Metrics: A Systematic Literature Review,”
*Scientific Programming*, vol. 2020, pp. 1–26, 2020, doi: 10.1155/2020/8840389.

**Disclaimer:** AI is used for text summarization, polishing and explaining. Authors have verified all facts and claims. In case of an error, feel free to file an issue.