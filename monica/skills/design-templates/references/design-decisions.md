# Design decisions

Use this guidance to translate a purpose into a maintainable form. These are
design choices to explain, not mandatory limits or a fixed questionnaire.

## Keep each fact in the right place

| Need | Useful representation | Avoid |
| --- | --- | --- |
| Know which people are related | Monica contact relationships | Parallel spouse/children text fields that drift from the relationship graph |
| Remember relatively stable preferences | Profile fields, with room for context | Automatically collecting every conceivable preference |
| Remember what happened on a date | A life event with relevant participants | Dinner 1 / Dinner 2 / Dinner 3 profile sections |
| Remember to act | A reminder | A date field presented as an already-scheduled notification |
| Keep a stand-alone body of reference text | A Knowledge note | Claiming that a Knowledge note has a contact link it does not support |
| Track an independently described non-person record | An appropriate entity type and template | Putting unrelated kinds of records in one giant contact template |
| Track ownership, loans, value or upkeep of a thing | Possessions and the appropriate possession type | Recreating an inventory system in contact fields |

Avoid adding fields that merely copy computed or existing information, such as
an age beside a known date of birth, or a manually maintained last-contact date
when the relevant history already provides it. Do not confuse a recorded page
visit with an actual conversation or interaction.

## Match the input to the information

The general template tool currently offers these relevant input types; use
the live schema if it differs:

| Information | Candidate type | Decision to make |
| --- | --- | --- |
| Short description or uncertain vocabulary | `text` | Is a simple answer sufficient? |
| Context, instructions or a nuanced preference | `textarea` | Would forced categories lose important meaning? |
| A measurable quantity | `number` | State its unit in the label or help; do not assume money or automatic conversion |
| A genuine yes/no fact | `boolean` | If “unknown” matters, do not make an unchecked value look like a known no |
| One choice from a stable list | `select` or `radio` | A suitable account value list must actually exist |
| Several independent choices | `multiselect` | Use a real value list and keep room for nuance where needed |
| One occurrence on the calendar | `date` | Does the date describe the record or an event that belongs in history? |
| An annual date such as a birthday | `recurring_date` | Preserve unknown year/month where supported; never substitute a fictional year |
| Email, telephone, URL or postal address | `email`, `phone`, `url`, `address` | Reuse existing fields and label lists before adding copies |
| Several items with the same small set of attributes | `repeater` with child fields | Keep siblings together as one item; no nested repeaters |
| A link to a person or another record | `relation` with an appropriate target | A relation field is not automatically a family relationship or an inverse graph link |
| A document or visual | `file` or `image` | Separate designing an upload field from actually transferring a file |

Presentation fields such as `heading`, `help` and `divider` do not store values.
Do not mark them required or treat them as answers. Additional types such as
`duration` and `avatar` exist; propose them only when the use case needs them
and their current editing semantics are clear.

## Defaults, constraints and privacy

- Keep most personal-profile fields optional unless their absence makes the
  intended workflow impossible. A sparse but usable record is better than a
  form that forces guessed answers.
- Use defaults for genuine defaults, not unknown facts. Do not prefill personal
  status, medical details, dates or preferences based on assumptions.
- Highlight fields the user repeatedly needs at a glance. Avoid highlighting
  everything or making the whole record visually urgent.
- Use uniqueness only for a true unique identifier in the relevant domain.
  Two people can share a name, address or other ordinary personal detail.
- Only add sensitive information when it serves the requested purpose. Explain
  that a sensitive-field setting changes visibility/access; it does not encrypt
  the value or guarantee an assistant can never read it.
- Prefer clear field labels, units and short help over complicated validation.
  Use only settings actually supported by the server; an arbitrary JSON object
  accepted by a schema does not establish that the app implements its keys.

## Keep the record pleasant to maintain

Group fields around a situation: preparing a meal, contacting someone, handing
over pet care or identifying an object. A repeated group should describe one
repeatable thing, not a pile of unrelated optional fields. If a value changes
often and past states matter, propose history rather than overwriting the only
copy of the previous state.

Start with a useful core and explain optional extensions. This is a way to
reduce maintenance, not a requirement to keep every template below a particular
number of fields or sections. Respect users who explicitly want a detailed form.
