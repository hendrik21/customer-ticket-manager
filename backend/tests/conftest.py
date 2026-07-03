import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

from app.database.database import Base, get_db
from app.main import app
from app.repositories.customer_repository import CustomerRepository
from app.repositories.ticket_repository import TicketRepository
from app.services.customer_service import CustomerService
from app.services.ticket_service import TicketService


@pytest.fixture(scope="function")
def db_engine():
    engine = create_engine("sqlite:///:memory:", echo=False)
    Base.metadata.create_all(bind=engine)
    yield engine
    Base.metadata.drop_all(bind=engine)
    engine.dispose()


@pytest.fixture(scope="function")
def db_session(db_engine):
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=db_engine)
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture(scope="function")
def customer_repository(db_session):
    return CustomerRepository(db_session)


@pytest.fixture(scope="function")
def ticket_repository(db_session):
    return TicketRepository(db_session)


@pytest.fixture(scope="function")
def customer_service(customer_repository):
    return CustomerService(customer_repository)


@pytest.fixture(scope="function")
def ticket_service(ticket_repository, customer_repository):
    return TicketService(ticket_repository, customer_repository)


@pytest.fixture(scope="function")
def client(db_session):
    def override_get_db():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
