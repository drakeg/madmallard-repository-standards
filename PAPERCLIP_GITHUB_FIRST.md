# Paperclip GitHub-first standard — all Mad Mallard repositories

## Required architecture

The owner's MacBook Pro is **optional**. It is not a required worker host, GitHub credential proxy, agent scheduler, or PR publisher.

- **GitHub:** public source repositories, branches, Issues/Sprints, reviewable PRs, CI, releases, artifacts, security checks, and GitHub Pages for static sites.
- **Vercel:** dynamic authenticated web apps/APIs and preview environments when useful and supportable on a free tier. Do not deploy a purely static site to Vercel when GitHub Pages is sufficient.
- **Database:** the application's chosen persistent DB (for example an existing Supabase Postgres); do not assume GitHub Pages has server functionality. Protect production credentials and data.
- **Paperclip agent execution:** separately available, authorized cloud coordinator and sandboxed runner; GitHub Actions can run **bounded** non-interactive development/test jobs, but cannot serve as an unlimited always-on agent process. Verify an actual independent runner, model access, quota, uptime and costs before retiring the local Paperclip instance. No new paid services without owner approval.

## End-to-end agent contract

1. Paperclip coordinator assigns a concrete engineering issue and acceptance criteria to an engineering agent, not IT/QA as a substitute.
2. Independent runner fetches current default branch, respects `AGENTS.md`, uses an isolated `paperclip/<agent>/<task>` branch, implements and tests actual changes, and commits.
3. The runner authenticates to GitHub through a narrowly scoped GitHub App (preferred) or short-lived token. It pushes **only its namespaced branch**. Never commit or print tokens.
4. The runner dispatches the caller repo's `paperclip-pr-publish.yml` workflow on the repository's default branch with branch, exact 40-character SHA, and a real open GitHub issue number. This workflow invokes central `paperclip-pr-publisher.yml` via `workflow_call`.
5. The central GitHub-hosted workflow verifies repository, branch name, exact remote SHA, open issue, up-to-date base and change list; it creates a PR **without executing agent branch code**. CI checks run on PR with read-only permissions and no production secrets.
6. Agent fixes failed checks via reviewable commits and pushes. Publish success is measured by a real PR URL, verified CI, reviewer disposition and updated SPRINTS/BACKLOG/RELEASES docs. Status notes, local-only commits, blocked tickets and branches without a PR are not deliveries.

## Reuse in each repository

Add `.github/workflows/paperclip-pr-publish.yml`:

```yaml
name: Paperclip agent PR publication
on:
  workflow_dispatch:
    inputs:
      branch:
        description: "Branch paperclip/<agent>/<task>"
        type: string
        required: true
      expected_sha:
        description: "Exact 40-character commit SHA"
        type: string
        required: true
      issue:
        description: "Open issue number in this repository"
        type: string
        required: true
permissions:
  contents: read
  pull-requests: write
  issues: read
jobs:
  publish:
    uses: drakeg/madmallard-repository-standards/.github/workflows/paperclip-pr-publisher.yml@main
    with:
      branch: ${{ inputs.branch }}
      expected_sha: ${{ inputs.expected_sha }}
      issue: ${{ inputs.issue }}
```

Use a protected, reviewed release tag/commit SHA for the reusable workflow once proven, instead of mutable `@main`. Repository Settings → Actions → General must permit workflows to create pull requests. The publisher does not push commits or merge; branch protections and independent review still apply. Admins must grant only required permissions to the agent's GitHub identity. A token used to dispatch workflows requires Actions permission in addition to contents permission.

**Never use `pull_request_target` to execute untrusted PR code with write privileges.** The reusable publisher checks out only the approved standards repository on the repository's default branch, not the agent branch. Workflow, environment, and secret-related changes require manual PR publication. No production Supabase/Vercel credentials are granted to agent test jobs.

## Required proof before reporting migration complete

- Cloud agent runs and publishes a real, agent-authored PR with the owner's Mac **powered off**.
- CI passes, reviewer requirements and branch protections hold.
- Coordinator independently schedules and resumes assigned jobs, with demonstrated restart and safe credential handling.
- A documented free-tier capacity/cost plan supports the actual expected load.
- Obsolete host-side PR dispatchers are disabled **only after** successful proof. No production data is migrated or reset to implement this policy.

Implementation reference: issue #18. First consumer: SiteScout issue #87.
