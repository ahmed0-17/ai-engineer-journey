from groq import APIConnectionError, APIStatusError, AsyncGroq
import asyncio
import sys
from pathlib import Path

MAIN_PATH = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(MAIN_PATH))

from config import GROQ_API_KEY, LLM_MODEL


async def async_llm_response(messages: list[dict]) -> str:
    client = AsyncGroq(api_key=GROQ_API_KEY)

    try:
        response = await client.chat.completions.create(
            model=LLM_MODEL,
            messages=messages,
        )

        return response.choices[0].message.content

    except APIConnectionError:
        print("Provider connection failed")
        raise

    except APIStatusError as exc:
        print("Provider returned an error:", exc.status_code)
        raise

    finally:
        await client.close()


async def main():
    messages = [
        {
            "role": "user",
            "content": "Explain Python decorators"
        }
    ]

    result = await async_llm_response(messages)
    print(result)


if __name__ == "__main__":
    asyncio.run(main())
