# Production Plan Schema

## Purpose

The Production Plan is generated after the Creative Brief.

It defines exactly what assets must be produced and how they should be produced.

The Production Plan serves as the execution blueprint for all generation agents.

---

## Schema

```json
{
  "music_required": false,

  "sfx_required": false,

  "voice_required": false,

  "script_required": false,

  "scene_analysis_required": false,

  "music_plan": {},

  "sfx_plan": {},

  "voice_plan": {},

  "script_plan": {},

  "mixing_plan": {},

  "dependencies": {},

  "execution_order": [],

  "estimated_generation_steps": 0
}
```

---

## Rules

The Production Plan must contain enough information for generation agents to operate without consulting the original prompt.

The Production Plan is generated exclusively by the Planner Agent.

Generation Agents must never modify the Production Plan.