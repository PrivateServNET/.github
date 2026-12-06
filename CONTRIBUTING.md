# Contributing to PrivateServ.NET

This public repository is proprietary and maintained by authorized contributors. Its documentation, templates, and other materials are subject to the restrictions and platform-rights exceptions in [LICENSE](LICENSE); public visibility does not grant a general reuse license. Check the destination repository's access rules, support status, license, and development instructions before contributing. A repository's own contribution guide takes precedence over this organization default.

## Before making a change

Search existing issues and pull requests. Report a reproducible defect with versions, expected behavior, actual behavior, and sanitized logs. Propose substantial features, architecture changes, dependency additions, and public API changes in an issue before implementation. Report vulnerabilities privately as described in [SECURITY.md](https://github.com/PrivateServNET/.github/blob/main/SECURITY.md).

## Development workflow

1. Start from the current default branch. Authorized organization members with repository Write access may create and push development branches. Follow the LICENSE for any use outside authorized organization work and never disclose confidential project materials.
2. Name short-lived branches `feat/<topic>`, `fix/<topic>`, `docs/<topic>`, `refactor/<topic>`, `test/<topic>`, `build/<topic>`, or `chore/<topic>`. Use lowercase words separated by hyphens; an issue number is optional.
3. Keep changes focused. Add meaningful regression coverage, update documentation, and run the repository's documented checks.
4. Open a pull request early as a draft if feedback is useful. Explain the problem, resulting behavior, validation, compatibility impact, and operational changes.
5. Resolve feedback and required checks. A maintainer merges after the required independent review. Do not push or force-push protected production branches.

Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/): `type(scope): summary`. Use `!` or a `BREAKING CHANGE:` footer for breaking changes. Squash-merge titles must follow this convention; maintainers review the final title and message. This is a policy until a repository installs an enforcing check.

## Pull request and review requirements

Provide linked context, test evidence, migration instructions, and rollback considerations where relevant. Remove debug output and unrelated formatting. Do not include credentials, private infrastructure details, personal data, or unlicensed assets. Explain generated files and dependency changes.

At least one non-author approval is required; security-sensitive, authorization, deployment, or incompatible changes require two independent reviewers, including someone competent in the affected area. Configure separate rulesets or a documented maintainer check for that higher bar. Review correctness, failure handling, authorization, resource limits, compatibility, dependencies, tests, and clarity. Review comments should identify a concrete concern and distinguish required changes from suggestions. Authors do not approve their own changes. New substantive changes require renewed review.

Maintainers must resolve review conversations, obtain green required checks, and keep the branch current before merging. Exceptions require the process in [GOVERNANCE.md](https://github.com/PrivateServNET/.github/blob/main/GOVERNANCE.md); urgency is not permission to bypass protection.

## Contribution terms

Only submit work you are entitled to contribute, under the destination repository's declared terms. This repository uses the owner's proprietary, all-rights-reserved [LICENSE](LICENSE). Do not introduce a different license, contributor agreement, or third-party asset without owner approval and provenance review. Other repositories retain their own licensing decisions. Follow the [Code of Conduct](https://github.com/PrivateServNET/.github/blob/main/CODE_OF_CONDUCT.md).
