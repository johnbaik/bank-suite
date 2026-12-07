from dataclasses import dataclass


# A row of the banks table. @dataclass generates the constructor.
@dataclass
class Bank:
    id: int
    name: str
    location: str
