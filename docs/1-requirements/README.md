# Lab 1 — Requirements

## Use case diagram

![Use case diagram](use-case-diagram.svg)

Source: [use-case-diagram.puml](use-case-diagram.puml)

| Actor | Kind | What they want from the system |
|---|---|---|
| **Student** | primary, a person | Browse found items, report found items and submit or withdraw claims to recover lost belongings. |
| **Administrator** | primary, a person | Review submitted claims, approve or reject them and record the handover of found items to their owners. |
| **E-mail Notification Service** | supporting, an external system | Send e-mail notifications to students and administrators about claim submissions and decisions. |

## Use case specification: UC3 Submit Claim

| Field | Content |
|---|---|
| **Primary actor** | Student |
| **Level** | user goal |
| **Precondition** | The student is authenticated and the found item is available in the system. |
| **Success guarantee** | A claim with the status Submitted is stored in the system for the selected found item. A notification for the administrator is requested from the E-mail Notification Service. |

**Main success scenario**

1. Student selects a found item they believe belongs to them.
2. System displays the item's description and available information.
3. Student provides information supporting their ownership of the item and submits the claim.
4. System checks that the required information is provided and that the found item does not already have an approved claim.
5. System stores the claim with the status Submitted.
6. System requests the E-mail Notification Service to notify the administrator about the new claim.
7. System displays the submitted claim and its current status to the student.

**Extensions**

- **3a.** The student does not provide the required information: System informs the student that information is missing and asks them to complete it. The use case continues at step 3.

- **4a.** The found item already has an approved claim: System informs the student that the item is no longer available for another approved claim. The use case ends without creating a new claim.

- **6a.** The E-mail Notification Service is unavailable: System keeps the claim with the status Submitted and schedules the notification for a later attempt. The use case continues at step 7.

**Words used above.**

- **Found item:** An item reported in the system as found on university campus.
- **Claim:** A student's request to verify ownership of a found item and recover it.
- **Submitted:** The initial status of a claim after it has been successfully created.
- **Approved:** A claim accepted by the administrator.
- **Rejected:** A claim declined by the administrator.
- **Withdrawn:** A claim cancelled by the student before it is approved or rejected.