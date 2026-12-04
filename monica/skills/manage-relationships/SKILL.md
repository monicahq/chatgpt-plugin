---
name: manage-relationships
description: "Understand, record and update connections between people in Monica: family, partners, children and other relationships. Use when creating or enriching a contact whose context includes other people, linking existing people, choosing partial versus full contacts, or clarifying a relationship network."
---

# Understand and record relationships

Turn the user's account of people into the intended contacts and relationships.
Preserve who each person is, the meaning and direction of each link, and what
is known versus unresolved. The user's explicit instructions take precedence
over the workflow suggestions below.

## Understand the people before linking them

Extract the people mentioned, the explicit links between them, any relationship
history and whether the user wants records changed or only an explanation.
For a read-only request, inspect existing relationships without adding anything.

When welcoming a new contact in a conversational setup or enriching a profile,
help the user consider their relationship context. If none is given, offer one
optional, neutral question, for example: “Are there any relatives or other
people in their life you would also like to record?” Adapt it to the
conversation; do not assume a spouse, children or a particular family structure.
Do not delay a clear, narrow creation request, repeat questions already answered,
or turn every contact addition into a mandatory family questionnaire. Skip the
question when the user asks for no follow-ups or declines enrichment.

Resolve only ambiguities that affect a proposed link. “Alice is married to Marc
and has a daughter Léa” establishes Alice–Marc and Alice–Léa; it does not establish
Marc–Léa parentage. “Their daughter Léa” can establish both parents when “their”
clearly refers to Alice and Marc. If necessary, ask: “Is Léa also Marc's
daughter?” Save the unambiguous facts while leaving that link unresolved.

Names, surnames, age, gender, an address, membership of a household and friendship
do not establish parentage, marriage, cohabitation or any other unspoken link.
Do not complete a family tree by deduction, including sibling relationships
between people who merely share one recorded parent. Reproduce only the
relationships the user states or asks to record.

## Reuse identities and choose the right kind of contact

1. Resolve the intended vault with `list-vaults`. Both sides of a link must be
   in that same vault. Do not copy a person across vaults or create a substitute
   silently when the existing person is elsewhere.
2. Resolve each mentioned person using returned identifiers and existing links.
   Search `list-contacts` for full contacts and also with `filter: names-only`
   for partial contacts; the default listing excludes partial contacts. Follow
   relevant pagination. Inspect `list-contact-relationships` for already-known
   relatives and use returned `contact_a` / `contact_b` ids.
3. A matching name alone is not proof of identity. Clarify plausible homonyms
   with the information needed to distinguish them. An anonymous placeholder
   is not the same person as every other anonymous placeholder.
4. For a genuinely new principal contact the user asks to add, create a full
   record with `create-contact` unless the user requests otherwise. An incidental
   relative can be a partial contact: enough to remember who they are and link
   them, without adding a full contact to the main directory. Prefer this for
   people mentioned only as relatives; explain the choice in ordinary language.
   Create a full record when the user wants a separate profile for that person.
   Ask if the intended level of tracking is materially unclear; do not require
   a partial/full decision for every plainly incidental mention.
5. With `create-contact-relationship`, pass `other_contact` for an existing
   person, full or partial. Passing `first_name` instead always creates somebody
   new, even if the name matches an existing person. Never combine these modes.
   For a new relative, `creates_record: false` makes them partial; true makes
   them full. An explicit `create-contact` with `is_partial: true` is also
   possible, but do not create the same relative again through the link call.
6. When recording an unnamed relative is requested, the link tool can create
   one without `other_contact` or `first_name`, with `creates_record: false`.
   Do not invent a first name. Respect known counts, but do not invent distinct
   people from an unspecified plural. When the name is later supplied, update
   the existing partial person through its relationship rather than creating
   another person. Promote a partial person with `update-contact-relationship`
   and `creates_record: true` when a full profile is requested; keep their id
   and existing links.

## Write exactly the intended links

- Read `list-relationship-types`, including pagination, to obtain the account's
  actual active types, ids, `role_a`, `role_b` and `is_symmetric`. Choose by
  meaning, not a hardcoded id or assumptions about translated labels. If no
  active type fits, clarify the intended representation instead of silently
  inventing a type or equating spouse, partner, parent and stepparent.
- For a directional type, explicitly set `holds_role_a` according to the
  chosen starting contact. If role_a is parent and the starting contact is
  the parent, use true; when starting from the child, use false. Symmetric
  links have no direction to reverse.
- Check existing links before creating one. One relationship already represents
  both sides: never create a second reverse row. Different genuinely requested
  relationship types between the same people can coexist.
- Keep a map of identities discovered or created during the request. After
  creating a child through one parent's link, read the returned child's id
  from `contact_a` or `contact_b` and reuse it as `other_contact` for the second
  parent. Do not pass the child's first name again.
- Relationship creation starts with a current status and accepts no dates.
  For an explicitly historical relationship, apply `update-contact-relationship`
  with the stated status and any dates actually supplied after creation.
  Updating an existing relationship to ended preserves its history; do not
  delete the person or the link merely because a couple separated. Do not
  fill an unknown start or end date with today's date.
- Respect the server's refusal of self-links, cross-vault links and parentage
  cycles. Clarify conflicting facts rather than changing direction or type to
  bypass a refusal. Do not merge, delete or replace people to force a match.
- Follow the host's approval rules. If a call fails or its outcome is uncertain,
  inspect the current links before retrying; never blindly repeat a creation.

## Verify and explain the result

Read `list-contact-relationships` for the affected people as needed to verify
the requested structure, especially a shared child or a historical change.
Summarize in the user's language:

- which full records and partial people were created or reused;
- which relationships were recorded, with the roles stated naturally;
- which supplied history was preserved;
- which questions or operations remain unresolved.

Say “Marc was added as a relative, without a full profile” rather than exposing
API flags. Do not present an uncreated or unverified link as completed.

For concrete family and identity examples, read [examples](references/examples.md)
when the request involves a shared child, unnamed relative, promotion or separation.
