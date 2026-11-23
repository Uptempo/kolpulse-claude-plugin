"""KOL Pulse Claude plugin tests.

Offline by default. Set KOLPULSE_LIVE=1 and KOLPULSE_DISCOVERY_KEY (environment only, never a file) to also call
the live Discovery server. The key is never printed.

Run: python3 -m unittest discover -s tests -v   (or ./tests/run_tests.sh)
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import threading
import unittest
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
MARKET = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
MCP = json.loads((ROOT / ".mcp.json").read_text())
FIXTURE = json.loads((ROOT / "tests/fixture_tools_list.json").read_text())
SKILL_TEXT = (ROOT / "skills/kolpulse-discovery/SKILL.md").read_text()
SERVER = "kolpulse-discovery"
URL = "https://rujebmedz7.execute-api.us-east-1.amazonaws.com/prod/mcp"
TOOL_PREFIX = f"mcp__plugin_{PLUGIN['name']}_{SERVER}__"


def frontmatter(text: str) -> tuple[dict, str]:
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    assert m, "SKILL.md has no frontmatter"
    meta: dict = {}
    key = None
    for line in m.group(1).splitlines():
        if line.startswith("  - ") and key:
            meta.setdefault(key, []).append(line[4:].strip())
        elif ":" in line:
            key, _, val = line.partition(":")
            key = key.strip()
            if val.strip():
                meta[key] = val.strip()
    return meta, m.group(2)


def rpc(url: str, key: str, method: str, params: dict | None = None, rid: int = 1) -> dict:
    body = json.dumps({"jsonrpc": "2.0", "id": rid, "method": method, "params": params or {}}).encode()
    req = urllib.request.Request(url, data=body, method="POST", headers={
        "content-type": "application/json", "accept": "application/json, text/event-stream", "x-api-key": key})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


class Manifest(unittest.TestCase):
    def test_plugin_identity(self):
        self.assertEqual(PLUGIN["name"], "kolpulse")
        self.assertRegex(PLUGIN["version"], r"^\d+\.\d+\.\d+$")
        self.assertEqual(PLUGIN["license"], "MIT")
        self.assertTrue((ROOT / "LICENSE").read_text().startswith("MIT License"))

    def test_keywords_brand_scoped(self):
        self.assertTrue(PLUGIN["keywords"])
        for k in PLUGIN["keywords"]:
            self.assertIn("kol", k.lower(), k)

    def test_key_is_sensitive_user_config(self):
        opt = PLUGIN["userConfig"]["discovery_key"]
        self.assertEqual(opt["type"], "string")
        self.assertIs(opt["sensitive"], True)
        self.assertIs(opt["required"], True)
        for f in ("title", "description"):
            self.assertTrue(opt[f])
        self.assertNotIn("default", opt)

    def test_marketplace_points_at_this_plugin(self):
        self.assertEqual(MARKET["owner"]["name"], "Uptempo")
        [entry] = MARKET["plugins"]
        self.assertEqual(entry["name"], PLUGIN["name"])
        self.assertEqual(entry["source"], "./")


def _ver(v: str) -> tuple:
    return tuple(int(x) for x in v.lstrip("v").split("."))


# Files that do not change what an installed plugin does. Everything else ships to users and needs a version bump.
NON_SHIPPED = ("tests/", "CHANGELOG.md", "README.md", ".gitignore")


@unittest.skipUnless(shutil.which("git") and (ROOT / ".git").exists(), "not a git checkout")
class Versioning(unittest.TestCase):
    """Claude Code only updates installed copies when plugin.json's version changes (code.claude.com/docs/en/plugins/
    loading#versions-and-updates). These checks make a forgotten bump fail the tests instead of silently stranding
    users on an old copy."""

    def git(self, *args):
        return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, check=True).stdout

    def test_version_only_in_plugin_json(self):
        # Docs: set it in plugin.json OR the marketplace entry, never both (plugin.json silently wins).
        for entry in MARKET["plugins"]:
            self.assertNotIn("version", entry)

    def test_changelog_has_current_version(self):
        text = (ROOT / "CHANGELOG.md").read_text()
        self.assertRegex(text, rf"(?m)^## \[{re.escape(PLUGIN['version'])}\]", "add a CHANGELOG.md entry for this version")

    def test_shipped_changes_need_a_version_bump(self):
        tags = [t for t in self.git("tag", "-l", "v*").split() if re.fullmatch(r"v\d+\.\d+\.\d+", t)]
        if not tags:
            self.skipTest("no release tags yet")
        latest = max(tags, key=_ver)
        current = PLUGIN["version"]
        self.assertGreaterEqual(_ver(current), _ver(latest), f"plugin.json {current} is older than tag {latest}")
        if _ver(current) > _ver(latest):
            return  # next release in progress; CHANGELOG entry is checked separately
        changed = set(self.git("diff", "--name-only", latest).split())
        changed |= set(self.git("ls-files", "--others", "--exclude-standard").split())
        shipped = sorted(f for f in changed if not f.startswith(NON_SHIPPED))
        self.assertEqual(shipped, [], f"these files changed since {latest} but plugin.json is still {current}: "
                                      f"bump version in .claude-plugin/plugin.json and add a CHANGELOG.md entry")


class McpConfig(unittest.TestCase):
    def test_single_remote_server(self):
        self.assertEqual(list(MCP["mcpServers"]), [SERVER])
        s = MCP["mcpServers"][SERVER]
        self.assertEqual(s["type"], "http")
        self.assertEqual(s["url"], URL)
        self.assertNotIn("command", s)  # no local code runs

    def test_key_only_via_user_config(self):
        self.assertEqual(MCP["mcpServers"][SERVER]["headers"], {"x-api-key": "${user_config.discovery_key}"})
        self.assertNotIn("Authorization", json.dumps(MCP))


class Skill(unittest.TestCase):
    def test_frontmatter(self):
        meta, _ = frontmatter(SKILL_TEXT)
        self.assertEqual(meta["name"], "kolpulse-discovery")
        self.assertIn("KOL Pulse", meta["description"])
        self.assertLess(len(meta["description"]), 1024)

    def test_allowed_tools_match_server(self):
        meta, _ = frontmatter(SKILL_TEXT)
        served = {TOOL_PREFIX + t["name"] for t in FIXTURE["tools"]}
        allowed = set(meta["allowed-tools"])
        self.assertEqual({a for a in allowed if a.startswith("mcp__")}, served)
        # Only non-MCP tools allowed: reading the bundled index, and fetching kolpulse.com pages (no other domains).
        self.assertEqual(allowed - served, {"Read", "WebFetch(domain:kolpulse.com)"})

    def test_guardrails_present(self):
        _, body = frontmatter(SKILL_TEXT)
        for phrase in ("One conference at a time", "verbatim and in full", "never shorten a quote",
                       "This is **not** $0", "temporarily unavailable", "discovery only",
                       "No summaries of results", "Never ask the user to paste a key",
                       "never present as physician opinion", "curated posts only",
                       "## Without a key", "Never build a page address yourself"):
            self.assertIn(phrase, body, phrase)


class NoKeyLinks(unittest.TestCase):
    """The no-key fallback may only cite these public pages; each must be live (checked when online)."""
    PAGES = ["https://kolpulse.com/trials", "https://kolpulse.com/kol-pulse-conferences", "https://kolpulse.com/kols"]

    def test_index_is_well_formed(self):
        idx = (ROOT / "skills/kolpulse-discovery/public-index.md").read_text()
        urls = re.findall(r"https?://[^\s|)]+", idx)
        self.assertTrue(all(u.startswith("https://kolpulse.com/") for u in urls), "index may only link kolpulse.com")
        trials = re.findall(r"https://kolpulse\.com/kol-pulse-trial-profile-[a-z0-9-]+", idx)
        self.assertGreaterEqual(len(set(trials)), 200, "trial section looks truncated; rebuild the index")
        self.assertIn("NCT03924895", idx)   # KEYNOTE-905 / EV-303 sanity row
        self.assertIn("## Trials featured on each conference page", idx)
        self.assertRegex(idx, r"(?m)^\| asco26 \| .* \| \d+ \| ")   # ASCO 2026 row present
        # Every NCT the skill may cite comes from this file, so each must be well formed.
        for cell in re.findall(r"\| (NCT\S+) \|", idx):   # data cells only (the header is just "NCT")
            self.assertRegex(cell, r"^NCT\d{8}$")
        self.assertIn("Generated by `scripts/build_public_index.py`", idx)

    @unittest.skipUnless(os.environ.get("KOLPULSE_LIVE") == "1", "set KOLPULSE_LIVE=1 to check pages are live")
    def test_index_sample_live(self):
        import random
        idx = (ROOT / "skills/kolpulse-discovery/public-index.md").read_text()
        urls = sorted(set(re.findall(r"https://kolpulse\.com/[a-z0-9-]+", idx)))
        for u in random.Random(len(urls)).sample(urls, 5):   # small, deterministic sample (HubSpot rate-limits bursts)
            with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "kolpulse-plugin-test"}), timeout=30) as r:
                self.assertEqual(r.status, 200, u)

    def test_only_known_pages_in_skill(self):
        urls = set(re.findall(r"https://kolpulse\.com/[a-z0-9/-]*", SKILL_TEXT))
        self.assertEqual(urls - set(self.PAGES), set())
        self.assertEqual(set(self.PAGES) - urls, set())

    @unittest.skipUnless(os.environ.get("KOLPULSE_LIVE") == "1", "set KOLPULSE_LIVE=1 to check pages are live")
    def test_pages_live(self):
        for u in self.PAGES:
            with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "kolpulse-plugin-test"}), timeout=30) as r:
                self.assertEqual(r.status, 200, u)


class Secrets(unittest.TestCase):
    PATTERNS = [
        (r"AKIA[0-9A-Z]{16}", "AWS access key"),
        (r"pat-na1-[0-9a-f-]{20,}", "HubSpot token"),
        (r"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.", "JWT"),
        (r"(?<![A-Za-z0-9])[A-Za-z0-9]{40}(?![A-Za-z0-9])", "40-char API-key-shaped string"),
        (r"bri" r"an@|uptempo" r"group\.com", "personal email"),
    ]

    def test_no_secrets_in_any_file(self):
        hits = []
        for p in ROOT.rglob("*"):
            if p.is_dir() or ".git" in p.parts:
                continue
            text = p.read_text(errors="ignore")
            for pat, what in self.PATTERNS:
                if re.search(pat, text):
                    hits.append(f"{p.relative_to(ROOT)}: {what}")
        self.assertEqual(hits, [])

    def test_fixture_key_absent(self):
        key = os.environ.get("KOLPULSE_DISCOVERY_KEY")
        if not key:
            self.skipTest("no key in environment")
        for p in ROOT.rglob("*"):
            if p.is_file() and ".git" not in p.parts:
                self.assertNotIn(key, p.read_text(errors="ignore"), str(p.relative_to(ROOT)))


@unittest.skipUnless(shutil.which("claude"), "claude CLI not installed")
class ClaudeValidate(unittest.TestCase):
    def test_validate_strict(self):
        r = subprocess.run(["claude", "plugin", "validate", str(ROOT), "--strict"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


class _Fake(BaseHTTPRequestHandler):
    """Stands in for Discovery: requires x-api-key, serves the recorded tools/list."""
    KEY = "test-key-not-real"

    def log_message(self, *a):
        pass

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["content-length"])))
        if self.headers.get("x-api-key") != self.KEY:
            self.send_response(403); self.end_headers(); self.wfile.write(b'{"error":"discovery_key_required"}'); return
        m = body["method"]
        res = {"protocolVersion": "2025-11-25", "capabilities": {"tools": {"listChanged": False}},
               "serverInfo": {"name": "kolpulse-discovery", "version": "0.2.0"}} if m == "initialize" else FIXTURE
        out = json.dumps({"jsonrpc": "2.0", "id": body["id"], "result": res}).encode()
        self.send_response(200); self.send_header("content-type", "application/json"); self.end_headers()
        self.wfile.write(out)


class McpContractMock(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = HTTPServer(("127.0.0.1", 0), _Fake)
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
        cls.url = f"http://127.0.0.1:{cls.srv.server_port}/mcp"

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def test_wrong_key_refused(self):
        with self.assertRaises(urllib.error.HTTPError) as e:
            rpc(self.url, "wrong", "tools/list")
        self.assertEqual(e.exception.code, 403)

    def test_tools_schema(self):
        tools = {t["name"]: t for t in rpc(self.url, _Fake.KEY, "tools/list")["result"]["tools"]}
        self.assertEqual(set(tools), {"suggest_conferences", "set_corpus", "oe_check", "digest_delta",
                                      "trial_posts", "trial_kols", "kol_profile", "kol_posts"})
        for n in ("trial_posts", "trial_kols"):
            self.assertEqual(tools[n]["inputSchema"]["required"], ["trial"])
        for n in ("kol_profile", "kol_posts"):
            self.assertEqual(tools[n]["inputSchema"]["required"], ["handle"])
        self.assertEqual(set(tools["oe_check"]["inputSchema"]["required"]), {"trial", "corpus"})
        for t in tools.values():
            self.assertEqual(t["inputSchema"]["type"], "object")
            self.assertNotIn("organizationId", t["inputSchema"].get("properties", {}))


@unittest.skipUnless(os.environ.get("KOLPULSE_LIVE") == "1" and os.environ.get("KOLPULSE_DISCOVERY_KEY"),
                     "live tests need KOLPULSE_LIVE=1 and KOLPULSE_DISCOVERY_KEY")
class Live(unittest.TestCase):
    key = os.environ.get("KOLPULSE_DISCOVERY_KEY", "")

    def call(self, name, args):
        r = rpc(URL, self.key, "tools/call", {"name": name, "arguments": args})
        self.assertNotIn("error", r, r.get("error"))
        return r["result"]["structuredContent"]

    def test_live_tools_match_fixture(self):
        live = rpc(URL, self.key, "tools/list")["result"]["tools"]
        self.assertEqual(live, FIXTURE["tools"], "server tools changed: refresh fixture + skill allowed-tools")

    def test_live_bad_key_refused(self):
        with self.assertRaises(urllib.error.HTTPError) as e:
            rpc(URL, "not-a-real-key-000000", "tools/list")
        self.assertEqual(e.exception.code, 403)

    def test_live_oe_check_shape(self):
        pack = self.call("oe_check", {"trial": "OptiTROP-Lung06", "corpus": "esmo26"})
        self.assertTrue(pack["quotes"])
        for q in pack["quotes"]:
            self.assertRegex(q["sourceTweet"], r"^https://x\.com/")
            self.assertTrue(q["text"].strip())
            self.assertIn(q.get("opStatus"), {"ok", "none_reported_2025", "no_cms_record", "unavailable"})
        self.assertIn("coverage", pack)

    def test_live_trial_kols_and_posts(self):
        k = self.call("trial_kols", {"trial": "KEYNOTE-905"})
        self.assertTrue(k["kols"])
        self.assertIn("coverage", k)
        for row in k["kols"]:
            self.assertIn(row["opStatus"], {"ok", "none_reported_2025", "no_cms_record", "unavailable"})
        p = self.call("trial_posts", {"trial": "OptiTROP-Lung06", "corpus": "esmo26", "limit": 3})
        self.assertEqual(len(p["posts"]), 3)
        for post in p["posts"]:
            self.assertRegex(post["sourceTweet"], r"^https://x\.com/")
            self.assertIn("esmo26", post["tags"])

    def test_live_kol_profile_and_posts(self):
        prof = self.call("kol_profile", {"handle": "StephenVLiu"})
        self.assertTrue(prof["inRegistry"])
        self.assertGreater(prof["curatedPosts"], 0)
        self.assertNotIn("email", json.dumps(prof))
        posts = self.call("kol_posts", {"handle": "StephenVLiu", "tag": "esmo26", "limit": 2})
        self.assertTrue(all("esmo26" in x["tags"] for x in posts["posts"]))

    def test_live_digest_unavailable(self):
        self.assertEqual(self.call("digest_delta", {"corpus": "esmo26"}).get("status"), "unavailable")


if __name__ == "__main__":
    unittest.main()
