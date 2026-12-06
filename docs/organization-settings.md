# Organization setup and enforcement

This is an administrator runbook, not applied configuration. No organization settings are changed by committing this repository. Check current plan entitlements and inspect existing rules before an owner applies changes. Sources were consulted on 2026-12-06.

**Visibility and licensing:** the owner has approved public visibility while reserving proprietary rights under LICENSE, including its platform-rights exceptions. Public files are visible and can be forked through GitHub's platform; licensing restrictions do not make them confidential. Keep operational secrets and sensitive infrastructure details out of this repository. No visibility settings have been changed.

## Access and repository creation

Allow members to create repositories of owner-approved visibility under organization member privileges. Repository creation and access to existing repositories are separate controls. Use a restrictive organization base permission and grant contributor teams **Write** on the repositories they develop; this permits topic branches, commits, and pull requests without general administration. Assign a maintainer and security contact at creation. Restrict repository deletion, transfer, visibility changes, and privileged integrations to approved administrators. Require two-factor authentication after confirming recovery readiness; keep at least two accountable owners with protected recovery arrangements.

See [repository creation permissions](https://docs.github.com/en/organizations/managing-organization-settings/restricting-repository-creation-in-your-organization), [repository roles](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization), and [organization 2FA](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-two-factor-authentication-for-your-organization/requiring-two-factor-authentication-in-your-organization).

## Production branch rulesets

Create an **Active branch ruleset**, targeting the default branch plus each actual production and supported maintenance branch (for example `main`, `production`, and `release/*` if used). Do not protect all branches indiscriminately: developers must retain topic-branch push access. Protect new production branches before use.

Configure:

- Require a pull request before merging, at least one approval, dismissal of stale approvals, approval of the most recent reviewable push, and resolution of review conversations.
- Require the applicable successful CI checks and an up-to-date branch. Register exact check names only after successful runs; avoid mandatory workflows with path filters that leave checks pending. Select the expected check source where supported.
- Block force pushes and restrict deletions. Leave the bypass list empty, including administrators and integrations, so normal changes must follow the PR path.
- Use squash merging and linear history if adopted consistently. Require two approvals for repositories whose ordinary changes are security-sensitive; for occasional sensitive changes, maintainers must enforce the extra review documented in CONTRIBUTING.

Do **not** enable **Restrict updates** with an empty bypass list as a substitute for the pull-request rule: it can prevent legitimate merges. Requiring pull requests with no bypass is the mechanism that prohibits ordinary direct pushes. A branch ruleset controls branch updates; GitHub's separate **push rulesets** control file/path restrictions and are not required for this policy.

On Team/Enterprise, target the selected repositories with an organization ruleset so repository administrators cannot relax the central requirements. On Free, apply equivalent repository-level rulesets to public repositories and audit them individually. Administrators who can edit a ruleset can change its enforcement: settings require restricted administration and review, not just an empty bypass list. Add a release tag ruleset separately to prohibit deletion and updates of published version tags after defining the release creation process.

Verify in a disposable repository or non-production test branches: a writer can push `feat/example`; direct and forced updates to a protected branch fail; an unapproved or failing PR cannot merge; an approved, current, green PR can merge. Do not test force pushes against real production history. Review the effective combined rules after each change.

Sources: [ruleset availability](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets), [organization rulesets](https://docs.github.com/en/organizations/managing-organization-settings/creating-rulesets-for-repositories-in-your-organization), and [available rules](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets).

## Actions and repository security

Set default workflow token permissions to restricted read access. Keep Actions creating or approving pull requests disabled unless a reviewed automation explicitly needs it. Allow only approved actions and reusable workflows; require full SHA pins where the available policy supports it. Require approval for untrusted fork workflows, do not send them write tokens or secrets, and keep public pull requests off persistent privileged runners. Review every permission elevation at job scope. Configure Actions budgets and artifact retention appropriate to each project's needs.

Enable dependency graph, Dependabot alerts and security updates where supported, and install repository-specific update configurations. Enable secret scanning and push protection where entitled; select CodeQL/default setup or reviewed static analysis appropriate to the language. Do not configure default and advanced CodeQL setups simultaneously. Validate scan coverage and alerts before making checks mandatory. Enable private vulnerability reporting on public software repositories and test notification delivery; publish verified private fallback and conduct contacts. A `SECURITY.md` file does not activate these features.

Before adding repository-local `CODEOWNERS`, replace proposed ownership with existing users/teams that have the required access. Protect changes to workflows, security-sensitive code, ownership itself, and scanner configuration or suppression files such as `.gitleaks*`. Review changes that disable checks or broaden allowlists as security-sensitive changes. CODEOWNERS is not inherited from this repository. Require code-owner review only after a valid local file exists.

Sources: [Actions organization settings](https://docs.github.com/en/organizations/managing-organization-settings/disabling-or-limiting-github-actions-for-your-organization), [private vulnerability reporting](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository), and [code owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners).

## Plan and visibility constraints

| Capability | Constraint to verify before adoption |
| --- | --- |
| Repository branch/tag rulesets | Public repositories on Free; private organization repositories require Team or Enterprise. Pro is a personal-account plan, not an organization workaround. |
| Organization-wide rulesets | Team or Enterprise. Free requires per-repository public protection. |
| Code scanning / CodeQL | Available for public repositories; private organization repositories need Team/Enterprise with GitHub Code Security enabled. Supported languages and build requirements still apply. |
| Secret scanning, push protection, dependency review | Public feature availability differs from private repositories; private advanced features require the relevant GitHub Secret Protection or Code Security entitlement. Verify each selected feature in settings. |
| Private vulnerability reporting | Enable separately on public repositories; it is not a generic private-repository incident inbox. |
| Environment required reviewers | Available for public repositories on current plans; private/internal required reviewers need Enterprise. Do not assume a Team environment supplies a manual approval gate. |
| Actions execution | Included usage, storage, runner type, and repository visibility affect billing and availability. Configure budgets; templates are not a promise of free execution. |

See [CodeQL availability](https://docs.github.com/en/code-security/concepts/code-scanning/codeql/codeql-code-scanning), [Advanced Security](https://docs.github.com/en/get-started/learning-about-github/about-github-advanced-security), and [deployment environments](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments). If the plan cannot enforce required private-branch protection or production approval, upgrade or keep deployment disabled with an explicitly approved external control. Written policy is not equivalent to technical enforcement.

## Inheritance and rollout

A public organization repository named `.github` supplies supported community health defaults when a destination repository lacks its own corresponding file. CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, SUPPORT, issue templates, and pull request templates are defaults; files are not physically copied into consumer repositories. A local `.github/ISSUE_TEMPLATE` directory with its own files suppresses the default issue-template set. Repository-specific files take precedence.

The organization profile comes from `profile/README.md`. GOVERNANCE, DEVELOPMENT, README, licenses, CODEOWNERS, branch rulesets, Dependabot configuration, environment protections, and installed workflows are **not** automatically inherited. Workflow templates are starters that users select and copy into each repository; later template changes do not update installed copies. A reusable `workflow_call` workflow is a different mechanism. Each software repository needs an owner-approved license; this repository cannot set a default license for others.

The approved public `.github` repository can provide supported defaults and the organization profile after the changes reach its default branch. Proprietary licensing does not prevent public viewing; consult LICENSE before reusing these materials outside authorized organization work. Workflow-template visibility and access are separate from community-file inheritance.

Before operational rollout, confirm the proprietary LICENSE, tested private reporting contacts, assigned maintainers, applicable plans, active branch protections, and successful representative workflow runs. Record adoption and outstanding exceptions per repository. Sources: [default community health files](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file), [workflow templates](https://docs.github.com/en/actions/how-tos/reuse-automations/create-workflow-templates), and [workflow-template visibility](https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations).
