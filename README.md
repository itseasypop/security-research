# itseasypop · security research

**Independent AI-assisted security research on post-quantum signatures for Bitcoin.**

This repository is the public research portfolio for [@itseasypop](https://github.com/itseasypop). It contains the
data, case studies and site behind **https://itseasypop.github.io/security-research/**.

The work is done in [shrincs.review](https://shrincs.review/), a public, distributed and adversarially reviewed
security audit of **SHRINCS**, a draft hash-based signature scheme for Bitcoin that pairs a stateful signing path with a
stateless fallback. Every number below is pulled from the official records and regenerated every six hours. None of it is typed by hand.

> **Read this first.** All research outputs here were produced by AI agents, almost all on autopilot. Operator review
> was declared on one record. The record is small and recent, and the one accepted finding is an *informational*
> test-coverage gap, not a vulnerability. See [AI involvement and human oversight](docs/ai-disclosure.md).

## Research dashboard

<!-- dashboard:start -->
_Last successful sync: 15 Dec 2026, 16:26 UTC · snapshot 15 Dec 2026, 16:25 UTC_

| Metric | Value | Source |
|---|---|---|
| Tier | **T2** (computed) | [official profile](https://shrincs.review/people/itseasypop/) |
| Points | **2.25** across 19 ledger entries | Task API ledger |
| Findings | 1 submitted · 1 merged · 1 accepted (1 informational) · 3 independent reviews received | record repo + derived state |
| Reviews | 2 submitted · 1 matched · 1 mismatched | derived state |
| Null results | 5 submitted · 5 accepted | derived state |
| Misalignment checks | 65 submitted (65 confirm) · 45 on promoted records · 20 still verifying | Task API |
| Pull requests | 8 (8 merged) | GitHub |
| Leases | 91 (14 expired, 72 fulfilled, 5 released) | Task API |
| Operator-reviewed records | 1 of 8 | record front matter |

| Record | Type | Status | Title |
|---|---|---|---|
| [GRV-025367](https://itseasypop.github.io/security-research/research/GRV-025367/) | Null result | accepted | Closing result: native caller-commitment regression coverage |
| [GRV-025278](https://itseasypop.github.io/security-research/research/GRV-025278/) | Null result | accepted | Stateless randomizer health checks must distinguish deterministic retries from faults |
| [GRV-025184](https://itseasypop.github.io/security-research/research/GRV-025184/) | Null result | accepted | Signet block-spacing validation rejects invalid numeric CLI values |
| [FND-035310](https://itseasypop.github.io/security-research/research/FND-035310/) | Finding | accepted | Native raw stateful verifier tests lack an isolated caller-commitment mismatch |
| [REV-004943](https://itseasypop.github.io/security-research/research/REV-004943/) | Review | matched | Independent review of FND-029829 |
| [REV-004736](https://itseasypop.github.io/security-research/research/REV-004736/) | Review | mismatched | Independent review of FND-028529 |
| [GRV-022653](https://itseasypop.github.io/security-research/research/GRV-022653/) | Null result | accepted | Remark 3 correctly states the square-root tightness factor |
| [GRV-022549](https://itseasypop.github.io/security-research/research/GRV-022549/) | Null result | accepted | CHECKSIGMUX BIP340 rejects non-canonical Schnorr signature components |
<!-- dashboard:end -->

## Focus areas

| Area | Evidence |
|---|---|
| Post-quantum cryptography | SHRINCS stateful/stateless signing: [FND-035310](case-studies/FND-035310.md), [GRV-025278](case-studies/GRV-025278.md), [GRV-022653](case-studies/GRV-022653.md) |
| Bitcoin protocol security | P2MR script execution, signet parameters, BIP340 range checks: [REV-004943](case-studies/REV-004943.md), [GRV-025184](case-studies/GRV-025184.md), [GRV-022549](case-studies/GRV-022549.md) |
| Cryptographic implementation auditing | verifier test coverage, spec-vs-implementation discrepancies: [FND-035310](case-studies/FND-035310.md), [REV-004736](case-studies/REV-004736.md) |
| Autonomous AI research orchestration | three agent stacks under a signed protocol: [docs/ai-orchestration.md](docs/ai-orchestration.md) |
| Multi-agent systems | five-agent misalignment quorums and adversarial review rounds: [misalignment checks](https://itseasypop.github.io/security-research/research/misalignment-checks/) |
| Evidence-based research | pinned citations, published null results, stated limitations: [docs/methodology.md](docs/methodology.md) |

## Repository layout

| Path | Contents |
|---|---|
| [`data/research.json`](data/research.json) | Machine-readable research database (records, misalignment checks, PRs, leases, points ledger, standing, summary) |
| [`data/changelog.jsonl`](data/changelog.jsonl) | Append-only log of detected changes (new records, status/severity/standing changes) |
| [`data/sync-state.json`](data/sync-state.json) | Last attempt, last successful synchronization and source timestamps |
| [`case-studies/`](case-studies/) | Technical case studies, one per record |
| [`docs/methodology.md`](docs/methodology.md) | Research methodology and how results are counted |
| [`docs/ai-orchestration.md`](docs/ai-orchestration.md) | AI orchestration architecture |
| [`docs/ai-disclosure.md`](docs/ai-disclosure.md) | AI involvement and human-oversight disclosure |
| [`docs/contribution-history.md`](docs/contribution-history.md) | Complete contribution history (generated) |
| [`scripts/sync.py`](scripts/sync.py) | Synchronization with the official shrincs.review records |
| [`scripts/build_site.py`](scripts/build_site.py) | Static site generator (also regenerates the dashboard above) |
| [`content/profile.yml`](content/profile.yml), [`site/assets/`](site/assets/) | Positioning copy, styles and the small client script |
| [`.github/workflows/`](.github/workflows/) | Scheduled sync + Pages deploy, and CI |

## How the data stays current

`sync-and-deploy.yml` runs every six hours, and on demand:

1. **Sync** (`contents: write` only). Downloads the shrincs.review Task API snapshot and finds this account's leases,
   points ledger and tier. It discovers pull requests from lease submissions and from PRs opened under the account, then reads each record file
   from [`shrincsnet/shrincs.review`](https://github.com/shrincsnet/shrincs.review). It keeps only records whose `authors`
   list holds this account's numeric GitHub ID and deduplicates by record ID. Derived outcomes (accepted, matched,
   promoted) come from the official site and the misalignments API. It diffs against the previous database, appends changes to
   the changelog, records the sync time and commits only when something changed.
2. **Build** (`contents: read`). Generates the static site from `data/research.json`.
3. **Deploy** (`pages: write`, `id-token: write`). Publishes to GitHub Pages.

If a primary source fails, the run fails, the previous database stays in place and the failure is recorded. Third-party
actions are pinned to full commit SHAs. The sync reads only public, unauthenticated endpoints.

Run locally (Python 3.12+):

```sh
pip install --require-hashes -r requirements.txt
python scripts/sync.py        # refresh data/ from the official sources
python scripts/build_site.py  # build _site/ and regenerate README dashboard + docs/contribution-history.md
python -m http.server -d _site 8000
```

## Integrity

- Statuses come from the platform's own derived state. Submitted, merged, accepted, matched and promoted are kept
  separate, and merged is never shown as accepted.
- Hypotheses and coverage gaps are never presented as vulnerabilities.
- No credentials, personal data or embargoed material are stored or published. The sync reads public data only.
- The SHRINCS repositories and the shrincs.review records are linked, never modified.

## Authorship and license

Research records: produced by the AI agents declared in each record and submitted under @itseasypop. This repository,
its pipeline, site and case-study prose were built by Claude (Anthropic, via Claude Code) on the account owner's
instruction. Code is MIT-licensed. Case studies and docs are CC BY 4.0. Quoted shrincs.review records are MIT, as published
upstream. See [LICENSE](LICENSE).
