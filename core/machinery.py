from pydantic import BaseModel, Field


class Machine(BaseModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    tier: int = Field(ge=1)
    base_power: float = Field(gt=0)
    space: int = Field(gt=0)
    credit_cost: int = Field(ge=0)

class PlacedMachine(BaseModel):
    placed_id: int = Field(ge=1)
    machine_id: str = Field(min_length=1)
    resource_id: str = Field(min_length=1)
    recipe_id: str = Field(min_length=1)
    dial: int = Field(default=100, ge=50, le=150)

class Extractor(Machine):
    base_output: float = Field(gt=0)

class Resource(BaseModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    resource_type: str = Field(min_length=1)

class Crafter(Machine):
    """A machine that follows a recipe; its inputs and outputs live in Recipe."""

class Recipe(BaseModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    input_item: str = Field(min_length=1)
    input_per_min: float = Field(gt=0)
    output_item: str = Field(min_length=1)
    output_per_min: float = Field(gt=0)

