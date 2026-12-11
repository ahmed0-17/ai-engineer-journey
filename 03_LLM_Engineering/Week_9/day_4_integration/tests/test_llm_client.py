import sys
from pathlib import Path
from unittest.mock import patch, Mock
import httpx

import pytest
from groq import APIError, APITimeoutError

DAY_4_PATH = Path(__file__).resolve().parent.parent
MAIN_PATH = Path(__file__).resolve().parent.parent.parent / "Week_10" / "Day_1"

sys.path.insert(0, str(DAY_4_PATH))
sys.path.insert(0, str(MAIN_PATH))

from config import OUTPUT_TOKEN_LIMIT, LLM_MODEL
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

    mock_create.assert_called_once_with(
        model=LLM_MODEL,
        messages=[
            {"role": "user", "content": "Hello"}
        ],
        max_completion_tokens=OUTPUT_TOKEN_LIMIT,
        temperature=1.0
    )



def test_generate_response_empty_content():

    fake_response = Mock()
    fake_response.choices = [
        Mock(
            message=Mock(content=None)
        )
    ]

    with patch("llm_client.client.chat.completions.create") as mock_create:
        mock_create.return_value = fake_response

        with pytest.raises(
            ValueError,
            match="LLM returned an empty response!"
        ):
            generate_response(
                messages=[{"role": "user", "content": "Hello"}]
            )   





def test_generate_response_api_error():
    with patch("llm_client.client.chat.completions.create") as mock_create:

        mock_create.side_effect = APIError(
            message="API request failed",
            request=None,
            body=None
        )

        with pytest.raises(APIError):
            generate_response(
                messages=[{"role": "user", "content": "Hello"}]
            )



def test_generate_response_timeout():
    with patch("llm_client.client.chat.completions.create") as mock_create:

        mock_create.side_effect = APITimeoutError(
            request=httpx.Request("POST", "https://api.groq.com")
        )

        with pytest.raises(APITimeoutError):
            generate_response(
                messages=[{"role": "user", "content": "Hello"}]
            )



def test_invalid_temperature():
    with pytest.raises(ValueError, match="Temperature must be between"):
        generate_response(
            messages=[{"role": "user", "content": "Hello"}],
            temperature=2.5
        )

        
        
def test_temperature_passed_to_api():
    with patch("llm_client.client.chat.completions.create") as mock_create:

        mock_response = Mock()

        mock_response.choices = [
            Mock(
                message=Mock(
                    content="Test response"
                )
            )
        ]

        mock_create.return_value = mock_response

        generate_response(
            messages=[{"role": "user", "content": "Hello"}],
            temperature=0.5
        )

        assert mock_create.call_args.kwargs["temperature"] == 0.5        