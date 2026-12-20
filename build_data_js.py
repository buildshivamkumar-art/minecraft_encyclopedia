#!/usr/bin/env python3
"""Bundle all CSVs, JSONs, Markdown guides, and a resolved local texture map into ./data.js.

This lets ./index.html open directly via double-click (file://) with ZERO server required!
Run: python build_data_js.py
"""
import csv
import json
import pathlib

BASE = pathlib.Path(__file__).resolve().parent
DATA_DIR = BASE / 'data'
TEX_ROOT = BASE / 'assets' / 'textures'
OUT_JS = DATA_DIR / 'data.js'

CSV_FILES = [
    ('blocks', 'minecraft_blocks.csv'),
    ('items', 'minecraft_items.csv'),
    ('recipes', 'minecraft_recipes.csv'),
    ('non_crafting_recipes', 'minecraft_non_crafting_recipes.csv'),
    ('foods', 'minecraft_foods.csv'),
    ('entities', 'minecraft_entities.csv'),
    ('effects', 'minecraft_effects.csv'),
    ('potions', 'minecraft_potions.csv'),
    ('brewing_recipes', 'minecraft_brewing_recipes.csv'),
    ('villager_trades', 'minecraft_villager_trades.csv'),
    ('enchantments', 'minecraft_enchantments.csv'),
    ('armor_trims', 'minecraft_armor_trims.csv'),
    ('structures', 'minecraft_structures.csv'),
    ('advancements', 'minecraft_advancements.csv'),
    ('gamerules', 'minecraft_gamerules.csv'),
    ('commands', 'minecraft_commands.csv'),
]


def load_csv(filename: str) -> list[dict[str, str]]:
    with (DATA_DIR / filename).open('r', newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def build_texture_index() -> tuple[dict[str, str], dict[str, str], dict[str, str]]:
    def scan(sub: str) -> dict[str, str]:
        d = TEX_ROOT / sub
        if not d.exists():
            return {}
        return {p.stem: f'assets/textures/{sub}/{p.name}' for p in d.glob('*.png')}
    return scan('item'), scan('block'), scan('mob_effect')


def resolve_texture(bid: str, item_tex: dict[str, str], block_tex: dict[str, str]) -> dict | None:
    """Resolve an item/block ID to either a flat icon ('src') or a 3-face CSS cube ('cube')."""
    # Special iconic 3-face blocks
    CUBE_SPECIAL = {
        'grass_block': ('grass_block_top', 'grass_block_side', 'grass_block_side'),
        'crafting_table': ('crafting_table_top', 'crafting_table_front', 'crafting_table_side'),
        'furnace': ('furnace_top', 'furnace_front', 'furnace_side'),
        'blast_furnace': ('blast_furnace_top', 'blast_furnace_front', 'blast_furnace_side'),
        'smoker': ('smoker_top', 'smoker_front', 'smoker_side'),
        'bookshelf': ('oak_planks', 'bookshelf', 'bookshelf'),
        'tnt': ('tnt_top', 'tnt_side', 'tnt_side'),
        'melon': ('melon_top', 'melon_side', 'melon_side'),
        'pumpkin': ('pumpkin_top', 'pumpkin_side', 'pumpkin_side'),
        'carved_pumpkin': ('pumpkin_top', 'carved_pumpkin', 'pumpkin_side'),
        'jack_o_lantern': ('pumpkin_top', 'jack_o_lantern', 'pumpkin_side'),
        'hay_block': ('hay_block_top', 'hay_block_side', 'hay_block_side'),
        'barrel': ('barrel_top', 'barrel_side', 'barrel_side'),
        'cartography_table': ('cartography_table_top', 'cartography_table_side3', 'cartography_table_side1'),
        'fletching_table': ('fletching_table_top', 'fletching_table_front', 'fletching_table_side'),
        'smithing_table': ('smithing_table_top', 'smithing_table_front', 'smithing_table_side'),
        'loom': ('loom_top', 'loom_front', 'loom_side'),
        'dispenser': ('furnace_top', 'dispenser_front', 'furnace_side'),
        'dropper': ('furnace_top', 'dropper_front', 'furnace_side'),
        'observer': ('observer_top', 'observer_front', 'observer_side'),
        'piston': ('piston_top', 'piston_side', 'piston_side'),
        'sticky_piston': ('piston_top_sticky', 'piston_side', 'piston_side'),
        'target': ('target_top', 'target_side', 'target_side'),
        'jukebox': ('jukebox_top', 'jukebox_side', 'jukebox_side'),
        'podzol': ('podzol_top', 'podzol_side', 'podzol_side'),
        'mycelium': ('mycelium_top', 'mycelium_side', 'mycelium_side'),
        'crimson_nylium': ('crimson_nylium', 'crimson_nylium_side', 'crimson_nylium_side'),
        'warped_nylium': ('warped_nylium', 'warped_nylium_side', 'warped_nylium_side'),
        'dried_kelp_block': ('dried_kelp_top', 'dried_kelp_side', 'dried_kelp_side'),
        'magma_block': ('magma', 'magma', 'magma'),
        'sandstone': ('sandstone_top', 'sandstone', 'sandstone'),
        'red_sandstone': ('red_sandstone_top', 'red_sandstone', 'red_sandstone'),
        'quartz_block': ('quartz_block_top', 'quartz_block_side', 'quartz_block_side'),
        'smooth_quartz': ('quartz_block_bottom', 'quartz_block_bottom', 'quartz_block_bottom'),
        'basalt': ('basalt_top', 'basalt_side', 'basalt_side'),
        'polished_basalt': ('polished_basalt_top', 'polished_basalt_side', 'polished_basalt_side'),
        'bone_block': ('bone_block_top', 'bone_block_side', 'bone_block_side'),
        'ancient_debris': ('ancient_debris_top', 'ancient_debris_side', 'ancient_debris_side'),
        'beehive': ('beehive_end', 'beehive_front', 'beehive_side'),
        'bee_nest': ('bee_nest_top', 'bee_nest_front', 'bee_nest_side'),
        'crafter': ('crafter_top', 'crafter_north', 'crafter_east'),
        'sculk_catalyst': ('sculk_catalyst_top', 'sculk_catalyst_side', 'sculk_catalyst_side'),
        'respawn_anchor': ('respawn_anchor_top', 'respawn_anchor_side0', 'respawn_anchor_side0'),
    }
    if bid in CUBE_SPECIAL:
        t, f, s = CUBE_SPECIAL[bid]
        if t in block_tex and f in block_tex and s in block_tex:
            return {'cube': [block_tex[t], block_tex[f], block_tex[s]]}

    # Exact item texture wins (tools, foods, doors, signs, dyes, buckets, etc.)
    if bid in item_tex:
        return {'src': item_tex[bid], 'kind': 'item'}

    # Exact block texture
    if bid in block_tex:
        return {'src': block_tex[bid], 'kind': 'block'}

    # Generic wood/waxed/log/stem/wood/face fallbacks
    clean = bid.removeprefix('waxed_')
    if clean != bid:
        r = resolve_texture(clean, item_tex, block_tex)
        if r:
            return r

    # Log/stem with _top + main
    if bid.endswith(('_log', '_stem')) and f'{bid}_top' in block_tex and bid in block_tex:
        return {'cube': [block_tex[f'{bid}_top'], block_tex[bid], block_tex[bid]]}
    if bid.endswith('_wood'):
        base_log = bid[:-5] + '_log'
        if base_log in block_tex:
            return {'cube': [block_tex[base_log], block_tex[base_log], block_tex[base_log]]}
    if bid.endswith('_hyphae'):
        base_stem = bid[:-7] + '_stem'
        if base_stem in block_tex:
            return {'cube': [block_tex[base_stem], block_tex[base_stem], block_tex[base_stem]]}

    # Side/top/front variations
    for suffix in ('_front', '_side', '_top', '_front_on', '_on', '_0', '_stage0', '_bottom', '_end'):
        cand = bid + suffix
        if cand in block_tex:
            return {'src': block_tex[cand], 'kind': 'block'}
        if cand in item_tex:
            return {'src': item_tex[cand], 'kind': 'item'}

    # Shape suffix fallbacks (stairs, slab, wall, fence, fence_gate, button, pressure_plate, carpet, banner, pane)
    shape_rules = [
        ('_stairs', ['', 's', '_planks', '_block']),
        ('_slab', ['', 's', '_planks', '_block']),
        ('_wall', ['', 's', '_planks', '_block']),
        ('_fence_gate', ['_planks', '']),
        ('_fence', ['_planks', '']),
        ('_button', ['_planks', '']),
        ('_pressure_plate', ['_planks', '']),
        ('_carpet', ['_wool']),
        ('_banner', ['_wool']),
        ('_bed', ['_wool']),
        ('_stained_glass_pane', ['_stained_glass']),
        ('_glass_pane', ['_glass']),
        ('_shulker_box', ['_wool']),
        ('_shelf', ['_planks']),
        ('_brick_stairs', ['_bricks']),
        ('_brick_slab', ['_bricks']),
        ('_brick_wall', ['_bricks']),
        ('_tile_stairs', ['_tiles']),
        ('_tile_slab', ['_tiles']),
        ('_tile_wall', ['_tiles']),
        ('_mosaic_stairs', ['_mosaic']),
        ('_mosaic_slab', ['_mosaic']),
        ('_copper_golem_statue', ['_copper', '']),
    ]
    for suf, reps in shape_rules:
        if bid.endswith(suf):
            stem = bid[:-len(suf)]
            # Fix singular brick/stone/etc.
            if stem == 'brick':
                candidates = ['bricks']
            elif stem == 'nether_brick':
                candidates = ['nether_bricks']
            elif stem == 'red_nether_brick':
                candidates = ['red_nether_bricks']
            elif stem == 'stone_brick':
                candidates = ['stone_bricks']
            elif stem == 'mossy_stone_brick':
                candidates = ['mossy_stone_bricks']
            elif stem == 'deepslate_brick':
                candidates = ['deepslate_bricks']
            elif stem == 'deepslate_tile':
                candidates = ['deepslate_tiles']
            elif stem == 'mud_brick':
                candidates = ['mud_bricks']
            elif stem == 'end_stone_brick':
                candidates = ['end_stone_bricks']
            elif stem == 'polished_blackstone_brick':
                candidates = ['polished_blackstone_bricks']
            elif stem == 'prismarine_brick':
                candidates = ['prismarine_bricks']
            elif stem == 'resin_brick':
                candidates = ['resin_bricks']
            elif stem == 'cinnabar_brick':
                candidates = ['cinnabar_bricks']
            elif stem == 'packed_ice_brick':
                candidates = ['packed_ice_bricks']
            elif stem == 'snow_brick':
                candidates = ['snow_bricks']
            elif stem == 'polished_calcite_brick':
                candidates = ['polished_calcite_bricks']
            elif stem == 'wooden':
                candidates = ['oak_planks']
            else:
                candidates = [stem + rep for rep in reps]
            for c in candidates:
                if c in block_tex:
                    return {'src': block_tex[c], 'kind': 'block'}
                if c in item_tex:
                    return {'src': item_tex[c], 'kind': 'item'}

    # Specific well-known aliases
    ALIASES = {
        'chest': 'oak_planks',
        'trapped_chest': 'oak_planks',
        'ender_chest': 'obsidian',
        'shulker_box': 'purple_shulker_box',
        'decorated_pot': 'terracotta',
        'copper_golem_statue': 'copper_block',
        'snow': 'snow',
        'snow_block': 'snow',
        'smooth_stone': 'smooth_stone',
        'moss_carpet': 'moss_block',
        'pale_moss_carpet': 'pale_moss_block',
        'azalea': 'azalea_top',
        'flowering_azalea': 'flowering_azalea_top',
        'big_dripleaf': 'big_dripleaf_top',
        'small_dripleaf': 'small_dripleaf_top',
        'pink_petals': 'pink_petals',
        'wildflowers': 'wildflowers',
        'leaf_litter': 'leaf_litter',
        'sunflower': 'sunflower_front',
        'lilac': 'lilac_top',
        'peony': 'peony_top',
        'rose_bush': 'rose_bush_top',
        'tall_grass': 'tall_grass_top',
        'large_fern': 'large_fern_top',
        'pitcher_plant': 'pitcher_plant_top',
        'tipped_arrow': 'tipped_arrow_head',
        'filled_map': 'filled_map',
        'map': 'map',
        'enchanted_book': 'enchanted_book',
        'written_book': 'written_book',
        'writable_book': 'writable_book',
        'potion': 'potion',
        'splash_potion': 'splash_potion',
        'lingering_potion': 'lingering_potion',
        'head': 'skeleton_skull',
        'skeleton_skull': 'bone_block_side',
        'wither_skeleton_skull': 'coal_block',
        'creeper_head': 'lime_wool',
        'zombie_head': 'green_terracotta',
        'piglin_head': 'pink_terracotta',
        'dragon_head': 'black_concrete',
        'shield': 'oak_planks',
        'banner': 'white_wool',
        'scaffolding': 'scaffolding_top',
        'anvil': 'anvil_top',
        'chipped_anvil': 'chipped_anvil_top',
        'damaged_anvil': 'damaged_anvil_top',
        'grindstone': 'grindstone_side',
        'stonecutter': 'stonecutter_top',
        'enchanting_table': 'enchanting_table_top',
        'composter': 'composter_side',
        'lectern': 'lectern_top',
        'bell': 'gold_block',
        'lightning_rod': 'copper_block',
        'conduit': 'prismarine_bricks',
        'beacon': 'beacon',
        'slime_block': 'slime_block',
        'honey_block': 'honey_block_top',
        'clock': 'clock_00',
        'compass': 'compass_00',
        'recovery_compass': 'recovery_compass_00',
        'crossbow': 'crossbow_standby',
        'enchanted_golden_apple': 'golden_apple',
        'heavy_weighted_pressure_plate': 'iron_block',
        'light_weighted_pressure_plate': 'gold_block',
        'dried_ghast': 'dried_ghast_hydration_0_north',
        'copper_chest': 'copper_block',
        'exposed_copper_chest': 'exposed_copper',
        'weathered_copper_chest': 'weathered_copper',
        'oxidized_copper_chest': 'oxidized_copper',
        'smooth_quartz_slab': 'quartz_block_bottom',
        'smooth_quartz_stairs': 'quartz_block_bottom',
        'smooth_sandstone': 'sandstone_top',
        'smooth_sandstone_slab': 'sandstone_top',
        'smooth_sandstone_stairs': 'sandstone_top',
        'smooth_red_sandstone': 'red_sandstone_top',
        'smooth_red_sandstone_slab': 'red_sandstone_top',
        'smooth_red_sandstone_stairs': 'red_sandstone_top',
    }
    if bid in ALIASES:
        a = ALIASES[bid]
        if a in item_tex:
            return {'src': item_tex[a], 'kind': 'item'}
        if a in block_tex:
            return {'src': block_tex[a], 'kind': 'block'}

    return None


def main() -> None:
    item_tex, block_tex, effect_tex = build_texture_index()
    data: dict = {
        'meta': {
            'version': '26.4.1',
            'textures': {
                'item': len(item_tex),
                'block': len(block_tex),
                'mob_effect': len(effect_tex),
            },
        },
        'tables': {},
        'json': {},
        'guides': [],
        'textures': {},
        'effect_textures': effect_tex,
    }

    for key, fname in CSV_FILES:
        data['tables'][key] = load_csv(fname)

    # Include resolved tags (only item_tags needed for clicking/expanding recipe tags)
    tags_obj = json.loads((DATA_DIR / 'minecraft_tags.json').read_text(encoding='utf-8'))
    data['json']['item_tags'] = tags_obj['item_tags']

    # Include compact command metadata (without giant raw trees if needed? Actually commands.json is 1.1 MB — include full summary + top-level subcommands!)
    cmd_obj = json.loads((DATA_DIR / 'minecraft_commands.json').read_text(encoding='utf-8'))
    compact_cmds = {}
    for cid, cdata in cmd_obj['commands'].items():
        tree = cdata.get('brigadier_tree', {})
        compact_cmds[cid] = {
            'subcommands': sorted(tree.get('children', {}).keys()),
            'executable': bool(tree.get('executable', False)),
        }
    data['json']['command_branches'] = compact_cmds

    # Collect Markdown guides
    guides_dir = BASE / 'guides'
    guide_files = [
        ('Biomes Guide (68)', guides_dir / 'minecraft_biomes.md'),
        ('Tools, Armor & Safety Gear', guides_dir / 'minecraft_gear.md'),
        ('Structures Overview (52)', guides_dir / 'minecraft_structures.md'),
    ]
    if guides_dir.exists():
        for p in sorted(guides_dir.glob('*.md')):
            if p.name in ('minecraft_biomes.md', 'minecraft_gear.md', 'minecraft_structures.md'):
                continue
            if p.name == 'README.md':
                guide_files.insert(0, ('Tech Book Index', p))
            else:
                label = p.stem.replace('_', ' ').title()
                guide_files.append((label, p))
    for title, gp in guide_files:
        if gp.exists():
            data['guides'].append({
                'id': gp.stem,
                'title': title,
                'path': str(gp.relative_to(BASE)).replace('\\', '/'),
                'content': gp.read_text(encoding='utf-8'),
            })

    # Build resolved texture map for all block/item IDs and recipe ingredients
    ids_to_map = set()
    for r in data['tables']['blocks']:
        ids_to_map.add(r['id'])
    for r in data['tables']['items']:
        ids_to_map.add(r['id'])
    for r in data['tables']['entities']:
        if r['spawn_egg'] != 'NULL':
            ids_to_map.add(r['spawn_egg'])
    for r in data['tables']['armor_trims']:
        ids_to_map.add(r['item_id'])
    for r in data['tables']['recipes']:
        for s in ('1', '2', '3', '4', '5', '6', '7', '8', '9'):
            v = r[s]
            if v != '00' and not v.startswith('#'):
                ids_to_map.add(v)

    resolved = 0
    missing = []
    for bid in sorted(ids_to_map):
        res = resolve_texture(bid, item_tex, block_tex)
        if res:
            data['textures'][bid] = res
            resolved += 1
        else:
            missing.append(bid)

    OUT_JS.write_text(
        'window.MC_DB = ' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n',
        encoding='utf-8',
    )
    print(f"Wrote: {OUT_JS} ({OUT_JS.stat().st_size:,} bytes)")
    print(f"Mapped textures: {resolved} / {len(ids_to_map)} ({resolved/len(ids_to_map)*100:.1f}%)")
    if missing:
        print(f"Missing ({len(missing)}): {missing[:25]}")


if __name__ == '__main__':
    main()
