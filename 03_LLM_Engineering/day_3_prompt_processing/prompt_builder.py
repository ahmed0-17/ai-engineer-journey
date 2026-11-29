def build_prompt(
    system_prompt: str,
    conversation_history: list[dict],
    user_message: str
) -> list[dict]:

    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    messages = messages + conversation_history

    messages = messages + [
        {
            "role": "user",
            "content": user_message
        }
    ]

    return messages


conversation_history = [
    {"role": "user", "content": "What is Universe?"},
    {"role": "assistant", "content": "Universe is ..."}
]

chat = build_prompt(
    system_prompt="You are a helpful AI assistant.",
    conversation_history=conversation_history,
    user_message="Tell me more about it."
)

print(chat)