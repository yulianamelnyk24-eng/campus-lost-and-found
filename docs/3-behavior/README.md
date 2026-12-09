
# Lab 3 — Behavior

## Sequence diagram: UC3 Submit Claim

```mermaid
sequenceDiagram
    actor Student
    participant Web as Web App
    participant API
    participant DB as Database
    participant Mail as E-mail Notification Service

    Student->>Web: Select found item
    Web->>API: GET /found-items/{id}
    API->>DB: Find the selected item
    DB-->>API: Found item details
    API-->>Web: Found item details
    Web-->>Student: Display found item description and available information

    Student->>Web: Provide supporting information and submit claim
    Web->>API: POST /claims with found item ID and supporting information
    API->>API: Validate required information

    alt Required information is missing (3a)
        API-->>Web: 400 Bad Request, missing required information
        Web-->>Student: Ask student to complete the required information
    else Required information is complete
        API->>DB: Check for an existing approved claim
        DB-->>API: Existing approved claim status

        alt An approved claim already exists (4a)
            API-->>Web: 409 Conflict, item is no longer available
            Web-->>Student: Show that the item is no longer available
        else No approved claim exists
            API->>DB: Save claim with status Submitted
            DB-->>API: Claim saved
            API-->>Web: 201 Created, claim details and status
            Web-->>Student: Show claim and current status

            Note over API,Mail: Notification is sent asynchronously
            API-)Mail: Request notification to administrator

            opt Notification delivery fails later (6a)
                Mail-)API: Report notification delivery failure
                API->>DB: Schedule notification retry
                DB-->>API: Retry scheduled
                Note over API,DB: Claim remains Submitted
            end
        end
    end
```

How it follows the use case:

| Use case | In the diagram |
|---|---|
| Step 1: Student selects a found item. | Student selects the item in the Web App. |
| Step 2: System displays the item's description and available information. | Web App requests the item from API; API retrieves its details from Database and returns them to Student. |
| Step 3: Student provides ownership-supporting information and submits the claim. | Student submits the form; Web App sends `POST /claims` with found item ID and supporting information. |
| Step 4: System checks required information and whether an approved claim already exists. | API validates the required information and queries Database for an existing approved claim. |
| Step 5: System stores the claim with status Submitted. | API saves the claim; Database confirms that it was saved. |
| Step 6: System requests an email notification to the administrator. | API sends an asynchronous notification request to E-mail Notification Service. |
| Step 7: System displays the claim and its current status. | Web App displays the claim details and current status to Student. |
| Extension 3a: Required information is missing. | The `alt` branch returns an error and asks the student to complete the information. |
| Extension 4a: An approved claim already exists. | The `alt` branch returns a conflict and informs the student that the item is no longer available. |
| Extension 6a: E-mail Notification Service is unavailable. | The delivery failure is reported; API schedules a retry, while the claim remains Submitted. |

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
