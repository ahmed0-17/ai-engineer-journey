from pathlib import Path
import sys

DAY_4_PATH=Path(__file__).resolve().parent.parent /"day_4_integration"
sys.path.append(str(DAY_4_PATH))
 
from llm_client import generate_response

messages = [
    {
        "role": "system",
        "content": "You are a professional Python developer."
    },
    {
        "role": "user",
        "content": (
      "Explain the Python library "
    "'fastjson_validator' and show how to install "
    "it using pip. Include a working code example."
)
    }
]

response = generate_response(
    messages=messages,
    temperature=0.7
)

print("Hallucination Experiment")
print("=" * 40)
print(response)