# Product backlog

These are the work items used in the course labs. Each one is written as a user
story. In Lab 3 you turn a story into a full specification before you give it to Devin.

| ID | Item | Used in |
|---|---|---|
| US-101 | Search and pagination on the student list | Lab 3 (spec + build) |
| US-102 | Record each student's enrolment date | Lab 3 (migration) |
| BUG-201 | `GET /students` sometimes returns HTTP 500 | Lab 4 |
| US-103 | Grade statistics endpoint | Lab 6 (cost comparison) |
| US-104 | Role-based access (admin, teacher, student) | Lab 7, capstone |
| US-105 | Fee status and monthly fee report | Lab 7, capstone |

---

## US-101 Search and pagination

As a **teacher**, I want to **search students by name or email and move through the
list page by page**, so that **I can find a student quickly in a school of 2,000**.

Notes from the product owner:
- Today the list shows 20 random students. Teachers find this confusing.
- Search should not care about upper or lower case.
- Page size should be adjustable but must have a sensible maximum.

## US-102 Enrolment date

As an **admin**, I want **each student to have an enrolment date**, so that **I can
report on new admissions each term**.

Notes:
- We already have 2,000 students in production. Nobody may lose data.
- Reports will filter by this date, so it must be fast to query.
- The release must be safe to roll back.

## BUG-201 Intermittent HTTP 500 on the student list

Reported by: front office staff, 18 Jan 2027.

> "Sometimes the student page shows 'Could not load students: 500'. If I click
> Refresh it usually works. It started after the January admissions."

Logs from staging: [`logs/incident-2027-01-18-staging.log`](../logs/incident-2027-01-18-staging.log)

## US-103 Grade statistics

As a **principal**, I want **to see how many students are in each grade and their
average attendance**, so that **I can plan teachers per grade**.

## US-104 Role-based access

As the **school**, we want **admins, teachers and students to have different
permissions**, so that **students cannot edit records and only admins can delete them**.

## US-105 Fee status and monthly report

As an **accountant**, I want **to mark each student's fee for a month as paid, pending or
overdue and see a monthly summary**, so that **I can follow up on overdue fees**.
No real payment processing is in scope.
