from typing import Self

from pydantic import BaseModel, ConfigDict, Field, model_validator


class FlowForgeModel(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class Machine(FlowForgeModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    tier: int = Field(ge=1)
    base_power_mw: float = Field(gt=0)
    footprint_tiles: int = Field(gt=0)
    build_cost_credits: int = Field(ge=0)


class PlacedMachine(FlowForgeModel):
    instance_id: int = Field(ge=1)
    machine_id: str = Field(min_length=1)
    assigned_resource_id: str | None = Field(default=None, min_length=1)
    active_recipe_id: str | None = Field(default=None, min_length=1)
    dial_percent: int = Field(default=100, ge=50, le=150)

    @model_validator(mode="after")
    def reject_resource_and_recipe_together(self) -> Self:
        if self.assigned_resource_id is not None and self.active_recipe_id is not None:
            raise ValueError(
                f"instance {self.instance_id}: assign a resource or a recipe, not both"
            )
        return self


class Extractor(Machine):
    base_output_per_min: float = Field(gt=0)
    supported_resource_category: str = Field(min_length=1)


class Resource(FlowForgeModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    category: str = Field(min_length=1)


class Crafter(Machine):
    """A machine that follows a recipe; its inputs and outputs live in Recipe."""


class RecipeInput(FlowForgeModel):
    item_id: str = Field(min_length=1)
    rate_per_min: float = Field(gt=0)


class Recipe(FlowForgeModel):
    id: str = Field(min_length=1)
    machine_id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    inputs: list[RecipeInput] = Field(min_length=1)
    output_item_id: str = Field(min_length=1)
    output_rate_per_min: float = Field(gt=0)

    @model_validator(mode="after")
    def reject_output_used_as_input(self) -> Self:
        for recipe_input in self.inputs:
            if recipe_input.item_id == self.output_item_id:
                raise ValueError(
                    f"recipe '{self.id}': '{self.output_item_id}' "
                    "cannot be both input and output"
                )
        return self

    @model_validator(mode="after")
    def reject_duplicate_inputs(self) -> Self:
        item_ids = [recipe_input.item_id for recipe_input in self.inputs]
        if len(set(item_ids)) != len(item_ids):
            raise ValueError(f"recipe '{self.id}': duplicate input in {item_ids}")
        return self
