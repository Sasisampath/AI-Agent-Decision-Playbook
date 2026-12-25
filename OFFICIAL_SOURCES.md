# Verified technical sources and distinctions

Reviewed for All That Jazz Episode 03 on 25 December 2026.

## Anthropic — Building effective agents

https://www.anthropic.com/engineering/building-effective-agents

Originally published 19 December 2024. Anthropic draws a working distinction between (1) workflows, where models and tools follow predefined code paths, and (2) agents, where the model dynamically directs execution and tool use. It recommends the simplest effective architecture and adding complexity only when justified. The article notes that some tooling has changed since publication; this guide uses its broad decision principles, not outdated claims about specific tools.

## OpenAI — A practical guide to building agents

https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/

Updated guide describing agents, instructions, tools and guardrails. Highlights the fit of agents for ambiguous tasks that do not work well with conventional deterministic automation. Also covers orchestration, approvals, constraints and evaluation concerns.

## LangChain — Agents documentation

https://docs.langchain.com/oss/python/langchain/agents

Describes a tool-calling loop and accompanying harness and middleware. Relevant to architecture terminology; not used to claim universal or strict naming conventions.

## JazzHQ educational interpretation

- **Simple prompt**: a single bounded model task, potentially with supplied context.
- **Predefined workflow**: execution path and branching established in application code; may include models and external tools.
- **Agent candidate**: uncertain multi-step task that genuinely requires dynamic investigation and tool choice, with bounded execution and appropriate controls.
- **Questionnaire**: transparent, deterministic teaching heuristic, not a certified architecture assessment.
- **Scenarios**: fictional and explanatory, not measured costs, vendor benchmarks or operational recommendations for a specific organization.

No numerical cost, speed, safety, ROI, accuracy or performance claims are made.
