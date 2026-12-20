# 09 — Ore Distribution, Mining Math, Fortune & Insta-Mining

Reference for **Minecraft: Java Edition 26.4 / 26.4.1**. Exact modern ore Y-levels, strip-mining heights, Fortune multipliers, and Haste II insta-mine thresholds.

---

## 1. Best Mining Y-Levels (Overworld & Nether)

Modern Java distributes ores using **triangular** (peaks at middle of range) and **uniform** (flat chance across range) noise blobs.

| Ore | Total Y Range | Peak / Best Mining Y | Distribution & Special Notes |
| --- | :---: | :---: | --- |
| **Coal Ore** | `0` to `320` | **`Y = 95–96`** (and `Y = 136+` mountains) | Peak at 96; **never generates below `Y = 0`!** |
| **Iron Ore** | `-64` to `320` | **`Y = 16`** *(caves/tunnels)* or **`Y = 232`** *(peaks)* | Large iron ore veins form in tuff between `Y = -56` and `-8` |
| **Copper Ore** | `-16` to `112` | **`Y = 48`** | Huge blobs in **Dripstone Caves**; large veins in granite (`Y = 0–50`) |
| **Gold Ore** | `-64` to `32` *(+ `32–256` Badlands)* | **`Y = -16`** *(or any Badlands Y)* | **Badlands** generate massive bonus gold up to `Y = 256`! |
| **Lapis Lazuli Ore** | `-64` to `64` | **`Y = 0`** | Triangular peak at `0`; buried blobs never expose to air |
| **Redstone Ore** | `-64` to `15` | **`Y = -59`** | Increases steadily deeper down to bedrock |
| **Diamond Ore** | `-64` to `16` | **`Y = -59`** *(avoid lava pools below `-54`!)* | Strongly favors **non-air-exposed** generation (`-59` to `-54` ideal for strip mining; `ice_caves` also offer accessible veins) |
| **Emerald Ore** | `-16` to `320` | **`Y = 236`** | **Mountain biomes only** (`windswept_*`, `grove`, `snowy_slopes`, `*_peaks`, `meadow`, `cherry_grove`) |
| **Nether Quartz Ore** | `10` to `117` | Any Nether height | Uniform; high XP yield |
| **Nether Gold Ore** | `10` to `117` | Any Nether height | Uniform; Fortune increases gold nuggets drastically |
| **Ancient Debris** | `8` to `119` | **`Y = 15`** | **Never exposed to air**; blast-proof (use **beds** or **TNT**!) |

### Minimum Pickaxe Tier Required to Drop Items
- **Wood:** Coal, Nether Quartz, Nether Gold (nuggets)
- **Stone:** Copper, Iron, Lapis Lazuli
- **Iron:** Gold, Redstone, Diamond, Emerald
- **Diamond / Netherite:** Obsidian, Crying Obsidian, Ancient Debris, Respawn Anchor

---

## 2. Exact Fortune Enchantment Math

For **multi-drop ores** (Coal, Diamond, Emerald, Lapis, Redstone, Copper, Nether Quartz, Nether Gold), Fortune `L` multiplies base drop count with equal weight `(1 / (L + 2))` for each multiplier `2 .. L+1` (and `(2 / (L + 2))` for `1`):

| Fortune Level | Average Multiplier | Max Multiplier | Effect on 1-Drop Ore (Diamond/Coal/Emerald) |
| :---: | :---: | :---: | --- |
| `0` | **`1.00×`** | `1×` | `1` item |
| **Fortune I** | **`1.33×`** | `2×` | `1–2` items |
| **Fortune II** | **`1.75×`** | `3×` | `1–3` items |
| **Fortune III** | **`2.20×`** | **`4×`** | `1–4` items (**avg `2.2` diamonds per ore!**) |

- **Raw Iron / Raw Gold / Raw Copper** also scale with Fortune III (up to `4×` raw ore!).
- **Redstone Ore** (`4–5` base dust) adds `+1` max per Fortune level (`4–8` at Fortune III).
- **Lapis Lazuli** (`4–9` base) scales up to `4×` (`4–36` max!).
- **Gravel → Flint:** `10%` (none) → `14%` (I) → `25%` (II) → **`100%` (III)**.
- **Ancient Debris:** **NOT affected by Fortune** (always drops `1` block; Silk Touch unnecessary).

---

## 3. Mining Speed & Insta-Mining Math

A block breaks instantly in **1 tick** (no break delay) when:

```text
effective_mining_speed >= block_hardness * 30
```

Where:
```text
base_speed = tool_tier_speed + (Efficiency_lvl^2 + 1)
effective_speed = base_speed * (1 + 0.2 * Haste_lvl) * (underwater/airborne penalty)
```
- **Efficiency V** adds `+26` speed (`5² + 1`).
- **Haste II** (full **4-layer Beacon**) multiplies total speed by **`1.4×`**.
- **Underwater penalty:** `÷ 5` unless wearing **`Aqua Affinity`** on helmet.
- **Airborne penalty:** `÷ 5` while not standing on ground.

### Key Insta-Mine Thresholds (No Waiting!)
| Block | Hardness | Required Speed | Minimum Setup |
| --- | ---: | ---: | --- |
| Netherrack | `0.4` | `12` | Diamond/Netherite Pickaxe + **Efficiency I** |
| Stone / Diorite / Granite / Andesite | `1.5` | `45` | **Efficiency V** Diamond/Netherite Pick + **Haste II** |
| Terracotta / Sandstone | `0.8–1.25` | `24–37.5` | **Efficiency V** Diamond/Netherite Pick (no beacon needed for terracotta!) |
| Deepslate | `3.0` | **`90`** | **Cannot insta-mine in survival** (Netherite Eff V + Haste II ≈ `49`!) |
| Obsidian / Crying Obsidian | `50.0` | `1,500` | Cannot insta-mine (`~1.5s` with Netherite Eff V + Haste II) |
| Dirt / Sand / Gravel | `0.5–0.6` | `15–18` | **Efficiency IV/V** Diamond/Netherite Shovel (no beacon!) |
| Logs / Planks | `2.0` | `60` | **Efficiency V** Netherite Axe + **Haste II** |
