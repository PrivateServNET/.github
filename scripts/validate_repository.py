"""Offline structural checks; not a substitute for actionlint or GitHub execution.

Run from any directory with Python 3.13 and requirements-validation.txt installed.
The limited workflow policy deliberately allows job-scoped release/security writes.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
ERRORS: list[str] = []


class StrictLoader(yaml.SafeLoader):
    """Keep GitHub's `on` key a string and reject duplicate mapping keys."""


StrictLoader.yaml_implicit_resolvers = {
    key: [(tag, regex) for tag, regex in values if tag != 'tag:yaml.org,2002:bool']
    for key, values in yaml.SafeLoader.yaml_implicit_resolvers.items()
}
StrictLoader.add_implicit_resolver(
    'tag:yaml.org,2002:bool', re.compile(r'^(?:true|false)$', re.IGNORECASE), list('tTfF')
)


def unique_mapping(loader: StrictLoader, node: yaml.MappingNode, deep: bool = False) -> dict:
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in result:
            raise ValueError(f'duplicate key {key!r} at line {key_node.start_mark.line + 1}')
        result[key] = loader.construct_object(value_node, deep=deep)
    return result


StrictLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)


def check(condition: object, path: Path, message: str) -> None:
    if not condition:
        ERRORS.append(f'{path.relative_to(ROOT)}: {message}')


def workflow(path: Path, data: dict) -> None:
    events = data.get('on')
    check(isinstance(events, (dict, list, str)), path, 'missing workflow triggers')
    check('pull_request_target' not in (events or {}), path, 'pull_request_target is forbidden')
    permissions = data.get('permissions')
    check(isinstance(permissions, dict), path, 'explicit permission mapping required')
    if isinstance(permissions, dict):
        check(all(value in ('read', 'none') for value in permissions.values()), path,
              'write permissions must be scoped to a job')
    jobs = data.get('jobs', {})
    check(isinstance(jobs, dict) and jobs, path, 'jobs mapping required')
    if not isinstance(jobs, dict):
        return
    for name, job in jobs.items():
        check(isinstance(job, dict), path, f'{name}: invalid job')
        if not isinstance(job, dict):
            continue
        if 'steps' in job:
            check(isinstance(job.get('timeout-minutes'), int), path, f'{name}: set timeout-minutes')
        for step in job.get('steps', []):
            if not isinstance(step, dict):
                check(False, path, f'{name}: invalid step')
                continue
            uses = step.get('uses')
            if uses:
                check(bool(re.fullmatch(r'[\w.-]+/[\w./-]+@[0-9a-f]{40}', uses)), path,
                      f'{name}: action must use a full commit SHA: {uses}')
                if uses.startswith('actions/checkout@'):
                    check(step.get('with', {}).get('persist-credentials') is False, path,
                          f'{name}: checkout must disable persisted credentials')
            run = step.get('run', '')
            check(not re.search(r'\$\{\{\s*(?:github\.event\.|inputs\.)', run), path,
                  f'{name}: pass untrusted event/input values through environment variables')
        if 'uses' in job:
            check(bool(re.fullmatch(r'[\w.-]+/[\w./-]+@[0-9a-f]{40}', job['uses'])), path,
                  f'{name}: reusable workflow must use a full commit SHA')


def issue_form(path: Path, data: dict) -> None:
    for field in ('name', 'description', 'body'):
        check(bool(data.get(field)), path, f'issue form requires {field}')
    ids = set()
    for field in data.get('body', []):
        kind = field.get('type')
        check(kind in ('markdown', 'input', 'textarea', 'dropdown', 'checkboxes'), path,
              f'unknown issue form field type {kind}')
        attrs = field.get('attributes', {})
        if kind == 'markdown':
            check(bool(attrs.get('value')), path, 'markdown field requires value')
        else:
            check(bool(attrs.get('label')), path, 'input field requires label')
            identifier = field.get('id')
            check(isinstance(identifier, str) and bool(re.fullmatch(r'[\w-]+', identifier)), path,
                  'input field requires a valid id')
            check(identifier not in ids, path, f'duplicate field id {identifier}')
            ids.add(identifier)


def markdown(path: Path, text: str) -> None:
    fence = None
    plain = []
    for line in text.splitlines():
        match = re.match(r'^\s{0,3}(`{3,}|~{3,})', line)
        if match:
            token = match.group(1)
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = None
        elif fence is None:
            plain.append(line)
    check(fence is None, path, 'unclosed fenced code block')
    for raw in re.findall(r'\]\(([^)]+)\)', '\n'.join(plain)):
        target = raw.strip().split(' "', 1)[0].strip('<>')
        parsed = urlsplit(target)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        resolved = (ROOT / unquote(parsed.path).lstrip('/') if parsed.path.startswith('/')
                    else path.parent / unquote(parsed.path)).resolve()
        check(resolved.is_relative_to(ROOT) and resolved.exists(), path,
              f'local link does not resolve: {target}')


def main() -> int:
    files = sorted(p for p in ROOT.rglob('*') if p.is_file() and '.git' not in p.parts
                   and '__pycache__' not in p.parts and '.venv' not in p.parts)
    yaml_count = json_count = markdown_count = 0
    for path in files:
        try:
            if path.suffix in ('.yml', '.yaml'):
                yaml_count += 1
                data = yaml.load(path.read_text(encoding='utf-8'), Loader=StrictLoader)
                check(isinstance(data, dict), path, 'YAML root must be a mapping')
                if not isinstance(data, dict):
                    continue
                if path.parent.name in ('workflow-templates', 'workflows'):
                    workflow(path, data)
                elif path.parent.name == 'ISSUE_TEMPLATE' and path.name != 'config.yml':
                    issue_form(path, data)
            elif path.suffix == '.json':
                json_count += 1
                data = json.loads(path.read_text(encoding='utf-8'))
                if path.name.endswith('.properties.json'):
                    for key in ('name', 'description'):
                        check(isinstance(data.get(key), str) and data[key], path, f'metadata requires {key}')
                    stem = path.name.removesuffix('.properties.json')
                    check((path.parent / f'{stem}.yml').exists(), path, 'metadata has no workflow')
            elif path.suffix == '.md':
                markdown_count += 1
                markdown(path, path.read_text(encoding='utf-8'))
        except (ValueError, TypeError, yaml.YAMLError) as exc:
            check(False, path, str(exc))
    for path in (ROOT / 'workflow-templates').glob('*.yml'):
        check(path.with_suffix('.properties.json').exists(), path, 'workflow metadata missing')
    if ERRORS:
        print('\n'.join(ERRORS), file=sys.stderr)
        return 1
    print(f'Passed: {yaml_count} YAML, {json_count} JSON, {markdown_count} Markdown files; '
          'template metadata, action pins, permission policy and local links.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
