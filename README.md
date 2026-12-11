# inkscape-scripts

[![CI](https://github.com/aljazmc/inkscape-scripts/actions/workflows/ci.yml/badge.svg)](https://github.com/aljazmc/inkscape-scripts/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Inkscape 1.4](https://img.shields.io/badge/Inkscape-1.4-000000?logo=inkscape&logoColor=white)](https://inkscape.org/)
[![Python 3](https://img.shields.io/badge/Python-3-3776ab?logo=python&logoColor=white)](https://www.python.org/)
[![SVG](https://img.shields.io/badge/SVG-ElementTree-ffb13b?logo=svg&logoColor=white)](https://docs.python.org/3/library/xml.etree.elementtree.html)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![ShellCheck](https://img.shields.io/badge/ShellCheck-checked-4eaa25?logo=gnubash&logoColor=white)](https://www.shellcheck.net/)
[![Conventional Commits](https://img.shields.io/badge/Conventional%20Commits-1.0.0-fe5196?logo=conventionalcommits&logoColor=white)](https://www.conventionalcommits.org/)

Vector drawings written as code. Python scripts draw SVG documents with the
standard library, and a shell script exports them with Inkscape to PNG,
PDF, EPS, plain SVG, CAD, office, LaTeX and more, 24 formats in all.

![cyberpunk-butterfly00: a neon butterfly over a synthwave grid and a striped sun](gallery/cyberpunk-butterfly00.svg)

## Gallery

The same drawing for CAD and for a pen plotter, and its siblings:

| CAD outlines, `dxf` | Plotter, `hpgl` |
| --- | --- |
| ![The outlines of the DXF file](gallery/cyberpunk-butterfly00-dxf.png) | ![The pen strokes of the HPGL file](gallery/cyberpunk-butterfly00-hpgl.png) |

- [The raster painting](https://github.com/aljazmc/gimp-scripts/blob/main/gallery/cyberpunk-butterfly00.png)
  in gimp-scripts.
- [The animated 3D scene](https://github.com/aljazmc/blender-scripts/blob/main/gallery/cyberpunk-butterfly00.gif)
  in blender-scripts.

The pictures draw the lines of `build/cyberpunk-butterfly00.dxf` and
`build/cyberpunk-butterfly00.hpgl`, cropped to the page.

## Features

- **Drawings from code.** A project returns an SVG document built with
  Python's `xml.etree.ElementTree`, with Inkscape layers, gradients and
  glow filters.
- **24 outputs.** Raster images, print formats, plain and compressed SVG,
  DXF for CAD, HPGL for plotters, LaTeX drawing commands, office and
  animation formats, a GIMP palette and Inkscape SVG to keep editing.
- **Honest about failures.** Inkscape exits with 0 even when an export
  fails, so the scripts check that the file was written.
- **Workarounds built in.** Where Inkscape's own exporter fails from the
  command line, as for `jpg`, `tiff` and `webp`, the scripts render a PNG
  and convert it with Pillow.
- **The reference drawing.** The butterfly here is redrawn as a raster
  painting in [gimp-scripts](https://github.com/aljazmc/gimp-scripts) and
  as an animated 3D scene in
  [blender-scripts](https://github.com/aljazmc/blender-scripts), with the
  same coordinates.

## Quick start

```sh
git clone https://github.com/aljazmc/inkscape-scripts.git
cd inkscape-scripts
./project.sh cyberpunk-butterfly00 pdf
```

The PDF is written to `build/cyberpunk-butterfly00.pdf`.

## Requirements

| Requirement | Notes |
| --- | --- |
| Inkscape 1.4 | `inkscape` on the `PATH`, tested with 1.4.0 (Debian 13) and 1.4.3 (Ubuntu 26.04); its exporters need NumPy, lxml, cssselect and Scour, which Debian and Ubuntu recommend with it |
| Python 3 | with [Pillow](https://python-pillow.org/), which every export imports and `jpg`, `tiff` and `webp` are converted with |

### With Docker

The image [aljazmc/inkscape-debian](https://hub.docker.com/r/aljazmc/inkscape-debian)
holds Inkscape, Pillow and what the exporters need. From the root of the
repository:

```sh
docker run --rm --user "$(id -u):$(id -g)" -v "$PWD:/repo" -w /repo \
    aljazmc/inkscape-debian:1.4 ./project.sh cyberpunk-butterfly00 png
```

## Usage

```sh
./project.sh <project> <format>        # build one format
./project.sh <project> all             # build every format
./project.sh all <format>              # build every project
./project.sh <project> <format> clean  # remove one output
./project.sh <project> clean           # remove all outputs of a project
./project.sh clean                     # remove build/ and svg/
```

Outputs go to `build/<project>.<format>`, `gsvg` (plain SVG) to
`build/<project>.svg` and `svg` (Inkscape SVG) to `svg/<project>.svg`.
Existing outputs are skipped, so clean them to rebuild. The script can be
run from any directory. Without arguments, it prints the usage with every
format and the first ten projects.

### Formats

| Kind | Formats |
| --- | --- |
| Images | `png` `jpg` `tiff` `webp` |
| Print | `pdf` `eps` `ps` |
| SVG | `svg` `gsvg` `svgz` `zip` `tar` |
| Office and web | `odg` `emf` `wmf` `xaml` `fxg` `html` |
| CAD, plotters and code | `dxf` `hpgl` `tex` `pov` |
| Animation and palettes | `sif` `gpl` |

- `svg` saves Inkscape SVG, to open and edit the drawing in Inkscape;
  `gsvg` saves plain SVG for browsers and other programs, and `svgz` a
  compressed Inkscape SVG.
- `png` renders at 96 dpi, so a 1920×1080 drawing stays 1920×1080.
  Inkscape's own `jpg`, `tiff` and `webp` outputs fail from the command
  line, so these render a PNG and convert it with Pillow.
- `pdf`, `eps` and `ps` convert text to paths, so they need no fonts.
- `tex` writes LaTeX drawing commands for PSTricks, `zip` the SVG with
  everything it links to, `tar` each layer as a separate SVG, `gpl` a GIMP
  palette of its colors and `dxf` its outlines for CAD.
- `dxf` and `hpgl` keep the outlines only, without clipping, so the lines of the
  grid run beyond the page.
- `sif` (Synfig) drops the glow filters, which the Synfig exporter cannot
  read.

## How it works

```
project.sh ──> python3 scripts/export<format>.py
                                    │ runs the project's script
                                    ▼
   scripts/<project>/<name>.py: load_project() -> SVG string
                                    │ export()
                                    ▼
             inkscape --pipe --export-filename=build/<project>.<format>
```

- `project.sh` checks the arguments and runs `scripts/export<format>.py`
  (or `scripts/savesvg.py`) with `PROJECT=<project>`.
- Each `scripts/export<format>.py` runs the project's script and calls its
  `load_project()`, which builds the SVG and returns it with the output
  path. Its own `export()` then pipes the SVG into Inkscape with the
  `--export-*` options of the format and, where several extensions write
  the same file type, the output extension. Inkscape exits with 0 even when
  an export fails, so `export()` checks that the file was written.
- Every script stands on its own: the exporters share no module, and a
  project's script holds its whole drawing.

## Projects

A project is a folder `scripts/<theme>-<name>/` holding one self-contained
script, `<name>.py`. Its function `<name>()` returns an SVG document as a
string, built with Python's `xml.etree.ElementTree`, and its
`load_project()` hands it to the exporters with the output path.
`python3 scripts/<theme>-<name>/<name>.py` prints the SVG:

```
scripts/cyberpunk-butterfly00/
└── butterfly00.py   # butterfly00() returns the SVG document
```

The last part of the folder name is the script's name. A project needs
nothing outside its folder.

`cyberpunk-butterfly00` is a 1920×1080 neon butterfly over a synthwave grid
and a striped sun, drawn in Inkscape layers with gradients and Gaussian
blur glow filters. It is the reference for the raster version in
[gimp-scripts](https://github.com/aljazmc/gimp-scripts) and the animated 3D
version in [blender-scripts](https://github.com/aljazmc/blender-scripts),
which keep its coordinates. The drawing above was exported with
`./project.sh cyberpunk-butterfly00 gsvg`.

Themes such as `cyberpunk`, `steampunk`, `nature` and historical eras are
work in progress and kept out of the repository by `.gitignore` until they
are ready.

A neon map of the Municipality of Ptuj is drawn with the same layout in
[threejs-landscapes](https://github.com/aljazmc/threejs-landscapes): its
[packages/ptuj/inkscape-scripts](https://github.com/aljazmc/threejs-landscapes/tree/main/packages/ptuj/inkscape-scripts)
turns OpenStreetMap and elevation data into the SVG of the
[ptuj](https://github.com/aljazmc/threejs-landscapes/tree/main/packages/ptuj)
package, [playable in the browser](https://aljazmc.github.io/ptuj-preview/).

## Troubleshooting

**`ModuleNotFoundError: No module named 'PIL'`.** The `python3` on the `PATH` has
no Pillow, which every format needs, as in a virtual environment without it. On
Debian and Ubuntu install `python3-pil`, or run `pip install Pillow` inside the
environment.

**`ModuleNotFoundError: No module named 'numpy'` or `'lxml'`, then
`Failed to save` and `FAILED: exporttar`, `exportxaml` or another.** Some of
Inkscape's exporters are Python extensions with requirements of their own, which
are missing when Inkscape was installed without its recommended packages. On
Debian and Ubuntu install `python3-numpy`, `python3-lxml`, `python3-cssselect`
and `python3-scour`, or use Docker.

**`inkscape is required but was not found`.** Inkscape is not on the `PATH`. Use
Docker if you can't install it.

**`Skipping build/cyberpunk-butterfly00.png (already exists)`, and nothing is
built.** Existing outputs are kept, with exit code 0, even after their scripts
change. Clean the output first:

```sh
./project.sh cyberpunk-butterfly00 png clean
./project.sh cyberpunk-butterfly00 png
```

**`project not found: .../scripts/nature-fern`.** The project's folder doesn't
hold the script it is named after: `scripts/nature-fern/` needs `fern.py`.

**The usage is printed instead of building.** The project or the format is
misspelled. Name a project by its whole folder, `cyberpunk-butterfly00` rather
than `butterfly00`.

**A DXF or HPGL opens tiny, with lines far outside the page.** These formats have
no clipping (see [Formats](#formats)). Zoom to the page, or trim the lines in
your CAD program.

## Lint

Lint the code with [ShellCheck](https://www.shellcheck.net/) and
[Ruff](https://docs.astral.sh/ruff/):

```sh
shellcheck project.sh .github/*.sh
ruff check .
```

GitHub Actions runs the linters and a build of every format on every push and
pull request, and once a week, see
[.github/workflows/ci.yml](.github/workflows/ci.yml). The jobs that need
Inkscape run in a container of `aljazmc/inkscape-debian`, pinned by tag and
digest, with Inkscape 1.4.0, and check that it is a 1.4 release (see
`.github/check_inkscape.sh`). Dependabot proposes updates of the actions every
month; the runner is pinned to `ubuntu-26.04`, and the images by hand.

### CI on localhost

[act](https://github.com/nektos/act) runs the same jobs on localhost, e.g. as the
`gh act` extension of the GitHub CLI:

```sh
gh act                    # every job
gh act -j build           # one job
```

The jobs that need Inkscape run in `aljazmc/inkscape-debian`, the others in
`aljazmc/actions-debian`, pinned by tag and digest in `.actrc`
(`aljazmc/inkscape-debian:1.4-20261130` and `aljazmc/actions-debian:13.8-20261130`): raise them there by hand,
to a tag and digest on Docker Hub. On GitHub every job runs on `ubuntu-26.04`,
and the actions are pinned by commit.

## Releases

When CI passes on a push to `main`, [tag.yml](.github/workflows/tag.yml) tags
the commit with the next version its
[Conventional Commits](https://www.conventionalcommits.org/) ask for (see
`.github/next_version.sh`), and
[release.yml](.github/workflows/release.yml) publishes a release with the
Inkscape SVG, the PDF and the PNG of every drawing, and a zip with all of its
formats, built from that commit in the pinned `aljazmc/inkscape-debian`. Its
notes list the commits since the version before by kind (breaking changes,
features, fixes and other changes) and name the Inkscape that built the
files (see `.github/release_notes.sh`):

| Commits since the last version | Next version |
| --- | --- |
| `feat:` | minor |
| `fix:`, `perf:` | patch |
| `feat!:`, `BREAKING CHANGE:` | major, or minor before `v1.0.0` |
| only `chore:`, `docs:`, `ci:`, `refactor:`, `test:`... | no release |

The first version is `v0.1.0`.

## License

The scripts are licensed under the [MIT License](LICENSE). The files in
`gallery/` were made with them and are under the same license.

The scripts drive software that is not part of this repository and has
licenses of its own:

- [Inkscape](https://inkscape.org/about/license/) is free software under
  the GNU General Public License, version 2 or later, with some parts under
  version 3 or later. The scripts only run Inkscape as a separate program.
  Whatever you draw or export with Inkscape is yours, and the GPL does not
  apply to it.
- [Pillow](https://github.com/python-pillow/Pillow/blob/main/LICENSE) is
  licensed under the MIT-CMU (HPND) license.
