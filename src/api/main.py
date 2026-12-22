from pathlib import Path

from fastapi import Depends, FastAPI, Header, HTTPException, Query
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from core.config import Settings
from core.idempotency import idempotency_key
from core.jobs.state_machine import InvalidJobTransitionError, JobState, transition_job
from db.models import Base
from db.repositories.jobs import JobRepository
from db.session import create_session_factory


class JobSubmission(BaseModel):
    model_config = ConfigDict(extra="forbid")

    topic: str = Field(min_length=3, max_length=500)
    audience_need: str = Field(min_length=3, max_length=500)
    language: str = Field(default="fil", max_length=32)


class JobResponse(BaseModel):
    id: str
    state: str
    attempt_no: int
    topic: str
    audience_need: str
    language: str
    error_category: str | None = None
    error_summary: str | None = None


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or Settings()
    session_factory = create_session_factory(settings)

    app = FastAPI(
        title="AI Video Automation API",
        version="0.1.0",
        docs_url="/docs",
        redoc_url=None,
    )
    app.state.session_factory = session_factory

    async def get_session() -> AsyncSession:
        async with session_factory() as session:
            yield session

    @app.on_event("startup")
    async def startup() -> None:
        Path("data").mkdir(parents=True, exist_ok=True)
        engine = session_factory.kw["bind"]
        async with engine.begin() as connection:
            await connection.run_sync(Base.metadata.create_all)

    @app.get("/health/live")
    async def liveness() -> dict[str, str]:
        return {"status": "alive"}

    @app.get("/health/ready")
    async def readiness(session: AsyncSession = Depends(get_session)) -> dict[str, str]:
        try:
            await session.execute(text("SELECT 1"))
        except Exception as exc:
            raise HTTPException(status_code=503, detail="Database unavailable") from exc
        return {"status": "ready", "database": "ready", "queue": "not_configured"}

    @app.post("/jobs", response_model=JobResponse, status_code=201)
    async def submit_job(
        request: JobSubmission,
        session: AsyncSession = Depends(get_session),
        idempotency_key_header: str | None = Header(default=None, alias="Idempotency-Key"),
    ) -> JobResponse:
        if not request.topic.strip() or not request.audience_need.strip():
            raise HTTPException(status_code=422, detail="Topic and audience need are required")
        key = idempotency_key_header or idempotency_key(
            f"{request.topic}|{request.audience_need}|{request.language}"
        )
        repository = JobRepository(session)
        job = await repository.create(
            topic=request.topic.strip(),
            audience_need=request.audience_need.strip(),
            language=request.language.strip(),
            idempotency_key=key,
        )
        await repository.add_audit(
            job=job,
            action="submit",
            from_state=None,
            to_state=JobState.SUBMITTED.value,
        )
        await session.commit()
        return JobResponse(
            id=job.id,
            state=job.state,
            attempt_no=job.attempt_no,
            topic=job.topic,
            audience_need=job.audience_need,
            language=job.language,
            error_category=job.error_category,
            error_summary=job.error_summary,
        )

    @app.get("/jobs/{job_id}", response_model=JobResponse)
    async def get_job(
        job_id: str,
        session: AsyncSession = Depends(get_session),
    ) -> JobResponse:
        repository = JobRepository(session)
        job = await repository.get(job_id)
        if job is None:
            raise HTTPException(status_code=404, detail="Job not found")
        return JobResponse(
            id=job.id,
            state=job.state,
            attempt_no=job.attempt_no,
            topic=job.topic,
            audience_need=job.audience_need,
            language=job.language,
            error_category=job.error_category,
            error_summary=job.error_summary,
        )

    @app.post("/jobs/{job_id}/cancel", response_model=JobResponse)
    async def cancel_job(
        job_id: str,
        reason: str = Query(min_length=3, max_length=1000),
        session: AsyncSession = Depends(get_session),
    ) -> JobResponse:
        repository = JobRepository(session)
        job = await repository.get(job_id)
        if job is None:
            raise HTTPException(status_code=404, detail="Job not found")
        if job.state in {JobState.CANCELLED.value, JobState.ANALYZED.value}:
            return JobResponse(
                id=job.id,
                state=job.state,
                attempt_no=job.attempt_no,
                topic=job.topic,
                audience_need=job.audience_need,
                language=job.language,
            )
        try:
            target = transition_job(JobState(job.state), JobState.CANCELLED, reason=reason)
        except (ValueError, InvalidJobTransitionError) as exc:
            raise HTTPException(status_code=409, detail=str(exc)) from exc
        from_state = job.state
        job.state = target.value
        job.cancel_reason = reason
        await repository.add_audit(
            job=job,
            action="cancel",
            actor="operator",
            from_state=from_state,
            to_state=job.state,
            reason=reason,
        )
        await session.commit()
        return JobResponse(
            id=job.id,
            state=job.state,
            attempt_no=job.attempt_no,
            topic=job.topic,
            audience_need=job.audience_need,
            language=job.language,
        )

    return app


app = create_app()
