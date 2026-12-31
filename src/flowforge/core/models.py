"""Data models for FlowForge: machines, resources, recipes and placed machines."""

from typing import Annotated, Self

from pydantic import (
    AfterValidator,
    BaseModel,
    ConfigDict,
    Field,
    PositiveFloat,
    PositiveInt,
    model_validator,
)

# ============================================================================
# SHARED RULES AND BASE MODEL
# ============================================================================


def normalize_id(value: str) -> str:
    id = "_".join(value.split()).lower()
    return id


SlugId = Annotated[str, Field(min_length=1), AfterValidator(normalize_id)]
NonBlankText = Annotated[str, Field(min_length=1)]


class FlowForgeModel(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


# ============================================================================
# MACHINES (catalog cards)
# ============================================================================


class Machine(FlowForgeModel):
    id: SlugId
    name: NonBlankText
    tier: PositiveInt
    base_power_mw: PositiveFloat
    footprint_tiles: PositiveInt
    build_cost_credits: PositiveInt


class Extractor(Machine):
    base_output_per_min: PositiveFloat
    supported_resource_category: SlugId


class Crafter(Machine):
    """A machine that follows a recipe; its inputs and outputs live in Recipe."""


# ============================================================================
# RESOURCES AND RECIPES (catalog cards)
# ============================================================================


class Resource(FlowForgeModel):
    id: SlugId
    name: NonBlankText
    category: SlugId


class ItemRate(FlowForgeModel):
    item_id: SlugId
    rate_per_min: PositiveFloat


def reject_duplicate_items(items: list[ItemRate]) -> list[ItemRate]:
    item_ids: list[str] = [item.item_id for item in items]
    if len(set(item_ids)) != len(item_ids):
        raise ValueError(f"duplicate item in list: {item_ids}")
    return items


ItemRateList = Annotated[
    list[ItemRate], Field(min_length=1), AfterValidator(reject_duplicate_items)
]


class Recipe(FlowForgeModel):
    id: SlugId
    machine_id: SlugId
    name: NonBlankText
    inputs: ItemRateList
    outputs: ItemRateList

    @model_validator(mode="after")
    def reject_output_used_as_input(self) -> Self:
        recipe_inputs = {i_item.item_id for i_item in self.inputs}
        recipe_outputs = {o_item.item_id for o_item in self.outputs}
        shared_item_ids = recipe_inputs & recipe_outputs
        if shared_item_ids:
            raise ValueError(
                f"recipe '{self.id}': {shared_item_ids} cannot be both input and output"
            )
        return self


# ============================================================================
# USER FACTORY (the user's choices)
# ============================================================================


class PlacedMachine(FlowForgeModel):
    instance_id: PositiveInt
    machine_id: SlugId
    assigned_resource_id: SlugId | None = None
    active_recipe_id: SlugId | None = None
    dial_percent: int = Field(default=100, ge=50, le=150)

    @model_validator(mode="after")
    def reject_resource_and_recipe_together(self) -> Self:
        if self.assigned_resource_id is not None and self.active_recipe_id is not None:
            raise ValueError(
                f"instance {self.instance_id}: assign a resource or a recipe, not both"
            )
        return self