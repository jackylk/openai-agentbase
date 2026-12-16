"""Build a deterministic plugin archive from a fixed list of public files."""
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root = Path(__file__).resolve().parent
manifest = '.codex-plugin/plugin.json'
plugin = json.loads((root / manifest).read_text())
mcp = json.loads((root / '.mcp.json').read_text())
base = 'https://agentbase.vip'
assert plugin['mcpServers'] == './.mcp.json' and plugin['skills'] == './skills/'
assert mcp == {'mcpServers': {'agentbase': {
    'url': base + '/mcp/context',
    'extensions': {'com.openai': {'auth': {
        'type': 'oauth', 'client': {'mode': 'dcr'},
        'authorizationUrl': base + '/oauth/authorize',
        'registrationUrl': base + '/oauth/register',
        'tokenUrl': base + '/oauth/token'
    }}}
}}}
files = [manifest, '.mcp.json', 'skills/agentbase/SKILL.md', 'assets/icon.png']
out = root / ('agentbase-' + plugin['version'] + '.zip')
with ZipFile(out, 'w') as archive:
    for name in files:
        path = root / name
        assert path.resolve() == path and path.stat().st_size
        archive.writestr(ZipInfo(name), path.read_bytes(), compress_type=ZIP_DEFLATED)
with ZipFile(out) as archive:
    assert archive.namelist() == files and archive.testzip() is None
print(hashlib.sha256(out.read_bytes()).hexdigest(), out.name)
