from pydantic import BaseModel, Field


class Machine(BaseModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    tier: int = Field(ge=1)
    base_power_mw: float = Field(gt=0)
    footprint_tiles: int = Field(gt=0)
    build_cost_credits: int = Field(ge=0)

class PlacedMachine(BaseModel):
    instance_id: int = Field(ge=1)
    machine_id: str = Field(min_length=1)
    assigned_resource_id: str | None = Field(default=None, min_length=1)
    active_recipe_id: str | None = Field(default=None, min_length=1)
    dial_percent: int = Field(default=100, ge=50, le=150)

class Extractor(Machine):
    base_output_per_min: float = Field(gt=0)
    supported_resource_category: str = Field(min_length=1)

class Resource(BaseModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    category: str = Field(min_length=1)

class Crafter(Machine):
    """A machine that follows a recipe; its inputs and outputs live in Recipe."""

class RecipeInput(BaseModel):
    item_id: str = Field(min_length=1)
    rate_per_min: float = Field(gt=0)

class Recipe(BaseModel):
    id: str = Field(min_length=1)
    machine_id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    inputs: list[RecipeInput] = Field(min_length=1)
    output_item_id: str = Field(min_length=1)
    output_rate_per_min: float = Field(gt=0)