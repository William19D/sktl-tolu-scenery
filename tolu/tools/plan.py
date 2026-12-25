"""Writes the layout of SKTL into airport.json:  python3 tolu/tools/plan.py airport-scenery/scripts tolu/airport.json

Frame: t across the runway (+ = west, the sea), s along it (+ = south), z = 0 the old apron. Every number was measured on the satellite captures of
research/satellite.json, on the aerial view of the video of August 2026 (rectified with 14 points) or on Street View; see research/evidence.md."""
import json
import math
import random
import sys

sys.path.insert(0, sys.argv[1])
from aptkit import geom  # noqa: E402

PATH = sys.argv[2]
with open(PATH, encoding="utf-8") as f:
    d = json.load(f)
rnd = random.Random(7)


def r(p):
    return [[round(a, 2), round(b, 2)] for a, b in p]


def band(line, width):
    """Outline of a road from its axis."""
    return r(geom.offset(line, width / 2) + geom.offset(line, -width / 2)[::-1])


def ragged(a, b, amp=.5, step=9.0, rnd=rnd):
    """Edge of graded earth: almost straight, never ruled."""
    n = max(2, int(math.dist(a, b) // step))
    u = ((b[0] - a[0]) / math.dist(a, b), (b[1] - a[1]) / math.dist(a, b))
    out = [a]
    for i in range(1, n):
        e = rnd.uniform(-amp, amp)
        out.append((a[0] + (b[0] - a[0]) * i / n - u[1] * e, a[1] + (b[1] - a[1]) * i / n + u[0] * e))
    return out


d.update(version="1.1.0", sims=["xp11", "xp12"], package="", short_name="Tolu_Golfo_de_Morrosquillo")
d["todo"] = []
d["ground"] = {"seed": 17, "wear": .8, "concrete": "library", "colors": {"dirt": [194, 160, 114]}}
d["xplane"] = {"ground": "ales", "grass": "3d", "always_flatten": True, "windsocks": [[-45.8, -1086.9]]}

# ---------------------------------------------------------------------------------------------------------------- runway
bars = dict(bars=6, bar_start=5.6, bar_length=29.8, bar_width=1.72, digit_height=9.0, digit_gap=2.9, digit_clear=12.3, centre_width=.6, centre_on=30.3,
            centre_off=21.2, side_width=.55, side_inset=14.48, end_stripe=1.8, end_stripe_width=23.2, aiming=False, touchdown=0)
d["runways"] = [{
    "ids": ["17", "35"], "ends_ts": [[0, -1100], [0, 1100]], "width": 45, "surface": "asphalt", "displaced": [0, 0], "overrun": [0, 0], "shoulder": 0,
    "markings": "nonprecision", "marking_sizes": bars, "rubber": [0, 0],
    "sections": [{"from": 0, "to": 63.2, "surface": "concrete", "slab": [5.0, 5.0]}, {"from": 2137.4, "to": 2200, "surface": "concrete", "slab": [5.0, 5.0]}],
    # the old 18 m runway in the middle, new asphalt on both sides; south of s = 85 everything is new
    "tones": [{"from": 63.2, "to": 1185, "tone": "light", "across": [-9, 9]}, {"from": 63.2, "to": 209, "tone": "light", "across": [-22.5, -9]},
              {"from": 209, "to": 1185, "tone": "dark", "across": [-22.5, -9]}, {"from": 63.2, "to": 1185, "tone": "dark", "across": [9, 22.5]}],
    "side_spans": [[63.2, 1160]],
    "lights": {"edge": False, "threshold": False, "centerline": False, "papi": []}}]

# ------------------------------------------------------------------------------------------------------------- pavements
E, W = -75.0, 75.0
east = ragged((-68.5, -884), (-73.5, -770)) + ragged((-73.5, -770), (E, -450)) + ragged((E, -450), (E, 1165)) + [(E, 1165)]
west = ragged((W, 1165), (W, -640)) + [(74.0, -652), (69.5, -662), (60, -666.5), (45, -668.0), (22.5, -669)]
south = [(0, 1165), (0, 1251), (46, 1251), (46, 1165)]
P = []


def add(name, use, surface, outline, **k):
    P.append(dict(name=name, use=use, surface=surface, outline=r(outline), holes=k.pop("holes", []), **k))


add("Franja afirmada este", "shoulder", "dirt", [(-22.4, -884)] + east + [(-22.4, 1165)], axis_true=160.35)
add("Franja afirmada sur", "shoulder", "dirt", [(-22.5, 1100), (-22.5, 1165)] + south + [(22.5, 1165), (22.5, 1100)], axis_true=160.35)
add("Franja afirmada oeste", "shoulder", "dirt", [(22.4, -669), (22.4, 1165)] + west[:-1], axis_true=160.35)
add("Franja afirmada noroeste", "shoulder", "dirt", [(22.4, -1030), (22.4, -669)] + ragged((26.2, -669), (25.4, -1027)) + [(24.5, -1034)], axis_true=160.35)
# clearing before threshold 17, aerial of 2026 (V1) brought to the plan with a homography of ten corners, 2 to 6 m of error at this distance
add("Claro 17 angosto", "shoulder", "dirt", [(-7.5, -1100.3), (5.6, -1100.3), (5.3, -1118), (4.6, -1136), (4.9, -1155), (4.1, -1175), (5.2, -1186), (6.6, -1196),
     (-9.6, -1198.5), (-8.8, -1182), (-7.4, -1165), (-8.2, -1143), (-6.9, -1121)], axis_true=160.35, tint=[112, 104, 90, .55])
add("Claro 17", "shoulder", "dirt", [(-9.6, -1198.5), (6.6, -1196), (6.0, -1211), (6.4, -1226), (5.1, -1243.5), (-3.5, -1244.6), (-11.4, -1244), (-18, -1242.8), (-23, -1240.3),
     (-23.9, -1231), (-23.2, -1223), (-19.3, -1212.6), (-14.6, -1205)], axis_true=160.35)
add("Losa 17", "shoulder", "concrete", [(22.4, -1036.8), (29.5, -1049), (29.5, -1100), (22.4, -1100)], slab=[5.0, 5.0], axis_true=160.35)
add("Losa 35", "shoulder", "concrete", [(-22.4, 1037.4), (-23.1, 1037.4), (-29.3, 1048.9), (-29.3, 1100), (-22.4, 1100)], slab=[5.0, 5.0], axis_true=160.35)
add("Calle de rodaje A", "taxiway", "asphalt",
    [(-79.0, -991), (-77.3, -992), (-76.4, -996), (-75.2, -1001), (-74.8, -1005), (-73.4, -1008.4), (-70.4, -1010.4), (-44.3, -1010.8), (-33.0, -1010.0),
     (-26.6, -1006.8), (-23.3, -1002.1), (-22.3, -999), (-22.3, -1036.9), (-24.3, -1036.8), (-29.5, -1033.9), (-72.8, -1033.2), (-76.0, -1037.9),
     (-78.0, -1044.5), (-79.0, -1045)])
add("Calle de rodaje B", "taxiway", "asphalt",
    [(-73.4, -883.2), (-22.3, -884), (-22.3, -930), (-24.5, -925.5), (-29.0, -922.8), (-70.0, -922.0), (-72.6, -920.6), (-73.4, -917.8)])
# August 2026 (V1, homography of ten corners, 0.6 to 2.3 m of error here): everything is poured except a strip along the west edge, where the base is still in sight
# "shoulder" and not "apron" while the works last: no aircraft uses it, so no oil and no tyre dirt on a slab that the aerial shows clean and white
add("Plataforma nueva", "shoulder", "concrete", [(-160.5, -882.5), (-75.0, -882.5), (-75.0, -898.6), (-78.4, -899.0), (-81.0, -900.0), (-83.2, -901.7), (-84.8, -904.2), (-85.5, -907.5),
     (-85.5, -965.5), (-78.0, -965.5), (-78.0, -970.5), (-160.5, -970.5)], slab=[5.0, 5.0], tint=[238, 236, 230, .42], level=4, axis_true=160.35)
own_rnd = random.Random(31)                                                                         # its own numbers: the edges drawn before stay where they were
strip = ragged((-76.9, -966.6), (-75.8, -950), .35, 4, own_rnd) + ragged((-75.8, -950), (-75.2, -934), .35, 4, own_rnd) + ragged((-75.2, -934), (-74.2, -923.6), .3, 4, own_rnd)
add("Base sin fundir", "shoulder", "gravel", strip + [(-74.2, -923.6), (-71.9, -921.2), (-71.9, -883.4), (-87.6, -883.4), (-87.6, -966.6)], tint=[166, 162, 160, .5], fade=1.4, level=2, axis_true=160.35)
lane = ragged((-82.7, -964.6), (-82.4, -912), .22, 3, own_rnd) + [(-82.4, -912), (-81.8, -907.6), (-80.4, -904.6), (-77.9, -902.4), (-77.6, -898.0)]
add("Base humeda", "shoulder", "gravel", lane + [(-87.0, -898.0), (-87.0, -964.6)], tint=[116, 113, 112, .6], level=3, axis_true=160.35)
add("Tierra sobrante sur", "shoulder", "dirt", [(-164.0, -884.0), (-67.0, -884.0), (-67.0, -872.6)] + ragged((-68.0, -872.6), (-105.0, -868.6), .7, 4, own_rnd) +       # runs under the slab and the graded strip
   
    ragged((-105.0, -868.6), (-110.0, -873.6), .3, 3, own_rnd) + ragged((-110.0, -873.6), (-141.0, -873.8), .4, 4, own_rnd) + ragged((-141.0, -873.8), (-146.0, -869.6), .3, 3, own_rnd) +
    ragged((-146.0, -869.6), (-164.6, -870.2), .6, 4, own_rnd) + [(-164.6, -870.2)], tint=[136, 123, 98, .75], fade=1.8, level=1, axis_true=160.35)
add("Union de plataformas", "shoulder", "concrete", [(-137.5, -970.4), (-78.0, -970.4), (-77.8, -977.1), (-136.9, -976.6)], slab=[5.0, 5.0], axis_true=160.35)
add("Plataforma", "apron", "concrete", [(-136.8, -976.5), (-77.7, -977), (-79.2, -1069.5), (-138.7, -1069)], slab=[4.6, 4.6], tint=[196, 180, 150, .34],
    axis_true=160.35)
# paths between terminal and apron
add("Anden sur", "walkway", "concrete", [(-155.4, -1002.6), (-137.2, -1004.2), (-137.4, -1008.2), (-155.4, -1009.0)], slab=[2.0, 2.0])
add("Sendero 1", "walkway", "concrete", [(-155.0, -1020.9), (-137.5, -1020.9), (-137.5, -1023.2), (-155.0, -1023.2)], slab=[2.3, 2.3])
add("Sendero 2", "walkway", "concrete", [(-155.0, -1040.4), (-138.0, -1040.4), (-138.0, -1042.4), (-155.0, -1042.4)], slab=[2.0, 2.0])
add("Sendero 3", "walkway", "concrete", [(-155.0, -1047.6), (-138.2, -1047.6), (-138.2, -1053.2), (-155.0, -1053.2)], slab=[1.9, 1.9])
add("Sendero 4", "walkway", "concrete", [(-153.0, -1061.8), (-138.4, -1061.8), (-138.4, -1064.0), (-153.0, -1064.0)], slab=[2.2, 2.2])
add("Anden oeste", "walkway", "concrete", [(-155.4, -1009.0), (-152.6, -1009.0), (-152.0, -1021), (-151.6, -1067.4), (-155.2, -1067.4)], slab=[2.0, 2.0])
# floor under the light roof beside the terminal, open to the apron: the satellite shows it clear of hedges and as pale as the apron
add("Piso de la cubierta", "walkway", "concrete", [(-152.7, -1008.9), (-142.2, -1008.4), (-142.2, -1010.2), (-137.5, -1010.0), (-137.6, -1018.8), (-142.2, -1018.8), (-142.2, -1016.9), (-152.3, -1016.9)], slab=[2.3, 2.3])
# landside
park = [(-179.4, -1007.6), (-178.4, -1005.6), (-175.6, -1004.0), (-171.0, -1003.3), (-155.4, -1002.6), (-155.4, -1006.2), (-170.4, -1006.2), (-175.0, -1010.4),
        (-175.1, -1073.4), (-170.9, -1075.7), (-161.8, -1080.0), (-152.7, -1083.6), (-149.0, -1084.6), (-149.0, -1091.6), (-153.6, -1089.7),
        (-167.3, -1086.5), (-176.4, -1082.8), (-181.8, -1080.2), (-186.4, -1078.2), (-188.7, -1075.4), (-189.0, -1072.0), (-203.6, -1068.0),
        (-209.4, -1066.4), (-209.4, -1045.6), (-204.3, -1045.0), (-202.5, -1044.2), (-195.7, -1042.6), (-192.1, -1040.8), (-188.6, -1040.8),
        (-186.4, -1042.8), (-183.6, -1043.2), (-181.4, -1039.8), (-180.3, -1034.5), (-180.2, -1027), (-179.5, -1018)]
add("Parqueadero", "parking", "paver", park, axis_true=160.35)
add("Anden", "walkway", "concrete", [(-175.1, -1033.6), (-171.0, -1033.6), (-171.0, -1070.4), (-175.1, -1070.4)], slab=[1.9, 1.9], axis_true=160.35)
road = [(-149.6, -1088.4), (-136.7, -1089.6), (-90.0, -1093.4), (-80.0, -1097.4), (-71.9, -1106.0), (-66.8, -1118.0), (-64.7, -1130.0), (-64.1, -1150.0),
        (-64.1, -1355.0), (-61.6, -1370.0), (-55.5, -1382.5)]
add("Via de acceso", "road", "concrete", band(road, 5.8), slab=[3.0, 2.9])
coast = [(57.3, -640), (57.6, -765), (57.4, -905), (56.6, -1039), (53.4, -1127), (51.4, -1230), (49.6, -1262), (44.0, -1281), (-30.0, -1379), (-55.0, -1398),
         (-78.0, -1420)]
coast[0:1] = [(118, -683), (90, -697), (72, -722), (61, -752)]
del coast[4]
add("Carrera 1", "road", "dirt", band(coast, 7.0))
# national road to Coveñas: cut by the new runway
add("Via Tolu Covenas este", "road", "asphalt", band([(-76.5, 270), (-92, 261), (-120, 232), (-152, 192), (-175, 152), (-190, 110)], 6.4))
add("Via Tolu Covenas oeste", "road", "dirt", band([(77, 301), (120, 300), (175, 296), (222, 290)], 6.0))
d["pavements"] = P

# ----------------------------------------------------------------------------------------------------------------- paint
line = lambda name, pts, smooth=False, **k: dict(name=name, points=r(pts), smooth=smooth, **k)
d["taxi_lines"] = [
    line("A", [(-0.6, -976.7), (-0.6, -1021.9), (-78.2, -1020.7)], True),
    line("A2", [(-1.0, -1036.7), (-1.0, -1022.0), (-15.0, -1021.7)], True),
    line("P", [(-78.2, -1020.7), (-104.0, -1020.7)])]
d["holds"] = [{"runway": "17/35", "name": "A", "ts": [-73.4, -1020.9], "heading_true": 70.35, "width": 12.8, "pattern": "A", "instruction": False, "enhanced": False}]
edge = dict(kind="line", style="edge", color="yellow", group="taxi")
d["paint"] = [
    dict(edge, name="borde A sur", points=r([(-77.6, -1014.4), (-30, -1015.1), (-19, -1014.6), (-13.0, -1011.5), (-9.6, -1005.5), (-8.2, -997)]), smooth=False),
    dict(edge, name="borde A norte", points=r([(-77.8, -1027.2), (-30, -1028.0), (-19, -1029.0), (-13.0, -1032.0), (-9.4, -1036.5)]), smooth=False),
    dict(kind="polygon", name="cruz B 1", color="white", outline=r([(-63.6, -899.6), (-62.8, -898.0), (-26.8, -913.6), (-27.6, -915.2)])),
    dict(kind="polygon", name="cruz B 2", color="white", outline=r([(-62.8, -915.2), (-63.6, -913.6), (-27.6, -898.0), (-26.8, -899.6)])),
    # disabled bay at the entrance and in the car park
    dict(kind="polygon", name="azul parqueadero", color="blue", outline=r([(-186.3, -1044.9), (-180.8, -1044.9), (-180.8, -1053.2), (-186.3, -1053.2)])),
]
for name, t0, t1, s0, s1, n in (("fila A", -204.2, -199.6, -1045.3, -1063.6, 7), ("fila B", -195.6, -190.1, -1045.0, -1065.7, 8), ("fila C", -186.3, -180.8, -1044.9, -1067.9, 9)):
    ring = [(t0, s0), (t1, s0), (t1, s1), (t0, s1), (t0, s0)]
    d["paint"].append(dict(kind="line", name=name, color="white", width=.12, group="road", points=r(ring)))
    d["paint"] += [dict(kind="line", name=f"{name} {i}", color="white", width=.10, group="road",
                        points=r([(t0, s0 + (s1 - s0) * i / n), (t1, s0 + (s1 - s0) * i / n)])) for i in range(1, n)]
d["stands"] = [
    {"name": "1", "ts": [-122.9, -1048.6], "heading_true": 340.35, "size": "C", "kind": "tie_down", "airlines": ["nse", "efy"], "label": False, "stop_bar": False, "lead_in": False},
    {"name": "2", "ts": [-122.9, -1011.4], "heading_true": 340.35, "size": "C", "kind": "tie_down", "airlines": [], "label": False, "stop_bar": False, "lead_in": False}]
d["taxi_network"] = {
    "nodes": {"r17": [0, -1100], "rA": [0, -1021], "rB": [0, -600], "r35": [0, 1100], "a1": [-50, -1021], "a2": [-86, -1020.7], "p0": [-122.9, -1020.7], "p1": [-122.9, -1048.6],
              "p2": [-122.9, -1011.4]},
    "edges": [{"from": a, "to": b, "name": n, "kind": k} for a, b, n, k in (
        ("r17", "rA", "", "runway"), ("rA", "rB", "", "runway"), ("rB", "r35", "", "runway"), ("rA", "a1", "A", "taxi"), ("a1", "a2", "A", "taxi"), ("a2", "p0", "", "taxi"),
        ("p0", "p1", "", "taxi"), ("p0", "p2", "", "taxi"))]}

# ----------------------------------------------------------------------------------------------------- fence and boundary
FENCE_N = [(-150.6, -1067.2), (-150.6, -1083.2), (-149.0, -1084.0), (-89.5, -1088.6), (-77.0, -1091.4), (-68.4, -1100.0), (-62.6, -1113.0), (-60.4, -1125.5), (-60.0, -1150), (-59.8, -1361), (-56.4, -1369.5),
           (-46.0, -1377.5), (-37.0, -1376.5), (-30.0, -1371.5), (-5.5, -1339.0), (41.4, -1273.5), (45.0, -1261.0), (47.0, -1200), (47.6, -1104), (48.6, -976), (50.0, -863),
           (50.8, -765), (56.0, -746), (62.8, -729.5), (75.6, -706), (76.2, -640), (76.2, 285)]
FENCE_S = [(-76.2, 262), (-76.2, -780.5), (-178.6, -780.5), (-178.8, -886), (-178.4, -938), (-174.6, -1000.6), (-158.0, -1001.2)]
FENCE_W = [(-175.2, -1000.9), (-179.4, -1003.0), (-181.3, -1007.4), (-181.3, -1024.0), (-180.6, -1031.0)]          # assumed: closes the airside between the fence and the gate of the service road
d["tools"] = {"fence": [r(FENCE_N), r(FENCE_S), r(FENCE_W)]}
d["boundary"] = r(FENCE_N[9:] + [(76.6, 1168), (49, 1168), (49, 1254), (-3, 1254), (-3, 1168), (-76.6, 1168)] + FENCE_S[1:5] +
                  [(-176.5, -1000), (-181.5, -1000), (-183.5, -1030), (-211.5, -1036), (-212.5, -1070), (-216.5, -1080), (-216.5, -1097), (-194, -1098), (-193.8, -1113),
                   (-150, -1113), (-149, -1095.6), (-137, -1096.6), (-90, -1100.4), (-83.6, -1103), (-77.6, -1109.4), (-72.8, -1119.6), (-70.8, -1131), (-70.2, -1150), (-70.2, -1356),
                   (-67.4, -1373), (-60.5, -1385)])

# ------------------------------------------------------------------------------------------------------------- buildings
from_corners = lambda *p: r(p)
d["buildings"] = [
    dict(name="Terminal", outline=from_corners((-171.8, -1056.7), (-171.8, -1049.2), (-170.0, -1049.2), (-170.0, -1041.8), (-171.8, -1041.8), (-171.8, -1034.3),
                                               (-170.0, -1034.3), (-170.0, -1024.9), (-169.4, -1006.4), (-157.8, -1006.4), (-157.8, -1020.0), (-154.7, -1020.0),
                                               (-154.7, -1066.9), (-170.0, -1066.9), (-170.0, -1056.7)), height=7.8, module="buildings/terminal.py",
         origin_ts=[-155.0, -1045.5], night_ref=80),
    dict(name="Subestacion", outline=from_corners((-168.7, -1088.4), (-159.3, -1092.0), (-161.6, -1098.0), (-171.0, -1094.4)), height=4, module="buildings/service.py", origin_ts=[-164.5, -1090.2]),
    dict(name="Caseta_blanca", outline=from_corners((-155.4, -1091.6), (-150.9, -1091.0), (-150.4, -1096.4), (-154.9, -1097.0)), height=3, module="buildings/service.py", origin_ts=[-153, -1091.3]),
    dict(name="Porteria", outline=from_corners((-197.4, -1078.0), (-193.2, -1077.8), (-192.9, -1090.8), (-197.1, -1091.0)), height=3.6, module="buildings/service.py", origin_ts=[-193.1, -1084]),
    dict(name="Casa_norte", outline=from_corners((-214.0, -1084.6), (-206.0, -1083.8), (-206.6, -1095.0), (-214.4, -1093.6)), height=3.6, module="buildings/service.py", origin_ts=[-206.2, -1089]),
    dict(name="Casa_sur", outline=from_corners((-184.9, -1020.4), (-193.2, -1015.4), (-195.4, -1019.1), (-187.1, -1024.1)), height=3.9, module="buildings/service.py", origin_ts=[-189, -1017.9]),
    dict(name="Caseta_vigilancia", outline=from_corners((-177.2, -1030.4), (-174.5, -1030.4), (-174.5, -1027.6), (-177.2, -1027.6)), height=2.9, module="buildings/service.py", origin_ts=[-177, -1030.4]),
    dict(name="Caseta_plataforma", outline=from_corners((-152.0, -992.9), (-147.8, -992.9), (-147.8, -998.0), (-152.0, -998.0)), height=3, module="buildings/service.py", origin_ts=[-147.8, -995.5]),
    dict(name="Tanque_norte", outline=from_corners((-114.2, -1071.3), (-108.8, -1071.3), (-108.8, -1075.7), (-114.2, -1075.7)), height=2.2, module="buildings/service.py", origin_ts=[-111.5, -1071.3]),
]
d["clear"] = {"vegetation": [{"name": "aeropuerto", "outline": d["boundary"]}], "objects": [{"name": "aeropuerto", "outline": d["boundary"]}]}
# X-Plane 12: its own roads go inside the airport and under the roads traced here
d["clear"]["roads"] = [{"name": "aeropuerto", "outline": d["boundary"]}] + [{"name": p["name"], "outline": p["outline"]} for p in d["pavements"] if p["use"] == "road"]
d["fences"] = []
walk = lambda name, p, q, width=1.2: dict(name=name, from_tsz=list(p), to_tsz=list(q), width=width)
d["links"] = [
    walk("Sendero 1 - anden de la terminal", (-138.2, -1022.05, 0), (-153.4, -1022.05, .1)),
    walk("Sendero 2 - anden de la terminal", (-138.4, -1041.4, 0), (-153.4, -1041.4, .1)),
    walk("Sendero 3 - anden de la terminal", (-138.8, -1050.0, 0), (-153.4, -1050.0, .1), 2.0),
    walk("Sendero 4 - anden de la terminal", (-139.0, -1062.9, 0), (-153.4, -1062.9, .1)),
    walk("Plataforma - piso de la cubierta - anden", (-137.0, -1014.4, 0), (-153.6, -1014.4, 0), 1.2),
    walk("Anden de la plataforma, de punta a punta", (-153.6, -1024.0, .1), (-153.6, -1066.0, .1), 1.0),
    walk("Parqueadero - via de servicio - plataforma", (-178.6, -1012.0, 0), (-176.0, -1004.9, 0), 2.4),
    walk("Via de servicio, detras de la terminal", (-170.0, -1004.4, 0), (-154.0, -1004.6, 0), 2.4),
    walk("Via de servicio - plataforma", (-154.0, -1004.9, 0), (-136.5, -1005.9, 0), 2.4),
]
d["sense_ok"] = [
    dict(ts=[-179.0, -1031.2], radius=2, why="V2 (boJkEQttqEg, 0:39): gate of the service road beside the guard hut"),
    dict(ts=[-149.7, -1088.3], radius=4, why="P1: gate of the access road, both leaves"),
]
d["frequencies"] = []
d["terrain"] = {}
for k in ("objects", "library_objects", "lights"):
    d.setdefault(k, [])
with open(PATH, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, indent=1, ensure_ascii=False)
print("OK   ", len(P), "pavements,", len(d["buildings"]), "buildings,", len(d["paint"]), "paint entries")
