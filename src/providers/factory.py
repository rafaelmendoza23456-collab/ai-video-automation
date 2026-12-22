from pydantic import BaseModel, ConfigDict

from .interfaces import (
    LLMProvider,
    StorageProvider,
    TTSProvider,
    VideoGenerationProvider,
)
from .registry import ProviderRegistry


class ProviderSelection(BaseModel):
    model_config = ConfigDict(extra="forbid")

    llm: str
    tts: str
    video: str
    storage: str


class ProviderFactory:
    def __init__(
        self,
        registry: ProviderRegistry,
        selection: ProviderSelection,
    ) -> None:
        self.registry = registry
        self.selection = selection

    def llm(self) -> LLMProvider:
        return self.registry.get(LLMProvider, self.selection.llm)

    def tts(self) -> TTSProvider:
        return self.registry.get(TTSProvider, self.selection.tts)

    def video(self) -> VideoGenerationProvider:
        return self.registry.get(VideoGenerationProvider, self.selection.video)

    def storage(self) -> StorageProvider:
        return self.registry.get(StorageProvider, self.selection.storage)
