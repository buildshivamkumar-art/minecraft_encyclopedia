# 04 — Combat, Armor, Toughness, Hunger, Healing & Fall Damage

Reference for **Minecraft: Java Edition 26.4 / 26.4.1**. Exact formulas for damage mitigation, attack cooldowns, critical hits, food/saturation, and survival hazards.

---

## 1. Attack Cooldown & Sweeping Attacks

Every melee weapon has an **attack speed** (`S`, attacks per second). Full recharge takes:

```text
recharge_ticks = 20 / S
```

| Weapon | Attack Speed (`S`) | Recharge Time |
| --- | ---: | ---: |
| Swords | `1.6` | `12.5` ticks (`0.625s`) |
| Trident | `1.1` | `~18.2` ticks (`0.91s`) |
| Diamond / Netherite Axe | `1.0` | `20` ticks (`1.00s`) |
| Iron Axe | `0.9` | `~22.2` ticks (`1.11s`) |
| Wooden / Stone / Copper Axe | `0.8` | `25` ticks (`1.25s`) |
| Mace | `0.6` | `~33.3` ticks (`1.67s`) |
| Spears | `0.87 – 1.54` | `13 – 23` ticks (tier dependent) |

- **Spam-clicking penalty:** Attacking before full charge scales damage by:
  ```text
  multiplier = 0.2 + ((ticks_since_last / recharge_ticks) ^ 2) * 0.8
  ```
- **Critical Hit (×1.5 damage):** Requires ALL of:
  - Attack charge **`> 84.8%`**
  - Player is **falling** (`fallDistance > 0`, not on ground)
  - Not on a ladder/vine, not in water, not blinded, not riding an entity, **not sprinting**
- **Sweeping Attack (Swords only):**
  - Requires charge `> 84.8%`, standing on ground, moving slower than sprinting, **not** a critical hit.
  - Deals `1 + sword_damage × (lvl / (lvl + 1))` with `Sweeping Edge` to nearby entities inside a `1 × 0.25 × 1` expanded box.
- **Invulnerability Frames (i-frames):** After taking damage, entities get **`10` ticks (0.5s)** of immunity to equal or lower hits (a strictly stronger hit during i-frames deals the **difference**: `new_dmg - old_dmg`).

---

## 2. Exact Armor, Toughness & Enchantment Mitigation

### 2.1 Step 1 — Armor & Toughness Formula
Given raw incoming damage `d`, total armor points `a` (max `20`), and total toughness `t` (Diamond = `8`, Netherite = `12`):

```text
effective_armor = max(a / 5, a - (4 * d) / (t + 8))
effective_armor = min(20, effective_armor)
damage_after_armor = d * (1 - effective_armor / 25)
```

- **Key intuition:** At `20` armor against small hits, armor blocks up to **`80%`** of damage.
- Against **huge hits** (like a Warden sonic-free melee hit of `30` damage or TNT), low toughness drops your effective armor drastically — **this is why Diamond (`t=8`) and Netherite (`t=12`) massively outperform Iron (`t=0`) against bosses & explosions!**

### 2.2 Step 2 — Enchantment Protection (EPF)
After armor, Enchantment Protection Factor (`EPF`) applies, **capped at `20`** (`80%` extra reduction!):

| Enchantment | EPF per Level | Applies To |
| --- | :---: | --- |
| `protection` | **`1`** | Almost all damage (except void, starvation, `/kill`, sonic boom) |
| `fire_protection` | **`2`** | Fire, lava, magma, blaze fireballs (also reduces burn time `15%/lvl`) |
| `blast_protection` | **`2`** | Explosions (also reduces explosion knockback `15%/lvl`) |
| `projectile_protection` | **`2`** | Arrows, tridents, fireballs, shulker bullets, llama spit |
| `feather_falling` | **`3`** | Fall damage & ender pearl teleport damage |

```text
damage_after_enchants = damage_after_armor * (1 - min(20, total_EPF) / 25)
```

- **Full Protection IV set:** `total_EPF = 4 × 4 = 16` → **`64%`** reduction *on top of* armor!
- **Wait — `feather_falling IV` (`12` EPF) + two `protection IV` (`8` EPF) = `20` EPF** → hits the **maximum 80% cap** against fall damage!
- **Step 3 — Resistance effect:** Each level of `resistance` reduces remaining damage by **`20%`** (Level V = **`100%`** immunity to normal damage!).
- **What bypasses armor?** Void, starvation, poison, wither, freezing (mostly bypassed/special), magic/instant damage, suffocation, drowning, **Warden's sonic boom** (bypasses armor, shields, AND Protection enchantments — only Resistance helps!).

---

## 3. Special Weapons (Mace, Spear, Shield)

- **Mace Smash Attack:** Triggers when falling **`> 1.5` blocks** (negates fall damage on hit!):
  - First 3 blocks: **`+4` dmg/block**
  - Next 5 blocks (4–8): **`+2` dmg/block**
  - Every block beyond 8: **`+1` dmg/block**
  - `Density`: adds `+(0.5 × level)` dmg per block fallen.
  - `Breach`: ignores `(15 × level)%` of target armor (up to `60%` at IV!).
  - `Wind Burst`: bounces the attacker upward on hit.
- **Spear (26.x):** Longer melee reach, piercing jab, and velocity-scaled charge attacks (stronger while riding horses/camels/nautiluses or gliding). `Lunge` applies a forward impulse on piercing attack (costs extra hunger exhaustion & 1 durability).
- **Shield:** Blocks **100%** of directional melee and arrow/trident damage. Axe hits disable shields for **`100` ticks (5 seconds)** (base 25% + 5% per Efficiency level + 75% when sprinting).

---

## 4. Fall Damage & Negation

```text
fall_damage = ceil(fall_distance - 3)
```
*(In half-hearts! So falling **4 blocks** = `1` HP / 0.5 heart; **23 blocks** = `20` HP / fatal without armor/Feather Falling.)*

| Safe Landing Method | Effect on Fall Damage |
| --- | --- |
| Water (`1+` block deep) | **0% (100% negated)** |
| Powder Snow (works in Nether!) | **0% (100% negated)** |
| Cobweb / Sweet Berry Bush (partial) / Vines / Ladder | **0% (100% negated)** |
| Slime Block *(without holding Sneak!)* | **0% (100% negated + bounce)** |
| Hay Bale | **`20%` taken (80% reduced)** |
| Bed | **`50%` taken + bounce** |
| Boat (riding inside) | **0% in Java** (check height edge cases; reliable when exiting safely or riding into water) |
| Mace Smash Hit | **0% (100% negated on successful hit)** |
| Wind Charge / Slow Falling | Resets fall distance / **0%** |

---

## 5. Hunger, Saturation, Exhaustion & Healing

Players have **3 hidden/visible meters**:
- **Food level:** `0 – 20` (10 drumsticks)
- **Saturation:** `0 – food_level` (invisible yellow buffer; **always drained BEFORE food level drops!**)
- **Exhaustion:** `0.0 – 4.0` (every time it hits **`4.0`**, it resets by `-4.0` and subtracts **`1`** from Saturation — or Food if Saturation = `0`).

### Common Exhaustion Costs
| Action | Exhaustion |
| --- | ---: |
| Breaking a block | `0.005` |
| Swimming / Sprinting (per meter) | `0.01` / `0.1` |
| Jumping / Sprint-Jumping | `0.05` / `0.2` |
| Attacking an enemy / Taking damage | `0.1` |
| Natural health regeneration (1 HP) | `6.0` |
| `Lunge` enchantment impulse | `4.0 × level` |

### Natural Healing Rules (Gamerule `natural_health_regeneration = true`)
- **Fast Heal (Saturation heal):** When `food = 20` AND `saturation > 0` → heals **`1` HP every `10` ticks (0.5s)**! *(This is why **Golden Carrots** [14.4 sat] and **Steak / Porkchop** [12.8 sat] dominate combat!)*
- **Normal Heal:** When `food >= 18` → heals **`1` HP every `80` ticks (4s)**.
- **Starvation (`food = 0`):** Deals `1` HP every `80` ticks (4s):
  - Easy: stops at **`10` HP** (5 hearts)
  - Normal: stops at **`1` HP** (0.5 heart)
  - Hard: **kills the player**

---

## 6. Oxygen, Freezing & Fire Timing

- **Drowning:** Max air = **`300` ticks (15s)**; loses 1/tick underwater; takes `2` HP/sec at `0` air. `Respiration` extends air time (`+15s` per level + chance to ignore drowning damage). `turtle_helmet` adds `10s`; `breath_of_the_nautilus` pauses oxygen loss while mounted.
- **Freezing (Powder Snow / `freezing` effect):** Reaches full freeze at **`140` ticks (7s)**, then deals **`1` HP every `40` ticks (2s)** (5× damage to fire mobs like Blazes, Magma Cubes, Striders!). **Any 1 leather armor piece** blocks powder snow freezing.
- **Fire / Lava:** Standing in fire deals `1` HP/sec; Lava deals **`4` HP every 0.5s** (`8` HP/sec) + sets on fire.
- **Max Entity Cramming:** More than **`24`** colliding entities in one block take `6` HP/sec (gamerule `max_entity_cramming`).
