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

<!-- Copy the block above for Lab 2, Lab 3, Lab 4 and Lab 5. -->
