import pytest
from app.client import NanoGPTClient

def test_missing_api_key_is_clear():
    with pytest.raises(ValueError, match="NANOGPT_API_KEY"):
        NanoGPTClient("", "https://example.invalid/v1", "test-model")
