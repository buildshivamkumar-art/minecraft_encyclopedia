#!/usr/bin/env python3
"""Health-check validator for the Minecraft Encyclopedia Database (Java 26.4 / 26.4.1).

Run: python validate.py
"""
import csv
import json
import pathlib
import sys

BASE = pathlib.Path(__file__).resolve().parent
DATA_DIR = BASE / 'data'

CSV_SCHEMAS = {
    'minecraft_blocks.csv': ['id', 'namespace', 'craftable'],
    'minecraft_items.csv': ['id', 'namespace', 'craftable'],
    'minecraft_recipes.csv': ['id', 'recipe_type', 'result_count', '1', '2', '3', '4', '5', '6', '7', '8', '9'],
    'minecraft_non_crafting_recipes.csv': [
        'recipe_id', 'recipe_type', 'station', 'ingredient', 'template', 'addition',
        'result', 'result_count', 'cooking_time_ticks', 'experience', 'pattern',
    ],
    'minecraft_foods.csv': [
        'id', 'nutrition', 'saturation', 'saturation_ratio', 'can_always_eat',
        'consume_seconds', 'effects', 'notes',
    ],
    'minecraft_entities.csv': [
        'id', 'category', 'behavior', 'survival_possible', 'health',
        'attack_damage', 'armor', 'movement_speed', 'dimension',
        'tameable', 'breedable', 'boss', 'width', 'height',
        'xp_drop', 'primary_drops', 'spawn_egg',
    ],
    'minecraft_effects.csv': [
        'id', 'type', 'instant', 'potion_available', 'beacon_effect',
        'suspicious_stew', 'removal_milk', 'effect_summary', 'primary_sources',
    ],
    'minecraft_potions.csv': [
        'id', 'tier', 'effect_id', 'amplifier', 'duration_ticks', 'duration_formatted',
        'survival_brewable', 'splash_available', 'lingering_available', 'tipped_arrow_available',
        'brew_from_potion', 'brew_reagent',
    ],
    'minecraft_brewing_recipes.csv': [
        'recipe_id', 'input_item', 'input_potion', 'reagent', 'output_item', 'output_potion',
    ],
    'minecraft_villager_trades.csv': [
        'job', 'workstation', 'level', 'level_name', 'trade_id', 'direction',
        'cost_1', 'cost_1_count', 'cost_2', 'cost_2_count',
        'gives', 'gives_count', 'chance_percent', 'pool_size', 'picks_per_level',
        'max_uses', 'villager_xp', 'reputation_discount', 'biome_requirement', 'notes',
    ],
    'minecraft_enchantments.csv': [
        'id', 'max_level', 'supported_items', 'primary_items', 'slots',
        'weight', 'table_chance_percent',
        'min_cost_base', 'min_cost_per_lvl', 'max_cost_base', 'max_cost_per_lvl',
        'anvil_cost', 'treasure', 'curse', 'in_enchanting_table', 'tradeable',
        'on_random_loot', 'exclusive_with',
    ],
    'minecraft_armor_trims.csv': [
        'kind', 'id', 'display_name', 'item_id', 'color_hex', 'source_structure', 'duplicate_material',
    ],
    'minecraft_structures.csv': [
        'id', 'dimension', 'placement', 'biome_count', 'biomes',
        'signature_mobs', 'has_archaeology', 'key_loot',
    ],
    'minecraft_advancements.csv': [
        'id', 'tab', 'parent', 'frame', 'hidden', 'title', 'description', 'icon_item', 'criteria_count',
    ],
    'minecraft_gamerules.csv': [
        'id', 'type', 'default_value', 'category', 'description',
    ],
    'minecraft_commands.csv': [
        'id', 'alias_of', 'permission_level', 'permission_name',
        'availability', 'category', 'syntax_summary', 'description',
    ],
}

BOOL_COLS = {
    'minecraft_blocks.csv': ['craftable'],
    'minecraft_items.csv': ['craftable'],
    'minecraft_foods.csv': ['can_always_eat'],
    'minecraft_entities.csv': ['survival_possible', 'tameable', 'breedable', 'boss'],
    'minecraft_effects.csv': ['instant', 'potion_available', 'beacon_effect', 'suspicious_stew', 'removal_milk'],
    'minecraft_potions.csv': ['survival_brewable', 'splash_available', 'lingering_available', 'tipped_arrow_available'],
    'minecraft_enchantments.csv': ['treasure', 'curse', 'in_enchanting_table', 'tradeable', 'on_random_loot'],
    'minecraft_structures.csv': ['has_archaeology'],
    'minecraft_advancements.csv': ['hidden'],
}

UNIQUE_KEY_COLS = {
    'minecraft_blocks.csv': ['id'],
    'minecraft_items.csv': ['id'],
    'minecraft_recipes.csv': ['id'],
    'minecraft_non_crafting_recipes.csv': ['recipe_id'],
    'minecraft_foods.csv': ['id'],
    'minecraft_entities.csv': ['id'],
    'minecraft_effects.csv': ['id'],
    'minecraft_potions.csv': ['id'],
    'minecraft_brewing_recipes.csv': ['recipe_id'],
    'minecraft_enchantments.csv': ['id'],
    'minecraft_armor_trims.csv': ['kind', 'id'],
    'minecraft_structures.csv': ['id'],
    'minecraft_advancements.csv': ['id'],
    'minecraft_gamerules.csv': ['id'],
    'minecraft_commands.csv': ['id'],
}


def load_csv(name: str) -> list[dict[str, str]]:
    path = DATA_DIR / name
    with path.open('r', newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        header = next(reader)
        return header, [dict(zip(header, row)) for row in reader], list(reader)


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    tables: dict[str, list[dict[str, str]]] = {}

    print("=== 1. Schema, Blank-Cell, Boolean & Duplicate Checks ===")
    for name, expected_header in CSV_SCHEMAS.items():
        path = DATA_DIR / name
        if not path.exists():
            errors.append(f"MISSING FILE: {name}")
            continue
        with path.open('r', newline='', encoding='utf-8') as f:
            raw_rows = list(csv.reader(f))
        if not raw_rows:
            errors.append(f"EMPTY FILE: {name}")
            continue
        header = raw_rows[0]
        if header != expected_header:
            errors.append(f"HEADER MISMATCH in {name}: got {header}, expected {expected_header}")
            continue
        data_rows = []
        for idx, r in enumerate(raw_rows[1:], start=2):
            if len(r) != len(expected_header):
                errors.append(f"COLUMN COUNT {name}:{idx}: got {len(r)}, expected {len(expected_header)}")
                continue
            for col_name, val in zip(header, r):
                if val == '':
                    errors.append(f"BLANK CELL {name}:{idx} col '{col_name}' (use NULL)")
            row_dict = dict(zip(header, r))
            data_rows.append(row_dict)
            for bcol in BOOL_COLS.get(name, []):
                if row_dict[bcol] not in ('true', 'false', 'NULL'):
                    errors.append(f"INVALID BOOL {name}:{idx} {bcol}={row_dict[bcol]!r}")
        if name in UNIQUE_KEY_COLS:
            kcols = UNIQUE_KEY_COLS[name]
            seen = set()
            for r in data_rows:
                key = tuple(r[c] for c in kcols)
                if key in seen:
                    errors.append(f"DUPLICATE KEY in {name}: {key}")
                seen.add(key)
        tables[name] = data_rows
        print(f"  OK {name:36s} {len(data_rows):5d} rows")

    print("\n=== 2. JSON Integrity Checks ===")
    tags_data = {}
    for jname in ('minecraft_commands.json', 'minecraft_tags.json'):
        jp = DATA_DIR / jname
        if not jp.exists():
            errors.append(f"MISSING FILE: {jname}")
            continue
        try:
            obj = json.loads(jp.read_text(encoding='utf-8'))
        except json.JSONDecodeError as e:
            errors.append(f"INVALID JSON {jname}: {e}")
            continue
        if jname == 'minecraft_commands.json':
            cnt = len(obj.get('commands', {}))
            if cnt != len(tables.get('minecraft_commands.csv', [])):
                errors.append(f"COMMAND COUNT MISMATCH: json={cnt} vs csv={len(tables.get('minecraft_commands.csv', []))}")
            print(f"  OK {jname:36s} {cnt:5d} commands")
        else:
            tags_data = obj
            it_cnt = len(obj.get('item_tags', {}))
            bl_cnt = len(obj.get('block_tags', {}))
            print(f"  OK {jname:36s} {it_cnt} item tags, {bl_cnt} block tags")

    print("\n=== 3. Cross-File Foreign Key Checks ===")
    block_ids = {r['id'] for r in tables.get('minecraft_blocks.csv', [])}
    item_ids = {r['id'] for r in tables.get('minecraft_items.csv', [])}
    all_survival_ids = block_ids | item_ids
    effect_ids = {r['id'] for r in tables.get('minecraft_effects.csv', [])}
    potion_ids = {r['id'] for r in tables.get('minecraft_potions.csv', [])}
    ench_ids = {r['id'] for r in tables.get('minecraft_enchantments.csv', [])}
    item_tags = set(tags_data.get('item_tags', {}).keys())

    # 3a. Disjoint blocks & items
    overlap = block_ids & item_ids
    if overlap:
        errors.append(f"BLOCKS/ITEMS OVERLAP ({len(overlap)}): {sorted(overlap)[:10]}")
    else:
        print(f"  OK blocks & items are disjoint ({len(block_ids)} + {len(item_ids)} = {len(all_survival_ids)})")

    # 3b. Every craftable block/item has a recipe row
    craftable_expected = {
        r['id'] for r in tables.get('minecraft_blocks.csv', []) if r['craftable'] == 'true'
    } | {
        r['id'] for r in tables.get('minecraft_items.csv', []) if r['craftable'] == 'true'
    }
    recipe_ids = {r['id'] for r in tables.get('minecraft_recipes.csv', [])}
    missing_recipes = sorted(craftable_expected - recipe_ids)
    if missing_recipes:
        errors.append(f"CRAFTABLE ITEMS MISSING RECIPES: {missing_recipes[:10]}")
    else:
        print(f"  OK all {len(craftable_expected)} craftable entries have recipes in minecraft_recipes.csv")

    # 3c. Tag references in recipes and enchantments exist in minecraft_tags.json
    missing_tags = set()
    for r in tables.get('minecraft_recipes.csv', []):
        for s_col in ('1', '2', '3', '4', '5', '6', '7', '8', '9'):
            v = r[s_col]
            if v.startswith('#') and v[1:] not in item_tags:
                missing_tags.add(f"recipe:{r['id']}->{v}")
    for r in tables.get('minecraft_enchantments.csv', []):
        for col in ('supported_items', 'primary_items'):
            v = r[col]
            if v.startswith('#') and v[1:] not in item_tags:
                missing_tags.add(f"ench:{r['id']}->{v}")
    if missing_tags:
        errors.append(f"UNRESOLVED ITEM TAGS ({len(missing_tags)}): {sorted(missing_tags)[:10]}")
    else:
        print("  OK all #minecraft:* tags in recipes & enchantments resolve in minecraft_tags.json")

    # 3d. Potions -> Effects & Brewing -> Potions
    for r in tables.get('minecraft_potions.csv', []):
        if r['effect_id'] != 'NULL':
            for eff in r['effect_id'].split(';'):
                if eff not in effect_ids:
                    errors.append(f"POTION {r['id']} references unknown effect: {eff}")
    for r in tables.get('minecraft_brewing_recipes.csv', []):
        if r['input_potion'] not in potion_ids:
            errors.append(f"BREWING {r['recipe_id']} unknown input_potion: {r['input_potion']}")
        if r['output_potion'] not in potion_ids:
            errors.append(f"BREWING {r['recipe_id']} unknown output_potion: {r['output_potion']}")
    print("  OK potion effects & brewing recipe potion IDs checked")

    # 3e. Villager workstations exist in blocks.csv
    for r in tables.get('minecraft_villager_trades.csv', []):
        ws = r['workstation']
        if ws != 'NULL' and ws not in block_ids:
            errors.append(f"VILLAGER {r['job']} workstation not in blocks.csv: {ws}")
    print("  OK all villager workstations exist in minecraft_blocks.csv")

    # 3f. Enchantment mutual exclusions reference valid enchantments
    for r in tables.get('minecraft_enchantments.csv', []):
        if r['exclusive_with'] != 'NULL':
            for other in r['exclusive_with'].split(';'):
                if other not in ench_ids:
                    errors.append(f"ENCHANTMENT {r['id']} unknown exclusive_with: {other}")
    print("  OK enchantment mutual exclusions verified")

    # 3g. Check textures directory if present
    tex_dir = BASE / 'assets' / 'textures'
    if tex_dir.exists():
        item_pngs = len(list((tex_dir / 'item').glob('*.png'))) if (tex_dir / 'item').exists() else 0
        block_pngs = len(list((tex_dir / 'block').glob('*.png'))) if (tex_dir / 'block').exists() else 0
        print(f"  OK local textures found: {item_pngs} item PNGs, {block_pngs} block PNGs")
    else:
        warnings.append("Local assets/textures/ not extracted yet (run: python extract_textures.py)")

    print("\n=== Summary ===")
    for w in warnings:
        print(f"  WARN: {w}")
    if errors:
        for e in errors:
            print(f"  ERROR: {e}")
        print(f"\nFAILED with {len(errors)} error(s).")
        return 1
    print(f"PASSED all checks with 0 errors ({len(warnings)} warning(s)).")
    return 0


if __name__ == '__main__':
    sys.exit(main())
