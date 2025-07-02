import datetime

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.models import User, Task, Note


class CrudBase:
    pk_field = 'pk'

    def __init__(self, model):
        self._model = model

    async def get_all(self, session: AsyncSession, limit=None, offset=None):
        expression = select(self._model).limit(limit).offset(offset)
        result = await session.execute(expression)
        return result.scalars().all()

    async def filter_by(self, session: AsyncSession, limit=None, offset=None, **kwargs):
        filters = self._prepare_filter(**kwargs)
        expression = select(self._model).limit(limit).offset(offset).where(*filters)
        result = await session.execute(expression)
        return result.scalars().all()

    def _prepare_filter(self, **kw):
        filters = []
        for attribute, value in kw.items():
            if not hasattr(self._model, attribute):
                raise AttributeError(f"Model {self._model} has not attribute {attribute}.")
            filters.append(getattr(self._model, attribute) == value)
        return filters

    async def _get_by_id(self, session: AsyncSession, pk: int, safe=False):
        obj = await self.get(session, **{self.pk_field: pk})
        if not obj:
            if safe:
                return None
            # TODO make classes of exceptions for cases of CRUD.
            raise ValueError(f'{self._model} obj not found')
        return obj

    async def get(self, session: AsyncSession, **kwargs):
        filters = self._prepare_filter(**kwargs)
        expression = select(self._model).where(*filters)
        result = await session.execute(expression)
        return result.scalars().first()

    # FIXME
    # async def pag_get(self, session: AsyncSession, cursor: int = 0, limit: int = 5):
    #     stmt = select(self._model).where(self._model.pk > cursor).order_by(self._model.pk).limit(limit)
    #     elements = await session.execute(stmt)
    #
    #     result = elements.scalars().all()
    #     return result

    async def create(self, session: AsyncSession, **kwargs):
        self._prepare_filter(**kwargs)
        obj = self._model(**kwargs)
        session.add(obj)
        await session.commit()
        return obj

    async def update(self, session: AsyncSession, pk, **kwargs):
        obj = await self._get_by_id(session, pk)
        for k, v in kwargs.items():
            setattr(obj, k, v)
        await session.commit()
        return obj

    async def delete(self, session: AsyncSession, pk: int):
        obj = await self._get_by_id(session, pk, safe=True)
        if not obj:
            return
        await session.delete(obj)
        await session.commit()
        return obj

    async def get_or_create(self, session: AsyncSession, defaults: dict = None, **kwargs):
        obj = await self.get(session, **kwargs)
        if not obj:
            params = dict(kwargs)
            if defaults:
                params.update(defaults)
            obj = await self.create(session, **params)
            return obj, True
        return obj, False


class UserCrud(CrudBase):
    pk_field = 'user_id'


class TaskCrud(CrudBase):
    async def select_reminding_tasks(self, session: AsyncSession):
        current_time = datetime.datetime.now(datetime.UTC)

        expression = select(self._model).where(*[
            self._model.is_done == False,
            self._model.due_date <= current_time
        ])
        result = await session.execute(expression)
        return result.scalars().all()

    async def mark_tasks_as_done(self, session: AsyncSession, tasks):
        for task in tasks:
            # TODO need bulk_update!
            await self.update(session, pk=task.pk, is_done=True)


class NoteCrud(CrudBase):
    pass


users_crud = UserCrud(User)
tasks_crud = TaskCrud(Task)
notes_crud = NoteCrud(Note)
