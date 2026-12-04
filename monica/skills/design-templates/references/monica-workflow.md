# Monica implementation

This reference describes the inspected tools and source. Recheck live schemas
and returned resources during execution; do not send invented parameters.

## General templates: contacts, entities and life-event structures

1. Inspect `list-templates` with pagination and `get-template` to identify the
   intended template and target. For entity templates, resolve the actual type
   with `list-entity-types` / `get-entity-type`. Creating an entity type is a
   separate change, justified only if the requested kind does not already exist.
2. Inspect `list-template-versions` and `get-template-version` for the relevant
   version. A version number is different from its database id. Layout responses
   include pages, section placements, the underlying section identity and fields.
3. Use `create-template` for a new structure, setting `applies_to` to `contact`,
   `entity` or `life_event`; an entity requires the returned `entity_type_id`.
   It starts with a first draft and a supplied page. Creation does not return
   every draft/layout id: inspect versions rather than guessing them.
   Use `duplicate-template` for a separate variant of a suitable existing design;
   the copy starts as a draft and initially references the source's sections.
4. For an existing template, `create-template-draft` returns an already-open
   draft instead of making a second one. Inspect that draft before changing it;
   preserve edits unrelated to the user's request. Never delete it simply to
   obtain a clean starting point.
5. Add sections with `add-template-section`. Supply either a new `name` or an
   existing section's `section_id`, not both. `page_id` must come from the layout;
   omission uses the first page. The current tool set does not expose general
   page creation/reordering tools: do not promise to build a new multi-page
   layout if no suitable tools are available. Use the existing page, suitable
   copied pages or explain the specific app step still needed.
6. Add a field with `create-template-field`, using the section placement's `id`
   from that template version. Do not confuse it with the underlying section's
   UUID (`section_id`, used when reusing a section). Field ids are another
   identity. When a shared or published section is made editable, fields can
   receive new ids. Re-read the draft after that boundary and use returned
   ids or stable field keys to find the intended field again.
7. Creation supports `type`, `label`, optional stable `key`, `value_list_id`,
   relation target/type and `parent_id`. Configure additional properties after
   creation with `update-template-field`: help, placeholder, required/sensitive/
   highlighted/unique/identifying flags, default value, options, validation and
   repetition settings. Do not pass update-only flags to creation.
8. Add a `repeater` parent before its child fields. Use its current field id as
   `parent_id`; nested repeaters are refused. Re-read ids if editing a shared
   section caused cloning. Use `set-template-field-position` and
   `set-template-section-position` for requested ordering; positions start at 1.
9. Read back `get-template-version` and compare the actual layout with the
   requirements. Published versions are frozen. `update-template-field` does
   not expose a field type change; do not fake one by deleting a field and
   creating another without discussing existing data and the requested scope.
10. Publish with `publish-template-version` only within the action requested.
    Provide a meaningful `change_note` on subsequent versions. Publication
    freezes the draft, publishes its draft sections and changes the version
    available for new records. Existing contacts/entities carry their own
    structure-version references: publication alone is not a bulk migration,
    data conversion or assignment of a vault default. Verify the returned
    published status and explain any separate app/configuration work.

## Value lists and advanced settings

Choice fields (`select`, `radio`, `multiselect`) require a real account value
list. Use `list-value-lists` and inspect its choices. Its ids are integers,
unlike template and entity-type UUIDs. Do not reuse an unrelated list merely
because it exists, or pass inline `choices` to `create-template-field`.
The inspected MCP catalogue has no general value-list creation tool. If the
needed list is unavailable, explain the app setup step or offer a text field
as an explicit design alternative. Do not silently substitute the alternative.

The advanced `options`, `validation` and `default_value` parameters are objects,
not permission to invent their internal structure. Use recognised settings
documented by the live server or inspect an existing matching field. For
example, accepted file MIME types use `options.accepted_mime_types` as a list
of valid MIME strings; do not invent upload or validation capabilities.

Sensitivity controls visibility and access policy, not encryption. A date or
recurring-date field can support a reminder, but creating the template field
does not schedule it. Reminder values and notification preferences are separate
record/account operations.

## Life-event types are a distinct authoring path

For “a kind of event with its own questions”, inspect `list-life-event-types`
and `get-life-event-type-fields`. Use `create-life-event-type` in an appropriate
existing category when a new kind is requested, then configure it with
`replace-life-event-type-fields`. A general `life_event` template alone does
not establish that it was assigned to that event type.

This replacement tool accepts `groups` and/or ungrouped `fields`. Each supplied
array replaces its corresponding set; an omitted array keeps it. Read the
existing layout first and preserve unrelated entries. Retain existing field
`key` and group `placement_id` values when modifying them. Inline `choices`
belong to this tool's own field specification, not the general template-field
creation schema. Previously recorded events retain their existing structure;
do not claim to rewrite event history.

## Possession types are not general templates

For inventory, inspect `list-possession-types` / `get-possession-type`. Add a
requested type with `create-possession-type`, then use
`create-possession-field-group` and `create-possession-field` as appropriate.
These tools use `name`, `kind` and possession-specific ids/settings, not general
template `type`/`label` fields or template drafts/publication. Refer to their
live schema for the available kinds and supported changes. Do not apply the
contact-template lifecycle to this path.

## Failures and partial completion

If a write fails or its result is uncertain, inspect the actual draft or layout
before retrying. Avoid duplicate sections or fields. Do not discard an entire
draft to hide a partial failure. Report completed changes and the precise
remaining operation. Remove fields, sections, versions or templates only when
the user's request actually includes that removal, following host approval rules.
