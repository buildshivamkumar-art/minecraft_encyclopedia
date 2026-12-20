# 02 — Portals, Coordinate Scaling, Linking Rules & World Limits

Reference for **Minecraft: Java Edition 26.4 / 26.4.1**. Covers Nether portals, End portals, End gateways, coordinate math, entity transfer, and build/world limits.

---

## 1. World & Build Limits

| Limit | Value | Notes |
| --- | --- | --- |
| **Overworld Y range** | **`-64` to `319`** (`384` blocks tall) | Bedrock floor `-64` to `-60`; sea level `Y = 63` |
| **Nether Y range** | **`0` to `255`** (buildable), terrain `0–127` | Bedrock roof at **`Y = 127`** (above `128–255` is the Nether roof — no natural terrain) |
| **The End Y range** | **`0` to `255`** | Main island surface around `Y = 58–65`; outer islands ring starts at **~1,000 blocks** radius |
| **World Border (default)** | `±29,999,984` (`59,999,968 × 59,999,968`) | Hard border; `/worldborder` can shrink/expand it |
| **Coordinate precision issues** | Beyond `±1,000,000+` | Minor visual/floating-point drift increases near border |
| **Nether-to-Overworld horizontal ratio** | **`1 : 8`** (`X` and `Z` only) | **`Y` is NOT scaled** (`1 : 1`) |

---

## 2. Nether Portals

### 2.1 Frame Size & Construction Rules
- **Minimum inner portal space:** **2 wide × 3 tall** (outer frame `4 × 5`, **10 obsidian** minimum without corners).
- **Maximum inner portal space:** **21 wide × 21 tall** (outer frame `23 × 23`, **84 obsidian** including corners, **80** without corners).
- **Corners:** Optional — do not need to be obsidian.
- **Activation:** Ignite inside the frame with `flint_and_steel`, `fire_charge`, lightning, ghast/blaze fireball, or fire spread.
- **Allowed dimensions:** Overworld and Nether (building one in **The End** cannot activate a teleport; disabled globally if gamerule `allow_entering_nether_using_portals = false`).
- **Disabling / breaking:** Breaking any non-corner obsidian block, exploding the portal blocks, or placing water/lava inside turns it off.

### 2.2 Portal Travel Delay
- **Survival default:** **`80` ticks (4 seconds)** standing inside — gamerule `players_nether_portal_default_delay`.
- **Creative default:** **`1` tick (instant)** — gamerule `players_nether_portal_creative_delay`.
- **Non-player entities (mobs, items, minecarts, boats with passengers):** Transfer **instantly** (1 tick), then enter a **300-tick (15-second)** portal cooldown!
- **Portal chunk loading:** Sending any entity through a Nether portal generates a **300-tick (15-second)** level-30 ticket centered on the destination chunk (radius 1 entity-processing `3×3` chunks, `5×5` block-ticking) — the foundation of **chunk loaders**.

### 2.3 Exact Coordinate Scaling & Linking Algorithm
When entering a portal at `(X, Y, Z)`:

1. **Calculate target coordinates:**
   - **Overworld → Nether:** `target = (floor(X / 8), Y, floor(Z / 8))`
   - **Nether → Overworld:** `target = (X * 8, Y, Z * 8)`
   - *(Y stays identical — 1:1!)*
2. **Search radius for an existing active portal** (measured horizontally as a square `±R` around `target`, across **all Y heights**):
   - **Entering Overworld (from Nether):** **`R = 128` blocks** (`257 × 257` column search)
   - **Entering Nether (from Overworld):** **`R = 16` blocks** (`33 × 33` column search)
   - *Pick order:* **Closest 3D Euclidean distance** (`sqrt(dx² + dy² + dz²)`) to `target` — ties break by lowest `Y`, then lowest `X`, then lowest `Z`.
   - **Key consequence:** `Y` matters! Two stacked portals with identical `(X, Z)` link cleanly to their matching height counterparts.
3. **If NO existing portal is found in range:**
   - The game searches within **16 blocks horizontally** for a safe solid floor with air space to place a new `2×3` portal.
   - **Vertical generation limits:**
     - **Overworld:** searches between `Y = -64` and `Y = 319`
     - **Nether:** searches between **`Y = 0` and `Y = 120`** *(never auto-generates on the Nether roof!)*
   - If no valid spot exists, it forces a portal platform with obsidian at `Y = clamp(target_Y, 70, 120)` (or `70` in Overworld).

### 2.4 Nether Roof Portals (`Y >= 128`)
- Portals built **on the Nether roof** (`Y = 128+`) **do work for returning to the Overworld** AND **linking from the Overworld** if placed at the exact divided `(X/8, Y, Z/8)` coordinate within `16` horizontal blocks!
- The game will never *auto-generate* a roof portal, so you must manually build the roof portal first.
- Keep `Y` close (or ensure no closer lower portal sits within `±16` blocks in the Nether) so your Overworld portal snaps to the roof portal instead of an underground one.

### 2.5 Why Portals Desync (Common Linking Mistake)
Suppose your Overworld portal is at `(800, 64, 800)` → ideal Nether coordinate is `(100, 64, 100)`.
- If terrain forced the Nether portal to generate at `(108, 64, 95)`, stepping back through multiplies by `8` → `(864, 64, 760)`!
- That is `64` blocks off, still within Overworld's `128`-block search radius, so it works — **until** you build a second Overworld portal nearby, which steals the link.
- **Fix:** Always break the auto-generated Nether portal and rebuild it at the **exact** `(floor(X/8), Y, floor(Z/8))` coordinates!

---

## 3. End Portals (Stronghold → Main End Island)

- **Frame:** `12` **`end_portal_frame`** blocks arranged in a `5×5` ring (missing corners), all facing inward toward the center `3×3` pool.
- **Activation:** Every frame block must contain an **`eye_of_ender`** (each frame naturally generates with a **10% chance** of already having an eye; 12-eye pre-lit portal chance = `1 in 1,000,000,000,000`).
- **Teleport behavior:**
  - **Instant** (`0` delay) for players and entities.
  - **Overworld → End:** Always arrives at the **fixed obsidian platform** `(100, 49, 0)` (regenerates a `5×5` obsidian platform and clears blocks above it up to `3` blocks high — **never build contraptions on `(100, 49–52, 0)`!**).
  - **End → Overworld (Exit Portal):** Returns players to their bed/respawn anchor (or world spawn if unset). Non-player entities always go to world spawn.
- **Stronghold count:** **128** Strongholds per Overworld, distributed in **8 concentric rings** around `(0, 0)`:
  - Ring 1: 3 strongholds (`1,280 – 2,816` blocks from origin)
  - Ring 2: 6 (`4,352 – 5,888`)
  - Ring 3: 10 (`7,424 – 8,960`)
  - Ring 4: 15 (`10,496 – 12,032`)
  - Ring 5: 21 (`13,568 – 15,104`)
  - Ring 6: 28 (`16,640 – 18,176`)
  - Ring 7: 36 (`19,712 – 21,248`)
  - Ring 8: 9 (`22,784 – 24,320`)
- **Breaking frame blocks:** End portal frames cannot be broken in survival (without exploits); once lit, the `end_portal` center blocks cannot be moved by pistons.

---

## 4. End Gateways (Main Island ↔ Outer End Islands)

- **How they spawn:** One End Gateway generates in a ring **96 blocks** from `(0, 0)` (`Y ≈ 75`) each time the **Ender Dragon** is defeated — **up to a maximum of 20 gateways** around the main island.
- **Additional return gateways:** Occasionally spawn randomly on outer End islands leading back to the main island.
- **Entry:** Throw an **`ender_pearl`** through, fly in with **Elytra**, trapdoor-crawl, or swim in water into the `1×1` portal block.
- **Destination:** Sends you across the ~1,000-block void gap to the outer End ring (`end_highlands`, `end_midlands`, `end_cities`).
- **Visual beam:** Emits a magenta beacon-like beam when freshly generated or when an entity passes through.

---

## 5. Quick Portal Math Reference

| Action | Formula |
| --- | --- |
| Overworld → Nether | `(floor(X / 8), Y, floor(Z / 8))` |
| Nether → Overworld | `(X × 8, Y, Z × 8)` |
| Min Nether portal frame | `4×5` outer (`2×3` inner) — **10 obsidian** |
| Max Nether portal frame | `23×23` outer (`21×21` inner) — **80 obsidian** (no corners) |
| Nether chunk-loader pulse | **300 ticks (15 sec)** per entity sent through |
| End obsidian spawn platform | `(100, 49, 0)` (`5×5` platform, clears 3 blocks above) |
| Max main-island End gateways | **20** (at radius 96 around `(0, 0)`) |
