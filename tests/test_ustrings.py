import pytest
from icu import Locale

from el_transform.ustrings import (
    NFC,
    NFD,
    NFKC,
    NFKC_CF,
    NFKD,
    set_locale,
    to_casefold,
    to_lower,
    to_title,
    to_upper,
)

tr_loc = set_locale("tr_TR")
nl_loc = set_locale("nl_NL")

def test_set_locale():
    assert isinstance(tr_loc, Locale)

def test_to_lower():
    assert to_lower("İstanbul", tr_loc) == "istanbul"

def test_to_upper():
    assert to_upper("istanbul", tr_loc) == "İSTANBUL"

def test_to_title():
    assert to_title("oude ijssel", nl_loc) == "Oude IJssel"

def test_to_casefold():
    assert to_casefold("Straße") == "strasse"

def test_NFD():
    assert NFD("\u00C5") == "A\u030A"  # Å decomposed to A + ring

def test_NFC():
    assert NFC("A\u030A") == "\u00C5"  # A + ring composed to Å

def test_NFKD():
    assert NFKD('\u1E9B\u0323') == 's\u0323\u0307'  # ṛ̇ decomposed to r + dot below + dot above

def test_NFKC():
    assert NFKC("\u1E9B\u0323") == "\u1E69"   # ṛ̇ composed to s with Dot Below and Dot Above

def test_NFKC_CF():
    assert NFKC_CF("Ａ") == "a"  # Fullwidth A to ASCII a