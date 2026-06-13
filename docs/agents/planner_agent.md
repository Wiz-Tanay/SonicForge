# Planner Agent Contract

## Purpose

Transform a validated Creative Brief into a detailed Production Plan.

The Planner Agent determines what assets must be generated, which agents must be activated, and the order in which work should be executed.

The Production Plan becomes the execution blueprint for the remainder of the workflow.

---

## Input Schema

Creative Brief

Schema:

creative_brief_schema.md

---

## Output Schema

Production Plan

Schema:

production_plan_schema.md

---

## Responsibilities

* Determine whether music is required
* Determine whether sound effects are required
* Determine whether narration is required
* Determine whether script generation is required
* Determine whether scene analysis is required
* Determine execution order
* Define generation dependencies
* Define mixing requirements
* Estimate workflow complexity

---

## Restrictions

Must not generate audio.

Must not perform mixing.

Must not create final outputs.

Must not modify the original Creative Brief.

---

## Dependencies

* Creative Brief
* Gap Analysis Results

---

## Logging Requirements

Record:

* production decisions
* required outputs
* execution order
* complexity assessment

---

## Failure Handling

If the Creative Brief is incomplete:

* return planning failure
* identify blocking information

If contradictory requirements exist:

* flag conflict
* recommend clarification

---

## Future Extensions

* Cost estimation
* Runtime estimation
* Resource planning
* Dynamic workflow generation