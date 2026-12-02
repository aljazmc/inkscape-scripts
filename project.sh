#!/bin/bash

FORMATS=(
    dxf emf eps fxg gpl gsvg hpgl html jpg odg pdf png pov ps sif svgz tar
    tex tiff webp wmf xaml zip
)

status=0

cd "$(dirname "$0")" || exit 1

require() {

    local bin
    if bin=$(command -v "$1"); then
        echo "$1 found at: $bin"
    else
        echo "$1 is required but was not found" >&2
        exit 1
    fi

}

projects() {

    find scripts -mindepth 1 -maxdepth 1 -type d ! -name __pycache__ -printf '%f\n' | sort

}

output() {

    case "$2" in
        svg) echo "svg/$1.svg" ;;
        gsvg) echo "build/$1.svg" ;;
        *) echo "build/$1.$2" ;;
    esac

}

run() {

    local script file
    script="export$2"
    [ "$2" = "svg" ] && script="savesvg"
    file=$(output "$1" "$2")

    if [ -e "$file" ]; then
        echo "Skipping $file (already exists)"
        return
    fi

    PROJECT="$1" PYTHONPATH="scripts${PYTHONPATH:+:$PYTHONPATH}" python3 "scripts/$script.py" || {
        echo "FAILED: $script for $1" >&2
        status=1
    }

}

remove() {

    local file
    file=$(output "$1" "$2")

    if [ -e "$file" ]; then
        rm -f "$file"
        echo "Removed $file"
    fi

}

process() {

    local format formats=("$2")
    [ "$2" = "all" ] && formats=("${FORMATS[@]}" svg)

    for format in "${formats[@]}"; do
        case "$3" in
            run) run "$1" "$format" ;;
            remove) remove "$1" "$format" ;;
        esac
    done

}

clean() {

    find . -type d -name __pycache__ -prune -exec rm -rf {} +
    rm -rf build svg .cache .config .ruff_cache

}

taken() {

    # needs python3; without it every name passes
    command -v python3 > /dev/null || return 1
    python3 -I -c '
import importlib.util, keyword, sys
name = sys.argv[1]
sys.path.append("scripts")
spec = importlib.util.find_spec(name)
# a folder without __init__.py has no origin and takes no name
sys.exit(0 if keyword.iskeyword(name) or spec and spec.origin else 1)
' "$1"

}

new() {

    # the part of the folder name after its last hyphen is the module and the
    # function, so it must be a Python name that no other module has
    local LC_ALL=C dir="scripts/$1" folder=$1 name
    name=${folder##*-}

    if ! [[ "$folder" =~ ^[A-Za-z0-9][A-Za-z0-9_-]*$ && "$name" =~ ^[A-Za-z][A-Za-z0-9_]*$ ]]; then
        echo "Bad project name: $1 (use letters, digits, _ and -, and a Python name after the last -)" >&2
        exit 1
    fi

    case "$1" in
        all|clean|new)
            echo "Bad project name: $1 is a command" >&2
            exit 1
            ;;
    esac

    # the names the template uses itself
    case "$name" in
        add_*|element|ET|HEIGHT|INKSCAPE|SVG|WIDTH)
            echo "Bad project name: the template uses $name" >&2
            exit 1
            ;;
    esac

    if taken "$name"; then
        echo "Bad project name: $name is a Python keyword or another module" >&2
        exit 1
    fi

    if [ -e "$dir" ]; then
        echo "$dir already exists" >&2
        exit 1
    fi

    mkdir "$dir" || exit 1

    cat << EOF > "$dir/$name.py"
import xml.etree.ElementTree as ET

SVG = "http://www.w3.org/2000/svg"
INKSCAPE = "http://www.inkscape.org/namespaces/inkscape"

WIDTH = 1920
HEIGHT = 1080

ET.register_namespace("", SVG)
ET.register_namespace("inkscape", INKSCAPE)


def element(parent, tag, **attributes):
    """Attribute names use "_" for "-", e.g. stroke_width="2"."""
    return ET.SubElement(parent, f"{{{SVG}}}{tag}",
                         {key.replace("_", "-"): str(value)
                          for key, value in attributes.items()})


def add_layer(svg, name):
    layer = element(svg, "g", id=name.lower().replace(" ", "-"))
    layer.set(f"{{{INKSCAPE}}}groupmode", "layer")
    layer.set(f"{{{INKSCAPE}}}label", name)
    return layer


def add_sky(svg):
    element(add_layer(svg, "Sky"), "rect", x=0, y=0, width=WIDTH,
            height=HEIGHT, fill="#14213d")


def add_circle(svg):
    element(add_layer(svg, "Circle"), "circle", cx=WIDTH // 2, cy=HEIGHT // 2,
            r=300, fill="#fca311")


def $name():
    svg = ET.Element(f"{{{SVG}}}svg", width=str(WIDTH), height=str(HEIGHT),
                     viewBox=f"0 0 {WIDTH} {HEIGHT}")
    add_sky(svg)
    add_circle(svg)
    return ET.tostring(svg, encoding="unicode", xml_declaration=True)
EOF

    echo "Created $dir/$name.py"
    echo "Build it with: $0 $1 png"

}

usage() {

    local IFS="|"
    echo "You should use: $0 clean" >&2
    echo "            or: $0 new <project>" >&2
    echo "            or: $0 {all|<project>} {all|svg|${FORMATS[*]}}" >&2
    echo "            or: $0 {all|<project>} clean" >&2
    echo "            or: $0 {all|<project>} {svg|${FORMATS[*]}} clean" >&2
    echo "Projects: $(projects | head | paste -sd'\n')" >&2
    exit 1

}

valid_format() {

    local format
    [ "$1" = "all" ] || [ "$1" = "svg" ] && return 0
    for format in "${FORMATS[@]}"; do
        [ "$1" = "$format" ] && return 0
    done
    return 1

}

[ "$1" = "clean" ] && [ $# -eq 1 ] && { clean; exit; }
[ "$1" = "new" ] && [ $# -eq 2 ] && { new "$2"; exit; }

if [ $# -eq 2 ] && [ "$2" = "clean" ]; then
    format="all"
    action="remove"
elif [ $# -eq 3 ] && [ "$3" = "clean" ]; then
    format="$2"
    action="remove"
elif [ $# -eq 2 ]; then
    format="$2"
    action="run"
else
    usage
fi

valid_format "$format" || usage

if [ "$1" = "all" ]; then
    mapfile -t targets < <(projects)
elif [ -d "scripts/$1" ]; then
    targets=("$1")
else
    usage
fi

[ "$action" = "run" ] && { require inkscape; require python3; }

for project in "${targets[@]}"; do
    process "$project" "$format" "$action"
done

exit "$status"
