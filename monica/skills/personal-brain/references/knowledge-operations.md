# Knowledge operations

## Find before creating

- Resolve the vault with `list-vaults`. Knowledge is vault-scoped; do not mix
  personal and shared/organisation context across vaults without the user's intent.
- `list-knowledge` returns folders and their note/list ids and titles, not full
  note bodies. Read the relevant note with `get-knowledge-note`.
- `search-knowledge` searches titles, text, descriptions and list cells for all
  supplied words, allowing case/accent differences and a typing mistake. Its
  query needs at least two letters or digits. Search results can identify
  either notes or lists; read them with the appropriate tool, not interchangeably.
- Prefer existing equivalent notes or folders over creating a new brain on
  every invocation. Identical titles are not unique ids; clarify ambiguous
  personal profiles or projects using the folder and actual content.

## Represent the suggested files honestly

Use `create-knowledge-folder` for missing requested folders and retain their
returned ids. Folders are not nested. A convenient layout is a `Personal brain`
folder for the four core notes and a separate `Projects` folder for project pages.
Follow the user's existing layout when suitable; the names are conventions,
not reserved locations the server recognises.

Use `create-knowledge-note` with `title`, Markdown `body` and the real
`folder_id`. Without a folder, the server uses the vault's first folder or
creates General. Be explicit when the user intends a particular destination.
Titles such as `me.md` are ordinary note titles: no file is mounted, exported
or automatically injected into the assistant by creating one.

Knowledge notes have no typed relationships to contacts, possessions or other
notes. Ordinary Markdown may mention a record or use its actual returned web
URL, but that does not establish a synchronised reference or graph edge. Reuse
returned `links.web` values where available; do not construct pretend paths
such as `projects/my-project.md` as if the host could resolve them automatically.

## Safe read–modify–write

1. Retrieve the whole target note with `get-knowledge-note`.
2. Determine the smallest semantic change the user requested and compose the
   complete revised body, preserving unrelated sections, quotations and history.
3. If the earlier snapshot may be stale, retrieve the latest note again and
   reconcile the change against that content before sending it. The exposed
   tool has no conditional version, lock or atomic patch parameter; do not
   invent one or promise race-free merging.
4. Call `update-knowledge-note` with the actual vault/note ids and full new
   body. Omit an unchanged title or folder. A supplied body replaces all text;
   an empty body clears it. There is no append or heading-patch operation.
5. Read the note back, verify the requested change and relevant preserved
   content, then report what was actually saved.

For a folder-only move, omit the body rather than rebuilding it unnecessarily.
A note cannot be moved to a folder in another vault through this operation.
Use the actual supported folder-update tool for a requested rename/order change,
not guessed file operations.

If several notes need updating, perform and verify each within the user's
scope. A partial failure is partial completion; the tools do not expose an
all-notes transaction or rollback. After an uncertain creation or update,
inspect the actual state before retrying to avoid duplicates or repeated entries.

The inspected service limits note titles to 255 characters and bodies to
200,000 characters. Keep brain pages concise enough to retrieve and use;
split genuinely distinct projects or long histories when needed, preserving
the user's organisation and explaining any proposed restructuring.

## Report persistence precisely

Use “Saved your preference in voice.md” only after successful readback.
If permission, authentication or the write fails, explain that it was not
saved or could not be verified. Do not substitute a promise of future memory.
Consulting or maintaining this Knowledge does not itself enable background
updates, timed reminders, access sharing or permanent model memory.
