# Minecraft Tools, Weapons, Armor & Safety Gear (Java Edition 26.4 / 26.4.1)

Complete reference for every **tool**, **weapon**, **player/mount armor piece**, and **safety/survival item**, including exact durability, armor, toughness, knockback resistance, enchantability, and combat stats sourced directly from `misode/mcmeta` (`26.4.1-summary/item_components/data.min.json`).

> **Note on Attack Stats:** Damage and speed below show **total effective player values** (`player base 1.0 + modifier` for damage; `player base 4.0 + modifier` for attack speed). Full hearts = `damage ÷ 2`.

---

## 1. Tool Material Tiers (All 7 Tiers)

| Tier | Durability | Enchantability | Repair Item Tag | Key Notes |
| --- | ---: | ---: | --- | --- |
| **Wood** (`wooden_*`) | 59 | 15 | `#minecraft:wooden_tool_materials` | Starter tier; usable as furnace fuel |
| **Stone** (`stone_*`) | 131 | 5 | `#minecraft:stone_tool_materials` | Fast early upgrade; mines iron/copper/lapis |
| **Copper** (`copper_*`) | 190 | 13 | `#minecraft:copper_tool_materials` | Bridges stone & iron; cheap to mass-craft |
| **Iron** (`iron_*`) | 250 | 14 | `#minecraft:iron_tool_materials` | Mines diamond, emerald, gold, redstone |
| **Gold** (`golden_*`) | 32 | 22 | `#minecraft:gold_tool_materials` | Fastest base mining speed & highest enchantability, lowest durability |
| **Diamond** (`diamond_*`) | 1,561 | 10 | `#minecraft:diamond_tool_materials` | Mines obsidian, ancient debris, reinforced blocks |
| **Netherite** (`netherite_*`) | 2,031 | 15 | `#minecraft:netherite_tool_materials` | Upgraded via Smithing Table; **fire/lava-proof** when dropped |

---

## 2. Gathering & Farming Tools

### 2.1 Pickaxes (`*_pickaxe`)
- **Primary Use:** Mining stone, ores, deepslate, bricks, terracotta, concrete, furnaces, obsidian (diamond+), ancient debris (diamond+), and metallic blocks.
- **Key Enchantments:** `efficiency`, `unbreaking`, `mending`, `fortune` *(or `silk_touch`)*.

| Item ID | Durability | Attack Damage | Attack Speed |
| --- | ---: | ---: | ---: |
| `wooden_pickaxe` | 59 | 2.0 | 1.2 |
| `stone_pickaxe` | 131 | 3.0 | 1.2 |
| `copper_pickaxe` | 190 | 3.0 | 1.2 |
| `iron_pickaxe` | 250 | 4.0 | 1.2 |
| `golden_pickaxe` | 32 | 2.0 | 1.2 |
| `diamond_pickaxe` | 1,561 | 5.0 | 1.2 |
| `netherite_pickaxe` | 2,031 | 6.0 | 1.2 |

### 2.2 Axes (`*_axe`)
- **Primary Use:** Chopping logs/planks/wooden blocks, **stripping logs** (right-click), **scraping oxidation/wax** off copper blocks (right-click), heavy high-damage melee attacks, and **disabling enemy shields** (5 seconds).
- **Key Enchantments:** `efficiency`, `unbreaking`, `mending`, `sharpness`/`smite`/`bane_of_arthropods`, `silk_touch`/`fortune`.

| Item ID | Durability | Attack Damage | Attack Speed |
| --- | ---: | ---: | ---: |
| `wooden_axe` | 59 | 7.0 | 0.8 |
| `stone_axe` | 131 | 9.0 | 0.8 |
| `copper_axe` | 190 | 9.0 | 0.8 |
| `iron_axe` | 250 | 9.0 | 0.9 |
| `golden_axe` | 32 | 7.0 | 1.0 |
| `diamond_axe` | 1,561 | 9.0 | 1.0 |
| `netherite_axe` | 2,031 | 10.0 | 1.0 |

### 2.3 Shovels (`*_shovel`)
- **Primary Use:** Digging dirt, sand, gravel, clay, mud, soul sand/soil, snow, concrete powder; creating **`dirt_path`** (right-click grass/dirt); extinguishing **campfires** (right-click).
- **Key Enchantments:** `efficiency`, `unbreaking`, `mending`, `silk_touch`/`fortune`.

| Item ID | Durability | Attack Damage | Attack Speed |
| --- | ---: | ---: | ---: |
| `wooden_shovel` | 59 | 2.5 | 1.0 |
| `stone_shovel` | 131 | 3.5 | 1.0 |
| `copper_shovel` | 190 | 3.5 | 1.0 |
| `iron_shovel` | 250 | 4.5 | 1.0 |
| `golden_shovel` | 32 | 2.5 | 1.0 |
| `diamond_shovel` | 1,561 | 5.5 | 1.0 |
| `netherite_shovel` | 2,031 | 6.5 | 1.0 |

### 2.4 Hoes (`*_hoe`)
- **Primary Use:** Tilling dirt/grass into **`farmland`**, converting `coarse_dirt` → `dirt` and `rooted_dirt` → `dirt` (+ drops `hanging_roots`), and fast harvesting of **leaves, hay bales, moss, sculk, sponge, nether wart blocks, and shroomlights**.
- **Key Enchantments:** `efficiency`, `unbreaking`, `mending`, `silk_touch`/`fortune`.

| Item ID | Durability | Attack Damage | Attack Speed |
| --- | ---: | ---: | ---: |
| `wooden_hoe` | 59 | 1.0 | 1.0 |
| `stone_hoe` | 131 | 1.0 | 2.0 |
| `copper_hoe` | 190 | 1.0 | 2.0 |
| `iron_hoe` | 250 | 1.0 | 3.0 |
| `golden_hoe` | 32 | 1.0 | 1.0 |
| `diamond_hoe` | 1,561 | 1.0 | 4.0 |
| `netherite_hoe` | 2,031 | 1.0 | 4.0 |

---

## 3. Weapons

### 3.1 Swords (`*_sword`)
- **Primary Use:** Fast balanced melee combat with **sweeping attacks** (hits multiple nearby targets), fast breaking of **cobwebs** and **bamboo**, and harvesting mob loot with `looting`.
- **Key Enchantments:** `sharpness`/`smite`/`bane_of_arthropods`, `looting`, `sweeping_edge`, `fire_aspect`, `knockback`, `unbreaking`, `mending`.

| Item ID | Durability | Attack Damage | Attack Speed |
| --- | ---: | ---: | ---: |
| `wooden_sword` | 59 | 4.0 | 1.6 |
| `stone_sword` | 131 | 5.0 | 1.6 |
| `copper_sword` | 190 | 5.0 | 1.6 |
| `iron_sword` | 250 | 6.0 | 1.6 |
| `golden_sword` | 32 | 4.0 | 1.6 |
| `diamond_sword` | 1,561 | 7.0 | 1.6 |
| `netherite_sword` | 2,031 | 8.0 | 1.6 |

### 3.2 Spears (`*_spear`) *(Mounts of Mayhem / 26.x)*
- **Primary Use:** Extended-reach **jab / piercing melee weapon** and **mounted/velocity charge attacks** (great while riding horses, camels, nautiluses, or flying). Pairs uniquely with the **`lunge`** enchantment (forward dash impulse on piercing attack).
- **Key Enchantments:** `lunge`, `sharpness`/`smite`/`bane_of_arthropods`, `looting`, `fire_aspect`, `knockback`, `unbreaking`, `mending`.

| Item ID | Durability | Base Attack Damage | Attack Speed |
| --- | ---: | ---: | ---: |
| `wooden_spear` | 59 | 1.0 | 1.54 |
| `stone_spear` | 131 | 2.0 | 1.33 |
| `copper_spear` | 190 | 2.0 | 1.18 |
| `iron_spear` | 250 | 3.0 | 1.05 |
| `golden_spear` | 32 | 1.0 | 1.05 |
| `diamond_spear` | 1,561 | 4.0 | 0.95 |
| `netherite_spear` | 2,031 | 5.0 | 0.87 |

### 3.3 Special & Ranged Weapons

| Item ID | Durability | Base Damage | Attack Speed | Primary Uses & Special Mechanics |
| --- | ---: | ---: | ---: | --- |
| `mace` | 500 | 6.0 | 0.6 | Crafted from `heavy_core` + `breeze_rod`. **Smash attack** negates fall damage & deals massive bonus damage scaling with fall distance; supports `density`, `breach`, and `wind_burst`. |
| `trident` | 250 | 9.0 | 1.1 | Dropped by drowned. Works as both melee and **throwable** weapon; supports `loyalty`, `channeling` (summons lightning in thunderstorms), `riptide` (dash in water/rain), and `impaling`. |
| `bow` | 384 | 1–10 (charged) | — | Fires `arrow`, `spectral_arrow`, and `tipped_arrow`; supports `power`, `punch`, `flame`, `infinity` *(or `mending`)*. |
| `crossbow` | 465 | 6–11 / firework | — | Pre-loadable ranged weapon; fires arrows **and `firework_rocket`s**; supports `quick_charge`, `multishot` *(or `piercing`)*. |

---

## 4. Utility, Exploration & Interaction Tools

| Item ID | Durability | Uses |
| --- | ---: | --- |
| `flint_and_steel` | 64 | Ignites **Nether portals**, **TNT**, **campfires**, **candles**, **creepers**, and sets fire to blocks. |
| `shears` | 238 | Shears **sheep** (wool), **mooshrooms**, **snow golems**, **sulfur cubes** (ejects held block safely), **copper golems** (optional), **bee nests** (honeycomb); harvests **leaves, vines, tall grass, ferns, glow lichen, cobwebs, pumpkin carving**, and disables tripwires without triggering. |
| `fishing_rod` | 64 | Fishes food, treasure (enchanted books, saddles, bows, nautilus shells), and junk; hooks/pulls entities and mobs. |
| `brush` | 64 | Archaeology tool for **`suspicious_sand`** and **`suspicious_gravel`** (pottery sherds, sniffer eggs, armor trims); brushes **armadillos** for **`armadillo_scute`**. |
| `spyglass` | Unlimited | Telescopic zoom for scouting biomes, structures, and distant mobs. |
| `compass` | Unlimited | Points to world spawn — or a linked **`lodestone`** (works in all dimensions when linked). |
| `recovery_compass` | Unlimited | Points to the player's **last death location** (crafted with `echo_shard`s from Ancient Cities). |
| `clock` | Unlimited | Shows Overworld day/night cycle (spins randomly in Nether and End). |
| `carrot_on_a_stick` | 25 | Steers and boosts **pigs** while saddled. |
| `warped_fungus_on_a_stick` | 100 | Steers and boosts **striders** across lava while saddled. |
| `lead` | Consumable/reusable | Leashes passive mobs, boats, happy ghasts, and utility mobs for transport or tying to fences. |
| `name_tag` | Single-use | Names mobs via anvil (prevents despawning; unlocks Easter eggs like `Dinnerbone`/`jeb_`/`Toast`). |
| `saddle` | Unlimited | Equips **horses, donkeys, mules, pigs, striders, camels, camel husks, nautiluses, zombie nautiluses** for riding. |
| `*_harness` (16 colors) | Unlimited | Equips **Happy Ghasts** for 4-player sky transport. |
| `bundle` / `*_bundle` | Unlimited | Stores up to 64 total mixed small items (1 stack equivalent) in one inventory slot. |
| `goat_horn` | Unlimited | Plays one of 8 loud call sounds heard over long distances. |
| `bucket` | Unlimited | Collects water, lava, powder snow, milk, aquatic mobs (cod/salmon/pufferfish/tropical fish/axolotl/tadpole), and **sulfur cubes**. |
| `firework_rocket` | Consumable | Propels **Elytra** flight; ammo for **crossbows**; cosmetic explosions. |
| `wind_charge` | Consumable | Knocks back mobs, launches players (**wind-jumping**), and toggles buttons/doors/levers/trapdoors from range. |
| `ender_pearl` | Consumable | Short-range teleportation (costs 5 HP fall-type damage); keeps chunks briefly loaded for pearl stasis chambers. |

---

## 5. Player Armor Sets & Special Pieces

> **Max player armor bar = 20 points.** Toughness reduces armor penetration from high-damage hits; Knockback Resistance (`0.1` per netherite piece = `0.4` full set) resists knockback.

### 5.1 Armor Set Totals Overview

| Material | Total Armor | Total Toughness | Total KB Res. | Enchantability | Repair Tag | Special Survival Trait |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| **Leather** | 7 | 0 | 0 | 15 | `#minecraft:repairs_leather_armor` | Dyeable; **boots prevent sinking in powder snow** & stop freezing |
| **Copper** | 10 | 0 | 0 | 8 | `#minecraft:repairs_copper_armor` | Affordable early-game metal armor between leather & iron |
| **Chainmail** | 12 | 0 | 0 | 12 | `#minecraft:repairs_chain_armor` | Uncraftable (trades/mob drops/chests) |
| **Gold** | 11 | 0 | 0 | 25 | `#minecraft:repairs_gold_armor` | **Pacifies Piglins** in the Nether (any 1 piece suffices) |
| **Iron** | 15 | 0 | 0 | 9 | `#minecraft:repairs_iron_armor` | Standard mid-game workhorse armor |
| **Diamond** | 20 | 8 | 0 | 10 | `#minecraft:repairs_diamond_armor` | Full 20 armor bar + toughness |
| **Netherite** | 20 | 12 | 0.4 (40%) | 15 | `#minecraft:repairs_netherite_armor` | Fire/lava-proof dropped items; highest toughness & KB resistance |

### 5.2 Individual Player Armor Pieces

| Item ID | Slot | Durability | Armor | Toughness | KB Res. | Enchantability |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| `leather_helmet` | Head | 55 | 1 | 0 | 0 | 15 |
| `leather_chestplate` | Chest | 80 | 3 | 0 | 0 | 15 |
| `leather_leggings` | Legs | 75 | 2 | 0 | 0 | 15 |
| `leather_boots` | Feet | 65 | 1 | 0 | 0 | 15 |
| `copper_helmet` | Head | 121 | 2 | 0 | 0 | 8 |
| `copper_chestplate` | Chest | 176 | 4 | 0 | 0 | 8 |
| `copper_leggings` | Legs | 165 | 3 | 0 | 0 | 8 |
| `copper_boots` | Feet | 143 | 1 | 0 | 0 | 8 |
| `chainmail_helmet` | Head | 165 | 2 | 0 | 0 | 12 |
| `chainmail_chestplate` | Chest | 240 | 5 | 0 | 0 | 12 |
| `chainmail_leggings` | Legs | 225 | 4 | 0 | 0 | 12 |
| `chainmail_boots` | Feet | 195 | 1 | 0 | 0 | 12 |
| `golden_helmet` | Head | 77 | 2 | 0 | 0 | 25 |
| `golden_chestplate` | Chest | 112 | 5 | 0 | 0 | 25 |
| `golden_leggings` | Legs | 105 | 3 | 0 | 0 | 25 |
| `golden_boots` | Feet | 91 | 1 | 0 | 0 | 25 |
| `iron_helmet` | Head | 165 | 2 | 0 | 0 | 9 |
| `iron_chestplate` | Chest | 240 | 6 | 0 | 0 | 9 |
| `iron_leggings` | Legs | 225 | 5 | 0 | 0 | 9 |
| `iron_boots` | Feet | 195 | 2 | 0 | 0 | 9 |
| `diamond_helmet` | Head | 363 | 3 | 2 | 0 | 10 |
| `diamond_chestplate` | Chest | 528 | 8 | 2 | 0 | 10 |
| `diamond_leggings` | Legs | 495 | 6 | 2 | 0 | 10 |
| `diamond_boots` | Feet | 429 | 3 | 2 | 0 | 10 |
| `netherite_helmet` | Head | 407 | 3 | 3 | 0.1 | 15 |
| `netherite_chestplate` | Chest | 592 | 8 | 3 | 0.1 | 15 |
| `netherite_leggings` | Legs | 555 | 6 | 3 | 0.1 | 15 |
| `netherite_boots` | Feet | 481 | 3 | 3 | 0.1 | 15 |
| `turtle_helmet` | Head | 275 | 2 | 0 | 0 | 9 |

- **`turtle_helmet` special effect:** Grants **10 seconds of Water Breathing** while on land/entering water (crafted from 5 `turtle_scute`).

---

## 6. Mount & Companion Armor

### 6.1 Horse Armor (`*_horse_armor` — unlimited durability)
| Item ID | Armor | Toughness | KB Res. | Notes |
| --- | ---: | ---: | ---: | --- |
| `leather_horse_armor` | 3 | 0 | 0 | Craftable & dyeable; prevents freezing in powder snow |
| `copper_horse_armor` | 4 | 0 | 0 | Early-game metal horse armor |
| `iron_horse_armor` | 5 | 0 | 0 | Mid-tier protection |
| `golden_horse_armor` | 7 | 0 | 0 | Strong mid-high protection |
| `diamond_horse_armor` | 11 | 2 | 0 | High protection & toughness |
| `netherite_horse_armor` | 19 | 3 | 0.1 | Upgraded via Smithing Table; maximum mount defense |

### 6.2 Nautilus Armor (`*_nautilus_armor` — unlimited durability)
Equippable on tamed **Nautilus** and **Zombie Nautilus** underwater mounts.

| Item ID | Armor | Toughness | KB Res. |
| --- | ---: | ---: | ---: |
| `copper_nautilus_armor` | 4 | 0 | 0 |
| `iron_nautilus_armor` | 5 | 0 | 0 |
| `golden_nautilus_armor` | 7 | 0 | 0 |
| `diamond_nautilus_armor` | 11 | 2 | 0 |
| `netherite_nautilus_armor` | 19 | 3 | 0.1 |

### 6.3 Wolf Armor (`wolf_armor`)
| Item ID | Durability | Armor | Repair Item | Special Mechanics |
| --- | ---: | ---: | --- | --- |
| `wolf_armor` | 64 | 11 | `armadillo_scute` | Absorbs **all** damage (except bypasses like void/starvation/magic/poison) until it cracks and breaks; dyeable; remove safely with `shears`. |

---

## 7. Safety, Defense & Emergency Survival Pieces

| Item ID | Slot / Type | Durability | Primary Safety / Survival Use |
| --- | --- | ---: | --- |
| `shield` | Offhand / Mainhand | 336 | Blocks **100%** of directional melee and arrow/trident damage + creeper/explosion knockback (disabled 5s by axes); customizable with banners. |
| `totem_of_undying` | Offhand / Mainhand | Single-use | **Prevents fatal damage**: restores 1 HP and grants Regeneration II (45s), Fire Resistance (40s), and Absorption II (5s); clears existing effects. |
| `elytra` | Chest | 432 | Enables gliding flight (boost with `firework_rocket`s). Repaired with `phantom_membrane` (supports `unbreaking` + `mending`; **never fully breaks** at 1 durability, becomes unusable until repaired). |
| `carved_pumpkin` | Head | Unlimited | **Prevents Endermen from aggroing** when looked at (at the cost of a pumpkin overlay HUD). |
| `leather_boots` | Feet | 65 | Lets you **walk on top of powder snow** without sinking or freezing (can also pair with any other armor piece). |
| `golden_*` (any 1 piece) | Armor | 77–112 | **Prevents Piglins** from attacking on sight in the Nether. |
| `turtle_helmet` | Head | 275 | Extends underwater breathing timer by 10 seconds before bubbles start dropping. |
| `water_bucket` | Hotbar | Unlimited | **MLG fall-damage cancel**, extinguishes fire, pushes mobs back, creates safe lava-crossing obsidian paths, blocks Enderman aggro. |
| `powder_snow_bucket` | Hotbar | Unlimited | **MLG fall cancel that works inside the Nether** (where water evaporates!). |
| `milk_bucket` | Hotbar | Reusable bucket | **Instantly removes all active status effects** (Poison, Wither, Mining Fatigue, Freezing, Blindness, Darkness, Bad Omen, etc.). |
| `hay_block` | Hotbar | Reusable | Reduces fall damage by **80%** when landed on (works in Nether too). |
| `slime_block` | Hotbar | Reusable | Completely **negates fall damage** and bounces player (fails if holding Sneak!). |
| `cobweb` | Hotbar | Reusable | Negates fall damage and slows falls cleanly in any dimension. |
| `golden_apple` | Food | Consumable | Grants Regeneration II (5s) + Absorption I (2m); **cures zombie villagers** (with Weakness). |
| `enchanted_golden_apple` | Food | Consumable | Emergency lifesaver: Regeneration II (20s), Resistance I (5m), Fire Resistance I (5m), Absorption IV (2m). |
| `chorus_fruit` | Food | Consumable | Randomly teleports you out of traps/obsidian/cobwebs/fall situations (works while falling!). |
| `scaffolding` | Block | Reusable | Fast safe vertical climbing/building; prevents fall damage when landing while holding Sneak or descending inside. |
| `lodestone` | Block | Permanent | Links compasses in Overworld, Nether, and End so you never get lost. |
| `respawn_anchor` | Block | 4 charges (glowstone) | Sets your respawn point in the **Nether** *(explodes if used in Overworld/End!)*. |
| `*_bed` (16 colors) | Block | Permanent | Skips night, prevents **Phantoms**, sets respawn point in the **Overworld** *(explodes if used in Nether/End!)*. |
