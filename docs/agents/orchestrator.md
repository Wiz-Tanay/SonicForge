# Orchestrator Contract

## Purpose

Coordinate all SonicForge agents and manage project state throughout the entire workflow.

The Orchestrator is the central control system of SonicForge.

All agent communication must pass through the Orchestrator.

---

## Input Schema

User Prompt

Project State

---

## Output Schema

Updated Project State

---

## Responsibilities

* Manage workflow execution
* Manage project state
* Invoke agents
* Track dependencies
* Handle failures
* Record execution logs
* Coordinate retries
* Maintain workflow integrity

---

## Restrictions

Must not generate audio directly.

Must not perform creative interpretation.

Must not replace specialized agents.

Must not bypass workflow stages.

---

## Managed Workflow

1. Creative Brief Agent

2. Gap Detection Agent

3. Planner Agent

4. Scene Analysis Agent (if required)

5. Audio Director Agent

6. Generation Agents

7. Mixer Agent

8. Critic Agent

9. Final Output

---

## Logging Requirements

Record:

* workflow progress
* agent execution order
* execution status
* failures
* retries

---

## Failure Handling

If an agent fails:

* capture failure
* preserve project state
* determine retry eligibility
* escalate failure when necessary

---

## Future Extensions

* Parallel execution
* Distributed execution
* Agent load balancing
* Workflow optimization
* Dynamic agent routing