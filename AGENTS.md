# Agent operating instructions

Scope: this repository and voluntary adopters only. Preserve application architecture, credentials, deployment constraints, product-specific instructions, and any stricter security or quality rules. Project-level requirements take precedence where appropriate; escalate material conflicts for review.

1. Read README, SPRINTS, BACKLOG, CONTRIBUTING, RELEASES, SECURITY, DEPLOYMENT_PORTABILITY and existing workflow definitions before editing.
2. Associate ordinary changes with a planned sprint issue or prioritized backlog item. Break/fix changes may be expedited, then documented.
3. Use feature branches and pull requests; document changes, tests, risk and rollback. Formal review approval is optional by default; owners may merge directly when GitHub permits it. Never silently merge or deploy to another project.
4. Keep the standard README badges directly beneath the first project H1. Inspect configuration, lockfiles, workflows, releases, licenses and infrastructure **before claiming** a technology or status.
5. Use official dynamic GitHub Actions badges, Shields.io dynamic release/license/issues/PR badges. Never hardcode passing results or invent licenses or supported versions.
6. Run `python3 scripts/badges.py --mode dry-run` then `--mode write`, review the diff and run `--mode check`. Do not duplicate markers or replace application-specific sections.
7. Update standards and badges in the same feature PR when supported technologies/workflows change. Include regression tests for generator behavior.
8. Request minimal `contents: read` permissions for validation. Write automations require explicit opting in and narrow `contents: write` / `pull-requests: write` permissions.
9. Never expose secrets in command output, logs or PR comments. Run local tests and report failures accurately.
10. Keep changelog/release documentation aligned with SemVer; no release without user-visible change and validated tag.

## Development continuity and commercialization

**Commercialization is an ultimate goal, never a development gate.** The owner explicitly permits build-first, exploratory, personal-use, community, open-source, and "if you build it, they will come" development. Do not require customer interviews, outreach, pricing evidence, revenue, product-market fit, or sales validation before continuing approved implementation.

- Follow **Build → Deploy → Test → Fix → Redeploy → Continue** when a deployment/test environment is available. Do not claim unrun tests or deployments.
- Read the current Sprint and prioritized backlog; implement the next ready task, satisfy acceptance criteria, test, fix defects, update docs, and proceed to the next ready Sprint or backlog item **within the current authorized execution session**. A completed PR, Sprint, milestone, or release is not a stopping condition.
- Treat customer discovery, pricing, sales, and outreach as **parallel, optional workstreams**, not prerequisites. Record opportunities honestly; never fabricate demand, customers, feedback, or revenue.
- If external outreach or another action needs permission, pause **only that action** and continue unrelated authorized work. If a task is blocked, select another ready task rather than declaring the whole project blocked.
- Make ordinary technical decisions autonomously; ask only for consequential authorization, genuinely missing essential information, or unavoidable dependencies. Maintain CI, security and existing branch protections; formal GitHub PR review approval remains optional by default.
- Development runs during authorized sessions only. Do not promise unattended/background work or imply activity continues after the session ends.

## First-deployment account setup

Every application with authentication must provide a documented, usable first-run administrator setup workflow. On a fresh installation, guide the operator to create their own initial administrator account before normal login. Automatically show the browser owner-creation form before normal login on an uninitialized installation. Never require an application-generated or operator-entered setup token, preconfigured administrator credentials, or a terminal command for first-run account creation. Use a trusted installation context (local/private access or existing hosting access controls) until the owner claims the installation. Use database-backed authentication and framework password hashing and validation. Close bootstrap registration atomically after successful setup, including concurrent requests; never promote subsequent registrants automatically. Preserve existing accounts and data on upgrades and restarts. Do not ship default credentials or log passwords. Document administrator recovery and test fresh installation, successful setup, repeat/concurrent attempts, existing installations, and normal login. Include these acceptance criteria in the MVP deployment checklist.

## Mandatory self-owned authentication

Every project, current or new, that has accounts must build its own authentication: accounts, password hashing, sessions, recovery and roles live in the project's own code and its own database tables. Never use a vendor's authentication service (for example Supabase Auth, Neon Auth, Firebase Auth, Clerk or Auth0), and never depend on vendor-managed user tables, vendor-issued sessions or database policies tied to them, such as Supabase `auth.users` and `auth.uid()`. Vendor authentication locks us, and anyone else running the software, to that vendor. A managed database such as Supabase or Neon may still be used as plain, replaceable PostgreSQL.

Use maintained open-source, self-hosted libraries or framework authentication for password hashing and sessions; do not invent cryptography. SSO through standard protocols may be offered as an optional, replaceable addition, but the application must work fully without it. Existing projects using vendor authentication must prioritize migrating off it, with a tested migration that preserves existing accounts and data and documents any password reset users need.

## Mandatory independent deployment and identity

Apply [DEPLOYMENT_PORTABILITY.md](DEPLOYMENT_PORTABILITY.md) to all project decisions, not just databases. Build portable, configurable products that independent operators can install, operate and recover without the owner's accounts. Do not hardwire test infrastructure. Remove Mad Mallard branding from all application headers; use neutral or customer-configured identity and a factual developer/license footer or appropriate About/legal panel. Include adoption gaps and verified compatibility evidence in each relevant PR, sprint and release gate. If a platform or provider is blocked, continue unrelated authorized work.

## Mandatory Sprint 0 application foundation

Every interactive application must ship database-backed individual accounts, secure first-run owner creation, login/logout, revocable sessions, server-enforced role-based authorization, and an administration GUI from its first usable deployment. Owners can delegate administrative permissions; do not equate every administrator with the owner. Use maintained authentication libraries/frameworks, secure password hashing and recovery, and prohibit default credentials. First-run browser setup must not require a setup token; use existing hosting access restrictions or private installation access until claimed, with atomic closure. Admins must be able to manage users, roles, application settings and customer branding without editing environment variables or redeploying. Persist validated settings and audit administrative changes; restrict secret visibility and never log credentials. Environment variables or secret stores are for infrastructure bootstrap (database connection, encryption/identity keys), not routine application preferences. Support documented operator-selected database/deployment configurations, migrations, backups and recovery. Do not claim support for untested engines. Sprint 0 acceptance requires tests for setup, login/logout, session revocation, permission denial, settings persistence, upgrade and restart. Existing projects must prioritize remediation before adding unrelated features. Noninteractive libraries/CLI-only utilities must document why a GUI/account system is inapplicable, not add unnecessary infrastructure.

## Mandatory pre-merge code review

Run OpenCodeReview delegation against the final PR diff after tests; inspect actual changes, callers and applicable rules. Fix verified security/correctness defects and rerun tests and review. Style findings are non-blocking. Record reviewed SHA, findings, disposition and limitations in the PR. If OCR is unavailable, document an equivalent manual/agent review; never claim an unperformed review. Preserve required CI and branch protections. See the [central review policy](https://github.com/drakeg/madmallard-repository-standards/blob/main/CODE_REVIEW.md).

## Mandatory Django admin theme

Django applications using Django admin must follow the [central administration appearance standard](https://github.com/drakeg/madmallard-repository-standards/blob/main/DEPLOYMENT_PORTABILITY.md#mandatory-django-administration-appearance) from Sprint 0. Share the product's visual identity and customer branding across login and admin screens while preserving native permissions, security and accessibility. Include automated, desktop/mobile visual and deployed static-asset verification in acceptance criteria.

## Repository community setup

Immediately after creating or adopting a Mad Mallard repository, enable GitHub Wiki, Discussions, and sponsorships. Use the verified `.github/FUNDING.yml` from this standards repository (GitHub Sponsors: `drakeg`; Buy Me a Coffee: `madmallards`). Preserve any explicitly approved project-specific funding configuration. Verify the settings using `gh repo view OWNER/REPO --json hasWikiEnabled,hasDiscussionsEnabled` and verify the funding file on the default branch. Enable Wiki and Discussions with `gh repo edit OWNER/REPO --enable-wiki --enable-discussions`; enable sponsorships in repository settings if necessary. Report any unavailable setting or permission failure; do not claim that a sponsor button is visible without verification. Complete community setup before handing off a new repository.

## Mandatory GitHub-first Paperclip development (organization-wide)

Follow [PAPERCLIP_GITHUB_FIRST.md](PAPERCLIP_GITHUB_FIRST.md) for every repository. GitHub hosts source, CI, issues, PRs and static Pages when appropriate; Vercel hosts dynamic apps/APIs when justified. Paperclip's normal engineering, committing, pushing, PR creation and coordinator must not depend on the owner's MacBook Pro. Require a real PR URL, CI evidence and an independently hosted agent runner before claiming migration success. The shared publisher is a GitHub Actions reusable workflow; never execute untrusted branch code with its PR-writing token. Never add paid hosting without authorization.

For agent PR publication, the shared publisher must use the repository's *actual* default branch, even if not named `main` (e.g. `madmallard/stable` or `feat/project-foundation`). No hardcoded global base branch.
