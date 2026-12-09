# Lab 3 — Behavior

## Sequence diagram: UC3 Submit Claim

<!-- Replace the title with the number and the name of YOUR main use case — the one you specified in Lab 1. -->

```mermaid
sequenceDiagram
    actor Student
    participant Web as Web App
    participant API
    participant DB as Database
    participant Mail as E-mail Notification Service

    Student->>Web: Submit Claim for a found item
    Web->>API: POST /claims with found item ID and supporting information
    API->>DB: Find the selected item
    DB-->>API: Found item details
    API->>DB: Check for an existing approved claim
    DB-->>API: Existing approved claim status

    alt Required information is missing
        API-->>Web: 400 Bad Request, missing required information
        Web-->>Student: Ask student to complete the required information
    else An approved claim already exists
        API-->>Web: 409 Conflict, item is no longer available
        Web-->>Student: Show that the item is no longer available
    else Claim can be submitted
        API->>DB: Save claim with status Submitted
        DB-->>API: Claim saved
        API-)Mail: Request notification to administrator
        API-->>Web: 201 Created, claim details and status
        Web-->>Student: Show claim and current status
    end
```

How it follows the use case:

| Use case | In the diagram |
|---|---|
| Steps 1–2: Student selects a found item; system displays its description and available information. | Student submits the claim; Web App sends the request; API retrieves the found item details from the Database. |
| Step 3: Student provides supporting information and submits the claim. | `POST /claims` with found item ID and supporting information. |
| Step 4: System checks required information and whether an approved claim already exists. | API checks the request and queries the Database. |
| Step 5: System stores the claim with status Submitted. | API saves the claim; Database confirms that it was saved. |
| Step 6: System requests an email notification to the administrator. | API sends an asynchronous notification request to E-mail Notification Service. |
| Step 7: System displays the claim and its current status. | Web App displays the claim details and status to Student. |
| Extension 3a: Required information is missing. | The `alt` branch `Required information is missing` asks the student to complete the information. |
| Extension 4a: An approved claim already exists. | The `alt` branch `An approved claim already exists` returns a conflict and informs the student. |

## State machine: SecondClass

<!-- Replace SecondClass with the name of YOUR entity with a life cycle. -->

```mermaid
stateDiagram-v2
    direction LR
    [*] --> StateOne : create
    StateOne --> StateTwo : eventOne [guard] / effect
    StateOne --> StateFour : eventTwo
    StateTwo --> StateThree : eventThree
    StateThree --> [*]
    StateFour --> [*]
```

The states are the values of the enumeration in the [class diagram](../2-structure/README.md).

## State-event table

Every state meets every event. A cell says what happens: **→ State** (a transition), **reject** (the user gets an
error, nothing changes), **ignore** (nothing changes, no error) or **n/a** (the event cannot occur in this state).
No cell stays empty.

| State \ Event | eventOne | eventTwo | eventThree |
|---|---|---|---|
| **StateOne** | → StateTwo, if the guard holds; else reject | → StateFour | _TODO_ |
| **StateTwo** | _TODO_ | _TODO_ | → StateThree |
| **StateThree** | _TODO_ | _TODO_ | _TODO_ |
| **StateFour** | _TODO_ | _TODO_ | _TODO_ |

## Findings

| # | Cell | What the table showed | Decision |
|---|---|---|---|
| **F1** | _TODO: State × event_ | _TODO: what you had not thought about_ | _TODO: what you decided, and what you changed in the diagram_ |

## Tests that follow from the model (optional now — you automate at least one in Lab 5)

| Test | Events | Expected | Covers |
|---|---|---|---|
| TC1 | _TODO_ | _TODO_ | the main path |
| TC2 | _TODO_ | _TODO_ | a "reject" cell |
