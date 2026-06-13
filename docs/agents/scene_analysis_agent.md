# Scene Analysis Agent Contract

## Purpose

Analyze narrative content and identify scenes, emotional transitions, timing requirements, and audio opportunities.

This agent is only activated when narrative content exists.

Examples:

* Stories
* Podcasts
* Trailers
* Narrated experiences

---

## Input Schema

Creative Brief

Production Plan

Script Content

---

## Output Schema

Scene Analysis Object

---

## Responsibilities

* Identify scenes
* Identify scene boundaries
* Identify emotional transitions
* Identify pacing changes
* Identify sound effect opportunities
* Identify music transitions
* Create timeline guidance

---

## Restrictions

Must not generate audio.

Must not modify scripts.

Must not create final assets.

---

## Dependencies

* Script content
* Production Plan

---

## Logging Requirements

Record:

* scene count
* emotional transitions
* timeline recommendations

---

## Failure Handling

If narrative content is unavailable:

Return not_applicable.

---

## Future Extensions

* Character analysis
* Dialogue analysis
* Dynamic soundtrack planning