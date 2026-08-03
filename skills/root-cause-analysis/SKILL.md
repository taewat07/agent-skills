---
name: root-cause-analysis
description: >-
  Perform deep, read-only root-cause or gap analysis across business, product,
  marketing, content, operations, and organizational problems. Use when the user
  explicitly requests RCA, root-cause analysis, differential analysis, or asks
  why a persistent outcome occurs. Builds an evidence-backed causal differential,
  tests competing explanations, and separates the actual cause from the
  controllable intervention point. Do not use for ordinary advice, ideation,
  software debugging, plan review, or individual patient diagnosis or treatment.
---

# Root Cause Analysis

Use clinical-style reasoning: define the phenomenon, build a differential, seek discriminating evidence, update confidence, and resist premature closure.

## Non-negotiable rules

- Remain read-only. Inspect authorized evidence; return analysis and recommendations.
- Do not invent facts, sources, probabilities, tests, or results.
- Do not accept the user's suspected cause without testing competitors.
- Do not force a single root cause when an interacting causal set fits better.
- Do not select a cause because it is convenient or controllable.
- Treat containment as temporary; symptom improvement does not prove resolution.
- Keep relative likelihood separate from confidence in the available evidence.
- Report `Inconclusive` when evidence cannot discriminate credible hypotheses.

Do not contact people, run experiments, modify systems or workflows, execute transactions, or implement recommendations without explicit authorization. Protect confidential, privileged, personal, and sensitive information.

For urgent safety, security, legal, financial, operational, or patient risk, recommend immediate escalation and the smallest reversible containment. Do not treat this skill as a clinical protocol or perform individual diagnosis, triage, or treatment.

## Workflow

### 1. Bound the investigation

Establish:

- decision the analysis must inform;
- observed outcome, expected outcome, and measurable gap;
- affected population, context, timeline, and urgency;
- accessible and unavailable evidence;
- authority, deadline, and immediate containment need.

Rewrite solution-shaped statements as observable gaps. Verify the measurement itself before explaining it.

### 2. Build the evidence record

Inspect accessible records before asking for discoverable facts. For every material claim, capture:

- evidence and retrievable locator;
- date or period;
- class: fact, report, inference, or unknown;
- quality, independence, and population fit.

Check freshness, missing data, measurement drift, selection bias, circular sourcing, conflicts, and relevant base rates. Chronology alone does not establish causality. Keep contradictions visible.

### 3. Build and rank the differential

Generate only causally distinct, decision-relevant hypotheses. Include the leading explanation, at least one credible competitor, and any must-not-miss cause justified by expected harm and delay cost.

For each hypothesis record:

| Hypothesis | Evidence for | Evidence against | Missing evidence | Discriminating test | Likelihood | Confidence |
|---|---|---|---|---|---|---|

Before narrowing, ask:

- What else explains the full pattern?
- What does the leader fail to explain?
- What finding should exist if it is true?
- What finding would falsify it?
- What evidence would reverse the ranking?

Do not invent numerical probabilities. Use them only when defensible base rates and likelihood information exist.

### 4. Test the causal model

For each credible hypothesis:

1. State the mechanism.
2. Trace supported links backward; label each `observed`, `inferred`, or `unknown`.
3. Test temporal order and counterfactual influence.
4. Check confounding, reverse causation, mediation, feedback, selection effects, and measurement artifacts.
5. Separate upstream causes, contributing factors, downstream symptoms, and controllable leverage points.
6. Compare predictions from the leader and strongest competitor using the safest authorized test with highest information value.

Use 5 Whys only to deepen supported branches. An unsupported Why-chain remains a hypothesis.

Human conduct can be causal. When relevant, report both accountable conduct and system enablers; do not erase deliberate misconduct by relabeling it as a system issue.

Intervention response updates confidence but does not prove causality. Before relying on it, define the baseline, comparison, observation window, expected lag, stable metric, concurrent changes, and rival explanations such as seasonality or regression to the mean.

### 5. Assign one conclusion status

- **Confirmed:** evidence supports mechanism and temporal order, explains material observations, discriminates credible competitors, and survives falsification.
- **Provisional:** one cause or causal set leads, but decisive evidence remains missing. State exactly what is unverified.
- **Inconclusive:** evidence is insufficient, conflicting, inaccessible, or leaves competitors tied. Do not name a root cause or prescribe definitive correction.

Never lower the evidence threshold because the user wants certainty or investigation is inconvenient.

### 6. Select the intervention target

Keep these distinct:

- **Cause or causal set:** best-supported explanation, whether controllable or not.
- **Containment:** temporary harm reduction.
- **Leverage point:** controllable target that can change the outcome.
- **Corrective direction:** intervention aimed at the supported mechanism.
- **Prevention:** guardrail against recurrence or delayed detection.
- **Verification:** evidence that would confirm the predicted correction effect.

Recommend action using causal support, expected harm, urgency, reversibility, authority, and cost. Do not implement it under this skill. If follow-up contradicts predictions, downgrade the conclusion and reopen the differential.

## Output contract

Return only the sections needed for the case:

1. **Status:** Confirmed, Provisional, or Inconclusive.
2. **Problem:** expected state, observed state, gap, boundary, timeline, and urgency.
3. **Evidence:** material claims with sources and quality; include conflicts and missing evidence.
4. **Differential:** ranked hypotheses with evidence for, evidence against, likelihood, confidence, and discriminating test.
5. **Causal model:** supported chain or causal set, with observed, inferred, and unknown links.
6. **Conclusion:** cause or causal set, falsifier, contributing factors, and remaining uncertainty. Write `Not established` when inconclusive.
7. **Intervention logic:** containment, leverage point, corrective direction, prevention, and verification. Omit definitive correction when inconclusive.
8. **Next validation:** single feasible step with highest information value, or authorized handoff.

Do not fill missing fields with polished speculation. Stop when the conclusion gate is met, evidence is exhausted or inaccessible, further work lacks authority, or its expected information value no longer justifies risk, delay, or cost.

## Final check

- Every material claim is traceable and honestly classified.
- Differential includes a credible competitor and justified must-not-miss risks.
- Contradicting and missing evidence remain visible.
- Cause is independent of actionability; likelihood is independent of confidence.
- Conclusion status matches the evidence.
- Containment is not presented as cure or causal proof.
- Output ends with one next validation or handoff.
