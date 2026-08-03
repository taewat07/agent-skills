---
name: systematic-debugging
description: Diagnose bugs, test failures, build failures, performance regressions, and unexpected technical behavior before proposing a fix. Use for technical failures that require reproduction, evidence gathering, data-flow tracing, hypothesis testing, and a root-cause correction.
---

# Systematic debugging

Do not modify production code until evidence identifies the failure mechanism.

## 1. Investigate

1. Read complete errors, warnings, logs, and stack traces.
2. Reproduce the failure with exact steps. If it is intermittent, characterize when it occurs.
3. Inspect recent changes, configuration, dependencies, and environment differences.
4. Trace invalid data or state backward from the symptom to its earliest incorrect origin.
5. For multi-component systems, inspect every boundary: input, output, state, and configuration propagation.
6. Preserve evidence and distinguish observation from inference.

If reproduction is impossible, improve diagnostics and gather more evidence. Do not guess.

## 2. Compare patterns

Find the closest working example in the same repository. Compare behavior, control flow, inputs, dependencies, configuration, and environment. Record every material difference before deciding which one matters.

## 3. Test one hypothesis

State one falsifiable hypothesis:

```text
Failure occurs because X. Evidence Y supports it. Test Z will distinguish it.
```

Run the smallest safe test that changes one variable. If evidence rejects the hypothesis, remove the test change and form a new hypothesis. Do not stack speculative fixes.

## 4. Fix the root cause

1. Use `tdd` to create the smallest failing regression test when behavior is testable.
2. Implement one focused correction at the earliest responsible boundary.
3. Run the reproduction, targeted tests, and relevant broader suite.
4. Confirm the original symptom is gone and no regression appeared.
5. Use `verification-before-completion` before reporting success.

After three failed correction attempts, stop modifying code. Reassess shared state, coupling, assumptions, and architecture with the user before another attempt.

## Report

- Symptom and reproduction.
- Evidence and root cause.
- Rejected hypotheses when material.
- Corrective change and why it addresses the mechanism.
- Verification commands and results.
- Remaining uncertainty or monitoring need.

Never present retries, timeouts, fallback behavior, logging, or symptom suppression as a root-cause fix. Use them only as explicit resilience or diagnostic measures.
