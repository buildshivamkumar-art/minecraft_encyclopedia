# 06 — Villagers, Breeding, Curing, Iron Golems & Raids

Reference for **Minecraft: Java Edition 26.4 / 26.4.1**. Cross-references [`../data/minecraft_villager_trades.csv`](../data/minecraft_villager_trades.csv).

---

## 1. Villager Professions, Beds & Daily Schedule

- **Workstations:** An unemployed adult villager (`none`) within pathfinding range claims an unclaimed workstation (see `minecraft_villager_trades.csv` for all 13 job site blocks). `nitwit` villagers (green coat) can **never** take a job.
- **Locking trades:** Before the first trade, breaking the workstation resets the villager to `none` (rerolling trades!). After **at least 1 trade** (villager XP `≥ 1`), the profession and trades are **permanently locked**.
- **Work hours (restocking):** Villagers can only restock **twice per Minecraft day** (`2`–`3` ticks inside work hours `2,000–9,000`) and must be able to **reach their claimed workstation**.
- **Level-up XP thresholds:**

| Level | Name | Total Villager XP Required |
| ---: | --- | ---: |
| `1` | Novice | `0` |
| `2` | Apprentice | `10` |
| `3` | Journeyman | `70` |
| `4` | Expert | `150` |
| `5` | Master | `250` |

- **Trade prices & discounts:**
  - **Zombification + Curing:** Throw Weakness splash potion + feed Golden Apple → takes **`3–5` minutes** (`3,600–6,000` ticks; faster with nearby iron bars/beds).
  - **Modern cap (1.20.2+):** Curing a villager **only applies the discount bonus ONCE** per villager (stacking multiple cures no longer drops everything to 1 emerald!).
  - **Temporary Hero of the Village discount:** `30%` at level I (`+6.25%` per extra level), minimum price `1`.
  - **Supply & demand:** Repeatedly buying out a trade raises its price temporarily until it cools down across restocks.
  - **Hitting/killing villagers:** Drops gossip reputation and turns nearby Iron Golems hostile.

---

## 2. Villager Breeding Mechanics

To produce a baby villager, ALL of these are required:
1. **Valid unclaimed beds:** Bed must have **at least 2 full blocks of `air` above it** (head room for baby villagers to jump on it!).
   - Total beds in the village must exceed the current villager count (`free_beds >= 1`).
2. **Food points (willingness):** Each villager needs **`12` food points** in inventory:
   - **`bread`** = **`4`** points (`3` bread)
   - **`carrot`**, **`potato`**, or **`beetroot`** = **`1`** point (`12` of any)
3. **Timing & growth:**
   - Parents only breed during daytime when close to each other and **not** scared by zombies.
   - Baby villagers grow into adults after **`24,000` ticks (20 minutes)**.
   - Parents have a **`6,000`-tick (5 min)** breeding cooldown.
   - **Gamerule check:** `mob_griefing` must be **`true`** for villagers to pick up thrown food!

---

## 3. Iron Golem Spawning (Iron Farm Math)

Villagers summon an Iron Golem when ALL of these conditions are met:

| Condition | Gossip Method (No Zombie) | Panic Method (Scared by Zombie) |
| --- | :---: | :---: |
| Minimum villagers | **`5`** | **`3`** |
| All villagers slept recently? | **Within last `24,000` ticks (20 min)** | **Within last `24,000` ticks (20 min)** |
| No existing Iron Golem within | `16` blocks (detection box `±16` horiz, `±16` vert) | `16` blocks |
| Spawn cooldown per villager | `600` ticks (30s) | `600` ticks (30s) |
| Spawn rate | Slower | **Much faster (constant panic trigger!)** |

- **Exact spawn attempt box:** **`17 × 13 × 17`** (`±8` horizontally, `±6` vertically) centered on the triggering villager.
- **Spawning block check:** Picks a random column, scans downward for a solid block with **air/water above** and `3` blocks of clear vertical space (`1.4 × 2.7` hitbox).
- **Critical Iron Farm Tips:**
  - Break line-of-sight to the zombie briefly every ~20 minutes (e.g., bobbing zombie, trapdoor/piston shutter) so villagers can **lie down in a bed for 1 tick** and refresh their sleep timer!
  - Immediately drop spawned golems **outside the `16`-block detection box** (or push into Nether portal!) so the villagers can summon the next golem right away.
- **Natural cat spawning:** Every `1,200` ticks (60s), a village with **≥ 4 beds** spawns 1 cat per 4 beds (max **5** cats within `48` blocks, **10** in larger searches).

---

## 4. Village Raids & Ominous Events

Controlled by gamerule `raids` (default `true`).

### 4.1 Triggering a Raid (Modern Omen System)
1. Defeat a **Pillager Captain** (banner) or loot an **`ominous_bottle`** (amplifier `I–V`) in a Trial Chamber / Outpost.
2. Drink the Ominous Bottle → grants **`bad_omen`** (`100` min).
3. Enter a **village** (near ≥ 1 claimed bed/workstation/bell) → `bad_omen` converts into **`raid_omen`** (`30` seconds countdown!).
   - *Tip:* Drink **milk** during those 30 seconds to cancel the raid cleanly!
4. When `raid_omen` expires, the raid starts.

### 4.2 Wave Counts by Difficulty
| Difficulty | Base Waves | Bonus Wave (Bad Omen II+) |
| --- | ---: | ---: |
| Easy | `3` | `+1` (`4`) |
| Normal | `5` | `+1` (`6`) |
| Hard | `7` | `+1` (`8`) |

- **Raid mobs:** Pillagers, Vindicators, Witches, Evokers (drop **Totems of Undying**!), Ravagers (drop **Saddles**).
- **Victory reward:** **Hero of the Village** effect for **`40` minutes** (`48,000` ticks) — discounts trades and makes villagers toss free gifts based on profession (e.g., clerics throw redstone/lapis, fletchers throw arrows, masons throw clay).
- **Ominous Trials:** Entering a **Trial Chamber** with `bad_omen` converts it to **`trial_omen`** (`15 min × level`), upgrading nearby Trial Spawners to **Ominous Trial Spawners** (better drops, armored mobs, **Ominous Trial Keys** for **Ominous Vaults** → **`heavy_core`**, **`wind_burst`**).

---

## 5. Wandering Trader Mechanics
- Controlled by gamerule `spawn_wandering_traders`.
- Attempts to spawn every **`24,000` ticks (20 min)** near a player (cumulative chance: `2.5%` → `5%` → `7.5%` capped).
- Despawns after **`48,000` ticks (40 min)** (`60,000` ticks max).
- Always spawns with 2 **Trader Llamas** and drinks **Invisibility** potion at night / **Milk** at dawn.
