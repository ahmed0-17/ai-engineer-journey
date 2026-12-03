def build_prompt(
    system_prompt: str,
    conversation_history: list[dict],
    max_history: int,
    user_message: str,
) -> list[dict]:

    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    if(max_history==0):
        messages = messages + [{"role":"user","content":user_message}]
        return messages
    if(max_history<0):
        raise ValueError("max history can't be negative")
         
    messages = messages + conversation_history[-max_history:]

    messages = messages + [
        {
            "role": "user",
            "content": user_message
        }
    ]

    return messages

