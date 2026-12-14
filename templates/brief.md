# Brief: <TASK-ID>

The control tower copies this whole table into the hand-off prompt and replaces every value. Keep all 14 rows in this order; write `unknown` or `none` instead of deleting a row, leaving it empty, or guessing. For long briefs, save the filled table as a file and pass only its path plus "This file is the brief."

| Field | Value |
|---|---|
| Task ID | `RES-0001` (prefix by team, any scheme you like) |
| Team | researcher / writer / builder |
| User request (verbatim) | the user's own words, unedited |
| Deliverable | what file or answer comes back, in what format |
| Inputs | files or URLs to use, with paths |
| Scope | what to do |
| Out of scope | what not to touch |
| Protected text | sentences the user wrote or edited, copied exactly, or `none` |
| Done when | checkable success criteria |
| How to verify | the command, count, or check the team must run and report |
| Output path | where to save the deliverable |
| Progress file | where to checkpoint multi-step work, or `none` for one-step tasks |
| If blocked | who owns what might be missing (user, another team, a tool) |
| Next hand-off | the team that receives this result, or `control tower` |

Return format: end with the result contract JSON from your agent file.
