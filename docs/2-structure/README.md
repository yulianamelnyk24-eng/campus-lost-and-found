
# Lab 2 — Structure and data

## Class diagram (domain model)

```mermaid

classDiagram
    direction LR

    class Student {
        name
        universityEmail
    }

    class Administrator {
        name
        universityEmail
    }

    class FoundItem {
        description
    }

    class Claim {
        supportingInformation
        status : ClaimStatus
    }

    class ItemHandover {
        handoverDate
    }

    class ClaimStatus {
        <<enumeration>>
        Submitted
        Approved
        Rejected
        Withdrawn
    }

    Student "1" -- "0..*" FoundItem : reports
    Student "1" -- "0..*" Claim : submits
    FoundItem "1" -- "0..*" Claim : is for
    Administrator "0..1" -- "0..*" Claim : reviews
    Administrator "1" -- "0..*" ItemHandover : records
    Claim "1" -- "0..1" ItemHandover : results in

    Claim ..> ClaimStatus : uses

```


How to read it:

- One Student can report zero or many FoundItems; each FoundItem is reported by exactly one Student.
- One Student can submit zero or many Claims; each Claim is submitted by exactly one Student.
- One FoundItem can have zero or many Claims; each Claim is for exactly one FoundItem.
- One Administrator can review zero or many Claims; each Claim is reviewed by zero or one Administrator.
- One Administrator can record zero or many ItemHandovers; each ItemHandover is recorded by exactly one Administrator.
- One Claim can result in zero or one ItemHandover; each ItemHandover belongs to exactly one Claim.


A rule that the diagram cannot show: _TODO (if you have one)_

## ERD

```mermaid
erDiagram
    first_classes ||--o{ second_classes : verb
    first_classes {
        integer id PK
        text attribute_one
        text attribute_two
    }
    second_classes {
        integer id PK
        integer first_class_id FK
        text attribute_one
        text status
    }
```

## From the class diagram to the ERD

| In the class diagram | In the ERD | Rule used |
|---|---|---|
| class `FirstClass` | table `first_classes` | a class becomes a table; its name is plural and lower-case |
| `FirstClass "1" -- "0..*" SecondClass` | `second_classes.first_class_id` FK | one-to-many: the foreign key is on the "many" side |
| _TODO_ | | |
| _TODO_ | | |

**A rule the ERD cannot express — and where it will be enforced:**

- _TODO_
