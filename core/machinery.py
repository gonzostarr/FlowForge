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
    resource_id: str | None = Field(default=None, min_length=1)
    recipe_id: str | None = Field(default=None, min_length=1)
    dial: int = Field(default=100, ge=50, le=150)

class Extractor(Machine):
    base_output: float = Field(gt=0)
    supported_resource_type: str = Field(min_length=1)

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

# Temporary test: delete after checking
smelter_mk1 = Crafter(
    id="smelter_mk1",
    name="Smelter Mark I",
    tier=1,
    base_power=6,
    space=6,
    credit_cost=150,
)

iron_recipe = Recipe(
    id="iron_ingot",
    name="Iron Ingot",
    input_item="iron_ore",
    input_per_min=30,
    output_item="iron_ingot",
    output_per_min=15,
)

placed_smelter = PlacedMachine(
    placed_id=1,
    machine_id=smelter_mk1.id,
    recipe_id=iron_recipe.id,
)

print(smelter_mk1)
print(iron_recipe)
print(placed_smelter)