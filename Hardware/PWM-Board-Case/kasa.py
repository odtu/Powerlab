"""TPU enclosure for the IRFZ46N / 8-pin IC / B220K pot board (perfboard ~51 x 24 mm).

Parts (all TPU 95A):
  base     - tray, floor on the bed. Board rests on small posts, pot body sits in its pocket.
  lid      - deep cover, printed upside down (top face on the bed). Snaps onto the base
             tongue. Pot shaft through a hole, 2 press membranes over the micro switches,
             2 LED holes with light tubes.
  grommet  - separate strain relief, printed standing. Slit lengthwise: open it, wrap it
             round the cable, seat its neck in the wall slot, close the lid.
             flange | neck in wall | flange | tapered boot with a zip-tie groove.
             Pull on the cable goes cable -> grommet ribs/zip tie -> case wall, not into
             the solder joints. The tapered boot spreads the bend.

Coordinates: board component face z = 0, board top-left corner (cable side up, MOSFET left)
at x = 0, y = 0, board towards -y. Measured from photos with the ruler -> CHECK WITH CALIPERS
the values marked (*) before printing.

    py -3.11 kasa.py
"""
import math
import sys
from pathlib import Path

import numpy as np
from manifold3d import CrossSection, Manifold

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))  # cadkit.py sits next to this file
import cadkit as ck  # noqa: E402
from cadkit import box  # noqa: E402

SEG = 64
PROJECT_SETTINGS = HERE / "profiles" / "project_settings.config"   # Bambu Lab A1 0.4, Bambu TPU 95A @BBL A1, Textured PEI (saved from the printed project)

# ---- board (measured from photos) -----------------------------------------
BOARD_L, BOARD_W, BOARD_T = 51.0, 24.0, 1.6      # (*)
TAB = (0.0, 16.3, -28.0, -24.0)                  # pot tab under the board, x0 x1 y0 y1 (*)
POT_C = (7.6, -34.0)                             # pot shaft centre (*)
POT_R = 8.5                                      # pot body radius (16-17 mm pot) (*)
POT_Z0 = -9.0                                    # pot body bottom (below board face), side photo (*)
BUSHING_TOP = 8.9                                # top of the threaded bushing above board face, side photo (*)
SHAFT_D = 6.0                                    # (*)
SHAFT_TOP = 21.0                                 # shaft end above board face (*)
MOSFET = (0.6, 10.3, -20.5, -3.6)                # TO-220 lying flat, x0 x1 y0 y1
MOSFET_BODY_C = (5.3, -7.2)                      # point on the plastic body for the hold-down pad
MOSFET_TOP = 4.8                                 # (*)
SW = [(38.0, 50.5, -7.2, -2.4), (38.0, 50.5, -15.7, -10.3)]   # micro switches x0 x1 y0 y1 (*)
SW_TOP = 7.5                                     # top of the switch lever above board face (*)
SW_PRESS_X = 46.5                                # where the plunger presses the lever (= pad centre, so the pad does not tilt it)
LEDS = [(37.2, -19.3), (44.7, -19.1)]            # 3 mm LEDs (*)
LED_TOP = 5.8                                    # side photo (*)
COMP_TOP = 12.6                                  # tallest part (lying electrolytics) (*)
SOLDER_DEPTH = 7.0                               # wires/solder below the board (*)

# ---- cable -----------------------------------------------------------------
CABLE_D = 4.2       # envelope of the twisted pair (*) measure: largest width of the twist
CABLE_Y = -6.0      # cable exit line (*)
CABLE_Z = -4.1      # cable axis = parting plane of base/lid

# ---- case ------------------------------------------------------------------
WALL, FLOOR, TOP = 2.4, 2.4, 2.4      # base wall; the lid skin (SKIN) wraps outside it -> 4.4 total. Printed 100 % solid
CLR = 0.4                       # board/pot to cavity
LEFT_ROOM = 5.5                 # wire loops round the left board edge (side photo: to x -4)
XW = 69.5                       # inner face of the cable wall (room for the cable-tie anchor)
Z_FLOOR = min(-BOARD_T - SOLDER_DEPTH - 0.5, POT_Z0 - 0.6)   # -9.6 (pot body is the deepest part)
Z_BOT = Z_FLOOR - FLOOR
Z_CEIL = COMP_TOP + 1.4                          # 14.0
Z_TOP = Z_CEIL + TOP
ZP = CABLE_Z                                     # parting plane
# v3 closure, phone-case style: the lid skin runs down outside the base wall and turns IN UNDER the
# base floor (rim in a rebate, bottom stays flush). Holding face 45 deg: a flat (90 deg) one failed as an
# overhang in the fit test. The hoop is closed at the cable notch by puzzle knobs into the base, so the
# rim only lets go if the whole perimeter stretches; peel it off from a corner to open.
SKIN = 2.0                      # lid skin thickness outside the base wall
SKIN_FIT = 0.0                  # skin inner = base outer (TPU holes print a hair small -> snug)
LIP = 1.6                       # rim reach under the base floor
LIP_LEAD, LIP_LAND = 1.6, 0.4   # 45 deg lead-in from the base face (sim: easier to fit, no square edge), land; 45 deg holding face
LIP_HOLD = LIP_LEAD + LIP_LAND + LIP     # rim zone height
BACK_BOSS = 2.0                 # skin thickened outward round the cable exit (room for the puzzle knobs)
BOSS_HALF_W = 8.0               # boss half width (y) about the cable
KNOB_R, KNOB_NECK, KNOB_REACH = 1.2, 1.4, 1.6    # puzzle knobs on the notch edges (centre KNOB_REACH in from the edge)
MEMB = 0.8                                       # switch membrane thickness (4 layers @0.2), no groove on top (v1 tore there)
MEMB_TAPER = 1.2                                 # wide 45 deg fillet where the membrane meets the ceiling
BOSS_R, BOSS_T = 4.0, 0.8                        # stiff disc round the plunger root: keeps the plunger upright
PLUNGER_EXTRA = 2.0             # plungers printed this much LONGER than the lever top: trim to fit
PLUNGER_R = 2.25                # stem
FOOT_LX = 6.0                   # wide foot along the lever; across = switch width - 0.4. The whole foot is
                                # PLUNGER_EXTRA + 0.6 tall, so trimming shaves the foot, it stays a foot
MEMB_X = (SW_PRESS_X - 9.5, SW_PRESS_X + 9.5)   # pads centred on the plunger (v1: off-centre -> plunger tipped off the lever)
MEMB_Y = [(-1.0, -8.4), (-9.4, -15.4)]  # SW1 pad, SW2 pad, ~centred on the switches (1 mm rib between, LED tubes below)

# ---- grommet ---------------------------------------------------------------
FL_D, FL_T = 9.6, 2.5          # flanges
NECK_D = 7.0                   # neck in the wall
SLOT_SQUEEZE = 0.4             # wall slot = NECK_D - squeeze (closes the slit, grips)
OUT_FL_T = 2.0
BOOT_L, BOOT_TIP_D = 20.0, CABLE_D + 2.4
CINCH_U, CINCH_W, CINCH_DEPTH = 2.5, 3.0, 0.9    # zip-tie groove on the boot (from outer flange)
RIB_D = CABLE_D - 0.8          # grip ribs inside the neck
SLIT = 0.8

# ---- zip-tie bands holding lid to base (run across the case, over top, sides, bottom)
TIE_X = ()                     # v3: no zip-tie bands (phone-case skin holds the lid)
ANCHOR_X = 64.5                # zip tie through the floor holding the cable to the base (inside, not a closure)
ANCHOR_SLOT = (4.2, 1.8)       # slot in the floor (tie width, tie thickness + clr)

ZONES = {"all": {"sparse_infill_density": "100%", "sparse_infill_pattern": "zig-zag", "wall_loops": "3"}}   # solid: TPU at 25 % crushed
RIB_X = (58.0, 61.0)           # solid cross ribs (lid + base), notched for the cable: stiffen the cable end
POST_X = 26.0                  # board-edge columns (base post + lid post): pressing the case does not reach the parts
LAYER = 0.2
# ---------------------------------------------------------------------------


def rect(x0, x1, y0, y1):
    return CrossSection.square((x1 - x0, y1 - y0)).translate((x0, y0))


def circ(c, r):
    return CrossSection.circle(r, SEG).translate(c)


def ext(cs, z0, z1):
    return Manifold.extrude(cs, z1 - z0).translate((0, 0, z0))


def cyl(c, r, z0, z1):
    return ext(circ(c, r), z0, z1)


def xcyl(y, z, r, x0, x1):
    """cylinder along x"""
    return Manifold.cylinder(x1 - x0, r, r, SEG).rotate((0, 90, 0)).translate((x0, y, z))


def stadium(xa, xb, yc, r):
    return CrossSection.batch_hull([circ((xa, yc), r), circ((xb, yc), r)])


# ---- outlines --------------------------------------------------------------
def cavity_cs():
    main = rect(-LEFT_ROOM, XW, -BOARD_W - CLR, CLR)
    pot = CrossSection.batch_hull([rect(TAB[0] - 1.6, TAB[1] + CLR, TAB[2] - 0.8, -BOARD_W),
                                   circ(POT_C, POT_R + 0.7)])
    c = main + pot
    return c.offset(4).offset(-4).offset(-2).offset(2)      # fillet inner corner, round outer


CAV = cavity_cs()
OUT = CAV.offset(WALL)


def band(d0, d1):
    return CAV.offset(d1) - (CAV.offset(d0) if d0 > 0 else CAV)


OUT_B = OUT                     # base outer
OUT = CAV.offset(WALL + SKIN)   # case outer (lid skin)


def lip_inset(z):
    """how far the base groove cuts in at height z"""
    u = z - Z_BOT
    if u < LIP_LEAD:
        return LIP * max(u, 0.0) / LIP_LEAD
    if u < LIP_LEAD + LIP_LAND:
        return LIP
    return max(0.0, LIP - (u - LIP_LEAD - LIP_LAND))


def base_envelope(d=0.0):
    """solid outer volume of the base (walls + floor + groove), grown by d"""
    zg = Z_BOT + LIP_HOLD
    e = ext(OUT_B.offset(d), zg - 0.001, ZP)
    n = int(round((zg - Z_BOT) / LAYER))
    for i in range(n):
        z0 = Z_BOT + i * LAYER
        e += ext(OUT_B.offset(d - lip_inset(z0 + LAYER / 2)), z0 - (1 if i == 0 else 0.001), z0 + LAYER + 0.001)
    return e


def wall_slot():
    return xcyl(CABLE_Y, CABLE_Z, (NECK_D - SLOT_SQUEEZE) / 2, XW - 1, XW + WALL + SKIN + BACK_BOSS + 1)


def skin_notch():
    """the only break in the lid skin: a neck-wide slot under the cable, open to the bed so the lid
    drops over the grommet neck. The base fills it from inside (same box), so the outside stays
    continuous; the grommet neck runs through base wall + skin, its outer flange sits outside."""
    rn = (NECK_D - SLOT_SQUEEZE) / 2
    return box(XW + WALL - LIP - 0.5, XW + WALL + SKIN + BACK_BOSS, CABLE_Y - rn, CABLE_Y + rn, Z_BOT, CABLE_Z)


def back_boss():
    """local thickening of the lid skin round the cable exit"""
    rn = (NECK_D - SLOT_SQUEEZE) / 2
    band = OUT.offset(BACK_BOSS) - OUT.offset(-0.01)
    return ext(band ^ rect(XW - 8, XW + 20, CABLE_Y - BOSS_HALF_W, CABLE_Y + BOSS_HALF_W), Z_BOT, CABLE_Z + rn + 2.5)


def notch_knobs(grow=0.0):
    """puzzle knobs: from each lid-skin edge of the notch into the base filler, so the skin hoop is
    closed through the base (edges can neither spread nor flex out)"""
    rn = (NECK_D - SLOT_SQUEEZE) / 2
    xm = XW + WALL + (SKIN + BACK_BOSS) / 2
    top = CABLE_Z - rn - 0.4
    k = None
    for sgn in (-1, 1):
        yc = CABLE_Y + sgn * (rn - KNOB_REACH)
        cs = circ((xm, yc), KNOB_R + grow) + rect(xm - KNOB_NECK / 2 - grow, xm + KNOB_NECK / 2 + grow,
                                                  min(yc, CABLE_Y + sgn * (rn + 0.5)), max(yc, CABLE_Y + sgn * (rn + 0.5)))
        m = ext(cs, Z_BOT - (0.01 if grow == 0 else 1), top + grow)
        k = m if k is None else k + m
    return k


def base():
    b = base_envelope() ^ box(-99, 99, -99, 99, Z_BOT, ZP)
    b -= ext(CAV, Z_FLOOR, Z_CEIL)
    # board support posts (reach 1.0 mm under the board edge)
    bot = -BOARD_T
    for px in (3.0, POST_X, 34.0):
        b += box(px - 1.5, px + 1.5, -1.0, CLR + 0.01, Z_FLOOR - 0.01, bot)
    for px in (POST_X, 40.0):
        b += box(px - 1.5, px + 1.5, -BOARD_W - CLR - 0.01, -BOARD_W + 1.0, Z_FLOOR - 0.01, bot)
    # end stop at the right board edge (keeps the board off the cable side)
    b += box(BOARD_L + 0.3, BOARD_L + 2.8, -BOARD_W - CLR - 0.01, -BOARD_W + 4.0, Z_FLOOR - 0.01, 1.0)
    # cable anchor: saddle under the cable + two floor slots, zip tie wraps cable to base,
    # band runs in a recess under the floor
    sw, st = ANCHOR_SLOT
    off = CABLE_D / 2 + 0.6 + st / 2                     # slot centre from cable line
    b += box(ANCHOR_X - sw / 2 - 0.3, ANCHOR_X + sw / 2 + 0.3, CABLE_Y - off + st / 2, CABLE_Y + off - st / 2,
             Z_FLOOR - 0.01, CABLE_Z - CABLE_D / 2 - 0.1)
    for s in (-1, 1):
        y = CABLE_Y + s * off
        b -= box(ANCHOR_X - sw / 2, ANCHOR_X + sw / 2, y - st / 2, y + st / 2, Z_BOT - 1, Z_FLOOR + 1)
    b -= box(ANCHOR_X - sw / 2, ANCHOR_X + sw / 2, CABLE_Y - off - st / 2, CABLE_Y + off + st / 2,
             Z_BOT - 1, Z_BOT + 0.8)
    b += cross_rib(Z_FLOOR - 0.01, ZP)
    b += skin_notch() - notch_knobs(0.12)
    return b - wall_slot()


def cross_rib(z0, z1):
    """solid rib across the cavity under the right zip tie, with a loose notch for the cable"""
    rib = ext(CAV ^ rect(RIB_X[0], RIB_X[1], -99, 99), z0, z1)
    return rib - xcyl(CABLE_Y, CABLE_Z, CABLE_D / 2 + 0.8, RIB_X[0] - 1, RIB_X[1] + 1)


def lid():
    lid = ext(OUT, Z_BOT, Z_TOP) - base_envelope(SKIN_FIT) - ext(CAV, Z_FLOOR, Z_CEIL)
    lid += back_boss()
    lid -= skin_notch()
    lid += notch_knobs()
    # pot: shaft hole + sleeve resting on the bushing (locates the whole board)
    sleeve = cyl(POT_C, SHAFT_D / 2 + 2.0, BUSHING_TOP + 0.3, Z_CEIL + 0.01)
    lid += sleeve
    lid -= cyl(POT_C, SHAFT_D / 2 + 0.15, BUSHING_TOP, Z_TOP + 1)
    # MOSFET hold-down pad
    lid += cyl(MOSFET_BODY_C, 2.5, MOSFET_TOP + 0.2, Z_CEIL + 0.01)
    # hold-down pin, bottom-right corner of the board
    lid += cyl((BOARD_L - 1.5, -BOARD_W + 1.5), 1.4, 0.3, Z_CEIL + 0.01)
    # LED light tubes + holes
    for c in LEDS:
        lid += cyl(c, 2.3, LED_TOP + 1.0, Z_CEIL + 0.01) - cyl(c, 1.7, LED_TOP, Z_CEIL + 1)
        lid -= cyl(c, 1.6, LED_TOP, Z_TOP + 1)
    # cross rib under the right zip tie + board-edge columns under the left one
    lid += cross_rib(ZP, Z_CEIL + 0.01)
    # columns over every base post: squeeze goes ceiling -> column -> board edge -> base post -> floor
    for px in (3.0, POST_X, 34.0):
        lid += box(px - 1.5, px + 1.5, -0.8, CLR + 0.01, 0.1, Z_CEIL + 0.01)
    for px in (POST_X, 40.0):
        lid += box(px - 1.5, px + 1.5, -BOARD_W - CLR - 0.01, -BOARD_W + 0.8, 0.1, Z_CEIL + 0.01)
    # switch membranes: wide flat pads (no groove), filleted edge, stiff boss + plunger (trim to length)
    zm = Z_TOP - MEMB
    for (x0, x1, y0, y1), (my0, my1) in zip(SW, MEMB_Y):
        yc = (y0 + y1) / 2
        pad = rect(MEMB_X[0] + 2, MEMB_X[1] - 2, my1 + 2, my0 - 2).offset(2)
        lid -= ext(pad.offset(MEMB_TAPER), Z_CEIL - 0.01, zm - MEMB_TAPER + 0.01)
        n = 6
        for i in range(n):          # stepped 45 deg taper (layer-sized steps)
            t = MEMB_TAPER * (1 - i / n)
            lid -= ext(pad.offset(t), zm - MEMB_TAPER + i * MEMB_TAPER / n, zm - MEMB_TAPER + (i + 1) * MEMB_TAPER / n + 0.001)
        lid += cyl((SW_PRESS_X, yc), BOSS_R, zm - BOSS_T, zm + 0.01)
        lid += cyl((SW_PRESS_X, yc), PLUNGER_R, plunger_tip(), zm + 0.01)
        lid += foot(y0, y1)
    return lid - wall_slot()


def foot(y0, y1):
    return box(SW_PRESS_X - FOOT_LX / 2, SW_PRESS_X + FOOT_LX / 2, y0 + 0.2, y1 - 0.2,
               plunger_tip(), plunger_tip() + PLUNGER_EXTRA + 0.6)


def plunger_tip():
    return SW_TOP - PLUNGER_EXTRA


# ---- grommet (built along +z, u = 0 at the inner flange face) --------------
def grommet():
    u1 = FL_T                 # end of inner flange
    u2 = u1 + WALL + SKIN + BACK_BOSS   # end of neck (through base wall + lid skin + boss)
    u3 = u2 + OUT_FL_T        # end of outer flange
    u4 = u3 + BOOT_L
    boot_r0 = FL_D / 2 - 0.3

    def boot_r(u):
        return boot_r0 + (BOOT_TIP_D / 2 - boot_r0) * (u - u3) / BOOT_L

    ca, cb = u3 + CINCH_U, u3 + CINCH_U + CINCH_W
    prof = [(0, 0), (FL_D / 2, 0), (FL_D / 2, u1), (NECK_D / 2, u1), (NECK_D / 2, u2),
            (FL_D / 2, u2), (FL_D / 2, u3), (boot_r0, u3),
            (boot_r(ca), ca), (boot_r(ca) - CINCH_DEPTH, ca + 0.6), (boot_r(cb) - CINCH_DEPTH, cb - 0.6),
            (boot_r(cb), cb), (BOOT_TIP_D / 2, u4), (0, u4)]
    g = Manifold.revolve(CrossSection([prof]), SEG)
    r, rr = CABLE_D / 2, RIB_D / 2
    bore = [(0, -1), (r, -1), (r, u1 - 0.2)]
    # three grip ribs through the neck, one under the zip-tie groove
    for k in range(3):
        a = u1 + 0.2 + k * ((u2 - u1) / 3)
        bore += [(r, a), (rr, a + 0.3), (rr, a + 0.5), (r, a + 0.8)]
    bore += [(r, ca + 0.6), (rr + 0.2, ca + 1.2), (rr + 0.2, cb - 1.2), (r, cb - 0.6),
             (r + 0.1, u4 - 2), (r + 0.4, u4 + 1), (0, u4 + 1)]
    g -= Manifold.revolve(CrossSection([bore]), SEG)
    g -= box(0, 20, -SLIT / 2, SLIT / 2, -1, u4 + 1)
    return g, (u1, u2, u3, u4)


def grommet_in_place(g):
    """grommet axis along +x at the cable line, neck in the wall"""
    return g.rotate((0, 90, 0)).rotate((90, 0, 0)).translate((XW - FL_T, CABLE_Y, CABLE_Z))


# ---- board proxy (for clearance check and preview only) --------------------
def board_proxy():
    p = box(0, BOARD_L, -BOARD_W, 0, -BOARD_T, 0) + box(TAB[0], TAB[1], TAB[2], TAB[3], -BOARD_T, 0)
    p += box(MOSFET[0], MOSFET[1], MOSFET[2], MOSFET[3], 0, MOSFET_TOP)
    p += box(15, 27, -10, -2, 0, COMP_TOP)                       # electrolytics
    p += box(18.5, 26.5, -22, -12, 0, 4.5)                       # DIP-8
    for (x0, x1, y0, y1) in SW:
        p += box(x0, x1, y0, y1, 0, SW_TOP)
    for c in LEDS:
        p += cyl(c, 1.5, 0, LED_TOP)
    p += box(1, 50, -23, -1, -BOARD_T - SOLDER_DEPTH + 0.5, -BOARD_T)   # wires / solder
    p += cyl(POT_C, POT_R, POT_Z0, 0.5) + cyl(POT_C, 3.5, 0.5, BUSHING_TOP) \
        + cyl(POT_C, SHAFT_D / 2, BUSHING_TOP, SHAFT_TOP)
    cable = xcyl(CABLE_Y, CABLE_Z, CABLE_D / 2 - 0.01, BOARD_L, XW + 40)
    return p, cable


def main():
    out = HERE / "out"
    out.mkdir(exist_ok=True)
    b, l = base(), lid()
    g, us = grommet()
    gp = grommet_in_place(g)
    proxy, cable = board_proxy()

    # ---- checks
    print(f"base ^ lid      {(b ^ l).volume():7.2f} mm3 (want 0)")
    trim = sum([foot(y0 - 0.3, y1 + 0.3) ^ box(-99, 99, -99, 99, plunger_tip() - 0.1, SW_TOP + 0.01) for (x0, x1, y0, y1) in SW], Manifold())
    print(f"case ^ board    {((b + l) ^ proxy - trim).volume():7.2f} mm3 (want 0; plungers left long on purpose: trim {PLUNGER_EXTRA} mm + gap)")
    print(f"case ^ grommet  {((b + l) ^ gp).volume():7.2f} mm3 (squeeze on the neck, small)")
    print(f"grommet ^ cable {(gp ^ cable).volume():7.2f} mm3 (rib grip)")
    for name, m in (("base", b), ("lid", l), ("grommet", g)):
        bb = m.bounding_box()
        print(f"{name:8s} {bb[3]-bb[0]:5.1f} x {bb[4]-bb[1]:5.1f} x {bb[5]-bb[2]:5.1f} mm  "
              f"{m.volume()/1000:5.2f} cm3 (~{m.volume()/1000*1.21:4.1f} g)  bodies {len(m.decompose())}")
    case = b + l + gp
    bb = case.bounding_box()
    print(f"assembled {bb[3]-bb[0]:.1f} x {bb[4]-bb[1]:.1f} x {bb[5]-bb[2]:.1f} mm, "
          f"shaft out of lid {SHAFT_TOP - Z_TOP:.1f} mm")

    # ---- print layout: base as is, lid upside down, grommet standing
    def to_bed(m, dx, dy):
        bb = m.bounding_box()
        return m.translate((dx - bb[0], dy - bb[1], -bb[2]))
    pb = to_bed(b, 0, 0)
    pl = to_bed(l.rotate((180, 0, 0)), 0, 56)
    pg = to_bed(g, 80, 10)
    for name, m in (("base", pb), ("lid", pl), ("grommet", pg)):
        ck.write_stl(out / f"{name}.stl", m)
    plate = pb + pl + pg
    pbb = plate.bounding_box()
    zone = box(pbb[0] - 1, pbb[3] + 1, pbb[1] - 1, pbb[4] + 1, -1, pbb[5] + 1)
    ck.write_3mf(out / "kasa.3mf", plate, {"all": (zone, ZONES["all"])},
                 project_settings=PROJECT_SETTINGS, layer=LAYER, title="pwm_kasa")
    # lid alone, for reprints
    pl1 = to_bed(l.rotate((180, 0, 0)), 0, 0)
    lbb = pl1.bounding_box()
    lzone = box(lbb[0] - 1, lbb[3] + 1, lbb[1] - 1, lbb[4] + 1, -1, lbb[5] + 1)
    ck.write_3mf(out / "kapak.3mf", pl1, {"all": (lzone, ZONES["all"])},
                 project_settings=PROJECT_SETTINGS, layer=LAYER, title="pwm_kapak")

    # ---- previews
    TEAL, RED, BOARD, GRAY, YEL = (0.22, 0.50, 0.60), (0.80, 0.35, 0.30), (0.55, 0.40, 0.25), (0.6, 0.6, 0.6), (0.85, 0.75, 0.3)
    cut_cable = box(-99, 99, CABLE_Y, 99, -99, 99)
    cut_pot = box(-99, 99, POT_C[1], 99, -99, 99)
    lid_up = l.translate((0, 0, 25))
    panels = [
        ([(b, TEAL), (l, (0.30, 0.60, 0.68)), (gp, RED)], 28, -60, "assembled"),
        ([(b, TEAL), (proxy, BOARD), (cable, GRAY), (gp, RED), (lid_up, (0.30, 0.60, 0.68))], 35, -55,
         "exploded: board in base, lid lifted"),
        ([(b ^ cut_cable, TEAL), (l ^ cut_cable, (0.30, 0.60, 0.68)), (gp ^ cut_cable, RED),
          (proxy ^ cut_cable, BOARD), (cable ^ cut_cable, GRAY)], 0.01, -90,
         "section on cable line: grommet locked in wall"),
        ([(l.rotate((180, 0, 0)), (0.30, 0.60, 0.68))], 60, -60, "lid inside: membranes, plungers, LED tubes, pot sleeve"),
        ([(b, TEAL), (cable, GRAY), (gp, RED)], 40, -120, "base: cable saddle + zip-tie slots, tie grooves"),
        ([((b + l) ^ cut_pot, TEAL), (proxy ^ cut_pot, BOARD)], 0.01, -90, "section through pot shaft"),
    ]
    ck.render(out / "preview.png", panels,
              f"PWM board TPU case - {bb[3]-bb[0]:.0f} x {bb[4]-bb[1]:.0f} x {bb[5]-bb[2]:.0f} mm", cols=3, size=(5.5, 4.6))


if __name__ == "__main__":
    main()
