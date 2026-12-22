from typing import TypeVar

from .exceptions import ProviderConfigurationError
from .interfaces import (
    LLMProvider,
    StorageProvider,
    TTSProvider,
    VideoGenerationProvider,
)

Provider = TypeVar(
    "Provider",
    LLMProvider,
    TTSProvider,
    VideoGenerationProvider,
    StorageProvider,
)


class ProviderRegistry:
    def __init__(self) -> None:
        self._providers: dict[tuple[type[Provider], str], Provider] = {}

    def register(self, interface: type[Provider], name: str, provider: Provider) -> None:
        if not isinstance(interface, type):
            raise ProviderConfigurationError("interface must be a provider interface class")
        if not name.strip():
            raise ProviderConfigurationError("provider name is required")
        if not isinstance(provider, interface):
            raise ProviderConfigurationError(
                f"provider {name!r} does not implement {interface.__name__}"
            )
        self._providers[(interface, name)] = provider

    def get(self, interface: type[Provider], name: str) -> Provider:
        try:
            return self._providers[(interface, name)]
        except KeyError as exc:
            raise ProviderConfigurationError(
                f"provider {name!r} is not registered for {interface.__name__}"
            ) from exc
