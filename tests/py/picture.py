"""What the test_* files about the rendered picture measure, and their
limits. Needs Pillow."""
import drawing

DPI = 24  # a quarter of the 96 dpi of the png export
# share of fully transparent pixels: above, the page has holes
TRANSPARENT_MAX = 0.01
# mean luminance (0..255): below is black, above is washed out
DARK, BRIGHT = 5, 230
# standard deviation of luminance: below is a flat, featureless picture
CONTRAST_MIN = 10
# share of pixels that visibly change (by more than 16 of 255) when a layer is
# hidden: below, it adds nothing; a thin layer changes few pixels, but clearly
LAYER_MIN = 0.001
# mean difference from the picture in gallery/: above, the gallery is stale
GALLERY_MAX = 2.0


def luminance(image):
    from PIL import ImageStat
    return ImageStat.Stat(image.convert("L"))


def difference(a, b):
    from PIL import ImageChops
    return luminance(ImageChops.difference(a.convert("RGB"), b.convert("RGB"))).mean[0]


def changed(a, b):
    """Share of pixels that differ visibly between two pictures."""
    from PIL import ImageChops
    d = ImageChops.difference(a.convert("RGB"), b.convert("RGB")).convert("L")
    return sum(d.histogram()[17:]) / (d.width * d.height)


def without_layer(text, layer_id):
    """The document with one layer hidden."""
    root = drawing.parse(text)
    for child in root:
        if child.get("id") == layer_id:
            child.set("style", "display:none")
    import xml.etree.ElementTree as ET
    return ET.tostring(root, encoding="unicode")
