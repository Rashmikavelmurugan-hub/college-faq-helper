# Requirements

| ID | Requirement | Pass test |
|---|---|---|
| R1 | A student can open the web page, type a question and submit it. | Opening `/` shows the question form. Empty or whitespace-only input shows a message asking the student to enter a question. |
| R2 | Questions longer than 300 characters are refused. | A 300-character question is accepted for processing. A 301-character question shows an error. |
| R3 | A covered question gets a short answer using only the correct approved FAQ section. | Test 10 questions from classmates. At least 8 match the expected FAQ section and answers contain only approved FAQ facts. |
| R4 | An uncovered question gets an "I do not know" reply. | An unknown question returns "I do not know" without inventing a college rule. |
| R5 | If the AI is unavailable, the app shows the matching approved FAQ text. | When the AI is unavailable, a known FAQ question still displays its matching FAQ text. |
| R6 | Answers are returned in under 10 seconds. | Test 10 questions and check that each response takes less than 10 seconds. |
| R7 | (Operational) The app provides a health check route. | `GET /health` returns HTTP 200 with a healthy status response. |

## User stories

- As a student, I want quick, accurate answers so that I do not have to ask classmates or visit the office.
- As an office staff member, I want answers from approved FAQs so that they stay correct.
- As a student, I want to know when the app cannot answer so that I know to contact the office.

Approved by: __________  Date: __________