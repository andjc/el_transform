#######################################################
# EL Transform: predefined transformations
#
# Transform a string from one format to another, using a predefined transformation.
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

from functools import partial as _partial

from .transform import ASCII_TRANSFORMER as _ASCII_TRANSFORMER
from .transform import DEFAULT_TRANSFORMER as _DEFAULT_TRANSFORMER
from .transform import transform as _transform

to_latin = _partial(_transform, transformer = _DEFAULT_TRANSFORMER)
to_latin.__doc__ = """Transform a string to Latin script using the default (Any-Latin) transformation."""
to_ascii = _partial(_transform, transformer = _ASCII_TRANSFORMER)
to_ascii.__doc__ = """Transform a string to ASCII using the default (Any-ASCII) transformation."""

# Search Term Folding - https://lucene.apache.org/core/8_0_0/analyzers-icu/overview-summary.html#searchfolding
#
# - Search term folding removes distinctions (such as accent marks) between similar 
# characters. It is useful for a fuzzy or loose search. 
#
# - Search term folding implements many of the foldings specified in 
# Character Foldings as a special normalization form. This folding applies NFKC, 
# Case Folding, and many character foldings recursively. 
# https://www.unicode.org/reports/tr30/tr30-4.html#_Toc21
#
# * NFKC
# * Case Folding
# * Remove accents: LCG scripts
# * other character foldings
# * Asciify 
# * Convert Traditional to Simplified
# * Transliterate between different writing systems: e.g. Romanization. Alternatively Asciify
# * 