# ADR-0001: Capstone Framing — Enterprise Knowledge Assistant 

- **Status:** Draft v1
- **Date:** 29-Dec-2026
- **Author:** Venkata Sunil Sana
## Context
Building an Enterprise Knowledge Assistant for internal users to retrieve and respond with relevant information for user queries.

## Decision — Solution Framing Canvas
| Box | Your answer |
|-----|-------------|
| **Inputs** | User provides a question |
| **Outputs** | a text answer, a citation list, a structured result |
| **Tools** | OpenAI |
| **Memory** | nothing |
| **Autonomy level** | An agentic system |
| **Decision boundaries** | The system may decide the wording and level of detail of a response to a supplied query. It may not perform external actions, access internal knowledge, retain memory, or make consequential decisions. A human must validate factual accuracy and appropriateness before use. |

## Consequences
- **Positive:** <2–3 bullet points: what this design unlocks>
- **Negative / risks:** <2–3 bullet points: what's harder / costlier / riskier because of this choice>- **Things we'll