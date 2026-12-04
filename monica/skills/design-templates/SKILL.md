---
name: design-templates
description: "Help users turn personal CRM needs into useful Monica templates: clarify what to remember, choose the right record model, design sections and fields, and create or adapt the template. Use for requests about custom profiles, record layouts or reusable forms, rather than filling an existing person's fields."
---

# Design templates around the user's needs

Help the user build a record they will actually maintain and consult. Begin
with the questions it should answer, not an exhaustive catalogue of fields.
Follow the user's explicit choices over the design suggestions in this skill.
Respond in their language, even though these instructions are in English.

## Establish the purpose without an interview marathon

Use what the user already provided. For an underspecified request, ask a small
number of consequential questions together, then offer a concrete first proposal:

- Who or what is this record about, and in which situations will it be used?
- What should it help the user remember, decide or do? A realistic example is
  usually more useful than asking which database fields they want.
- What information do they normally know, and what effort will they maintain?
- Are they designing something new, adapting a specific template or replacing
  a layout that is already used? Is the request advice, a draft or a usable result?

Do not ask all these questions if the request already answers them. For a
specific change such as adding one field, inspect the relevant template and
make that change without restarting discovery or redesigning unrelated sections.
For “track everything”, help identify useful situations and propose a focused
starting layout plus optional additions, without imposing a fixed field limit.

## Choose the model before designing the form

- A contact template describes a person's recorded information. Reuse built-in
  identity and existing contact features instead of creating duplicate fields.
- Family and social connections belong in Monica relationships. Use the
  packaged `manage-relationships` skill when actual people need linking. Do not
  introduce text fields for spouse, parent or children as a substitute for links.
- Facts about a distinct non-person record can belong to an entity type and its
  template. Resolve the existing entity type before inventing another one.
- Dated interactions and repeated occurrences usually belong in life events,
  not in endlessly growing profile fields. Tasks and notifications belong in
  reminders; reference prose can belong in Knowledge.
- Things owned and their purchases, loans or maintenance can belong to
  possessions. Their type-specific fields use a different workflow from the
  general template builder. Do not create a new entity type solely because
  the request casually calls an inventory layout a “template”.

Choose according to the intended use, not vocabulary alone. A pet profile, for
example, differs from a record of something owned. Explain a meaningful choice
briefly and clarify if the user's intended representation is still ambiguous.

## Propose a practical layout

Read [design decisions](references/design-decisions.md) when translating needs
into fields, repeated structures, choices or dated history.

Group information by how the user looks for it. Put useful everyday information
first; separate optional detail and collapse secondary sections when helpful.
Each field should answer an actual question or support an action. Avoid
duplicating data already stored elsewhere, speculative sensitive fields and
mandatory answers the user will rarely know.

Offer a compact proposal: purpose, proposed template or type, and a table of
section, field, input kind and reason. Include an example value when it clarifies
the design; label it as an illustration, never a fact about a real person.
Explain important choices such as optional fields, annual dates, repeated rows,
sensitive information and history kept outside the profile. Use ordinary labels,
not internal flags or ids, in the user-facing proposal.

Do not require a separate approval ceremony for every field. If a decision
materially changes the result, show the concrete alternatives and ask that
question. If the user's requirements are already clear, proceed within the
requested scope rather than making them approve the same instructions again.

## Build at the level of action requested

- For ideas, comparison or design advice, deliver the proposal without writes.
- For an explicitly requested draft, build and verify the draft without publishing.
- A clear request to create a usable template authorizes building, verifying
  and publishing that result, subject to the host's tool approval rules. Do not
  stop at an unusable draft merely to ask permission already given.
- For an existing template, respect the requested extent of the change.
  Clarify whether to modify it or make a separate variant only when ambiguous.
  Do not silently remove fields, replace its purpose or reassign existing records.

Before MCP writes, read [Monica implementation](references/monica-workflow.md).
It covers the draft/version lifecycle, field options, shared-section ids and
the distinct life-event and possession configuration paths. Use the live tool
schemas as the final authority. If the desired layout exceeds the exposed
tools, explain the specific gap and offer a supported design or a precise
remaining app step; do not invent a tool or claim the missing step succeeded.

Read existing templates and versions when adapting them or looking for a
starting point. Duplicate a suitable template when a separate variant is
wanted; do not assume “duplicate” means a completely independent set of field
ids. Preserve unrelated work in an already-open draft.

Before publishing, read the resulting layout back. Check field types, labels,
order, repeated children, required fields and choices against the intended
use. For a changed template, inspect the actual diff and any affected version
counts. Distinguish layout changes from migration of existing record values.

## Explain what is ready to use

Report what was designed or saved, the template/type name, draft or published
status, important tradeoffs and any remaining configuration. Do not claim that
publishing also selected a vault default, migrated existing records, created
reminders, filled real data or linked people unless those separate actions were
requested, supported and verified.

For nontrivial designs, walk through one representative record in words to
check usability, without creating a sample contact or inventing personal data.
Offer a sensible next refinement based on that use, not an unsolicited list
of every field Monica supports.

Read [worked examples](references/examples.md) when the user needs help choosing
between a simple profile, a richer design, history and a specialised record type.
