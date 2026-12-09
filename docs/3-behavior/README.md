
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

            Note over API,Mail: Notification is sent asynchronously
            API-)Mail: Request notification to administrator

            API-->>Web: 201 Created, claim details and status
            Web-->>Student: Show claim and current status

            opt Notification delivery fails later (6a)
                Mail-)API: Report notification delivery failure
                API->>DB: Schedule notification retry
                DB-->>API: Retry scheduled
                Note over API,DB: Claim remains Submitted
            end
        end
    end
```

## How it follows the use case

| Use case | In the diagram |
|---|---|
| Step 1: Student selects a found item. | `Student->>Web: Select found item` |
| Step 2: System displays the item's description and available information. | `Web->>API: GET /found-items/{id}`; API retrieves item details from DB and returns them to Web. |
| Step 3: Student provides ownership-supporting information and submits the claim. | `Student->>Web: Provide supporting information and submit claim`; `Web->>API: POST /claims` |
| Step 4: System checks required information and whether an approved claim already exists. | `API->>API: Validate required information`; `API->>DB: Check for an existing approved claim` |
| Step 5: System stores the claim with status Submitted. | `API->>DB: Save claim with status Submitted`; DB confirms that it was saved. |
| Step 6: System requests an email notification to the administrator. | `API-)Mail: Request notification to administrator` |
| Step 7: System displays the claim and its current status. | `API-->>Web: 201 Created`; `Web-->>Student: Show claim and current status` |
| Extension 3a: Required information is missing. | First `alt` branch: `400 Bad Request`; Web asks Student to complete the information. |
| Extension 4a: An approved claim already exists. | Nested `alt` branch: `409 Conflict`; Web informs Student that the item is no longer available. |
| Extension 6a: E-mail Notification Service is unavailable. | `Mail-)API: Report notification delivery failure`; API schedules a notification retry. The claim remains Submitted. |

## State machine: Claim

```mermaid
stateDiagram-v2
    direction LR

    [*] --> Submitted : submit

    Submitted --> Approved : approve [no other approved claim exists for this found item]
    Submitted --> Rejected : reject
    Submitted --> Withdrawn : withdraw

    Approved --> [*]
    Rejected --> [*]
    Withdrawn --> [*]
```

The states are the values of the ClaimStatus enumeration in the [class diagram](../2-structure/README.md).

## State-event table: Claim

| State \ Event | approve | reject | withdraw |
|---|---|---|---|
| Submitted | → Approved, if no other approved claim exists for this found item; otherwise reject | → Rejected | → Withdrawn |
| Approved | ignore | reject | reject |
| Rejected | reject | ignore | reject |
| Withdrawn | reject | reject | ignore |

## Findings from the state-event table

| # | Cell | What the table showed | Decision |
|---|---|---|---|
| F1 | Approved × withdraw | The table shows that a Claim cannot be withdrawn after it has been approved. However, the current requirements do not explicitly define whether an approved claim can be withdrawn. | Keep Approved as a final state. A withdrawal attempt after approval is rejected. This is a project decision that prevents changing an already approved claim without a defined process. |
| F2 | Submitted × approve | Two administrators could try to approve different claims for the same found item at nearly the same time. Both operations might pass an application-level check if they run concurrently. | Enforce BR-2 at the database level using the partial unique index defined in Lab 2. The system must allow at most one approved claim per found item. |

## Test cases derived from the state-event table

| Test ID | Initial state | Event | Expected result |
|---|---|---|---|
| TC1 | Submitted | approve | Claim changes to Approved if no other approved claim exists for the found item. |
| TC2 | Submitted | reject | Claim changes to Rejected. |
| TC3 | Submitted | withdraw | Claim changes to Withdrawn. |
| TC4 | Approved | withdraw | The operation is rejected and the Claim remains Approved (F1). |
| TC5 | Submitted | approve, while another claim for the same found item is already approved | The operation is rejected and the Claim remains Submitted (F2 / BR-2). |
