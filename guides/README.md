# Minecraft Technical Guide Book (Java Edition 26.4 / 26.4.1)

Deep technical reference covering exact formulas, tick timings, limits, mob caps, and game mechanics for players, redstone engineers, and farm builders. All gamerule names match **Java Edition 26.x** (`snake_case`).

---

## Reference Guides

- [`minecraft_biomes.md`](./minecraft_biomes.md) — All **68** biomes & subtypes (climate, structures, blocks, mobs & special loot)
- [`minecraft_gear.md`](./minecraft_gear.md) — Complete tools, weapons (incl. spears & mace), player/mount/wolf armor & safety/emergency items
- [`minecraft_structures.md`](./minecraft_structures.md) — Readable overview of all **52** structures (incl. all 18 `abandoned_camp_*` variants)

---

## Chapters

| # | Guide | Key Topics Covered |
| --- | --- | --- |
| 01 | [`01_time_weather_sleep.md`](./01_time_weather_sleep.md) | 20 TPS ticks, 24,000-tick day, 8 moon phases, weather & sky light, sleep/beds/straw beds/respawn anchors, **Phantoms** (`72,000` ticks / 3 days), local difficulty |
| 02 | [`02_portals_and_limits.md`](./02_portals_and_limits.md) | World Y limits, Nether portal `2×3` to `21×21` rules, `1:8` scaling & exact linking algorithm, Nether roof portals, **End portals** (128 strongholds) & **End gateways** (max 20) |
| 03 | [`03_spawning_and_mob_caps.md`](./03_spawning_and_mob_caps.md) | `24–32–128` spawn/despawn spheres, mob caps (`monster=70`), exact `block_light=0` rules, heightmap optimization, classic spawners vs. Trial Spawners |
| 04 | [`04_combat_armor_and_survival.md`](./04_combat_armor_and_survival.md) | Attack cooldowns, crits & sweeping, exact **armor & toughness** formula, EPF cap (`20`), Mace/Spear/Shield, fall damage & MLG, hunger/saturation healing, drowning & freezing |
| 05 | [`05_enchanting_anvil_and_xp.md`](./05_enchanting_anvil_and_xp.md) | 15-bookshelf enchanting math, enchantment cost formula, anvil **prior-work penalty** (`2^n - 1`, 39-level cap), binary-tree combining, Mending/Grindstone, exact XP curve |
| 06 | [`06_villagers_golems_and_raids.md`](./06_villagers_golems_and_raids.md) | Professions & restocking, single-cure discount cap, breeding (`12` food pts), **Iron Golem** spawning (gossip vs. panic), Raids/Ominous Bottles/Trial Omen, Wandering Traders |
| 07 | [`07_redstone_and_contraptions.md`](./07_redstone_and_contraptions.md) | Component delays, piston `12`-block limit & quasi-connectivity, hoppers (`8` gt / `9,000`/hr), 41-1-1-1 item filters, comparator formulas, exact tick order, smelting/brewing times |
| 08 | [`08_chunks_growth_and_world_ticks.md`](./08_chunks_growth_and_world_ticks.md) | Chunk ticket levels, `/forceload` / portal / ender pearl chunk loaders, `random_tick_speed=3`, crop alternating-row math, copper oxidation spacing, water/lava flow, fire & lightning rods |
| 09 | [`09_ores_and_mining.md`](./09_ores_and_mining.md) | Exact ore Y-level peaks (Diamond `-59`, Debris `15`, Badlands Gold), **Fortune III** (`2.20×`), mining speed & Haste II **insta-mine** thresholds |
| 10 | [`10_bosses_and_progression.md`](./10_bosses_and_progression.md) | **Ender Dragon** crystals/perch/headshot (`4×`), **Wither** phases, **Warden** shriekers/anger/sonic boom, **Elder Guardian** Mining Fatigue, 4-tier **Beacons** (`164` blocks) |
| 11 | [`11_transport_and_speeds.md`](./11_transport_and_speeds.md) | Exact **blocks/sec** table: walk, sprint, Elytra, Horse, Camel, Happy Ghast, Nautilus, Minecart, Boat on Blue Ice (`72.73` bps / `581.8` OW-equiv) |
| 12 | [`12_sculk_and_vibrations.md`](./12_sculk_and_vibrations.md) | Sculk Sensor & Calibrated Sensor (`16`-block range), full **`1–15` vibration frequency table**, wool dampening, Catalyst XP & Shrieker decay (`10` min) |
| 13 | [`13_fishing_archaeology_and_vaults.md`](./13_fishing_archaeology_and_vaults.md) | **Open-water `5×4×5`** treasure fishing rule, `Luck of the Sea`/`Lure` odds, Archaeology brushing loot, per-player **Vault** & **Ominous Vault** rules |

---

## Rapid Cheat Sheet (Most-Looked-Up Numbers)

| Constant | Value |
| --- | --- |
| Default tick rate | **`20` ticks/sec** (`50 ms`/tick); `1` redstone tick = `2` game ticks |
| Full Minecraft day | **`24,000` ticks** (`20` real minutes) |
| Phantom spawn threshold | **`72,000` ticks** (`3` days without touching a bed) |
| Nether ↔ Overworld ratio | **`1 : 8`** (`X`/`Z` only; `Y` is `1 : 1`) |
| Nether portal inner size | **`2×3` min** (10 obsidian) → **`21×21` max** (80 obsidian, no corners) |
| Hostile spawn sphere | **`24–128` blocks** (instant despawn beyond `128`) |
| Base `monster` mob cap | **`70`** (Overworld monsters require **block light `0`**) |
| Enchanting table max | **`15` bookshelves** (level `30`; costs `3` levels + `3` lapis) |
| Anvil survival level cap | **`39` levels** (`≥ 40` = `"Too Expensive!"`) |
| Hopper transfer rate | **`1` item / `8` gt** (`2.5`/sec, `9,000`/hr) |
| Piston push limit | **`12` blocks** |
| Random tick default | **`3`** blocks per `16×16×16` sub-chunk per tick |
| Lightning rod radius | **`128` blocks** |

---

Back to main database index: [`../README.md`](../README.md)
