"""Data model package for my-linkml-test."""

from pathlib import Path
from .my_linkml_test import *  # noqa: F403

THIS_PATH = Path(__file__).parent

SCHEMA_DIRECTORY = THIS_PATH.parent / "schema"
MAIN_SCHEMA_PATH = SCHEMA_DIRECTORY / "my_linkml_test.yaml"
