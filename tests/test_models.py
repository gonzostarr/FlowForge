from typing import Any

import pytest
from pydantic import ValidationError

from flowforge.core.models import PlacedMachine, Recipe

PLACED: dict[str, Any] = {"instance_id": 1, "machine_id": "producer_mk1"}

FRAME: dict[str, Any] = {
    "id": "frame",
    "machine_id": "producer_mk1",
    "name": "Frame",
    "inputs": [
        {"item_id": "iron_plate", "rate_per_min": 9},
        {"item_id": "iron_rod", "rate_per_min": 12},
    ],
    "output_item_id": "frame",
    "output_rate_per_min": 3,
}


# Good values must be accepted
def test_idle_machine_is_allowed() -> None:
    assert PlacedMachine(**PLACED).dial_percent == 100


def test_good_recipe_is_allowed() -> None:
    assert len(Recipe(**FRAME).inputs) == 2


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
        ({"output_item_id": "iron_rod"}, "both input and output"),
        ({"inputs": [{"item_id": "iron_plate", "rate_per_min": 9}] * 2}, "duplicate"),
        ({"inputs": []}, "at least 1 item"),
    ],
)
def test_bad_recipe(change: dict[str, Any], message: str) -> None:
    with pytest.raises(ValidationError, match=message):
        Recipe(**{**FRAME, **change})