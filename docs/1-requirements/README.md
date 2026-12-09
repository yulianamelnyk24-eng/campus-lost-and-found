# Lab 1 — Requirements

## Use case diagram

![Use case diagram](use-case-diagram.svg)

Source: [use-case-diagram.puml](use-case-diagram.puml)

| Actor | Kind | What they want from the system |
|---|---|---|
| **Student** | primary, a person | Browse found items, report found items and submit or withdraw claims to recover lost belongings. |
| **Administrator** | primary, a person | Review submitted claims, approve or reject them and manage the return of found items. |
| **E-mail Notification Service** | supporting, an external system | Send e-mail notifications to students and administrators about claim submissions and decisions. |

## Use case specification: UC3 Submit Claim

| Field | Content |
|---|---|
| **Primary actor** | Student |
| **Level** | user goal |
| **Precondition** | The student is authenticated and the found item is available in the system. |
| **Success guarantee** | A claim with the status Submitted is stored in the system and a notification for the administrator is requested from the E-mail Notification Service. |

**Main success scenario**

1. Student selects a found item that they believe belongs to them.
2. System displays the item's information and requests details to support the claim.
3. Student provides information explaining why the item belongs to them and submits the claim.
4. System validates the submitted information and checks that the found item does not already have an approved claim.
5. System stores the claim with the status Submitted and requests the E-mail Notification Service to notify the administrator.

**Extensions**

- **3a.** The student does not provide the required claim information:  
  System informs the student that some information is missing and asks them to complete it. The use case continues at step 3.

- **4a.** The found item already has an approved claim:  
  System informs the student that the item is no longer available for another approved claim. The use case ends without creating a new claim.

- **5a.** The E-mail Notification Service is unavailable:  
  System keeps the submitted claim with the status Submitted. The notification is not delivered at this moment. The use case ends.

**Words used above.**

- **Found item:** An item reported in the system as found on university campus.
- **Claim:** A student's request to verify ownership of a found item and recover it.
- **Submitted:** The initial status of a claim after it has been successfully created.
- **Approved:** A claim accepted by the administrator.
- **Rejected:** A claim declined by the administrator.
- **Withdrawn:** A claim cancelled by the student before it is approved or rejected.