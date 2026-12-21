<div align="center">

# 🏭 FlowForge

### Design. Simulate. Optimize

*An industrial factory simulation and optimization platform, built from the ground up in Python.*

![status](https://img.shields.io/badge/status-early%20development-orange)
![python](https://img.shields.io/badge/python-3.15-blue)
![fastapi](https://img.shields.io/badge/API-FastAPI-009688)
![pydantic](https://img.shields.io/badge/validation-Pydantic-e92063)
![uv](https://img.shields.io/badge/managed%20with-uv-purple)

</div>

```text
 [ ORE ] --> [ SMELTER ] --> [ PRESS ] --> [ ASSEMBLER ] --> [ PRODUCT ]
      every machine has a price. every upgrade has a trade-off.
```

> [!NOTE]
> **Early development.** The first focus is the backend: defining the original machinery, materials, and production systems, then the engine that analyzes them. There is nothing to install yet.

## 💡 What is FlowForge?

FlowForge lets you create production systems from original machinery, materials, and recipes, then analyze and optimize your factory under different constraints.

Every factory has a weak spot: one stage that holds everything else back. FlowForge finds it, explains it, and shows you a better way to build.

## 🎛️ Three modes

| Mode | What it does | What you get |
| --- | --- | --- |
| 🔍 **Analyze** | Examines your design and changes nothing | Bottlenecks, throughput, efficiency, and power usage |
| 🛠️ **Optimize** | Builds a better version of your design | A new design, what changed, and a before-and-after comparison |
| 🎬 **Simulate** | Plays your factory forward in time | A written, timestamped story of the run |

Optimize has two sub-modes:

- 🤖 **Automatic:** FlowForge picks the balance itself, such as high yield with reasonable power.
- 🎛️ **Manual:** you choose the direction, such as more yield with more power, or less power with less yield.

## ⚙️ Planned features

| | Feature | Description |
| --- | --- | --- |
| 🔧 | **Custom Machinery** | Original machines with unique specifications and capabilities |
| 🧪 | **Production Systems** | Materials, manufacturing recipes, and interconnected production chains |
| ⛏️ | **Resource Management** | Resource extraction, external suppliers, and inventory management |
| 📈 | **Factory Simulation** | Production rates, conveyor throughput, power consumption, and space limitations |
| 🧮 | **Optimization Engine** | Analyze factory configurations and identify more efficient production strategies |

## 🧠 The one rule: every gain costs something

| Upgrade | You gain | You pay |
| --- | --- | --- |
| Overclock a machine | More output from the same space | Much more power |
| Bigger machine tier | Saves floor space | Costs more credits |
| Solar power | No fuel to feed | Needs lots of space and credits |
| Alternate recipe | Saves one material | Takes longer, or needs another material |

Because nothing is free, there is no single best factory. The best design depends on what you are short of, and FlowForge's job is to show you the trade-offs.

## 👀 Concept preview

> Not built yet. This is the target. The numbers are made up, and MW means megawatts.

```text
ANALYSIS   Starter Battery Line

POWER    52 / 45 MW      OVER CAP
SPACE    28 / 40
BOTTLENECK: power (every machine throttled to 77% speed)
```

```text
SIMULATION   Starter Battery Line        target: 10 Battery/min

00:00  Power online: 40 MW supplied, 52 MW wanted.
00:00  Brownout: every machine runs at 77% speed.
10:00  Result: 7.7 Battery/min (77% of target). Limiting factor: power.
```

## 🧩 How it fits together

```mermaid
flowchart LR
    U[You, a future frontend, or a game] --> API[FastAPI]
    API --> E[Engine: Analyze, Optimize, Simulate]
    E --> C[(Catalog: machines, materials, recipes)]
    API -.-> DB[(PostgreSQL - planned)]
```

The engine is a plain Python library that knows nothing about the web. FastAPI is the front door, so a frontend, an AI helper, or a game can all talk to the same engine later.

## 🛠️ Tech stack

| Layer | Tool | Role |
| --- | --- | --- |
| Language | **Python** | Core application and simulation logic |
| Backend | **FastAPI** | The API (application programming interface) |
| Data checking | **Pydantic** | Validation and serialization |
| Server | **Uvicorn** | The ASGI (Asynchronous Server Gateway Interface) server that runs the app |
| Project tooling | **uv** | Python project and dependency management |
| Storage | **PostgreSQL** | Saved designs (planned) |

## 🧭 Principles

- **Plain math first.** The core engine runs on deterministic calculations, with no AI (artificial intelligence) needed.
- **Same input, same output.** Run a design twice and you get the same answer.
- **It explains itself.** Every optimization says what it gained and what it cost.
- **Every rule gets a check.** If a machine is secretly better than another at everything, the tests should catch it.

## 🗺️ Roadmap

- [ ] **Phase 1 (current):** the engine as a Python library: machinery, materials, recipes, Analyze, Optimize, Simulate
- [ ] **Phase 2:** FastAPI backend with PostgreSQL storage
- [ ] **Phase 3:** testing and hardening
- [ ] **Phase 4:** a user-friendly frontend
- [ ] **Phase 5:** expanded machinery and special mechanics, such as boosts and buffs
- [ ] **Phase 6:** an optional AI assistant that works with your own AI service or a local model
- [ ] **Phase 7:** a game-like 3D environment, built with Godot or three.js

<details>
<summary>📁 Planned project layout</summary>

> Planned, not final. Folders are added as they are needed.

```text
flowforge/
├── src/flowforge/
│   ├── core/          # machinery, materials, recipes, factory designs
│   ├── engine/        # the math: Analyze, Optimize, Simulate, checks
│   ├── interfaces/    # the FastAPI backend
│   ├── storage/       # PostgreSQL access (planned)
│   └── data/          # the starter catalog
├── tests/
├── examples/          # sample factories
└── docs/              # design notes
```

</details>

## 🚧 Project status

Currently in early development. The initial focus is on establishing the backend architecture and defining the original machinery, materials, and production systems.

---

<div align="center">

**An industrial system built from the ground up.**

Built by [@gonzostarr](https://github.com/gonzostarr)

</div>
