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

**What the comparison showed.** The implementation follows the main UC3 scenario, its important refusal conditions and the Claim state machine. Authentication and actual email delivery with retry handling are not implemented because they are outside the scope of this vertical slice or are simulated as permitted by the Lab 5 instructions. An additional GET endpoint was introduced to verify persistent data storage.
