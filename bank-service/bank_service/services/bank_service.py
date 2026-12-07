from bank_service.exceptions.not_found_error import NotFoundError
from bank_service.models.bank import Bank
from bank_service.repositories.bank_repository import BankRepository


# Business logic for banks. The repository is passed in, so tests can use a fake one.
class BankService:

    def __init__(self, repository: BankRepository):
        self._repository = repository

    def get_all(self) -> list[Bank]:
        return self._repository.get_all()

    # Raises NotFoundError if the bank does not exist
    def get_by_id(self, bank_id: int) -> Bank:
        bank = self._repository.get_by_id(bank_id)
        if bank is None:
            raise NotFoundError(f"Bank {bank_id} not found")
        return bank

    # Returns the new bank's id
    def create(self, name: str, location: str) -> int:
        return self._repository.create(name, location)

    # Raises NotFoundError if the bank does not exist
    def update(self, bank: Bank) -> Bank:
        if not self._repository.update(bank):
            raise NotFoundError(f"Bank {bank.id} not found")
        return bank

    # Raises NotFoundError if the bank does not exist
    def delete(self, bank_id: int) -> None:
        if not self._repository.delete(bank_id):
            raise NotFoundError(f"Bank {bank_id} not found")
