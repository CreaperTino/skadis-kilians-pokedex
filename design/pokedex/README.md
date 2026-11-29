# Pokédex Master Layout V1.0

Status: **FROZEN**

This directory records the approved, uniform A4 Pokédex page layout.

- `pokedex_master_v1_reference.png` — visual reference for the approved frame (to be added as a Git LFS asset).
- `pokedex_layout_spec_v1.json` — layout rules and content requirements.

The page is one A4 portrait sheet per Pokémon. Every Pokémon uses the same gold frame and fixed section geometry. The evolution area supports branching evolutions (including Eevee's eight evolutions); unused positions remain empty. The level-up attack table reserves 33 rows and was confirmed readable in the user's A4 print test.

Layer order, back to front:
1. Type-specific background
2. Fixed gold frame
3. Pokémon data and artwork

Fonts:
- Orbitron — Pokémon names and headings
- Rajdhani — Pokédex data and numbers
- M PLUS Rounded 1c — Japanese names and descriptions

The current PNG is a visual reference, not yet the production vector frame. Exact PDF/SVG geometry and font embedding remain implementation work. Any structural layout change requires a new version; V1.0 must not be altered.
