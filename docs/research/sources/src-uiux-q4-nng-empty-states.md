# Designing Empty States in Complex Applications: 3 Guidelines

- locator-scope: archived extract for src-uiux-q4-nng-empty-states
- url: https://www.nngroup.com/articles/empty-state-interface-design/
- fetched: 2026-12-11
- tier: T2 | kind: review | credibility: 0.7
- publisher: Nielsen Norman Group
- sha256: ef525fbeafe22980f03401f0855aa37e17549dea60cb6dfbfe9d01fa723811d6
- raw: docs/research/sources/raw/src-uiux-q4-nng-empty-states.html | markdown: docs/research/sources/md/src-uiux-q4-nng-empty-states.md

## Passage 1
- locator: "§ Communicate system status"

> Totally empty states cause confusion about how and whether the system is working. When users encounter an empty panel or screen in an interface after attempting to filter, query or display specific content, they’re likely left wondering a myriad of questions: Is the system finished processing the request? Is content still loading? Did an error occur? Did I set the wrong filters or parameters?

## Passage 2
- locator: "§ Communicate system status, false empty"

> For example, when loading content in the employee-management software below, users encounter an empty-state container with the system-status message *No* *records*. This information would be highly useful if, in fact, there were no records. However, after a few seconds of waiting, the system replaces the inaccurate system-status message with the requested items.

## Passage 3
- locator: "§ Summary"

> - Do not default to totally empty states. This approach creates confusion for users, who may be left wondering if the system is still loading information or if errors have occurred.

## Claim

Empty states must say whether the system is loading, finished, failed or filtered; a 'No records' message shown while loading is a defect.

## Stop

Covers empty states; offline and partial-failure states are not addressed.

## Conversion

Stored markdown converted from the raw bytes with trafilatura (markdown output, read from stdin); quotes are verbatim from that conversion.
