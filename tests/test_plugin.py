"""KOL Pulse Claude plugin tests.

Offline by default. Set KOLPULSE_LIVE=1 to also check the live servers: the signed-in server's sign-in challenge and
metadata, and the no-sign-in server's tools (no credentials needed).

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
URL = "https://mcp.kolpulse.com/mcp"
PUBLIC_URL = "https://mcp.kolpulse.com/public/mcp"
PUBLIC_TOOLS = ["kolpulse_guide", "suggest_conferences", "set_corpus", "oe_check"]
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


def rpc(url: str, token: str | None, method: str, params: dict | None = None, rid: int = 1) -> dict:
    body = json.dumps({"jsonrpc": "2.0", "id": rid, "method": method, "params": params or {}}).encode()
    headers = {"content-type": "application/json", "accept": "application/json, text/event-stream"}
    if token:
        headers["authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, data=body, method="POST", headers=headers)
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

    def test_no_key_option(self):
        # 0.3.0: sign-in (OAuth) replaced the Discovery key; the plugin must not ask for or hold any credential.
        self.assertNotIn("userConfig", PLUGIN)
        self.assertIn("Sign in", PLUGIN["description"])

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

    def test_no_credentials_in_config(self):
        # Claude Code runs the OAuth sign-in itself; the config carries no headers, keys or user_config references.
        self.assertNotIn("headers", MCP["mcpServers"][SERVER])
        for bad in ("user_config", "x-api-key", "Authorization", "rujebmedz7"):
            self.assertNotIn(bad, json.dumps(MCP))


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
        for phrase in ("call `kolpulse_guide` once per conversation", "the playbook wins",
                       "One conference at a time", "it is **not** $0", "no CMS record found",
                       "is not the same as nothing happening", "never present as physician opinion", "curated posts only",
                       "only NCT numbers from the index", "not complete trial evidence or clinical guidance",
                       "## Not signed in", "Never ask the user to paste a password, key or token",
                       "Never build a page address yourself"):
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


@unittest.skipUnless(shutil.which("claude"), "claude CLI not installed")
class ClaudeValidate(unittest.TestCase):
    def test_validate_strict(self):
        r = subprocess.run(["claude", "plugin", "validate", str(ROOT), "--strict"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


class _Fake(BaseHTTPRequestHandler):
    """Stands in for the signed-in server: no bearer token -> 401 with the OAuth challenge; else the recorded tools."""
    TOKEN = "test-token-not-real"

    def log_message(self, *a):
        pass

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["content-length"])))
        if self.headers.get("authorization") != f"Bearer {self.TOKEN}":
            self.send_response(401)
            self.send_header("WWW-Authenticate", 'Bearer resource_metadata="https://mcp.kolpulse.com/.well-known/'
                                                 'oauth-protected-resource", scope="kolpulse.read"')
            self.end_headers(); self.wfile.write(b'{"error":"invalid_token"}'); return
        m = body["method"]
        res = {"protocolVersion": "2025-11-25", "capabilities": {"tools": {"listChanged": False}},
               "serverInfo": {"name": "kolpulse-discovery", "version": "0.3.1"}} if m == "initialize" else FIXTURE
        out = json.dumps({"jsonrpc": "2.0", "id": body["id"], "result": res}).encode()
        self.send_response(200); self.send_header("content-type", "application/json"); self.end_headers()
        self.wfile.write(out)


NEW_SKILLS = {
    "kolpulse-oe-check": set(),
    "kolpulse-trial-sentiment": set(),
    "kolpulse-class-sentiment": set(),
    "kolpulse-conference-digest": set(),
    "kolpulse-fda-approvals": {"WebFetch(domain:www.fda.gov)", "WebFetch(domain:fda.gov)"},
    "kolpulse-landscape": {"WebFetch(domain:clinicaltrials.gov)"},
    "kolpulse-msl-prep": set(),
    "kolpulse-data-post": set(),
    "kolpulse-congress-debrief": set(),
    "kolpulse-competitor-brief": set(),
    "kolpulse-share-of-voice": set(),
    "kolpulse-dol-map": set(),
    "kolpulse-kol-compare": set(),
    "kolpulse-congress-alert": set(),
    "kolpulse-segment-update": set(),
}


class TaskSkills(unittest.TestCase):
    """0.4.0 task skills: each reads the shared rules, uses only served tools, and links only indexed pages."""

    def skill(self, name):
        return frontmatter((ROOT / f"skills/{name}/SKILL.md").read_text())

    def test_all_present_and_named(self):
        on_disk = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
        self.assertEqual(on_disk, set(NEW_SKILLS) | {"kolpulse-discovery"})
        for name in NEW_SKILLS:
            meta, _ = self.skill(name)
            self.assertEqual(meta["name"], name)
            self.assertIn("KOL Pulse", meta["description"])
            self.assertLess(len(meta["description"]), 1024)

    def test_tools_are_served_or_approved(self):
        served = {TOOL_PREFIX + t["name"] for t in FIXTURE["tools"]}
        for name, extra in NEW_SKILLS.items():
            meta, _ = self.skill(name)
            allowed = set(meta["allowed-tools"])
            self.assertIn(TOOL_PREFIX + "kolpulse_guide", allowed, name)
            self.assertEqual(allowed - served, {"Read"} | extra, name)

    def test_guardrails(self):
        for name in NEW_SKILLS:
            _, body = self.skill(name)
            self.assertIn("../kolpulse-discovery/skill-rules.md", body, name)
            self.assertIn("kolpulse_guide", body, name)
            self.assertNotRegex(body, r"https://kolpulse\.com/", name)   # pages only via the index files
        rules = (ROOT / "skills/kolpulse-discovery/skill-rules.md").read_text()
        for phrase in ("word for word", "never discuss which is right", "FDA-approved uses and investigational uses separate",
                       "no CMS record found", "One conference per tool call", "not complete trial evidence or clinical guidance",
                       "\"as of\" date"):
            self.assertIn(phrase, rules, phrase)
        rubric = (ROOT / "skills/kolpulse-discovery/sentiment-rubrics.md").read_text()
        self.assertIn("Stored sentiment labels are never used", rubric)
        for name in ("kolpulse-trial-sentiment", "kolpulse-class-sentiment"):
            self.assertIn("sentiment-rubrics.md", self.skill(name)[1], name)
        self.assertIn("Never take figures from other physicians' posts", self.skill("kolpulse-data-post")[1])
        self.assertIn("never rank the drugs", self.skill("kolpulse-class-sentiment")[1])
        # 0.5.0: rankings carry a method note and never become scores or verdicts
        self.assertIn("Not an influence, impact or sentiment score", self.skill("kolpulse-share-of-voice")[1])
        self.assertIn("Not an influence score", self.skill("kolpulse-dol-map")[1])
        self.assertIn("never say one trial beat another", self.skill("kolpulse-congress-debrief")[1])
        self.assertIn("Never write \"won\", \"beat\"", self.skill("kolpulse-competitor-brief")[1])
        self.assertIn("No scores, no ranking of the people", self.skill("kolpulse-kol-compare")[1])

    def test_drug_classes_link_only_indexed_pages(self):
        idx = set(re.findall(r"https://kolpulse\.com/[a-z0-9-]+", (ROOT / "skills/kolpulse-discovery/public-index.md").read_text()))
        cls = (ROOT / "skills/kolpulse-discovery/drug-classes.md").read_text()
        links = set(re.findall(r"https://kolpulse\.com/[a-z0-9-]+", cls))
        self.assertTrue(links)
        self.assertEqual(links - idx, set())
        self.assertIn("## ALK TKI", cls)
        self.assertIn("Generated by `scripts/build_drug_classes.py`", cls)


class McpContractMock(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = HTTPServer(("127.0.0.1", 0), _Fake)
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
        cls.url = f"http://127.0.0.1:{cls.srv.server_port}/mcp"

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def test_unauthenticated_gets_signin_challenge(self):
        with self.assertRaises(urllib.error.HTTPError) as e:
            rpc(self.url, None, "tools/list")
        self.assertEqual(e.exception.code, 401)
        self.assertIn("resource_metadata=", e.exception.headers["WWW-Authenticate"])

    def test_tools_schema(self):
        tools = {t["name"]: t for t in rpc(self.url, _Fake.TOKEN, "tools/list")["result"]["tools"]}
        self.assertEqual(set(tools), {"kolpulse_guide", "suggest_conferences", "set_corpus", "oe_check",
                                      "digest_delta", "trial_posts", "trial_kols", "kol_profile", "kol_posts",
                                      "list_segments", "segment_overview"})
        self.assertEqual(FIXTURE["tools"][0]["name"], "kolpulse_guide")     # listed first
        self.assertEqual(tools["kolpulse_guide"]["inputSchema"]["required"], ["skill"])
        self.assertEqual(set(tools["kolpulse_guide"]["inputSchema"]["properties"]["skill"]["enum"]),
                         {"trial-briefing", "conference-catchup", "trial-kol-map", "kol-brief", "segment-update"})
        for n in ("trial_posts", "trial_kols"):
            self.assertEqual(tools[n]["inputSchema"]["required"], ["trial"])
        for n in ("kol_profile", "kol_posts"):
            self.assertEqual(tools[n]["inputSchema"]["required"], ["handle"])
        self.assertEqual(tools["segment_overview"]["inputSchema"]["required"], ["segment"])
        self.assertEqual(set(tools["oe_check"]["inputSchema"]["required"]), {"trial", "corpus"})
        for t in tools.values():
            self.assertEqual(t["inputSchema"]["type"], "object")
            self.assertNotIn("organizationId", t["inputSchema"].get("properties", {}))


@unittest.skipUnless(os.environ.get("KOLPULSE_LIVE") == "1", "set KOLPULSE_LIVE=1 for live checks")
class Live(unittest.TestCase):
    """No credentials: the signed-in server must challenge, and the no-sign-in server must serve the public tools."""

    def call(self, name, args):
        r = rpc(PUBLIC_URL, None, "tools/call", {"name": name, "arguments": args})
        self.assertNotIn("error", r, r.get("error"))
        return r["result"]

    def test_live_signin_challenge(self):
        with self.assertRaises(urllib.error.HTTPError) as e:
            rpc(URL, None, "tools/list")
        self.assertEqual(e.exception.code, 401)
        self.assertIn("resource_metadata=", e.exception.headers["WWW-Authenticate"])
        with self.assertRaises(urllib.error.HTTPError) as e:
            rpc(URL, "not-a-real-token", "tools/list")
        self.assertEqual(e.exception.code, 401)

    def test_live_protected_resource_metadata(self):
        with urllib.request.urlopen("https://mcp.kolpulse.com/.well-known/oauth-protected-resource", timeout=30) as r:
            prm = json.loads(r.read())
        self.assertEqual(prm["resource"], URL)
        self.assertEqual(prm["authorization_servers"], ["https://auth.kolpulse.com"])

    def test_live_public_tools_match_fixture(self):
        live = rpc(PUBLIC_URL, None, "tools/list")["result"]["tools"]
        self.assertEqual([t["name"] for t in live], PUBLIC_TOOLS)
        fixture = {t["name"]: t for t in FIXTURE["tools"]}
        for t in live[1:]:   # data tools: same schema as the signed-in server (the guide's enum differs by tier)
            self.assertEqual(t, fixture[t["name"]], "server tools changed: refresh the fixture")

    def test_live_guide(self):
        text = self.call("kolpulse_guide", {"skill": "trial-briefing"})["content"][0]["text"]
        self.assertIn("# Trial briefing", text)
        self.assertIn("KOL Pulse answer rules", text)

    def test_live_oe_check_with_page_status(self):
        res = self.call("oe_check", {"trial": "EVERA", "corpus": "esmo26"})
        pack = json.loads(res["content"][0]["text"])
        self.assertTrue(pack["quotes"])
        for q in pack["quotes"]:
            self.assertRegex(q["sourceTweet"], r"^https://x\.com/")
            self.assertIn(q.get("opStatus"), {"ok", "none_reported_2025", "no_cms_record", "unavailable"})
        self.assertIn("coverage", pack)
        notes = [c["text"] for c in res["content"][1:]]
        self.assertTrue(any("kol-pulse-trial-profile-evera" in n and "Regulatory status" in n for n in notes))


if __name__ == "__main__":
    unittest.main()
