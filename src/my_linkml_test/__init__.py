"""my-linkml-test.

This is a test. This is only a test.
"""

try:
    from my_linkml_test._version import __version__, __version_tuple__
except ImportError:  # pragma: no cover
    __version__ = "0.0.0"
    __version_tuple__ = (0, 0, 0)
