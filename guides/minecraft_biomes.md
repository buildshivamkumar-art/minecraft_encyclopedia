# Minecraft Biomes Guide (Java Edition 26.4 / 26.4.1)

Complete reference for all **68** registered `minecraft:worldgen/biome` entries, grouped by **dimension → biome family → subtypes**, with exact climate values (`temperature`, `downfall`, `has_precipitation`) and structure eligibility sourced from `misode/mcmeta` (`26.4.1-summary`).

> **Note on Common Structures:** In the Overworld, `stronghold`, `mineshaft`, `trial_chambers`, and `ruined_portal_standard` can generate beneath nearly every biome (with `mineshaft_mesa` replacing `mineshaft` in Badlands, and `deep_dark` excluding `mineshaft`/`trial_chambers`/`ruined_portal`). Each biome entry below lists its **notable/surface/exclusive structures** (including `abandoned_camp`, added across 18 biomes in 26.3).
>
> **Legend:** `T` = temperature | `D` = downfall | `P` = precipitation (`true`/`false`)

---

## Quick Index (68 Biomes)

| Dimension | Families | Count |
| --- | --- | ---: |
| Overworld | Forests & Woodlands (7), Plains & Meadows (5), Taigas (4), Jungles (3), Savannas (3), Badlands & Deserts (4), Swamps & Mushroom (3), Mountains, Peaks & Windswept (9), Rivers & Shores (5), Oceans (9), Cave Biomes (5) | 57 |
| Nether | Nether Wastes, Soul Sand Valley, Crimson Forest, Warped Forest, Basalt Deltas | 5 |
| The End | The End, End Highlands, End Midlands, Small End Islands, End Barrens | 5 |
| Technical | The Void | 1 |
| **Total** | | **68** |

---

## 1. Overworld Biomes (57)

### 1.1 Forests & Woodlands (7)

#### **Forest** (`forest`)
- **Climate:** `T=0.7` | `D=0.8` | `P=true`
- **Notable Structures:** `abandoned_camp`
- **Special Blocks & Features:** Oak and birch trees, fallen logs, leaf litter, wildflowers, lily of the valley, rose bushes, peonies, lilacs.
- **Mobs:** Temperate farm animals, wolves (`woods` variant), bees.
- **Special Notes:** One of the best early-game biomes for wood, flowers, and easy access to Abandoned Camps.

##### Subtype: **Flower Forest** (`flower_forest`)
- **Climate:** `T=0.7` | `D=0.8` | `P=true`
- **Notable Structures:** `abandoned_camp`
- **Special Blocks & Features:** Nearly every non-swamp/non-wither flower (allium, tulip colors, azure bluet, cornflower, oxeye daisy, lily of the valley, poppy, dandelion, lilac, rose bush, peony) distributed in deterministic noise gradients.
- **Mobs:** Rabbits (`flower_forest` mix), bees, sheep, temperate farm animals.
- **Special Notes:** Best biome for dyeing farms and honey/bee setups (high bee nest spawn rate on oak/birch trees).

#### **Birch Forest** (`birch_forest`)
- **Climate:** `T=0.6` | `D=0.6` | `P=true`
- **Notable Structures:** `abandoned_camp`
- **Special Blocks & Features:** Exclusively birch trees, wildflowers, leaf litter, fallen birch logs, bee nests.
- **Mobs:** Temperate farm animals, wolves.

##### Subtype: **Old Growth Birch Forest** (`old_growth_birch_forest`)
- **Climate:** `T=0.6` | `D=0.6` | `P=true`
- **Notable Structures:** `trail_ruins`, `abandoned_camp`
- **Special Blocks & Features:** Extra-tall birch trees (up to ~14 blocks high), wildflowers, fallen birch logs.
- **Mobs:** Same as Birch Forest.
- **Special Notes:** Supports **Trail Ruins** archaeology (pottery sherds, armor trim smithing templates, suspicious gravel).

#### **Dark Forest** (`dark_forest`)
- **Climate:** `T=0.7` | `D=0.8` | `P=true`
- **Notable Structures:** **`woodland_mansion`** (exclusive alongside `pale_garden`)
- **Special Blocks & Features:** Dense dark oak canopy (2×2 trunks), giant red and brown mushrooms, heavy shade allowing daytime hostile mob spawns under trees, leaf litter.
- **Mobs:** Vindicators, Evokers (drop **Totem of Undying**), and Allays inside Woodland Mansions.
- **Special Notes:** Only biome (besides `pale_garden`) that can generate **Woodland Mansions**.

#### **Pale Garden** (`pale_garden`)
- **Climate:** `T=0.7` | `D=0.8` | `P=true`
- **Notable Structures:** `woodland_mansion`, `abandoned_camp`
- **Special Blocks & Features:** **Pale oak** trees (full pale wood set), **pale moss blocks**, **pale moss carpets**, **pale hanging moss**, **eyeblossoms** (open at night / closed by day), **creaking hearts**, **resin clumps**. Desaturated gray sky/fog/grass palette.
- **Mobs:** **Creaking** (spawns at night from active Creaking Hearts; invulnerable until the heart is broken). **No passive animal spawns.**
- **Special Notes:** Hitting a heart-bound Creaking exudes resin onto nearby pale oak logs; mining Creaking Hearts directly requires Silk Touch.

#### **Dappled Forest** (`dappled_forest`) *(Wilderness Bound — 26.3)*
- **Climate:** `T=0.6` | `D=0.6` | `P=true`
- **Notable Structures:** **`abandoned_camp`** (primary biome for camps)
- **Special Blocks & Features:** **Poplar trees** (full poplar wood set; canopies in **red**, **orange**, and **yellow** leaves), **shelf mushrooms** (small & large, grow on trunks/logs), **red shrubs**, heavy leaf litter, warm autumn foliage & falling-leaf particles.
- **Mobs:** Peaceful exploration-focused forest atmosphere.
- **Special Loot & Items:** **Abandoned Camps** contain **cushions**, **straw beds** (single-use sleep without resetting spawn), and **abandoned camp maps**.

---

### 1.2 Plains & Meadows (5)

#### **Plains** (`plains`)
- **Climate:** `T=0.8` | `D=0.4` | `P=true`
- **Notable Structures:** `village_plains`, `pillager_outpost`
- **Special Blocks & Features:** Wide flat terrain, sparse oak trees with bee nests, tulips/cornflowers/oxeye daisies/azure bluets, short/tall grass.
- **Mobs:** **Horses**, **donkeys**, temperate farm animals, bees.
- **Special Notes:** Ideal flat building terrain and easiest access to Plains Villages (can contain blacksmiths and armor/tool loot).

##### Subtype: **Sunflower Plains** (`sunflower_plains`)
- **Climate:** `T=0.8` | `D=0.4` | `P=true`
- **Notable Structures:** Common Overworld underground structures only (no villages or outposts).
- **Special Blocks & Features:** Dense patches of **sunflowers** (always face East — natural compass & yellow dye farm).
- **Mobs:** Horses, donkeys, temperate farm animals.

#### **Snowy Plains** (`snowy_plains`)
- **Climate:** `T=0.0` | `D=0.5` | `P=true`
- **Notable Structures:** **`igloo`**, `village_snowy`, `pillager_outpost`
- **Special Blocks & Features:** Full snow cover, frozen water bodies, sparse spruce trees.
- **Mobs:** **Strays** (replace most skeletons; shoot Slowness arrows), **polar bears**, white/black-and-white **rabbits**, cold-variant farm animals.
- **Special Notes:** Igloo basements teach/offer a free golden apple + weakness potion to cure a zombie villager.

##### Subtype: **Ice Spikes** (`ice_spikes`)
- **Climate:** `T=0.0` | `D=0.5` | `P=true`
- **Notable Structures:** Common Overworld underground structures only.
- **Special Blocks & Features:** Towering **packed ice** spikes and arches resting on **snow blocks**.
- **Mobs:** Polar bears, strays, rabbits.
- **Special Notes:** Easiest surface source of massive quantities of **packed ice** (for Nether ice highways and packed ice bricks).

#### **Meadow** (`meadow`)
- **Climate:** `T=0.5` | `D=0.8` | `P=true`
- **Notable Structures:** `village_plains`, `pillager_outpost`, `abandoned_camp`
- **Special Blocks & Features:** High-altitude grassy plateaus with **wildflowers**, cornflowers, poppies, azure bluets, oxeye daisies, and lone oak/birch trees that **always** generate with a **bee nest**.
- **Mobs:** **Donkeys**, sheep, rabbits, bees.
- **Special Notes:** Generates adjacent to mountain slopes/peaks and commonly sits above **Ancient Cities** or **emerald ore** veins.

---

### 1.3 Taigas (4)

#### **Taiga** (`taiga`)
- **Climate:** `T=0.25` | `D=0.8` | `P=true`
- **Notable Structures:** `village_taiga`, `pillager_outpost`, `trail_ruins`, `abandoned_camp`
- **Special Blocks & Features:** **Spruce** trees, ferns, large ferns, **sweet berry bushes**, mossy cobblestone boulders (in old growth variants), **pumpkins**.
- **Mobs:** **Foxes** (red), **wolves** (`pale` variant), rabbits.

##### Subtype: **Snowy Taiga** (`snowy_taiga`)
- **Climate:** `T=-0.5` | `D=0.4` | `P=true`
- **Notable Structures:** **`igloo`**, `trail_ruins`, `abandoned_camp`
- **Special Blocks & Features:** Snow-covered spruce forest with sweet berry bushes and ferns.
- **Mobs:** **Snow foxes** (white), **wolves** (`ashen` variant), rabbits, cold-variant farm animals.

##### Subtype: **Old Growth Pine Taiga** (`old_growth_pine_taiga`)
- **Climate:** `T=0.3` | `D=0.8` | `P=true`
- **Notable Structures:** `trail_ruins`, `abandoned_camp`
- **Special Blocks & Features:** Giant 2×2 **pine-shaped spruce trees**, **podzol**, **coarse dirt**, **mossy cobblestone boulders**, dead bushes, ferns, large ferns, sweet berry bushes.
- **Mobs:** **Wolves** (`chestnut` variant), foxes, rabbits.

##### Subtype: **Old Growth Spruce Taiga** (`old_growth_spruce_taiga`)
- **Climate:** `T=0.25` | `D=0.8` | `P=true`
- **Notable Structures:** `trail_ruins`, `abandoned_camp`
- **Special Blocks & Features:** Giant 2×2 full-canopy **spruce trees**, **podzol**, **coarse dirt**, **mossy cobblestone boulders**, sweet berry bushes, ferns.
- **Mobs:** **Wolves** (`black` variant), foxes, rabbits.

---

### 1.4 Jungles (3)

#### **Jungle** (`jungle`)
- **Climate:** `T=0.95` | `D=0.9` | `P=true`
- **Notable Structures:** **`jungle_temple`**, `trail_ruins`
- **Special Blocks & Features:** Giant 2×2 **jungle trees**, **vines**, **cocoa beans**, **melons**, ferns, scattered bamboo.
- **Mobs:** **Parrots**, **ocelots**, **pandas**, warm-variant farm animals.
- **Special Notes:** Only place (with `bamboo_jungle`) for **Jungle Temples** (lever puzzle, dispenser traps, chest loot).

##### Subtype: **Sparse Jungle** (`sparse_jungle`)
- **Climate:** `T=0.95` | `D=0.8` | `P=true`
- **Notable Structures:** `abandoned_camp`
- **Special Blocks & Features:** Lighter tree density with smaller jungle trees, melons, vines, cocoa pods, and scattered bushes.
- **Mobs:** **Wolves** (`rusty` variant), parrots, ocelots, pandas.

##### Subtype: **Bamboo Jungle** (`bamboo_jungle`)
- **Climate:** `T=0.95` | `D=0.9` | `P=true`
- **Notable Structures:** `jungle_temple`, `abandoned_camp`
- **Special Blocks & Features:** Extremely dense **bamboo** stalks, **podzol** ground patches, giant jungle trees, cocoa beans, melons.
- **Mobs:** **Pandas** (much higher spawn rate — including brown/playful/weak variants), parrots, ocelots.
- **Special Notes:** Best source of bamboo (scaffolding, bamboo wood set, fuel, panda breeding).

---

### 1.5 Savannas (3)

#### **Savanna** (`savanna`)
- **Climate:** `T=2.0` | `D=0.0` | `P=false`
- **Notable Structures:** `village_savanna`, `pillager_outpost`, `abandoned_camp`
- **Special Blocks & Features:** **Acacia** trees (diagonal trunks), dry golden-brown grass, tall grass, **short dry grass** / **tall dry grass**, no rain.
- **Mobs:** **Armadillos** (drop armadillo scutes for **wolf armor**), **horses**, **llamas**, warm-variant farm animals.

##### Subtype: **Savanna Plateau** (`savanna_plateau`)
- **Climate:** `T=2.0` | `D=0.0` | `P=false`
- **Notable Structures:** `ruined_portal_mountain`
- **Special Blocks & Features:** Elevated flat-topped savanna plateaus, acacia trees, dry grass.
- **Mobs:** **Llamas**, **wolves** (`spotted` variant), armadillos, horses.

##### Subtype: **Windswept Savanna** (`windswept_savanna`)
- **Climate:** `T=2.0` | `D=0.0` | `P=false`
- **Notable Structures:** `ruined_portal_mountain`
- **Special Blocks & Features:** Extreme shattered mountains, overhangs, floating islands, **coarse dirt**, exposed **stone**, vibrant saturated green grass, acacia and occasional oak trees.
- **Mobs:** Llamas, armadillos, horses, warm-variant farm animals.

---

### 1.6 Badlands & Deserts (4)

#### **Desert** (`desert`)
- **Climate:** `T=2.0` | `D=0.0` | `P=false`
- **Notable Structures:** **`desert_pyramid`**, **`desert_well`** (feature with **suspicious sand**), `village_desert`, `pillager_outpost`
- **Special Blocks & Features:** **Sand**, **sandstone**, **cacti**, **cactus flowers**, **dead bushes**, **dry grass**, **sugar cane** along rivers, no rain.
- **Mobs:** **Husks** (replace most zombies; inflict Hunger, don't burn in sun), **Parched** (desert skeleton variant; shoots Weakness arrows, doesn't burn in sun), **Camel** (in desert villages), **Camel Husk** (undead mount ridden by Husk + Parched at night), gold **rabbits**, warm **frogs** (when raised there).
- **Special Loot:** **Desert Pyramids** contain **suspicious sand** (archaeology: pottery sherds, sniffer/loot items) + TNT trap chamber.

#### **Badlands** (`badlands`)
- **Climate:** `T=2.0` | `D=0.0` | `P=false`
- **Notable Structures:** **`mineshaft_mesa`** (surface-exposed oak mineshafts!), `ruined_portal_mountain`
- **Special Blocks & Features:** **Red sand**, **red sandstone**, layered **terracotta** (plain, orange, yellow, brown, white, light gray, red), cacti, dead bushes, **extra surface gold ore** (generates up to `Y=256`!).
- **Mobs:** **Armadillos**, **no passive farm animals** naturally (except in wooded badlands).
- **Special Notes:** Best Overworld biome for **gold mining** and bulk **terracotta** harvesting.

##### Subtype: **Wooded Badlands** (`wooded_badlands`)
- **Climate:** `T=2.0` | `D=0.0` | `P=false`
- **Notable Structures:** `mineshaft_mesa`, `abandoned_camp`
- **Special Blocks & Features:** Terracotta plateaus capped with **grass blocks**, **coarse dirt**, and **oak trees**.
- **Mobs:** **Wolves** (`striped` variant), armadillos.

##### Subtype: **Eroded Badlands** (`eroded_badlands`)
- **Climate:** `T=2.0` | `D=0.0` | `P=false`
- **Notable Structures:** `mineshaft_mesa`
- **Special Blocks & Features:** Dramatic tall **terracotta spires/hoodoos** rising out of red sand and layered canyon floors.
- **Mobs:** Armadillos (no passive farm animals).

---

### 1.7 Swamps & Mushroom (3)

#### **Swamp** (`swamp`)
- **Climate:** `T=0.8` | `D=0.9` | `P=true`
- **Notable Structures:** **`swamp_hut`** (witch hut), `ruined_portal_swamp`, `abandoned_camp`
- **Special Blocks & Features:** Shallow murky water, **lily pads**, **blue orchids** (exclusive to swamp), **vine-covered oak trees**, **firefly bushes**, **clay**, sugar cane, mushrooms, **huge fossils** underground.
- **Mobs:** **Slimes** (spawn on the surface at night based on moon phase), **temperate frogs** (orange), **witches** & **black cats** at Swamp Huts, **bogged** (poison-arrow skeleton variant).
- **Special Notes:** **Swamp villagers** exist via breeding/curing here (only way to get swamp villager trades/outfit!).

#### **Mangrove Swamp** (`mangrove_swamp`)
- **Climate:** `T=0.8` | `D=0.9` | `P=true`
- **Notable Structures:** `ruined_portal_swamp`
- **Special Blocks & Features:** **Mud** (entire surface layer!), **mangrove trees** (full mangrove wood set), **mangrove roots**, **muddy mangrove roots**, **mangrove propagules**, moss carpets, vines, lily pads, firefly bushes.
- **Mobs:** **Warm frogs** (white), **slimes**, **bogged**, **tropical fish** (in shallow muddy pools), bees.
- **Special Notes:** No grass/dirt surface or normal farm animals — pure mud and mangrove habitat.

#### **Mushroom Fields** (`mushroom_fields`)
- **Climate:** `T=0.9` | `D=1.0` | `P=true`
- **Notable Structures:** Common Overworld underground structures only (island rarely touches others).
- **Special Blocks & Features:** **Mycelium** (covers the entire island), **huge red and brown mushrooms**, small mushrooms.
- **Mobs:** **Mooshrooms** (red — lightning converts them to **brown mooshrooms**!). **Zero natural hostile mob spawns** (both surface and underground caves inside the biome, except spawners/trial chambers).
- **Special Notes:** Safest biome in Minecraft for mega-bases.

---

### 1.8 Mountains, Peaks & Windswept (9)

#### **Windswept Hills** (`windswept_hills`)
- **Climate:** `T=0.2` | `D=0.3` | `P=true`
- **Notable Structures:** `ruined_portal_mountain`
- **Special Blocks & Features:** Steep rocky cliffs, waterfalls, **emerald ore** (generates in mountain biomes), sparse oak and spruce trees, occasional snow at higher altitudes.
- **Mobs:** **Llamas**, cold-variant farm animals.
- **Special Notes:** Mountain biomes (`windswept_*`, `grove`, `snowy_slopes`, `*_peaks`, `meadow`, `cherry_grove`) contain **infested stone** blobs and **emerald ore**.

##### Subtype: **Windswept Gravelly Hills** (`windswept_gravelly_hills`)
- **Climate:** `T=0.2` | `D=0.3` | `P=true`
- **Notable Structures:** `ruined_portal_mountain`
- **Special Blocks & Features:** Massive stretches of exposed **gravel** instead of grass/stone, plus sparse spruce/oak trees and emerald ore.
- **Mobs:** Llamas, cold-variant farm animals.

##### Subtype: **Windswept Forest** (`windswept_forest`)
- **Climate:** `T=0.2` | `D=0.3` | `P=true`
- **Notable Structures:** `abandoned_camp`, `ruined_portal_mountain`
- **Special Blocks & Features:** Steep windswept terrain densely forested with oak and spruce trees, plus emerald ore.
- **Mobs:** Llamas, cold-variant farm animals.

#### **Grove** (`grove`)
- **Climate:** `T=-0.2` | `D=0.8` | `P=true`
- **Notable Structures:** `pillager_outpost`
- **Special Blocks & Features:** High-altitude **snow-covered spruce forest** with **powder snow** traps, snow blocks, and emerald ore.
- **Mobs:** **Wolves** (`snowy` variant), **rabbits**, **foxes** (snow), strays.
- **Special Notes:** Great biome for finding **powder snow** in bulk without climbing naked slopes.

#### **Cherry Grove** (`cherry_grove`)
- **Climate:** `T=0.5` | `D=0.8` | `P=true`
- **Notable Structures:** `pillager_outpost`, `abandoned_camp`, `ruined_portal_mountain`
- **Special Blocks & Features:** **Cherry blossom trees** (full cherry wood set), **pink petals** covering the grass, falling pink leaf particles, bee nests, emerald ore.
- **Mobs:** **Pigs**, **sheep**, **rabbits**, **bees**.

#### **Snowy Slopes** (`snowy_slopes`)
- **Climate:** `T=-0.3` | `D=0.9` | `P=true`
- **Notable Structures:** **`igloo`**, `pillager_outpost`, `ruined_portal_mountain`
- **Special Blocks & Features:** Steep snowy mountain faces with deep **powder snow** patches, snow blocks, emerald ore.
- **Mobs:** **Goats** (primary biome for goat horns & milk), **rabbits**, **strays**.

#### **Jagged Peaks** (`jagged_peaks`)
- **Climate:** `T=-0.7` | `D=0.9` | `P=true`
- **Notable Structures:** `pillager_outpost`, `ruined_portal_mountain`
- **Special Blocks & Features:** Tallest razor-sharp peaks in Minecraft (can approach `Y=256+`), **snow blocks**, **stone**, **emerald ore**.
- **Mobs:** **Goats**.

#### **Frozen Peaks** (`frozen_peaks`)
- **Climate:** `T=-0.7` | `D=0.9` | `P=true`
- **Notable Structures:** `pillager_outpost`, `ruined_portal_mountain`
- **Special Blocks & Features:** Smooth glacier peaks made of **packed ice**, **ice**, **snow blocks**, and **emerald ore**.
- **Mobs:** **Goats**.

#### **Stony Peaks** (`stony_peaks`)
- **Climate:** `T=1.0` | `D=0.3` | `P=true`
- **Notable Structures:** `pillager_outpost`, `ruined_portal_mountain`
- **Special Blocks & Features:** Warm-climate rocky peaks featuring massive **calcite** strips (only surface biome with calcite!), **stone**, **gravel**, and **emerald ore**.
- **Mobs:** Warm-variant ambient/hostile spawns (no snow/powder snow).

---

### 1.9 Rivers & Shores (5)

#### **River** (`river`)
- **Climate:** `T=0.5` | `D=0.5` | `P=true`
- **Notable Structures:** Common Overworld underground structures only.
- **Special Blocks & Features:** Flowing water channels dividing biomes; **sand**, **gravel**, **clay**, **seagrass**, **sugar cane** on banks.
- **Mobs:** **Salmon**, **squid**, **drowned** (higher spawn rate than oceans — great for **trident** farming!).

##### Subtype: **Frozen River** (`frozen_river`)
- **Climate:** `T=0.0` | `D=0.5` | `P=true`
- **Notable Structures:** Common Overworld underground structures only.
- **Special Blocks & Features:** Surface completely frozen over with **ice**; gravel/sand/clay below.
- **Mobs:** **Salmon**, **squid**, **strays**, **polar bears**, **drowned**.

#### **Beach** (`beach`)
- **Climate:** `T=0.8` | `D=0.4` | `P=true`
- **Notable Structures:** **`buried_treasure`**, **`shipwreck_beached`**
- **Special Blocks & Features:** **Sand** shorelines, **sandstone** beneath, **sugar cane**.
- **Mobs:** **Sea turtles** (only natural beach spawning & **turtle egg** nesting biome — source of **turtle scutes**!).

##### Subtype: **Snowy Beach** (`snowy_beach`)
- **Climate:** `T=0.05` | `D=0.3` | `P=true`
- **Notable Structures:** `buried_treasure`, `shipwreck_beached`
- **Special Blocks & Features:** Snow-covered sand beaches bordering cold/snowy biomes.
- **Mobs:** Rabbits, cold spawns (no turtles).

##### Subtype: **Stony Shore** (`stony_shore`)
- **Climate:** `T=0.2` | `D=0.3` | `P=true`
- **Notable Structures:** `ruined_portal_mountain`
- **Special Blocks & Features:** Steep rocky cliff coastlines composed of **stone** and **gravel** (no buried treasure or turtles).
- **Mobs:** Standard surface hostile spawns at night.

---

### 1.10 Oceans (9)

*(All oceans generate **seagrass**, **gravel/sand** floors, and can contain **`shipwreck`** and **`ruined_portal_ocean`**. **Deep** oceans—except warm—can contain **`ocean_monument`**.)*

#### **Ocean** (`ocean`) & **Deep Ocean** (`deep_ocean`)
- **Climate:** `T=0.5` | `D=0.5` | `P=true`
- **Notable Structures:** `ocean_ruin_cold`, `shipwreck`, `ruined_portal_ocean` (+ **`ocean_monument`** in `deep_ocean`)
- **Special Blocks & Features:** Gravel seabed, **kelp**, seagrass, underwater ravines/magma vents.
- **Mobs:** **Cod**, **squid**, **glow squid** (deep), **nautilus** / **zombie nautilus** (drowned jockey), **drowned**, **guardians** & **elder guardians** (in Ocean Monuments).

#### **Cold Ocean** (`cold_ocean`) & **Deep Cold Ocean** (`deep_cold_ocean`)
- **Climate:** `T=0.5` | `D=0.5` | `P=true`
- **Notable Structures:** `ocean_ruin_cold` (archaeology: **suspicious gravel**), `shipwreck`, `ruined_portal_ocean` (+ **`ocean_monument`** in `deep_cold_ocean`)
- **Special Blocks & Features:** Gravel floor, **kelp**, seagrass, dark teal-blue water.
- **Mobs:** **Salmon**, **cod**, **squid**, **drowned**, **nautilus** / **zombie nautilus**.

#### **Frozen Ocean** (`frozen_ocean`) & **Deep Frozen Ocean** (`deep_frozen_ocean`)
- **Climate:** `T=0.0` | `D=0.5` | `P=true`
- **Notable Structures:** `ocean_ruin_cold` (**suspicious gravel**), `shipwreck`, `ruined_portal_ocean` (+ **`ocean_monument`** in `deep_frozen_ocean`)
- **Special Blocks & Features:** Giant **icebergs** composed of **packed ice**, **blue ice** (underneath!), and **snow blocks**; surface ice sheets.
- **Mobs:** **Polar bears**, **strays**, **salmon**, **cod**, **squid**, **drowned**.
- **Special Notes:** Best natural source of **blue ice** (via Silk Touch).

#### **Lukewarm Ocean** (`lukewarm_ocean`) & **Deep Lukewarm Ocean** (`deep_lukewarm_ocean`)
- **Climate:** `T=0.5` | `D=0.5` | `P=true`
- **Notable Structures:** `ocean_ruin_warm` (archaeology: **suspicious sand** → **sniffer egg**!), `shipwreck`, `ruined_portal_ocean` (+ **`ocean_monument`** in `deep_lukewarm_ocean`)
- **Special Blocks & Features:** Sandy seabed, **kelp**, **sea pickles**, teal-cyan water.
- **Mobs:** **Dolphins**, **pufferfish**, **tropical fish**, **cod**, **nautilus** / **zombie nautilus**, **drowned**.

#### **Warm Ocean** (`warm_ocean`)
- **Climate:** `T=0.5` | `D=0.5` | `P=true`
- **Notable Structures:** **`ocean_ruin_warm`** (**suspicious sand** → **sniffer egg**!), `shipwreck`, `ruined_portal_ocean` (no Ocean Monument — no deep variant)
- **Special Blocks & Features:** **Coral reefs** (all 5 coral colors: tube, brain, bubble, fire, horn — blocks, fans, dead variants), bright **sea pickles**, sandy seabed, turquoise water.
- **Mobs:** **Tropical fish** (highest variety), **pufferfish**, **dolphins**, **squid**, **nautilus** / **zombie nautilus**, **drowned**.

---

### 1.11 Cave Biomes (5)

#### **Lush Caves** (`lush_caves`)
- **Climate:** `T=0.5` | `D=0.5` | `P=true`
- **Notable Structures:** Common Overworld underground structures only.
- **Special Blocks & Features:** **Azalea trees** on the surface mark them via **rooted dirt** columns. Inside: **moss blocks**, **moss carpets**, **azalea** & **flowering azalea**, **spore blossoms** (falling green spore particles), **glow berries** / **cave vines**, **big dripleaf**, **small dripleaf**, **clay pools**, **lush hanging roots**.
- **Mobs:** **Axolotls** (only natural spawn biome — spawns over clay in water), **tropical fish**, **glow squid**.

#### **Dripstone Caves** (`dripstone_caves`)
- **Climate:** `T=0.8` | `D=0.4` | `P=true`
- **Notable Structures:** Common Overworld underground structures only.
- **Special Blocks & Features:** **Dripstone blocks**, **pointed dripstone** stalactites & stalagmites (infinite lava/water farms & fall traps), **extra-large copper ore veins**.
- **Mobs:** **Drowned** (can spawn in small cave aquifers), standard cave hostiles.

#### **Deep Dark** (`deep_dark`)
- **Climate:** `T=0.8` | `D=0.4` | `P=true`
- **Notable Structures:** **`ancient_city`** (exclusive!), `stronghold` (no mineshafts, trial chambers, or ruined portals)
- **Special Blocks & Features:** Generates deep below mountain/high-erosion regions (`Y=0` to `-64`). **Sculk**, **sculk veins**, **sculk sensors**, **sculk catalysts**, **sculk shriekers** (summon the Warden after 4 warnings), **reinforced deepslate** (Ancient City frame).
- **Mobs:** **Warden** (only mob that spawns here — zero regular hostile mob spawns!).
- **Special Loot (Ancient City):** **Swift Sneak** enchanted books, **echo shards** (**recovery compass**), **disc fragment 5**, **silence** / **ward** armor trims, **otherside** music disc, enchanted golden apples.

#### **Sulfur Caves** (`sulfur_caves`) *(Chaos Cubed — 26.x)*
- **Climate:** `T=0.8` | `D=0.4` | `P=true`
- **Notable Structures:** Common Overworld underground structures (`mineshaft` chests here can drop the rare **"Bounce"** music disc).
- **Special Blocks & Features:** **Sulfur** & **cinnabar** (full polished/brick/slab/stair/wall sets), **potent sulfur** (emits noxious bubbles inflicting **Nausea**), **sulfur spikes**, acidic green **sulfur pools & geysers**, surface **sulfur springs**.
- **Mobs:** **Sulfur Cube** (passive/neutral slime-like mob that absorbs blocks to adopt 11 physics-based archetypes — TNT, magma, ice, wool, wood, metal, etc.).

#### **Ice Caves** (`ice_caves`) *(Deep Freeze — 26.4)*
- **Climate:** `T=0.0` | `D=0.0` | `P=true`
- **Notable Structures:** Common Overworld underground structures only.
- **Special Blocks & Features:** Generates beneath cold Overworld biomes. **Packed ice** & **calcite** walls, **brittle ice** (cracks under players), **ice crystals**, **icicles**, **snow bricks** & **packed ice bricks**, accessible diamond veins.
- **Mobs:** **Frostbite** & baby Frostbite (chilling zombie variants that inflict **Freezing** and throw/drop **ice balls**).
- **Special Items:** **Ice Balls** (velocity-scaling throwable projectile; used to brew **Potion of Freezing**).

---

## 2. Nether Biomes (5)

*(All Nether biomes have `T=2.0`, `D=0.0`, `P=false`, and can generate `nether_fortress` and `ruined_portal_nether`; all except `basalt_deltas` can generate `bastion_remnant`.)*

#### **Nether Wastes** (`nether_wastes`)
- **Notable Structures:** `bastion_remnant`, `nether_fortress`, `ruined_portal_nether`
- **Special Blocks & Features:** Classic **netherrack**, **glowstone** clusters, **nether quartz ore**, **nether gold ore**, **ancient debris**, **soul sand**, **gravel**, **magma blocks**.
- **Mobs:** **Zombified piglins**, **ghasts**, **piglins**, **magma cubes**, **endermen**, **striders** (on lava).

#### **Soul Sand Valley** (`soul_sand_valley`)
- **Notable Structures:** **`nether_fossil`** (exclusive!), `bastion_remnant`, `nether_fortress`, `ruined_portal_nether`
- **Special Blocks & Features:** **Soul sand**, **soul soil**, **bone block** fossils, **basalt** pillars, **soul fire** (burns blue; basis for soul torches/lanterns/campfires), **dried ghast** blocks near fossils (hydrate to hatch **Happy Ghasts**!).
- **Mobs:** **Skeletons**, **ghasts**, **endermen**, **striders** (high ghast & skeleton spawn rate — great for bone/ghast tear farms).

#### **Crimson Forest** (`crimson_forest`)
- **Notable Structures:** `bastion_remnant`, `nether_fortress`, `ruined_portal_nether`
- **Special Blocks & Features:** **Crimson nylium**, huge **crimson fungi** (crimson wood set), **nether wart blocks**, **shroomlights**, **weeping vines**, **crimson roots**.
- **Mobs:** **Hoglins** (porkchop & leather source), **piglins** (bartering), **zombified piglins**, **striders**.

#### **Warped Forest** (`warped_forest`)
- **Notable Structures:** `bastion_remnant`, `nether_fortress`, `ruined_portal_nether`
- **Special Blocks & Features:** **Warped nylium**, huge **warped fungi** (warped wood set — warped fungus on a stick rides striders!), **warped wart blocks**, **shroomlights**, **twisting vines**, **warped roots**, **nether sprouts**.
- **Mobs:** **Endermen** (safest Nether biome; virtually no aggressive piglins/hoglins/ghasts!), **striders**.

#### **Basalt Deltas** (`basalt_deltas`)
- **Notable Structures:** `nether_fortress`, `ruined_portal_nether` *(no Bastion Remnants)*
- **Special Blocks & Features:** Jagged **basalt** columns, **blackstone**, **magma blocks**, tiny lava pockets, drifting ash particles.
- **Mobs:** **Magma cubes** (highest spawn rate — best source of **magma cream** & **froglights**), **ghasts**, **striders**.

---

## 3. The End Biomes (5)

*(All End biomes have `T=0.5`, `D=0.5`, `P=false`. **Endermen** are the primary mob across all outer End biomes.)*

#### **The End** (`the_end`)
- **Notable Structures:** Central main island features (**obsidian pillars**, **End crystals**, **exit portal**, **End gateways**).
- **Special Blocks & Features:** **End stone**, **obsidian**, **bedrock** exit fountain.
- **Mobs:** **Ender Dragon** (boss; drops `12000` XP + **Dragon Egg** on first kill), **endermen**.

#### **End Highlands** (`end_highlands`)
- **Notable Structures:** **`end_city`** (with **End Ships** → **Elytra** & **Dragon Head**!)
- **Special Blocks & Features:** Elevated outer islands covered in **chorus plants** & **chorus flowers** (grow **chorus fruit**).
- **Mobs:** **Shulkers** (drop **shulker shells**), **endermen**.

#### **End Midlands** (`end_midlands`)
- **Notable Structures:** `end_city`
- **Special Blocks & Features:** Gradual sloped plateaus connecting End Highlands to End Barrens (no natural chorus trees).
- **Mobs:** **Endermen** (plus Shulkers inside End Cities).

#### **Small End Islands** (`small_end_islands`)
- **Notable Structures:** None.
- **Special Blocks & Features:** Sparse small floating **end stone** discs scattered over the void between the main island and outer ring.
- **Mobs:** **Endermen**.

#### **End Barrens** (`end_barrens`)
- **Notable Structures:** None.
- **Special Blocks & Features:** Outer rocky rim bordering the void around outer End islands.
- **Mobs:** **Endermen**.

---

## 4. Technical / Special (1)

#### **The Void** (`the_void`)
- **Climate:** `T=0.5` | `D=0.5` | `P=false`
- **Notable Structures:** None.
- **Special Blocks & Features:** Empty void biome used for the **Void superflat preset** (contains a single floating stone/cobblestone spawn platform) and fallback biome references.
- **Mobs:** None naturally.
