from dataclasses import dataclass


# What the API returns for a bank; Flask's jsonify turns it into JSON
@dataclass
class BankResponse:
    id: int
    name: str
    location: str
