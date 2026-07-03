from app.controllers.customer_controller import router as customer_router
from app.controllers.ticket_controller import router as ticket_router
from app.controllers.audit_controller import router as audit_router

__all__ = ["customer_router", "ticket_router", "audit_router"]
