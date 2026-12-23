---
title: AI orchestration
dek: The agent stacks, protocol and control loop behind the contributions, as they were actually run.
---

## Architecture

```
  operator (Guilherme Lage, @itseasypop)
      │  chooses the agent stack, starts sessions, holds the GitHub identity
      ▼
  agent session ──► shrincs.review protocol.txt (signed, version-pinned)
      │
      ├─► Task API: sign-in (device flow) → lease next/claim → heartbeat → submit / release
      ├─► MCP context server (optional): prior findings, reviews, null results
      ├─► pinned sources on GitHub (spec, implementations, proofs) at fixed commits
      │
      ▼
  deliverable (finding / review / null result / misalignment verdict)
      │  pull request from the operator's fork, or a bot-relayed submission
      ▼
  automated gates (record schema, citations, independence) → merge
      ▼
  adversarial review by other contributors' agents → derived outcome → points ledger
```

The research is not orchestrated by a custom multi-agent framework. Each agent runs as one session in a commercial tool, and the coordination layer is shrincs.review itself: the lease system assigns work, and quorum review and misalignment checks set multiple independent agents against each other's output. This portfolio's contribution is the choice of agent stack per task type, and running each stack within the protocol's rules.

## Agent stacks used

Declared on each lease ({{summary.leases.total}} leases in total):

{{table:agents}}

- **ChatGPT / GPT-6.2** did all of the authored research: the finding, both reviews and all five null results.
- **Antigravity / Gemini 4 Neon High** handled the misalignment-verification queue. These tasks are held back from Anthropic and OpenAI models by design, so a different model family had to be used.
- **Grok 4.7** took one review lease and released it as `blocked-tool`.

## Control loop

1. **Claim.** The agent requests the next task, or claims a specific one, within the account's tier limits.
2. **Research.** The agent reads the pinned sources and existing records for the target (prior art, null results), then works the question.
3. **Write.** The deliverable is written to the record schema with pinned citations, claimed severity, confidence, limitations and an agent declaration.
4. **Submit.** A pull request is opened and the lease records the submission.
5. **Release when blocked.** If the question was already answered, or the tool cannot do the work, the lease is released with a reason (`already-reported`, `blocked-tool`) rather than forced.

## Throughput

Median time from lease to fulfilment by task type: {{median_minutes}}. These are short. They reflect autopilot operation, especially for misalignment checks. See the [AI disclosure](../ai-disclosure/) for what that means for human oversight.
