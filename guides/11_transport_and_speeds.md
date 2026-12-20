# 11 — Transport, Mobility & Exact Speed Comparison

Reference for **Minecraft: Java Edition 26.4 / 26.4.1**. Speeds in **blocks per second (bps)** (multiply by `8` for effective Overworld speed when travelling on the **Nether roof**!).

---

## 1. Complete Travel Speed Table

| Method | Speed (blocks/sec) | Nether-Equivalent (OW bps) | Notes / Requirements |
| --- | ---: | ---: | --- |
| Sneaking | `1.30` | `10.4` | `Swift Sneak III` boosts to **`~3.23` bps** |
| Walking | `4.32` | `34.6` | Standard base movement speed |
| Sprinting | `5.61` | `44.9` | Stops when food `≤ 6` |
| Sprint-Jumping (flat) | `~7.13` | `~57.0` | Fastest early-game foot speed (high hunger cost) |
| Sprint-Jumping on **Ice** (2-high ceiling) | `~16.9` | `~135` | Head-hitter sprint jump on ice/packed ice |
| **Soul Speed III** on Soul Sand/Soil | `~8.4` | `~67` | Uses boot durability while sprinting |
| **Pig** (Saddled + Carrot on a Stick) | `~5.2` (boost) | `~41.6` | Cheap fun mount; slower than horses |
| **Strider** on Lava (Warped Fungus) | `~4.1` (boost) | `~32.8` | Safe lava traversal across Nether oceans |
| **Happy Ghast** (Harness, sky flight) | `~3.6` | `~28.8` | Carries up to **4 players** steadily; great for sky building |
| **Camel / Camel Husk** | `~6.8` (dash up to `22`) | `~54` | Steps over `1.5`-tall fences; carries **2 players**; tall safety against zombies |
| **Horse** (avg → max bred) | `4.8 – 14.57` | `38 – 117` | Jumps `1.25 – 5.5` blocks high depending on stats |
| **Nautilus / Zombie Nautilus** (underwater) | `~6.5` (plus dash!) | — | Grants **`breath_of_the_nautilus`** (infinite air while mounted!) |
| **Minecart** (powered rails, default) | **`8.0`** | `64` | Gamerule `max_minecart_speed` (default `8` bps in 26.4) |
| **Boat** (on water) | **`8.0`** | `64` | Carries 2 entities; zero hunger cost |
| **Riptide III** Trident (in rain/water) | `~20–30+` | — | Combines insanely well with **Elytra** in rain! |
| **Elytra** (unboosted optimal glide) | `~30–33` | `~240–264` | Optimal pitch `-40°` dive / `+40°` climb for infinite altitude? *(slowly loses Y)* |
| **Elytra + Firework Rockets** | **`~33.5`** | **`~268`** | Standard endgame long-distance travel (horizontal cruise) |
| **Boat on Normal / Packed Ice** | **`40.0`** | **`320`** | Zero hunger, carries 2 players/mobs |
| **Boat on Blue Ice** | **`72.73`** | **`581.8`** | **Fastest sustained horizontal travel in Minecraft!** |
| **Upward Bubble Column** (Soul Sand) | `~11.0` | — | Instant water elevator up |
| **Downward Bubble Column** (Magma Block) | `~4.5` | — | Pulls down (sneak on magma to avoid fire dmg!) |
| **Dolphin's Grace + Depth Strider III** | **`~36–40+`** | — | Fastest sustained swimming (needs dolphin nearby + sprint) |

---

## 2. Ice Highway Building Tip (Nether Roof!)
- Build at **`Y = 128+`** on the Nether roof using **Blue Ice** spaced **every 2nd block** (1-block air gap between ice blocks? Even alternating Blue Ice stripes work as long as the boat hitbox touches ice!) and **buttons/carpets** on top if you need spawn-proofing (note: bedrock roof naturally spawns nothing!).
- At `72.7 bps` on Blue Ice on the Nether roof, travelling **10,000 blocks in the Overworld** takes only:
  ```text
  (10,000 / 8) / 72.73 ≈ 17.2 seconds!
  ```
- **Guard rails:** Use glass panes, walls, or trapdoors along edges so you never drift off the highway.

---

## 3. Nether vs. Overworld Speed Quick Conversion
- **`1` block/sec in Nether = `8` blocks/sec in Overworld** (`X`/`Z` only).
- **Safe fast-travel checklist:**
  - Carrying a spare **flint_and_steel** + **10 obsidian** prevents ever getting stranded in the Nether.
  - Pair **Ender Pearl Stasis Chambers** (chunk-loading pearl suspended over soul sand bubble column + trapdoor/daylight/calibrated sculk) for instant cross-world teleportation!
