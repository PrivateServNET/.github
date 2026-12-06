# Validation and review handoff

## Audit baseline

On 2026-12-06 the local workspace was empty and had no Git repository. The remote
`PrivateServNET/.github` was public, with `main` containing only `profile/README.md`
(tree `9e3bf6f3c51564c6296815b2ab3eb86b0d171644`). Its existing profile was fetched
and preserved; additions clarify the framework, licensing, contacts and brand colors.
No pre-existing workflow or policy was replaced. No applicable AGENTS.md was found.

Work is based on remote history on `feat/organization-engineering-framework`.
The owner approved proprietary internal-use licensing and public visibility.
There are no organization-setting changes or automatic production deployments.

## Checks

- Python structural validator: YAML parsing with duplicate-key rejection, JSON
  parsing, template metadata pairs, full action SHA pins, explicit read-only default
  permissions, checkout credential persistence, timeouts, issue form structure,
  Markdown code fences and local file links.
- Negative validator fixtures: duplicate YAML, unsafe workflow permissions/triggers,
  unpinned actions, missing timeouts, malformed fences and broken links were rejected.
- actionlint v1.7.12: all 16 workflows passed. ShellCheck and Pyflakes integration
  were disabled because those executables were not installed; this is not shell lint.
- Inline SBOM Python was parsed successfully. SVG is a local static asset, with
  no scripts, external dependencies or embedded sensitive information.
- Independent security review: minimal job-scoped writes, no privileged PR event,
  no production credentials, no registry publishing, no deployment or destructive
  action. Action pins were verified against upstream refs and annotated tags peeled.
- Git whitespace validation was performed before the review commit.

## Reproduce locally

With Python and PyYAML installed:

```sh
python scripts/validate_repository.py
git diff --check
actionlint -shellcheck= -pyflakes= .github/workflows/*.yml workflow-templates/*.yml
```

For an isolated dependency installation, use Python 3.13 on Linux x64 or Windows
x64 (Windows Python 3.11 is also covered by the recorded wheel hashes):

```sh
python -m pip install --require-hashes --only-binary=:all: -r requirements-validation.txt
```

Local execution used preinstalled Python 3.11 and PyYAML 6.0.3; that environment
had no pip. The CI installation uses Python 3.13 and the verified Linux wheel hash.
The validator performs bounded structural checks, not a complete Markdown renderer,
network link checker or comprehensive security scanner.

## Remaining operational gates

1. Have maintainers independently review the PR, policies and proprietary notice.
2. Apply and test the plan-appropriate [organization settings](organization-settings.md).
   Current plan entitlements and effective organization controls have not been audited.
3. Confirm monitored security and conduct responders and test private report delivery.
4. Adopt each [template](workflows.md) in a representative consuming project with its
   required toolchain, tests and lockfiles. No language project or live game server
   was available here; local checks do not establish runtime or deployment readiness.
5. Assign actual CODEOWNERS, enable appropriate scanners and register passing check
   names before enforcing required checks. Do not publish sensitive operational data.

Dependabot configuration in this repository covers installed Actions and Python
validation requirements. Do not assume it updates starter YAML under
`workflow-templates/`; maintainers must review those pins and downstream copies.
