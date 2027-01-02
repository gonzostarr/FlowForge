# 🏭 FlowForge Machine Designs: 1.0 Prototype

> **Every number is a playtest starting point, not a final value.**
> MW means megawatts.

```text
                                   ┌─▶ [ Pressform: plates ] ─┐
[ Borehawk ] ─▶ [ Emberforge ] ────┤                          ├─▶ [ Linkwright ] ─▶ frames
    ore             ingots         └─▶ [ Pressform: rods ]  ──┘
```

## ⚙️ Shared rules

- **Dial:** whole number, 50% to 150%. `d` = `dial_percent` ÷ 100.
- **Item rates:** `base_output_per_min` or `rate_per_min`, each × `d`.
- **Power:** `base_power_mw` × (0.6 × d + 0.4 × d²).
- **Tier:** the machine's mark. Tier 1 is Mk1 (Mark 1), tier 2 is Mk2.
- **Surplus:** reported as unused. **Shortage:** the machine makes less.
- **Starved machines** still draw the power their dial asks for.
- **Over the power cap:** every machine runs at (cap ÷ demand) speed.

## 🧱 Machines (at 100%)

| `name` | Role | Class | `id` (identifier) | `tier` | `base_power_mw` | `footprint_tiles` | `build_cost_credits` |
| --- | --- | --- | --- | :---: | :---: | :---: | :---: |
| Borehawk Mk1 | Mining Rig | Extractor | `mining_rig_mk1` | 1 | 10 | 4 | 100 |
| Emberforge Mk1 | Smelter | Crafter | `smelter_mk1` | 1 | 6 | 6 | 150 |
| Pressform Mk1 | Processor | Crafter | `processor_mk1` | 1 | 8 | 6 | 200 |
| Linkwright Mk1 | Producer | Crafter | `producer_mk1` | 1 | 14 | 10 | 400 |

## 📜 Production (per minute at 100%)

| Made in | Input | Output |
| --- | --- | --- |
| Borehawk | a deposit | 60 iron ore |
| Emberforge | 24 iron ore | 12 iron ingots |
| Pressform | 18 iron ingots | 9 iron plates |
| Pressform | 12 iron ingots | 12 iron rods |
| Linkwright | 9 iron plates + 12 iron rods | 3 frames |

## 🎯 Starter limits

| Power cap | Space | Credits |
| :---: | :---: | :---: |
| 60 MW | 48 | 1,500 |

## 🧩 The first puzzle

One **Borehawk** feeds one frame line, but that line needs **2.5 Emberforges**.
The rest of the line: 1 **Borehawk**, 2 **Pressforms**, 1 **Linkwright**, all at **100%**.

| Emberforge choice | Whole line power | Space | Credits | Catch |
| --- | :---: | :---: | :---: | --- |
| 2 at 125% | 56.5 MW | 38 | 1,200 | Little power to spare |
| 3 at 84% | 54.2 MW | 44 | 1,350 | Uses more space and credits |
| 2 at 100% | 52 MW | 38 | 1,200 | Only 2.4 frames instead of 3 |

## 🎛️ What to play with

| If it feels... | Try changing |
| --- | --- |
| Too easy | Lower the power cap |
| Too cramped | Raise the space limit |
| Slowing down is always best | Raise credit costs |
| Overclocking is never worth it | Lower the 0.4 penalty (and raise 0.6 to match) |

## 🔮 Room to grow

- IDs stay plain, so display names can change freely.
- Higher tiers are new cards, such as `smelter_mk2`.
- New materials are new recipe cards (plus a resource card if it's dug or pumped).

## 🏷️ Field names

| Class | Fields |
| --- | --- |
| `Machine` | `id`, `name`, `tier`, `base_power_mw`, `footprint_tiles`, `build_cost_credits` |
| `Extractor` (adds) | `base_output_per_min`, `supported_resource_category` |
| `Crafter` (adds) | nothing |
| `Resource` | `id`, `name`, `category` |
| `ItemRate` | `item_id`, `rate_per_min` |
| `Recipe` | `id`, `machine_id`, `name`, `inputs`, `outputs` |
| `PlacedMachine` | `instance_id`, `machine_id`, `assigned_resource_id`, `active_recipe_id`, `dial_percent` |

**Naming pattern:** units go at the end (`_mw`, `_per_min`, `_credits`, `_percent`), and `_id` marks a pointer or identifier.

`inputs` and `outputs` are lists of `ItemRate`, so the Linkwright can take plates and rods together.
