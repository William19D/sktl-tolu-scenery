"""Colours read on dated photos of SKTL (Aug 2026 facade, 2024 airside, Jan 2025 interior)."""
MATERIALS = {
    "royal": dict(base="paint", color=(40, 84, 178), rough=.5, vary=.04),
    "royal_dark": dict(base="paint", color=(28, 56, 118), rough=.55, vary=.04),
    "royal_light": dict(base="paint", color=(66, 114, 206), rough=.5, vary=.03),
    "split_block": dict(base="block", color=(192, 176, 146), relief=1.0, vary=.13, streaks=.16, splash=.10),
    "split_block_grey": dict(base="block", color=(158, 152, 136), relief=1.0, vary=.12, streaks=.2, splash=.1),
    "slat_light": dict(base="metal_white", color=(196, 190, 172), rough=.55, metal=.15),
    "slat_dark": dict(base="metal_dark", color=(74, 80, 86), rough=.6, metal=.2),
    "roof_white": dict(base="roof_zinc", color=(226, 228, 226), rough=.5, metal=.1, vary=.06),
    "ceiling_sheet": dict(base="soffit_metal", color=(206, 206, 198), rough=.5, metal=.15),
    "concrete_walk": dict(base="concrete", color=(164, 160, 150), vary=.12),
    "kerb_yellow": dict(base="concrete", color=(222, 176, 58), vary=.10),
    "ramp_blue": dict(base="concrete", color=(58, 128, 200), vary=.08),
    "wall_yellow": dict(base="interior_wall", color=(214, 170, 62)),
    "white_block": dict(base="block", color=(226, 226, 220), relief=.5, vary=.03, streaks=0, splash=0),
    "terrazzo": dict(base="floor_tile", color=(176, 180, 178), rough=.18),
    "curtain_blue": dict(base="fabric", color=(34, 62, 140)),
    "teal_door": dict(base="paint", color=(60, 122, 122), rough=.5),
    "wall_celeste": dict(base="paint", color=(118, 150, 190), rough=.65, vary=.05, streaks=.2, splash=.2),
    "clay_tile": dict(base="roof_clay", color=(136, 104, 90), vary=.2),
    "leaf": dict(base="green", color=(70, 104, 44), rough=.8, vary=.2, vary_size=3.0),
    "logo_clic": dict(base="ink", color=(224, 16, 66)),                    # brand colours, from the official files
    "logo_satena_blue": dict(base="ink", color=(20, 50, 78)),
    "logo_satena_red": dict(base="ink", color=(184, 26, 32)),
    "logo_satena_yellow": dict(base="ink", color=(250, 208, 20)),
    "roof_blue_light": dict(base="roof_blue", color=(158, 172, 200), metal=.2),
    "house_red": dict(base="roof_clay", color=(156, 98, 82), vary=.15),
}
MATERIALS.update({
    "lawn": dict(base="green", color=(96, 116, 58), rough=.95, vary=.22, vary_size=2.0),
    "hut_grey": dict(base="paint", color=(150, 158, 146), rough=.7, vary=.05, streaks=.15, splash=.1),
    "hut_green": dict(base="paint", color=(92, 124, 112), rough=.65, vary=.05),
    "post_green": dict(base="paint", color=(24, 74, 58), rough=.5, vary=.05),
    "old_sheet": dict(base="roof_zinc", color=(150, 142, 130), rough=.75, metal=.05, vary=.2),
    "pale_sheet": dict(base="roof_zinc", color=(206, 198, 190), rough=.6, metal=.1, vary=.1),
    "cream_wall": dict(base="paint", color=(214, 200, 160), rough=.8, vary=.08, streaks=.25, splash=.25),
    "hazard_yellow": dict(base="paint", color=(226, 178, 36), rough=.6),
})
MATERIALS["dark_brown"] = dict(base="paint", color=(52, 44, 38), rough=.6)
MATERIALS.update({name: dict(base="green", color=c, rough=.8, vary=.18, vary_size=1.5) for name, c in {
    "leaf_core": (38, 52, 26), "leaf_dark": (44, 66, 30), "leaf_olive": (104, 112, 49), "leaf_yellow": (168, 160, 58), "leaf_palm": (62, 98, 40), "leaf_silver": (138, 150, 136),
    "leaf_grey": (112, 124, 110), "flower_orange": (214, 92, 40), "flower_red": (186, 44, 34), "crownshaft": (112, 138, 74), "trunk": (128, 116, 100)}.items()})
MATERIALS.update({
    "orange_paint": dict(base="paint", color=(206, 84, 44), rough=.55, vary=.08),
    "navy_bag": dict(base="fabric", color=(36, 48, 88)),
    "wine_bag": dict(base="fabric", color=(104, 38, 50)),
    "shed_roof": dict(base="roof_zinc", color=(92, 78, 66), rough=.85, metal=0, vary=.2),
})
MATERIALS.update({                                                             # videos of February 2024 and August 2026
    "navy_frame": dict(base="paint", color=(40, 42, 84), rough=.5, vary=.05),
    "navy_deck": dict(base="paint", color=(58, 62, 96), rough=.7, vary=.10),
    "wheel_blue": dict(base="paint", color=(46, 122, 176), rough=.6),
    "teal_bag": dict(base="fabric", color=(34, 84, 112)),
    "tarp_blue": dict(base="fabric", color=(62, 72, 122), rough=.75, vary=.10, vary_size=1.2),
    "orange_cone": dict(base="orange", color=(226, 78, 40), rough=.6, vary=.04),
    "cardboard": dict(base="wood", color=(196, 140, 84), rough=.9, vary=.05),
    "cardboard_tape": dict(base="wood", color=(214, 176, 128), rough=.6),
    "wall_blue": dict(base="paint", color=(46, 88, 160), rough=.65, vary=.07, streaks=.2, splash=.2),
})
MATERIALS.update({                                                             # works on the new apron: official video of 2026 (V3) and aerial of August 2026 (V1)
    "base_heap": dict(base="soil", color=(164, 144, 118), relief=1.0, vary=.26, vary_size=.5),
    "base_stone": dict(base="soil", color=(172, 156, 132), vary=.10),
    "ridge_soil": dict(base="soil", color=(136, 120, 93), relief=1.0, vary=.30, vary_size=.3),
    "ridge_clod": dict(base="soil", color=(132, 114, 88), vary=.15),
    "heap_far": dict(base="soil", color=(224, 197, 161), keep=True),           # hull of the far levels: lighter, because the bake darkens what lies under another face
    "ridge_far": dict(base="soil", color=(188, 166, 129), keep=True),
    "tent_cloth": dict(base="fabric", color=(204, 211, 232), rough=.8, vary=.04),
    "tent_leg": dict(base="paint", color=(206, 206, 204), rough=.5),
    "tent_weight": dict(base="fabric", color=(62, 64, 70), rough=.9, vary=.08),
})
