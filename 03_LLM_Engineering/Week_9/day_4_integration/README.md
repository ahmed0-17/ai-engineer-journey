# Day 4 --- LLM API Integration

This module integrates the prompt-processing workflow with the **Groq
API**. It validates runtime configuration, checks the token budget,
sends a chat-completion request, and validates the returned JSON using
Pydantic.

## Workflow

``` text
System prompt + conversation history + user message
                         |
                         v
                  build_prompt()
                         |
                         v
                Calculate token budget
                         |
                         v
              Validate context capacity
                         |
                         v
                generate_response()
                         |
                         v
                   Groq API
                         |
                         v
              Receive model response
                         |
                         v
           TaskRecommendation validation
                         |
                         v
              Validated application data
```

## Project structure

``` text
day_4_integration/
├── .env                  # Local secrets and configuration; do not commit
├── config.py             # Loads and validates configuration
├── llm_client.py         # Groq API client and request function
├── main.py               # Application entry point
└── tests/
    ├── test_config.py
    ├── test_llm_client.py
    └── test_structured_outputs.py
```

The application imports the prompt-processing modules from the sibling
`day_3_prompt_processing` directory.

## Requirements

-   Python installed
-   A Groq API key
-   The project virtual environment and dependencies installed
-   The sibling `day_3_prompt_processing` module available in the
    expected folder structure

Activate the existing project virtual environment from PowerShell
(adjust the path if your checkout is in a different location):

``` powershell
& "D:\AI_ENGINEER_JOURNEY\.venv\Scripts\Activate.ps1"
```

Install the required dependencies if they are not already installed in
the environment:

``` powershell
python -m pip install groq python-dotenv pydantic tiktoken pytest httpx
```

## Environment configuration

Create a local `.env` file in this directory:

``` env
GROQ_API_KEY=your_groq_api_key
LLM_MODEL=your_supported_groq_model
OUTPUT_TOKEN_LIMIT=1200
CONTEXT_TOKEN_LIMIT=2000
LLM_TIMEOUT=30
```

Replace the placeholder model with a model currently supported by your
Groq account.

**Security:** Never commit `.env` or paste your real API key into source
control. Ensure `.env` is ignored by Git. You may commit a
placeholder-only `.env.example` file if you want to document the
required variable names.

## Configuration

`config.py` loads the environment variables and validates:

-   `GROQ_API_KEY` is present and not blank.
-   `LLM_MODEL` is present and not blank.
-   `LLM_TIMEOUT` is greater than zero.
-   `OUTPUT_TOKEN_LIMIT` is greater than zero.
-   `CONTEXT_TOKEN_LIMIT` is greater than zero.

The token limits are independently validated. The application also
checks that the input token usage plus reserved output capacity fits
within the configured context limit before making the API request.

## Run the application

From this directory:

``` powershell
python main.py
```

The application builds the prompt, calculates the token budget, calls
the Groq API, and validates the returned JSON as a `TaskRecommendation`.

## Run tests

Run only this module's tests:

``` powershell
python -m pytest tests/ -v
```

Run the tests with coverage of the full current test suite for this
module:

``` powershell
python -m pytest -v
```

The tests cover:

-   Valid and invalid configuration values.
-   Successful LLM client responses.
-   Empty model response handling.
-   Propagation of Groq API errors and timeouts.
-   Valid and invalid structured-output data.

The LLM client tests mock the external API call; they should not require
a live Groq request.

## Design notes

-   `config.py` owns environment loading and configuration validation.
-   `llm_client.py` owns communication with the Groq SDK.
-   `main.py` orchestrates the application workflow.
-   Pydantic owns structured response validation through the
    `TaskRecommendation` schema.
-   The prompt-processing functions are reused from
    `day_3_prompt_processing` rather than duplicated here.

This separation keeps provider communication, configuration,
orchestration, and data validation easier to test and maintain.

## Troubleshooting

**Missing API key or model**

Check that `.env` exists in this directory and contains non-empty
`GROQ_API_KEY` and `LLM_MODEL` values.

**Token budget exceeded**

Review `CONTEXT_TOKEN_LIMIT`, `OUTPUT_TOKEN_LIMIT`, and the size of the
constructed prompt. The reserved output capacity is included in the
budget check.

**API timeout or API error**

Check network connectivity, the API key, model availability, and the
configured timeout. The application reports expected API failures from
its entry point.

**Import error for prompt-processing modules**

Confirm that `day_3_prompt_processing` and `day_4_integration` are
sibling directories under `03_LLM_ENGINEERING`, as shown in the project
structure.

------------------------------------------------------------------------

