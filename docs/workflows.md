# Workflow adoption and maintenance

These are GitHub workflow **templates**, not centrally executed reusable workflows. GitHub offers them from the public `PrivateServNET/.github` repository under Actions → New workflow. Adoption copies a YAML file into the consuming repository's `.github/workflows/`; later template changes do not update those copies. If copying manually, replace `$default-branch` with that repository's default branch. Keep the paired `.properties.json` files in `workflow-templates/`, not in consumers' workflow directories.

## Adoption checklist

1. Select the relevant templates and review every command, toolchain version and path against the project. Commit prerequisite configuration in the same PR. Templates intentionally fail when required tests or lockfiles are absent.
2. Use GitHub-hosted ephemeral runners for untrusted contributions. Do not attach production credentials or private infrastructure. Keep dependency installation and test hooks confined to this disposable environment.
3. Run a normal PR and a fork PR. Verify job names, tool compatibility and failure behavior before making checks mandatory. Do not mark a skipped or unexecuted check as validated.
4. Set rulesets to require the actual resulting check names and select the expected GitHub App when possible. Adapt triggers if using a merge queue (`merge_group` is not configured here). Avoid path filters on required checks.
5. Protect workflow files and repository-owned CI scripts with real CODEOWNERS and review. Configure Dependabot for `github-actions` in each consumer; centrally reviewing a template does not update installed copies.

## Catalog and prerequisites

| Template | Behavior and required project configuration |
| --- | --- |
| `php-laravel.yml` | PHP 8.4, Composer 2, validated `composer.lock`, dependency audit. Laravel requires a sanitized `.env.example`, SQLite-compatible tests and `artisan test`; other PHP projects require a Composer `test` script. Adapt PHP extensions and test services explicitly. Application install scripts execute in the isolated runner. |
| `javascript.yml` | Reads the supported Node version from `.nvmrc`; requires `package-lock.json` and `lint`, `test:ci` (non-watch), `build` scripts. Applicable to JS, TS and Vue through project-owned tooling. Runs npm audit at high severity. |
| `go.yml` | Reads Go version from `go.mod`; requires `go.sum`. Checks formatting, vet, race tests, build and lockfile drift. Test packages must exist; project owners should also enforce meaningful coverage. |
| `python.yml` | Reads `.python-version`. Requires fully pinned, hashed `requirements-dev.txt`, including runtime dependencies, pytest, Ruff and pip-audit. Install the package itself explicitly if tests require it. Hashes and transitive dependencies must be complete. |
| `cpp.yml` | CMake project with CTest tests; Debug build and failure if no tests exist. Add compiler/OS matrices, sanitizer builds and locked dependency acquisition to match supported targets. |
| `dotnet.yml` | Supported SDK pinned in `global.json`, checked-in `packages.lock.json` files, discoverable solution/project and test projects. Locked restore, Release build/test, formatting check. Choose a runner for Windows-specific workloads. |
| `lua.yml` | Distribution Lua 5.4 syntax checks and `tests/run.lua`. The runner's signed Ubuntu repository supplies Lua; package patch versions can change. Vendor or reproducibly provision additional Lua dependencies and adapt for LuaJIT/other supported runtimes. |
| `pawn-amxx.yml` | Reviewed `toolchain/amxxpc`, includes/runtime libraries, SHA256SUMS and `scripts/ci-pawn.sh`. This script must compile every intended `.sma`, treat compiler failures as failures, and run available tests. Record official AMX Mod X source/release provenance and licensing in the consuming repository. Checksums alone do not establish trust. Use an isolated compatible compiler environment if the toolchain requires 32-bit libraries. No unknown compiler is downloaded automatically. |
| `docker.yml` | Builds the root Dockerfile with fresh base lookup; never logs into a registry or pushes. Pin base images by digest, use `.dockerignore`, and exclude credentials from the build context. Add a container smoke test for the application's actual interface. |
| `automated-testing.yml` | Executes required `scripts/ci-test.sh` as the project's integration test contract. The script must provision isolated test dependencies, execute real tests, clean up temporary resources and return nonzero on failure. Do not adopt with an empty script. Language templates already provide unit-test entry points. |
| `dependency-review.yml` | Blocks newly introduced high/critical vulnerable dependencies represented in GitHub's dependency graph; no PR comments or write token. Enable dependency graph. Public repositories are supported; private use requires the applicable GitHub Code Security entitlement. It does not scan unsupported ecosystems or replace ongoing Dependabot alerts. |
| `secret-detection.yml` | Builds the upstream Gitleaks CLI from a verified immutable source commit, then scans all fetched Git history with redaction. No Gitleaks Action subscription secret is required. Review any allowlist change. This complements native secret scanning and push protection; it cannot prevent an initial push. |
| `static-analysis.yml` | CodeQL advanced setup, initially JS/TS. Change the language matrix to languages actually present (for example `python`, `go`, `c-cpp`, `csharp`) and supply build prerequisites/manual build steps where needed. PHP, Lua and Pawn need ecosystem-specific analyzers. Do not enable alongside CodeQL default setup. Public/private eligibility follows GitHub Code Security licensing. |
| `release.yml` | Manual creation of a **draft** for an existing stable SemVer tag, using generated notes. Runs only from the default branch and never checks out or executes project code with the write token. Requires an authorized operator to verify tag ancestry, green CI, changelog, artifacts, rollback evidence and protected tag policy before dispatch. It does not create tags, build assets, publish a release or deploy. |
| `sbom.yml` | Exports an asynchronous SPDX dependency-graph snapshot and retains it for 14 days as an artifact. Enable the dependency graph. The snapshot describes GitHub's current graph, not necessarily the triggering commit; it can omit unsupported, vendored, OS or runtime dependencies and is not release provenance. Generate an artifact-specific SBOM in a reviewed project build for release assurance. |

## Permission and dependency boundaries

All workflows start with `contents: read`. CodeQL grants `security-events: write` only to its analysis job (plus `actions: read` for private-repository analysis). Draft release grants `contents: write` only to its manual draft job. None uses `pull_request_target`, deployment environments, registry credentials or production secrets. Checkout disables persisted credentials. Fork PR permissions remain subject to GitHub's restrictions; never enable sending write tokens or secrets to untrusted forks to make a scan pass.

Action pins below were resolved from the upstream repositories using `git ls-remote` on 2026-12-06; annotated tags were peeled to commits. This verifies provenance of the reference, not an exhaustive audit of every transitive dependency. SHA pinning does not pin hosted runner images, package registries, PHP/Composer downloads, CodeQL bundles or downloaded toolchain patch versions. Review upstream changes and test updates before replacing pins.

| Upstream action | Verified reference | Commit |
| --- | --- | --- |
| `actions/checkout` | `v6` / `v6.1.0` | `d23441a48e516b6c34aea4fa41551a30e30af803` |
| `actions/setup-node` | `v6` | `249970729cb0ef3589644e2896645e5dc5ba9c38` |
| `actions/setup-python` | `v6` | `ece7cb06caefa5fff74198d8649806c4678c61a1` |
| `actions/setup-go` | `v6` | `924ae3a1cded613372ab5595356fb5720e22ba16` |
| `actions/setup-dotnet` | `v5` | `26b0ec14cb23fa6904739307f278c14f94c95bf1` |
| `shivammathur/setup-php` | `2.35.5` | `bf6b4fbd49ca58e4608c9c89fba0b8d90bd2a39f` |
| `actions/dependency-review-action` | `v5.0.1` | `bbc44d14a204704ccc493733616cd1e93a0321ec` |
| `github/codeql-action` | `v4` (peeled) | `915412ff23e8b7659517e607487dbeae018f2934` |
| `actions/upload-artifact` | `v4` | `ea165f8d65b6e75b540449e92b4886f43607fa02` |

Gitleaks source `v8.24.3` resolves to commit `107a41827bb6698dbbff756b2300537774a1d84c` after peeling its annotated tag. Its Go dependencies are pinned by the upstream module files and verified through Go module checksums. The full-history scan may reveal existing debt; rotate confirmed credentials before considering narrowly reviewed false-positive exceptions.

## Authoritative references

- [GitHub workflow template metadata and default-branch substitution](https://docs.github.com/en/actions/how-tos/reuse-automations/create-workflow-templates)
- [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use)
- [Dependency review action configuration and availability](https://github.com/actions/dependency-review-action)
- [CodeQL workflow configuration](https://docs.github.com/en/code-security/reference/code-scanning/workflow-configuration-options)
- [Current asynchronous SBOM API](https://docs.github.com/en/rest/dependency-graph/sboms) — the synchronous endpoint was scheduled for removal on 2026-11-13 and is not used.
- [PHP supported releases](https://www.php.net/supported-versions.php) and [setup-php inputs](https://github.com/shivammathur/setup-php)
- [Go release support policy](https://go.dev/doc/devel/release)
- [Gitleaks CLI](https://github.com/gitleaks/gitleaks) and [Gitleaks Action organization licensing](https://github.com/gitleaks/gitleaks-action)
- [AMX Mod X official downloads](https://www.amxmodx.org/downloads.php)

Local syntax/static checks do not prove execution in GitHub Actions or compatibility with downstream applications. Run each selected template against its actual project before enforcing it.
