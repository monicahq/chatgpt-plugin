# Monica ChatGPT plugin

Official source package for the Monica ChatGPT plugin, maintained by [Monica](https://monicahq.com).

The plugin connects ChatGPT to the hosted Monica service at `https://my.monicahq.com/mcp`. It helps users manage personal knowledge, relationships, custom records, reminders and belongings through conversation.

This repository contains the package source and review materials. The package is being prepared for public review; this repository does not imply approval or publication in the ChatGPT directory. Claude packaging is not included here.

## Included workflows

- **manage-data**: routine personal data operations.
- **manage-relationships**: resolve people, reuse full or partial contacts, and maintain relationship links without duplicate identities.
- **design-templates**: translate a user's needs into useful templates and custom record structures.
- **personal-brain**: build and maintain personal context in Knowledge, including life stories, tastes, writing preferences, facts, decisions and project notes.

The personal-brain workflow recommends notes named `me.md`, `voice.md`, `facts.md` and `decisions.md`, plus one note per project. These are Knowledge notes, not a mounted filesystem. Saved context is retrieved when needed; it is not automatically injected into every conversation.

## Repository layout

```text
monica/
  plugin.json          # Listing, review cases and publication metadata
  mcp.json             # Hosted MCP connection and OAuth configuration
  assets/              # Current light and dark icons
  skills/              # English instructions, references and starter templates
build.py               # Build and inspect the submission ZIP
validation/            # Optional JSON Schema and YAML validation
REVIEW.md              # Review fixtures, expected behavior and test status
VIDEO_WALKTHROUGH.md    # Eight-case demonstration script
VALIDATION.md          # Scope and limitations of local checks
sources/               # Earlier vector artwork; not the current PNG source
icons-preview.png      # Earlier preview; current icons are in monica/assets/
```

Review working documents retain their original French notes. Packaged skill instructions and examples are in English.

## Build the submission ZIP

Python 3.10 or newer is required. The build script uses only the Python standard library.

```sh
git clone https://github.com/monicahq/chatgpt-plugin.git
cd chatgpt-plugin
python3 build.py
```

Run the build from the repository root. For the current manifest version, it creates `monica-0.1.0-draft.zip` beside `build.py`. The filename follows the version in `monica/plugin.json`.

**Generated ZIPs are ignored by Git and are not committed.** Rebuild after editing any packaged file. The archive contains the contents of `monica/` at its root, including `plugin.json` and `mcp.json`; it does not contain the repository's working documents, validation scripts or artwork sources.

The builder checks package structure, metadata limits, OAuth configuration, icons, local skill references and archive contents. It excludes macOS `.DS_Store` files and inspects the generated archive. Building does not upload, deploy, submit or publish anything.

## Run additional validation

Create an isolated environment and install the optional validation dependencies:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install jsonschema PyYAML
python3 build.py
.venv/bin/python validation/validate.py
```

The validator checks the portable plugin schema, parses skill and dependency YAML, and compares the ZIP with the package source. The bundled portable MCP schema does not accept OpenAI's documented server authentication extension: the validator checks the transport projection and the expected OAuth configuration separately. It does not claim full MCP schema or portal validation. See [VALIDATION.md](VALIDATION.md) for the limits of these checks.

## Hosted connection

- MCP endpoint: `https://my.monicahq.com/mcp`
- Transport: Streamable HTTP
- Authentication: OAuth with Dynamic Client Registration
- Authorization: `https://my.monicahq.com/oauth/authorize`
- Token endpoint: `https://my.monicahq.com/oauth/token`
- Registration: `https://my.monicahq.com/oauth/register`
- Scope: `mcp:use`

A Monica account with MCP access enabled is required. The connection can act across the account's authorized vaults. This package targets the hosted service, rather than arbitrary self-hosted Monica instances. It manages data and does not purchase goods, process payments or transfer money.

## Review and submission

The manifest includes five positive cases, three negative cases, release notes, all available countries, and the [recorded demonstration](https://youtu.be/VGLVnYKr_Ck). A supplied video is not evidence that every review case has passed; preserve actual test outcomes in the review documents.

1. Build the ZIP and run the local checks.
2. Upload it to the existing Monica draft in the [OpenAI Plugins portal](https://platform.openai.com/plugins).
3. Verify imported listing details, icons, skills, cases and the recording URL.
4. Complete domain verification, OAuth connection and the live tool scans; resolve required findings.
5. Run the cases against the saved version using the dedicated test account.
6. Enter reviewer credentials only in the portal's secure fields, complete the attestations and submit for review.
7. Publish the approved version when ready.

Keep passwords, access tokens, client secrets and reviewer credentials out of the repository and generated ZIP. See [REVIEW.md](REVIEW.md), [VIDEO_WALKTHROUGH.md](VIDEO_WALKTHROUGH.md), and the [official submission guide](https://developers.openai.com/plugins/deploy/submission).

## Links

- [Website](https://monicahq.com/)
- [Support](https://monicahq.com/en/support/)
- [Terms](https://monicahq.com/en/terms/)
- [Privacy](https://monicahq.com/en/privacy/)
- Contact: support@monicahq.com
