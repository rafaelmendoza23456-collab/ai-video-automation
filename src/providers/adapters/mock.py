from ..exceptions import ProviderError
from ..interfaces import LLMProvider, StorageProvider, TTSProvider, VideoGenerationProvider
from ..models import (
    AudioArtifact,
    GenerationUsage,
    LLMRequest,
    LLMResponse,
    StorageObject,
    TTSRequest,
    TTSResponse,
    VideoRequest,
    VideoResponse,
)


class MockLLMProvider(LLMProvider):
    async def generate(self, request: LLMRequest) -> LLMResponse:
        text = (
            "Draft: "
            f"{request.prompt[:200]}"
        )
        return LLMResponse(
            text=text,
            model="mock-llm",
            usage=GenerationUsage(input_units=1, output_units=1),
        )


class MockTTSProvider(TTSProvider):
    async def synthesize(self, request: TTSRequest) -> TTSResponse:
        payload = request.text.encode("utf-8")
        return TTSResponse(
            audio=AudioArtifact(
                bytes=payload,
                media_type=f"audio/{request.format}",
                duration_seconds=max(1.0, len(request.text) / 12.0),
            ),
            model="mock-tts",
            usage=GenerationUsage(input_units=len(request.text), output_units=1),
        )


class MockVideoProvider(VideoGenerationProvider):
    async def generate_video(self, request: VideoRequest) -> VideoResponse:
        return VideoResponse(
            bytes=f"mock-video:{request.prompt[:80]}".encode("utf-8"),
            media_type="video/mp4",
            width=request.width,
            height=request.height,
            duration_seconds=float(request.duration_seconds),
            model="mock-video",
            usage=GenerationUsage(input_units=1, output_units=1),
        )


class MockStorageProvider(StorageProvider):
    def __init__(self) -> None:
        self.objects: dict[str, StorageObject] = {}

    async def put(self, object: StorageObject) -> str:
        self.objects[object.key] = object
        return object.key

    async def get(self, key: str) -> StorageObject:
        try:
            return self.objects[key]
        except KeyError as exc:
            raise ProviderError(f"mock storage key not found: {key}") from exc

    async def delete(self, key: str) -> None:
        self.objects.pop(key, None)
