from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config.settings import get_settings
from app.controllers import customer_router, ticket_router
from app.database.database import engine, Base

settings = get_settings()

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="API para la gestión de clientes y tickets de soporte",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(customer_router, prefix=settings.API_PREFIX)
app.include_router(ticket_router, prefix=settings.API_PREFIX)


@app.get("/", tags=["root"])
def root():
    return {"message": "Bienvenido a la API de Soporte", "version": settings.VERSION}


@app.get("/health", tags=["health"])
def health_check():
    return {"status": "ok"}
