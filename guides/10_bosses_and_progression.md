# 10 — Bosses, Warden & Key Progression Mechanics

Reference for **Minecraft: Java Edition 26.4 / 26.4.1**. Exact phases, spawn rules, counters, and mechanics for the Ender Dragon, Wither, Warden, and Elder Guardian.

---

## 1. Ender Dragon (`ender_dragon` — `200` HP, Boss)

### 1.1 Main Island Crystal Mechanics
- **`10` Obsidian Pillars** ring the island, each topped with an **`end_crystal`** (`2` of them are protected inside **iron bar cages**).
- While tethered to a crystal, the dragon heals **`1` HP every `10` ticks (`2` HP/sec)**.
- Breaking a crystal while the dragon is tethered deals **`10` HP** instant damage to the dragon.
- **Note:** Destroy crystals with bows/snowballs/tridents from afar (or pillar up with shield/water bucket to survive the power-`6` crystal explosion!).

### 1.2 Dragon Phases & Perch Cycle
- **Circling / Strafing / Charging:** Attacks player and fires **Dragon Fireballs** (leave lingering **Dragon's Breath** clouds — scoop with **`glass_bottle`** for Lingering Potions!).
- **Perching (Landing):** Dragon descends onto the bedrock exit fountain (`0, Y, 0`).
  - **Projectile immunity while perched:** Arrows **bounce off**! Use melee weapons (sword/axe/mace) or **Bed Explosions** (power `5`, placed with a 1-block barrier between bed and player!).
  - **Headshot hitbox:** Hitting the dragon's **head** deals **`4×` normal damage** compared to hitting the body!
- **Rewards:**
  - **First kill:** **`12,000` XP** (Level `0 → ~68`), activates exit portal, spawns **`dragon_egg`** on top, opens **End Gateway #1** (radius 96).
  - **Subsequent kills (respawned with 4 End Crystals on the exit portal rim):** **`500` XP** + new End Gateway (up to **`20` total**).

---

## 2. The Wither (`wither` — `300` HP, Boss)

### 2.1 Summoning Pattern
- Place **`4` Soul Sand or Soul Soil** in a **T-shape** (horizontal or vertical), then place **`3` Wither Skeleton Skulls** on top (skulls must be placed **last**!).
- **Opening invulnerability:** **`220` ticks (`11` seconds)** charging up, flashing blue, expanding HP bar → explodes with **power `7`** (stronger than TNT!).

### 2.2 Combat Phases
- **Phase 1 (`> 50%` HP / `150–300`):** Flies high, shoots black **Wither Skulls** (`8` dmg + **Wither II** on Normal) and occasional blue destructive skulls (break almost every non-obsidian/non-bedrock block!). Vulnerable to arrows & melee.
- **Phase 2 (`≤ 50%` HP / `0–150`):** Gains **Wither Armor** (white shimmer) — **100% immune to all projectiles!** Must be finished with melee weapons (`Smite V` deals huge bonus damage since Wither is **undead**!).
- **Healing:** Restores `1` HP/sec naturally, plus **`5` HP** whenever it kills a mob (spawning a **`wither_rose`** where non-boss mobs die!).
- **Guaranteed drop:** **`1` `nether_star`** (used for **Beacons**) + **`50` XP**.
- **Safety Tip:** Fighting the Wither underground inside a narrow deep-slate/obsidian tunnel (or with **`Smite V`** + Regeneration/Golden Apples + Milk) keeps it trapped and prevents sky-chasing.

---

## 3. The Warden (`warden` — `500` HP, Non-Boss Threat)

### 3.1 Summoning via Sculk Shriekers
- Each player has a hidden **`warning_level`** (`0` to `4`).
- Triggering a **natural** `sculk_shrieker` (`can_summon = true`; player-placed shriekers have `can_summon = false`!) raises `warning_level` by **`+1`**, with a **`10`-second** cooldown between increases.
- At **`warning_level = 4`**, a Warden emerges from the ground (`6.7s` emerge animation; inflicts pulsing **Darkness** within `20` blocks).
- **Decay:** `warning_level` decreases by **`1`** every **`12,000` ticks (`10` minutes)** of not triggering a shrieker.

### 3.2 Anger & Combat Mechanics
- **Blind:** Uses **vibrations** (sculk-like) and **smelling** (within `~5` blocks). **Sneaking** hides footsteps.
- **Anger threshold (`0–150`):** Hits **`≥ 80`** anger on a target → charges straight at them! Decays by `1` per second when undisturbed.
- **Melee attack:** **`30` HP** (15 hearts on Normal) + disables shields for `5s`.
- **Sonic Boom (ranged):** Fires if target is out of melee reach for **`~3s`** (range **`15` blocks** horizontally, **`20` vertically**).
  - Deals **`10` HP** on Normal (`15` Hard) — **completely bypasses Armor, Shields, AND Protection enchantments** (only `Resistance` effect reduces it!).
- **Despawn:** Digs back underground after **`60` seconds** (`1,200` ticks) with no detected vibrations/targets.
- **Drops:** **`1` `sculk_catalyst`** + **`5` XP** *(intentionally unrewarding to encourage stealth)*.

---

## 4. Elder Guardian (`elder_guardian` — `80` HP, Mini-Boss)

- **Location:** Exactly **`3`** spawn per **`ocean_monument`** (1 in top penthouse, 2 in wings) — **never respawn**.
- **Mining Fatigue III:** Every **`1,200` ticks (`60` seconds)**, checks all players within **`50` blocks** and inflicts **`mining_fatigue III`** for **`5` minutes** (makes mining painfully slow!).
  - *Counter:* Carry **`milk_bucket`s**, **TNT + sand/redstone** (breaks through walls ignoring fatigue!), or **doors** (for air pockets underwater!).
- **Laser Beam:** Charges `~3` seconds (blue → yellow) and deals **`8` HP** (magic/beam ignores shields) unless line-of-sight is broken behind a block.
- **Thorns:** Deals `2` HP back when attacked while spikes are extended.
- **Drops:** **`wet_sponge`**, **Prismarine Shards/Crystals**, **`tide_armor_trim_smithing_template`** (`20%` chance!), cod, `10` XP.

---

## 5. Beacon Progression (All 4 Tiers)

| Pyramid Tier | Footprint | Blocks Needed | Cumulative Blocks | Effect Range | Unlocks |
| :---: | :---: | ---: | ---: | ---: | --- |
| **Tier 1** | `3 × 3` | `9` | `9` | **`20` blocks** | `Speed`, `Haste` |
| **Tier 2** | `5 × 5` | `25` | `34` | **`30` blocks** | `Resistance`, `Jump Boost` |
| **Tier 3** | `7 × 7` | `49` | `83` | **`40` blocks** | `Strength` |
| **Tier 4** | `9 × 9` | `81` | **`164`** | **`50` blocks** | Secondary: `Regeneration` OR Level II primary |

- Valid base blocks: `iron_block`, `gold_block`, `emerald_block`, `diamond_block`, or `netherite_block` (mix and match allowed!).
- Activation payment: `1` ingot/gem (`iron`, `gold`, `emerald`, `diamond`, or `netherite`).
- **Clear vertical beam:** Only `air`, `glass`/`stained_glass` (colors the beam!), `bedrock`, and transparent blocks may sit directly above the beacon.
