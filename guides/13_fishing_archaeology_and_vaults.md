# 13 — Fishing, Open-Water Rules, Archaeology & Vaults

Reference for **Minecraft: Java Edition 26.4 / 26.4.1**. Exact mechanics for treasure fishing, brushing `suspicious_sand`/`suspicious_gravel`, and Trial Chamber Vaults.

---

## 1. Fishing Mechanics & The "Open Water" Rule

### 1.1 Exact Open-Water Requirement (For Treasure Loot!)
To catch **treasure** (enchanted books, bows, fishing rods, name tags, saddles, nautilus shells), the fishing bobber **must** sit inside an **open-water volume**:

- A **`5 × 4 × 5`** box centered on the bobber:
  - Horizontally: **`±2` blocks** in X and Z (5 wide × 5 long)
  - Vertically: **`2` blocks above** through **`2` blocks below** (`4` layers total!)
- **Upper 2 layers** (at/above bobber surface): must contain **ONLY `air` or `lily_pad`** (actually *only `air`!* — lily pads break open water!).
- **Lower 2 layers** (in water): must contain **ONLY water source blocks** (no flowing water, no solid blocks, no seagrass/kelp/coral, **no waterlogged slabs/trapdoors/stairs**!).
- **If open-water fails:** You still catch **fish** and **junk**, but **0% treasure!** *(This broke classic tiny 1×1 AFK fish farms!)*

### 1.2 Fishing Loot Odds (Base vs. `Luck of the Sea III`)

| Category | Unenchanted | Luck I | Luck II | **Luck III** |
| --- | ---: | ---: | ---: | ---: |
| **Fish** | `85.0%` | `84.8%` | `84.7%` | `84.5%` |
| **Junk** | `10.0%` | `8.1%` | `6.1%` | **`4.2%`** |
| **Treasure** | **`5.0%`** | `7.1%` | `9.2%` | **`11.3%`** |

### 1.3 Fishing Wait Times & `Lure`
- **Base wait:** **`100 – 600` ticks** (`5 – 30` seconds).
- **`Lure` enchantment:** Subtracts **`100` ticks (`5s`) per level** from the max wait!
  - **`Lure III`:** Wait drops to **`100 – 300` ticks (`5 – 15` seconds)** *(Lure IV+ via commands can clamp near instant!).*
- **Rain bonus:** Direct rain on the bobber reduces wait time by **`20%`**.
- **Sky penalty:** If there is **no open sky** above the bobber, wait time **doubles (`+50%` chance to skip each tick)!**

---

## 2. Archaeology (`brush` + Suspicious Sand / Gravel)

- **Tool required:** **`brush`** (durability `64`, costs `1` durability per completed excavation — also harvests **`armadillo_scute`** from armadillos!).
- **Brushing time:** Hold right-click for **`~96` ticks (`4.8` seconds)** to pop out the hidden item and turn the block into normal `sand` / `gravel`.
- **Critical warning:** **Never** mine, drop (no block underneath!), blow up, or let `suspicious_sand`/`suspicious_gravel` fall — it **shatters immediately** and destroys the buried item!
- **Loot by Structure:**

| Structure | Brushable Block | Notable Buried Loot |
| --- | --- | --- |
| **Warm Ocean Ruins** | `suspicious_sand` | **`sniffer_egg`** (exclusive!), pottery sherds, emerald |
| **Cold Ocean Ruins** | `suspicious_gravel` | Pottery sherds, iron/emerald, fishing rods, wheat/coal |
| **Desert Pyramid** (hidden chamber) | `suspicious_sand` | Pottery sherds (`archer`, `miner`, `prize`, `skull`), **diamonds**, emeralds, gunpowder, TNT |
| **Desert Well** | `suspicious_sand` | Pottery sherds (`arms_up`, `brewer`), emerald, sticks |
| **Trail Ruins** | `suspicious_gravel` | **4 Armor Trims** (`host`, `raiser`, `shaper`, `wayfinder`), **`relic` music disc**, 7 pottery sherds, candles/dyes/stained glass |

---

## 3. Trial Chamber Vaults & Ominous Vaults

| Feature | Regular **Vault** | **Ominous Vault** |
| --- | --- | --- |
| **Key item** | **`trial_key`** | **`ominous_trial_key`** |
| **Where keys come from** | Normal Trial Spawners & chamber pots | **Ominous Trial Spawners** (active under `trial_omen`!) |
| **Per-player lock** | **1 unlock per player FOREVER** (tracks player UUID!) | **1 unlock per player FOREVER** |
| **Multiplayer friendly?** | **YES** — every player can open the *same* Vault once! | **YES** — every player gets their own roll! |
| **Top / Exclusive Loot** | `bolt` trim, `wind_charge`, emerald, enchanted books/gear, `precipice` music disc | **`heavy_core`** (for **Mace**!), **`wind_burst`** book, **`flow`** trim, `creator` music disc, enchanted golden apple |

- **Tip:** You can safely see which Vaults you haven't opened yet — unopened Vaults **ignite with orange/cyan flames** and display rotating loot when you approach within `~4.5` blocks; already-opened Vaults go **dark/closed** for you!
- **Mining warning:** Neither `vault` nor `trial_spawner` ever drops as an item (even with Silk Touch), and both have very high blast resistance/hardness.
