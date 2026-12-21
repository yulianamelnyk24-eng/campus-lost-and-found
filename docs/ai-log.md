# AI log

One short entry per lab — a few honest lines are enough.
If you did not use AI in a lab, write one line instead: "Lab 2 — AI not used."
Never give an AI tool passwords, keys or other people's personal data.

## Lab 1 — TODO: 09.12

| | |
|---|---|
| **Tool**  ChatGPT
| **What I asked**I provided the use-case-diagram.puml file and the specification of UC3 Submit Claim from docs/1-requirements/README.md. I asked ChatGPT to review the use case model without rewriting it. The prompt asked to check actor roles, use case names, system boundaries, specification steps, extensions, missing failure cases, and consistency between the diagram and specification. My own version was committed before the review.
| **What I accepted** I accepted the finding that Manage Item Return was too broad and did not clearly describe a specific administrator goal. I decided to rename it to Record Item Handover, because this more precisely describes the administrator's action of recording the handover of a found item to its owner. I also accepted the recommendation to clarify the notification retry behavior when the E-mail Notification Service is unavailable.
| **What I rejected, and why** I rejected the suggestion to add another extension for an unavailable found item because extension 4a already covers the case when the item has an approved claim. Adding another extension without a clearly defined additional business rule would duplicate or invent requirements. I also rejected changing the E-mail Notification Service from a supporting actor because it does not initiate use cases; it only sends notifications requested by the system.

## Lab 2 — TODO: 09.12
| | |
|---|---|
| **Tool**  ChatGPT
|**What I asked**Review my Class diagram and ERD for Lab 2 according to the assignment requirements. Check the classes, attributes, associations, multiplicities, ERD relationships, and mapping between the diagrams.
| **What I accepted**I accepted the clarification that claims.administrator_id should be nullable because a claim may not yet have been reviewed. I also clarified that the administrator who records an item handover may differ from the administrator who reviews the claim.
| **What I rejected, and why*I rejected suggestions to add extra classes such as Notification or AuditLog because they are not required by the current use cases. I kept the existing domain model because it already represents the system's main concepts and relationships.

## Lab 3 — AI review: 09.12

| | |
|---|---|
| **Tool** | ChatGPT |
| **What I asked** | Review my sequence diagram, state machine, state-event table and test cases against the Lab 1 use case specification and Lab 2 class diagram. Check consistency, missing messages, state reachability, empty or inconsistent table cells, and possible dangerous event combinations. |
| **What I accepted** | Corrected finding F1: a Claim cannot be withdrawn after approval because Lab 1 defines Withdrawn as a claim cancelled before approval or rejection. Identified concurrent approval of claims for the same found item as a risk and retained the partial unique index from Lab 2 as the database-level protection. Also noted possible conflicts between simultaneous approval and withdrawal, and duplicate notification retry tasks. |
| **What I rejected, and why** | I did not change the sequence diagram or state machine because the review found no critical structural problems. The additional concurrency and notification scenarios were treated as implementation risks for Lab 5, not as reasons to add new states or transitions. |

## Lab 4 — AI review: 21.12

| Tool | What I asked | What I accepted | What I rejected, and why |
|---|---|---|---|
| ChatGPT | Review my Structurizr DSL model, C4 views and ADR-001 against the use case and sequence diagrams. | I clarified that the API handles business rules and validates requests, while the Database enforces data integrity constraints, including BR-2. I also checked the terminology for item handover across the diagrams. | I rejected suggestions to add more containers, such as a message broker, cache or API gateway, because the existing Web App, API and Database are sufficient for this project. Additional containers would increase deployment and maintenance complexity without a clear requirement. |

## Lab 5 — AI consistency review

| | |
|---|---|
| **Tool** | ChatGPT |
| **What I asked** | I asked ChatGPT to compare the Campus Lost & Found models and implementation for consistency, following the Lab 5 Step 9 instructions. |
| **What I accepted** | The review identified differences between the state-event table and the implementation: the table previously used `ignore` for some invalid transitions, while the code rejects all invalid transitions. I updated the Lab 3 table to match the implementation. The review also identified that the sequence diagram did not include `student_id` in the POST request, although the API requires it. I updated the diagram and its Step 3 mapping. |
| **Accepted implementation limitations** | The email notification is simulated with a console message rather than sent asynchronously. The `GET /found-items/{id}` endpoint shown in the sequence diagram is not implemented. The Web App shown in the C4 model is not part of the current implementation. These differences are accepted as limitations of the current vertical slice and are documented in the Lab 5 comparison table. |
| **Accepted divergence** | The implementation contains an additional `GET /claims/{claim_id}` endpoint that is not included in the earlier models. It is retained as an additional verification endpoint. |
| **What I rejected, and why** | I did not treat the missing Web App, real email integration, or additional endpoint as reasons to redesign the current implementation. They are documented scope differences, not changes required for the current vertical slice. I did not include findings without evidence from both the model and the code. |
| **Follow-up decisions** | The state-event table and sequence diagram were updated to match the implementation. The remaining accepted differences were kept and documented in the Lab 5 comparison table. |