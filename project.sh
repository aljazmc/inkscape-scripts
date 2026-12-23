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

    PROJECT="$1" python3 "scripts/$script.py" || {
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

## test_project <project>: the universal tests of tests/ and the project's own
## tests of scripts/<project>/tests/, run by scripts/test.py
test_project() {

    PROJECT="$1" python3 scripts/test.py || {
        echo "FAILED: test for $1" >&2
        status=1
    }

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

    ## Removes what renders and runs leave behind: build/, svg/, the caches and
    ## settings the tools write, Ruff's cache and Python's bytecode:
    ## ./project.sh clean [-n], -n listing them only; without -n it prints
    ## nothing unless something fails. It works in the repository of this
    ## script whichever directory it runs from, and removes only files git
    ## ignores and does not track, so never a committed file, a script of
    ## scripts/ git ignores or the editor's and Claude's files.
    local dry=""
    case "${1:-}" in
        "") ;;
        -n | --dry-run) dry=1 ;;
        *)
            echo "usage: ./project.sh clean [-n]" >&2
            exit 1
            ;;
    esac

    local root
    root=$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")
    cd "$root" || exit 1
    if [[ "$(git rev-parse --show-toplevel 2> /dev/null)" != "$root" ]]; then
        echo "clean: $root is not the root of a git repository, nothing removed" >&2
        exit 1
    fi

    # whole folders, each only if git ignores it and tracks nothing in it
    local folders=(build svg .cache .config .ruff_cache) folder
    # Python's bytecode, wherever it was written
    while IFS= read -r -d '' folder; do
        folders+=("${folder#./}")
    done < <(find . \( -name .git -o -name node_modules \) -prune -o -type d -name __pycache__ -print0)

    # generated files anywhere else, by name
    local files=() file
    while IFS= read -r -d '' file; do
        case "${file##*/}" in
            *.pyc)
                files+=("$file")
                ;;
        esac
    done < <(git ls-files -z --others --ignored --exclude-standard -- . "${folders[@]/#/:!:}")

    local remove=()
    for folder in "${folders[@]}"; do
        [[ -e "$folder" ]] || continue
        if ! git check-ignore -q "$folder/"; then
            echo "clean: keeping $folder, git does not ignore it" >&2
        elif [[ -n "$(git ls-files -- "$folder")" ]]; then
            echo "clean: keeping $folder, git tracks files in it" >&2
        else
            remove+=("$folder")
        fi
    done
    remove+=("${files[@]}")

    if [[ -n "$dry" ]]; then
        for file in "${remove[@]}"; do
            echo "would remove $file"
        done
        return 0
    fi

    for file in "${remove[@]}"; do
        rm -rf -- "$file"
    done

}

usage() {

    local IFS="|"
    echo "You should use: $0 clean [-n]" >&2
    echo "            or: $0 {all|<project>} {all|svg|${FORMATS[*]}}" >&2
    echo "            or: $0 {all|<project>} clean" >&2
    echo "            or: $0 {all|<project>} test" >&2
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

[ "$1" = "clean" ] && [ $# -le 2 ] && { clean "${@:2}"; exit; }

if [ $# -eq 2 ] && [ "$2" = "clean" ]; then
    format="all"
    action="remove"
elif [ $# -eq 3 ] && [ "$3" = "clean" ]; then
    format="$2"
    action="remove"
elif [ $# -eq 2 ] && [ "$2" = "test" ]; then
    format="all"
    action="test"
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

[ "$action" != "remove" ] && { require inkscape; require python3; }

for project in "${targets[@]}"; do
    if [ "$action" = "test" ]; then
        test_project "$project"
    else
        process "$project" "$format" "$action"
    fi
done

exit "$status"
