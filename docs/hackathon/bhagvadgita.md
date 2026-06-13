# PROJECT CONSTITUTION

## Project Name

SonicForge AI

---

## Mission

SonicForge AI is an AI Audio Director.

The system transforms creative intent into complete audio experiences through reasoning, planning, and autonomous multi-agent collaboration.

The system is not a simple text-to-music generator.

The system must understand user intent, extract requirements, identify missing information, create production plans, coordinate specialized agents, generate audio assets, and assemble a final production.

The primary goal is to demonstrate intelligent reasoning, creative planning, and agent collaboration.

---

## Core Product Vision

A user should be able to provide natural language instructions of any complexity.

The system must understand the request and decide what audio assets are required.

Examples include:

* Music generation
* Sound effect generation
* Narrated stories
* Podcast intros
* Movie trailers
* Ambient experiences
* Mixed audio productions

The user should not need to specify technical details.

The system should infer requirements whenever possible.

The system should ask for clarification only when necessary.

---

## What SonicForge Must Be

SonicForge must be:

* A multi-agent system
* An AI Audio Director
* A planning-first system
* A reasoning-first system
* A creative production system
* A demonstration of agent collaboration
* A showcase of AI-assisted development

---

## What SonicForge Must Not Be

SonicForge must not become:

* A simple text-to-music generator
* A chatbot
* A generic AI assistant
* A social platform
* A media player
* A file storage service
* A basic prompt-to-audio wrapper

Generation alone is not sufficient.

Reasoning, planning, and orchestration are required.

---

## User Interaction Philosophy

Users may provide:

* Short prompts
* Long prompts
* Structured requests
* Unstructured requests
* Complex creative briefs

The system must extract:

* Intent
* Theme
* Mood
* Audience
* Duration
* Style
* Constraints
* Timeline
* References
* Audio requirements

The system should be capable of handling incomplete information.

---

## High Level Workflow

User Prompt

↓

Creative Brief Agent

↓

Gap Detection Agent

↓

Planner Agent

↓

Scene Analysis Agent

↓

Audio Director Agent

↓

Generation Agents

↓

Mixer Agent

↓

Critic Agent

↓

Final Output

---

## Agent Architecture

### Creative Brief Agent

Responsible for understanding the user request.

Responsibilities:

* Intent extraction
* Theme extraction
* Mood extraction
* Audience extraction
* Duration extraction
* Constraint extraction
* Creative brief creation

This agent never generates audio.

---

### Gap Detection Agent

Responsible for detecting missing information.

Responsibilities:

* Missing field detection
* Confidence scoring
* Default assumption generation
* Clarification recommendations

This agent never generates audio.

---

### Planner Agent

Responsible for production planning.

Responsibilities:

* Determine required assets
* Determine generation strategy
* Create production plan
* Create dependency graph

This agent never generates audio.

---

### Scene Analysis Agent

Responsible for narrative analysis.

Responsibilities:

* Scene extraction
* Timeline extraction
* Emotion transitions
* Story segmentation

Only activated when appropriate.

---

### Audio Director Agent

Responsible for creative decisions.

Responsibilities:

* Music direction
* Sound design direction
* Voice direction
* Mixing strategy

This agent coordinates generation.

---

### Music Agent

Responsible for music generation.

Responsibilities:

* Music prompt generation
* Music model execution
* Music asset generation

---

### Sound Effects Agent

Responsible for sound effect generation.

Responsibilities:

* Sound design prompt generation
* Sound effect generation

---

### Voice Agent

Responsible for narration generation.

Responsibilities:

* Voice selection
* Speech synthesis
* Narration generation

---

### Mixer Agent

Responsible for final assembly.

Responsibilities:

* Audio balancing
* Audio overlay
* Audio transitions
* Final rendering

---

### Critic Agent

Responsible for quality control.

Responsibilities:

* Requirement verification
* Intent matching
* Production validation
* Regeneration recommendations

---

### Orchestrator

Responsible for coordinating all agents.

Responsibilities:

* Agent execution
* State management
* Logging
* Error handling
* Workflow management

---

## Microsoft Hackathon Requirements

The project must satisfy all required hackathon constraints.

### GitHub Copilot

The project must demonstrate meaningful GitHub Copilot usage.

Examples:

* Code generation
* Refactoring
* Debugging
* Documentation generation
* Architecture assistance

Copilot usage must be documented.

Screenshots should be collected throughout development.

---

### Microsoft IQ

The project must integrate at least one Microsoft IQ layer.

Preferred implementation:

Foundry IQ

Foundry IQ should be used to provide grounded context and knowledge retrieval for agents.

The IQ integration must provide real value.

It must not be included solely to satisfy requirements.

---

### MCP

The project should expose functionality through MCP-compatible tools.

Target MCP capabilities:

* Generate music
* Generate sound effects
* Generate narration
* Mix audio
* Retrieve project status

MCP integration should be demonstrable.

---

## Reasoning Principles

The system must reason before generating.

Every major decision should be visible.

Every agent should produce logs.

Agent decisions should be displayed in the user interface.

Reasoning should be observable during demos.

The system should prioritize explainability.

---

## User Interface Principles

The interface must display:

* User prompt
* Agent activity
* Agent decisions
* Production plan
* Generation progress
* Final output

Judges should be able to observe the reasoning process.

---

## Development Order

The project must be developed in the following order:

1. Schemas
2. Agent Contracts
3. Data Models
4. Orchestrator
5. Creative Brief Agent
6. Gap Detection Agent
7. Planner Agent
8. Frontend Skeleton
9. Audio Generation Services
10. Mixer
11. Critic Agent
12. Foundry IQ Integration
13. MCP Server
14. Deployment
15. Demo Preparation

Do not skip steps.

Do not begin generation services before orchestration exists.

---

## Success Criteria

A successful SonicForge implementation should:

* Understand complex user prompts
* Extract structured creative briefs
* Produce production plans
* Coordinate multiple agents
* Generate appropriate audio assets
* Mix assets into a final production
* Demonstrate reasoning
* Demonstrate Microsoft IQ integration
* Demonstrate MCP integration
* Demonstrate GitHub Copilot usage
* Be suitable for Microsoft Hackathon judging

This document is the authoritative source for all future architectural and implementation decisions.