# Revising the DSMC lecture

Edit [DSMC_lecture.tex](DSMC_lecture.tex) directly and compile it from this directory. The source includes the TikZ diagrams and plotted coordinates. It reads seven C++ excerpts from [code/dsmc_cpp.cpp](code/dsmc_cpp.cpp) at compile time. The current [presentation PDF](DSMC_lecture.pdf) has 35 slides.

## Teaching sequence and style

The lecture is in English and follows the 16:9 Metropolis/Spruce format of [dsmc.tex](dsmc.tex), including its frame-title progress bar and numbered footer. Introduce each operation with a physical picture or a small numerical example before showing its implementation. Teal identifies particles that started in the upper half, violet those from the lower half, and gold highlights collision events.

| Slides | Topic | What to look for |
|---|---|---|
| 1–2 | Title and outline | The outline comes from the section commands. |
| 3–5 | High-altitude rarefaction | Compare mean free path with feature size. The example illustrates why the same gas can have different Knudsen numbers on different length scales. |
| 6–13 | Particles and transport | Particle weight, the step loop, the two streams, free flight, periodic wrapping and destination-cell indexing. |
| 14–24 | Collision sampling | Swept volume motivates speed weighting. The cell energy supplies a speed ceiling. Worked examples show stochastic rounding, distinct partner selection and acceptance. |
| 25–28 | Elastic scattering | A centre-of-mass diagram and a numerical pair demonstrate conservation of momentum and energy. |
| 29–35 | Interpreting the simulation | Snapshots, tagged mean velocities, temperature, heat flux, resolution, movie symbols and the closing algorithm. |

Find a frame by its title when slide numbers shift. Theme settings, listing styles, colours and shared TikZ commands are in the preamble.

## Keeping the slides aligned with the solver

The simulation uses 144 particles in a periodic 6-by-3 box, with two position coordinates and three velocity components. The time step is 0.035 and the combined collision-rate factor is 0.01625 in demo units. High-altitude flight motivates the method. The simulated example itself is a periodic mixing problem. Slides 31–32 describe moments that can be calculated from the particles. The supplied animation renders particles and collision flashes.

The TeX macro `\src{first}{last}` reads an inclusive range of source lines. If the C++ file changes, locate the operation again and check its range against the rendered listing.

| Slide | C++ lines | Operation |
|---|---|---|
| 9 | 12–17 | Initialise position, origin tag and velocity |
| 13 | 26–32 | Move, wrap and assign to a cell |
| 18 | 41–47 | Calculate the relative-speed ceiling |
| 19 | 48 | Round the candidate count stochastically |
| 21 | 49–55 | Select distinct partners and retrieve them |
| 23 | 56–58 | Test acceptance using current relative speed |
| 27 | 59–64 | Scatter elastically and record the accepted pair |

[code/dsmc_cpp.h](code/dsmc_cpp.h) defines the particle state, grid dimensions, random seed and public simulation interface. [code/show_cpp.cpp](code/show_cpp.cpp) implements the colours, 16-frame flash lifetime and movie rendering described on slide 34.

## Reproducing the plotted evidence

Ordinary text and layout edits can reuse the embedded coordinates. To refresh the figures after a physics or parameter change, compile a small C++17 driver against `code/dsmc_cpp.cpp` with `-Icode` and use this sampling order.

1. Construct one `Simulation` with the solver's seed (17 for the current figures). Record step 0 immediately after construction. Advance the same object with one `step()` call per step.
2. At steps 0 and 200, record every particle's `position.x`, `position.y` and original `upper` tag. Slide 8 and the left panel of slide 29 share the initial snapshot. The right panel uses step 200.
3. At steps 0, 5, …, 200, average `velocity.x` separately over particles with each value of `upper`. Divide each sum by its own group count. In slide 30's TikZ coordinates, horizontal position is step divided by 40 and vertical position is twice the mean velocity.
4. Update the coordinates, captions and quoted values together. In the original run, the upper/lower means were 0.742089 and −0.747237 at step 0, then 0.061376 and −0.007331 at step 100. These are sampled values from one run.

## Rebuild and check

Run the following from the directory containing the lecture so the relative listing paths resolve. The temporary directory keeps auxiliary files separate and lets you review the result before updating the presentation PDF.

```bash
build_dir=$(mktemp -d)
latexmk -xelatex -interaction=nonstopmode -halt-on-error \
  -outdir="$build_dir" DSMC_lecture.tex
pdfinfo "$build_dir/DSMC_lecture.pdf"
rg 'Overfull|Missing character|undefined references' "$build_dir/DSMC_lecture.log"
pdftoppm -scale-to 1000 -png "$build_dir/DSMC_lecture.pdf" "$build_dir/slide"
```

Check the page count against the intended revision, the outline and footer numbering, and the rendered pages for clipped listings, obscured arrows or overlapping labels. When the revision is approved for delivery, place the reviewed PDF beside the TeX source as `DSMC_lecture.pdf`.
