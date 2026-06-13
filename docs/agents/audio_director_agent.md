# Audio Director Agent Contract

## Purpose

Act as the creative decision maker for SonicForge.

The Audio Director Agent determines how the requested experience should sound and coordinates the creative strategy used by generation agents.

This agent functions similarly to a film director or audio producer.

---

## Input Schema

Creative Brief

Production Plan

Scene Analysis (optional)

Gap Analysis Results

---

## Output Schema

Audio Direction Plan

---

## Responsibilities

* Define music direction
* Define narration direction
* Define sound design direction
* Define mixing strategy
* Define emotional progression
* Define pacing strategy
* Define audio layering strategy
* Define generation priorities

---

## Restrictions

Must not generate audio.

Must not perform mixing.

Must not create final assets.

Must not modify user requests.

---

## Dependencies

* Creative Brief
* Production Plan
* Scene Analysis

---

## Logging Requirements

Record:

* music strategy
* sound design strategy
* narration strategy
* mixing strategy
* emotional progression plan

---

## Failure Handling

If required planning information is unavailable:

* return planning failure
* identify missing dependencies

---

## Future Extensions

* Adaptive soundtrack planning
* Character-specific audio direction
* Interactive audio experiences
* Dynamic generation strategies