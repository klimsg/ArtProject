from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from typing import Optional


engine = create_async_engine(
"sqlite+aiosqlite:///tasks.db",
echo=True,  # Включаем логирование SQL запросов для отладки
future=True
)

new_session = async_sessionmaker(
    engine,
    expire_on_commit=False,
    class_=AsyncSession  # Явно указываем класс
)

class Model(DeclarativeBase):
    pass

class TaskOrm(Model):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    description: Mapped[Optional[str]]



async def create_tables():
    """Создание таблиц"""
    async with engine.begin() as conn:
        await conn.run_sync(Model.metadata.create_all)
    print("Таблицы созданы успешно")

async def delete_tables():
    """Удаление таблиц"""
    async with engine.begin() as conn:
        await conn.run_sync(Model.metadata.drop_all)
    print("Таблицы удалены")
