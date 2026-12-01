from llm_client import client

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "user",
            "content": "Explain what an LLM is in simple words."
        }
    ],
    max_completion_tokens=300
)

print(response.choices[0].message.content)