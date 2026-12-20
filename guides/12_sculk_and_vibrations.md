# 12 — Sculk, Vibrations & Calibrated Sculk Sensors

Reference for **Minecraft: Java Edition 26.4 / 26.4.1**. Exact vibration frequencies (`1–15`), wool dampening rules, Sculk Catalysts, and Shriekers.

---

## 1. Sculk Sensor Basics

- **Detection radius:** **`8` blocks** (3D sphere) for regular `sculk_sensor`; **`16` blocks** for **`calibrated_sculk_sensor`**.
- **Output duration:**
  - `sculk_sensor`: **`30` gt (`1.5s`)** active signal, **`10` gt (`0.5s`)** cooldown.
  - `calibrated_sculk_sensor`: **`10` gt (`0.5s`)** active signal, **`10` gt (`0.5s`)** cooldown.
- **Direct Redstone Output:** Decreases with distance (`15` at distance `0` → `1` at max radius).
- **Comparator Output:** Outputs the **exact vibration frequency (`1–15`)** regardless of distance!
- **Calibrated Filtering:** Feed a redstone signal (`1–15`) into the **amethyst input face** of a `calibrated_sculk_sensor` — it will **ONLY react to that exact frequency**! *(Perfect for wireless secret doors, player-only detectors, and compact base automation!)*

---

## 2. Complete Vibration Frequency Table (`1 – 15`)

| Frequency | Category | Trigger Events |
| :---: | --- | --- |
| **`1`** | Movement (step/swim) | Walking/running footsteps, swimming, flapping wings *(blocked by Sneaking!)* |
| **`2`** | Landing / Projectile Land | Falling & landing on a block, projectile hitting a block/ground |
| **`3`** | Item Interaction | Picking up/dropping items, shooting bow/crossbow, using bucket/ender pearl, Elytra glide |
| **`4`** | Elytra / Flap / Roar | Ravager roar, Warden sniff/roar, wolf shake, mob roar |
| **`5`** | Equip | Equipping/swapping armor, saddle, harness, or banner |
| **`6`** | Interact | Right-clicking entity, shearing, dyeing, milking, taming, feeding mobs |
| **`7`** | Entity Damage | Any mob or player taking damage |
| **`8`** | Drink / Eat | Drinking potions/milk, eating food |
| **`9`** | Prime Fuse / Note Block | Priming TNT, creeper igniting, note block playing, horn |
| **`10`** | Block Change / Open | Opening/closing doors, trapdoors, gates, chests, levers, buttons, bells |
| **`11`** | Block Open (Toggle) | Composter fill, cauldron change, bookshelf slot, anvil use, crafter trigger |
| **`12`** | Block Destroy | Breaking any block, shearing/harvesting crops, extinguishing fire |
| **`13`** | Block Place | Placing blocks, pouring water/lava, filling powder snow |
| **`14`** | Spawn / Teleport | Entity spawning, teleporting (ender pearl/chorus/enderman), lightning |
| **`15`** | **Explode / Die** | TNT/creeper/crystal/bed explosion, **entity dying** |

---

## 3. Wool Dampening & Silent Travel

- **Wool blocks & carpets** completely block **vibration lines** passing *through* them between source and sensor!
- **Walking/jumping on wool or carpet** produces **NO vibration at all** (even without sneaking!).
- **Sneaking (Crouch)** silences footsteps, landing, and swimming (you still emit vibrations for placing/breaking blocks, opening chests, eating, or shooting!).
- **Warden interaction:** A `wool` wall placed between you and a `sculk_sensor` stops vibrations from chaining to a nearby `sculk_shrieker`! *(Great trick for safely mining Ancient City loot chests: ring the shrieker/chest with wool first!)*

---

## 4. Sculk Catalyst & XP Spread

- When **any mob that drops XP** dies within **`8` blocks** of a `sculk_catalyst`:
  - The catalyst absorbs the dropped XP (**no orbs spawn for the player!**).
  - It converts nearby stone/deepslate/dirt/netherrack/etc. into **`sculk`** (spending `1` XP per block converted) and has a chance to place **`sculk_sensor` (`9%`)** or **`sculk_shrieker` (`1%`)** — *note: catalyst-spawned shriekers have `can_summon = false` and NEVER summon a Warden!*
- **Use for XP storage:** Mine sculk blocks with a **non-Silk-Touch hoe** to release **`1` XP** per block (great compact XP bank!).

---

## 5. Sculk Shrieker Rules

- **Natural vs. Player-placed:** Only world-generated shriekers in the **Deep Dark / Ancient City** have `can_summon = true`. Mining one with Silk Touch and placing it elsewhere permanently sets `can_summon = false` (decorative/redstone sound only!).
- **Warning sequence:** Trigger `1` → `2` → `3` → **`4` (Warden spawns!)**.
- **Decay timer:** **`10` minutes (`12,000` ticks)** per `-1` warning level per player.
- **Disabling permanently in survival:** Surround the shrieker with **wool** on all sides (or simply break it — shriekers drop nothing without Silk Touch, and breaking it stops future summons there permanently!).
