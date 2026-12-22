from abc import ABC, abstractmethod

from .models import (
    LLMRequest,
    LLMResponse,
    StorageObject,
    TTSRequest,
    TTSResponse,
    VideoRequest,
    VideoResponse,
)


class LLMProvider(ABC):
    @abstractmethod
    async def generate(self, request: LLMRequest) -> LLMResponse:
        """Generate an unapproved text draft."""


class TTSProvider(ABC):
    @abstractmethod
    async def synthesize(self, request: TTSRequest) -> TTSResponse:
        """Synthesize narration audio."""


class VideoGenerationProvider(ABC):
    @abstractmethod
    async def generate_video(self, request: VideoRequest) -> VideoResponse:
        """Generate or assemble provider-specific video output."""


class StorageProvider(ABC):
    @abstractmethod
    async def put(self, object: StorageObject) -> str:
        """Store an object and return its provider-independent key."""

    @abstractmethod
    async def get(self, key: str) -> StorageObject:
        """Retrieve an object by key."""

    @abstractmethod
    async def delete(self, key: str) -> None:
        """Delete an object by key."""
