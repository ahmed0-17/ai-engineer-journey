import pytest
import httpx

from unittest.mock import AsyncMock, MagicMock, patch
from groq import APIConnectionError, APIStatusError

from async_LLMAPI import async_llm_response


@pytest.mark.asyncio
async def test_successful_response():

    mock_response = MagicMock()
    mock_response.choices[0].message.content = "Hello from LLM"

    with patch("async_LLMAPI.AsyncGroq") as mock_client:

        mock_client.return_value.chat.completions.create = AsyncMock(
            return_value=mock_response
        )

        mock_client.return_value.close=AsyncMock()
        
        result = await async_llm_response(
            [{"role": "user", "content": "Hello"}]
        )

        assert result == "Hello from LLM"
        
        
        
        
        
@pytest.mark.asyncio
async def test_empty_response():

    mock_response = MagicMock()
    mock_response.choices[0].message.content = None

    with patch("async_LLMAPI.AsyncGroq") as mock_client:

        mock_client.return_value.chat.completions.create = AsyncMock(
            return_value=mock_response
        )

        mock_client.return_value.close = AsyncMock()

        messages = [
            {"role": "user", "content": "Hello"}
        ]

        with pytest.raises(ValueError):
            await async_llm_response(messages)                    
            
            


@pytest.mark.asyncio
async def test_API_connection_error():

    # Arrange: Create connection error object
    error = APIConnectionError(
        request=httpx.Request(
            "POST",
            "https://api.groq.com"
        )
    )

    messages = [{"role": "user","content": "Hello"}]

    with patch("async_LLMAPI.AsyncGroq") as mock_client:

        # Simulate API connection failure
        mock_client.return_value.chat.completions.create = AsyncMock(
            side_effect=error
        )

        mock_client.return_value.close = AsyncMock()

        # Act & Assert
        with pytest.raises(APIConnectionError):
            await async_llm_response(messages)
            
            
            
@pytest.mark.asyncio
async def test_api_status_error():
    
  request = httpx.Request(
    "POST",
    "https://api.groq.com"
)
  
  error=APIStatusError(
      "Rate limit exceeded",
       response=httpx.Response(429,request=request),
       body=None
  )



  messages=[{"role":"user","content":"What is RAG?"}]
  
  with patch("async_LLMAPI.AsyncGroq") as mock_client:
          mock_client.return_value.chat.completions.create=AsyncMock(
            side_effect=error  
          )
          
          mock_client.return_value.close=AsyncMock()
          
          with pytest.raises(APIStatusError) as exc_info:
            await async_llm_response(messages)
               
          assert exc_info.value.status_code == 429   