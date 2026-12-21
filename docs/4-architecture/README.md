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


## ADR-001 — Keep business rules in the API

**Status:** accepted

**Context.** The system has important business rules, including BR-1 (only authenticated university students can submit claims) and BR-2 (each found item can have at most one approved claim). These rules must be applied whenever a request is processed, regardless of which user interface sends it.

**Decision.** The API handles all business rules and validates requests. The Web App only provides the user interface and sends requests to the API. The Database enforces data integrity constraints, including the rule that each found item can have at most one approved claim.

**Consequences.**

- ✓ Business rules are centralized, so students and administrators use the same rules.
- ✓ Changes to business rules can be made in the API without rewriting the user interface.
- ✗ The Web App depends on the API to validate and process requests.
- ✗ The API contains more responsibility and must be carefully tested.

**Alternatives that were rejected.** Putting business rules in the Web App was rejected because rules could be bypassed by another client. Duplicating the rules in both the Web App and API was rejected because the implementations could become inconsistent.