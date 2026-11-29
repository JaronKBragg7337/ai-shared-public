# Shared numbers for the Voyager 1 space scenes (Unreal cm; X forward, Y right, Z up; left-handed like Unreal).
# Voyager local frame: +X = high-gain dish axis (points at Earth). Booms lie roughly in the local Y-Z plane, angle phi around X.
# Sources (PRODUCTION.md): dish 3.7 m (NASA spacecraft page), ten-sided bus (NASA), three RTGs end to end on their own boom (NASA),
# magnetometer boom ~13 m with sensors at ~7 m and the tip (JPL/NTRS 19790013187), science boom opposite the magnetometer boom with
# the scan platform at its end (PBS), two ~10 m plasma wave antennas in a right-angle "V" (NASA/PBS), Golden Record (30 cm) on the bus.
import math
# dish (3.7 m across): front (concave) surface faces +X
DISH_R = 185.0; DISH_DEPTH = 52.0; DISH_X0 = 36.0
DISH_F = DISH_R ** 2 / (4 * DISH_DEPTH)                      # ~165 cm
DISH_T = 3.0
def dish_x(r): return DISH_X0 + r * r / (4 * DISH_F)
SUB_X = DISH_X0 + DISH_F * 0.78; SUB_R = 27.0                # Cassegrain subreflector on struts in front of the dish
# ten-sided bus: 1.78 m across the flats, 47 cm tall, behind the dish
BUS_FLAT = 89.0; BUS_R = BUS_FLAT / math.cos(math.radians(18)); BUS_X1 = -14.0; BUS_X0 = BUS_X1 - 47.0; BUS_XM = (BUS_X0 + BUS_X1) / 2
BAY_PHI = [18.0 + 36.0 * k for k in range(10)]               # outward normals of the ten bays
# booms (phi = angle around X in the local Y-Z plane; 0 = +Y, 90 = +Z)
SCI_PHI = 330.0; MAG_PHI = 150.0; RTG_PHI = 205.0
SCI_END = 330.0                                              # science boom ~2.3 m beyond the bus, scan platform at the end
RTG_CENTERS = (205.0, 262.0, 319.0); RTG_LEN = 51.0; RTG_RC = 12.0; RTG_RF = 20.0   # three MHW-RTGs (~40 cm across, ~51 cm long)
MAG_START = BUS_R + 6.0; MAG_LEN = 1300.0; MAG_S1 = 700.0      # 13 m Astromast, sensors at 7 m and 13 m
PWS_PHI = (240.0, 300.0); PWS_LEN = 1000.0                     # two ~10 m antennas, a "V" (about a right angle between them)
RECORD_PHI = 90.0; RECORD_R = 15.5                             # the Golden Record (30 cm disc in its cover) on the +Z bay
def ydir(phi):
    a = math.radians(phi); return (0.0, math.cos(a), math.sin(a))
def local(x, phi, r):
    d = ydir(phi); return (x, d[1] * r, d[2] * r)
RECORD_C = local(BUS_XM, RECORD_PHI, BUS_FLAT + 3.2)
ANCH = {"bus": (BUS_XM, 0.0, -BUS_FLAT * 0.6), "dish": (dish_x(110), 0.0, 110.0), "dishc": (dish_x(0) + 10, 0.0, 0.0),
        "rtg": local(BUS_XM - 30, RTG_PHI, RTG_CENTERS[1]), "mag": local(BUS_XM, MAG_PHI, 900.0), "sci": local(BUS_XM - 25, SCI_PHI, SCI_END),
        "record": RECORD_C}
# truck (truck local: X forward, origin on the ground under the middle)  - same live truck as the Pioneer episode
TRK_ROOFDISH_PIVOT = (-40.0, 0.0, 338.0)
TRK_NOZZLE = (-612.0, 0.0, 185.0)
TRK_HEAD = (305.0, 0.0, 112.0)
