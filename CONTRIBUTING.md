# Contributing

All constructive contributions, including AI-authored PRs, are welcome. Open an issue explaining the change, intended benefit, risk, and acceptance criteria. Maintainers triage it into the current sprint or prioritized backlog; urgent break/fix may bypass sprint scheduling but still needs documentation.

## Workflow

1. Fork or branch from the current default branch.
2. Use small scoped commits, preferably Conventional Commits: `feat:`, `fix:`, `docs:`, `test:`, `chore:`, or `feat!:` for breaking changes.
3. Add or update unit tests and documentation for behavior changes.
4. Run `python3 -m unittest discover -s tests -v`, `python3 scripts/audit.py --check` and `python3 scripts/badges.py --mode check`.
5. Open a PR describing the linked issue, sprint, impact, test evidence, migration needs, rollback, and security considerations.
6. When configured, wait for required CI checks before merge. Formal GitHub Review approval is optional by default: maintainers can click **Merge pull request** directly. Respect any repository-specific branch protections, resolve comments when relevant, keep changes traceable, and use squash merges where appropriate.

## Definition of Ready

An issue has an owner or clear acceptance process, business/user rationale, boundaries, dependencies, acceptance criteria, and an estimated scope small enough for a sprint.

## Definition of Done

Acceptance criteria met; tests and security checks pass; docs/templates updated; badge claims verified; PR checked for scope and correctness; no leaked secrets; release impact recorded; relevant sprint/backlog issue closed or updated.

Accessibility: documentation should use informative headings, descriptive links, legible text, keyboard-accessible examples, and no color-only status communication.

## Continuing work and commercialization

A lack of paying customers, interviews, pricing evidence, market validation, or external outreach is **not a reason to stop development**. Contributors may build-first and pursue personal, open-source, experimental, or commercial goals. Sales/customer discovery can be tracked separately without blocking ready engineering tasks. After each Sprint or PR, continue with the next authorized ready backlog item in the active session. If outreach requires authorization, defer outreach only; continue implementation, testing, fixes, and documentation. Do not invent traction or imply unattended execution outside active sessions.

## Portability and branding acceptance

Follow [DEPLOYMENT_PORTABILITY.md](DEPLOYMENT_PORTABILITY.md). Relevant PRs must identify supported deployment/database/integration options, operator configuration and secret handling, compatibility and migration effects, clean installation and recovery evidence, customer branding and footer attribution. Record inapplicable checks and outstanding gaps; do not claim unverified support. Preserve existing data and avoid mandatory developer-owned services.

## Mandatory pre-merge code review

Run OpenCodeReview delegation against the final PR diff after tests; inspect actual changes, callers and applicable rules. Fix verified security/correctness defects and rerun tests and review. Style findings are non-blocking. Record reviewed SHA, findings, disposition and limitations in the PR. If OCR is unavailable, document an equivalent manual/agent review; never claim an unperformed review. Preserve required CI and branch protections. See the [central review policy](https://github.com/drakeg/madmallard-repository-standards/blob/main/CODE_REVIEW.md).

## Mandatory Django admin theme

Django applications using Django admin must follow the [central administration appearance standard](https://github.com/drakeg/madmallard-repository-standards/blob/main/DEPLOYMENT_PORTABILITY.md#mandatory-django-administration-appearance) from Sprint 0. Share the product's visual identity and customer branding across login and admin screens while preserving native permissions, security and accessibility. Include automated, desktop/mobile visual and deployed static-asset verification in acceptance criteria.

## Repository community setup

Immediately after creating or adopting a Mad Mallard repository, enable GitHub Wiki, Discussions, and sponsorships. Use the verified `.github/FUNDING.yml` from this standards repository (GitHub Sponsors: `drakeg`; Buy Me a Coffee: `madmallards`). Preserve any explicitly approved project-specific funding configuration. Verify the settings using `gh repo view OWNER/REPO --json hasWikiEnabled,hasDiscussionsEnabled` and verify the funding file on the default branch. Enable Wiki and Discussions with `gh repo edit OWNER/REPO --enable-wiki --enable-discussions`; enable sponsorships in repository settings if necessary. Report any unavailable setting or permission failure; do not claim that a sponsor button is visible without verification. Complete community setup before handing off a new repository.

## Paperclip agent contributions across projects

Read [PAPERCLIP_GITHUB_FIRST.md](PAPERCLIP_GITHUB_FIRST.md). An agent deliverable requires a real namespaced Git branch, tested commit, pushed exact revision, open PR with CI, and current documentation. It must not be counted as finished solely through ticket comments or local-only files. The shared GitHub Actions publisher is an optional, reviewed repo adoption workflow, not authorization to expose credentials, skip branch protection, or merge failing checks.
