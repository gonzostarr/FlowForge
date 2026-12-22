from pydantic import BaseModel


class Machine(BaseModel):
    id: str
    name: str
    tier: int
    base_power: float
    space: int
    credit_cost: int

class Extractor(Machine):
    base_output: float
    resource_type: str

