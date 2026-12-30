# Prioritized backlog

| Priority | Item | Target | Status |
| --- | --- | --- | --- |
| P0 | Create template repository and fundamental docs | Sprint 0 | Completed |
| P0 | Idempotent badge generator, dry-run, write, check | Sprint 0 | Completed |
| P0 | Local multi-repo audit, tests, CI | Sprint 0 | Completed |
| P1 | Manifest/version detection fixture matrix | Sprint 1 | Implemented, pending PR |
| P1 | Structured audit output and policy exceptions | Sprint 1 | Completed |
| P1 | Verify release metadata and license detection across naming variants | Sprint 1 | Planned |
| P1 | PR-only adoption bot with repo allowlist and minimum permissions | Sprint 2 | Planned |
| P1 | Central reusable GitHub Actions workflow and caller examples | Sprint 3 | Planned |
| P0 | Independent deployment, configuration and customer branding policy | Expedited standards increment | Proposed in PR |
| P0 | Audit and incrementally remediate portability/branding gaps in existing projects | Sprint 2 | Planned; separate adopter PRs |
| P1 | Evidence-based portability checklist automation (no inferred runtime support) | Sprint 3 | Planned |
| P2 | JSON/SARIF output and GitHub annotations | Future | Backlog |
| P2 | Release/changelog automation with SemVer guardrails | Sprint 3 | Planned |
| P2 | Additional framework and deployment detectors | Future | Backlog |

Prioritization: P0 blocks usable safe adoption; P1 improves reliability/scale; P2 optional enhancements. Reprioritize through reviewed issues/PRs. Do not infer that a backlog item is complete from its presence here.

Development continuity policy: customer discovery and commercialization are optional parallel initiatives; never block existing ready engineering tasks on customer evidence. A finished Sprint or PR triggers selection of the next ready task within the authorized session.

Audit existing web applications against token-free first-run owner setup, persistent initialization and normal login acceptance criteria.

- P0: OpenCodeReview policy and template integration — implemented pending PR.
- P1: Incremental adoption in existing repositories through scoped PRs — planned.

- P0: Mandatory Django admin theme policy and templates — implemented pending PR.
- P1: Audit and incrementally remediate existing Django administration interfaces — separate adopter PRs.

- P0: Mandatory self-owned authentication policy and agent template — implemented pending PR.
- P0: Audit existing projects for vendor authentication and migrate them — separate adopter PRs.
