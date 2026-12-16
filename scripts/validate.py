"""Validate inherited issue forms and local Markdown links."""
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
import yaml

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []
forms = ROOT / '.github/ISSUE_TEMPLATE'
for path in sorted((ROOT / '.github').rglob('*.yml')):
    try:
        document = yaml.safe_load(path.read_text())
    except yaml.YAMLError as error:
        errors.append(f'{path.relative_to(ROOT)}: {error}')
        continue
    if path.parent != forms:
        continue
    if not isinstance(document, dict):
        errors.append(f'{path.name}: expected mapping')
        continue
    if path.name == 'config.yml':
        if document.get('blank_issues_enabled') is not False:
            errors.append('config.yml: blank issues must be disabled')
        for contact in document.get('contact_links', []):
            if not all(contact.get(key) for key in ('name', 'url', 'about')):
                errors.append('config.yml: invalid contact link')
        continue
    if not all(document.get(key) for key in ('name', 'description', 'body')):
        errors.append(f'{path.name}: missing name, description or body')
        continue
    ids: set[str] = set()
    for item in document['body']:
        kind = item.get('type')
        if kind not in ('markdown', 'input', 'textarea', 'dropdown', 'checkboxes'):
            errors.append(f'{path.name}: unsupported field type {kind}')
        attrs = item.get('attributes', {})
        if kind == 'markdown':
            if not attrs.get('value'):
                errors.append(f'{path.name}: empty markdown')
            continue
        identity = item.get('id')
        if not isinstance(identity, str) or identity in ids or not re.fullmatch(r'[A-Za-z0-9_-]+', identity):
            errors.append(f'{path.name}: missing, invalid or duplicate field id')
        else:
            ids.add(identity)
        if not attrs.get('label'):
            errors.append(f'{path.name}: field label missing')
        if kind in ('dropdown', 'checkboxes') and not attrs.get('options'):
            errors.append(f'{path.name}: options missing')

for path in ROOT.rglob('*.md'):
    if '.git' in path.parts:
        continue
    source = re.sub(r'<!--.*?-->', '', path.read_text(), flags=re.S)
    for link in re.findall(r'\]\(([^)\s]+)(?:\s+"[^"]*")?\)', source):
        target = urlsplit(link)
        if target.scheme or target.netloc or not target.path:
            continue
        resolved = (path.parent / unquote(target.path)).resolve()
        if not resolved.is_relative_to(ROOT) or not resolved.exists():
            errors.append(f'{path.relative_to(ROOT)}: unresolved link {link}')
        elif target.fragment and resolved.suffix == '.md':
            headings = re.findall(r'^#{1,6}\s+(.+)$', resolved.read_text(), re.M)
            anchors = {re.sub(r'[^\w\- ]', '', heading.lower()).replace(' ', '-') for heading in headings}
            if target.fragment not in anchors:
                errors.append(f'{path.relative_to(ROOT)}: unresolved anchor {link}')

if '[INSERT CONTACT METHOD]' in (ROOT / 'CODE_OF_CONDUCT.md').read_text():
    errors.append('Code of Conduct contact is unset')
if errors:
    raise SystemExit('\n'.join(errors))
print('PASS: YAML syntax, issue-form structure, contact configuration and local Markdown links')
