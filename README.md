# Campus Lost & Found

Campus Lost & Found is a university lost and found management system that helps students report found items and recover their lost belongings. Students can browse a list of found items, submit reports about items they have found, and send claims to recover their belongings. Administrators review submitted claims and manage the return of items to their owners. Currently, lost and found information is often shared through university chats, social media groups, or word of mouth, which makes information difficult to find and track. The system provides one centralized place for managing found items and return requests.

| | |
|---|---|
| **Author** | Yuliana Melnyk, IPZ-32 |
| **Roles** | Student, Administrator |
| **Main use case** | Submit Claim |
| **Entity with a life cycle** | Claim: Submitted → Approved, Rejected or Withdrawn |
| **External system** | E-mail Notification Service |

## Labs

| Lab | What is in it | Page |
|---|---|---|
| 1 — Requirements | use case diagram; the specification of one use case | [docs/1-requirements](docs/1-requirements/README.md) |
| 2 — Structure and data | class diagram; ERD; how one maps to the other | [docs/2-structure](docs/2-structure/README.md) |
| 3 — Behavior | one sequence diagram; one state machine with its state-event table | [docs/3-behavior](docs/3-behavior/README.md) |
| 4 — Architecture | C4 model: system context and container views; one decision record | [docs/4-architecture](docs/4-architecture/README.md) |
| 5 — Build and check | the code of the main use case, and the code compared with the models | [docs/5-build](docs/5-build/README.md) |

How AI was used: [docs/ai-log.md](docs/ai-log.md).

## Business rules

| # | Rule |
|---|---|
| BR-1 | Only authenticated university students can submit claims for found items. |
| BR-2 | Each found item can have at most one approved claim. |