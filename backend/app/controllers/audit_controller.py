from fastapi import APIRouter, Depends, status
from pymongo.database import Database
from typing import List

from app.core.dependencies import get_mongo
from app.repositories.audit_repository import AuditRepository
from app.services.audit_service import AuditService
from app.schemas.audit import AuditLogResponse

router = APIRouter(prefix="/audit", tags=["audit"])


def get_audit_service(mongo: Database = Depends(get_mongo)) -> AuditService:
    repository = AuditRepository(mongo)
    return AuditService(repository)


@router.get("/", response_model=List[AuditLogResponse], status_code=status.HTTP_200_OK)
def list_audit_logs(service: AuditService = Depends(get_audit_service)):
    return service.get_all_logs()


@router.get("/ticket/{ticket_id}", response_model=List[AuditLogResponse], status_code=status.HTTP_200_OK)
def list_audit_logs_by_ticket(ticket_id: int, service: AuditService = Depends(get_audit_service)):
    return service.get_logs_by_ticket(ticket_id)


@router.get("/user/{user}", response_model=List[AuditLogResponse], status_code=status.HTTP_200_OK)
def list_audit_logs_by_user(user: str, service: AuditService = Depends(get_audit_service)):
    return service.get_logs_by_user(user)


@router.get("/action/{action}", response_model=List[AuditLogResponse], status_code=status.HTTP_200_OK)
def list_audit_logs_by_action(action: str, service: AuditService = Depends(get_audit_service)):
    return service.get_logs_by_action(action)
