#!/usr/bin/env python3
"""Fail-closed source patch for MineColonies spear recognition."""
from pathlib import Path
import re
import sys

candidates = list(Path("src").rglob("ModEquipmentTypes.java"))
if len(candidates) != 1:
    raise SystemExit(f"Oczekiwano jednego ModEquipmentTypes.java, znaleziono: {len(candidates)}")

path = candidates[0]
src = path.read_text(encoding="utf-8")

# Match the exact MineColonies spear predicate, regardless of local variable name.
pattern = re.compile(r'(?P<stack>[A-Za-z_$][\w$]*)\.is\(\s*ModItems\.spear\s*\)')
matches = list(pattern.finditer(src))
if len(matches) != 1:
    raise SystemExit(
        f"Oczekiwano dokładnie jednego warunku stack.is(ModItems.spear), "
        f"znaleziono {len(matches)} w {path}. Przerywam bez zmian."
    )

m = matches[0]
receiver = m.group("stack")
replacement = (
    f'({receiver}.is(ModItems.spear)'
    f' || {receiver}.is(Items.WOODEN_SPEAR)'
    f' || {receiver}.is(Items.GOLDEN_SPEAR)'
    f' || {receiver}.is(Items.IRON_SPEAR))'
)
src = src[:m.start()] + replacement + src[m.end():]

if "import net.minecraft.world.item.Items;" not in src:
    # Insert alongside other imports, before the first non-import declaration.
    imports = list(re.finditer(r'^import\s+[^;]+;\s*$', src, flags=re.M))
    if not imports:
        raise SystemExit(f"Nie znalazłem sekcji importów w {path}. Przerywam.")
    pos = imports[-1].end()
    src = src[:pos] + "\nimport net.minecraft.world.item.Items;" + src[pos:]

path.write_text(src, encoding="utf-8")
print(f"OK: zmieniono jeden warunek w {path}")
