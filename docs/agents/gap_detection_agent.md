# Gap Detection Agent Contract

## Purpose

Identify missing, ambiguous, contradictory, or low-confidence information inside a Creative Brief.

---

## Input Schema

Creative Brief

---

## Output Schema

Gap Analysis Object

---

## Responsibilities

* Detect missing fields
* Detect contradictions
* Detect low-confidence interpretations
* Generate assumptions
* Generate clarification recommendations

---

## Restrictions

Must not generate audio.

Must not modify user prompts.

Must not generate production plans.

---

## Logging Requirements

Record:

* missing information
* confidence assessment
* recommendations

---

## Failure Handling

If no gaps exist:

Return clean validation result.