# !/usr/bin/env python3

- locator-scope: archived extract for src-doc-q4-advisor-validator
- url: https://github.com/maxvaega/awesome-skills/tree/main/business-plan-advisor
- fetched: 2026-12-14
- tier: T3 | kind: review | credibility: 0.4
- sha256: 7b47876112e4ba4b4801b4005582269d01ac90272517f50607e06064aa7e7b2c
- raw: docs/research/sources/raw/src-doc-q4-advisor-validator.py | markdown: docs/research/sources/md/src-doc-q4-advisor-validator.md

## Passage 1
- locator: "Common errors check"

> " "Ensure Year 1 vs Year 5 projections are clearly labeled." )) # Check if funding request is mentioned but not quantified funding_keywords = ["raising", "seeking", "investment", "funding request"] has_funding_mention = any( any(keyword in line.lower() for keyword in funding_keywords) for line in self.lines ) if has_funding_mention and "funding" not in self.numbers_found: self.results.append(ValidationResult( "Funding Request", "WARNING", "Funding or investment mentioned but no specific amount found. Be specific about funding needs." )) def check_common_errors(self): """Check for common business plan errors.""" content_lower = self.content.lower() # Check for "no competition" claims if any(phrase in content_lower for phrase in [ "no competition", "no competitors", "no direct competitor" ]): self.results.append(ValidationResult( "Competition Analysis", "WARNING", "Document claims 'no competition'. Every business has competition (direct, indirect, or substitutes). " "Revise to acknowledge all forms of competition." )) # Check for vague market statements vague_phrases = [ ("huge market", "Quantify market size with specific numbers (TAM/SAM/SOM)"), ("large opportunity", "Quantify opportunity with specific market size"), ("growing market", "Provide specific growth rate percentage and source"), ("everyone", "Define specific target customer segments instead of 'everyone'"), ] for phrase, suggestion in vague_phrases: if phrase in content_lower: self.results.append(ValidationResult( "Vague Language", "WARNING", f"Found vague phrase: '{phrase}'.

## Passage 2
- locator: "No-competition claim check"

> " "Ensure Year 1 vs Year 5 projections are clearly labeled." )) # Check if funding request is mentioned but not quantified funding_keywords = ["raising", "seeking", "investment", "funding request"] has_funding_mention = any( any(keyword in line.lower() for keyword in funding_keywords) for line in self.lines ) if has_funding_mention and "funding" not in self.numbers_found: self.results.append(ValidationResult( "Funding Request", "WARNING", "Funding or investment mentioned but no specific amount found. Be specific about funding needs." )) def check_common_errors(self): """Check for common business plan errors.""" content_lower = self.content.lower() # Check for "no competition" claims if any(phrase in content_lower for phrase in [ "no competition", "no competitors", "no direct competitor" ]): self.results.append(ValidationResult( "Competition Analysis", "WARNING", "Document claims 'no competition'. Every business has competition (direct, indirect, or substitutes). " "Revise to acknowledge all forms of competition." )) # Check for vague market statements vague_phrases = [ ("huge market", "Quantify market size with specific numbers (TAM/SAM/SOM)"), ("large opportunity", "Quantify opportunity with specific market size"), ("growing market", "Provide specific growth rate percentage and source"), ("everyone", "Define specific target customer segments instead of 'everyone'"), ] for phrase, suggestion in vague_phrases: if phrase in content_lower: self.results.append(ValidationResult( "Vague Language", "WARNING", f"Found vague phrase: '{phrase}'.

## Claim

" "Ensure Year 1 vs Year 5 projections are clearly labeled." )) # Check if funding request is mentioned but not quantified funding_keywords = ["raising", "seeking", "investment", "funding request"] has_funding_mention = any( any(keyword in line.lower() for keyword in funding_keywords) for line in self.lines ) if has_fu

## Stop

Community skill repository: heuristic guidance without cited evidence. Thresholds in this source (ratios, page bands, scenario percentages) are practice heuristics, recorded as such in docs/research/document-mode/; they support review flags, never hard gates, until independently corroborated.

## Conversion

Stored markdown is the fetched file text (verbatim for .md/.py sources); quotes verbatim, whitespace collapsed.
