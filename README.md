# Forward Deployed Engineer (FDE) — AI Engineering Learning

A structured learning repository covering Artificial Intelligence, Large Language Models, Prompt Engineering, RAG, Fine-Tuning, Tool Calling, Agentic AI, and enterprise AI architectures.

This repository organizes FDE course concepts into clear, beginner-friendly explanations with architecture diagrams, real-world business scenarios, troubleshooting references, interview questions, and revision notes.

## Learning Objectives

- Understand the fundamentals of AI and LLMs.
- Learn how LLM-powered applications work.
- Understand Prompt Engineering, RAG, and Fine-Tuning.
- Explore tool calling and enterprise API integration.
- Understand Agentic AI and multi-tool orchestration.
- Learn how AI solutions connect to real business workflows.
- Build a strong foundation in enterprise AI system design.

## Repository Structure

```text
fde-ai-engineering-learning/
│
├── day-01-roadmap/
├── day-02-roadmap/
├── day-03-ai-llm-fundamentals/
│   └── README.md
│
├── architecture/
├── revision-notes/
├── troubleshooting/
├── interview-questions/
│
└── README.md
```

The roadmap and reference folders will be populated as their documentation is prepared.

## Course Topics

| Day   | Topic                 | Detailed Documentation                             | Quick Revision                                            |
| ----- | --------------------- | -------------------------------------------------- | --------------------------------------------------------- |
| Day 1 | FDE Course Roadmap    | To be documented                                   | —                                                         |
| Day 2 | FDE Course Roadmap    | To be documented                                   | —                                                         |
| Day 3 | AI & LLM Fundamentals | [View Notes](day-03-ai-llm-fundamentals/README.md) | [Quick Revision](revision-notes/day-03-quick-revision.md) |

## Day 3 — AI & LLM Fundamentals

| Topic                     | Concepts                                          |
| ------------------------- | ------------------------------------------------- |
| 1. ChatGPT vs LLM         | AI applications, models, tokens, transformers     |
| 2. Prompt Engineering     | Structured prompts, zero-shot, few-shot           |
| 3. RAG                    | Retrieval, chunking, embeddings, vector databases |
| 4. Fine-Tuning            | Model adaptation, training data, LoRA             |
| 5. Tool Calling           | APIs, functions, authorization                    |
| 6. Agentic AI             | Planning, tools, agent loops, multi-agent systems |
| 7. Multi-Tool Integration | Orchestration and enterprise AI architecture      |

[**Read Complete Day 3 Notes**](day-03-ai-llm-fundamentals/README.md)

## Enterprise AI Architecture

```mermaid
flowchart TD
    A[Business User] --> B[AI Application]
    B --> C[Authentication and Authorization]
    C --> D[LLM and Orchestrator]
    D --> E[RAG Retrieval]
    D --> F[Authorized API Tools]
    D --> G[Agentic Workflows]
    H[(Company Documents)] --> E
    I[Business Systems] --> F
    J[External Services] --> G
    E --> D
    F --> D
    G --> D
    D --> K[Validated Response]
    K --> A
```

## Documentation Format

Each topic is organized around:

1. Definition and beginner-friendly explanation
2. Architecture diagrams
3. Step-by-step workflows
4. Real-world business scenarios
5. Important technical comparisons
6. Common problems and troubleshooting
7. Interview questions
8. Quick revision tables

## Technology Areas

**AI & LLMs:** Large Language Models, Transformers, Prompt Engineering, RAG, Fine-Tuning, Agentic AI.

**Enterprise Integration:** APIs, Tool Calling, Authentication, Authorization, Orchestration.

**AI Architecture:** Document Retrieval, Vector Search, Workflow Coordination, Monitoring, Security.

## Learning Reference

These notes are organized from FDE course discussions and expanded with additional technical explanations and illustrative architectures.

The repository is intended as a personal technical learning and revision reference.

---

**Repository maintained by:** [Devikamedam](https://github.com/Devikamedam)
