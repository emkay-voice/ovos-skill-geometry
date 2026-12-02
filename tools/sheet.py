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

"""Writes docs/figures.svg: every picture of the glossary on one sheet, for
the README.

    python tools/sheet.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from figures import figure  # noqa: E402

SIZE, PER_ROW = 200, 6


def main():
    keys = sorted(json.loads((ROOT / "data" / "glossary.json").read_text()),
                  key=lambda k: ({"shape2d": 0, "shape3d": 1, "term": 2}[
                      json.loads((ROOT / "data" / "glossary.json").read_text())[k]], k))
    cells = []
    for i, key in enumerate(keys):
        x, y = (i % PER_ROW) * SIZE, (i // PER_ROW) * SIZE
        cells.append(f'<g transform="translate({x} {y}) scale({SIZE / 400})">'
                     f'<rect width="400" height="400" rx="24" fill="#111"/>{figure(key)}</g>')
    rows = (len(keys) + PER_ROW - 1) // PER_ROW
    out = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {PER_ROW * SIZE} {rows * SIZE}" '
           f'fill="none" stroke-linecap="round" stroke-linejoin="round">'
           f'<rect width="100%" height="100%" fill="#000"/>{"".join(cells)}</svg>\n')
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "figures.svg").write_text(out, encoding="utf-8")
    print("docs/figures.svg:", len(keys), "figures")


if __name__ == "__main__":
    main()
