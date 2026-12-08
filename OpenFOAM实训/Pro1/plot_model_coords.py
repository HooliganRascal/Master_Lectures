import csv
from pathlib import Path

import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import proj3d


def main():
    csv_path = Path(__file__).with_name("Model_Coord.csv")
    with csv_path.open(encoding="utf-8-sig", newline="") as csv_file:
        rows = csv.reader(csv_file)
        next(rows)
        coordinates = [tuple(map(float, row)) for row in rows if row]

    x, y, z = zip(*coordinates)
    figure = plt.figure(figsize=(10, 6))
    axes = figure.add_subplot(projection="3d")
    points = axes.scatter(x, y, z, s=36, depthshade=False)
    axes.set(xlabel="X (mm)", ylabel="Y (mm)", zlabel="Z (mm)")
    axes.set_title("Model coordinates · Click a point to show or hide its coordinates")

    label = axes.text2D(
        0.02, 0.96, "", transform=axes.transAxes, va="top",
        bbox={"facecolor": "white", "edgecolor": "0.8"},
        visible=False,
    )
    selected = None
    press_position = None

    def on_press(event):
        nonlocal press_position
        press_position = (event.x, event.y) if event.inaxes is axes else None

    def on_release(event):
        nonlocal selected
        if event.button != 1 or event.inaxes is not axes or press_position is None:
            return
        if abs(event.x - press_position[0]) + abs(event.y - press_position[1]) > 4:
            return

        hit, details = points.contains(event)
        if hit:
            screen_x, screen_y, _ = proj3d.proj_transform(x, y, z, axes.get_proj())
            pixel_positions = axes.transData.transform(list(zip(screen_x, screen_y)))
            index = min(
                details["ind"],
                key=lambda i: (pixel_positions[i, 0] - event.x) ** 2
                + (pixel_positions[i, 1] - event.y) ** 2,
            )
            selected = None if selected == index else index
        else:
            selected = None

        label.set_visible(selected is not None)
        if selected is not None:
            px, py, pz = coordinates[selected]
            label.set_text(f"X = {px:g} mm\nY = {py:g} mm\nZ = {pz:g} mm")
        figure.canvas.draw_idle()

    figure.canvas.mpl_connect("button_press_event", on_press)
    figure.canvas.mpl_connect("button_release_event", on_release)
    plt.show()


if __name__ == "__main__":
    main()
