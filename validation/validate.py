"""Optional JSON Schema/YAML checks: requires jsonschema and PyYAML."""
from pathlib import Path
import copy
import json
import zipfile
from jsonschema import Draft202012Validator
import yaml

root = Path(__file__).resolve().parents[1]
package = root / 'monica'
plugin = json.loads((package / 'plugin.json').read_text())
mcp = json.loads((package / 'mcp.json').read_text())
plugin_schema = json.loads((root / 'validation/plugin.schema.json').read_text())
mcp_schema = json.loads((root / 'validation/mcp.schema.json').read_text())
Draft202012Validator.check_schema(plugin_schema)
Draft202012Validator.check_schema(mcp_schema)
Draft202012Validator(plugin_schema).validate(plugin)
print('plugin.json: published portable JSON Schema passed.')
errors = list(Draft202012Validator(mcp_schema).iter_errors(mcp))
if errors:
    # The published schema still lacks the server-level OpenAI extension that
    # OpenAI explicitly documents for OAuth. Do not silently remove auth.
    assert 'extensions' not in mcp_schema['$defs']['streamableHttpServer']['properties']
    projected = copy.deepcopy(mcp)
    for server in projected['mcpServers'].values():
        auth = server.pop('extensions')['com.openai']['auth']
        assert auth == {'type': 'oauth', 'client': {'mode': 'dcr'}, 'baseScopes': ['mcp:use'], 'authorizationUrl': 'https://my.monicahq.com/oauth/authorize', 'tokenUrl': 'https://my.monicahq.com/oauth/token', 'registrationUrl': 'https://my.monicahq.com/oauth/register'}
    Draft202012Validator(mcp_schema).validate(projected)
    print('mcp.json: transport projection passed; OAuth fields match OpenAI documentation.')
    print('LIMIT: the published MCP schema rejects server extensions; full MCP/portal validation is outstanding.')
else:
    print('mcp.json: published portable JSON Schema passed.')
for path in (package / 'skills').glob('*/SKILL.md'):
    front = path.read_text().split('---', 2)[1]
    metadata = yaml.safe_load(front)
    assert metadata['name'] == path.parent.name
    assert isinstance(metadata['description'], str) and metadata['description'].strip()
    print('Skill YAML parsed:', metadata['name'])
for path in (package / 'skills').glob('*/agents/openai.yaml'):
    metadata = yaml.safe_load(path.read_text())
    for dependency in metadata['dependencies']['tools']:
        assert dependency['type'] == 'mcp'
        assert dependency['transport'] == 'streamable_http'
        assert dependency['url'] == mcp['mcpServers'][dependency['value']]['url']
    print('MCP dependency YAML parsed:', path.relative_to(package))
archive = root / ('monica-' + plugin['version'] + '-draft.zip')
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    Draft202012Validator(plugin_schema).validate(json.loads(z.read('plugin.json')))
    assert json.loads(z.read('mcp.json')) == mcp
    for name in z.namelist():
        assert z.read(name) == (package / name).read_bytes()
    assert set(z.namelist()) == {p.relative_to(package).as_posix() for p in package.rglob('*') if p.is_file() and p.name != '.DS_Store'}
    print('Final archive contents and JSON verified:', len(z.namelist()), 'files.')
