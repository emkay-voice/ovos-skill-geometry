# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Tests for parse_number(), the one place the skill reads a number."""
import pytest


@pytest.mark.parametrize("raw, lang, expected", [
    ("5", "en-us", 5.0),
    ("five", "en-us", 5.0),
    ("3.5", "en-us", 3.5),
    ("two and a half", "en-us", 2.5),
    ("fem", "da-dk", 5.0),
    ("3,5", "da-dk", 3.5),
    ("halvanden", "da-dk", 1.5),
    ("fünf", "de-de", 5.0),
    ("3,5", "de-de", 3.5),
    ("deux et demi", "fr-fr", 2.5),
    ("cinco", "es-es", 5.0),
])
def test_reads_digits_and_words_per_language(raw, lang, expected):
    from geometry_skill import parse_number
    assert parse_number(raw, lang) == expected


def test_lone_article_is_one():
    from geometry_skill import parse_number
    assert parse_number("en", "da-dk") == 1.0


def test_article_before_a_number_is_skipped():
    from geometry_skill import parse_number
    assert parse_number("en 5", "da-dk") == 5.0


@pytest.mark.parametrize("raw", [None, "", "banana"])
def test_no_number(raw):
    from geometry_skill import parse_number
    assert parse_number(raw, "en-us") is None


def test_unsupported_language_reads_no_number():
    from geometry_skill import parse_number
    assert parse_number("5", "xx-xx") is None
