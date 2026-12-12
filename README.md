# inkscape-scripts

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Inkscape 1.4](https://img.shields.io/badge/Inkscape-1.4-000000?logo=inkscape&logoColor=white)](https://inkscape.org/)
[![Outputs](https://img.shields.io/badge/outputs-24-0a7bbb)](#formats)
[![Conventional Commits](https://img.shields.io/badge/Conventional%20Commits-1.0.0-fe5196?logo=conventionalcommits&logoColor=white)](CONTRIBUTING.md#commits)

**Vector drawings, written as code.** Python draws an SVG with nothing but its
standard library, and one command has Inkscape export it to any of 24 formats,
for print, the web, office programs, CAD and pen plotters.

![A neon butterfly over a synthwave grid and a striped sun](gallery/cyberpunk-butterfly00.svg)

The same drawing for CAD and for a pen plotter:

| CAD outlines, `dxf` | Pen strokes, `hpgl` |
| --- | --- |
| ![The outlines of the DXF file](gallery/cyberpunk-butterfly00-dxf.png) | ![The pen strokes of the HPGL file](gallery/cyberpunk-butterfly00-hpgl.png) |

## Quick start

```sh
git clone https://github.com/aljazmc/inkscape-scripts.git
cd inkscape-scripts
./project.sh cyberpunk-butterfly00 pdf
```

The drawing is now in `build/cyberpunk-butterfly00.pdf`.

## Requirements

| You need | Notes |
| --- | --- |
| Inkscape 1.4 | `inkscape` on the `PATH`, with the packages your distribution recommends with it: some exporters need NumPy, lxml, cssselect and Scour. Tested with 1.4.0 and 1.4.3. |
| Python 3 with Pillow | Every exporter imports it. On Debian and Ubuntu, `python3-pil`. |

**Or only Docker.** The image
[aljazmc/inkscape-debian](https://hub.docker.com/r/aljazmc/inkscape-debian) has
everything:

```sh
docker run --rm --user "$(id -u):$(id -g)" -v "$PWD:/repo" -w /repo \
    aljazmc/inkscape-debian:1.4 ./project.sh cyberpunk-butterfly00 pdf
```

## Usage

| Command | What it does |
| --- | --- |
| `./project.sh <project> <format>` | builds one format |
| `./project.sh <project> all` | builds every format |
| `./project.sh all <format>` | builds every project |
| `./project.sh <project> [<format>] clean` | removes the outputs of a project, or one of them |
| `./project.sh clean` | removes `build/` and `svg/` |

> [!IMPORTANT]
> Existing outputs are skipped. After you change a script, clean its output
> before you build it again.

### Formats

| Kind | Formats | Good to know |
| --- | --- | --- |
| SVG | `svg` `gsvg` `svgz` `zip` `tar` | `svg` is Inkscape's own, in `svg/`, to keep editing. `gsvg` is plain SVG for browsers, saved as `build/<project>.svg`. `tar` has one SVG per layer. |
| Images | `png` `jpg` `tiff` `webp` | Rendered at 96 dpi, so a 1920×1080 drawing stays 1920×1080. |
| Print | `pdf` `eps` `ps` | Text becomes paths, so no fonts are needed. |
| CAD and plotters | `dxf` `hpgl` | Outlines only. Nothing is clipped, so the grid runs beyond the page. |
| Office and web | `odg` `emf` `wmf` `xaml` `fxg` `html` | |
| Code | `tex` `pov` | `tex` holds PSTricks commands for LaTeX. |
| Other | `sif` `gpl` | `sif` is for Synfig, without the glow. `gpl` is a GIMP palette of the colours. |

## How it works

```
project.sh ──> scripts/export<format>.py ──> scripts/<project>/<name>.py
               pipes the SVG into Inkscape   load_project() draws the SVG
```

`project.sh` runs the exporter of the format. The exporter runs the project's
script, which returns the SVG, and pipes it into Inkscape. Every script stands
on its own and imports nothing from another one.

Two of Inkscape's habits are handled for you: it exits with 0 even when an
export fails, so the exporters check that the file was written, and it can't
write `jpg`, `tiff` and `webp` from the command line, so Pillow converts them
from a PNG.

To draw something of your own, see
[Adding a project](CONTRIBUTING.md#adding-a-project).

The same butterfly, with the same coordinates, is also a raster painting in
[gimp-scripts](https://github.com/aljazmc/gimp-scripts) and an animated 3D scene
in [blender-scripts](https://github.com/aljazmc/blender-scripts).

## Troubleshooting

| What you see | What to do |
| --- | --- |
| `No module named 'PIL'` | Install `python3-pil`, or `pip install Pillow` in your virtual environment. |
| `No module named 'numpy'` or `'lxml'`, then `FAILED:` | Inkscape was installed without its recommended packages. Install `python3-numpy`, `python3-lxml`, `python3-cssselect` and `python3-scour`. |
| `Skipping build/… (already exists)` | Clean the output first: `./project.sh <project> <format> clean`. |
| `project not found: …/scripts/nature-fern` | The script must be named after the last part of its folder: `fern.py`. |
| The usage, instead of a build | The project or the format is misspelled. Give the whole name, `cyberpunk-butterfly00`. |
| A DXF or HPGL opens tiny | Its lines run far beyond the page. Zoom to the page, or trim them in your CAD program. |

## License

The scripts and the files in `gallery/` are under the [MIT License](LICENSE).
[Inkscape](https://inkscape.org/about/license/) (GNU GPL) and
[Pillow](https://github.com/python-pillow/Pillow/blob/main/LICENSE) (MIT-CMU) are
not part of this repository. What you draw with Inkscape is yours.
