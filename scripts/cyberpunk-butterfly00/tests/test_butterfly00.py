"""The tests of cyberpunk-butterfly00."""

INKSCAPE = "{http://www.inkscape.org/namespaces/inkscape}"


def test_layers(svg, project_dir):
    """The scene drawn from the back to the front: sky, sun, grid, and the
    butterfly's wings under its body."""
    labels = [g.get(INKSCAPE + "label") for g in svg
              if g.get(INKSCAPE + "groupmode") == "layer"]
    assert labels == ["Sky", "Sun", "Grid", "Wings", "Body"]
