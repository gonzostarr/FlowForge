from flowforge.core.models import (
    Crafter,
    Extractor,
    ItemRate,
    Recipe,
    Resource,
    ResourceCategory,
)

BOREHAWK_MK1 = Extractor(
    id="mining_rig_mk1",
    name="Borehawk Mark I",
    tier=1,
    base_power_mw=10,
    footprint_tiles=4,
    build_cost_credits=100,
    base_output_per_min=60,
    supported_resource_category=ResourceCategory.ORE
)

EMBERFORGE_MK1 = Crafter(
    id="smelter_mk1",
    name="Emberforge Mark I",
    tier=1,
    base_power_mw=6,
    footprint_tiles=6,
    build_cost_credits=150
)

PRESSFORM_MK1 = Crafter(
    id="processor_mk1",
    name="Pressform Mark I",
    tier=1,
    base_power_mw=8,
    footprint_tiles=6,
    build_cost_credits=200
)

LINKWRIGHT_MK1 = Crafter(
    id="producer_mk1",
    name="Linkwright Mark I",
    tier=1,
    base_power_mw=14,
    footprint_tiles=10,
    build_cost_credits=400
)

IRON_ORE = Resource(
    id="iron_ore",
    name="Iron Ore",
    category=ResourceCategory.ORE
)

IRON_INGOT = Recipe(
    id="iron_ingot",
    machine_id=EMBERFORGE_MK1.id,
    name="Iron Ingot",
    inputs=[
        ItemRate(item_id="iron_ore", rate_per_min=24)
    ],
    outputs=[ItemRate(item_id="iron_ingot", rate_per_min=12)]
)

IRON_PLATE = Recipe(
    id="iron_plate",
    machine_id=PRESSFORM_MK1.id,
    name="Iron Plate",
    inputs=[
        ItemRate(item_id="iron_ingot", rate_per_min=18)
    ],
    outputs=[
        ItemRate(item_id="iron_plate", rate_per_min=9)
    ]
)

IRON_ROD = Recipe(
    id="iron_rod",
    machine_id=PRESSFORM_MK1.id,
    name="Iron Rod",
    inputs=[
        ItemRate(item_id="iron_ingot", rate_per_min=12)
    ],
    outputs=[
        ItemRate(item_id="iron_rod", rate_per_min=12)
    ]
)

FRAME = Recipe(
    id="frame",
    name="Frame",
    machine_id=LINKWRIGHT_MK1.id,
    inputs=[
        ItemRate(item_id="iron_plate", rate_per_min=9),
        ItemRate(item_id="iron_rod", rate_per_min=12)
    ],
    outputs=[
        ItemRate(item_id="frame", rate_per_min=3)
    ]
)

MACHINES = {machine.id: machine for machine in (BOREHAWK_MK1, EMBERFORGE_MK1, PRESSFORM_MK1, LINKWRIGHT_MK1)}
print(MACHINES["smelter_mk1"].name)