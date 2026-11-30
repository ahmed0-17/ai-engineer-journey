import sys
from pathlib import Path

root_dir = Path(__file__).resolve().parent.parent
sys.path.append(str(root_dir))

from prompt_builder import build_prompt
from token_budget import calculate_token_budget

class TokenLimitExceedError(Exception):
 pass   


history=[
     {"role": "user", "content": "What is Universe?"},
    {"role": "assistant", "content": "Universe is ..."}
]


system_prompt = "You are an expert AI engineer."
user_msg = "So is universe bigger than galaxy?"

messages = build_prompt(system_prompt, history, user_msg)

system_prompt = messages[0]["content"]
conversation_history = " ".join(
    message["content"] for message in messages[1:-1]
)
user_msg = messages[-1]["content"]

context_limit=1600
reserved_output=2500

(system_prompt_tokens,conversation_history_tokens,
 user_message_tokens,input_total_tokens,reserved_output,
 context_remaining_capacity)=calculate_token_budget(system_prompt,conversation_history,user_msg,context_limit,reserved_output)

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