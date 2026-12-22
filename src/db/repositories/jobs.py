from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from db.models import AuditEvent, Job


class DuplicateJobError(RuntimeError):
    pass


class JobRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(
        self,
        *,
        topic: str,
        audience_need: str,
        language: str = "fil",
        idempotency_key: str | None = None,
    ) -> Job:
        if idempotency_key:
            existing = await self.get_by_idempotency_key(idempotency_key)
            if existing:
                return existing

        job = Job(
            topic=topic,
            audience_need=audience_need,
            language=language,
            idempotency_key=idempotency_key,
        )
        self.session.add(job)
        try:
            await self.session.flush()
        except IntegrityError as exc:
            await self.session.rollback()
            raise DuplicateJobError("Duplicate idempotency key") from exc
        return job

    async def get(self, job_id: str) -> Job | None:
        return await self.session.get(Job, job_id)

    async def get_by_idempotency_key(self, key: str) -> Job | None:
        result = await self.session.execute(select(Job).where(Job.idempotency_key == key).limit(1))
        return result.scalar_one_or_none()

    async def add_audit(
        self,
        *,
        job: Job,
        action: str,
        actor: str | None = None,
        from_state: str | None = None,
        to_state: str | None = None,
        reason: str | None = None,
    ) -> AuditEvent:
        event = AuditEvent(
            job_id=job.id,
            actor=actor,
            action=action,
            from_state=from_state,
            to_state=to_state,
            reason=reason,
        )
        self.session.add(event)
        await self.session.flush()
        return event
