from math import tan, radians
from pathlib import Path

import classy_blocks as cb


CASE = Path(__file__).resolve().parent
TIP, ROOF_BREAK, BASE = 77.0, 100.0, 109.0
CENTER = 25.0
SLOT_HEIGHT = 0.29
LAYERS, GROWTH = 5, 1.1
CHANNEL_FIRST, STRUT_FIRST, BASE_FIRST = 0.08, 0.05, 0.05
LAYER_SUM = sum(GROWTH**i for i in range(LAYERS))
BASE_LAYER_END = BASE + BASE_FIRST * LAYER_SUM
LAYER_GRADING = GROWTH ** (LAYERS - 1)

# Coordinates and geometric grading are specified in mm.
# Each column gives its end x, cell count and last-to-first cell width ratio.
COLUMNS = (
    (6.0, 12, 4.0),
    (65.0, 68, 0.70),
    (TIP, 28, 0.34),
    (ROOF_BREAK, 83, 1.38),
    (BASE, 65, 0.16),
    (BASE_LAYER_END, LAYERS, LAYER_GRADING),
    (115.0, 47, 3.0),
    (145.0, 94, 2.0),
    (220.0, 110, 2.0),
    (320.0, 95, 1.22),
    (340.0, 29, 0.30),
)

# Half-width of the refined slot band and outer edge of the wake at each station.
WAKE = {
    BASE: (SLOT_HEIGHT / 2, (BASE - TIP) * tan(radians(6))),
    BASE_LAYER_END: (0.15, 3.39),
    115.0: (0.20, 3.8),
    145.0: (0.35, 4.8),
    220.0: (0.48, 6.4),
    320.0: (0.62, 116 / 15),
    340.0: (0.65, 8.0),
}


def levels(x):
    roof = 50 + max(0, x - ROOF_BREAK) * tan(radians(3))
    if x >= BASE:
        slot, wake = WAKE[x]
    else:
        slot, wake = 0, max(0, x - TIP) * tan(radians(6))
    channel_layer = CHANNEL_FIRST * LAYER_SUM
    strut_layer = STRUT_FIRST * LAYER_SUM + 0.002 * max(0, x - BASE)
    return (
        0, channel_layer, CENTER - wake - strut_layer, CENTER - wake,
        CENTER - slot, CENTER + slot, CENTER + wake,
        CENTER + wake + strut_layer, roof - channel_layer, roof,
    )


def build_mesh():
    mesh = cb.Mesh()
    mesh.settings.scale = 0.001
    core = ((27, 6.0), (28, 1 / 8.0))
    wake_flank_cells, wake_flank_expansion = 100, 2.6
    rows = (
        ((LAYERS, LAYER_GRADING),), core, ((LAYERS, 1 / LAYER_GRADING),),
        ((wake_flank_cells, 1 / wake_flank_expansion),),
        ((22, 1.0),),
        ((wake_flank_cells, wake_flank_expansion),),
        ((LAYERS, LAYER_GRADING),), tuple((n, 1 / exp) for n, exp in reversed(core)),
        ((LAYERS, 1 / LAYER_GRADING),),
    )
    left = 0.0
    for right, count, expansion in COLUMNS:
        yl, yr = levels(left), levels(right)
        for row, chops in enumerate(rows):
            if left < BASE and 3 <= row <= 5:
                continue
            face = cb.Face([
                [left, yl[row], 0], [right, yr[row], 0],
                [right, yr[row + 1], 0], [left, yl[row + 1], 0],
            ])
            block = cb.Extrude(face, [0, 0, 1])
            block.chop(0, count=count, total_expansion=expansion)
            for cells, grading in chops:
                block.chop(1, count=cells, length_ratio=1 / len(chops), total_expansion=grading)
            block.chop(2, count=1)
            block.set_patch(["top", "bottom"], "frontAndBack")
            if left == 0:
                block.set_patch("left", "air_inlet")
            if right == COLUMNS[-1][0]:
                block.set_patch("right", "outlet")
            if row == 0:
                block.set_patch("front", "lower_wall")
            if row == 8:
                block.set_patch("back", "upper_wall")
            if TIP <= left < BASE:
                if row == 2:
                    block.set_patch("back", "strut_wall")
                if row == 6:
                    block.set_patch("front", "strut_wall")
            if left == BASE and 3 <= row <= 5:
                block.set_patch("left", "fuel_inlet" if row == 4 else "strut_wall")
            mesh.add(block)
        left = right

    mesh.modify_patch("frontAndBack", "empty")
    for patch in ("lower_wall", "upper_wall", "strut_wall"):
        mesh.modify_patch(patch, "wall")
    for patch in ("air_inlet", "fuel_inlet", "outlet"):
        mesh.modify_patch(patch, "patch")

    return mesh


if __name__ == "__main__":
    dictionary = CASE / "system" / "blockMeshDict"
    build_mesh().write(str(dictionary))
