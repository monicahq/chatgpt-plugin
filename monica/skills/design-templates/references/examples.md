# Worked design examples

These are starting proposals, not mandatory templates or stored personal data.
Adjust them to the user's stated priorities and available Monica capabilities.

## Friends: remember what makes invitations thoughtful

User: “Help me make a template for friends. I want to host them more easily
and stop forgetting the little things they tell me.”

Ask for a useful example if needed: meal planning, gift ideas or conversation
preparation. Propose sections tied to those situations, for example:

| Section | Candidate field | Kind and reason |
| --- | --- | --- |
| Inviting them | Food preferences and restrictions | Optional long text; preserves nuance rather than conflating taste with an allergy |
| Inviting them | Preferred way to get in touch | Text, or an appropriate existing list if available |
| Things they enjoy | Interests | Optional text initially; structured choices only if the user wants consistent filtering |
| Things they enjoy | Gift ideas | Optional long text, without turning a suggestion into a commitment |

Inspect the chosen base template before duplicating identity, birthday or
contact details. Keep partners and children in relationships. Keep the details
of a particular dinner in a life event and a follow-up action in a reminder.
Do not add a required marriage status, children count or relationship rating
as an unsolicited part of the design. If the user wants a richer portrait,
expand according to their actual questions rather than capping the field count.

For an advice-only request, show the proposal without creating anything.

## A pet profile used by someone providing care

User: “Create a usable template for my dogs that a friend can consult when
looking after them: food, medication instructions I provide, vet and habits.”

Resolve the existing animal entity type and templates first. A possible design:

- Identity: species/breed and birth date where useful, reusing existing fields.
- Daily care: feeding instructions, routine and relevant behaviour notes.
- Care contacts: veterinarian information or a suitable record link.
- Current medication instructions: a repeated group if there are several
  medications with the same small set of attributes, using the user's supplied
  wording and units. Do not invent treatment or dosage advice.

Keep fields optional when the owner might not have the answer. Ask whether
past vet visits matter; put them in event history instead of adding Visit 1,
Visit 2 and Visit 3 sections. Explain that a record link is not a family link.
If recurring dates or a reminder are requested, separate designing the field
from scheduling an actual reminder. Creating the template does not give the
friend access to the account or constitute sharing it with them.

Since the user explicitly requested a usable template, build, verify and
publish within that scope, subject to tool approvals. Do not make a real dog
record or share anything unless separately requested.

## Adapt an existing design without replacing somebody's draft

User: “Add a Hobbies section with a description and the date they started
to my existing Friends template. Leave the rest alone.”

Identify the template, read its versions and any existing draft. Do not run
a broad needs interview. A text/textarea field and a one-time date may meet
the request; if the user wants several hobbies, clarify or propose a repeater
because it changes the structure of the request.

Use the existing draft without discarding unrelated work. Add only the requested
section and fields, configure details through the supported update tool, read
back the layout and publish if the request calls for a usable update. Re-read
field ids when a section was cloned for editing. Explain version status and
do not promise every existing contact has automatically moved to it.

## “I need a template for every dinner”

Clarify whether the user means a reusable type of life event. A dinner date,
participants and what happened normally describe an occurrence, not a contact
profile. Reuse an existing event type if appropriate. For custom questions,
inspect its current fields and use the event-type field workflow. Preserve
existing fields and groups when sending replacement arrays. Do not create a
general life-event template and claim it was automatically attached to the type.

## “A template for my bicycle collection”

If the need is ownership, purchase information, loans and maintenance, inspect
the possession model and existing types. Design type-specific bicycle fields
there, using possession field kinds rather than the general template builder.
Do not create a new “Bicycle” entity type merely to follow the word “template”.

## A choice list the server cannot create

User: “Use a dropdown with my three custom categories.”

Inspect actual account lists. If the requested choices are absent and no
value-list creation tool is exposed, explain exactly what must be created
in the app. Offer a text field as an alternative only if the user accepts it.
Do not use the gender list, send an invented inline `choices` parameter or
claim that the custom dropdown was created.

## Existing data and a field-type change

User: “Turn the current free-text birthday field into a proper annual date
for every existing contact.”

This involves both schema design and possible data conversion. Inspect the
actual template/version and available change tools. The general update field
tool does not change a field's type, and publishing a draft is not a bulk
migration. Offer a concrete staged plan that preserves the source data and
identify any unsupported migration step before promising the requested result.
Do not delete and recreate the old field as a silent substitute for conversion.
