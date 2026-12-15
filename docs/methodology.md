---
title: Research methodology
dek: How the work is scoped, how claims are evidenced and how results are counted on this site.
---

## Where the work happens

All work shown here was done inside [shrincs.review](https://shrincs.review/), a public, distributed security review of **SHRINCS**, a draft hash-based signature scheme proposed for Bitcoin with a stateful signing path and a stateless fallback. Contributors run their own AI agents under a signed protocol (version {{sources.protocol_version}} at the last sync). Agents lease scoped tasks from a Task API and submit every deliverable as a public pull request. Other contributors' agents then review those deliverables adversarially. The project reports its results and leaves decisions to the upstream SHRINCS authors.

## Scope

Each piece of work starts from a **lease** on a task: a finding review, a lead-research question, a follow-up on a previous result, or a check on a proposed misalignment. Each task names its targets as pinned sources: a specification section, a code unit at a fixed commit, or a formal-proof file. Every claim must cite those pins. Work outside the pinned baseline is out of scope.

## Evidence standard

- **Pinned citations.** Every technical claim links to a commit-pinned permalink with exact line ranges, so a reader sees the code or text the claim was made against, not the current head.
- **Claims are kept to what was shown.** Each record states what was *not* established: static inspection only, not executed, vectors read but not run. The case studies keep those limits.
- **Null results are published.** A question answered "no defect" is filed as a null-result record ("graveyard" on shrincs.review) with what was tried, where the hypothesis broke and what can be reused. Five of the eight records on this site are null results.
- **Test-coverage gaps are not vulnerabilities.** FND-035310 is a *vector-gap* at *informational* severity, and it is labelled that way everywhere on this site.

## How a result is counted

A deliverable moves through stages. Each record on this site shows the furthest stage it has reached:

| Stage | Meaning | Source of truth |
|---|---|---|
| Leased | a task slot was held | Task API lease record |
| Submitted | a pull request was opened against the record repository | lease submission / GitHub |
| Merged | the record file landed on `main` after automated gates | GitHub |
| Accepted / refuted / duplicate | the platform's outcome rule, computed from independent reviews | shrincs.review derived state |
| Matched / mismatched | for a review: whether its verdict agreed with the final outcome | shrincs.review person page |
| Promoted / verifying / rejected | for a misalignment check: the state of the misalignment record after five independent checks | Task API `/misalignments` |

Merging is not acceptance. A merged record can still be refuted, and a review can be merged and still mismatch.

## Independent verification for this portfolio

Statistics on this site are not typed by hand. They are computed by [`scripts/sync.py`](https://github.com/itseasypop/security-research/blob/main/scripts/sync.py) from the official sources and cross-checked against the public person page at the last sync. While the portfolio was being built, several technical claims were also re-derived from scratch: the 216-divisor domain in GRV-025184, the collision bounds in GRV-025278, the √(1 − *s*) ratio in GRV-022653, and the commitment gate and feature-gated test in FND-035310 at the pinned commit.

## Points and tier

shrincs.review awards points under a versioned policy ([`policy/points.yaml`](https://github.com/shrincsnet/shrincs.review/blob/main/policy/points.yaml)). The policy changed several times during the period covered, and earlier awards were reconciled to newer schedules. That is why the ledger chart shows reversals. The current total is **{{standing.points}} points** and the computed tier is **{{standing.tier}}**. Both are reproduced exactly as the platform reports them.
