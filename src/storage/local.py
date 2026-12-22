from hashlib import sha256
from pathlib import Path

from providers.models import StorageObject


class LocalStorage:
    def __init__(self, root: Path) -> None:
        self.root = root
        self.root.mkdir(parents=True, exist_ok=True)

    async def put(self, object: StorageObject) -> str:
        target = self.root / object.key
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(object.bytes)
        return object.key

    async def get(self, key: str) -> StorageObject:
        target = self.root / key
        if not target.is_file():
            raise FileNotFoundError(key)
        data = target.read_bytes()
        suffix = target.suffix.lower()
        media_type = "video/mp4" if suffix == ".mp4" else "application/octet-stream"
        return StorageObject(key=key, bytes=data, media_type=media_type)

    async def delete(self, key: str) -> None:
        target = self.root / key
        if target.is_file():
            target.unlink()

    def checksum(self, key: str) -> str | None:
        target = self.root / key
        if not target.is_file():
            return None
        return sha256(target.read_bytes()).hexdigest()
