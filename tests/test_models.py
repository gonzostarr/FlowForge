from typing import Any

import pytest
from pydantic import ValidationError

from flowforge.core.models import ItemRate, Machine, PlacedMachine, Recipe, Resource

PLACED: dict[str, Any] = {"instance_id": 1, "machine_id": "producer_mk1"}

FRAME: dict[str, Any] = {
    "id": "frame",
    "machine_id": "producer_mk1",
    "name": "Frame",
    "inputs": [
        {"item_id": "iron_plate", "rate_per_min": 9},
        {"item_id": "iron_rod", "rate_per_min": 12},
    ],
    "outputs": [{"item_id": "frame", "rate_per_min": 3}],
}


# Good values must be accepted
def test_idle_machine_is_allowed() -> None:
    assert PlacedMachine(**PLACED).dial_percent == 100


def test_good_recipe_is_allowed() -> None:
    recipe = Recipe(**FRAME)

    assert len(recipe.inputs) == 2
    assert len(recipe.outputs) == 1


# Each bad value must be rejected for the expected reason
@pytest.mark.parametrize(
    ("change", "message"),
    [
        ({"assigned_resource_id": "iron_ore", "active_recipe_id": "frame"}, "not both"),
        ({"dial_percnt": 62}, "Extra inputs"),
        ({"machine_id": "   "}, "at least 1 character"),
        ({"dial_percent": 200}, "less than or equal to 150"),
    ],
)
def test_bad_placed_machine(change: dict[str, Any], message: str) -> None:
    with pytest.raises(ValidationError, match=message):
        PlacedMachine(**{**PLACED, **change})


@pytest.mark.parametrize(
    ("change", "message"),
    [
        (
            {"outputs": [{"item_id": "iron_rod", "rate_per_min": 3}]},
            "both input and output",
        ),
        ({"inputs": [{"item_id": "iron_plate", "rate_per_min": 9}] * 2}, "duplicate"),
        ({"outputs": [{"item_id": "frame", "rate_per_min": 3}] * 2}, "duplicate"),
        ({"inputs": []}, "at least 1 item"),
        ({"outputs": []}, "at least 1 item"),
    ],
)
def test_bad_recipe(change: dict[str, Any], message: str) -> None:
    with pytest.raises(ValidationError, match=message):
        Recipe(**{**FRAME, **change})


@pytest.mark.parametrize(
    ("raw_id", "expected"),
    [
        ("Iron Ore", "iron_ore"),
        ("IRON ORE", "iron_ore"),
        ("Iron   Ore", "iron_ore"),
        (" Smelter Mk1 ", "smelter_mk1"),
        ("iron_ore", "iron_ore"),
    ],
)
def test_slug_id_normalization(raw_id: str, expected: str) -> None:
    machine = Machine(
        id=raw_id,
        name="Test Machine",
        tier=1,
        base_power_mw=10,
        footprint_tiles=4,
        build_cost_credits=100,
    )

    assert machine.id == expected


def test_placed_machine_ids_are_normalized() -> None:
    machine = PlacedMachine(instance_id=1, machine_id="SMELTER MK1")

    assert machine.machine_id == "smelter_mk1"


def test_resource_id_is_normalized() -> None:
    resource = Resource(id="IRON ORE", name="Iron Ore", category="ore")

    assert resource.id == "iron_ore"


def test_item_rate_id_is_normalized() -> None:
    item_rate = ItemRate(item_id="IRON ORE", rate_per_min=30)

    assert item_rate.item_id == "iron_ore"


def test_placed_machine_cannot_be_edited() -> None:
    machine = PlacedMachine(**PLACED)

    with pytest.raises(ValidationError, match="frozen"):
        machine.dial_percent = 999


@pytest.mark.parametrize("category", ["ore", "water", "oil"])
def test_known_category_is_allowed(category: str) -> None:
    resource = Resource(id="test", name="Test", category=category)

    assert resource.category == category


@pytest.mark.parametrize("category", ["oer", "Ore", "metal"])
def test_unknown_category_is_rejected(category: str) -> None:
    with pytest.raises(ValidationError, match="Input should be"):
        Resource(id="test", name="Test", category=category)
