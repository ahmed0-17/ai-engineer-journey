import sys  
from pathlib import Path

from pydantic import ValidationError
from groq import APIError, APITimeoutError

DAY_3_PATH = Path(__file__).resolve().parent.parent / "day_1,2,3_prompt_processing"
MAIN_PATH = Path(__file__).resolve().parent.parent.parent / "Week_10" / "Day_1"

sys.path.insert(0, str(DAY_3_PATH))
sys.path.insert(1, str(MAIN_PATH))

from config import OUTPUT_TOKEN_LIMIT, CONTEXT_TOKEN_LIMIT
from llm_client import generate_response
from prompt_builder import build_prompt
from token_budget import calculate_token_budget
from structured_outputs import TaskRecommendation


def main():

    system_prompt = "You are a Professional AI Engineer."
    conversation_history = []

    user_message = """
    Recommend one task for an AI Engineering student.

    Return these fields:
    - title max length 30 characters
    - priority (Low, Medium, High)
    - deadline (YYYY-MM-DD)
    - description max length 100 characters
    Return only valid JSON. Do not include Markdown.
    """

    messages = build_prompt(
        system_prompt=system_prompt,
        conversation_history=conversation_history,
        max_history=5,
        user_message=user_message
    )

    system_prompt = messages[0]["content"]

    conversation_history = " ".join(
        message["content"] for message in messages[1:-1]
    )

    user_message = messages[-1]["content"]

    budget = calculate_token_budget(
        system_prompt=system_prompt,
        conversation_history=conversation_history,
        user_message=user_message,
        context_limit=CONTEXT_TOKEN_LIMIT,
        reserved_output=OUTPUT_TOKEN_LIMIT
    )

    if budget["context_remaining_capacity"] < 0:
        raise ValueError(
            "Token limit exceeded! "
            f"Required tokens: "
            f"{budget['input_total_tokens'] + budget['reserved_output']}"
        )

    print("Token budget validated successfully!")
    print("Token Budget:", budget)

    try:

        response = generate_response(messages)
        validated_data = TaskRecommendation.model_validate_json(response)

    except ValidationError as error:
        print("LLM response : validation failed!")
        print(error)

    except APITimeoutError as error:
        print("Groq API request timed out!")
        print(error)

    except APIError as error:
        print("Groq API request failed!")
        print(error)
        

    except Exception as error:
        print("Unexpected application error!")
        print(error)

    else:
        print("\nValidated Task Recommendation:")
        print(validated_data)

        print("\nDictionary:")
        print(validated_data.model_dump(mode="json"))




if __name__=="__main__":
    main()