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
objects, library, raw = [], [], []


def put(model, t, s, heading, **k):
    objects.append(dict(model=model, ts=[round(t, 3), round(s, 3)], heading_true=round(heading % 360, 2), **k))


def lib(path, t, s, heading, **k):
    library.append(dict(path=path, ts=[round(t, 2), round(s, 2)], heading_true=round(heading % 360, 1), **k))


def own(name, t, s, heading, glass=False):
    """Finished models of objects/xplane: trees and hedges of tools/trees.py, fire truck of tools/vehicles.py."""
    for e in ("", "_vidrio") if glass else ("",):
        raw.append(dict(file=f"objects/xplane/SKTL_{name}{e}.obj", ts=[round(t, 3), round(s, 3)], heading_true=round(heading % 360, 2), sims=["xp11", "xp12"]))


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
def hedge(model, a, b):
    for i, (p, u, _) in enumerate(along(model, a, b, 2.0)):
        own(model + "_" + "AB"[i % 2] if model == "Seto_Ixora" else model, *p, H(*u))


for s in (-1020.15, -1023.95, -1039.65, -1043.15, -1046.85, -1053.95, -1061.05, -1064.75):                 # both sides of the four paths
    hedge("Seto_Ixora", (-150.6, s), (-139.9, s))
hedge("Seto_Ixora", (-142.0, -1009.2), (-138.0, -1009.2))                                                  # between the strip to the kiosk and the covered floor
for a, b in ((-1024.7, -1038.9), (-1054.7, -1060.3)):                                   # edge of the apron between the paths
    hedge("Seto_Ixora", (-139.55, a), (-139.55, b))
hedge("Seto_Amarillo", (-169.9, -1074.5), (-161.6, -1078.4))
hedge("Seto_Amarillo", (-161.6, -1078.4), (-153.6, -1081.9))
hedge("Seto_Amarillo", (-168.6, -1069.6), (-153.0, -1069.6))
hedge("Seto_Amarillo", (-201.8, -1070.0), (-190.6, -1073.2))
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
put("trolley_flat", -142.8, -1062.9, H(1, .05))
for t, s in ((-136.8, -1055.6), (-138.2, -1040.4), (-138.2, -1025.2), (-137.4, -1024.1)):
    put("cone", t, s, rnd.randrange(360))
# details of the video of February 2024 (V4, 12:54 to 13:27), measured with its solved cameras
own("Bomberos", -150.35, -1011.65, WEST, True)                                                              # under the blue canopy, looking at the apron
put("radio_mast", -147.5, -1083.0, WEST)
put("gpu_tarp", -134.8, -1064.8, H(.04, 1))
put("cone_stack", -138.95, -1046.35, WEST)
put("trolley_long", -146.6, -1063.1, H(1, -.03))                                                            # in the video these two stand beside the aircraft; here with the other carts
put("cage_cart", -147.4, -1052.3, H(1, .02))
put("extinguisher_wheeled", -155.68, -1039.95, WEST)
put("stool_white", -155.35, -1039.3, WEST + 8)
put("desk_blue", -155.68, -1043.6, WEST)
for t in (-152.5, -155.2, -156.3, -159.3):
    put("post_tall", t, -1100.0, WEST)
put("bollard_hazard", -107.6, -1072.0, WEST)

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
# own trees inside the airport: feet where the satellite and the solved cameras put them (tools/trees.py)
for name, t, s, h in (("Mango_Norte", -147.8, -1068.0, SOUTH), ("Mango_Sur", -146.9, -1033.4, SOUTH), ("Arbolito", -151.1, -1057.7, 20), ("Arbusto", -146.7, -1018.5, 75),
                      ("Mango_Joven", -181.6, -1011.6, 40), ("Laurel", -186.0, -1035.4, 130), ("Mango_Joven", -199.0, -1028.6, 200), ("Jardin_Alto", -203.4, -1034.4, 300),
                      ("Laurel", -198.6, -1011.0, 15), ("Jardin_Ancho", -207.4, -1019.4, 65), ("Mango_Joven", -190.2, -1007.4, 285), ("Laurel", -187.0, -1086.2, 95), ("Laurel", -163.4, -1104.4, 220),
                      ("Sombrilla_A", -214.6, -1046.0, 10), ("Sombrilla_B", -215.4, -1055.8, 150), ("Sombrilla_A", -215.0, -1066.2, 235), ("Mango_Joven", -207.6, -1074.2, 325),
                      ("Jardin_Ancho", -161.4, -988.6, 180), ("Jardin_Alto", -165.6, -980.8, 80), ("Laurel", -157.0, -978.6, 250), ("Arbusto", -153.2, -987.6, 0)):
    own(name, t, s, h)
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

# ------------------------------------------------------------------------------------------------- works on the new apron
# Kinds of machine and most places: official video of 2026 (V3, 0:07, camera solved: the trucks come out 2.5 m wide); state of the slab, tent, stacks and soil ridge: aerial of August 2026 (V1).
# Sizes read in the public sources of OpenSceneryX: its vehicles have their origin at the front bumper, so here t, s is the middle of the machine.
OSX, MXV = "opensceneryx/objects/", "MisterX_Library/"
works = []


def machine(path, t, s, heading, long, wide, front=True):
    u = ap.direction(heading)
    lib(path + ".obj", t + u[0] * long / 2 * front, s + u[1] * long / 2 * front, heading)
    works.append((os.path.basename(os.path.dirname(path)) + "/" + os.path.basename(path), geom.rect((t, s), u, long, wide)))


def crew(name, t, s, heading):
    lib(name + ".obj", t, s, heading)
    works.append((os.path.basename(name), geom.rect((t, s), (0, 1), .6, .6)))


CON = OSX + "vehicles/construction/"
put("heap_base", -80.7, -959.6, NORTH)                                                                       # its -y side, where the loader digs, looks south
machine(CON + "diggers/1", -80.5, -951.9, NORTH, 4.25, 1.72)                                                # loader at the heap
machine(CON + "graders/1", -80.2, -938.6, SOUTH + 2, 9.54, 3.44)                                            # shapes the strip
machine(CON + "rollers/1", -82.6, -923.6, SOUTH - 1, 6.55, 2.28)                                            # and this one follows it
machine(CON + "dump_trucks/1", -90.4, -961.6, EAST, 7.0, 2.4)                                               # has just tipped its load
machine(CON + "dump_trucks/1", -94.1, -918.5, WEST, 7.0, 2.4)                                               # these two wait where the video shows them
machine(CON + "dump_trucks/1", -94.1, -908.7, WEST + 3, 7.0, 2.4)
machine(CON + "dump_trucks/1", -79.4, -907.2, NORTH - 2, 7.0, 2.4)
machine(CON + "brooms/1", -134.3, -938.2, WEST, 3.92, 2.42)
machine(CON + "forklifts/1", -116.7, -961.9, EAST, 4.41, 1.60)
machine(MXV + "Vehicles/Construction/Bulldozer", -72.6, -875.8, EAST, 6.0, 3.2, False)                      # called Bulldozer, but it is a wheel loader (seen in the simulator); 6 x 3.2 m kept free
machine(MXV + "Airport/Vehicles/Trucks/Pickup_White", -68.9, -900.8, WEST, 5.6, 2.1, False)
put("site_tent", -72.9, -917.8, WEST, joins=["worker.obj", "Worker_1.obj"])
works += [("heap", geom.rect((-80.7, -959.6), (1, 0), 8.0, 5.0))] + [("tent leg", geom.rect((-72.9 + a, -917.8 + b), (1, 0), .3, .3)) for a in (-1.6, 1.6) for b in (-1.6, 1.6)]
for i, (n, t, s) in enumerate((("a", -158.4, -875.9), ("b", -150.3, -875.6), ("c", -141.9, -877.9), ("c", -133.5, -878.3), ("c", -125.1, -877.9), ("c", -116.7, -878.2), ("a", -108.6, -876.6), ("b", -100.4, -875.5),
                               ("a", -92.2, -875.9), ("b", -84.0, -875.5))):                              # lengths of 9.7 m that overlap, every second one turned round
    put("earth_ridge_" + n, t, s, H(1, .03 * (i % 3 - 1)) + 180 * (i % 2), joins=["earth_ridge_a", "earth_ridge_b", "earth_ridge_c"])
for path, t, s, h, long, wide in (("furniture/pallets/11", -122.3, -961.6, WEST, 1.24, 2.5), ("furniture/pallets/12", -111.2, -965.0, WEST + 14, 2.3, 4.4), ("furniture/pallets/13", -133.2, -954.3, NORTH + 6, 1.3, 1.2),
                                  ("furniture/pallets/13", -133.2, -966.3, NORTH - 4, 1.3, 1.2), ("furniture/pallets/13", -134.9, -966.2, NORTH + 3, 1.3, 1.2), ("furniture/drums/2", -124.5, -944.6, 0, .6, .6),
                                  ("furniture/drums/2", -125.2, -944.4, 70, .6, .6), ("furniture/drums/2", -124.8, -945.3, 140, .6, .6), ("furniture/pallets/10", -90.2, -891.3, NORTH + 11, 1.2, 1.2),
                                  ("furniture/cones_bollards/3", -88.1, -900.7, 40, 1.3, 2.6)):
    machine(OSX + path, t, s, h, long, wide, False)
for name, t, s, h in ((P3 + "worker_theodolite", -77.2, -927.4, NORTH), (P3 + "worker_lead_level", -84.6, -931.4, EAST), (P3 + "worker_with_wheelbarrow", -84.0, -945.6, SOUTH), (P3 + "worker_pick_axe", -84.3, -953.4, WEST),
                      (P3 + "worker_waving", -88.0, -957.6, H(-1, -.5)), (P3 + "worker_stop_sign", -71.2, -887.0, SOUTH), (P3 + "worker_walking", -88.0, -927.5, SOUTH), (P3 + "worker_walking_2", -75.6, -911.6, H(.4, -1)),
                      (P3 + "worker", -73.3, -917.2, EAST), (MX + "Worker_1", -72.4, -918.4, H(-1, .5)), (MX + "Worker_2", -70.6, -907.2, H(.6, 1)), (MX + "Airport_Worker_4", -69.6, -905.8, H(-.6, -1)),
                      (MX + "Worker_1", -71.1, -905.7, H(1, -.4)), (MX + "Airport_Worker_1_Broom_anim", -107.4, -923.0, WEST), (MX + "Worker_2", -119.4, -959.2, H(-1, -1)), (P3 + "worker", -76.9, -942.8, EAST)):
    crew(name, t, s, h)
for s in (-928.4, -934.6, -940.8, -947.0, -953.2):                                                           # the fresh edge of the slab
    put("cone", -86.0, s, (s * 37) % 360)
for s in (-903.6, -908.6, -913.6):                                                                          # end of the closed taxiway
    put("cone", -65.6, s, (s * 53) % 360)
d["bake_sizes"] = {**d.get("bake_sizes", {}), "OBJ_heap_base": 1024, "OBJ_earth_ridge_*": 1024}                # soil: half the usual picture is enough, and the ZIP is 24 MB lighter
for i, (n, a) in enumerate(works):
    for m, b in works[i + 1:]:
        q = geom.clip_convex(a, geom.ccw(b))
        if len(q) > 2 and abs(geom.area2(q)) > .02:
            print(f"FAIL  {n} and {m} share a place")

# ----------------------------------------------------------------------------------------------------------------- lights
d["lights"] = [dict(name=f"mastil {i + 1}", kind="flood", ts=[t + .25, s], z=12.9, aim_ts=[t + 38, s + (6 if i == 0 else -4)], color=[1.0, .95, .86], range_m=170, mast="mast_apron",
                    lamps=[[x, .22, 12.95] for x in (-.66, 0, .66)]) for i, (t, s) in enumerate(MASTS)]
d["lights"].append(dict(name="farol", kind="street", ts=[-181.4, -1084.1], z=8.2, aim_ts=[-186.0, -1080.0], color=[1.0, .86, .62], range_m=45, mast="mast_siren", lamps=[[0, 1.62, 8.15]]))
d["lights"].append(dict(name="farol norte", kind="street", ts=[-142.4, -1094.6], z=8.4, aim_ts=[-142.0, -1088.0], color=[1.0, .97, .9], range_m=40, mast="pole_lamp", lamps=[[0, .80, 8.28]]))
for i, s in enumerate((-1041.2, -1051.0)):                                                                 # the two floodlights over the entrance
    d["lights"].append(dict(name=f"entrada {i + 1}", kind="flood", ts=[-173.35, s], z=5.2, aim_ts=[-186.0, s], color=[1.0, .97, .9], range_m=45))
for b in d["buildings"]:
    if b["name"] == "Terminal":
        b["rooms"] = [dict(outline=[[-172.5, -1052.0], [-155.0, -1052.0], [-155.0, -1034.0], [-172.5, -1034.0]], z=3.6, cell=9, range_m=22, strength=.7)]
        b["night_ref"] = 60
# default roads of X-Plane 11 that would cross the runway or lie on the roads traced here
d["xplane"]["roads_xp11"] = [[-70, -1100, 45, -700], [40, -1290, 125, -680], [-75, -1400, -45, -1095], [-215, -1113, -75, -1000], [-76, -700, 76, 1254], [-185, 120, -76, 275], [76, 290, 180, 312]]
d["objects"], d["library_objects"], d["xplane"]["raw_objects"] = objects, library, raw
with open(PATH, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, indent=1, ensure_ascii=False)
print(f"OK    {len(objects)} own objects ({k} fence sections), {len(raw)} finished models, {len(library)} library objects")
