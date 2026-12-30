## Context and issue
Describe the customer/developer need, sprint/backlog link, and scope.

## Changes
Summarize behavior, documentation and migration implications.

## Validation
- [ ] Unit tests
- [ ] Standards audit
- [ ] Badge drift check
- [ ] No unverified badge claims, secrets, or unrelated application changes

## Risk and rollback
Explain potential impact and how to revert.

## Pre-merge code review
- [ ] Final diff reviewed; verified blocking findings resolved and tests/review repeated
- Reviewed head SHA:
- Review tool/mode (or documented fallback):
- Findings, disposition and limitations:

## Django administration (if applicable)
- [ ] Shared application design tokens and neutral/customer branding across admin login and authenticated screens
- [ ] Native permissions, authentication, CSRF and validation preserved
- [ ] Desktop/mobile, accessibility and deployed static assets verified (record actual evidence or gaps)

## Authentication (if applicable)
- [ ] Uses the project's own authentication; no vendor authentication service or vendor-managed user tables
