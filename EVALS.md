
# Agent Evaluation Report

## Project
Attendance & Parent Alert Agent

## Objective
Evaluate the agent using scripted conversations to check attendance
lookup, tool selection, human approval handling, and basic responses.

## Evaluation setup
- Evaluation dataset: `evals/conversations.yaml`
- Evaluation runner: `evals/run_evals.py`
- Results file: `evals/report.md`
- Framework: LangGraph
- Model: Project's configured LLM (OfflineLLM for local demo)

## Test coverage

A total of 20 scripted conversations were evaluated.

| Scenario | Test cases |
|---|---:|
| Student attendance lookup | 10 |
| Parent alert approval | 5 |
| Greetings | 3 |
| General questions | 2 |
| **Total** | **20** |

## Evaluation criteria

Each conversation is checked for:
1. Expected response text.
2. Expected tool invocation, where specified.
3. Correct pending approval action, where specified.

A test passes when all its specified expectations are satisfied.

## Evaluation results

| Run | Date | Pass rate | Main failures | Fix |
|---|---|---|---|---|
| Verified run | 30-12-2026 | 100% (20/20) | None | No fixes required |

## Summary

- Total conversations: 20
- Passed: 20
- Failed: 0
- Pass rate: 100%

All 20 scripted conversations passed successfully.

The agent correctly handled the tested attendance lookups, parent alert
approval requests, greetings, and general questions.

## How to run

From the project root:

```powershell
py evals/run_evals.py
```

The evaluation runner updates `evals/report.md` with the latest
pass/fail results.

## Limitations

- These are scripted evaluation scenarios, not real-world user testing.
- The evaluation checks expected tool calls and response text,
  but does not measure response quality or language accuracy.
- WhatsApp alerts and payment processing remain simulated.
- A passing result does not guarantee that every possible input
  or conversation will work correctly.
