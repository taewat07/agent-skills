---
name: tdd
description: Implement testable features and regression fixes through the red-green-refactor loop. Use when behavior can be expressed through automated tests, especially for public interfaces, business rules, integrations, and previously failing cases. Do not use for documentation-only, generated, or inherently visual changes without a stable automated oracle.
---

# Test-driven development

Test behavior through public interfaces. Avoid tests coupled to private implementation details.

## Red

1. Define one observable behavior and acceptance condition.
2. Write the smallest test that proves the behavior is missing or broken.
3. Run it and confirm it fails for the expected reason.
4. If it passes, repair the test or verify the behavior already exists before writing code.

## Green

1. Implement the smallest production change that satisfies the failing test.
2. Run the targeted test.
3. Run relevant neighboring tests.
4. Do not add unrelated behavior or speculative abstraction.

## Refactor

Improve names, structure, duplication, and interfaces while preserving behavior. Run the affected tests after each material refactor.

## Test quality

- Prefer real collaborators and integration-style paths within the process boundary.
- Mock only uncontrollable, slow, destructive, or external boundaries.
- Assert outcomes and externally visible state, not internal call sequences.
- Cover meaningful success, failure, and boundary behavior.
- Keep tests deterministic and independent.
- Ensure a regression test fails when the correction is removed.

## Completion gate

Report:

- failing test and expected failure;
- production change;
- targeted and broader test results;
- refactoring performed;
- untested risk, if any.

Use `verification-before-completion` before claiming the implementation is complete.
