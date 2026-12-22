from .exceptions import ProviderConfigurationError
from .interfaces import LLMProvider, StorageProvider, TTSProvider, VideoGenerationProvider


class ProviderRegistry:
    def __init__(self) -> None:
        self._providers: dict[tuple[str, str], object] = {}

    def register_llm(self, name: str, provider: LLMProvider) -> None:
        self._register("llm", name, provider, LLMProvider)

    def register_tts(self, name: str, provider: TTSProvider) -> None:
        self._register("tts", name, provider, TTSProvider)

    def register_video(self, name: str, provider: VideoGenerationProvider) -> None:
        self._register("video", name, provider, VideoGenerationProvider)

    def register_storage(self, name: str, provider: StorageProvider) -> None:
        self._register("storage", name, provider, StorageProvider)

    def get_llm(self, name: str) -> LLMProvider:
        provider = self._get("llm", name, LLMProvider)
        if not isinstance(provider, LLMProvider):
            raise ProviderConfigurationError(f"registered provider {name!r} is not an LLM provider")
        return provider

    def get_tts(self, name: str) -> TTSProvider:
        provider = self._get("tts", name, TTSProvider)
        if not isinstance(provider, TTSProvider):
            raise ProviderConfigurationError(f"registered provider {name!r} is not a TTS provider")
        return provider

    def get_video(self, name: str) -> VideoGenerationProvider:
        provider = self._get("video", name, VideoGenerationProvider)
        if not isinstance(provider, VideoGenerationProvider):
            raise ProviderConfigurationError(
                f"registered provider {name!r} is not a video provider"
            )
        return provider

    def get_storage(self, name: str) -> StorageProvider:
        provider = self._get("storage", name, StorageProvider)
        if not isinstance(provider, StorageProvider):
            raise ProviderConfigurationError(
                f"registered provider {name!r} is not a storage provider"
            )
        return provider

    def _register(
        self,
        kind: str,
        name: str,
        provider: object,
        interface: type[object],
    ) -> None:
        if not name.strip():
            raise ProviderConfigurationError("provider name is required")
        if not isinstance(provider, interface):
            raise ProviderConfigurationError(
                f"provider {name!r} does not implement {interface.__name__}"
            )
        self._providers[(kind, name)] = provider

    def _get(
        self,
        kind: str,
        name: str,
        interface: type[object],
    ) -> object:
        try:
            provider = self._providers[(kind, name)]
        except KeyError as exc:
            raise ProviderConfigurationError(
                f"provider {name!r} is not registered for {kind}"
            ) from exc
        if not isinstance(provider, interface):
            raise ProviderConfigurationError(
                f"registered provider {name!r} does not implement {interface.__name__}"
            )
        return provider
