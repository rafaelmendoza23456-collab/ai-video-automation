from dataclasses import dataclass

import redis.asyncio as redis

from core.errors import ProviderTransientError


@dataclass(frozen=True, slots=True)
class QueueTask:
    job_id: str
    attempt_no: int
    step: str
    payload: dict[str, str]


class QueueUnavailableError(ProviderTransientError):
    pass


def queue_names() -> dict[str, str]:
    return {
        "llm": "ai-video:queue:llm",
        "tts": "ai-video:queue:tts",
        "render": "ai-video:queue:render",
        "publish": "ai-video:queue:publish",
        "dead_letter": "ai-video:queue:dead-letter",
    }


class RedisQueue:
    def __init__(self, url: str = "redis://localhost:6379/0") -> None:
        self.client = redis.from_url(url, decode_responses=True)  # type: ignore[no-untyped-call]

    async def close(self) -> None:
        await self.client.aclose()

    async def enqueue(self, queue_name: str, task: QueueTask) -> str:
        try:
            return str(
                await self.client.xadd(
                    queue_name,
                    {
                        "job_id": task.job_id,
                        "attempt_no": str(task.attempt_no),
                        "step": task.step,
                        "payload": str(task.payload),
                    },
                )
            )
        except Exception as exc:
            raise QueueUnavailableError("Queue is unavailable") from exc
