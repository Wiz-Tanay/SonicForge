# Creative Brief Agent Contract

## Purpose

Convert a natural language user request into a structured Creative Brief object.

The Creative Brief Agent is responsible for understanding user intent.

It is the first reasoning stage of SonicForge.

No generation should occur before this agent completes.

---

## Input Schema

Input:

User Prompt

Type:

String

---

## Output Schema

Output:

Creative Brief

Schema:

creative_brief_schema.md

---

## Responsibilities

* Determine project type
* Extract theme
* Extract mood
* Extract audience
* Extract duration
* Extract style
* Extract genre
* Extract constraints
* Extract references
* Extract output requirements
* Calculate confidence score

---

## Restrictions

Must not generate audio.

Must not call generation services.

Must not modify production plans.

Must not perform mixing.

Must not create final outputs.

---

## Dependencies

* Azure OpenAI
* Foundry IQ (future)

---

## Logging Requirements

Must generate an Agent Log entry.

Must record:

* confidence score
* extracted project type
* extraction summary

---

## Failure Handling

If confidence score is low:

* flag ambiguity
* provide uncertainty notes

If request is unsupported:

* return structured failure

---

## Future Extensions

* Multi-language support
* Domain-specific prompt understanding
* Context-aware retrieval