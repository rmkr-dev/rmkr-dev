"""Unit tests for scripts/generate-stats-svgs.py."""
from __future__ import annotations

import importlib.util
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from xml.etree import ElementTree as ET


def _load_stats_module():
    script_path = Path(__file__).resolve().parents[1] / "scripts" / "generate-stats-svgs.py"
    spec = importlib.util.spec_from_file_location("generate_stats_svgs", script_path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


stats = _load_stats_module()


class GenerateStatsSvgsTests(unittest.TestCase):
    def test_card_escapes_xml_and_produces_valid_svg(self) -> None:
        svg = stats.card(
            "@rmkr-dev <Stats>",
            [("A & B", "10 > 5"), ("Account created", "—")],
        )
        root = ET.fromstring(svg)
        self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")
        self.assertIn("@rmkr-dev &lt;Stats&gt;", svg)
        self.assertIn("A &amp; B", svg)

    def test_langs_card_bar_segments_stay_within_inner_width(self) -> None:
        langs = [("Python", 9950)] + [(f"Lang{i}", 1) for i in range(7)]
        svg = stats.langs_card(langs, width=420)
        root = ET.fromstring(svg)
        self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")

        # Bar rect segments after the background track must stay within [20, 400].
        rects = [
            (int(m.group(1)), int(m.group(2)))
            for m in re.finditer(r'<rect x="(\d+)" y="52" width="(\d+)" height="10" fill=', svg)
        ]
        self.assertGreaterEqual(len(rects), 2)
        for x_pos, seg_w in rects:
            self.assertGreater(seg_w, 0)
            self.assertLessEqual(x_pos + seg_w, 400)

    def test_main_writes_utf8_svgs_including_em_dash_fallback(self) -> None:
        def fake_gh_json(args: list[str]):
            path = args[0]
            if path.startswith("users/") and "/events/" not in path:
                return {"followers": 12, "created_at": ""}
            if path.startswith("search/issues?q=author:") and "type:pr" in path:
                return {"total_count": 7}
            if path.startswith("search/issues?q=author:") and "type:issue" in path:
                return {"total_count": 3}
            if path.startswith("repos/") and path.endswith("/languages"):
                return {"Python": 1200, "Shell": 300}
            if path.startswith("users/") and "/events/public" in path:
                return [{"type": "PushEvent"}, {"type": "PullRequestEvent"}]
            raise AssertionError(f"Unexpected gh_json call: {args}")

        def fake_gh_paginate(path: str, jq=None):
            return [
                {"name": "demo", "private": False, "fork": False, "stargazers_count": 4, "forks_count": 1},
                {"name": "secret", "private": True, "fork": False, "stargazers_count": 99, "forks_count": 9},
            ]

        with tempfile.TemporaryDirectory() as tmp:
            with (
                mock.patch.object(stats, "gh_json", side_effect=fake_gh_json),
                mock.patch.object(stats, "gh_json_paginate", side_effect=fake_gh_paginate),
                mock.patch.object(sys, "argv", ["generate-stats-svgs.py", tmp]),
            ):
                rc = stats.main()

            self.assertEqual(rc, 0)
            out_dir = Path(tmp)
            for name in ("github-stats.svg", "github-top-langs.svg", "github-streak.svg"):
                content = (out_dir / name).read_text(encoding="utf-8")
                ET.fromstring(content)
            streak = (out_dir / "github-streak.svg").read_text(encoding="utf-8")
            self.assertIn("—", streak)
            stats_text = (out_dir / "github-stats.svg").read_text(encoding="utf-8")
            self.assertIn(">1<", stats_text)
            self.assertIn(">4<", stats_text)


if __name__ == "__main__":
    unittest.main()
