"""Overlay the model outlines on the top-view photo, scaled from the ruler.

    py -3.11 overlay.py <photo.jpg>

Scale: ruler 0 cm at u = 497.5 px, 10 cm at u = 1325 px  ->  8.275 px/mm.
Board top-left corner at (694, 411) px = model origin. Model y = up (photo v down).
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

import kasa as k

S = (1325 - 497.5) / 100.0     # px per mm
U0, V0 = 694, 411              # board top-left corner in the photo


def poly_of(cs):
    return [np.asarray(p) for p in cs.to_polygons()]


def draw_cs(ax, cs, **kw):
    for p in poly_of(cs):
        p = np.vstack([p, p[:1]])
        ax.plot(p[:, 0], p[:, 1], **kw)


def rect_xy(ax, x0, x1, y0, y1, **kw):
    ax.plot([x0, x1, x1, x0, x0], [y0, y0, y1, y1, y0], **kw)


def circle(ax, c, r, **kw):
    t = np.linspace(0, 2 * np.pi, 100)
    ax.plot(c[0] + r * np.cos(t), c[1] + r * np.sin(t), **kw)


def main():
    img = Image.open(sys.argv[1])
    w, h = img.size
    ext = [-U0 / S, (w - U0) / S, -(h - V0) / S, V0 / S]
    out = Path(__file__).parent / "out"

    for name, lim in (("overlay_full.png", (-12, 100, -52, 10)), ("overlay_board.png", (-8, 62, -46, 4))):
        fig, ax = plt.subplots(figsize=(14, 14 * (lim[3] - lim[2]) / (lim[1] - lim[0])), dpi=110)
        ax.imshow(img, extent=ext)
        ax.set_xlim(lim[0], lim[1]); ax.set_ylim(lim[2], lim[3]); ax.set_aspect("equal")
        # case
        draw_cs(ax, k.OUT, color="cyan", lw=1.5, label="kasa dış")
        draw_cs(ax, k.CAV, color="cyan", lw=1.0, ls="--", label="kasa iç boşluk")
        for x in k.TIE_X:
            ax.axvspan(x - k.TIE_W / 2, x + k.TIE_W / 2, color="white", alpha=0.15)
        # board model
        rect_xy(ax, 0, k.BOARD_L, -k.BOARD_W, 0, color="yellow", lw=1.5, label="kart (model)")
        rect_xy(ax, k.TAB[0], k.TAB[1], k.TAB[2], k.TAB[3], color="yellow", lw=1.0)
        circle(ax, k.POT_C, k.POT_R, color="orange", lw=1.5, label="pot gövde (model)")
        circle(ax, k.POT_C, k.SHAFT_D / 2 + 0.15, color="red", lw=1.5, label="mil deliği")
        rect_xy(ax, *k.MOSFET, color="magenta", lw=1.2, label="MOSFET")
        for s in k.SW:
            rect_xy(ax, *s, color="lime", lw=1.2)
        for (x0, x1, y0, y1), (my0, my1) in zip(k.SW, k.MEMB_Y):
            rect_xy(ax, k.MEMB_X[0], k.MEMB_X[1], my1, my0, color="white", lw=1, ls=":")
            ax.plot(k.SW_PRESS_X, (y0 + y1) / 2, "o", color="red", ms=6, mfc="none", mew=1.5)
        for c in k.LEDS:
            circle(ax, c, 1.6, color="red", lw=1.2)
        ax.plot([k.BOARD_L, k.XW + 30], [k.CABLE_Y, k.CABLE_Y], color="red", lw=1, ls="--", label="kablo ekseni")
        ax.plot([], [], color="lime", label="switch"); ax.plot([], [], "o", color="red", mfc="none", label="basma çubuğu")
        ax.plot([], [], color="white", ls=":", label="esnek ped")
        ax.legend(loc="lower right", fontsize=9, framealpha=0.8)
        ax.set_xlabel("mm"); ax.set_ylabel("mm"); ax.grid(alpha=0.25)
        ax.set_title(f"Model üst görünüş fotoğrafa bindirildi (cetvelden {S:.3f} px/mm)")
        fig.tight_layout(); fig.savefig(out / name); plt.close(fig)


def side(photo):
    """Side photo (board on edge, seen from the LED/pot side).
    Ruler gives 8.06 px/mm, but the board was held ~4 % closer to the camera than the ruler:
    pot centre -> board right end = 363 px vs 43.4 mm in the top view -> 8.36 px/mm.
    Board component face at v = 537, pot axis at u = 979."""
    S2, UP, VB = 8.36, 979, 537
    img = Image.open(photo)
    w, h = img.size
    x0 = k.POT_C[0] - UP / S2
    ext = [x0, x0 + w / S2, -(h - VB) / S2, VB / S2]
    out = Path(__file__).parent / "out"
    fig, ax = plt.subplots(figsize=(14, 7.5), dpi=110)
    ax.imshow(img, extent=ext)
    ax.set_xlim(-10, 75); ax.set_ylim(-14, 26); ax.set_aspect("equal")
    # case in section
    xl, xr = -k.LEFT_ROOM - k.WALL, k.XW + k.WALL
    rect_xy(ax, xl, xr, k.Z_BOT, k.Z_TOP, color="cyan", lw=1.5, label="kasa dış")
    rect_xy(ax, -k.LEFT_ROOM, k.XW, k.Z_FLOOR, k.Z_CEIL, color="cyan", lw=1, ls="--", label="iç boşluk (taban / tavan)")
    ax.axhline(k.ZP, color="cyan", lw=1, ls="-.", label="taban-kapak birleşimi")
    # board model
    rect_xy(ax, 0, k.BOARD_L, -k.BOARD_T, 0, color="yellow", lw=1.5, label="kart")
    px = k.POT_C[0]
    rect_xy(ax, px - k.POT_R, px + k.POT_R, k.POT_Z0, 0.5, color="orange", lw=1.5, label="pot gövde")
    rect_xy(ax, px - 3.5, px + 3.5, 0.5, k.BUSHING_TOP, color="orange", lw=1)
    rect_xy(ax, px - k.SHAFT_D / 2, px + k.SHAFT_D / 2, k.BUSHING_TOP, k.SHAFT_TOP, color="orange", lw=1)
    rect_xy(ax, px - k.SHAFT_D / 2 - 2, px + k.SHAFT_D / 2 + 2, k.BUSHING_TOP + 0.3, k.Z_CEIL, color="red", lw=1.2, label="kapak kovanı")
    for (sx0, sx1, *_ ) in k.SW[:1]:
        rect_xy(ax, sx0, sx1, 0, k.SW_TOP, color="lime", lw=1.2, label="switch")
    ax.plot([k.SW_PRESS_X] * 2, [k.plunger_tip(), k.Z_CEIL], color="red", lw=3, label="basma çubuğu (uzun)")
    for c in k.LEDS:
        rect_xy(ax, c[0] - 1.5, c[0] + 1.5, 0, k.LED_TOP, color="white", lw=1)
        rect_xy(ax, c[0] - 2.5, c[0] + 2.5, k.LED_TOP + 1, k.Z_CEIL, color="red", lw=1)
    ax.axhline(k.COMP_TOP, color="white", lw=0.8, ls=":", label="en yüksek parça (model)")
    ax.axhline(-k.BOARD_T - k.SOLDER_DEPTH, color="white", lw=0.8, ls="--", label="lehim/kablo altı (model)")
    ax.plot([k.BOARD_L, xr + 10], [k.CABLE_Z] * 2, color="red", ls="--", lw=1, label="kablo ekseni")
    ax.legend(loc="upper right", fontsize=8, framealpha=0.8)
    ax.grid(alpha=0.25); ax.set_xlabel("x mm"); ax.set_ylabel("z mm")
    ax.set_title(f"Yan görünüş: model kesiti fotoğrafa bindirildi ({S2} px/mm)")
    fig.tight_layout(); fig.savefig(out / "overlay_side.png"); plt.close(fig)


if __name__ == "__main__":
    main()
    if len(sys.argv) > 2:
        side(sys.argv[2])
