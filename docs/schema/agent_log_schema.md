# Agent Log Schema

## Purpose

Every major decision made by an agent should be logged.

These logs will be displayed in the UI and used for reasoning transparency.

---

## Schema

```json
{
  "agent_name": "",

  "timestamp": "",

  "decision": "",

  "reasoning_summary": "",

  "confidence_score": 0.0,

  "status": ""
}
```

---

## Goals

The purpose of logging is:

* Explainability
* Debugging
* Demonstrating reasoning
* Hackathon presentation value

Every agent should generate logs whenever meaningful decisions are made.

```
```