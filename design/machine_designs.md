# 🏭 FlowForge Machinery

```text
[ ⛏️ Extract ] ──▶ [ 🔥 Process ] ──▶ [ 📦 Produce ]
```

> **Dial:** every placed machine has one, a whole number from **50% to 150%**.
> In formulas, `d` is the dial as a decimal (75% = 0.75).
> Draft numbers. MW means megawatts.

---

## ⛏️ Extraction

### Mining Rig Mk1 (Mark 1)

*Digs raw ore from a deposit.*

| ⚙️ Tier | ⚡ Power (MW) | 📐 Space | 💰 Credits |
| :---: | :---: | :---: | :---: |
| 1 | 10 × (0.6 × d + 0.4 × d²) | 4 | 100 |

| 📥 Input per minute | 📤 Output per minute |
| :---: | :---: |
| None (digs a deposit) | 60 × d ore |

| Dial | 50% | 100% | 150% |
| --- | :---: | :---: | :---: |
| Input | None | None | None |
| Output | 30 ore | 60 ore | 90 ore |
| Power | 4 MW | 10 MW | 18 MW |

**Example at 80% (d = 0.8):** 48 ore out, 7.36 MW.

⚖️ **Tradeoff:** more ore from the same space, but each ore costs more power.

---

## 🔥 Processing

### Smelter Mk1 (Mark 1)

*Melts iron ore into iron ingots.*

| ⚙️ Tier | ⚡ Power (MW) | 📐 Space | 💰 Credits |
| :---: | :---: | :---: | :---: |
| 1 | 6 × (0.6 × d + 0.4 × d²) | 6 | 150 |

| 📥 Input per minute | 📤 Output per minute |
| :---: | :---: |
| 30 × d iron ore | 15 × d iron ingots |

| Dial | 50% | 100% | 150% |
| --- | :---: | :---: | :---: |
| Input | 15 ore | 30 ore | 45 ore |
| Output | 7.5 ingots | 15 ingots | 22.5 ingots |
| Power | 2.4 MW | 6 MW | 10.8 MW |

**Example at 80% (d = 0.8):** 24 ore in, 12 ingots out, about 4.42 MW.

⚖️ **Tradeoff:** more ingots from the same space, but each ingot costs more power.

### Processor

*Not designed yet.*

---

## 📦 Production

### Producer

*Not designed yet.*