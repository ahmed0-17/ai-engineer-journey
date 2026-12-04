from llm_client import generate_response

messages = [
    {
        "role": "system",
        "content": "You are a creative writing assistant."
    },
    {
        "role": "user",
        "content": "Write a unique 3-line story about an AI robot in roman urdu."
    }
]

temperatures = [0.0, 0.5, 1.0]

for temperature in temperatures:

    print(f"\n{'=' * 40}")
    print(f"Temperature: {temperature}")
    print("=" * 40)

    response = generate_response(
        messages=messages,
        temperature=temperature
    )

    print(response)