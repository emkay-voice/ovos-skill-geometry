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

"""Writes the Adapt vocabulary for "what is <term>" in every locale.

"what is {term}" as a Padatious template matched every "what is …"
question, so "hvad er fotosyntese" got "I don't know a term called
fotosyntese" instead of reaching Common Query (Wikipedia, wiki offline). As
an Adapt intent it needs a known geometry term:

    locale/<lang>/GeometryTerm.voc   every name in glossary_names.json
    locale/<lang>/WhatIs.voc         the phrases of what_is.intent

Run after changing glossary_names.json:

    python tools/make_vocab.py
"""
import json
import sys
from pathlib import Path

LOCALE = Path(__file__).resolve().parents[1] / "locale"


def _cased(lang):
    """locale folder name for a lang tag: en-us -> en-US."""
    a, _, b = lang.partition("-")
    return f"{a}-{b.upper()}" if b else a


PHRASES = {
    "da-dk": ["hvad er"],
    "de-de": ["was ist"],
    "en-us": ["what is", "what's"],
    "es-es": ["qué es"],
    "fr-fr": ["qu'est-ce qu'", "qu'est-ce que", "c'est quoi"],
}

# Emkay's further languages (data/locale_more.py)
sys.path.insert(0, str(LOCALE.parent / "data"))
from locale_more import WHAT_IS  # noqa: E402

PHRASES.update(WHAT_IS)
# Swedish and Norwegian Bokmål, machine translated (emkay-voice/design#3)
PHRASES.update({"sv-se": ["vad är"], "nb-no": ["hva er"]})

for lang, phrases in PHRASES.items():
    loc = LOCALE / _cased(lang)
    names = json.loads((loc / "glossary_names.json").read_text(encoding="utf-8"))
    words = []
    for key, value in names.items():
        if key.startswith("_"):
            continue
        for name in (value if isinstance(value, list) else [value]):
            if name and name.lower() not in words:
                words.append(name.lower())
    (loc / "GeometryTerm.voc").write_text("\n".join(sorted(words)) + "\n", encoding="utf-8")
    (loc / "WhatIs.voc").write_text("\n".join(phrases) + "\n", encoding="utf-8")
    print(lang, len(words), "terms")
