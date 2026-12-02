import sys
from pathlib import Path
from unittest.mock import patch, Mock

DAY_4_PATH = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(DAY_4_PATH))

from llm_client import generate_response

def test_generate_response():

    fake_response = Mock()

    fake_response.choices = [
        Mock(
            message=Mock(
                content="This is a mocked LLM response."
            )
        )
    ]

    with patch("llm_client.client.chat.completions.create") as mock_create:

        mock_create.return_value = fake_response

        result = generate_response(
            messages=[
                {"role": "user", "content": "Hello"}
            ]
        )

    assert result == "This is a mocked LLM response."
    mock_create.assert_called_once()