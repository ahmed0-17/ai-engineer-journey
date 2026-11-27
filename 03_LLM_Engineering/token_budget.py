from tokenization import encoding


def calculate_token_budget(
    system_prompt: str,
    conversation_history: str,
    user_message: str,
    context_limit: int,
    reserved_output: int
):

    system_prompt_tokens=len(encoding.encode(system_prompt))
    conversation_history_tokens=len(encoding.encode(conversation_history))
    user_message_tokens=len(encoding.encode(user_message))
    input_total_tokens=system_prompt_tokens+conversation_history_tokens+user_message_tokens
    context_remaining_capacity=context_limit-(input_total_tokens+reserved_output)
    return (
            system_prompt_tokens,
            conversation_history_tokens,
            user_message_tokens,
            input_total_tokens,
            reserved_output,
            context_remaining_capacity,

            )



