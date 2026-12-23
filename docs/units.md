# Units of Work and Bolts

## Project: College Information Helper

A unit of work is a small part of the project that can be built and tested independently.

## Four Units of Work

| Unit | What it builds | Requirements | Dependencies | Day | Done when |
|---|---|---|---|---|---|
| U1 | Web page, input validation and health check | R1, R2, R7 | None | 17 | The question form works. Empty input is rejected, 300 characters are accepted, 301 are rejected, and GET /health returns HTTP 200. |
| U2 | Approved FAQ matching | R3 | U1 | 18 | At least 8 out of 10 classmate questions match the expected FAQ section. |
| U3 | AI answers using only the matched approved FAQ section | R3, R6 | U2 | 19 | Answers contain only approved FAQ facts, and all 10 test responses take under 10 seconds. |
| U4 | Unknown-question response and AI-unavailable fallback | R4, R5 | U3 | 20 | Unknown questions return the required "I do not know" reply. When AI is unavailable, known questions display the matching approved FAQ text. |

## Dependency Order

U1 → U2 → U3 → U4

Complete and test each unit before starting the next one.

## What is a Bolt?

A bolt is one short work cycle:

1. Plan
2. Build
3. Test
4. Review
5. Save

Repeat this cycle for every unit.

## Project Rules

- Use only approved or made-up FAQ information.
- Do not use personal student data.
- Do not invent college rules.
- Never expose API keys in code or GitHub.

Approved by: __________________

Date: __________________