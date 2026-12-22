from pathlib import Path

import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine

from api.main import create_app
from db.models import Base


@pytest.mark.asyncio
async def test_health_endpoints(tmp_path) -> None:
    app = create_app()
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        live = await client.get("/health/live")
        assert live.status_code == 200
        assert live.json() == {"status": "alive"}


@pytest.mark.asyncio
async def test_submit_and_get_job_with_idempotency(tmp_path) -> None:
    Path("data").mkdir(parents=True, exist_ok=True)
    app = create_app()
    engine = create_async_engine("sqlite+aiosqlite:///./data/app.db")
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    await engine.dispose()
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        payload = {
            "topic": "Why suspicious messages work",
            "audience_need": "Recognize digital scams",
        }
        first = await client.post(
            "/jobs",
            json=payload,
            headers={"Idempotency-Key": "duplicate-key-test"},
        )
        assert first.status_code == 201
        job = first.json()

        second = await client.post(
            "/jobs",
            json=payload,
            headers={"Idempotency-Key": "duplicate-key-test"},
        )
        assert second.status_code == 201
        assert second.json()["id"] == job["id"]

        fetched = await client.get(f"/jobs/{job['id']}")
        assert fetched.status_code == 200
        assert fetched.json()["state"] == "submitted"
