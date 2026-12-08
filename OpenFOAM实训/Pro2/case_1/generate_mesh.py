#!/usr/bin/env python3
"""Write the OpenFOAM v2412 axisymmetric nozzle mesh using classy_blocks."""

import argparse
import csv
import math
from pathlib import Path

import classy_blocks as cb


CASE = Path(__file__).resolve().parent
HALF_ANGLE = math.radians(2.5)
AXIAL_CELLS_PER_SIDE = 125
AXIAL_EXPANSION = 7.0
CORE_CELLS = 35
WALL_CELLS = 5
WALL_GROWTH = 1.1


def read_profile(path):
    with path.open(newline="", encoding="utf-8-sig") as source:
        rows = csv.DictReader(source)
        points = {"wall": [], "axis": []}
        for row in rows:
            point = tuple(float(row[f"{axis}（mm）"]) for axis in "XYZ")
            points[row["Position"].strip()].append(point)

    wall = sorted(points["wall"])
    axis = sorted(points["axis"])
    axis_y, axis_z = axis[0][1:]
    if any((y, z) != (axis_y, axis_z) for _, y, z in axis):
        raise ValueError("The axis records must lie on a straight line parallel to x.")
    if (wall[0][0], wall[-1][0]) != (axis[0][0], axis[-1][0]):
        raise ValueError("The wall and axis must share inlet and outlet stations.")
    if any(y <= axis_y or z != axis_z for _, y, z in wall):
        raise ValueError("The wall must lie on the positive-y side of the axis in the same plane.")
    if any(left[0] >= right[0] for left, right in zip(wall, wall[1:])):
        raise ValueError("The wall must have one point per axial station.")

    return [(x, y - axis_y) for x, y, _ in wall], axis_y, axis_z


def build_mesh(profile, axis_y, axis_z, first_layer):
    throat = min(range(len(profile)), key=lambda i: profile[i][1])
    throat_x, throat_radius = profile[throat]
    layer_band = first_layer * sum(WALL_GROWTH**i for i in range(WALL_CELLS))
    core_end_size = first_layer * WALL_GROWTH**WALL_CELLS

    if not 0 < throat < len(profile) - 1:
        raise ValueError("The minimum-radius station must be inside the nozzle.")
    if not 0 < first_layer or layer_band + core_end_size >= throat_radius:
        raise ValueError("The first-layer height must be positive and leave room for the core.")

    cos_angle = math.cos(HALF_ANGLE)
    sin_angle = math.sin(HALF_ANGLE)

    def point(x, radius, side):
        return (x, axis_y + radius * cos_angle, axis_z + side * radius * sin_angle)

    mesh = cb.Mesh()
    mesh.settings.scale = 0.001
    mesh.settings.merge_type = "points"

    sections = (profile[: throat + 1], profile[throat:])
    for section_index, section in enumerate(sections):
        x0, r0 = section[0]
        x1, r1 = section[-1]
        axial_expansion = AXIAL_EXPANSION if section_index else 1 / AXIAL_EXPANSION

        for is_wall_band in (False, True):
            inner_r0 = r0 - layer_band if is_wall_band else 0
            inner_r1 = r1 - layer_band if is_wall_band else 0
            outer_offset = 0 if is_wall_band else layer_band
            faces = []
            for side in (-1, 1):
                face = cb.Face([
                    point(x0, inner_r0, side),
                    point(x1, inner_r1, side),
                    point(x1, r1 - outer_offset, side),
                    point(x0, r0 - outer_offset, side),
                ])
                # This face edge runs from the downstream corner back upstream.
                face.add_edge(2, cb.Spline([
                    point(x, radius - outer_offset, side)
                    for x, radius in reversed(section[1:-1])
                ]))
                if is_wall_band:
                    face.add_edge(0, cb.Spline([
                        point(x, radius - layer_band, side) for x, radius in section[1:-1]
                    ]))
                faces.append(face)

            block = cb.Operation(*faces)
            block.chop(0, count=AXIAL_CELLS_PER_SIDE, total_expansion=axial_expansion)
            block.chop(2, count=1)
            block.set_patch("bottom", "wedgeMinus")
            block.set_patch("top", "wedgePlus")
            if section_index == 0:
                block.set_patch("left", "inlet")
            else:
                block.set_patch("right", "outlet")

            if is_wall_band:
                block.chop(1, count=WALL_CELLS, c2c_expansion=1 / WALL_GROWTH)
                block.set_patch("back", "wall")
            else:
                block.chop(1, count=CORE_CELLS, end_size=core_end_size, preserve="end_size")
                block.set_patch("front", "axis")

            mesh.add(block)

    mesh.modify_patch("axis", "empty")
    mesh.modify_patch("inlet", "patch")
    mesh.modify_patch("outlet", "patch")
    mesh.modify_patch("wall", "wall")
    mesh.modify_patch("wedgeMinus", "wedge")
    mesh.modify_patch("wedgePlus", "wedge")
    return mesh, throat_x, throat_radius, layer_band


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--first-layer-mm", type=float, default=0.10,
        help="radial thickness of the first wall cell in mm (default: 0.10)",
    )
    args = parser.parse_args()

    profile, axis_y, axis_z = read_profile(CASE / "Nozzle.csv")
    mesh, throat_x, throat_radius, layer_band = build_mesh(profile, axis_y, axis_z, args.first_layer_mm)
    output = CASE / "system" / "blockMeshDict"
    output.parent.mkdir(exist_ok=True)
    mesh.write(str(output))

    cells = 2 * AXIAL_CELLS_PER_SIDE * (CORE_CELLS + WALL_CELLS)
    print(f"{output}: {cells:,} cells, throat x={throat_x:g} mm, radius={throat_radius:.5f} mm")
    print(f"{WALL_CELLS} wall cells, growth {WALL_GROWTH:g}, radial thickness {layer_band:.5f} mm")


if __name__ == "__main__":
    main()
