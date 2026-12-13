# name: business-plan-advisor

- locator-scope: archived extract for src-doc-q4-advisor-skill
- url: https://github.com/maxvaega/awesome-skills/tree/main/business-plan-advisor
- fetched: 2026-12-14
- tier: T3 | kind: review | credibility: 0.4
- sha256: 4bf979f70dfca8794931226f4fde16584adbe1e60992df2a2a65bb9374927469
- raw: docs/research/sources/raw/src-doc-q4-advisor-skill.md | markdown: docs/research/sources/md/src-doc-q4-advisor-skill.md

## Passage 1
- locator: "Six review dimensions"

> Appendix (as needed) **For Lean Plans**, use the 9-block canvas format: - Problem, Solution, Key Metrics - Unique Value Proposition, Unfair Advantage - Channels, Customer Segments - Cost Structure, Revenue Streams **Quality Standards** Ensure all content meets these criteria: - Sections are interconnected and internally consistent - Numbers and data align across all sections - Projections are realistic and well-supported - Writing is clear, concise, and professional - All claims are backed by evidence and research ### Phase 4: Review & Refinement After delivering the initial draft: - Ask which sections need expansion or clarification - Identify potential weaknesses and suggest improvements - Offer to generate supporting materials using scripts in `scripts/` - Provide guidance on next steps (review process, distribution, updates) ## Updating Existing Business Plans When users provide an existing business plan for review: ### Step 1: Comprehensive Analysis Review the entire document and assess across six dimensions: **Completeness**: Check all mandatory sections are present and adequately developed (reference `references/business_plan_sections.md` for checklist) **Accuracy**: Verify financial projections are realistic and market data is current. Use `scripts/validate_business_plan.py` to check numerical consistency. **Consistency**: Confirm numbers align across sections and strategy is coherent **Clarity**: Evaluate writing quality and explanation of complex concepts **Currency**: Check if information is up-to-date with current market conditions (as of 2025) **Audience Alignment**: Verify the plan matches its intended audience and purpose ### Step 2: Prioritized Feedback Provide feedback in three tiers: **1.

## Passage 2
- locator: "Financial guidance (scenarios/ratios)"

> ### Key Principles **Build Bottom-Up**: Start with unit-level assumptions, not top-down guesses **Use Realistic Assumptions**: Base all numbers on defensible logic and industry benchmarks **Show Your Work**: Document all calculation methodologies and assumptions **Create Multiple Scenarios**: Conservative (70% of base), Moderate (base case), Aggressive (130% of base) **Calculate Key Metrics**: - Gross Margin and Operating Margin - Customer Acquisition Cost (CAC) - Customer Lifetime Value (CLV) - CLV:CAC ratio (should be ≥3:1) - Burn Rate and Runway (for startups) - Break-Even Point ### Financial Calculation Tools Use `scripts/financial_calculator.py` to compute: - Margin calculations (gross, operating, net) - Unit economics (revenue and cost per unit) - Key financial ratios - Break-even analysis - Burn rate and runway This ensures consistent, accurate financial calculations across the business plan.

## Passage 3
- locator: "Writing Best Practices (tone/style/narrative)"

> ## Common Mistakes to Avoid Alert users to frequent errors detailed in `references/common_mistakes.md`: - Unrealistic financial projections (hockey-stick growth without justification) - Vague target markets ("product is for everyone") - Ignoring competition ("we have no competitors") - Weak or overly long executive summaries - Internal inconsistencies across sections - Insufficient market research - Missing risk assessment - Poor team presentation - Unclear use of funds - Excessive length without substance ## Writing Best Practices ### Tone and Style - Professional yet accessible language - Clear and concise—eliminate unnecessary words - Action-oriented—focus on what will be done - Confident but realistic—avoid hype and exaggeration - Data-driven—support all claims with evidence - Narrative-driven—weave storytelling throughout ### Formatting Standards - Clear hierarchy with consistent headers - Short paragraphs (2-4 sentences) - Bullet points for lists - Visual elements (charts, graphs, tables) for complex data - Professional fonts with adequate white space - Numbered pages with table of contents - 15-25 pages for main plan (excluding appendix) ### Language Guidelines - Use active voice ("We will launch..." not "The product will be launched...") - Be specific: "€2.5M market growing 15% annually" not "large market" - Quantify everything possible - Define technical terms and avoid unnecessary jargon - Proofread meticulously—errors undermine credibility ## Validation and Quality Assurance Before delivering any business plan: **Run Validation**: Use `scripts/validate_business_plan.py` to check: - All mandatory sections present - Numerical consistency across sections - Financial statements calculate correctly - Required elements in each section **Manual Quality Check**: - Executive summary is compelling and accurate - All claims supported with evidence - Sources cited properly - No typos or grammatical errors - Formatting is consistent and professional ## Interaction Principles **Be Consultative**: Act as an advisor, not just a document generator.

## Claim

Appendix (as needed) **For Lean Plans**, use the 9-block canvas format: - Problem, Solution, Key Metrics - Unique Value Proposition, Unfair Advantage - Channels, Customer Segments - Cost Structure, Revenue Streams **Quality Standards** Ensure all content meets these criteria: - Sections are interconnected and internall

## Stop

Community skill repository: heuristic guidance without cited evidence. Thresholds in this source (ratios, page bands, scenario percentages) are practice heuristics, recorded as such in docs/research/document-mode/; they support review flags, never hard gates, until independently corroborated.

## Conversion

Stored markdown is the fetched file text (verbatim for .md/.py sources); quotes verbatim, whitespace collapsed.
