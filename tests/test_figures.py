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

"""The figures (figures.py) and the picture an answer shows."""
import base64
import xml.etree.ElementTree as ET
from unittest.mock import MagicMock

import pytest

from ovos_skill_geometry import GLOSSARY
from ovos_skill_geometry.figures import equation, figure, figure_svg, has_figure, num, svg

EXAMPLES = [
    ("rectangle", {"length": 12, "width": 5}, "area"),
    ("rectangle", {"length": 20, "width": 2}, "perimeter"),
    ("square", {"side": 7}, "area"),
    ("triangle", {"base": 9, "height": 4}, "area"),
    ("circle", {"radius": 3.5}, "circumference"),
    ("right_triangle", {"leg_a": 5, "leg_b": 12}, "hypotenuse"),
    ("pythagorean", {"leg_a": 8, "leg_b": 15}, "hypotenuse"),
]


@pytest.mark.parametrize("key", sorted(GLOSSARY))
def test_every_glossary_entry_has_a_figure(key):
    assert has_figure(key)
    ET.fromstring(figure_svg(key))  # well-formed


@pytest.mark.parametrize("key,dims,mark", EXAMPLES)
def test_figures_with_measures_are_well_formed_and_show_them(key, dims, mark):
    picture = figure_svg(key, dims, mark, "da-dk", hyp="?")
    ET.fromstring(picture)
    for value in dims.values():
        assert f">{num(value, 'da-dk')}" in picture


def test_figures_stay_inside_the_picture():
    for key, dims, mark in EXAMPLES:
        for el in ET.fromstring(svg(figure(key, dims, mark))).iter():
            for attr in ("x", "y", "cx", "cy"):
                if attr in el.attrib:
                    assert -1 <= float(el.attrib[attr]) <= 401, (key, el.tag, attr)


def test_numbers_are_written_the_language_s_way():
    assert num(3.5, "en-us") == "3.5"
    assert num(3.5, "da-dk") == "3,5"
    assert num(12.0, "de-de") == "12"
    assert num(50.26548, "fr-fr") == "50,27"


def test_worked_examples_in_numbers():
    assert equation("rectangle", "area", {"length": 5, "width": 3}, 15) == "5 × 3 = 15"
    assert equation("rectangle", "perimeter", {"length": 5, "width": 3}, 16) == "2 × (5 + 3) = 16"
    assert equation("square", "perimeter", {"side": 4}, 16) == "4 × 4 = 16"
    assert equation("triangle", "area", {"base": 6, "height": 4}, 12) == "½ × 6 × 4 = 12"
    assert equation("circle", "area", {"radius": 4}, 50.26548, "da-dk") == "π × 4² ≈ 50,27"
    assert equation("pythagorean", None, {"leg_a": 3, "leg_b": 4}, 5) == "√(3² + 4²) = 5"


def _screen(monkeypatch, skill, connected=True, settings=None):
    gui = MagicMock()
    gui.connected = connected
    monkeypatch.setattr(type(skill), "gui", gui, raising=False)
    monkeypatch.setattr(type(skill), "settings", settings or {}, raising=False)
    skill.speak_dialog = MagicMock()
    return gui


def test_an_answer_shows_its_figure(skill, monkeypatch):
    gui = _screen(monkeypatch, skill)
    skill.handle_area_of_rectangle(MagicMock(data={"length": "5", "width": "3"}))
    gui.show_page.assert_called_once()
    assert gui.show_page.call_args[0][0] == "SYSTEM_ImageFrame"
    image = [c.args[1] for c in gui.__setitem__.call_args_list if c.args[0] == "image"][0]
    picture = base64.b64decode(image.split(",", 1)[1]).decode()
    assert "5 × 3 = 15" in picture
    skill.speak_dialog.assert_called_once()


@pytest.mark.parametrize("connected,settings", [(False, {}), (True, {"show_pictures": False})])
def test_no_picture_without_a_screen_or_with_pictures_off(skill, monkeypatch, connected, settings):
    gui = _screen(monkeypatch, skill, connected, settings)
    skill.handle_area_of_rectangle(MagicMock(data={"length": "5", "width": "3"}))
    gui.show_page.assert_not_called()
    skill.speak_dialog.assert_called_once()
