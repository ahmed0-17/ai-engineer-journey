import sys
from pathlib import Path

root_dir = Path(__file__).resolve().parent.parent
sys.path.append(str(root_dir))

from Week_9.day_3_prompt_processing.prompt_builder import build_prompt
from Week_9.day_3_prompt_processing.token_budget import calculate_token_budget
from Week_9.day_3_prompt_processing.structured_outputs import TaskRecommendation

class TokenLimitExceedError(Exception):
 pass   

response_data = {
    "title": "Complete token module",
    "priority": "High",
    "deadline": "2026-12-05",
    "description": "Complete prompt processing module."
}

history = [
    {"role": "user", "content": "What is Universe?"},
    {"role": "assistant", "content": "Universe is extremely large."},
    {"role": "user", "content": "What is a galaxy?"},
    {"role": "assistant", "content": "A galaxy contains stars."},
    {"role": "user", "content": "What is the Milky Way?"},
    {"role": "assistant", "content": "Milky Way is our galaxy."}
]

system_prompt = "You are an expert AI engineer."
user_msg = "So is universe bigger than galaxy?"
max_history=5

messages = build_prompt(system_prompt, history, max_history, user_msg)

system_prompt = messages[0]["content"]
conversation_history = " ".join(
    message["content"] for message in messages[1:-1]
)
user_msg = messages[-1]["content"]

context_limit=1600
reserved_output=2500

budget = calculate_token_budget(
    system_prompt,
    conversation_history,
    user_msg,
    context_limit,
    reserved_output
)

system_prompt_tokens = budget["system_prompt_tokens"]
conversation_history_tokens = budget["conversation_history_tokens"]
user_message_tokens = budget["user_message_tokens"]
input_total_tokens = budget["input_total_tokens"]
reserved_output = budget["reserved_output"]
context_remaining_capacity = budget["context_remaining_capacity"]

try:
    if input_total_tokens + reserved_output > context_limit:
        raise TokenLimitExceedError(
            f"Token limit exceeded! "
            f"Context limit: {context_limit}, "
            f"Input tokens: {input_total_tokens}, "
            f"Reserved output: {reserved_output}, "
            f"Total required: {input_total_tokens + reserved_output}"
        )

except TokenLimitExceedError as error:
    print("ERROR:", error)

else:
    print("Input tokens:", input_total_tokens)
    print("Reserved output:", reserved_output)
    print("Remaining capacity:", context_remaining_capacity)

    validated_response = TaskRecommendation.model_validate(response_data)

    print("Validated Object:")
    print(validated_response)

    print("Validated dictionary:")
    print(validated_response.model_dump())

    print("Validated JSON:")
    print(validated_response.model_dump_json())