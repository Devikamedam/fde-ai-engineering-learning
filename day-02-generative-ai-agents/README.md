# Day 04 — Generative AI, AI Agents & Agentic AI

**Course:** Forward Deployed Engineer (FDE)  
**Date:** October 13, 2026  
**Topics:** Generative AI, LLMs, AI Agents, Agentic AI, Tool Calling, Gemini API, Google AI Studio, Google Colab, Enterprise AI Integration

---

## 1. Overview

Day 4 explains how Large Language Models (LLMs) can move beyond generating text to connecting with external tools, retrieving information, and supporting multi-step business tasks.

### Learning Objectives

- Understand Generative AI and LLMs
- Differentiate Generative AI, AI Agents, and Agentic AI
- Understand LLM integration with external APIs
- Learn the purpose of Google AI Studio and Google Colab
- Understand tool calling using a weather API example
- Explore multi-step AI workflows
- Understand how companies integrate pretrained LLMs into business applications

---

## 2. What Is Generative AI?

Generative AI is artificial intelligence that generates new content based on user instructions.

### Types of Content

- Text
- Images
- Videos
- Code
- Documents
- Summaries

### Examples

| Model or Product | Organization                                              |
| ---------------- | --------------------------------------------------------- |
| ChatGPT          | OpenAI                                                    |
| Gemini           | Google                                                    |
| Claude           | Anthropic                                                 |
| Llama            | Meta                                                      |
| Amazon Bedrock   | AWS-managed service providing access to foundation models |

### Example

**User Prompt:**

"Write a professional email requesting two days of leave."

**AI Response:**

The model generates an email based on the user's instructions.

### Architecture

```mermaid
flowchart LR
    A["User Prompt"] --> B["LLM"]
    B --> C["Generated Response"]
```

### Key Point

Generative AI primarily focuses on generating content. By itself, an LLM does not necessarily have access to live external information or business systems.

---

## 3. What Is an LLM?

LLM stands for **Large Language Model**.

An LLM is a machine learning model trained on large amounts of data to understand and generate language.

### Examples

- Gemini
- GPT models
- Claude
- Llama

### Basic Workflow

```mermaid
flowchart TD
    A["User Question"] --> B["Pretrained LLM"]
    B --> C["Process Prompt and Context"]
    C --> D["Generate Answer"]
```

### Example

**Question:** "Explain cloud computing."

The LLM generates an explanation using learned patterns and the information available in the prompt.

### Limitation

A model without an external tool or live data source may not know current weather, stock prices, or recent events.

---

## 4. Integrating an LLM into a Business Application

A company can integrate an existing pretrained LLM into its own application.

The company does not necessarily need to train an LLM from scratch.

### Business Integration Methods

1. **Prompt Engineering:** Provide clear instructions.
2. **RAG:** Retrieve relevant business documents and supply them as context.
3. **Fine-Tuning:** Further train a supported model for specific tasks or behavior.
4. **Tool Calling:** Connect the model-powered application to external tools and APIs.

### Architecture

```mermaid
flowchart TD
    A["Company Application"] --> B["LLM Integration"]
    B --> C["Pretrained LLM"]
    B --> D["Business Documents / RAG"]
    B --> E["Company APIs and Tools"]
    C --> F["Business Response"]
    D --> F
    E --> F
```

### Real-World Example

An organization wants an AI assistant to answer employee questions.

The assistant can:

- Understand employee requests
- Retrieve relevant company documentation
- Query authorized business APIs
- Generate useful responses

### Important Point

**Integrating an existing LLM is different from training a new LLM.**

Many business applications use existing models with prompts, retrieval, and tools.

---

## 5. LLM Tool Calling

Tool calling allows an LLM-powered application to use external functions or APIs.

The LLM can select an appropriate tool, while the application executes the actual API request.

### Example: Weather Information

**User Question:**

"What is the weather in Hyderabad?"

A model without a weather tool may not have access to live weather information.

With a weather API integration, the application can retrieve current weather data.

### Architecture

```mermaid
flowchart TD
    A["User: Hyderabad Weather?"] --> B["LLM-Powered Application"]
    B --> C["Select Weather Tool"]
    C --> D["Weather API Request"]
    D --> E["Weather API Response"]
    E --> B
    B --> F["Final Weather Answer"]
```

### Steps

1. User asks a weather question.
2. LLM identifies that weather information is needed.
3. The application invokes the weather tool.
4. Weather API returns the data.
5. The application supplies the result to the LLM.
6. LLM generates a readable response.

### Key Point

**Tool calling connects language understanding with external functionality.**

---

## 6. What Is an AI Agent?

An AI Agent is an AI-powered system that can interpret a task, decide which actions are required, and use available tools to achieve a goal.

### Main Components

- User instruction
- LLM or reasoning component
- Tool selection
- External tools or APIs
- Tool results
- Final response

### Example

**Task:** "Get the weather report for Hyderabad."

An agent can select a weather tool, retrieve the report, and summarize the result.

```mermaid
flowchart TD
    A["User Task"] --> B["AI Agent"]
    B --> C["Decide Required Action"]
    C --> D["Call Weather Tool"]
    D --> E["Receive Weather Data"]
    E --> F["Generate Response"]
```

### Important Point

An AI Agent is not just a chatbot that generates text. It can participate in performing actions through tools.

---

## 7. What Is Agentic AI?

Agentic AI refers to AI systems that can perform goal-oriented, multi-step workflows by selecting actions, using tools, evaluating results, and continuing toward a goal.

### Features

- Goal-oriented execution
- Multi-step reasoning and actions
- Tool integration
- Decision-making
- Result evaluation
- Final response generation

### Example from Class

**User Request:**

"Get weather reports for Hyderabad and Bangalore, compare them, and recommend the better city to live in."

### Workflow

```mermaid
flowchart TD
    A["User Request"] --> B["Agentic AI System"]
    B --> C["Retrieve Hyderabad Weather"]
    B --> D["Retrieve Bangalore Weather"]
    C --> E["Collect Weather Results"]
    D --> E
    E --> F["Compare Conditions"]
    F --> G["Generate Recommendation"]
```

### Explanation

1. Understand the user's request.
2. Identify two cities.
3. Retrieve Hyderabad weather data.
4. Retrieve Bangalore weather data.
5. Compare available weather information.
6. Generate a recommendation with reasoning.

**Note:** Weather alone is insufficient to decide the best city to live in. A complete recommendation would also consider employment, cost of living, schools, healthcare, and personal preferences.

---

## 8. Generative AI vs AI Agent vs Agentic AI

| Feature    | Generative AI      | AI Agent              | Agentic AI                          |
| ---------- | ------------------ | --------------------- | ----------------------------------- |
| Main focus | Content generation | Task-oriented actions | Multi-step goal completion          |
| Uses tools | Optional           | Often                 | Often multiple tools                |
| Planning   | Not required       | May plan actions      | Emphasizes planning and adaptation  |
| Example    | Write an email     | Fetch weather         | Gather and compare multiple reports |
| Output     | Generated content  | Task result           | Goal-oriented result                |

### Important Clarification

AI Agent and Agentic AI are closely related concepts. Industry definitions overlap; Agentic AI generally emphasizes greater autonomy and multi-step workflows.

---

## 9. Google AI Studio

**Website:** https://aistudio.google.com/

Google AI Studio is a development environment for exploring Gemini models and building applications using the Gemini API.

### Topics Covered in Class

- Gemini model access
- API documentation
- API key creation
- Application integration

### General Workflow

1. Open Google AI Studio.
2. Explore the Gemini API documentation.
3. Create an API key for an authorized project.
4. Use the SDK to connect an application to a Gemini model.

### Security

Never publish API keys in GitHub, shared notebooks, or screenshots.

---

## 10. Google Colab

**Website:** https://colab.research.google.com/

Google Colab is an online notebook environment used to write and execute Python code.

### Purpose in AI Development

- Run Python notebooks
- Install Python libraries
- Explore AI model APIs
- Test application integrations
- Examine model responses

### Python SDK Mentioned in Class

```bash
pip install google-genai
```

The `google-genai` package provides a Python SDK for working with Google's generative AI APIs.

### Key Point

**Google AI Studio provides Gemini API development tools, while Google Colab provides a Python execution environment.**

---

## 11. Multi-Tool Integration

An AI application may connect to more than one external tool.

### Example: Enterprise Assistant

A company wants an AI assistant that can:

- Retrieve customer information
- Check an order status
- Query inventory
- Generate a customer-facing response

### Architecture

```mermaid
flowchart TD
    A["User Request"] --> B["AI Agent"]
    B --> C["Customer API"]
    B --> D["Order API"]
    B --> E["Inventory API"]
    C --> F["Collected Results"]
    D --> F
    E --> F
    F --> G["LLM Generates Final Response"]
```

### Benefits

- Connects AI with business systems
- Reduces repetitive manual tasks
- Supports more complex workflows
- Combines information from multiple sources

### Production Considerations

- Authentication and authorization
- API security
- Logging and monitoring
- Error handling
- Human approval for sensitive actions
- Data privacy

---

## 12. Real-World FDE Scenario

### Scenario: AI-Powered Business Assistant

A company wants an assistant that answers customer questions and retrieves information from internal systems.

### Proposed Solution

1. Integrate an existing LLM.
2. Connect authorized company APIs.
3. Add document retrieval when needed.
4. Use tool calling to retrieve business data.
5. Generate responses based on verified results.
6. Monitor failures and restrict sensitive operations.

### FDE Perspective

A Forward Deployed Engineer helps connect AI capabilities with real business requirements, data sources, APIs, infrastructure, and production workflows.

---

## 13. Troubleshooting and Design Considerations

| Problem                         | Possible Cause                        | Recommended Approach                          |
| ------------------------------- | ------------------------------------- | --------------------------------------------- |
| LLM gives outdated weather      | No live data source                   | Integrate a weather API                       |
| API call fails                  | Authentication or connectivity issue  | Verify permissions and API configuration      |
| Wrong tool selected             | Ambiguous request or tool description | Improve tool definitions and input validation |
| API key exposed                 | Secret embedded in code               | Revoke/rotate the key and use secure storage  |
| Inaccurate final answer         | Missing or unreliable tool results    | Validate results and handle missing data      |
| Too many unnecessary tool calls | Poor workflow design                  | Limit tools and define stopping conditions    |

---

## 14. Interview Questions

### Q1. What is Generative AI?

Generative AI creates new content such as text, code, images, and videos based on prompts.

### Q2. What is an LLM?

A Large Language Model is trained on large amounts of data to process and generate language.

### Q3. What is an AI Agent?

An AI Agent is a system that can understand a task and use available tools or actions to achieve an objective.

### Q4. What is Agentic AI?

Agentic AI emphasizes autonomous or semi-autonomous, multi-step, goal-oriented workflows.

### Q5. What is tool calling?

Tool calling enables an application to execute external functions or APIs selected by a model.

### Q6. Why do we integrate LLMs with APIs?

To retrieve current information, interact with business systems, and support task execution.

### Q7. What is the difference between an LLM and an AI Agent?

An LLM primarily processes and generates language. An AI Agent combines model capabilities with control logic and tools to perform tasks.

### Q8. What is Google AI Studio?

A development environment for exploring Gemini models and API integration.

### Q9. What is Google Colab?

A cloud-hosted notebook environment used for running Python code.

### Q10. How would you design a weather comparison agent?

Use a model-powered application with an authorized weather API tool, retrieve reports for both cities, validate the results, and generate a comparison.

---

## 15. Quick Revision — Most Important Points

1. Generative AI creates text, images, code, and other content.
2. LLM means Large Language Model.
3. An LLM does not automatically have access to live information.
4. Tool calling connects AI applications with external APIs.
5. AI Agents can select and execute task-related actions.
6. Agentic AI emphasizes multi-step, goal-oriented workflows.
7. One AI workflow can use multiple tools.
8. Google AI Studio provides Gemini development capabilities.
9. Google Colab runs Python notebooks.
10. Existing LLMs can be integrated into company applications.
11. RAG, fine-tuning, and tool calling solve different problems.
12. API credentials must be protected.
13. AI-generated recommendations should use reliable data and explain limitations.
14. FDE work connects AI systems to practical business requirements.

---

## 16. Learning Outcome

Day 4 introduced the transition from content-generating LLMs to AI-powered applications that can use external tools and support multi-step business workflows.

**Next:** Continue with the next FDE class and extend the repository with new concepts, architecture diagrams, and interview scenarios.
