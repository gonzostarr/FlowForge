 <div align="center">

# 🏭 FlowForge

### Design. Simulate. Optimize.

*An industrial factory simulation and optimization platform built from the ground up in Python.*

![status](https://img.shields.io/badge/status-early%20development-orange)
![python](https://img.shields.io/badge/python-3.15-blue)
![fastapi](https://img.shields.io/badge/API-FastAPI-009688)
![pydantic](https://img.shields.io/badge/validation-Pydantic-e92063)
![uv](https://img.shields.io/badge/managed%20with-uv-purple)

</div>

```text
[ ORE ] --> [ SMELTER ] --> [ PRESS ] --> [ ASSEMBLER ] --> [ PRODUCT ]
```

> [!NOTE]
> **Early development.** Currently focused on the Python domain foundation and machinery catalog. The simulation engine and application interface are not yet implemented.

## 💡 Overview

FlowForge lets users design production systems using original machinery, materials, and recipes, then analyze and optimize their factories under constraints such as power, space, resources, and credits.

Its goal is to identify production bottlenecks, explain factory performance, and reveal the trade-offs behind different designs.

## 🎛️ Core systems

| System | Function |
| --- | --- |
| 🔧 **Custom Machinery** | Define machines with unique specifications, costs, and production capabilities. |
| 🧪 **Production Systems** | Connect materials and recipes into manufacturing chains with multiple inputs and outputs. |
| ⛏️ **Resource Management** | Manage extraction, external suppliers, and material availability. |
| 🔍 **Analysis** | Evaluate throughput, efficiency, power consumption, and bottlenecks. |
| 🛠️ **Optimization** | Find improved factory configurations through automatic or user-directed strategies. |
| 🎬 **Simulation** | Calculate factory production over time and report results. |

## 🧠 Design philosophy

**Every gain costs something.** Overclocking increases production but demands more power. Higher machine tiers may save space but cost more credits. Alternate recipes can reduce material consumption while introducing other limitations.

There is no universally optimal factory. The best design depends on the constraints and priorities of the user.

## 🧱 Current implementation

The initial domain foundation is being developed using Python and Pydantic.

- **Machine models:** `Machine`, `Extractor`, and `Crafter`.
- **Resources:** `Resource` with predefined `ResourceCategory` values.
- **Recipes:** Multiple inputs and outputs using reusable `ItemRate` models.
- **Placed machines:** Individual machine instances with resource or recipe assignments and configurable dial percentages.
- **Validation:** Normalized identifiers, positive-value constraints, duplicate detection, and invalid configuration prevention.
- **Catalog:** Initial Iron Ore resource and Borehawk Mark 1 extractor definitions.

## 🧩 Architecture

FlowForge separates its core factory logic from the application interface.

**How the system connects:**

1. **User / Frontend / Game** — Provides factory designs and receives results.
2. **FastAPI** — Exposes the engine through an API (application programming interface).
3. **Factory Engine** — Handles production calculations, analysis, simulation, and optimization.
4. **Core Models and Catalog** — Define machinery, resources, recipes, and factory configurations.
5. **PostgreSQL (planned)** — Stores factory designs and application data.

The engine is designed as a standalone Python library, allowing future frontends, AI assistants, and games to use the same factory logic.

## 🛠️ Tech stack

| Tool | Purpose |
| --- | --- |
| **Python** | Core application and simulation logic |
| **Pydantic** | Domain models, validation, and serialization |
| **FastAPI** | Backend API (application programming interface) |
| **Uvicorn** | ASGI (Asynchronous Server Gateway Interface) server |
| **PostgreSQL** | Persistent storage (planned) |
| **pytest** | Automated testing |
| **Ruff** | Linting and formatting |
| **ty** | Static type checking |
| **uv** | Project and dependency management |

## 🗺️ Roadmap

- [ ] **Domain foundation:** Complete machinery, resources, recipes, and factory definitions.
- [ ] **Simulation engine:** Production calculations, resource consumption, and power management.
- [ ] **Analysis:** Bottleneck detection and factory performance reports.
- [ ] **Optimization:** Automatic and manual design improvements with trade-off comparisons.
- [ ] **Backend:** FastAPI integration and PostgreSQL storage.
- [ ] **Frontend:** User-friendly factory design and analysis interface.
- [ ] **Expansion:** Additional machinery, upgrades, special mechanics, optional AI assistance, and a 3D environment.

## 📁 Project structure

```text
flowforge/
├── src/flowforge/
│   ├── core/          # Domain models and factory definitions
│   ├── engine/        # Simulation, analysis, and optimization
│   ├── interfaces/    # FastAPI application
│   ├── storage/       # Database integration (planned)
│   └── data/          # Machinery, resource, and recipe catalogs
├── tests/             # Automated tests
├── examples/          # Sample factory designs
└── docs/              # Design notes
```

---

<div align="center">

**An industrial system built from the ground up.**

Built by [@gonzostarr](https://github.com/gonzostarr)

</div>
