# 07 — Redstone Timing, Tick Order, Hoppers, Pistons & Signals

Reference for **Minecraft: Java Edition 26.4 / 26.4.1**. Core timing constants and contraption rules for Java redstone.

---

## 1. Signal Strength & Component Delays

- **Redstone signal range:** **`0` to `15`** (`1` signal lost per block of `redstone_wire`).
- **Component timing** (`1 redstone tick (rt) = 2 game ticks (gt) = 0.1s`):

| Component | Delay | Key Behavior |
| --- | --- | --- |
| **Redstone Dust** | **`0` gt** (instant) | Signal decays by 1 per block; max 15 blocks without repeater |
| **Redstone Torch** | **`2` gt (1 rt)** | Inverts signal; **burns out** if toggled `> 8` times in `60` gt (3s) |
| **Repeater** | **`2 / 4 / 6 / 8` gt** (`1–4` rt) | Re-boosts signal to `15`; diode (1-way); **lockable** from the side by another repeater/comparator |
| **Comparator** | **`2` gt (1 rt)** | Read-only container/state sensor, **compare** mode (off), **subtract** mode (`front = back - max(sides)`, torch lit) |
| **Observer** | **`2` gt pulse** (`2` gt delay) | Detects block state changes on its face; emits a 1-rt pulse from its back |
| **Piston / Sticky Piston** | **`2` gt** push / `0` gt extend start | **1-tick pulse bug (Java!):** Sticky piston **spits out** its block when given a `1-rt` (`2` gt) pulse! |
| **Hopper** | **`8` gt (0.4s)** transfer | Moves **`1` item per `8` gt = `2.5` items/sec (`9,000` items/hr)** |
| **Dropper / Dispenser** | **`4` gt** minimum clock | Dropper outputs item (or into container); Dispenser fires/uses TNT, arrows, buckets, bonemeal, flint & steel, shears |
| **Copper Bulb** | **`1` gt toggle** | T-flip-flop in a single block! Read state with a comparator (`15` lit / `0` off) |
| **Crafter** | **`4` gt** cooldown | Auto-crafts on rising redstone pulse; comparator outputs count of filled/disabled slots (`0–9`) |
| **Target Block** | Instant (`15` bullseye) | Redirects nearby redstone dust automatically; outputs `1–15` based on projectile accuracy |

---

## 2. Java Edition Piston Rules & Limits

- **Push limit:** **`12` blocks maximum** (counting attached slime/honey blocks — fails if `13+`).
- **Immovable blocks:** `obsidian`, `crying_obsidian`, `bedrock`, `reinforced_deepslate`, `end_portal_frame`, `spawner`, `trial_spawner`, `vault`, `command_block`, `structure_block`, `jigsaw`, `barrier`, `beacon`, `respawn_anchor`, `lodestone`, **all blocks with block entities** in Java (chests, furnaces, hoppers, barrels, shulker boxes — except wait: shulker boxes *break*, chests/furnaces/hoppers do NOT move!).
- **Slime vs. Honey:**
  - Both pull/push adjacent blocks along movement.
  - **Slime and Honey do NOT stick to each other** (core trick for compact flying machines & multi-lane doors!).
  - Glazed terracotta is **pushed** by pistons, **never pulled** and **never sticks** to slime/honey!
- **Quasi-Connectivity (QC — Java exclusive!):**
  - Pistons, dispensers, and droppers check **1 block above** them (including diagonals!) as if they were the bottom half of a door — if that spot is powered, they activate **as soon as they receive a block update** (BUD — Block Update Detector).

---

## 3. Hopper Mechanics & Locking

- **Transfer speed:** `1` item every **`8` game ticks** (`0.4` seconds) → **`2.5` items/second**, **`150`/minute**, **`9,000`/hour**.
- **Order of actions per cooldown cycle:**
  1. **Push** 1 item out (facing direction) into container below/side.
  2. **Pull** 1 item from container directly above (or pick up dropped item entities sitting on top).
- **Locking:** Powering a hopper with ANY redstone signal **completely disables** pulling, pushing, and item pickup.
- **Classic Item Filter Formula (41-1-1-1):**
  - Comparator reading a hopper outputs signal `2` at `23` items (1 stack = 64) and signal **`3` at `46` items** (`41` filter item + `4` renamed junk items!).
  - When a `42nd` item enters (`46` total), comparator reaches signal `3`, unlocks the hopper below via a torch, pulls 1 item out, drops back to `45` (signal `2`), and re-locks!
  - *(Using 41 items guarantees the filter never overflows into adjacent sorters even if a full stack jams in!)*

---

## 4. Comparator Container Signal Formula

```text
signal = 0   (if container completely empty)
signal = floor(1 + (sum_of_slot_fullness / total_slots) * 14)
```
Where `slot_fullness = item_count / max_stack_size` (so 1 unstackable item like a sword or boat = `1.0` full stack!).

- **Shulker Box** inside a hopper/chest counts as `1` unstackable item.
- **Composter:** `0` empty → `1–6` filling → `7` ready → **`8`** full (gives Bone Meal).
- **Lectern:** `1–15` proportional to current page / total pages.
- **Jukebox:** `1–15` depending on which music disc is playing.
- **Decorated Pot:** `0–15` based on stored items (max 64 of one item type).
- **Chiseled Bookshelf:** `1–6` based on the **last interacted slot**.
- **Cake:** `14` full (`-2` per slice eaten).

---

## 5. Exact Game Tick Execution Order (Simplified)

Every single game tick (`50 ms`), Java Edition processes work in a strict deterministic order:

1. **Chunk & weather updates** (lightning, rain/snow checks)
2. **Scheduled Tile Ticks** (repeaters, comparators, torches, observers, fluid flow, falling blocks)
3. **Random Ticks** (crop growth, leaves decay, fire spread, copper oxidation — see Guide 08)
4. **Block Events** (pistons extending/retracting, note blocks, bells, chest open animations)
5. **Entities** (players, mobs, items, minecarts, projectiles, hoppers? *note: hopper tile entities tick right after entities!*)
6. **Block Entities** (furnaces, hoppers, brewing stands, beacons, crafters, sculk catalysts/shriekers)
7. **Network packets** (block updates sent to clients)

- **Why this matters:** A **0-tick** / **same-tick** contraption behaves identically every time only because pistons execute in **Block Events** (phase 4) while repeaters/comparators execute in **Scheduled Ticks** (phase 2).

---

## 6. Classic Redstone Clock Rates

| Clock Type | Cycle Time | Pulse Length | Notes |
| --- | --- | --- | --- |
| **Observer facing Observer** | **`4` gt** (`0.2s`) | `2` gt | Fastest silent compact clock (toggle with sticky piston!) |
| **2-Repeater loop** | `2 × (sum of delays)` | `50%` duty | Adjustable; never burns out |
| **Etho Hopper Clock** | `8 × items × 2` gt | Configurable | E.g., `64` items ≈ `51s` per toggle; silent & accurate |
| **Daylight Detector** | `24,000` gt (`20` min) | ~10 min | Zero lag; ideal for daily farm triggers |

---

## 7. Smelting & Brewing Timing Reference

| Workstation | Time per Item | Fuel / Output Notes |
| --- | ---: | --- |
| **Furnace** | **`200` gt (10s)** | Coal/charcoal = `8` items (`1,600` gt); Lava bucket = **`100` items** (`20,000` gt); Blaze rod = `12` items |
| **Blast Furnace / Smoker** | **`100` gt (5s)** | **2× speed** (same fuel efficiency per item, half the burn time!) |
| **Campfire** | **`600` gt (30s)** | **Free fuel**; cooks up to **4 items** simultaneously |
| **Brewing Stand** | **`400` gt (20s)** | 1 **Blaze Powder** = **`20` brews**; processes up to **3 bottles** at once |
| **Composter** | Instant per click | Chance to raise layer: `30%` (seeds/leaves/saplings) → `65%` (crops/flowers) → `85%` (bread/hay/cake) → `100%` (pumpkin pie/cake) |
