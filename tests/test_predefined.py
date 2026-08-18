import pytest

from el_transform.predefined_transforms import to_ascii, to_latin


def test_default_transform():
    assert to_latin("नागार्जुन") == "nāgārjuna"

def test_ascii_transform():
    assert to_ascii("नागार्जुन") == "nagarjuna"
