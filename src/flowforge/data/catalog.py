from flowforge.core.models import Extractor, Resource, ResourceCategory

IRON_ORE = Resource(
    id="iron_ore",
    name="Iron Ore",
    category=ResourceCategory.ORE
)

BOREHAWK_MK1 = Extractor(
    id="mining_rig_mk1",
    name="Borehawk Mark 1",
    tier=1,
    base_power_mw=10,
    footprint_tiles=4,
    build_cost_credits=100,
    base_output_per_min=60,
    supported_resource_category=ResourceCategory.ORE
)