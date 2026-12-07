from dataclasses import dataclass


# What the client sends to create or update a bank (JSON body or HTML form)
@dataclass
class BankRequest:
    name: str
    location: str
