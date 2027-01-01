"""Data models for FlowForge: machines, resources, recipes and placed machines."""

from enum import StrEnum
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
    """Lowercase an ID and replace runs of spaces with single underscores."""
    return "_".join(value.split()).lower()


SlugId = Annotated[str, Field(min_length=1), AfterValidator(normalize_id)]
NonBlankText = Annotated[str, Field(min_length=1)]


class FlowForgeModel(BaseModel):
    """Shared base: rejects unknown fields and trims surrounding spaces."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class ResourceCategory(StrEnum):
    """The kinds of resource an extractor can pull."""

    ORE = "ore"
    WATER = "water"
    OIL = "oil"


# ============================================================================
# MACHINES (catalog cards)
# ============================================================================


class Machine(FlowForgeModel):
    """Fixed specifications shared by every machine card."""

    id: SlugId
    name: NonBlankText
    tier: PositiveInt
    base_power_mw: PositiveFloat
    footprint_tiles: PositiveInt
    build_cost_credits: PositiveInt


class Extractor(Machine):
    """A machine that pulls a resource; output is per minute at 100% dial."""

    base_output_per_min: PositiveFloat
    supported_resource_category: ResourceCategory


class Crafter(Machine):
    """A machine that follows a recipe; its inputs and outputs live in Recipe."""


# ============================================================================
# RESOURCES AND RECIPES (catalog cards)
# ============================================================================


class Resource(FlowForgeModel):
    """A raw material that an extractor can pull."""

    id: SlugId
    name: NonBlankText
    category: ResourceCategory


class ItemRate(FlowForgeModel):
    """An item and its amount per minute at 100% dial."""

    item_id: SlugId
    rate_per_min: PositiveFloat


def reject_duplicate_items(items: list[ItemRate]) -> list[ItemRate]:
    """Raise if the same item appears more than once in a list."""
    item_ids: list[str] = [item.item_id for item in items]
    if len(set(item_ids)) != len(item_ids):
        raise ValueError(f"duplicate item in list: {item_ids}")
    return items


ItemRateList = Annotated[
    list[ItemRate], Field(min_length=1), AfterValidator(reject_duplicate_items)
]


class Recipe(FlowForgeModel):
    """What a crafter consumes and produces."""

    id: SlugId
    machine_id: SlugId
    name: NonBlankText
    inputs: ItemRateList
    outputs: ItemRateList

    @model_validator(mode="after")
    def reject_output_used_as_input(self) -> Self:
        """Raise if an item is both an input and an output."""
        input_ids = {item.item_id for item in self.inputs}
        output_ids = {item.item_id for item in self.outputs}
        shared_item_ids = input_ids & output_ids
        if shared_item_ids:
            raise ValueError(
                f"recipe '{self.id}': {shared_item_ids} cannot be both input and output"
            )
        return self


# ============================================================================
# USER FACTORY (the user's choices)
# ============================================================================


class PlacedMachine(FlowForgeModel):
    """One machine in a user's factory, with the user's choices."""

    model_config = ConfigDict(frozen=True)

    instance_id: PositiveInt
    machine_id: SlugId
    assigned_resource_id: SlugId | None = None
    active_recipe_id: SlugId | None = None
    dial_percent: int = Field(default=100, ge=50, le=150)

    @model_validator(mode="after")
    def reject_resource_and_recipe_together(self) -> Self:
        """Allow a resource or a recipe, or neither (idle), but not both."""
        if self.assigned_resource_id is not None and self.active_recipe_id is not None:
            raise ValueError(
                f"instance {self.instance_id}: assign a resource or a recipe, not both"
            )
        return self
