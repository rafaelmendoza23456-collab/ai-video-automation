import pytest

from providers.adapters import (
    MockLLMProvider,
    MockStorageProvider,
    MockTTSProvider,
    MockVideoProvider,
)
from providers.exceptions import ProviderConfigurationError, ProviderError
from providers.factory import ProviderFactory, ProviderSelection
from providers.models import LLMRequest, StorageObject, TTSRequest, VideoRequest
from providers.registry import ProviderRegistry


def make_factory() -> ProviderFactory:
    registry = ProviderRegistry()
    registry.register_llm("mock", MockLLMProvider())
    registry.register_tts("mock", MockTTSProvider())
    registry.register_video("mock", MockVideoProvider())
    registry.register_storage("mock", MockStorageProvider())
    return ProviderFactory(
        registry,
        ProviderSelection(llm="mock", tts="mock", video="mock", storage="mock"),
    )


@pytest.mark.asyncio
async def test_mock_providers_work_through_provider_neutral_contracts() -> None:
    factory = make_factory()
    draft = await factory.llm().generate(
        LLMRequest(system_prompt="Draft a script.", prompt="Digital literacy")
    )
    audio = await factory.tts().synthesize(TTSRequest(text="Kumusta", voice_id="mock-fil"))
    video = await factory.video().generate_video(VideoRequest(prompt="Explain the topic"))
    storage = factory.storage()
    key = await storage.put(
        StorageObject(key="jobs/demo/video.mp4", bytes=video.bytes, media_type="video/mp4")
    )

    assert draft.model == "mock-llm"
    assert audio.audio.bytes
    assert video.width == 1080
    assert (await storage.get(key)).bytes == video.bytes


@pytest.mark.asyncio
async def test_mock_storage_reports_missing_object() -> None:
    storage = MockStorageProvider()
    with pytest.raises(ProviderError, match="not found"):
        await storage.get("missing")


def test_registry_rejects_unregistered_provider() -> None:
    registry = ProviderRegistry()
    with pytest.raises(ProviderConfigurationError, match="not registered"):
        registry.get_llm("missing")


def test_registry_rejects_blank_provider_names() -> None:
    registry = ProviderRegistry()
    with pytest.raises(ProviderConfigurationError, match="name is required"):
        registry.register_llm(" ", MockLLMProvider())
