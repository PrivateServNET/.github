# Engineering governance

This document defines the proposed operating baseline for PrivateServNET repositories. The owner has approved public visibility while retaining proprietary restrictions on reuse under this repository's LICENSE. It does not prove that GitHub settings have been applied or that named operational roles are staffed. Organization owners must approve adoption and assign accountable people before enforcement.

## Responsibilities

| Role | Responsibility |
| --- | --- |
| Organization owners | Approve policies and licenses; manage membership, billing, organization rulesets, and escalation; keep ownership limited and recoverable. |
| Repository maintainers | Own scope, documentation, access requests, review quality, releases, support status, and repository-specific checks. |
| Contributors | Work on development branches, submit reviewable changes, run checks, and protect confidential information. |
| Assigned security responders | Triage private reports, coordinate incidents and disclosure, track remediation and exceptions. |
| Assigned release operators | Verify approved artifacts, deployment readiness, recovery plans, and post-deployment health. |

These are responsibilities, not claims that GitHub teams or special roles already exist. Use team-based repository access where practical. Members should have Write access to their assigned repositories and permission to create repositories of approved visibility; membership alone is not a grant to all private code. Owners approve visibility changes, transfers, deletion, and privileged integrations.

## Decisions and changes

Use issues and pull requests for ordinary decisions. Record significant architecture choices in a repository-local decision record describing context, options, decision, consequences, and owner. Keep confidential decisions in restricted documentation. Maintainers resolve technical disagreements after considering evidence; escalate unresolved scope or policy disputes to an uninvolved owner.

Policy changes require a pull request and independent review. Security-sensitive or materially incompatible changes require two independent reviewers. A maintainer must not self-approve a change, including policy changes. Track adoption per repository; editing this central document does not update installed workflows or repository settings.

## Exceptions and emergencies

Record each exception's scope, reason, risk, compensating controls, accountable approver, and expiry. Do not include confidential details publicly. A documented exception does not bypass an active GitHub rule. Emergency fixes still use reviewed pull requests and protected-branch checks. If a required control is unavailable, owners must explicitly approve a time-limited alternative and verify restoration; do not silently remove protections or grant permanent bypass access.

Review membership, privileged integrations, rulesets, and open exceptions at least quarterly and after incidents or ownership changes. Review release readiness and security findings for each release. Retire unsupported repositories with clear notices and archive only after owners approve the impact.
