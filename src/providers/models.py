from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class GenerationUsage(BaseModel):
    model_config = ConfigDict(extra="forbid")

    input_units: int = Field(default=0, ge=0)
    output_units: int = Field(default=0, ge=0)
    cost: float | None = Field(default=None, ge=0)
    currency: str | None = None


class LLMRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    system_prompt: str
    prompt: str
    temperature: float = Field(default=0.2, ge=0, le=2)
    max_output_tokens: int | None = Field(default=None, gt=0)


class LLMResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    text: str
    model: str
    usage: GenerationUsage = Field(default_factory=GenerationUsage)


class TTSRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    text: str = Field(min_length=1)
    voice_id: str = Field(min_length=1)
    language: str = "fil"
    format: Literal["mp3", "wav", "ogg"] = "wav"


class AudioArtifact(BaseModel):
    model_config = ConfigDict(extra="forbid")

    bytes: bytes
    media_type: str
    duration_seconds: float | None = Field(default=None, ge=0)


class TTSResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    audio: AudioArtifact
    model: str
    usage: GenerationUsage = Field(default_factory=GenerationUsage)


class VideoRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    prompt: str = Field(min_length=1)
    width: int = Field(default=1080, gt=0)
    height: int = Field(default=1920, gt=0)
    duration_seconds: int = Field(default=45, gt=0)
    negative_prompt: str | None = None


class VideoResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    bytes: bytes
    media_type: str = "video/mp4"
    width: int = Field(gt=0)
    height: int = Field(gt=0)
    duration_seconds: float = Field(gt=0)
    model: str
    usage: GenerationUsage = Field(default_factory=GenerationUsage)


class StorageObject(BaseModel):
    model_config = ConfigDict(extra="forbid")

    key: str = Field(min_length=1)
    bytes: bytes
    media_type: str
