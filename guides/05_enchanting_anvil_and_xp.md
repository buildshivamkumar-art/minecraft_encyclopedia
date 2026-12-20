# 05 — Enchanting, Anvil Prior-Work Penalty, XP & Repair Math

Reference for **Minecraft: Java Edition 26.4 / 26.4.1**. Cross-references [`../data/minecraft_enchantments.csv`](../data/minecraft_enchantments.csv).

---

## 1. Enchanting Table Setup & Bookshelf Math

- **Bookshelf limit:** **`15` bookshelves** maximum (extra bookshelves do nothing).
- **Valid shelf positions:** Any bookshelf in the **`5 × 5` ring**, **1 block gap** of **`air` ONLY** between shelf and table, at the **same Y level OR 1 block above** the table (`Y` or `Y+1`).
  - *Trap:* Even **carpets, torches, snow layers, or grass** inside the 1-block air gap block the bookshelf behind it!
- **Slot level calculation (with `B = min(15, valid_bookshelves)`):**
  - `base = random(1..8) + floor(B / 2) + random(0..B)`
  - Top slot: `max(base / 3, 1)`
  - Middle slot: `(base * 2) / 3 + 1`
  - Bottom slot: **`max(base, B * 2)`** → hits **Level `30`** at `15` bookshelves!
- **Actual cost:** Selecting slot `1 / 2 / 3` only consumes **`1 / 2 / 3` XP levels** and **`1 / 2 / 3` Lapis Lazuli** (NOT 30 levels!).

---

## 2. Enchantment Selection & Cost Formulas

1. **Modified enchanting level:**
   ```text
   mod_level = slot_level + random(0 .. enchantability/4) + random(0 .. enchantability/4) + 1
   mod_level = round(mod_level * random(0.85 .. 1.15))
   ```
   - Higher **enchantability** (Gold = `22–25`, Wood/Netherite = `15`, Iron = `14` tools / `9` armor, Copper = `13` tools / `8` armor, Diamond = `10`, Stone = `5`) increases odds of **higher-tier & multiple enchantments**.
2. **Candidate filtering:** An enchantment at level `L` is eligible if:
   - It is in `#minecraft:in_enchanting_table` (excludes treasure & curses like `mending`, `frost_walker`, `soul_speed`, `swift_sneak`, `wind_burst`, `binding_curse`, `vanishing_curse`).
   - `min_cost(L) <= mod_level <= max_cost(L)` where (from `minecraft_enchantments.csv`):
     ```text
     cost(L) = base + per_level_above_first * (L - 1)
     ```
3. **Weighted random pick:** First pick is weighted by `weight` (`1–10`). Extra enchantments roll with chance `(mod_level + 1) / 50`, halving `mod_level` each step.

---

## 3. Anvil Mechanics & The Prior-Work Penalty ("Too Expensive!")

Every anvil combine/rename increments a hidden tag **`repair_cost`** (number of previous anvil uses = `n`):

```text
prior_work_penalty(n) = (2 ^ n) - 1
```

| Anvil Uses (`n`) | Prior-Work Penalty (Levels) |
| ---: | ---: |
| `0` | `0` |
| `1` | `1` |
| `2` | `3` |
| `3` | `7` |
| `4` | `15` |
| `5` | `31` |
| `6` | **`63`** → **"Too Expensive!"** |

- **Hard survival cap:** **`39` levels**! If total cost is **`≥ 40`**, the anvil blocks the operation with **"Too Expensive!"** (Creative ignores this cap).
- **Combining two items:** New `repair_cost = max(uses_left, uses_right) + 1`.
- **Total anvil cost:**
  ```text
  cost = penalty(left) + penalty(right) + enchantment_transfer_cost + rename_cost(1)
  ```
- **Enchantment transfer cost:** `enchant_level × anvil_cost` (books use half the item's `anvil_cost` — see `anvil_cost` in `minecraft_enchantments.csv`). Combining two matching levels (`Sharpness IV + IV → V`) charges for the **resulting** level (`V`).
- **Renaming alone:** Costs **`1` level** + penalty, and **does NOT increase** `repair_cost` if no repair/enchant occurs! *(Wait — renaming while combining still adds `1` level.)*

### Optimal Enchanting Order (Binary Tree Method!)
Never chain all books one-by-one onto your sword (that explodes penalty to `1+3+7+15+31` → "Too Expensive!"). Instead, **pair items of equal `uses` in a balanced binary tree**:

```text
Round 1 (0+0 → 1):  [Sword + Most Expensive Book]   [Book2 + Book3]   [Book4 + Book5]
Round 2 (1+1 → 2):  [(Sword+B1) + (B2+B3)]          [(B4+B5) + Book6]
Round 3 (2+2 → 3):  Final Sword — only n=3 (penalty 7!) instead of n=6 ("Too Expensive!")
```

- **Rule of thumb:** Always put the **most expensive** enchantment (high `anvil_cost × level`, e.g., `Swift Sneak III`, `Wind Burst III`, `Soul Speed III`) in the **left** slot with your item **earliest** or merge books into trees so **you pay the high multiplier only once**!

---

## 4. Repairing Items (3 Methods)

| Method | Restores | Keeps Enchantments? | Adds Anvil Penalty? |
| --- | --- | :---: | :---: |
| **Grindstone** (2 same items) | `d1 + d2 + 5% max_dur` | **NO** (strips all non-curse enchants & refunds XP!) | **NO** (resets `repair_cost` to `0`!) |
| **Anvil + Material** (e.g., 1 diamond) | **`25%` max_dur** per material (max 4) | YES | **YES** (`+1` use) |
| **Anvil + Same Item** | `d1 + d2 + 12% max_dur` | YES (merges!) | **YES** (`+1` use) |
| **`Mending` Enchantment** | **`2` durability per `1` XP point** | YES | NO |

- **Mending note:** If multiple equipped items (mainhand, offhand, 4 armor slots) have `Mending`, Minecraft picks **one random** Mending item per XP orb — if it's already full durability, the XP goes straight to your XP bar!

---

## 5. Exact XP Level Formulas

XP required to advance from level `L` to `L + 1`:

| Current Level `L` | XP Needed for `L → L + 1` |
| --- | --- |
| `0 – 15` | `2 * L + 7` |
| `16 – 30` | `5 * L - 38` |
| `31+` | `9 * L - 158` |

**Key Total XP Milestones:**
- Level `0 → 15`: **`315` XP**
- Level `0 → 30`: **`1,395` XP**
- Level `0 → 39`: **`2,920` XP**
- **Death drop:** Players drop `min(7 * level, 100)` XP points — **everything above level ~14 is lost on death**! (Spend levels at `30` rather than hoarding to `100`.)

### Grindstone Disenchanting
- Strips **all non-curse enchantments** from items and books (curses stay permanently!).
- Resets anvil `repair_cost` back to **`0`**.
- Refunds `50% – 100%` of the combined `min_cost` of removed enchantments as XP orbs.
