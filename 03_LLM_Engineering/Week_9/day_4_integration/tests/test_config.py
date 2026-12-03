
import importlib
import pytest
import sys
from pathlib import Path

DAY_4_PATH = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(DAY_4_PATH))
import Week_9.day_4_integration.config as config


def set_valid_environment(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "test-api-key")
    monkeypatch.setenv("LLM_MODEL", "test-model")
    monkeypatch.setenv("OUTPUT_TOKEN_LIMIT", "1200")
    monkeypatch.setenv("CONTEXT_TOKEN_LIMIT", "2000")
    monkeypatch.setenv("LLM_TIMEOUT", "30")


def test_valid_configuration(monkeypatch):
    set_valid_environment(monkeypatch)

    importlib.reload(config)

    assert config.GROQ_API_KEY == "test-api-key"
    assert config.LLM_MODEL == "test-model"
    assert config.OUTPUT_TOKEN_LIMIT == 1200
    assert config.CONTEXT_TOKEN_LIMIT == 2000
    assert config.LLM_TIMEOUT == 30.0


def test_missing_api_key(monkeypatch):
    set_valid_environment(monkeypatch)
    monkeypatch.setenv("GROQ_API_KEY", " ")

    with pytest.raises(ValueError, match="GROQ_API_KEY is missing"):
        importlib.reload(config)


def test_missing_model(monkeypatch):
    set_valid_environment(monkeypatch)
    monkeypatch.setenv("LLM_MODEL", "")

    with pytest.raises(ValueError, match="LLM_MODEL is missing"):
        importlib.reload(config)


def test_invalid_timeout(monkeypatch):
    set_valid_environment(monkeypatch)
    monkeypatch.setenv("LLM_TIMEOUT", "0")

    with pytest.raises(ValueError, match="LLM_TIMEOUT must be greater than 0"):
        importlib.reload(config)


def test_invalid_output_token_limit(monkeypatch):
    set_valid_environment(monkeypatch)
    monkeypatch.setenv("OUTPUT_TOKEN_LIMIT", "0")

    with pytest.raises(ValueError, match="OUTPUT_TOKEN_LIMIT must be greater than 0"):
        importlib.reload(config)


def test_invalid_context_token_limit(monkeypatch):
    set_valid_environment(monkeypatch)
    monkeypatch.setenv("CONTEXT_TOKEN_LIMIT", "0")

    with pytest.raises(ValueError, match="CONTEXT_TOKEN_LIMIT must be greater than 0"):
        importlib.reload(config)


def test_output_limit_exceeds_context_limit(monkeypatch):
    set_valid_environment(monkeypatch)

    monkeypatch.setenv("OUTPUT_TOKEN_LIMIT", "2500")
    monkeypatch.setenv("CONTEXT_TOKEN_LIMIT", "2000")

    with pytest.raises(
        ValueError,
        match="OUTPUT_TOKEN_LIMIT cannot exceed CONTEXT_TOKEN_LIMIT"
    ):
        importlib.reload(config)