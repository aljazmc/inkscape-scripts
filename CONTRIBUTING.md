# Contributing to inkscape-scripts

Hello, and thank you for being here! Whether you found a bug, miss a format or
want to draw something in Python, your help is welcome.

| You want to… | Do this |
| --- | --- |
| Report a bug | Look through the [issues](https://github.com/aljazmc/inkscape-scripts/issues) first. If it is new, open one with the command you ran, the whole output, what you expected, and your Inkscape version (`inkscape --version`). |
| Suggest an idea | Open an issue before you write the code. Tell us the problem it solves, and we will find the best way together. |
| Add a drawing | See [Adding a project](#adding-a-project). |
| Add a format | See [Adding a format](#adding-a-format). |
| Improve the docs | Send a pull request right away. Typos count too. |

New to pull requests? You are welcome here. Open yours even if you are unsure
about something, and say what it is: we will sort it out together.

## Making a change

1. Fork the repository and create a branch from `main`, named after the change,
   such as `feat/avif-export`.
2. Make **one change**. Two fixes are two pull requests.
3. Try it:

   ```sh
   ./project.sh cyberpunk-butterfly00 pdf clean
   ./project.sh cyberpunk-butterfly00 pdf

   ./project.sh cyberpunk-butterfly00 test
   shellcheck project.sh
   ruff check .
   ```

   Existing outputs are skipped, so `clean` comes first. You need
   [ShellCheck](https://github.com/koalaman/shellcheck#installing) and
   [Ruff](https://docs.astral.sh/ruff/installation/) for the last two.

4. Commit it as described in [Commits](#commits).
5. Open a pull request against `main`. Say what you changed, why, and how you
   tried it.

## Coding standards

We are easy-going about questions and strict about code. These rules hold for
every change, whoever makes it:

### Python

- **Ruff reports nothing.** `ruff check .` uses the rules in `ruff.toml`. Don't
  add exceptions to make a change pass.
- **Every script stands on its own.** It never imports from another script of
  this repository. If you change a function that others have a copy of, change
  every copy.
- **No new dependencies.** Drawings use the standard library, and exporters only
  Pillow besides it.
- **Small functions with plain names.** Write a docstring when the name doesn't
  say it all. Put numbers that mean something into constants at the top.

### Shell

- **ShellCheck reports nothing.** Fix what it finds; don't silence it. If it is
  wrong, disable that one check on that one line, with a comment that says why.
- **Quote every expansion**, `"$file"`, and declare the variables of a function
  `local`.
- **Fail loudly.** Say on stderr what went wrong and what to do about it, and
  exit with 1.
- **Indent with four spaces**, in Python too.

### Everywhere

- **Comments say why**, not what. The code already says what.
- **The README stays true.** A change that makes it wrong also corrects it, in
  the same pull request.
- **Never commit outputs.** `build/` and `svg/` are ignored by git for a reason.
  Only `gallery/` holds finished files.

## Adding a project

A project is one folder with one script, named after the last part of the
folder:

```
scripts/<theme>-<name>/<name>.py
```

Start from a copy of `scripts/cyberpunk-butterfly00/`. The script has to have:

| Function | What it does |
| --- | --- |
| `<name>()` | draws the SVG and returns it as a string |
| `load_project(target)` | returns the drawing for the exporters, and the path of the output, without extension |

`python3 scripts/<theme>-<name>/<name>.py > drawing.svg` is the quickest way to
look at it. Export it as `gsvg` to `gallery/` and show it in the README.

`.gitignore` keeps out folders of themes that are still in progress, and yours
may be among them. If `git status` doesn't show it, add it with `git add -f`.

## Adding a format

1. Copy the exporter that comes closest to `scripts/export<format>.py`, and
   change its last lines: the format and its options. Inkscape exits with 0 even
   when an export fails, so keep the check that the file was written.
2. Add the format to `FORMATS` in `project.sh`.
3. Add it to the table of formats in the README, and raise the count in the
   badge and in the introduction.

## Commits

Commit messages follow [Conventional
Commits](https://www.conventionalcommits.org/en/v1.0.0/), **without exception**.
The history is our changelog, so it has to read like one. A pull request with
other messages waits until they are rewritten.

```
<type>(<optional scope>): <what the commit does>
```

| Type | For | Example |
| --- | --- | --- |
| `feat` | a new project, format or option | `feat: add the hpgl format` |
| `fix` | something that was broken | `fix: keep the glow in the webp export` |
| `docs` | only documentation | `docs: list the packages that inkscape needs` |
| `refactor` | code that does the same as before | `refactor: draw both wings with one function` |
| `style` | formatting only | `style: sort the imports` |
| `chore` | versions, settings and housekeeping | `chore: remove __pycache__ in clean` |

1. **Pick the type by what changes for the user**, not by the size of the
   change. A new drawing or format is a `feat`, a wrong colour a `fix`.
2. **Write an order, in lower case, without a full stop**: `add`, not `added` or
   `adds`.
3. **Be specific.** Someone who reads only this line should know what changed.
4. **Keep it to one line** of at most 72 characters. The reasons go into the
   pull request.
5. **One commit, one change.** If you need an "and", you probably need two
   commits.
6. **Name a scope only if it helps**: the project or the format, as in
   `fix(dxf): …`.
7. **Mark a breaking change** with `!`, as in `feat!:`, and explain in the pull
   request what people have to do.

| Instead of | Write | Because |
| --- | --- | --- |
| `update dxf` | `fix(dxf): export the outlines of the wings` | It has a type, and says what was wrong. |
| `feat: Added AVIF export.` | `feat: add the avif format` | An order, in lower case, without a full stop. |
| `chore: fix crash, cleanup` | `fix: stop when inkscape is missing` | A bug fix is a `fix`. The cleanup is a commit of its own. |

Got one wrong? `git commit --amend` rewords the last commit, and
`git rebase -i main` the earlier ones.

## Before you open the pull request

- [ ] It builds: I ran `./project.sh <project> <format>` and looked at the result
- [ ] `shellcheck project.sh` and `ruff check .` report nothing
- [ ] No script imports another one, and copies of a function are still the same
- [ ] The README is still true, its tables and counts included
- [ ] No outputs are committed
- [ ] Every commit is a Conventional Commit, on one line

Thank you for taking the time. It makes a difference!
