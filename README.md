# Mad Mallard Repository Standards

<!-- madmallard-badges:start -->
[![paperclip-pr-publisher](https://github.com/drakeg/madmallard-repository-standards/actions/workflows/paperclip-pr-publisher.yml/badge.svg)](https://github.com/drakeg/madmallard-repository-standards/actions/workflows/paperclip-pr-publisher.yml) [![standards](https://github.com/drakeg/madmallard-repository-standards/actions/workflows/standards.yml/badge.svg)](https://github.com/drakeg/madmallard-repository-standards/actions/workflows/standards.yml) [![License](https://img.shields.io/github/license/drakeg/madmallard-repository-standards)](https://github.com/drakeg/madmallard-repository-standards/blob/HEAD/LICENSE) [![Issues](https://img.shields.io/github/issues/drakeg/madmallard-repository-standards)](https://github.com/drakeg/madmallard-repository-standards/issues) [![Pull requests](https://img.shields.io/github/issues-pr/drakeg/madmallard-repository-standards)](https://github.com/drakeg/madmallard-repository-standards/pulls)
<!-- madmallard-badges:end -->

Shared, open-source engineering standards and portable automation for Mad Mallard projects. This repository is a **template** and a source of reusable tooling; adopting its conventions never means replacing an application's code or documentation.

## Capabilities

- Generate verified, dynamic README badges for detected local technologies and configured GitHub Actions.
- Audit one or multiple local repositories for missing standard documents.
- Run safely in **dry-run** mode by default; updates are opt-in and repeatable.
- Follow sprint planning, code review, security, contribution and semantic release guidance.

## Quick start

Requires Python 3.9+ and Git; GitHub CLI is optional for checking existing published releases.

```bash
python3 scripts/badges.py --repo /path/to/project --mode dry-run
python3 scripts/badges.py --repo /path/to/project --mode write
python3 scripts/badges.py --repo /path/to/project --mode check
python3 scripts/audit.py --repo /path/to/project --format text
python3 scripts/audit.py --repo /path/to/project --check --format json
python3 -m unittest discover -s tests -v
```

Audits emit JSON by default, reporting `status`, `missing`, `exceptions`, and `errors` per repository. Use `--format text` for readable output and `--check` for a failing exit code on any violation or invalid policy. The opt-in `.madmallard-standards.json` policy is local to each repository:

```json
{
  "version": 1,
  "ignore_missing": ["RELEASES.md"],
  "reason": "Release notes are maintained in the parent monorepo"
}
```

Only required documentation filenames may be exempted. A nonempty justification is mandatory. Invalid policies fail closed and reported exemptions remain visible. No exceptions change badge validation or application code.

For multiple projects, repeat `--repo`. No changes are made in dry-run or check mode. A write changes only the README between bounded badge markers, or inserts a new block after its first H1. Back up changes and review the diff before committing. The generator never copies whole application README files from this template.

## Badge policy

Technology badges require evidence from files such as manifests, Dockerfiles, Compose files, Terraform, or verified dependency declarations. npm dependency versions appear only when an exact resolution is present in a compatible v2/v3 `package-lock.json`, and the root lockfile's declared dependency matches `package.json`. Version badges are labeled **(locked)** because they describe a dependency resolution, not a running application or production deployment. Manifest ranges without a matching lockfile never produce a version badge. Other technologies continue to use versionless badges until a trustworthy version source is implemented. GitHub Actions badges link to real workflow filenames and reflect GitHub's live status. License badges require an existing license file; release badges require a published release verified with `gh release view`. Issue and PR badges are live GitHub statistics. Detection is conservative rather than exhaustive: missing badges are preferable to false claims.

Project-specific badge edits can be reapplied with `scripts/badges.py --mode write`; do not manually duplicate the bounded block. Existing README content is retained. See [templates](templates/), [contributing](CONTRIBUTING.md), [agent guidance](AGENTS.md), and [adoption instructions](ADOPTION.md).

## GitHub template and adoption

Choose **Use this template** on GitHub to start a new repository containing the standards skeleton. For existing apps, copy only the relevant files and scripts, customize the documentation, and open a reviewable PR. See [ADOPTION.md](ADOPTION.md) for detailed commands. No automation here automatically pushes to external repositories.

## Development and governance

Current delivery scope is tracked in [SPRINTS.md](SPRINTS.md) and [BACKLOG.md](BACKLOG.md). [RELEASES.md](RELEASES.md) defines release triggers and semantic versioning; [SECURITY.md](SECURITY.md) explains responsible disclosure. Contributions use reviewable PRs and passing required checks; formal GitHub Review approval is optional unless a repository explicitly requires it. Reuse is encouraged under the repository's [MIT License](LICENSE).

## First-deployment account setup

Every application with authentication must provide a documented, usable first-run administrator setup workflow. On a fresh installation, guide the operator to create their own initial administrator account before normal login. Automatically show the browser owner-creation form before normal login on an uninitialized installation. Never require an application-generated or operator-entered setup token, preconfigured administrator credentials, or a terminal command for first-run account creation. Use a trusted installation context (local/private access or existing hosting access controls) until the owner claims the installation. Use database-backed authentication and framework password hashing and validation. Close bootstrap registration atomically after successful setup, including concurrent requests; never promote subsequent registrants automatically. Preserve existing accounts and data on upgrades and restarts. Do not ship default credentials or log passwords. Document administrator recovery and test fresh installation, successful setup, repeat/concurrent attempts, existing installations, and normal login. Include these acceptance criteria in the MVP deployment checklist.

## Mandatory self-owned authentication

Every project, current or new, that has accounts must build its own authentication: accounts, password hashing, sessions, recovery and roles live in the project's own code and its own database tables. Never use a vendor's authentication service (for example Supabase Auth, Neon Auth, Firebase Auth, Clerk or Auth0), and never depend on vendor-managed user tables, vendor-issued sessions or database policies tied to them, such as Supabase `auth.users` and `auth.uid()`. Vendor authentication locks us, and anyone else running the software, to that vendor. A managed database such as Supabase or Neon may still be used as plain, replaceable PostgreSQL.

Use maintained open-source, self-hosted libraries or framework authentication for password hashing and sessions; do not invent cryptography. SSO through standard protocols may be offered as an optional, replaceable addition, but the application must work fully without it. Existing projects using vendor authentication must prioritize migrating off it, with a tested migration that preserves existing accounts and data and documents any password reset users need.

## Independent deployment and customer branding

Every project must follow [DEPLOYMENT_PORTABILITY.md](DEPLOYMENT_PORTABILITY.md): independent installation, operator-selected supported infrastructure and integrations, portable configuration and data, and customer-controlled identity. Mad Mallard Solutions attribution belongs in a modest license/developer footer (or About/legal panel when appropriate), never in application headers. Verify supported deployment claims and track gaps before release.

## Mandatory Sprint 0 application foundation

Every interactive application must ship database-backed individual accounts, secure first-run owner creation, login/logout, revocable sessions, server-enforced role-based authorization, and an administration GUI from its first usable deployment. Owners can delegate administrative permissions; do not equate every administrator with the owner. Use maintained authentication libraries/frameworks, secure password hashing and recovery, and prohibit default credentials. First-run browser setup must not require a setup token; use existing hosting access restrictions or private installation access until claimed, with atomic closure. Admins must be able to manage users, roles, application settings and customer branding without editing environment variables or redeploying. Persist validated settings and audit administrative changes; restrict secret visibility and never log credentials. Environment variables or secret stores are for infrastructure bootstrap (database connection, encryption/identity keys), not routine application preferences. Support documented operator-selected database/deployment configurations, migrations, backups and recovery. Do not claim support for untested engines. Sprint 0 acceptance requires tests for setup, login/logout, session revocation, permission denial, settings persistence, upgrade and restart. Existing projects must prioritize remediation before adding unrelated features. Noninteractive libraries/CLI-only utilities must document why a GUI/account system is inapplicable, not add unnecessary infrastructure.

## Pre-merge review

Follow [CODE_REVIEW.md](CODE_REVIEW.md) for OpenCodeReview delegation, evidence and fallback requirements.

## Mandatory Django admin theme

Django applications using Django admin must follow the [central administration appearance standard](https://github.com/drakeg/madmallard-repository-standards/blob/main/DEPLOYMENT_PORTABILITY.md#mandatory-django-administration-appearance) from Sprint 0. Share the product's visual identity and customer branding across login and admin screens while preserving native permissions, security and accessibility. Include automated, desktop/mobile visual and deployed static-asset verification in acceptance criteria.

## GitHub-first autonomous Paperclip development

The organization-wide [Paperclip GitHub-first standard](PAPERCLIP_GITHUB_FIRST.md) defines independent agent execution, exact-SHA GitHub-hosted PR publication, required CI, secrets policy and deployment placement. GitHub hosts code/PR/CI/static Pages; Vercel is for dynamic application hosting where warranted. The MacBook Pro is optional, not a required CI runner or PR proxy. This standard includes a reusable workflow, but an independent always-on Paperclip coordinator must still be provisioned and proven before retiring the local instance.
