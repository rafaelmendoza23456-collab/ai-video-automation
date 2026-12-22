from pathlib import Path

import pytest

from providers.models import StorageObject
from storage.local import LocalStorage


@pytest.mark.asyncio
async def test_local_storage_round_trip_and_checksum(tmp_path: Path) -> None:
    storage = LocalStorage(tmp_path)
    artifact = StorageObject(
        key="jobs/demo/video.mp4",
        bytes=b"video-data",
        media_type="video/mp4",
    )
    assert await storage.put(artifact) == artifact.key
    assert (await storage.get(artifact.key)).bytes == b"video-data"
    assert storage.checksum(artifact.key)
    await storage.delete(artifact.key)
    assert storage.checksum(artifact.key) is None
