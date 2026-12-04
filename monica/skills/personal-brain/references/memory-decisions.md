# Memory decisions

## Route by meaning, not by the source of the message

| Material | Destination | Preserve the distinction |
| --- | --- | --- |
| Life story, tastes, cultural favourites, friendships, self-description, values and decision principles | `me.md` | The user's narrative and stated meanings, not a psychological diagnosis, résumé or inferred permanent label |
| Writing preferences and examples | `voice.md` | General preference versus a one-off audience requirement; approved text versus assistant-generated suggestions |
| Confirmed personal, family or ownership context | `facts.md`, with reference to relevant Monica records | A concise contextual summary, not an independently maintained duplicate of contact/relationship/possession data |
| A choice the user actually made | `decisions.md` | Date, scope, rationale and alternatives actually supplied; proposals stay proposals |
| A goal and its evolving execution context | The relevant project page | Planned, attempted, completed, failed and cancelled are different states |

One statement may affect several pages, but do not copy the same explanation
everywhere. Keep the canonical rationale in the decision entry and a short
reference in its project page. If the user asks only to save a writing
preference, do not rewrite their biography or create a project as well.

## Facts and corrections

- Attribute facts to an actual user statement or retrieved source. “Confirmed
  by the user” means they stated it, not that the assistant independently proved it.
- Do not use the assistant's earlier output, an illustrative example or a
  project hypothesis as evidence of a true personal fact.
- Distinguish a correction (“I never lived there”) from a change over time
  (“I moved last month”). Remove a false current claim within the authorised
  edit; retain useful dated history only when appropriate to the request.
- If a current statement conflicts with an old note, apply the current explicit
  correction to the requested brain content. A separate structured contact or
  possession update is a separate operation: do it only within the user's
  requested scope. Do not silently leave a contradictory answer as if both
  sources agreed, or claim an automatic sync exists.
- Use an as-of date for changing information when useful. A note's update
  timestamp is not the date every fact in it became true.
- Do not expand “facts about my family” into unsolicited collection of detailed
  sensitive information about relatives. Keep the context needed for the task.

## Voice

Preserve a supplied writing sample faithfully when the user wants it kept.
Record why the user likes or dislikes it when they explain that. Label examples
as preferred or avoided; do not mistake a disliked example for the target voice.
Keep samples separate from the rules inferred from them. Proposed style rules
need to be identified as proposals until the user confirms them or asks the
assistant to derive and store a proposed guide.

For a writing request, follow the current purpose, audience and instructions.
A saved preference for concise wording does not override a present request for
a detailed explanation. Do not update `voice.md` from an ordinary one-off edit
unless the user asks to remember the preference or their standing instruction
covers this learning.

## Decisions

Record the decision in the user's terms. Include the date decided if known,
the situation/scope, rationale, considered alternatives and relevant tradeoffs
only when actually available. If the choice is confirmed now but its historical
date is unknown, use a recorded-on date and say the decision date is unknown.
Never turn “we could use X” into “we decided to use X”.

When a decision changes, keep its earlier rationale and add or link the new
decision, marking the earlier one superseded or reversed as appropriate. Do
not manufacture a reason for changing it. Use stable entry headings or local
labels when needed to refer to entries; those labels are not MCP record ids.

## Projects

One page per actual project, with a useful title that can be resolved through
Knowledge. Distinguish projects with similar names by scope rather than merging
them. A page should let the next session recover:

- the goal and success conditions;
- the last known status and when it was reported;
- what was tried and its observed outcome;
- decisions and the reasons behind them;
- open questions, blockers and the next action.

Do not claim an experiment ran because somebody proposed it, mark tasks done
without evidence, or declare a project stalled because its note is old. When
resuming, report the last recorded status and ask for updates if they matter.
Suggestions for next steps are not user commitments until adopted.

## Persistence boundaries

“Remember this in my brain” authorises a relevant save. A standing instruction
to maintain selected pages can cover later updates, but it does not grant
permission to retain everything, browse unrelated vaults or perform actions
outside the account. A request for an explanation or a draft alone normally
needs no persistent write. Do not store authentication secrets as brain context.

For requests to forget something, inspect the identified note, remove the
requested content while preserving the rest, and verify the saved result.
Do not retain an unwanted detail in an “old facts” section against that request.
Do not claim the edit also erased contact records, backups or chat histories.
