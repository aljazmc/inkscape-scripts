"""The Python tests, one test a file. unittest discover finds them here, as a
package, and puts tests/py first on sys.path, so they import the helpers
there: drawing, document_checks, export_checks, load_common, picture.

Run all: python3 -m unittest discover tests/py
Run one: python3 -m unittest discover tests/py -p test_ids_are_unique.py
"""
