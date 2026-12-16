from sqlalchemy.ext.asyncio import(
    create_async_engine,
    async_sessionmaker,
    AsyncSession,
    AsyncEngine,
)

def create_engine(dsn: str):
    return create_async_engine(
        dsn,
        echo=True,
    )

def create_sesseion(async_engine: AsyncEngine | None = None):
    if async_engine is None:
        async_engine = create_engine()

    return async_sessionmaker(
        async_engine,
        expire_on_commit=False,
        autoflush=False,
        class_=AsyncSession,
    )

async def use_sesseion():
    async with async_sesseion_factory() as session:
        yield session

DSN = "sqlite+aiosqlite:///./local.db"

engine = create_engine(DSN)

async_sesseion_factory = create_sesseion(engine)