import pytest
from icu import Transliterator

from el_transform.transform import (
    ASCII_TRANSFORMER,
    available_transforms,
    create_transformer,
    transform,
)


def test_available_transforms():
    # assert isinstance(available_transforms, list)
    assert "Any-Latin" in available_transforms()

def test_icu_transformer_creation():
    # Test creating a transformer with a valid id_label
    transformer = create_transformer("Any-Latin")
    assert isinstance(transformer, Transliterator)

def test_default_transform():
    assert transform("नागार्जुन") == "nāgārjuna"

def test_ascii_transform():
    assert transform("नागार्जुन", ASCII_TRANSFORMER) == "nagarjuna"

def test_icu_rules_transform():
    # Test with a different ICU transliterator
    input_text = 'አዲስ አበባ'
    # transformer = create_transformer('Ethiopic-ASCII', ':: Ethiopic-Latin; :: Latin-ASCII; :: Title;')
    transformer = create_transformer('custom1', ':: Amharic-Amharic/Geminate ; :: Ethiopic-Latin ; :: Latin-ASCII ; :: Title ;')
    assert transform(input_text, transformer) == "Addis Ababa"

def test_icu_predefined_transform():
    # Test with a predefined ICU transliterator
    input_text = 'नागार्जुन'
    transformer = create_transformer('Any-Latin')
    assert transform(input_text, transformer) == "nāgārjuna"

