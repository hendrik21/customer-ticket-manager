from pymongo.database import Database
from typing import List
from datetime import datetime, timezone
from bson import ObjectId
from app.schemas.audit import AuditLogCreate, AuditLogResponse
from app.repositories.interfaces.audit_repository_interface import AuditRepositoryInterface


class AuditRepository(AuditRepositoryInterface):
    def __init__(self, db: Database):
        self._db = db
        self._collection = self._db["audit_logs"]

    def create(self, audit_log: AuditLogCreate) -> AuditLogResponse:
        doc = audit_log.model_dump()
        result = self._collection.insert_one(doc)
        doc["id"] = str(result.inserted_id)
        return AuditLogResponse(**doc)

    def get_all(self) -> List[AuditLogResponse]:
        docs = self._collection.find().sort("timestamp", -1)
        return [self._doc_to_response(doc) for doc in docs]

    def get_by_ticket_id(self, ticket_id: int) -> List[AuditLogResponse]:
        docs = self._collection.find({"ticket_id": ticket_id}).sort("timestamp", -1)
        return [self._doc_to_response(doc) for doc in docs]

    def get_by_user(self, user: str) -> List[AuditLogResponse]:
        docs = self._collection.find({"user": user}).sort("timestamp", -1)
        return [self._doc_to_response(doc) for doc in docs]

    def get_by_action(self, action: str) -> List[AuditLogResponse]:
        docs = self._collection.find({"action": action}).sort("timestamp", -1)
        return [self._doc_to_response(doc) for doc in docs]

    def _doc_to_response(self, doc: dict) -> AuditLogResponse:
        doc["id"] = str(doc["_id"])
        return AuditLogResponse(**doc)
