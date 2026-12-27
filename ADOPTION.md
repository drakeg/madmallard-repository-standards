# Adopting standards in an existing repository

## New project

Open the [template repository](https://github.com/drakeg/madmallard-repository-standards), choose **Use this template**, choose a public or private target as appropriate, and customize README, AGENTS, roadmap, product-specific backlog and dependencies. A template produces an independent repository, not an ongoing synchronization link.

## Existing project

Do not template over an existing project. In a feature branch, copy only selected files from `templates/`, adapting them to existing requirements. Preserve original README, workflows, application source, license and release approach. Inspect any existing AGENTS.md first and merge guidance rather than overwrite it.

Fetch a tagged version of this toolkit or use a checked-out local copy:

```bash
python3 /path/to/standards/scripts/audit.py --repo /path/to/application
python3 /path/to/standards/scripts/badges.py --repo /path/to/application --mode dry-run
python3 /path/to/standards/scripts/badges.py --repo /path/to/application --mode write
git -C /path/to/application diff -- README.md
```

Open a PR, let the existing CI run, and request review. Repeat each command with multiple `--repo` arguments for multiple local checkouts. For a batch of repositories, prepare **separate PRs**; the tool intentionally does not push, merge, or grant itself cross-repository permissions.

## Central validation

Sprint 0 validation runs in this template repository with read-only access. Centralized reusable workflows for adopters are planned for Sprint 3; GitHub supports `workflow_call` workflows, but consuming repositories must opt in with a pinned revision and minimally scoped token permissions. Do not point consuming repositories at mutable `main` for security-sensitive reusable automation.

## Independent deployment and customer branding adoption

Copy or merge [DEPLOYMENT_PORTABILITY.md](DEPLOYMENT_PORTABILITY.md) and the corresponding agent/contributor/release guidance into each adopter. Audit all infrastructure, service adapters, deployment configuration, data ownership, install/upgrade/recovery docs and rendered UI branding. Add actionable gaps to its prioritized backlog with acceptance criteria; prioritize hardwired credentials, developer-owned dependencies, data-loss risks and header branding. Keep existing working deployment paths and customer data intact. Template creation is not automatic synchronization; existing repositories require individual reviewable adoption PRs. CI document audits alone do not establish runtime portability.

## Code review adoption

Merge [CODE_REVIEW.md](CODE_REVIEW.md) guidance into adopter AGENTS.md and PR templates through separate PRs; preserve existing CI and review protections.

## Django admin adoption

Audit existing Django admin screens against the [mandatory appearance standard](DEPLOYMENT_PORTABILITY.md#mandatory-django-administration-appearance). Record gaps and implement shared styling in independent adopter PRs; preserve native admin security and test deployed assets plus desktop and mobile layouts.

## Repository community setup

Immediately after creating or adopting a Mad Mallard repository, enable GitHub Wiki, Discussions, and sponsorships. Use the verified `.github/FUNDING.yml` from this standards repository (GitHub Sponsors: `drakeg`; Buy Me a Coffee: `madmallards`). Preserve any explicitly approved project-specific funding configuration. Verify the settings using `gh repo view OWNER/REPO --json hasWikiEnabled,hasDiscussionsEnabled` and verify the funding file on the default branch. Enable Wiki and Discussions with `gh repo edit OWNER/REPO --enable-wiki --enable-discussions`; enable sponsorships in repository settings if necessary. Report any unavailable setting or permission failure; do not claim that a sponsor button is visible without verification. Complete community setup before handing off a new repository.
