# FDE Day 04 — Quick Revision

**Topics:** Generative AI, LLM, AI Agent, Agentic AI, Tool Calling, Gemini API

## 1. Key Concepts

| Concept          | Meaning                                                       |
| ---------------- | ------------------------------------------------------------- |
| Generative AI    | Generates text, images, code, and other content               |
| LLM              | Large Language Model trained to process and generate language |
| AI Agent         | Uses AI and tools to perform tasks                            |
| Agentic AI       | Goal-oriented, multi-step AI workflows                        |
| Tool Calling     | Connects an AI application to external functions or APIs      |
| Google AI Studio | Platform for exploring Gemini models and APIs                 |
| Google Colab     | Online Python notebook environment                            |

## 2. Generative AI vs AI Agent vs Agentic AI

| Generative AI           | AI Agent                      | Agentic AI                               |
| ----------------------- | ----------------------------- | ---------------------------------------- |
| Generates content       | Performs task-related actions | Coordinates multi-step actions           |
| Example: Write an email | Example: Retrieve weather     | Example: Compare reports from two cities |

## 3. Tool Calling Workflow

```mermaid
flowchart TD
    A[User Request] --> B[LLM Application]
    B --> C[Select Tool]
    C --> D[External API]
    D --> E[Tool Result]
    E --> B
    B --> F[Final Response]
```

## 4. Weather Comparison Scenario

**Request:** Compare Hyderabad and Bangalore weather.

1. Understand the request.
2. Retrieve Hyderabad weather.
3. Retrieve Bangalore weather.
4. Compare the results.
5. Generate a response.

## 5. Enterprise AI Integration

Companies can use pretrained LLMs with:

- Prompt engineering
- RAG for business documents
- Fine-tuning for supported specialized tasks
- Tool calling for external APIs

## 6. Important Interview Points

1. LLMs do not automatically have live data access.
2. Tool calling enables external API integration.
3. AI agents can decide which available tools to use.
4. Agentic AI emphasizes multi-step, goal-oriented workflows.
5. Google AI Studio provides Gemini API development tools.
6. Google Colab runs Python code.
7. API keys must be stored securely.
8. FDE engineers integrate AI capabilities with business applications.

## 7. One-Line Memory Trick

**Generative AI = Generate**

**AI Agent = Act**

**Agentic AI = Plan + Act + Evaluate**
