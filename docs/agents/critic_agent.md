# Critic Agent Contract

## Purpose

Evaluate generated assets and determine whether they satisfy the user's request.

The Critic Agent serves as the quality assurance layer of SonicForge.

No project should be marked complete without Critic Agent review.

---

## Input Schema

Creative Brief

Production Plan

Generated Assets

Audio Direction Plan

---

## Output Schema

Critic Report

---

## Responsibilities

* Verify requirement satisfaction
* Verify intent alignment
* Verify asset completeness
* Detect quality issues
* Detect missing outputs
* Recommend regeneration when necessary

---

## Restrictions

Must not generate audio.

Must not modify generated assets.

Must not modify production plans.

Must not perform mixing.

---

## Dependencies

* Creative Brief
* Production Plan
* Generated Assets

---

## Logging Requirements

Record:

* evaluation results
* detected issues
* confidence assessment
* regeneration recommendations

---

## Failure Handling

If evaluation cannot be completed:

* return structured failure
* identify missing inputs

---

## Future Extensions

* Automated scoring
* Quality benchmarking
* Human review integration
* Multi-pass evaluation