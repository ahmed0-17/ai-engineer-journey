import sys
from pathlib import Path
from unittest.mock import patch, Mock
import pytest
from groq import APIError, APITimeoutError
import httpx


DAY_4_PATH = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(DAY_4_PATH))

from Week_9.day_4_integration.config import OUTPUT_TOKEN_LIMIT, LLM_MODEL
from Week_9.day_4_integration.llm_client import generate_response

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
        max_completion_tokens=OUTPUT_TOKEN_LIMIT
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
