"""What the test_* files about the SVG document read in it: its colors,
numbers and references, and the properties of an element."""
import re

URL = re.compile(r"url\(#([^)]+)\)")
COLOR = re.compile(r"#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?$")
COLOR_PROPERTIES = ("fill", "stroke", "stop-color", "flood-color", "lighting-color", "color")
NAMED = {"none", "currentColor", "transparent", "inherit", "black", "white"}
NUMBER = re.compile(r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")
PATH = re.compile(r"[MmLlHhVvCcSsQqTtAaZz]|" + NUMBER.pattern + r"|[\s,]+")


def local(tag):
    return tag.rsplit("}", 1)[-1]


def properties(element):
    """The element's presentation attributes and style properties."""
    found = dict(element.attrib)
    for declaration in element.get("style", "").split(";"):
        if ":" in declaration:
            key, value = declaration.split(":", 1)
            found[key.strip()] = value.strip()
    return found
