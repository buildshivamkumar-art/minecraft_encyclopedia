# 01 — Time, Ticks, Day/Moon Cycle, Weather, Sleep & Phantoms

Reference for **Minecraft: Java Edition 26.4 / 26.4.1**. Uses exact 26.x snake_case gamerules (e.g., `advance_time`, `spawn_phantoms`, `players_sleeping_percentage`).

---

## 1. Game Ticks (TPS & Timing Conversions)

Minecraft runs its simulation on a fixed heartbeat called a **game tick** (default: **20 ticks per second / 20 TPS**, or **50 ms per tick**).

| Unit | Game Ticks | Redstone Ticks | Real-Time Duration |
| --- | ---: | ---: | --- |
| 1 game tick (gt) | 1 | 0.5 | 0.05 sec (50 ms) |
| 1 redstone tick (rt) | 2 | 1 | 0.10 sec (100 ms) |
| 1 second | 20 | 10 | 1 sec |
| 1 Minecraft minute | ~16.67 | ~8.33 | 0.833 sec |
| 1 Minecraft hour | 1,000 | 500 | 50 sec |
| 1 Minecraft day | **24,000** | 12,000 | **20 min** |
| 1 lunar cycle (8 days) | 192,000 | 96,000 | 2 hr 40 min |

- **Changing tick rate:** `/tick rate <1–10000>` alters TPS without breaking relative game logic.
- **Freezing / stepping:** `/tick freeze`, `/tick step <ticks>`, `/tick sprint <ticks>`, `/tick unfreeze`.
- **Day-length rule:** gamerule `advance_time` (`true`/`false`) pauses or resumes the sun, moon, and day counter.
- **Daylight vs. TPS lag:** If server TPS drops below 20 (MSPT > 50 ms), real-world time for a Minecraft day stretches proportionally (`24,000 / actual_TPS` seconds).

---

## 2. The 24,000-Tick Day-Night Cycle

| Time (`ticks`) | Clock Equivalent | Event / Threshold |
| ---: | --- | --- |
| `0` | 06:00 AM | Sunrise begins (`day` preset = `1000`) |
| `6,000` | 12:00 PM | Noon (`noon` preset) — sun directly overhead |
| `12,000` | 06:00 PM | Sunset starts; **beds become usable in rain/thunder at `12,010`** |
| `12,542` | 06:32 PM | **Beds become usable in clear weather** (stops at `23,460`) |
| `13,000` | 07:00 PM | `night` preset; surface **hostile mobs begin spawning** (clear weather) |
| `13,188` | 07:11 PM | Internal sky light drops enough for **monsters to spawn** under open sky |
| `18,000` | 12:00 AM | Midnight (`midnight` preset) |
| `22,300` | 04:18 AM | Dawn brightens; mob spawning stops shortly after (`22,812` clear weather) |
| `23,000` | 05:00 AM | Undead mobs begin **burning in sunlight** (clear weather, unshaded) |
| `23,460` | 05:27 AM | Last tick players can enter a bed in clear weather |
| `24,000` | 06:00 AM | Rolls over to `0` of the next day; moon phase advances |

- **Villager schedule anchors** (approximate ticks): Wake `0`, Work `2,000–9,000`, Gather at bell `9,000–11,000`, Head home/Sleep `12,000–24,000`.
- **Daylight Detector** measures internal sky light (`0–15`), outputting redstone strength that peaks near tick `6,000` (inverted detector outputs max at night).

---

## 3. Moon Phases (8-Day Cycle)

`phase = floor(day_time / 24000) mod 8`

| Phase | Name | Surface Slime Multiplier (Swamps) | Black Cat Spawn (Swamp Huts) | Local Difficulty Effect |
| ---: | --- | --- | --- | --- |
| `0` | **Full Moon** | **100%** (highest) | Normal | **Maximum** bonus (+0.25 clamped) |
| `1` | Waning Gibbous | 75% | Normal | High |
| `2` | Last Quarter | 50% | Normal | Moderate |
| `3` | Waning Crescent | 25% | Normal | Low |
| `4` | **New Moon** | **0%** (no swamp slimes!) | Normal | Minimum (0.0) |
| `5` | Waxing Crescent | 25% | Normal | Low |
| `6` | First Quarter | 50% | Normal | Moderate |
| `7` | Waxing Gibbous | 75% | Normal | High |

- **Full Moon also boosts:** Witch/Spider status effects on Hard, zombie equipment chances, and **Cats** spawning with extra black coats around Swamp Huts on a full moon.
- **Note:** Slime **chunks** (`Y < 40`) ignore moon phase completely — only **Swamp** surface spawns (`Y = 51–69`) check it.

---

## 4. Weather Mechanics

Controlled by gamerule `advance_weather` (`true`/`false`) and `/weather clear|rain|thunder [<duration>]`.

- **Clear weather duration:** `12,000–180,000` ticks (10 min – 2.5 hr).
- **Rain duration:** `12,000–24,000` ticks (10 – 20 min).
- **Thunderstorm duration:** `3,600–15,600` ticks (3 – 13 min).
- **Sleeping resets weather:** Completing a sleep cycle **clears rain/thunder** and resets the weather timer.
- **Biome precipitation rules:**
  - `has_precipitation = false` (Desert, Savanna, Badlands, Nether, End): never rains or snows visually (though thunderstorms still darken sky and allow Channeling/sleeping during storms).
  - Snow vs. rain depends on local temperature `< 0.15` (decreases with altitude above `Y = 80`).
- **Sky light penalty:**
  - **Rain:** internal sky light drops from `15` → **`12`** (undead stop burning; **daylight monsters can spawn under cover or during storms**).
  - **Thunderstorm:** effective sky light for mob spawning drops to **`10`** (hostile mobs spawn openly on the surface during the day; **beds are usable anytime**; **Trident `Channeling`** works; **skeleton traps** can spawn).
- **Snow accumulation:** Controlled by gamerule `max_snow_accumulation_height` (default `1` layer; up to `8` = full block).
- **Lightning:** Random strikes only occur in **loaded** chunks during thunderstorms (`1 / 100,000` chance per chunk per tick). Turns:
  - Pig → Zombified Piglin
  - Villager → Witch
  - Creeper → Charged Creeper
  - Red Mooshroom ↔ Brown Mooshroom
  - De-oxidizes nearby Copper blocks (lightning rods attract strikes within a **128-block** radius!).

---

## 5. Sleep & Respawn Mechanics

- **When you can sleep (Overworld):**
  - Clear weather: ticks `12,542–23,460`
  - Rain: ticks `12,010–23,999`
  - Thunderstorm: **any time**
- **Restrictions:**
  - Fails if a hostile mob is within **8 blocks horizontally** and **5 blocks vertically** of the bed center.
  - Fails if player is more than **3 blocks** from the bed or blocked.
  - **Multiplayer threshold:** gamerule `players_sleeping_percentage` (default `100`). Setting `0` skips night when 1 player sleeps; `50` requires half of Overworld players.
- **Exploding beds:** Using a bed in the **Nether** or **The End** causes an explosion of **power 5** (stronger than TNT's power 4) and sets fire to surrounding blocks.
- **Straw Beds (26.3+):** Single-use bed crafted from hay bales / found at Abandoned Camps — skips the night **without** updating your spawn point.
- **Respawn Anchor (Nether):** Charged with up to **4 glowstone**; sets Nether respawn (uses 1 charge per death). Explodes with **power 5** if clicked in Overworld or End.
- **Respawn scatter:** Gamerule `respawn_radius` (default `10`) randomly scatters players spawning at **world spawn** (not beds).

---

## 6. Phantom Spawning Mechanics

Controlled by gamerule `spawn_phantoms` (default `true`).

- **Counter tracked per player:** `minecraft:time_since_rest` (in ticks, reset to `0` the moment you **leave** a bed after sleeping — you do **not** have to skip the whole night; even briefly entering a bed resets it!).
- **Minimum threshold:** **`72,000` ticks** (**3 full Minecraft days / 60 real minutes**).
- **Spawn check interval:** Every **`1,200–2,400` ticks** (60–120 seconds) at night or during a thunderstorm.
- **Spawn conditions (ALL required):**
  1. Player is in the **Overworld**, **not in Spectator mode**, and above **sea level (`Y >= 63` or block sky light >= 1)**.
  2. **No solid/light-blocking block** directly above the player's head (clear sky access).
  3. Sky light at player's feet is **`< 4`** (night / thunderstorm).
  4. Spawn location chosen **20–34 blocks above** the player, up to **±9 blocks horizontally**.
- **Spawn probability formula:**
  ```text
  chance = (time_since_rest - 72000) / time_since_rest
  ```
  - At exactly 3 days (`72,000` ticks): `0%`
  - At 4 days (`96,000` ticks): `25%` per attempt
  - At 5 days (`120,000` ticks): `40%` per attempt
  - At 6 days (`144,000` ticks): `50%` per attempt
- **Pack size per spawn:** `1 + random(0 .. local_difficulty_floor)` (1–2 on Easy, 1–3 on Normal, 1–4 on Hard).
- **Cats deter phantoms:** Cats hiss at phantoms within **16 blocks**, forcing them to stay away.
- **Other uses:** Phantom membranes repair **Elytra** and brew **Slow Falling** potions.

---

## 7. Local & Regional Difficulty

Each chunk tracks **inhabited time** (increases while players are inside). Regional difficulty scales from:
- Base difficulty (`Peaceful=0`, `Easy=1`, `Normal=2`, `Hard=3`)
- World day time (ramps up over first **63 hours** of total playtime)
- Chunk inhabited time (caps at **50 hours** per chunk)
- Moon phase (max bonus on Full Moon)

**What Regional Difficulty affects:** Armor/weapon spawn rates on zombies/skeletons, spider potion effects (Hard), chance of villagers turning into zombie villagers (`0%` Easy, `50%` Normal, `100%` Hard), phantom pack size, and pillager/mob gear enchantments.
