# Day 3 — AI & LLM Fundamentals | Quick Revision

## 1. Important Definitions

| Concept            | Simple Meaning                                                    | Example                   |
| ------------------ | ----------------------------------------------------------------- | ------------------------- |
| AI                 | Technology that performs tasks associated with human intelligence | AI assistant              |
| LLM                | Large Language Model that processes and generates language        | GPT, Gemini, Claude       |
| ChatGPT            | AI application built using language models                        | ChatGPT chat interface    |
| Token              | Unit of text processed by a model                                 | Word or part of a word    |
| Transformer        | Neural network architecture used by modern LLMs                   | GPT-style models          |
| Prompt             | Instruction or input given to an LLM                              | Explain Amazon EC2        |
| Prompt Engineering | Improving instructions for better results                         | Structured prompts        |
| RAG                | Retrieval-Augmented Generation                                    | Answer from company PDF   |
| Fine-Tuning        | Additional training of a pretrained model                         | Incident classification   |
| Tool Calling       | Requesting an external function                                   | Check leave balance       |
| Agentic AI         | Goal-directed AI workflow                                         | Investigate an outage     |
| Orchestration      | Coordinating models, tools, and workflows                         | Enterprise AI application |

---

## 2. ChatGPT vs LLM

| ChatGPT                        | LLM                                            |
| ------------------------------ | ---------------------------------------------- |
| AI application                 | AI model                                       |
| Provides a user interface      | Processes inputs and generates outputs         |
| May integrate tools and search | Does not automatically access external systems |
| Can use underlying GPT models  | Examples include GPT, Gemini, Llama, Claude    |

**Remember:** ChatGPT is an application. GPT is a model family.

### Basic Architecture

```mermaid id="0r2tm4"
flowchart LR
    A[User] --> B[ChatGPT Application]
    B --> C[LLM]
    C --> D[Generated Response]
    D --> B
    B --> A
```

---

## 3. How an LLM Processes a Question

```mermaid id="9ix25g"
flowchart LR
    A[User Prompt] --> B[Tokenizer]
    B --> C[Input Tokens]
    C --> D[Transformer Model]
    D --> E[Generated Tokens]
    E --> F[Readable Answer]
```

### Important Points

- Tokenization converts text into token IDs.
- The model processes the input tokens.
- The model predicts and generates output tokens.
- The application converts output tokens into readable text.
- An LLM can produce incorrect information.
- Current information may require external retrieval or tools.

---

## 4. Prompt Engineering

**Definition:** Designing clear instructions to improve the usefulness of model responses.

### Six Useful Prompt Components

1. Role
2. Task
3. Context
4. Constraints
5. Output format
6. Examples

### Types

| Type      | Meaning           |
| --------- | ----------------- |
| Zero-shot | No examples       |
| One-shot  | One example       |
| Few-shot  | Multiple examples |

### Example

```text id="tnst6o"
Act as an AWS instructor.

Explain Amazon EC2 to a beginner.

Include:
- Definition
- Architecture
- Real-world example
- Common errors

Use simple English and a table.
```

---

## 5. RAG — Retrieval-Augmented Generation

**Definition:** Retrieve relevant external information and provide it to an LLM to help generate a grounded answer.

### Architecture

```mermaid id="r0f2v5"
flowchart LR
    A[User Question] --> B[AI Application]
    B --> C[Authorized Retrieval]
    D[(Company Documents)] --> C
    C --> E[Relevant Context]
    E --> F[Prompt Builder]
    B --> F
    F --> G[LLM]
    G --> H[Grounded Answer]
```

### Important Terms

| Term            | Meaning                                    |
| --------------- | ------------------------------------------ |
| Ingestion       | Preparing documents for search             |
| Chunking        | Splitting documents into smaller sections  |
| Embedding       | Numerical representation of text           |
| Vector Database | Stores and searches vector representations |
| Retrieval       | Finding relevant information               |
| Grounding       | Supporting an answer with evidence         |

**Example:** Answering a question about a company HR policy using an approved policy document.

---

## 6. Fine-Tuning

**Definition:** Further training a pretrained model on a task-specific dataset.

### Architecture

```mermaid id="dyt0fm"
flowchart LR
    A[Pretrained Model] --> B[Fine-Tuning]
    C[Task-Specific Dataset] --> B
    B --> D[Adapted Model]
    D --> E[Evaluation]
    E --> F[Deployment]
```

### Remember

- Fine-tuning modifies trainable model parameters.
- RAG does not modify model weights.
- Fine-tuning may improve specialized task behavior.
- LoRA is a parameter-efficient fine-tuning technique.
- Fine-tuning does not automatically provide current company information.

**Example:** Classifying IT incidents into predefined categories.

---

## 7. Tool Calling

**Definition:** A model requests a function, and the application validates and executes it.

### Architecture

```mermaid id="jx01fr"
flowchart LR
    A[User Question] --> B[LLM]
    B --> C[Tool Request]
    C --> D[Application Validation]
    D --> E[Authorized API]
    E --> F[Tool Result]
    F --> B
    B --> G[Final Answer]
```

### Example

Question:

```text id="5gn2iu"
How many leave days do I have remaining?
```

The application calls an authorized HR API and retrieves the actual leave balance.

**Remember:** The model proposes a tool call. The application executes it.

---

## 8. Agentic AI

**Definition:** An AI system that pursues a goal through decisions, tool use, feedback, and controlled execution.

### Agent Loop

```mermaid id="b8cocp"
flowchart LR
    A[Goal] --> B[Plan]
    B --> C[Act]
    C --> D[Observe]
    D --> E[Evaluate]
    E -->|Continue| B
    E -->|Complete| F[Result]
```

### Example

Investigating an application outage:

1. Check monitoring metrics.
2. Retrieve application logs.
3. Examine deployment status.
4. Evaluate evidence.
5. Suggest a resolution.

---

## 9. Multi-Tool Integration

**Definition:** Connecting an AI application to several authorized APIs, services, or functions.

### Architecture

```mermaid id="csg6g5"
flowchart TD
    A[Employee] --> B[AI Application]
    B --> C[LLM and Orchestrator]
    C --> D[RAG Retrieval]
    C --> E[HR API]
    C --> F[Calendar API]
    C --> G[IT Monitoring API]
    D --> C
    E --> C
    F --> C
    G --> C
    C --> H[Validated Response]
```

### Example

An employee asks:

```text id="v9huz1"
What is our leave policy, and how many days do I have remaining?
```

The assistant may use:

- RAG to retrieve the policy.
- HR API to retrieve the balance.
- LLM to explain the verified information.

---

## 10. Most Important Comparison

| Concept                | Purpose                        | Changes Model Weights? | Example               |
| ---------------------- | ------------------------------ | ---------------------- | --------------------- |
| Prompt Engineering     | Improve instructions           | No                     | Explain EC2 clearly   |
| RAG                    | Retrieve relevant knowledge    | No                     | Search HR policies    |
| Fine-Tuning            | Adapt model behavior           | Yes                    | Classify incidents    |
| Tool Calling           | Execute authorized functions   | No                     | Check leave balance   |
| Agentic AI             | Coordinate steps toward a goal | Not inherently         | Investigate an outage |
| Multi-Tool Integration | Connect multiple services      | No                     | HR + Calendar + IT    |

### How to Choose

```mermaid id="n3g70t"
flowchart TD
    A[Business Requirement] --> B{What Is Needed?}
    B -->|Clearer Instructions| C[Prompt Engineering]
    B -->|External Knowledge| D[RAG]
    B -->|Specialized Model Behavior| E[Consider Fine-Tuning]
    B -->|Live Data or Action| F[Tool Calling]
    B -->|Multiple Decision Steps| G[Agentic Workflow]
    B -->|Several Services| H[Multi-Tool Integration]
```

---

## 11. Enterprise AI Security — Remember

| Control                     | Purpose                                          |
| --------------------------- | ------------------------------------------------ |
| Authentication              | Verify user identity                             |
| Authorization               | Check permissions                                |
| Least Privilege             | Grant only required access                       |
| Input Validation            | Check tool arguments                             |
| Human Approval              | Review sensitive actions                         |
| Audit Logging               | Record important operations                      |
| Prompt Injection Protection | Prevent untrusted content from directing actions |
| Result Verification         | Confirm external actions succeeded               |

**Golden Rule:** The LLM can propose an action, but the application must enforce permission and execution controls.

---

## 12. Important Interview Questions

**Q1. What is the difference between ChatGPT and an LLM?**

ChatGPT is an AI application. An LLM is an underlying model used for language processing and generation.

**Q2. What is RAG?**

Retrieval-Augmented Generation retrieves relevant information and provides it to the LLM when generating an answer.

**Q3. Does RAG train the LLM?**

No. Standard RAG supplies information at inference time without changing model weights.

**Q4. What is fine-tuning?**

Additional training that adapts a pretrained model for specific tasks or behaviors.

**Q5. What is tool calling?**

A mechanism through which the LLM requests an external function that the application validates and executes.

**Q6. What is Agentic AI?**

An AI system that coordinates decisions, tools, and feedback to pursue a goal.

**Q7. What is the difference between RAG and tool calling?**

RAG retrieves relevant knowledge. Tool calling invokes functions or external services.

**Q8. Can RAG, fine-tuning, and agents work together?**

Yes, depending on the requirements. Fine-tuning is optional.

**Q9. What is an orchestrator?**

An application component that coordinates model interactions, tools, workflow state, and execution controls.

**Q10. What does an FDE do?**

A Forward Deployed Engineer helps integrate AI technology with real customer systems and business workflows.

---

## 13. Final Memory Trick

```text id="e1u39u"
Prompt Engineering = Tell the AI how to respond.

RAG = Give the AI relevant knowledge.

Fine-Tuning = Adapt the model through training.

Tool Calling = Let the application use external functions.

Agentic AI = Coordinate steps toward a goal.

Multi-Tool Integration = Connect multiple services.

FDE = Apply these capabilities to solve real business problems.
```

---

**Reference:** Day 3 — AI & LLM Fundamentals
