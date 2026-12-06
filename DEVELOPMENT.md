# Development and release standards

Repositories must provide their own reproducible setup, supported runtime versions, build commands, test commands, and configuration examples. Never use production credentials or real personal data in local development. [CONTRIBUTING.md](CONTRIBUTING.md) defines the pull request workflow; this file defines the engineering baseline.

## Branches and compatibility

Use a releasable default branch, normally `main`, and short-lived topic branches. Create `release/<major>.<minor>` maintenance branches only when multiple supported release lines require them; protect every production or maintenance branch explicitly. A long-lived `develop` branch is optional only when a project documents why it is needed. Do not relax production protection to accommodate a branching model.

Define the public contract: APIs, protocols, configuration, command behavior, database schemas, and artifact formats. Test consumers and mixed-version operation where applicable. Prefer additive changes and a documented deprecation period; breaking changes require migration instructions, release notes, and an appropriate version increment. Use expand-and-contract migrations when rollback must support both old and new binaries. Backups alone do not make irreversible schema changes safe.

## Quality and dependencies

Every project must select checks appropriate to its risks: formatter/linter, static analysis, unit tests, integration tests, and build validation. Add regression coverage for meaningful fixes and negative authorization tests for security changes. Test supported operating systems and runtimes when behavior differs. Do not claim integration or live-service validation from a successful compile. Keep required checks deterministic and diagnose flaky tests rather than ignoring failures.

Commit application lockfiles and use frozen or locked installation in CI. Libraries must document their resolution and compatibility testing policy. Pin build tooling where supported, review dependency changes and licenses, and use automated update proposals with human review. Select an owner for vulnerability triage; record justified exceptions with expiry. Cache keys must include lockfiles and relevant platform/toolchain inputs.

Document user-visible behavior, configuration defaults, installation, upgrades, supported versions, and troubleshooting. Update operational runbooks with changes to metrics, failure modes, permissions, storage, and recovery. Keep examples executable where practical and sanitized. Record material architecture decisions separately from transient implementation notes.

## Versioning and releases

Use [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html) for projects with a declared public API: patch for compatible fixes, minor for compatible features, major for incompatible changes. State the meaning of compatibility while below `1.0.0`. Tag approved releases as `vMAJOR.MINOR.PATCH`, with valid SemVer prerelease suffixes where needed. Never move an existing published version tag or replace published artifacts under the same version.

Maintain a human-readable changelog with notable additions, fixes, deprecations, removals, security changes, and migration requirements. Generated commit lists need editorial review. Before publishing, verify independent approval, green checks on the exact release commit, dependency/security triage, license notices, artifact checksums, SBOM, and supported-platform builds. Record source commit and toolchain versions. Release automation should prepare a draft; an authorized maintainer reviews the draft and artifacts before publication.

## Deployment and rollback

No workflow in this organization repository grants automatic production deployment. Each deployable project needs an approved runbook and separately configured environment protections before enabling deployment.

1. Identify the exact immutable artifact, target environment, approved change, operator, monitoring thresholds, and rollback decision maker. Verify capacity, dependencies, maintenance communication, and recovery access.
2. Verify a recent restorable backup for stateful changes and test the migration and restoration approach in an appropriate non-production environment. Record limitations if a realistic environment is unavailable; that is an unresolved release risk.
3. Deploy using a staged rollout where supported. Use scoped environment credentials and human approval; do not rebuild artifacts between approval and production.
4. Check health, error rates, latency, data integrity, and game/service-specific behavior against documented thresholds. Stop rollout when thresholds fail.
5. Roll back to the previously verified artifact only if data and configuration remain compatible. For irreversible migrations, use the approved forward-fix or restore procedure and account for data written since backup. Verify recovery and record the outcome.

Store infrastructure topology, privileged endpoints, credential recovery, and sensitive incident procedures in separately restricted operational documentation, not this public repository. These public engineering materials remain proprietary under the repository's LICENSE.
