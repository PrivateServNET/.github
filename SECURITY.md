# Security policy

This public default policy applies where a PrivateServNET repository has no security policy of its own. Its publication does not grant a general reuse license for this repository's proprietary materials. Each software repository must declare supported versions and end-of-support dates; this document does not imply that every project or historical release receives security fixes.

## Report a vulnerability privately

On the affected public repository, open **Security → Advisories → Report a vulnerability**, if that button is available. Private vulnerability reporting is a separate GitHub setting and is not enabled by this file. Include affected versions, prerequisites, a minimal non-destructive reproduction, impact, and suggested mitigation. Remove tokens, personal data, and unnecessary infrastructure details.

If private reporting is unavailable, use a private security contact explicitly published in that repository. If none exists, use the official [contact form](https://privateserv.net/contact) to request a secure reporting channel without sending exploit details, credentials, or sensitive evidence. That page describes a general staff contact, not a verified security intake service. For private repositories, use the established restricted maintainer channel. Do not disclose the vulnerability, exploit, affected private systems, or evidence in a public issue.

Do not test systems without authorization, access another person's data, disrupt services, or publish an exploit while coordination is ongoing. This policy does not grant testing authorization, a bounty, or legal safe harbor. Maintainers should coordinate disclosure and advisories with the reporter after assessing the fix and affected releases.

**Operational gate:** owners must designate responders and backups and confirm a private reporting channel for internal repositories. Public software repositories should enable and test private vulnerability reporting and provide a verified private fallback contact. No response SLA is promised until staffing and escalation have been confirmed.

## Maintainer response

1. Acknowledge through the private channel, validate safely, and record impact, affected versions, exploitation evidence, and an incident owner.
2. Restrict evidence and discussion to responders. Preserve relevant logs securely. Contain active compromise; revoke or rotate exposed credentials immediately rather than relying on removing Git history.
3. Prioritize confirmed active exploitation and exposed credentials for immediate response. Assess other findings by exploitability, exposure, impact, and compensating controls; record a remediation owner and due date. Any deferral needs a reason, approval, and expiry.
4. Develop the fix in a restricted workspace when premature disclosure would increase risk. Test regressions and supported versions, prepare a coordinated advisory and safe mitigations, and publish patched releases.
5. Verify recovery, monitor recurrence, and conduct a factual review with tracked improvements. Keep sensitive incident details outside public issues and this repository.

## Engineering baseline

Apply Zero Trust through explicit authentication and authorization at each trust boundary, least privilege for people and workloads, and defense in depth through independent preventive and detective controls. Threat-model changes involving identity, untrusted input, privileged operations, persistence, or external services. Validate inputs, encode outputs, use parameterized queries, and test access-control denial paths. Use the [OWASP secure development guidance](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Application_Development_Cheat_Sheet.html) to select controls appropriate to each application.

Store secrets in approved secret managers or scoped GitHub secrets, never source, examples, build arguments, images, artifacts, or logs. Prefer short-lived workload credentials and narrowly constrained OIDC trust where supported. Separate environments and credentials; review access periodically and revoke it promptly on role changes.

Review dependency provenance, licenses, lockfiles, maintenance status, and transitive changes. Pin Actions to reviewed full commit SHAs; pin deployment images by digest and record artifact provenance and an SBOM. A pin provides immutability, not proof that a dependency is safe. Review updates continuously and track vulnerability exceptions with expiry dates.

Workflows must use minimal explicit token permissions, timeouts, and isolated runners. Never execute pull-request code with privileged `pull_request_target` or `workflow_run` credentials. Do not pass event text directly into shell scripts; use environment variables and validate it. Do not expose secrets to fork builds or run untrusted contributions on persistent production-connected runners. Treat caches and artifacts from untrusted runs as untrusted input. See [GitHub Actions security](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions) and [OWASP CI/CD security](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html).
