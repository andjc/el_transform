#######################################################
# EL Transform: transform
#
# Transform a string from one format to another, using a specified transformation.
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


def available_transforms(term: str | None = None) -> list[str]:
    """Get a list of all available transliterator IDs available in icu4c.

    Example:
        >>> 'Any-Latin' in available_transforms()
        True
        >>> 'Any-Cham' in available_transforms()
        False

    Returns:
        list[str]: A sorted list of available transliterator IDs.
    """
    if term is not None:
        return sorted(
            [
                id
                for id in _icu.Transliterator.getAvailableIDs()
                if term.lower() in id.lower()
            ],
            key=str.lower
        )
    return sorted(_icu.Transliterator.getAvailableIDs(), key=str.lower)

def download_rules(url: str | None = None) -> str | None:
    pass

def get_rules(
    id_label: str | None = None, transformer: _icu.Transliterator = None
) -> str | None:
    if id_label is not None and id_label in list(_icu.Transliterator.getAvailableIDs()):
        return _icu.Transliterator.createInstance(id_label).toRules()
    elif transformer is not None and isinstance(transformer, _icu.Transliterator):
        return transformer.toRules()
    return None

def register_transformation(transformer: _icu.Transliterator) -> None:
    _icu.Transliterator.registerInstance(transformer)
    # return None

def create_transformer(
    id_label: str | None, rules: str | None = None, reverse: bool = False
) -> str:
    direction = (
        _icu.UTransDirection.REVERSE if reverse else _icu.UTransDirection.FORWARD
    )
    if id_label in list(_icu.Transliterator.getAvailableIDs()):
        transformer = _icu.Transliterator.createInstance(id_label, direction)
    elif rules is not None:
        label = id_label if id_label is not None else "custom"
        transformer = _icu.Transliterator.createFromRules(label, rules, direction)
    else:
        raise ValueError("Either a valid id_label or rules must be provided.")
    return transformer

ASCII_TRANSFORMER = create_transformer("Any-ASCII", ":: Any-Latn ; :: Latn-ASCII ;")
DEFAULT_TRANSFORMER = create_transformer("Any-Latin")

def transform(text: str, transformer: _icu.Transliterator = DEFAULT_TRANSFORMER) -> str:
    """Transform a string using the specified transliterator.

    Args:
        text (str): String to be transformed.
        transformer (_icu.Transliterator, optional): Transliterator to use. Defaults to DEFAULT_TRANSFORMER.

    Returns:
        str: Transformed string.
    """    
    return transformer.transliterate(text)
