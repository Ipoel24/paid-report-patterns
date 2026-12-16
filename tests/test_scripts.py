import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(*args):
    return subprocess.run(
        [sys.executable, *args],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )


class ScriptTests(unittest.TestCase):
    def test_preflight(self):
        result = run("scripts/preflight.py", "--json")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data["classes"], 18)
        self.assertGreaterEqual(data["cards"], 80)
        self.assertEqual(data["missing"], [])

    def test_card_lookup_ssrf_metadata(self):
        result = run("scripts/card_lookup.py", "ssrf", "metadata", "callback", "--json")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data["results"][0]["class"], "ssrf")
        self.assertIn("Kartu 1", data["results"][0]["title"])

    def test_scope_gate_and_ledger(self):
        with tempfile.TemporaryDirectory() as folder:
            scope = Path(folder) / "scope.txt"
            scope.write_text("*.example.com\n", encoding="utf-8")
            result = run(
                "scripts/scope_gate.py", "--program", "Contoh",
                "--target", "https://api.example.com", "--scope-file", str(scope),
                "--fee", "0", "--payout-max", "1000",
                "--fee-source", "https://example.com/program", "--kyc", "free",
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            ledger = Path(folder) / "ledger.jsonl"
            result = run(
                "scripts/ledger.py", "--file", str(ledger), "--program", "Contoh",
                "--asset", "api.example.com", "--surface", "fetch", "--actor", "unauth",
                "--pay-signal", "metadata", "--card", "ssrf-1", "--baseline", "publik",
                "--tool", "curl", "--rate", "1-per-detik",
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            row = json.loads(ledger.read_text(encoding="utf-8"))
            self.assertTrue(row["evidence_id"].startswith("EV-"))

    def test_scaffold_is_held_until_filled(self):
        with tempfile.TemporaryDirectory() as folder:
            draft = Path(folder) / "draft.md"
            result = run(
                "scripts/report_scaffold.py", "--class", "ssrf", "--card", "1",
                "--program", "Contoh", "--asset", "api.example.com", "--out", str(draft),
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            result = run("scripts/draft_gate.py", str(draft))
            self.assertEqual(result.returncode, 1)
            self.assertIn("HOLD", result.stdout)


if __name__ == "__main__":
    unittest.main()


class NegativeTests(unittest.TestCase):
    def test_scope_rejects_apex_path_glob_port_and_fake_fee(self):
        cases = [
            ("*.example.com\n", "https://example.com", "https://example.com/program"),
            ("example.org/admin\n", "https://example.org/secret", "https://example.com/program"),
            ("*example.net\n", "https://evilexample.net", "https://example.com/program"),
            ("api.example.com\n", "https://api.example.com:8443", "https://example.com/program"),
            ("api.example.com\n", "https://api.example.com", "x"),
        ]
        for scope_text, target, fee_source in cases:
            with tempfile.TemporaryDirectory() as folder:
                scope = Path(folder) / "scope.txt"
                scope.write_text(scope_text, encoding="utf-8")
                result = run(
                    "scripts/scope_gate.py", "--program", "Contoh", "--target", target,
                    "--scope-file", str(scope), "--fee", "0", "--payout-max", "1000",
                    "--fee-source", fee_source, "--kyc", "free",
                )
                self.assertEqual(result.returncode, 1, scope_text + target + result.stdout)

    def test_state_chain_and_novelty_gate(self):
        with tempfile.TemporaryDirectory() as folder:
            scope = Path(folder) / "scope.txt"
            scope.write_text("api.example.com\n", encoding="utf-8")
            state = Path(folder) / "hunt.json"
            result = run(
                "scripts/scope_gate.py", "--program", "Contoh",
                "--target", "https://api.example.com", "--scope-file", str(scope),
                "--fee", "0", "--payout-max", "1000",
                "--fee-source", "https://example.com/program", "--kyc", "free", "--state", str(state),
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            novelty = Path(folder) / "novelty.md"
            result = run(
                "scripts/novelty.py", "--program", "Contoh", "--mechanism", "fetch metadata",
                "--asset", "api.example.com", "--out", str(novelty),
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            result = run("scripts/novelty_gate.py", str(novelty))
            self.assertEqual(result.returncode, 1)
            result = run(
                "scripts/novelty.py", "--program", "Contoh", "--mechanism", "fetch metadata",
                "--asset", "api.example.com", "--out", str(novelty),
            )
            self.assertEqual(result.returncode, 1)

    def test_draft_gate_rejects_filler_and_synthetic(self):
        with tempfile.TemporaryDirectory() as folder:
            draft = Path(folder) / "draft.md"
            draft.write_text(
                "# Judul\n\n## Paket triase 30 detik\n\nx x x synthetic mock saja\n\n"
                "## Versi dan provenance\n\nLatest stable resmi x\n",
                encoding="utf-8",
            )
            result = run("scripts/draft_gate.py", str(draft))
            self.assertEqual(result.returncode, 1)
            self.assertIn("HOLD", result.stdout)


class RouterFeedbackTests(unittest.TestCase):
    def test_router_ssrf(self):
        result = run("scripts/router.py", "link", "preview", "webhook", "metadata", "--json")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data["routes"][0]["class"], "ssrf")

    def test_feedback_false_kill_fails(self):
        with tempfile.TemporaryDirectory() as folder:
            file_path = Path(folder) / "feedback.jsonl"
            result = run(
                "scripts/feedback.py", "add", "--file", str(file_path),
                "--program", "Contoh", "--class", "ssrf", "--card", "kartu-1",
                "--outcome", "paid", "--payout", "500", "--gate-verdict", "drop",
                "--reason", "gerbang terlalu keras",
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            result = run("scripts/feedback.py", "check", "--file", str(file_path))
            self.assertEqual(result.returncode, 1)
            self.assertIn("GERBANG SALAH", result.stdout)


class HermesRegressionTests(unittest.TestCase):
    def test_scope_mixed_entries_and_free_text_target(self):
        with tempfile.TemporaryDirectory() as folder:
            scope = Path(folder) / "scope.txt"
            scope.write_text(
                '"mattermost public bug bounty engagement",\nmattermost.example.com\n',
                encoding="utf-8",
            )
            result = run(
                "scripts/scope_gate.py", "--program", "Mattermost",
                "--target", "mattermost.example.com:11.7.0 (local lab)",
                "--scope-file", str(scope), "--fee", "0", "--payout-max", "1000",
                "--fee-source", "https://example.com/program", "--kyc", "free",
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("PASS", result.stdout)

    def test_router_mattermost_surfaces(self):
        for surface, expected in [
            (("plugin", "endpoint"), "access-control"),
            (("webrtc", "token"), "auth-bypass"),
            (("websocket",), "access-control"),
            (("api", "endpoint"), "access-control"),
            (("auth",), "auth-bypass"),
            (("session",), "auth-bypass"),
            (("token",), "crypto-token"),
        ]:
            result = run("scripts/router.py", *surface, "--json")
            self.assertEqual(result.returncode, 0, str(surface) + result.stdout + result.stderr)
            data = json.loads(result.stdout)
            self.assertEqual(data["routes"][0]["class"], expected, surface)


class LocalhostPortTests(unittest.TestCase):
    def test_scope_localhost_with_port_pattern(self):
        with tempfile.TemporaryDirectory() as folder:
            scope = Path(folder) / "scope.txt"
            scope.write_text("localhost:8068\n", encoding="utf-8")
            result = run(
                "scripts/scope_gate.py", "--program", "Mattermost",
                "--target", "localhost:8068",
                "--scope-file", str(scope), "--fee", "0", "--payout-max", "1000",
                "--fee-source", "https://example.com/program", "--kyc", "free",
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("PASS", result.stdout)
