from groq import Groq

client = Groq()

response = client.chat.completions.create(
    model="YOUR_MODEL",
    messages=[
        {"role": "user", "content": "Explain Python"}
    ],
)