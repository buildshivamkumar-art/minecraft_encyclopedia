# 03 — Mob Spawning, Despawning, Mob Caps & Light Levels

Reference for **Minecraft: Java Edition 26.4 / 26.4.1**. Essential for mob farms, base mob-proofing, and perimeter planning.

---

## 1. Spawn Spheres & Distances (Centered on Player)

| Distance from Player | Rule |
| --- | --- |
| **`0 – 24` blocks** (3D sphere) | **NO natural mob spawning** (prevents mobs appearing right next to you; spawners ignore this!) |
| **`24 – 32` blocks** | Mobs spawn and **never** despawn naturally |
| **`32 – 128` blocks** | Hostile mobs may **randomly despawn** (`1/800` chance per tick after `600` ticks / 30s without player proximity) |
| **`> 128` blocks** (3D sphere) | **Instant despawn** of all non-persistent mobs (every tick!) |

- **AFK Farm Spot Tip:** Stand **`~120–125` blocks above the lowest kill platform** (and well above ground) so **only** your farm sits inside the `24–128` spawn sphere — eliminating all cave spawning below without mining a perimeter!
- **Persistence (never despawn):** Mobs that are **named with a `name_tag`**, **holding picked-up items/armor**, **riding a boat/minecart**, **tamed**, **bred/spawned in passive groups**, or **zombified villagers cured/interacted with** are exempt from normal despawning.

---

## 2. Mob Caps (Single-Player Base Limits)

Every chunk within the spawning area (`17 × 17` = `289` chunks centered on each player, `radius = 8` chunks) counts toward the global cap for its category:

```text
effective_cap = floor(base_cap * eligible_chunk_count / 289)
```

| Category | Base Cap (1 player) | Spawn Check Interval | Examples |
| --- | ---: | --- | --- |
| **`monster`** | **`70`** | Every **1 tick** | Zombies, skeletons, creepers, endermen, blazes, frostbites |
| **`creature`** | **`10`** | Every **400 ticks (20s)** | Cows, sheep, pigs, chickens, wolves, foxes, pandas |
| **`ambient`** | **`15`** | Every **1 tick** | Bats |
| **`axolotls`** | **`5`** | Every **1 tick** | Axolotls |
| **`underground_water_creature`** | **`5`** | Every **1 tick** | Glow squid |
| **`water_creature`** | **`5`** | Every **1 tick** | Squid, dolphins |
| **`water_ambient`** | **`20`** | Every **1 tick** | Cod, salmon, pufferfish, tropical fish |

- **Multiplayer scaling:** Caps are calculated **per player** based on non-overlapping eligible chunks around all players (and each player also has an **individual per-player cap** in modern Java so one player's farm doesn't hog the whole server's mob cap!).
- **Mob Switches:** Filling the `monster` cap with `70` persistent hostile mobs (e.g., zombie villagers traded with once, or wardens/shulkers loaded via chunk loader) **stops all natural hostile spawning** for that dimension!

---

## 3. Exact Light-Level Rules (Modern Java)

Since 1.18+ (including 26.4), **block light** and **sky light** are checked strictly:

| Mob Type | Required Block Light | Required Sky Light |
| --- | :---: | :---: |
| **Standard Overworld monsters** (zombie, skeleton, creeper, spider, witch, enderman, stray, husk, bogged, parched, frostbite) | **`0` only!** | `0–7` *(internal sky light; rain = 12, thunder = 10)* |
| **Nether monsters** (blaze, magma cube, piglin, hoglin, wither skeleton, ghast) | **`≤ 7`** *(blazes/wither skeletons/magma cubes: `≤ 11`)* | N/A |
| **Slime (Slime Chunk, `Y < 40`)** | **Any** (`0–15`) | Any |
| **Slime (Swamp, `Y = 51–69`)** | `≤ 7` | Dependent on moon phase |
| **Silverfish (spawners)** | `≤ 11` | N/A |
| **Passive animals (`creature`)** | **Any** (requires **grass block** + light `≥ 9`) | High |
| **Guardian / Elder Guardian** | Water in Ocean Monument bounding box (any light) | Any |

- **Lighting Tip:** A single torch gives **block light `14`**. Because Overworld monsters now require **exact block light `0`**, you can space torches **farther apart** than in old versions (any spot within Manhattan distance `13` of a torch has block light `≥ 1` and is 100% monster-proof!).

---

## 4. Heightmap & Sub-Chunk Spawn Efficiency (Why Lower = Faster!)

When the game attempts a spawn inside a chunk `(X, Z)`, it picks a random height:

```text
Y = random_integer(min_world_Y, highest_non_air_block_in_column + 1)
```

- **Overworld `min_world_Y = -64`**.
- **If the highest block at `(X, Z)` is `Y = 64`:** `129` possible heights → `~0.78%` chance per attempt to hit your farm floor!
- **If you build your farm low at `Y = -58` with NO solid blocks above it** (glass/leaves count as non-air and raise the heightmap! Only `air` stays low!): `~7` possible heights → **~18× faster spawns!**
- **Bottom-half slabs, transparent blocks, water (for land mobs), glass, leaves, carpets, scaffolding, buttons, pressure plates, rails, and snow layers (1 layer)** prevent land-mob spawning directly on them — **but solid roofs still raise the heightmap!**

---

## 5. Pack Spawning & Attempts

- For each chunk per cycle, the game tries **1 pack spawn** at a random `(X, Y, Z)` (up to **4** entities per pack, `±5` blocks horizontally from the center).
- **Wither Skeletons** spawn inside **Nether Fortress** bounding boxes on **nether bricks** (or anywhere in the fortress inner bounding box if solid & spawnable — wither roses block everything except wither skeletons!).
- **Creaking** spawns only from an active **`creaking_heart`** at night in `pale_garden` (ignores normal mob caps).

---

## 6. Monster Spawners vs. Trial Spawners

| Mechanic | Classic Monster Spawner | Trial Spawner (Trial Chambers) |
| --- | --- | --- |
| **Activation radius** | **`16` blocks** (3D sphere) | **`14` blocks** (line-of-sight required!) |
| **Spawn count per wave** | `4` attempts | Scales dynamically with **number of nearby players** |
| **Cooldown / Delay** | `200–799` ticks (`10–40s`) | **`36,000` ticks (30 min)** after clearing |
| **Spawn cap nearby** | Stops if `≥ 6` matching mobs within `9×9×9` box | Tracks remaining wave total strictly |
| **Ominous variant** | None | Triggered by **`trial_omen`** → spawns armored mobs & drops **Ominous Trial Keys** |
| **Silk Touch?** | No (never drops) | No (never drops) |
| **Disable with light?** | Yes (light `> 0` blocks Overworld zombies/skeletons/etc.) | No (forces spawn regardless of light) |

---

## 7. Relevant 26.4.1 Gamerules

- `spawn_mobs` — master toggle for passive/ambient/etc. mob spawning
- `spawn_monsters` — toggle for hostile monster spawning
- `spawn_patrols` — toggle for pillager patrols
- `spawn_phantoms` — toggle for phantoms
- `spawn_wandering_traders` — toggle for wandering traders
- `spawn_wardens` — toggle for sculk shrieker warden summons
- `spawner_blocks_work` — toggle for monster spawner blocks
- `max_entity_cramming` — default **`24`** (more than 24 colliding entities in a single 1×1 block space take **6 suffocation damage per second**)
