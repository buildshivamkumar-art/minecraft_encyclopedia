# 08 — Chunk Loading, Random Ticks, Crop Growth, Fire & Fluids

Reference for **Minecraft: Java Edition 26.4 / 26.4.1**. Explains how far the world stays active, what random ticks drive, and exact crop/fluid/fire/copper rules.

---

## 1. Chunks, Sub-Chunks & Simulation Distance

- **1 Chunk** = **`16 × 16` horizontal**, full world height (`384` blocks tall in Overworld: `Y = -64` to `319`).
- **1 Sub-Chunk (Chunk Section)** = **`16 × 16 × 16`** (`4,096` blocks) — Overworld chunks have `24` vertical sub-chunks.
- **Render Distance vs. Simulation Distance:**
  - **Render Distance:** how far chunks are *drawn* on your screen (clientside).
  - **Simulation Distance (default `12` chunks):** how far chunks actually *tick*! (Entities, redstone, crops, and mobs only run inside simulation distance — NOT merely render distance.)

### Chunk Ticket Levels (Processing Zones)
| Zone | Ticket Level | What Runs Inside? |
| --- | :---: | --- |
| **Entity-ticking** | `≤ 31` | **Everything**: mobs, items, redstone, pistons, hoppers, crops, chunk timers |
| **Block-ticking** | `32` | Redstone, repeaters, hoppers, fluids, random ticks — **NO entity AI/movement** |
| **Border (Lazy)** | `33` | Loaded into memory only; no ticks run |
| **Unloaded** | `≥ 34` | Written to disk; frozen completely |

### How to Keep Chunks Loaded Without a Player
1. **`/forceload add <x> <z>`** (operator command) — permanently entity-ticks specified chunks.
2. **Nether Portal Chunk Loader** — sending any item/minecart through a Nether portal creates a **`300`-tick (15s)** entity-ticking **`3×3`** chunk ring at the destination (repeat every <15s for permanent loading!).
3. **Ender Pearl Stasis Chamber** — in modern Java (1.21.2+ / 26.x), a thrown **live `ender_pearl`** creates a **`3×3` entity-ticking ticket** centered on the chunk containing the pearl (as long as the owning player is online in the world, gamerule `ender_pearls_vanish_on_death`!).

> **Note on Spawn Chunks (26.x):** Modern Java removed fixed always-loaded spawn chunks — use **`/forceload`** or a **portal/pearl chunk loader** when you need remote chunks permanently active.

---

## 2. Random Ticks (`random_tick_speed`)

- Controlled by gamerule **`random_tick_speed`** (default **`3`**).
- Every game tick, inside every **`16 × 16 × 16`** sub-chunk near a player (within **`128` horizontal blocks** of a player!), Minecraft picks **`3` random blocks** and fires a **random tick** on them:
  - Probability a single block gets ticked per game tick = `3 / 4096` ≈ **`0.073%`**
  - Average time between random ticks for any specific block = **`4096 / (3 × 20) ≈ 68.27 seconds`**!
- **What depends on Random Ticks?**
  - Crop, stem, sapling, cactus, sugar cane, bamboo, kelp, berry, nether wart, chorus, and mushroom growth
  - Grass / mycelium / nylium spreading & dirt turning to grass
  - **Copper oxidation** (4 stages: normal → exposed → weathered → oxidized; **waxing** stops random ticks!)
  - **Leaf decay** (when > `6` blocks from matching log, Manhattan distance `distance = 7`)
  - **Ice / snow melting** (block light `≥ 12` for ice, `≥ 12` for snow)
  - **Fire spread** & lava ignition
  - **Turtle eggs & sniffer eggs** hatching
  - **Pointed dripstone** filling cauldrons (`~17%` water, `~5.8%` lava per random tick)
  - **Budding Amethyst** growing amethyst buds

---

## 3. Crop Growth, Hydration & Optimal Farming

### 3.1 Farmland Hydration
- **Water range:** A single water source hydrates farmland up to **`4` blocks away** horizontally in a **`9 × 9`** square (same `Y` or 1 block below water).
- Dry farmland reverts to dirt randomly if empty; hydrated farmland turns dark brown and stays hydrated permanently.
- **Trampling:** Jumping onto farmland converts it back to dirt (walking safely or sneaking never tramples it).

### 3.2 Optimal Row Layout (Exact Crop Penalty Rule!)
For wheat, carrots, potatoes, beetroot, melon stems, and pumpkin stems:
- **Growth speed halves** if **the same crop** is planted in adjacent rows/columns **or diagonally** without alternating!
- **Fastest layout:** **Alternate rows** of two different crops (e.g., Row 1 Wheat, Row 2 Carrots, Row 3 Wheat, Row 4 Carrots) — gives **~2× growth rate** compared to a solid mono-crop field!
- **Required light:** Minimum **`9` light level** directly above the crop block (a torch nearby keeps crops growing all night!).

### 3.3 Growth Stages & Requirements Summary
| Crop / Plant | Stages | Light Req. | Special Growth Rule |
| --- | ---: | :---: | --- |
| Wheat / Carrots / Potatoes | `8` (`0–7`) | `≥ 9` | Hydrated farmland + alternating rows |
| Beetroots | `4` (`0–3`) | `≥ 9` | Hydrated farmland + alternating rows |
| Melon / Pumpkin Stem | `8` + fruit | `≥ 9` | Needs 1 adjacent dirt/grass/moss/farmland block for fruit |
| Sugar Cane | Max `3` tall (natural) | Any | Must be adjacent (N/S/E/W, **not diagonal**) to water or frosted ice; grows on sand/dirt/mud |
| Cactus | Max `3` tall (natural) | Any | Breaks immediately if any block sits horizontally adjacent (`N/S/E/W`); grows on sand |
| Bamboo | Up to `12–16` tall | `≥ 9` | Fast growth; bonemealable |
| Nether Wart | `4` (`0–3`) | Any | Must sit on **soul sand**; ignores light & water; **not** bonemealable |
| Sweet Berries | `4` (`0–3`) | `≥ 9` | Harvest at stage 2–3 by right-clicking |
| Cocoa Beans | `3` (`0–2`) | Any | Grows on **jungle log** sides only |
| Chorus Flower | Tree up to ~22 tall | Any | Must sit on **end stone**; dies (turns dark/cracked) at age `5` |
| Amethyst Cluster | `4` stages | Any | Grows only on **`budding_amethyst`** (all 6 faces); Silk Touch does not drop budding amethyst |

---

## 4. Copper Oxidation Mechanics

- **Random tick** checks nearby un-oxidized copper blocks within **`4` blocks** (Manhattan distance):
  - **Higher oxidation nearby slows it down!** Spreading copper blocks **`4+` blocks apart** makes them oxidize **significantly faster** than packing them in a solid wall!
- **4 Stages:** Normal → **Exposed** → **Weathered** → **Oxidized**.
- **Stopping oxidation:** Right-click with **`honeycomb`** (or craft with honeycomb) → **`waxed_*`**.
- **Reversing oxidation / wax:** Right-click with any **Axe** (removes wax first, then scrapes 1 oxidation stage per click) — **Lightning** also de-oxidizes nearby unwaxed copper!

---

## 5. Fluid Flow Rules & Infinite Sources

| Fluid | Overworld Flow Distance | Nether Flow Distance | Flow Speed | Infinite Source Rule |
| --- | ---: | ---: | --- | --- |
| **Water** | **`7` blocks** (total 8 incl. source) | Evaporates immediately! | `5` gt per block | `2` adjacent water sources over solid block/source (`water_source_conversion = true`) |
| **Lava** | **`3` blocks** (total 4 incl. source) | **`7` blocks** (total 8 incl. source) | `30` gt (OW) / `10` gt (Nether) | **Off by default** (`lava_source_conversion = false` — renewable only via **pointed dripstone + cauldron!**) |

- **Water + Lava interactions:**
  - Lava **source** + flowing water = **`obsidian`**
  - Flowing lava + water = **`cobblestone`**
  - Water falling onto flowing lava = **`stone`**
  - Soul soil + blue ice + flowing lava = **`basalt`**

---

## 6. Fire Spread & Lightning Rules

- Controlled by gamerule **`fire_spread_radius_around_player`** (default **`128`**; set `0` to disable fire spread entirely without disabling igniting portals!).
- **Rain extinguishes exposed fire** (unless burning on `netherrack`, `magma_block`, or `soul_sand`/`soul_soil` — those burn forever!).
- **Lava ignition box:** Lava can ignite flammable blocks inside a `3×3` layer **1 block above** and a `5×5` layer **2 blocks above** (prevent with non-flammable blocks like stone/glass/slabs).
- **Lightning Rod:** Redirects lightning strikes within a **`128`-block radius** straight to the rod (emits redstone signal **`15`** for `8` gt when struck!).
