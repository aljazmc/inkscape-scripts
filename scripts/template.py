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


def template():
    svg = ET.Element(f"{{{SVG}}}svg", width=str(WIDTH), height=str(HEIGHT),
                     viewBox=f"0 0 {WIDTH} {HEIGHT}")
    add_sky(svg)
    add_circle(svg)
    return ET.tostring(svg, encoding="unicode", xml_declaration=True)
