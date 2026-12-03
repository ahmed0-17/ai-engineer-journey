from tokenization import encoding


def calculate_token_budget(
    system_prompt: str,
    conversation_history: str,
    user_message: str,
    context_limit: int,                                             
    reserved_output: int
):


    if context_limit <= 0:
     raise ValueError("context_limit must be positive")

    if reserved_output < 0:
     raise ValueError("reserved_output cannot be negative")

    system_prompt_tokens=len(encoding.encode(system_prompt))
    conversation_history_tokens=len(encoding.encode(conversation_history))
    user_message_tokens=len(encoding.encode(user_message))
    input_total_tokens=system_prompt_tokens+conversation_history_tokens+user_message_tokens
    context_remaining_capacity=context_limit-(input_total_tokens+reserved_output)
   
    return {
    "system_prompt_tokens": system_prompt_tokens,
    "conversation_history_tokens": conversation_history_tokens,
    "user_message_tokens": user_message_tokens,
    "input_total_tokens": input_total_tokens,
    "reserved_output": reserved_output,
    "context_remaining_capacity": context_remaining_capacity
     }



