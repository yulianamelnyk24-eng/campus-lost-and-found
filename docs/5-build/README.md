# Lab 5 — Build and check

## What was built


The UC3 Submit Claim use case is implemented from an API request through business logic to the SQLite database, with the claim and its status stored permanently.

| File | What it is | Model it follows |
|---|---|---|
| `src/db.py` | Creates the SQLite database, tables, constraints and demo data. | ERD, Lab 2 |
| `src/claims.py` | Defines the allowed Claim state transitions in one place. | Claim State Machine, Lab 3 |
| `src/service.py` | Implements the business logic for submitting a claim, checking required information and enforcing BR-2. | UC3 Submit Claim, Lab 1; Business Rules, Lab 1; ERD, Lab 2 |
| `src/api.py` | Provides POST `/claims` to create a claim, GET `/claims/{claim_id}` to retrieve it, and maps business errors to HTTP responses. | Sequence Diagram, Lab 3; Container View, Lab 4 |
| `tests/test_state_machine.py` | Tests allowed and rejected Claim state transitions. | Claim State Machine, Lab 3 |
| `tests/test_service.py` | Tests successful claim submission and expected refusal cases. | UC3 Submit Claim, Lab 1; BR-2, Lab 1 |

## How to run it


The project requires Python 3.13 and the FastAPI and Uvicorn libraries.

Install the required libraries (Windows PowerShell):

```powershell
python -m pip install fastapi uvicorn
```

Start the API (Windows PowerShell):

```powershell
python -m uvicorn src.api:app --reload
```

Run the automated tests (Windows PowerShell, in a separate terminal):

```powershell
python -m unittest discover -s tests -v
```

### Successful request — submit a claim

Request:

```json
{
  "student_id": 1,
  "found_item_id": 1,
  "supporting_information": "I can describe a unique keychain attached to the backpack."
}
```
Send this request using POST `/claims`.

Requests can be sent using the Swagger UI at http://127.0.0.1:8000/docs.

Expected response: `201 Created`

```json
{
  "id": 1,
  "student_id": 1,
  "found_item_id": 1,
  "administrator_id": null,
  "supporting_information": "I can describe a unique keychain attached to the backpack.",
  "status": "Submitted"
}
```

### Refused request — extension 4a

When the found item already has an approved claim, send the same POST `/claims` request.

Expected response: `409 Conflict`

```json
{
  "detail": "This found item already has an approved claim"
}
```

### Retrieve a stored claim

After stopping and restarting the API, open the Swagger UI at http://127.0.0.1:8000/docs and send GET `/claims/1`.

Expected response: `200 OK`, returning the previously stored claim with status `Submitted`.


## The state machine in the code


The Claim state machine is implemented in `src/claims.py`. The function `next_state()` is the single place where allowed state transitions are defined and checked.

```python
TRANSITIONS = {
    ("Submitted", "approve"): "Approved",
    ("Submitted", "reject"): "Rejected",
    ("Submitted", "withdraw"): "Withdrawn",
}

def next_state(state, event):
    if (state, event) not in TRANSITIONS:
        raise NotAllowed(
            f"'{event}' is not allowed when the claim is {state}"
        )
    return TRANSITIONS[(state, event)]
```


## Code against the models

| # | In the models | In the code | Verdict | Decision |
|---|---|---|---|---|
| 1 | UC3 main success scenario: a student submits a claim and the system stores it with status `Submitted`. | `src/service.py` validates the request and inserts a claim with status `Submitted` into the SQLite database. | Convergence | No change needed. |
| 2 | UC3 extension 3a: required supporting information is missing. | `src/service.py` raises `MissingInformation`, and `src/api.py` returns HTTP 400. | Convergence | No change needed. |
| 3 | UC3 extension 4a and BR-2: an item cannot have more than one approved claim. | `src/service.py` checks for an existing approved claim. `src/db.py` also defines a partial unique index. The API returns HTTP 409. | Convergence | No change needed. |
| 4 | BR-1: only authenticated university students can submit claims. | The API receives `student_id` directly in the request and does not implement authentication. | Absence | Accept with reason: authentication is outside the scope of this Lab 5 vertical slice. |
| 5 | UC3 step 6 and extension 6a: the system requests an email notification and handles notification delivery failure. | `src/service.py` simulates the notification by printing a message to the console. Actual email delivery and retry handling are not implemented. | Absence | Accept with reason: the Lab 5 instructions allow external systems to be simulated by storing or printing a notification. |
| 6 | Lab 3 State Machine: Submitted can transition to Approved, Rejected or Withdrawn; other transitions are not allowed. | `src/claims.py` defines these transitions in `TRANSITIONS` and checks them using `next_state()`. Automated tests verify the transitions. | Convergence | No change needed. |
| 7 | The previous models do not specify an endpoint for retrieving a claim by its ID. | `src/api.py` provides GET `/claims/{claim_id}` to retrieve a stored claim. | Divergence | Accept with reason: this additional endpoint supports verification that claims remain stored after restarting the application. |
| 8 | Lab 2 class diagram, ERD and mapping table: Student, Administrator, FoundItem, Claim, ItemHandover and their attributes. | `src/db.py` uses the corresponding plural snake_case table names and column names. `src/service.py` uses `submit_claim()`, and `src/api.py` exposes `POST /claims`. | Convergence | No change needed. |
| 9 | Lab 2 ERD includes `item_handovers` with its foreign keys and attributes. | `src/db.py` does not create the `item_handovers` table because the current UC3 Submit Claim implementation does not use it. | Absence | Accept for this vertical slice: item handovers are outside the scope of UC3 and can be implemented in a later slice. |
| 10 | UC3 main scenario, steps 1–7: select a found item, display its information, submit supporting information, validate the claim, store it as Submitted, request notification and display the result. | `src/service.py` validates the item and supporting information, stores the claim and prints a notification message. `src/api.py` accepts the request and returns the created claim. There is no Web App to display item details or the result. | Absence | Accept for this Lab 5 vertical slice: the API implements the claim submission flow, while the user interface is outside the current implementation scope. |
| 11 | Lab 3 sequence diagram: messages between Student, Web App, API, Database and E-mail Notification Service. | `src/api.py` implements `POST /claims` and `GET /claims/{claim_id}`. `src/service.py` performs database SELECT and INSERT queries. The email notification is simulated with a console print. There is no Web App, `GET /found-items/{id}`, email service callback or notification retry. The additional `GET /claims/{claim_id}` operation is not shown in the sequence diagram. | Partial convergence | Accept for this Lab 5 vertical slice: the main claim submission and database operations are implemented, while the Web App and real email integration are outside the current scope. The additional GET endpoint supports retrieving a created claim. |
| 12 | Lab 3 state machine and state-event table: Claim states, allowed transitions, guards and events. | `src/claims.py` implements the three allowed transitions from Submitted and rejects all other transitions. The BR-2 guard is enforced separately in `src/service.py` and by the partial unique index in `src/db.py`. The function returns the next state but does not update the database. There are no API operations for approving, rejecting or withdrawing claims. | Partial convergence | Accept for this Lab 5 vertical slice: the transition rules are implemented and tested, but persistent state changes and the approve, reject and withdraw operations are outside the current implementation scope. |
| 13 | Lab 4 Container View: Web App (HTML, CSS, JavaScript), API (Python, FastAPI), Database (SQLite) and external E-mail Notification Service. | The API runs with Uvicorn and FastAPI. The SQLite database is created using `src/db.py`. Swagger UI is used to send test requests instead of a separate Web App. The email notification is simulated with a console print; SMTP and the HTTPS webhook are not implemented. | Partial convergence | Accept for this Lab 5 vertical slice: the API and SQLite database use the planned technologies. The Web App and real email integration are outside the current implementation scope. |
| 14 | Lab 1 business rules BR-1 and BR-2, and UC3 preconditions and success guarantee. | BR-1 is not enforced: `src/api.py` accepts `student_id` from the request without authentication or authorization. BR-2 is enforced by the approved-claim check in `src/service.py` and the partial unique index in `src/db.py`. The code checks that the student and found item exist, and that no approved claim exists, but assumes the student is authenticated. It does not verify university identity or a separate item availability status. Supporting information is validated, and the claim is stored as Submitted. Email notification is simulated; retry handling is absent. | Partial convergence | Accept for this Lab 5 vertical slice: BR-2 and the main claim submission requirements are implemented. Authentication, university identity verification and real notification retry handling are outside the current implementation scope and would be required before production use. |

## What the comparison showed

The implementation follows the main UC3 scenario, its important refusal conditions, the Claim state machine rules and the database structure required for the current use case. The comparison confirmed that BR-2 is enforced, while authentication, actual email delivery with retry handling, and persistent claim status transitions are not implemented because they are outside the scope of this vertical slice or are simulated as permitted by the Lab 5 instructions. The `item_handovers` table and the Web App are also deferred, and an additional GET endpoint was introduced to verify persistent data storage.