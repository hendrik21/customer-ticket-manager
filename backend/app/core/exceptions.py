class CustomerNotFoundError(Exception):
    def __init__(self, customer_id: int):
        self.customer_id = customer_id
        super().__init__(f"Customer with id {customer_id} not found")


class CustomerAlreadyExistsError(Exception):
    def __init__(self, email: str):
        self.email = email
        super().__init__(f"Customer with email {email} already exists")


class TicketNotFoundError(Exception):
    def __init__(self, ticket_id: int):
        self.ticket_id = ticket_id
        super().__init__(f"Ticket with id {ticket_id} not found")


class InvalidTicketStatusError(Exception):
    def __init__(self, status: str):
        self.status = status
        super().__init__(f"Invalid ticket status: {status}")
