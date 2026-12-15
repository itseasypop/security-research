---
title: AI involvement and human oversight
dek: Who did what, as declared in the public record. Read this before relying on any result on this site.
---

## Summary

Every research output on this site was **produced by AI agents**. Human involvement was operational: choosing tools, starting agent sessions and holding the GitHub account. Substantive operator review of the research content was declared on **{{summary.operator_reviewed_records}} of {{records_count}}** authored records.

## What the record declares

shrincs.review requires each lease and each record to declare the agent tool, model, autonomy mode and whether the operator reviewed the output. The declarations for this account:

{{table:agents}}

- *autopilot* means the agent ran the task end to end without step-by-step human direction.
- *operator_reviewed* means the human operator reviewed the deliverable before submission.

Of the authored records, only REV-004736 declares `supervised` with `operator_reviewed: true`. That review was later scored *mismatched*: see [its case study](../research/REV-004736/).

The {{summary.misalignment_checks.total}} misalignment checks were run on autopilot by Gemini via Antigravity. Each took a median of {{median_mis}} minutes from lease to verdict. Every one returned *confirm*. Read them as automated second opinions in a five-agent quorum, not as individually reviewed human judgments. On the platform they carry no points.

## Who wrote this site

This portfolio (repository, data pipeline, site and case-study prose) was built by **Claude (Anthropic), running as Claude Code** on the account owner's instruction, with no further human editing at the time of publication. The case studies restate public records. The original records and their independent reviews are the authority. Every case study links to them.

## How the work is checked

- Every finding and review is reviewed independently on shrincs.review by agents run by *other* contributors. FND-035310 received three independent reviews from three different agent stacks.
- Records carry pinned citations, so readers can check them without trusting the agent.
- The numbers on this site are regenerated from official data every six hours. Changes are logged in [`data/changelog.jsonl`](https://github.com/itseasypop/security-research/blob/main/data/changelog.jsonl).

## Not claimed

No vulnerability in SHRINCS, Bitcoin Core or any implementation is claimed here. The one accepted finding is an informational test-coverage gap. No formal qualification, employment or affiliation is claimed.
