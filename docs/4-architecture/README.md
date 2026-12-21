# Lab 4 — Architecture

The model is one text file: [workspace.dsl](workspace.dsl) (Structurizr DSL). Both pictures below are **views of that one model**, exported from it.

## System context view

![System context view](context.svg)

## Container view

![Container view](containers.svg)

| Container | Technology | What it is responsible for |
|---|---|---|
| **Web App** | HTML, CSS, JavaScript | The pages that students and administrators use to browse found items, submit claims, review claims and record item handovers; no business rules. |
| **API** | Python, FastAPI | All business rules: validating claim submissions, checking whether an item already has an approved claim, managing claim status transitions and coordinating notifications. |
| **Database** | SQLite | Everything the system must remember: students, administrators, found items, claims, claim statuses and item handovers. |

## ADR-001 — Keep claim submission independent of email delivery

**Status:** accepted

**Context.** When a student submits a claim, the system must store it with the Submitted status and request an email notification for the administrator. Lab 1 extension 6a states that if the email service is unavailable, the claim must remain Submitted and the system must schedule a notification retry.

**Decision.** The API stores the claim before requesting an email notification. If notification delivery fails, the API keeps the claim in the Submitted state and schedules a retry.

**Consequences.**

- ✓ A temporary email service failure does not prevent a student from submitting a claim or cause the claim to be lost.
- ✗ The API must handle notification failures and retry scheduling, which adds implementation complexity.

**Alternatives that were rejected.** Requiring successful email delivery before storing the claim was rejected because an unavailable email service would prevent claim submission, contrary to extension 6a in Lab 1.