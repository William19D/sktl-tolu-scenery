"""Everything that stands on the ground of SKTL: fence, masts, hedges, trees, cars, people and houses. Run after plan.py:
python3 tolu/tools/place.py airport-scenery/scripts tolu/airport.json"""
import json
import math
import os
import random
import sys

sys.path.insert(0, sys.argv[1])
from aptkit import config, geom  # noqa: E402

PATH = sys.argv[2]
ap = config.load(PATH)
with open(PATH, encoding="utf-8") as f:
    d = json.load(f)
rnd = random.Random(21)
H = lambda dt, ds: round(ap.frame.true_heading(dt, ds), 2)
NORTH, SOUTH, WEST, EAST = H(0, -1), H(0, 1), H(1, 0), H(-1, 0)            # directions of the plan, not of the compass
paved = [(p["name"], p["outline"]) for p in ap.pavements]
objects, library = [], []


def put(model, t, s, heading, **k):
    objects.append(dict(model=model, ts=[round(t, 3), round(s, 3)], heading_true=round(heading % 360, 2), **k))


def lib(path, t, s, heading, **k):
    library.append(dict(path=path, ts=[round(t, 2), round(s, 2)], heading_true=round(heading % 360, 1), **k))


def along(model, a, b, step, side=0.0, brace=None):
    """Sections from a to b, never farther apart than step."""
    long = math.dist(a, b)
    n = max(1, math.ceil(long / step - .02))
    u = ((b[0] - a[0]) / long, (b[1] - a[1]) / long)
    for i in range(n):
        p = (a[0] + u[0] * long * i / n + u[1] * side, a[1] + u[1] * long * i / n - u[0] * side)
        yield p, u, long / n


# ------------------------------------------------------------------------------------------------- fence, green, 2.5 m sections
k = 0
for line in d["tools"]["fence"]:
    for a, b in zip(line, line[1:]):
        for p, u, step in along("fence_section", a, b, 2.57):
            c = (p[0] + u[0] * step / 2, p[1] + u[1] * step / 2)
            hit = [n for n, q in paved if geom.inside(c, q)]
            if hit:
                print(f"FAIL  fence over {hit[0]} at {c[0]:.1f}, {c[1]:.1f}")
            put("fence_brace" if k % 10 == 5 else "fence_section", *p, H(*u))
            k += 1
put("gate_leaf", -149.9, -1085.35, H(.94, -.34))
put("gate_leaf", -149.45, -1091.35, H(.99, -.12))

# --------------------------------------------------------------------------------------------------------------- masts, poles
MASTS = ((-146.3, -982.3), (-147.7, -1055.3))
put("pole_transformer", -179.0, -1085.6, H(.35, .94))
put("met_mast", 38.3, -994.0, EAST)
put("flag_small", -152.2, -1039.0, WEST)

# -------------------------------------------------------------------------------------------------------------------- hedges
def hedge(model, a, b, gaps=()):
    for p, u, _ in along(model, a, b, 2.0):
        c = (p[0] + u[0], p[1] + u[1])
        if not any(lo < (c[0] if abs(u[0]) > .7 else c[1]) < hi for lo, hi in gaps):
            put(model, *p, H(*u))


for s in (-1020.15, -1023.95, -1039.65, -1043.15, -1046.85, -1053.95, -1061.05, -1064.75):                 # both sides of the four paths
    hedge("hedge_ixora", (-150.6, s), (-139.9, s))
hedge("hedge_ixora", (-142.0, -1009.2), (-138.0, -1009.2))                                                  # between the strip to the kiosk and the covered floor
for a, b in ((-1024.7, -1038.9), (-1054.7, -1060.3)):                                   # edge of the apron between the paths
    hedge("hedge_ixora", (-139.55, a), (-139.55, b))
hedge("hedge_yellow", (-169.9, -1074.5), (-161.6, -1078.4))
hedge("hedge_yellow", (-161.6, -1078.4), (-153.6, -1081.9))
hedge("hedge_yellow", (-168.6, -1069.6), (-153.0, -1069.6))
hedge("hedge_yellow", (-201.8, -1070.0), (-190.6, -1073.2))
for t, s in ((-164.6, -1073.6), (-161.0, -1075.3), (-157.4, -1077.6), (-172.2, -1073.0)):
    put("bush_silver", t, s, rnd.randrange(360))
for t, s in ((-173.6, -1071.6), (-172.6, -1071.5), (-173.3, -1072.6), (-171.6, -1072.0)):
    put("bush_ixora", t, s, rnd.randrange(360))
for t, s in ((-172.3, -1030.8), (-173.1, -1024.4), (-173.0, -1018.6), (-172.9, -1012.9), (-182.5, -1036.9), (-182.6, -1030.4)):
    put("palm_slim", t, s, rnd.randrange(360))
for t, s in ((-189.4, -1027.4), (-187.2, -1029.6), (-190.8, -1030.8)):
    put("palm_silver", t, s, rnd.randrange(360))
for t, s in ((-201.0, -1076.3), (-204.6, -1079.0), (-189.6, -1093.8), (62.8, -1236.0), (58.0, -1262.0), (28.6, -1311.0), (8.0, -1336.5), (-12.0, -1364.0), (63.5, -1190.0)):
    put("palm_coco", t, s, rnd.randrange(360))

# ----------------------------------------------------------------------------------------------- car park, barriers, equipment
for i in range(9):
    if i > 3:
        put("wheel_stop", -181.35, -1044.9 - 23 / 9 * (i + .5), WEST)
for i in range(8):
    put("wheel_stop", -190.65, -1045.0 - 20.7 / 8 * (i + .5), WEST)
for i in range(13):
    put("barrier", -136.2 + 4.35 * i, -972.9 + rnd.uniform(-.10, .10), WEST + rnd.uniform(-1.5, 1.5))
put("baggage_bars", -142.6, -1052.2, H(1, .04))
put("baggage_bars", -147.2, -1052.4, H(1, .02))
put("trolley_flat", -142.8, -1062.9, H(1, .05))
put("trolley_flat", -146.4, -1063.1, H(1, -.03))
for t, s in ((-136.8, -1055.6), (-138.3, -1046.3), (-138.2, -1040.4), (-138.2, -1025.2)):
    put("cone", t, s, rnd.randrange(360))

# -------------------------------------------------------------------------------------------------- houses west of the runway
def house(model, t, s, xt, xs):
    q = math.hypot(xt, xs)
    put(model, t, s, H(-xs / q, xt / q))


d["clear"]["vegetation"] += [{"name": "casas", "outline": [[170, -756], [248, -756], [248, -680], [170, -680]]}, {"name": "cobertizos", "outline": [[92, -678], [153, -678], [153, -648], [92, -648]]}]
house("house_large", 186.0, -695.0, 23.6, -11.0)
house("house_medium", 191.6, -717.0, -5.2, -11.0)
house("house_medium", 219.6, -713.4, 5.2, 11.0)
house("house_medium", 234.4, -742.0, -5.2, -11.0)
house("shed_brown", 106.0, -667.4, 17.4, -4.0)
house("shed_narrow", 141.0, -660.0, 18.0, 6.0)

# ------------------------------------------------------------------------------------------------------------------ library
V = "opensceneryx/objects/vegetation/"
with open(os.path.join(os.path.dirname(PATH), "research", "trees.json"), encoding="utf-8") as f:
    for t, s, kind, h in json.load(f):
        lib(f"{V}ficus/{kind}.obj", t, s, h)
near = [(-147.2, -1031.4, "2/10m"), (-148.3, -1026.6, "3/7m"), (-146.6, -1035.8, "3/7m"), (-146.0, -1066.9, "2/10m"), (-148.6, -1073.6, "2/10m"),
        (-182.6, -1013.2, "2/12m"), (-184.0, -1009.4, "3/7m"), (-185.9, -1036.2, "2/10m"), (-196.8, -1025.6, "2/12m"), (-199.0, -1033.0, "2/13m"), (-198.6, -1012.0, "2/13m"),
        (-205.0, -1021.0, "1/15m"), (-207.0, -1034.0, "2/14m"), (-190.0, -1008.5, "2/12m"), (-188.0, -1086.2, "2/11m"), (-163.2, -1101.0, "2/10m"), (-213.6, -1046.0, "2/13m"),
        (-214.5, -1055.5, "1/15m"), (-214.0, -1066.0, "2/14m"), (-206.6, -1073.4, "2/10m"), (-160.6, -989.0, "2/11m"), (-163.9, -981.4, "2/12m"), (-157.0, -978.6, "3/7m"),
        (-153.2, -987.6, "3/6m")]
for t, s, kind in near:
    lib(f"{V}ficus/{kind}.obj", t, s, rnd.randrange(360))
for t, s in ((-150.4, -984.2), (-154.8, -990.0), (-177.6, -994.6), (-179.0, -997.5), (-198.8, -1093.0), (-200.6, -1091.0)):
    lib(f"{V}musa/1/{rnd.choice(('4.5m', '5m', '5.5m'))}.obj", t, s, rnd.randrange(360))
# cars where the satellite shows them
C = "MisterX_Library/Vehicles/Cars/"
cars = ["Golf_Silver", "Toyota_Camry_Silver", "Honda_CR_V_Silver", "Dodge_Ram_White", "VW_Jetta_Silver", "Toyota_Camry_Black", "Honda_CR_V_Red", "BMW_3_Silver", "Toyota_Camry_Blue", "Honda_CR_V_Black"]
spots = [(-192.9, -1047.6, WEST), (-192.7, -1062.8, EAST), (-183.6, -1059.0, WEST), (-183.7, -1061.5, WEST), (-183.5, -1064.0, EAST), (-201.9, -1048.0, EAST), (-201.8, -1055.7, EAST),
         (-201.9, -1061.0, WEST), (-207.4, -1049.3, SOUTH), (-207.3, -1058.6, NORTH), (-207.4, -1064.0, SOUTH), (-176.6, -1052.8, SOUTH), (-176.6, -1058.4, SOUTH), (-176.6, -1064.0, SOUTH),
         (-176.6, -1069.6, SOUTH)]
for i, (t, s, h) in enumerate(spots):
    lib(f"{C}{cars[i % len(cars)]}.obj", t, s, h + rnd.uniform(-2.5, 2.5))
# people
P3, MX = "3D_people_library/", "MisterX_Library/People/"
FLOOR, WALK = .16, .14
people = [(P3 + "ground_crew_male_7_marshaling", -122.9, -1059.5, d["stands"][0]["heading_true"], 0), (MX + "Airport_Worker_1", -140.6, -1050.4, EAST, 0), (MX + "Airport_Worker_3", -139.4, -1049.4, H(-1, -.4), 0),
          (MX + "Airport_Worker_2", -150.0, -1041.2, WEST, 0), (MX + "Woman_1", -176.0, -1046.6, WEST, 0), (MX + "Man_Shirt_1", -173.9, -1048.4, WEST, WALK), (MX + "Woman_3", -172.6, -1048.0, EAST, WALK),
          (MX + "Man_Jacket_1", -173.9, -1040.2, NORTH, WALK), (P3 + "man_walking_2", -172.9, -1043.8, WEST, WALK), (MX + "Man_Shirt_2", -165.2, -1041.2, WEST, FLOOR), (MX + "Woman_2", -165.8, -1042.4, WEST, FLOOR),
          (MX + "Man_Suit_1", -166.0, -1045.2, WEST, FLOOR), (MX + "Woman_4", -167.0, -1052.3, SOUTH, FLOOR), (P3 + "commercial_pilot", -153.4, -1050.4, WEST, .10), (P3 + "man_walking", -147.6, -1050.2, WEST, 0),
          (P3 + "woman_black_skirt_walking", -145.0, -1049.2, EAST, 0), (MX + "Man_Jacket_1", -157.2, -1033.2, WEST, FLOOR), (P3 + "man_walking_3", -186.6, -1070.2, WEST, 0)]
for path, t, s, h, z in people:
    lib(path + ".obj", t, s, h, **({"agl": z} if z else {}))

# ----------------------------------------------------------------------------------------------------------------- lights
d["lights"] = [dict(name=f"mastil {i + 1}", kind="flood", ts=[t + .25, s], z=12.8, aim_ts=[t + 38, s + (6 if i == 0 else -4)], color=[1.0, .95, .86], range_m=170, mast="mast_platform",
                    lamps=[[x, .30, 12.82] for x in (-.85, -.30, .30, .85)]) for i, (t, s) in enumerate(MASTS)]
d["lights"].append(dict(name="farol", kind="street", ts=[-181.4, -1084.1], z=8.2, aim_ts=[-186.0, -1080.0], color=[1.0, .86, .62], range_m=45, mast="mast_siren", lamps=[[0, 1.62, 8.15]]))
for i, s in enumerate((-1041.2, -1051.0)):                                                                 # the two floodlights over the entrance
    d["lights"].append(dict(name=f"entrada {i + 1}", kind="flood", ts=[-173.35, s], z=5.2, aim_ts=[-186.0, s], color=[1.0, .97, .9], range_m=45))
for b in d["buildings"]:
    if b["name"] == "Terminal":
        b["rooms"] = [dict(outline=[[-172.5, -1052.0], [-155.0, -1052.0], [-155.0, -1034.0], [-172.5, -1034.0]], z=3.6, cell=9, range_m=22, strength=.7)]
        b["night_ref"] = 60
# default roads of X-Plane 11 that would cross the runway or lie on the roads traced here
d["xplane"]["roads_xp11"] = [[-70, -1100, 45, -700], [40, -1290, 125, -680], [-75, -1400, -45, -1095], [-215, -1113, -75, -1000], [-76, -700, 76, 1254], [-185, 120, -76, 275], [76, 290, 180, 312]]
d["objects"], d["library_objects"] = objects, library
with open(PATH, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, indent=1, ensure_ascii=False)
print(f"OK    {len(objects)} own objects ({k} fence sections), {len(library)} library objects")
