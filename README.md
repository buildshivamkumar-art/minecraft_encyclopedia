# Minecraft Encyclopedia Database (Java Edition 26.4 / 26.4.1)

An offline, cross-linked reference database and visual encyclopedia for **Minecraft: Java Edition 26.4 / 26.4.1** *(both releases share identical block, item, and recipe registries)*. Includes **16 CSV tables**, **2 JSON datasets**, **16 Markdown guides**, a **database validator**, a **texture extractor**, and a **Minecraft-styled offline HTML viewer**.

> **Unofficial Fan Project:** This repository is not affiliated with, endorsed by, or approved by Mojang Studios or Microsoft. **No copyrighted Minecraft textures (`.png`) or game `.jar` files are included** — they are intentionally excluded via [`.gitignore`](./.gitignore). See [Setup & Texture Fetching](#quick-start--texture-fetching) below to load textures locally from your own copy of Minecraft.

---

## Quick Start & Texture Fetching

After cloning this repository:

### 1. Extract Textures Locally *(Optional — enables real Minecraft icons in `index.html`)*

Choose one of the following methods. All extracted PNGs are saved inside `./assets/textures/` (ignored by Git so they are never pushed to GitHub):

- **Method A — Automatic from your local Minecraft install *(Recommended)***  
  Scans `%APPDATA%\.minecraft\versions\<version>\<version>.jar` (preferring `26.4.1` / `26.4`) and copies `item/`, `block/`, and `mob_effect/` PNGs:
  ```bash
  python extract_textures.py
  ```

- **Method B — Specify a Minecraft client `.jar` path directly**  
  Useful on Linux/macOS or custom launchers (Prism, Modrinth, MultiMC, ATLauncher):
  ```bash
  python extract_textures.py --jar "/path/to/minecraft-26.4.1.jar"
  ```

- **Method C — Download `26.4.1` textures from `misode/mcmeta` *(fallback if no local `.jar` exists)***  
  Downloads the `26.4.1-assets` archive and extracts only the `item/`, `block/`, and `mob_effect/` PNGs for personal local viewing:
  ```bash
  python extract_textures.py --from-mcmeta
  ```

### 2. Validate the Database
```bash
python validate.py
```
Verifies every CSV schema, zero blank cells, valid booleans, unique keys, block/item disjointness, cross-file foreign keys, `#minecraft:*` tag resolution, and local texture counts.

### 3. Build the Offline Viewer Bundle & Open `index.html`
```bash
python build_data_js.py
```
This generates `./data/data.js` (also gitignored). Then **double-click [`index.html`](./index.html)** to open the full Minecraft-styled encyclopedia offline in your browser — no server or internet required.

> **Even without textures:** `index.html` still works if you skip Step 1 — slots gracefully fall back to readable item labels.

---

## Repository Structure

```text
minecraft_encyclopedia/
├── index.html                  # Minecraft-styled offline visual viewer
├── extract_textures.py         # Extracts item/block/mob_effect PNGs locally
├── build_data_js.py            # Bundles data + guides + texture map -> data/data.js
├── validate.py                 # Full database integrity checker
├── README.md                   # This file
├── .gitignore                  # Excludes assets/, *.jar, data/data.js & caches
├── data/                       # 16 CSV tables + 2 JSON datasets
│   └── ...
├── guides/                     # 3 reference guides + 13 technical chapters + index
│   ├── README.md
│   ├── minecraft_biomes.md
│   ├── minecraft_gear.md
│   ├── minecraft_structures.md
│   └── 01..13_*.md
└── assets/                     # (gitignored — created locally by extract_textures.py)
```

---

## 1. File Inventory

### Structured Data (`data/`) — 18 Files

| File | Format | Size / Entries | Contents |
| --- | --- | ---: | --- |
| [`data/minecraft_blocks.csv`](./data/minecraft_blocks.csv) | CSV (3 cols) | **1,121** rows | Every survival-obtainable block item with crafting-grid craftability |
| [`data/minecraft_items.csv`](./data/minecraft_items.csv) | CSV (3 cols) | **440** rows | Every survival-obtainable non-block item (zero overlap with `minecraft_blocks.csv`) |
| [`data/minecraft_recipes.csv`](./data/minecraft_recipes.csv) | CSV (12 cols) | **1,069** rows | Crafting-table recipes in `1`–`9` keypad layout (1,066 craftable + 3 cloning/extending/repair specials) |
| [`data/minecraft_non_crafting_recipes.csv`](./data/minecraft_non_crafting_recipes.csv) | CSV (11 cols) | **528** rows | Smelting, blasting, smoking, campfire cooking, stonecutting, `smithing_transform` & `smithing_trim` recipes |
| [`data/minecraft_tags.json`](./data/minecraft_tags.json) | JSON (~513 KB) | **559** tags | Fully resolved offline item (`241`) and block (`318`) `#minecraft:*` tags |
| [`data/minecraft_foods.csv`](./data/minecraft_foods.csv) | CSV (8 cols) | **44** rows | Every food item with nutrition, saturation, ratio, eat time & status effects |
| [`data/minecraft_entities.csv`](./data/minecraft_entities.csv) | CSV (17 cols) | **163** rows | Every registered entity (mobs, vehicles, projectiles, decorations, technical, player) with stats, hitboxes & drops |
| [`data/minecraft_effects.csv`](./data/minecraft_effects.csv) | CSV (9 cols) | **41** rows | Every status effect (`mob_effect`), type, potion/beacon/stew availability, milk removal, and sources |
| [`data/minecraft_potions.csv`](./data/minecraft_potions.csv) | CSV (12 cols) | **48** rows | Every registered potion variant (base, normal, extended, strong), effect/amplifier/duration, and brew path |
| [`data/minecraft_brewing_recipes.csv`](./data/minecraft_brewing_recipes.csv) | CSV (6 cols) | **292** rows | Complete brewing stand recipe graph across normal, splash, and lingering potions |
| [`data/minecraft_villager_trades.csv`](./data/minecraft_villager_trades.csv) | CSV (20 cols) | **399** rows | Every trade for all 13 villager jobs + `wandering_trader` with workstation, level, exact probability & costs |
| [`data/minecraft_enchantments.csv`](./data/minecraft_enchantments.csv) | CSV (18 cols) | **43** rows | Every enchantment with applicable tags, max level, table weight/chance, cost formula, flags & conflicts |
| [`data/minecraft_armor_trims.csv`](./data/minecraft_armor_trims.csv) | CSV (7 cols) | **29** rows | All 18 armor trim patterns (template, source structure, dup material) + 11 trim materials (color hex) |
| [`data/minecraft_structures.csv`](./data/minecraft_structures.csv) | CSV (8 cols) | **52** rows | Every structure with dimension, placement, full biome list, mobs, archaeology & key loot |
| [`data/minecraft_advancements.csv`](./data/minecraft_advancements.csv) | CSV (9 cols) | **127** rows | Every player advancement with official English title, description, tab, parent, frame & icon |
| [`data/minecraft_gamerules.csv`](./data/minecraft_gamerules.csv) | CSV (5 cols) | **59** rows | Every 26.4.1 `snake_case` gamerule with type, default value, category & description |
| [`data/minecraft_commands.csv`](./data/minecraft_commands.csv) | CSV (8 cols) | **94** rows | Flat lookup table of all top-level commands with aliases, permission levels, availability & descriptions |
| [`data/minecraft_commands.json`](./data/minecraft_commands.json) | JSON (~1.1 MB) | **94** commands | Full official Mojang **Brigadier** command tree for every command, subcommand & argument |

### Reference Guides — 3 Top-Level + 13 Technical Chapters (`guides/`)

- [`guides/minecraft_biomes.md`](./guides/minecraft_biomes.md) — All **68** biomes & subtypes with climate, structures, blocks, mobs & special loot
- [`guides/minecraft_gear.md`](./guides/minecraft_gear.md) — Complete tools, weapons (incl. spears & mace), player/mount/wolf armor & safety/emergency items
- [`guides/minecraft_structures.md`](./guides/minecraft_structures.md) — Readable overview of all **52** structures (incl. all 18 `abandoned_camp_*` variants)
- **[`guides/README.md`](./guides/README.md)** — Technical Guide Book index + rapid cheat sheet
  1. [`01_time_weather_sleep.md`](./guides/01_time_weather_sleep.md) — Ticks (20 TPS), 20-min day, moon phases, weather, beds, phantoms (`72,000` ticks)
  2. [`02_portals_and_limits.md`](./guides/02_portals_and_limits.md) — World Y limits, Nether/End portals, `1:8` linking math, End gateways (max 20)
  3. [`03_spawning_and_mob_caps.md`](./guides/03_spawning_and_mob_caps.md) — Spawn/despawn spheres (`24–32–128`), mob caps, light levels, heightmaps, spawners
  4. [`04_combat_armor_and_survival.md`](./guides/04_combat_armor_and_survival.md) — Cooldowns, crits, armor/toughness/EPF formulas, hunger & fall damage
  5. [`05_enchanting_anvil_and_xp.md`](./guides/05_enchanting_anvil_and_xp.md) — Bookshelves (15), anvil penalty (`2^n - 1`), binary-tree combining, XP curve
  6. [`06_villagers_golems_and_raids.md`](./guides/06_villagers_golems_and_raids.md) — Breeding, single-cure cap, Iron Golems, Raids, Trial Omen
  7. [`07_redstone_and_contraptions.md`](./guides/07_redstone_and_contraptions.md) — Delays, piston limits (12), QC, hoppers (`8` gt), filters, tick order, smelting/brewing
  8. [`08_chunks_growth_and_world_ticks.md`](./guides/08_chunks_growth_and_world_ticks.md) — Chunk tickets/loaders, random ticks, crop math, copper, fluids & fire
  9. [`09_ores_and_mining.md`](./guides/09_ores_and_mining.md) — Ore Y-level peaks, Fortune III math (`2.20×`), Haste II insta-mine thresholds
  10. [`10_bosses_and_progression.md`](./guides/10_bosses_and_progression.md) — Ender Dragon, Wither, Warden, Elder Guardian & 4-tier Beacons (`164` blocks)
  11. [`11_transport_and_speeds.md`](./guides/11_transport_and_speeds.md) — Exact blocks/sec speed comparison & Nether roof ice highways
  12. [`12_sculk_and_vibrations.md`](./guides/12_sculk_and_vibrations.md) — Sculk frequencies `1–15`, wool dampening, Catalyst & Shriekers
  13. [`13_fishing_archaeology_and_vaults.md`](./guides/13_fishing_archaeology_and_vaults.md) — Open-water fishing, `Luck`/`Lure`, Archaeology & Trial Vaults

---

## 2. How the Tables Connect

All files share bare Minecraft IDs (e.g., `oak_planks`, `nether_star`, `freezing`, `lectern`, `zombie_spawn_egg`) so they join directly without stripping namespaces.

```mermaid
flowchart LR
    B["data/minecraft_blocks.csv (1,121)"] -->|"id"| R["data/minecraft_recipes.csv (1,069)"]
    I["data/minecraft_items.csv (440)"] -->|"id"| R
    V["data/minecraft_villager_trades.csv (399)"] -->|"workstation -> id"| B
    V -->|"cost_1 / cost_2 / gives"| I
    E["data/minecraft_entities.csv (163)"] -->|"primary_drops"| I
    P["data/minecraft_potions.csv (48)"] -->|"effect_id -> id"| F["data/minecraft_effects.csv (41)"]
    P -->|"brew_reagent"| I
    BR["data/minecraft_brewing_recipes.csv (292)"] -->|"input/output_potion"| P
    BR -->|"reagent"| I
    EN["data/minecraft_enchantments.csv (43)"] -.->|"supported_items tags"| T["data/minecraft_tags.json (559)"]
    R -.->|"#minecraft:* tags"| T
    C_CSV["data/minecraft_commands.csv (94)"] -->|"id"| C_JSON["data/minecraft_commands.json"]
```

---

## 3. Global Conventions

| Convention | Rule | Example |
| --- | --- | --- |
| **Encoding & Line Endings** | UTF-8 (no BOM), LF (`\n`), alphabetically sorted | All `.csv` and `.json` files |
| **Item / Block / Entity IDs** | Bare IDs (no `minecraft:` prefix) | `oak_planks`, `frostbite`, `lectern` |
| **Tag IDs** | Full namespaced `#minecraft:...` tags | `#minecraft:planks`, `#minecraft:enchantable/mace` |
| **Non-applicable values** | `NULL` (zero blank cells in all CSVs) | `armor=NULL` for projectiles/vehicles |
| **Empty crafting slots** | `00` (only in `data/minecraft_recipes.csv`) | Slot `5=00` in `chest` |
| **Multi-value lists** | Semicolon-separated (`;`) | `rotten_flesh;ice_ball`, `slowness;resistance` |
| **Booleans** | Lowercase `true` / `false` | `craftable=true` |
| **Potion Amplifiers** | 0-based (`0` = Level I, `1` = Level II) | Matches `/effect give` |
| **Attack Damage & Speed** | `minecraft_entities.csv`: Normal difficulty adult melee HP damage. `minecraft_gear.md`: total effective player stats (`base + modifier`). | `zombie`: `3` HP; `netherite_sword`: `8.0` dmg, `1.6` speed |

### Crafting Grid Keypad Layout (`data/minecraft_recipes.csv`)
```text
1 | 2 | 3   (row 1: left, center, right)
4 | 5 | 6   (row 2: left, center, right)
7 | 8 | 9   (row 3: left, center, right)
```
- Movable shaped recipes (e.g., `stick`, `crafting_table`) are anchored top-left at slot `1`.
- Shapeless and 2-input special recipes list ingredients left-to-right starting at slot `1`, with unused slots filled with `00`.
- When an item has multiple crafting recipes, one canonical recipe is kept with priority: `shaped` → `shapeless` → `special`.

### Command Permission Levels (`data/minecraft_commands.csv` & `.json`)
| Level | Name | Typical Access |
| ---: | --- | --- |
| `0` | `all_players` | Every player (`/help`, `/me`, `/msg`, `/trigger`, `/list`, `/teammsg`, aliases) |
| `1` | `moderators` | Reserved moderator tier |
| `2` | `gamemasters` | Operators, command blocks, functions (`/give`, `/tp`, `/execute`, `/summon`, `/gamerule`) |
| `3` | `admins` | Server moderation (`/ban`, `/kick`, `/op`, `/deop`, `/whitelist`, `/debug`) |
| `4` | `owners` | Server owner / host (`/stop`, `/save-*`, `/publish`, `/unpublish`, `/setidletimeout`) |

---

## 4. Quick Python Examples

```python
import csv, json

# 1. Look up a crafting recipe as a 3x3 grid
with open("data/minecraft_recipes.csv", encoding="utf-8") as f:
    recipes = {r["id"]: r for r in csv.DictReader(f)}

r = recipes["chest"]
for row in (["1", "2", "3"], ["4", "5", "6"], ["7", "8", "9"]):
    print([r[k] for k in row])

# 2. Find every villager trade that sells an enchanted book
with open("data/minecraft_villager_trades.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["gives"] == "enchanted_book":
            print(r["job"], "lvl", r["level"], f"{r['chance_percent']}%", r["cost_1_count"], r["cost_1"])

# 3. Inspect full command argument branches from JSON
with open("data/minecraft_commands.json", encoding="utf-8") as f:
    cmds = json.load(f)["commands"]

print("Subcommands of /waypoint:", list(cmds["waypoint"]["brigadier_tree"]["children"].keys()))
```

---

## 5. Scope & Intentional Exclusions

- **`minecraft_blocks.csv` + `minecraft_items.csv`** form an exact, disjoint partition of **1,561** survival-obtainable entries (`1,121` blocks + `440` non-block items). **282** registered IDs are intentionally excluded:
  - **157** world-only block states without matching item IDs (potted plants, wall signs/banners/torches/heads/coral fans, candle cakes, crops/stems, fluids, portals, `redstone_wire`, `tripwire`, etc.).
  - **33** survival-unobtainable block items (command/structure/jigsaw/test blocks, `air`, `barrier`, `light`, `bedrock`, `end_portal_frame`, `spawner`, `trial_spawner`, `vault`, `reinforced_deepslate`, `budding_amethyst`, `chorus_plant`, `farmland`, `dirt_path`, `frogspawn`, `suspicious_sand`/`gravel`, 7 `infested_*` blocks, `petrified_oak_slab`, `player_head`).
  - **92** survival-unobtainable non-block items (`89` `*_spawn_egg` items, `command_block_minecart`, `debug_stick`, `knowledge_book`).
- **`data/minecraft_recipes.csv`** contains crafting-grid recipes only (`shaped`, `shapeless`, `special`). Smelting, blasting, smoking, campfire cooking, stonecutting, and smithing live in [`data/minecraft_non_crafting_recipes.csv`](./data/minecraft_non_crafting_recipes.csv).
- **`data/minecraft_villager_trades.csv`** covers all 13 trading villager professions plus `wandering_trader` (`nitwit` and `none` have no workstation or trades).
- **`data/minecraft_entities.csv`** covers **all 163** entities (filter `survival_possible == "true"` for 153 survival-encounterable entities, or `category == "mob"` for the 91 living mobs).

---

## 6. Data Sources & Copyright Notice

- **Game Data References:**
  - [misode/mcmeta](https://github.com/misode/mcmeta) (`26.4.1-summary` & `26.4.1-assets-json`): registries, recipes, brewing recipes, loot tables, item components, enchantments, villager trades & trade sets, advancements, armor trims, tags, biomes, structures, localization, and the Brigadier command tree.
  - [PrismarineJS/minecraft-data](https://github.com/PrismarineJS/minecraft-data) (`26.1/entities.json`): entity hitbox dimensions (`width`, `height`) for 157 entities.
  - Public 26.2–26.4 community documentation for descriptive summaries and newest entity/biome details (`frostbite`, `ice_ball`, `sulfur_cube`, `cushion`, `dappled_forest`, `ice_caves`, `sulfur_caves`, `freezing`, `breath_of_the_nautilus`).
- **Copyright & Assets Disclaimer:**
  - *"Minecraft"* and all Minecraft game assets, textures, names, and data structures are trademarks and copyrighted property of **Mojang Studios / Microsoft**.
  - This repository **does not redistribute** any `.png` textures or `.jar` game files. Before pushing any fork to GitHub, verify that `assets/` and `data/data.js` remain excluded by [`.gitignore`](./.gitignore) (`git status` should not show them).
  - Documentation, scripts, and original formatting in this repository are provided strictly as an unofficial community reference and personal encyclopedia tool.
