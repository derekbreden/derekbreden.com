"""Unit tests for arrivals/build.py active confirmation, bundling, and pruning."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build as ab


def _init_repo(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "-C", str(path), "init", "-q"], check=True)
    subprocess.run(["git", "-C", str(path), "config", "user.email", "test@example.com"], check=True)
    subprocess.run(["git", "-C", str(path), "config", "user.name", "Test"], check=True)
    subprocess.run(
        ["git", "-C", str(path), "remote", "add", "origin", f"git@github.com:derekbreden/{path.name}.git"],
        check=True,
    )


def _commit_all(path: Path, msg: str = "init") -> None:
    subprocess.run(["git", "-C", str(path), "add", "-A"], check=True)
    subprocess.run(["git", "-C", str(path), "commit", "-q", "-m", msg], check=True)


class ArrivalsBuildTests(unittest.TestCase):
    def test_confirms_bundles_redirects_and_prunes(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            dev = Path(td) / "Developer"
            site_out = Path(td) / "site" / "arrivals"

            repo = dev / "demo-app"
            _init_repo(repo)
            (repo / "arrival").mkdir(parents=True)
            (repo / "arrival" / "search.html").write_text(
                '<!doctype html><a href="landing.html">Go</a><img src="pic.png">', encoding="utf-8"
            )
            (repo / "arrival" / "landing.html").write_text("<!doctype html><h1>Hi</h1>", encoding="utf-8")
            (repo / "arrival" / "pic.png").write_bytes(b"\x89PNG\r\n\x1a\n")
            (repo / ".agents").mkdir(parents=True)
            (repo / ".agents" / "arrivals.json").write_text(
                json.dumps(
                    {
                        "arrivals": [
                            {
                                "slug": "demo-search",
                                "title": "Demo — Search → Landing",
                                "channel": "google-search",
                                "trigger": "demo query",
                                "device": "phone",
                                "root": "arrival",
                                "entry": "search.html",
                                "summary": "Test arrival.",
                                "steps": ["Search", "Landing"],
                                "public_safe": True,
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            _commit_all(repo)

            # Create a stale retired folder in site_out that should be pruned
            (site_out / "retired-old-arrival").mkdir(parents=True)
            (site_out / "retired-old-arrival" / "index.html").write_text("stale", encoding="utf-8")

            ok, catalog = ab.build_arrivals(site_arrivals_dir=site_out, dev_root=dev)
            self.assertTrue(ok)
            self.assertEqual(catalog["count"], 1)
            self.assertTrue((site_out / "index.html").is_file())
            self.assertTrue((site_out / "arrivals.json").is_file())
            self.assertTrue((site_out / "demo-search" / "search.html").is_file())
            # Redirect index.html written because entry != index.html
            self.assertIn("search.html", (site_out / "demo-search" / "index.html").read_text(encoding="utf-8"))
            # Retired folder pruned
            self.assertFalse((site_out / "retired-old-arrival").exists())

            # --check passes when in sync
            in_sync, _ = ab.build_arrivals(site_arrivals_dir=site_out, dev_root=dev, check_only=True)
            self.assertTrue(in_sync)

    def test_rejects_untracked_or_missing_asset_or_spoiler(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            dev = Path(td) / "Developer"
            site_out = Path(td) / "site" / "arrivals"
            repo = dev / "broken-app"
            _init_repo(repo)
            (repo / "arrival").mkdir(parents=True)
            (repo / "arrival" / "index.html").write_text('<img src="missing.png">', encoding="utf-8")
            (repo / ".agents").mkdir(parents=True)
            (repo / ".agents" / "arrivals.json").write_text(
                json.dumps(
                    {
                        "arrivals": [
                            {
                                "slug": "broken",
                                "title": "Broken",
                                "channel": "app-store",
                                "trigger": "broken",
                                "root": "arrival",
                                "entry": "index.html",
                                "public_safe": True,
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            _commit_all(repo)
            with self.assertRaises(ValueError) as ctx:
                ab.build_arrivals(site_arrivals_dir=site_out, dev_root=dev)
            self.assertIn("missing local ref", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
