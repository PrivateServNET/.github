# PrivateServ.NET engineering framework

Shared community guidance and opt-in workflow templates for **PrivateServNET**, an
independent European gaming and technology network. **Bring back the golden days.**

This is the root of the GitHub repository named `.github`, not a directory to place
inside another repository. The nested `.github/` contains GitHub configuration.
The organization profile is [profile/README.md](profile/README.md).

## Start here

- [Contributing](CONTRIBUTING.md): branches, commits, pull requests and reviews.
- [Development](DEVELOPMENT.md): testing, compatibility, releases and operations.
- [Security](SECURITY.md): secure development and private disclosure.
- [Governance](GOVERNANCE.md) and [conduct](CODE_OF_CONDUCT.md): responsibilities and participation.
- [Support](SUPPORT.md): help and service questions.
- [Organization setup](docs/organization-settings.md): permissions, rulesets and plan limitations.
- [Workflow catalog](docs/workflows.md): adoption prerequisites and action provenance.
- [Licensing decision](docs/licensing.md): proprietary, authorized internal use only.
- [Validation and handoff](docs/validation.md): verification results and remaining launch gates.

## What propagates

The public `.github` repository supplies supported community health defaults when
a destination repository has no override: contribution, conduct, security and
support policies, issue forms and the pull request template. An existing local
issue-template directory suppresses the organization's entire default issue-template
directory, including its configuration. Defaults are displayed by GitHub; they
are not copied into repository clones.

The organization profile appears on the public organization page. Workflow templates
are offered for deliberate adoption and copied into each destination's
`.github/workflows/`; later template edits do not update those copies. These are
starter workflows, not centrally executed `workflow_call` workflows.

Governance, development instructions, licenses, CODEOWNERS, branch rules, Actions
permissions, environments, security settings and required checks are **not inherited**
from this repository. Link or configure them explicitly. This repository's validation
workflow validates only this framework. Files alone do not enforce organization policy.

## Adoption

1. Owners review the policies and confirm a monitored private vulnerability
   reporting route before rollout. Public visibility and proprietary licensing
   have been approved; confidential information belongs outside this repository.
2. Apply the [settings checklist](docs/organization-settings.md) with separately
   authorized administrator access. No settings are changed by these files.
3. Select only relevant workflow templates; satisfy their documented prerequisites,
   review toolchain versions and test them on a non-production repository.
4. Record successful job names before making checks required. Assign real maintainers
   in repository-local CODEOWNERS and test branch restrictions with a normal member.
5. Open a review PR for every adoption. Never push or force-push a production branch.

## Repository layout

```text
profile/                     Organization profile and local brand artwork
.github/ISSUE_TEMPLATE/       Default bug and feature forms; support routing
.github/PULL_REQUEST_TEMPLATE.md
.github/workflows/            Validation of this framework only
workflow-templates/           Opt-in workflows and paired .properties.json files
docs/                        Setup, adoption, licensing and validation records
scripts/                     Local validation utilities
CONTRIBUTING.md
CODE_OF_CONDUCT.md
SECURITY.md
SUPPORT.md
GOVERNANCE.md
DEVELOPMENT.md
LICENSE
requirements-validation.txt
```

The [proprietary license](LICENSE) permits expressly authorized internal use only.
Public visibility is owner-approved; GitHub's platform rights to view and fork
remain applicable. See the [licensing record](docs/licensing.md).

## Sources

- [Default community health files](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file)
- [Organization workflow templates](https://docs.github.com/en/actions/how-tos/reuse-automations/create-workflow-templates)
- [Organization profile](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/customizing-your-organizations-profile)

Official website: [privateserv.net](https://privateserv.net).
