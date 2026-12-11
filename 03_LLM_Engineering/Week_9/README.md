# Week 9 — LLM Engineering Fundamentals

## Overview

Week 9 focused on understanding core LLM engineering concepts and implementing a practical LLM integration using Python, Groq API, and Pydantic.

The goal was to understand how LLM applications handle tokenization, context limits, prompt processing, structured outputs, API communication, and error handling.

## Learning Objectives

- Understand tokenization and how LLMs process text.
- Understand context windows and token limitations.
- Calculate token budgets before sending requests to an LLM.
- Process prompts and construct message payloads.
- Generate structured outputs using Pydantic.
- Integrate an LLM provider using the Groq Python SDK.
- Handle API errors and validate model responses.
- Write unit tests using pytest and mocking.

## Topics Covered

### 1. Tokenization and Context Windows

- What tokens are and how text is tokenized.
- Understanding token IDs and encodings.
- Context window limitations.
- Token counting using `tiktoken`.
- Understanding input and output token limits.

### 2. Token Budget Management

Implemented token budget calculations to manage available context space.

Key concepts:
- Input token calculation.
- Reserved output tokens.
- Available token budget.
- Context limit validation.

Example calculation:

```python
remaining_tokens = (
    context_limit
    - input_tokens
    - reserved_output_tokens
)
```

### 3. Prompt Processing

- Understanding system, user, and assistant roles.
- Constructing message payloads.
- Prompt preparation and validation.
- Managing token limits before API requests.

### 4. Structured Outputs

Used Pydantic to validate LLM-generated structured data.

Key concepts:
- JSON-based responses.
- Pydantic models and schemas.
- Data validation.
- Model output parsing.
- Dictionary serialization using `model_dump()`.

Implemented a `TaskRecommendation` Pydantic model to validate structured LLM output.

### 5. Groq API Integration

Integrated an LLM using the Groq Python SDK.

Implementation included:
- Environment-based configuration.
- API client initialization.
- Chat completion requests.
- Model response extraction.
- Configurable model and token limits.
- API error handling.
- Timeout configuration.

### 6. Testing and Architecture Review

Used pytest and unittest.mock to test LLM integration without making real API requests.

Testing concepts:
- Unit testing.
- `MagicMock` and `AsyncMock`.
- Mocking external API dependencies.
- Testing successful responses.
- Testing API errors and failure scenarios.
- Structured output validation.
- Temperature experiments.
- Hallucination-related testing and review.

## Practical Implementation

Built an end-to-end LLM workflow:

1. Load application configuration.
2. Prepare and process input messages.
3. Calculate token usage and validate the token budget.
4. Send a request to the Groq API.
5. Receive the model response.
6. Validate structured output using Pydantic.
7. Serialize validated data into a Python dictionary.

## Technologies Used

- Python
- Groq Python SDK
- Pydantic
- tiktoken
- pytest
- unittest.mock
- python-dotenv

## Key Learning Outcomes

By completing Week 9, I developed an understanding of:

- How LLMs process text through tokens.
- How to manage context windows and token budgets.
- How to integrate external LLM APIs into Python applications.
- How to validate LLM-generated data using schemas.
- How to handle API failures and timeouts.
- How to test LLM integrations using mocks.
- How to structure a basic LLM application workflow.

## Week 9 Status

**Completed**

This week established the foundation for building reliable LLM-powered backend applications and prepared the groundwork for asynchronous LLM integration, streaming, retries, and production-oriented API workflows in Week 10.

---

*Part of my 6-Month Python → Backend → AI → Agentic AI Engineering Roadmap.*