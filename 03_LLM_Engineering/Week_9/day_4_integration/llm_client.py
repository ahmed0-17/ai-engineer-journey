from groq import Groq
from config import GROQ_API_KEY, OUTPUT_TOKEN_LIMIT, LLM_MODEL, LLM_TIMEOUT

client = Groq(api_key=GROQ_API_KEY, 
              timeout=LLM_TIMEOUT
              )



def generate_response(messages: list[dict], temperature:float=1.0) -> str:
      
    if not 0.0 <= temperature <= 2.0:
     raise ValueError("Temperature must be between 0.0 and 2.0!")  
    
    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=messages,
        max_completion_tokens=OUTPUT_TOKEN_LIMIT,
        temperature=temperature
    )

    content = response.choices[0].message.content

    if content is None:
        raise ValueError("LLM returned an empty response!")

    return content