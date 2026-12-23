"""A universal test, for every project."""

SVG = "{http://www.w3.org/2000/svg}"
INKSCAPE = "{http://www.inkscape.org/namespaces/inkscape}"


def test_document(svg, project_dir):
    """A Full HD SVG document of named Inkscape layers, and every reference
    to an id inside it points to an element that is there."""
    assert svg.tag == SVG + "svg"
    assert svg.get("viewBox") == "0 0 1920 1080"
    layers = [g for g in svg.findall(SVG + "g")
              if g.get(INKSCAPE + "groupmode") == "layer"]
    assert layers, "no layer"
    assert all(layer.get(INKSCAPE + "label") for layer in layers)
    ids = {element.get("id") for element in svg.iter() if element.get("id")}
    for element in svg.iter():
        for value in element.attrib.values():
            if value.startswith("url(#"):
                assert value[5:-1] in ids, value
