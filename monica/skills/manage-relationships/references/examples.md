# Relationship examples

These examples explain decisions, not tool responses or pre-existing records.
Use actual ids and the types exposed by the connected account. The identifiers
below are symbolic labels, never values to send to MCP.

## Two parents, one child

User: “Add Alice Martin. She is married to Marc, and their daughter is called Léa.
I only want to keep Marc and Léa as related people, without full profiles.”

- Resolve the vault and search for all three people, including partial contacts.
- Create Alice's full record only if a matching identity does not already exist.
- Reuse Marc or create him once as a partial person through the spouse link.
- Reuse Léa or create her once as a partial person through Alice's parent–child
  link. Save the returned child id.
- Link Marc to that exact same child id; do not pass `first_name: Léa` again.
- Each requested link exists once. Do not create reverse spouse or child rows.
- Explain that Marc and Léa are linked people without full profiles.

If the user instead says “she has a daughter called Léa”, record Alice's parentage and
clarify Marc's parentage if the user wants that resolved. Being Alice's spouse
does not make Marc the parent.

## The relative is already partial

User: “Alice's daughter, Léa, is also Marc's daughter.”

An ordinary contact listing may return no Léa. Inspect Alice's relationships
and search `filter: names-only`; use the partial child's existing id in
Marc's new parent–child relationship. Do not create another Léa because she
is absent from the main directory. If several Léas plausibly match, clarify.

## Full profile requested later

User: “Now give Marc, Alice's husband, a full profile.”

Find Alice's spouse relationship and its existing partial Marc. Call
`update-contact-relationship` with that relationship and `creates_record: true`.
The existing person becomes full without losing their links; do not create a
new Marc and duplicate or transfer the relationships.

## A relative whose name is unknown

User: “Record that Alice has a sister, but I do not know her first name.”

Create a partial person through the appropriate sibling link without inventing
a name. Later, “her sister's name is Emma” should update that partial identity,
after disambiguation if there are several sisters. An unnamed relative of
another contact is not a match merely because both lack names.

## The direction is from the child

User: “On Léa's profile, add Alice as her mother.”

With a parent–child type whose `role_a` is parent, starting from Léa requires
`holds_role_a: false`, with Alice as `other_contact`. Starting from Alice
would require true. Check for an existing link first; never create both forms.

## A separation is a historical change

User: “Alice and Marc have been separated since October 12, 2026.”

Find their existing couple relationship, then mark it ended with
`ended_on: 2026-10-12`. Do not delete either person or remove parent–child
links. Do not set an unknown start date. If the account has different marriage
and partnership types, use the relationship the user is actually referring to.

## Sparse creation and user boundaries

User: “Just add Alice Martin. Do not ask me any questions.”

Create the requested record in the known intended vault without asking about
a spouse or children. Do not manufacture relationship information. For an
open-ended introduction instead, one optional question about people the user
wants to remember can be useful after the clear part of the request is saved.
