#######################################################
# EL Transform: ustrings
#
# Unicode string normalisation, casing and casefolding utilities.
#
# The MIT License (MIT)
# Copyright © 2026 Enabling Languages
#
# Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
#
#######################################################

import icu as _icu

from .transform import create_transformer as _create_transformer
from .transform import register_transformation as _register_transformation

#
# Locale related functions, variables and constants
#

ROOT_LOCALE: _icu.Locale = _icu.Locale.getRoot()
# ROOT_LOCALE.__doc__ = "The root locale object, representing the default CLDR locale with no specific language or region settings."

DEFAULT_LOCALE: _icu.Locale = _icu.Locale.getDefault() or ROOT_LOCALE
# DEFAULT_LOCALE.__doc__ = "The default locale object for Unicode string operations, determined by the system settings or falling back to the root locale."


def set_locale(localeID: str) -> _icu.Locale:
    """Sets the locale for Unicode string operations, using icu4c.

    Args:
        localeID (str): A locale identifier string, e.g. 'en', 'fr', 'de', 'zh', etc.

    Returns:
        _icu.Locale: The configured locale object.
    """
    return _icu.Locale(localeID)


#
# Unicode case mapping functions
#


def to_lower(text: str, locale: _icu.Locale = ROOT_LOCALE) -> str:
    """Locale and language sensitive lowercase based on CLDR data

    Args:
        text (str): The input string to convert to lowercase.
        locale (_icu.Locale, optional): The locale object to use for the conversion. Defaults to ROOT_LOCALE.

    Returns:
        str: The lowercase string.
    """
    # return str(_icu.UnicodeString(text).toLower(loc))
    return _icu.CaseMap.toLower(locale, text)


def to_upper(text: str, locale: _icu.Locale = ROOT_LOCALE) -> str:
    """Locale and language sensitive uppercase based on CLDR data

    Args:
        text (str): The input string to convert to uppercase.
        locale (_icu.Locale, optional): The locale object to use for the conversion. Defaults to ROOT_LOCALE.
    Returns:
        str: The uppercase string.
    """
    # return str(_icu.UnicodeString(text).toUpper(loc))
    return _icu.CaseMap.toUpper(locale, text)


def to_title(text: str, locale: _icu.Locale = ROOT_LOCALE) -> str:
    """Locale and language sensitive title case based on CLDR data

    Args:
        text (str): The input string to convert to title case.
        locale (_icu.Locale, optional): The locale object to use for the conversion. Defaults to ROOT_LOCALE.
    Returns:
        str: The title case string.
    """
    # return str(_icu.UnicodeString(text).toTitle(loc))
    return _icu.CaseMap.toTitle(locale, 0, text)


def to_sentence(text: str, locale: _icu.Locale = ROOT_LOCALE) -> str:
    """Locale and language sensitive sentence case based on CLDR data

    Args:
        text (str): The input string to convert to sentence case.
        locale (_icu.Locale, optional): The locale object to use for the conversion. Defaults to ROOT_LOCALE.
    Returns:
        str: The sentence cased string.
    """
    return _icu.CaseMap.toTitle(locale, 64, text)


capitalise = to_sentence
capitalise.__doc__ = "Alias for to_sentence, providing a more familiar name for capitalising the first letter of a string according to locale-specific rules."

#
# Case folding functions
#


def to_casefold(text: str, turkic: bool = False) -> str:
    """Locale and language sensitive case folding based on CLDR data

    Args:
        text (str): The input string to convert to case fold.
        turkic (bool, optional): Whether to use Turkic case folding rules. Defaults to False.

    Returns:
        str: The case folded string.
    """
    option: int = 1 if turkic else 0
    return _icu.CaseMap.fold(option, text)


fold_case = to_casefold
fold_case.__doc__ = "Alias for to_casefold, providing a more concise name for performing case folding on a string according to locale-specific rules."

#
# Unicode normalisation functions
#


def NFD(text: str) -> str:
    """Unicode Normalisation Form NFD

    Args:
        text (str):String to normalise to NFD form

    Returns:
        str: The normalised string.
    """
    normaliser = _icu.Normalizer2.getNFDInstance()
    return normaliser.normalize(text)


def NFKD(text: str) -> str:
    """Unicode Normalisation Form NFKD

    Args:
        text (str):String to normalise to NFD form
    Returns:
        str: The normalised string.
    """
    normaliser = _icu.Normalizer2.getNFKDInstance()
    return normaliser.normalize(text)


def NFC(text: str) -> str:
    """Unicode Normalisation Form NFC

    Args:
        text (str):String to normalise to NFC form
    Returns:
        str: The normalised string.
    """
    normaliser = _icu.Normalizer2.getNFCInstance()
    return normaliser.normalize(text)


def NFKC(text: str):
    """Unicode Normalisation Form NFKC

    Args:
        text (str):String to normalise to NFKC form

    Returns:
        str: The normalised string.
    """
    normaliser = _icu.Normalizer2.getNFKCInstance()
    return normaliser.normalize(text)


def NFKC_CF(text: str) -> str:
    """Unicode Normalisation Form NFKC_Casefold

    Args:
        text (str):String to normalise to NFKC_Casefold form

    Returns:
        str: The normalised string.
    """
    normaliser = _icu.Normalizer2.getNFKCCasefoldInstance()
    return normaliser.normalize(text)


NFM21_RULES: str = (
    ":: NFD; "
    ":: [\\p{Hangul}] NFC ; "
    "\u004f\u031b > \u01a0 ; \u008f\u031b > \u01a1 ; \u0055\u031b > \u01af ; \u0075\u031b > \u01b0 ; "
    "\u0415\u0308 > \u0401 ; \u0435\u0308 > \u0451 ; \u0413\u0301 > \u0403 ; \u0433\u0301 > \u0453 ; "
    "\u0406\u0308 > \u0407 ; \u0456\u0308 > \u0457 ; \u041a\u0301 > \u040c ; \u043a\u0301 > \u045c ; "
    "\u0423\u0306 > \u040e ; \u0443\u0306 > \u045e ; \u0418\u0306 > \u0419 ; \u0438\u0306 > \u0439 ; "
    "\u0627\u0653 > \u0622 ; \u0627\u0654 > \u0623 ; \u0648\u0654 > \u0624 ; \u0627\u0655 > \u0625 ; "
    "\u064a\u0654 > \u0626 ; "
)


def NFM21(text:str) -> str:
    """Unicode Normalisation Form based on MARC21 character repertoire, as defined by the NFM21_RULES transformation.

    This normalisation form is designed to produce a consistent representation of strings for use in library cataloguing and metadata applications, ensuring that characters are transformed according to the specific rules outlined in the NFM21_RULES string.

    Args:
        text (str):String to normalise to MARC21 form

    Returns:
        str: The normalised string.
    """
    transform_id = "NFM21"
    transform_direction = _icu.UTransDirection.FORWARD
    # reverse_direction = False if transform_direction == _icu.UTransDirection.FORWARD else True
    reverse_direction = bool(transform_direction)
    _create_transformer(transform_id, NFM21_RULES, reverse_direction)
    _register_transformation(transform_id)
    # register_transformation(transform_id, NFM21_RULES, transform_direction)
    transformer = _icu.Transliterator.createInstance(transform_id, transform_direction)
    return transformer.transliterate(text)

