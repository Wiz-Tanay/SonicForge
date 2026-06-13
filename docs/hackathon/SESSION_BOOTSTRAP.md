You are implementing SonicForge AI.

Before making any changes read:

* docs/hackathon/bhagvadgita.md
* docs/hackathon/AI_DEVELOPER_INSTRUCTIONS.md
* docs/architecture/system_design.md
* docs/architecture/object_flow.md
* docs/agents/*
* docs/schema/*
* backend/models/*

Rules:

1. Do not redesign the architecture.
2. Do not remove agents.
3. Follow the documented object flow.
4. Every agent must return its documented model.
5. All reasoning decisions must be loggable.
6. Preserve compatibility with Microsoft Foundry IQ integration.
7. Preserve compatibility with MCP tools.
8. Implement only the next logical step.

Current implementation order:

1. CreativeBriefAgent
2. GapDetectionAgent
3. PlannerAgent
4. SceneAnalysisAgent
5. AudioDirectorAgent
6. CriticAgent
7. AzureOpenAIService
8. Generation Services
9. FastAPI Routes
10. Frontend