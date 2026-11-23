# KOL Pulse plugin for Claude

What did oncologists say about a clinical trial at a specific conference? This plugin connects Claude (Claude Code and
Claude Desktop) to [KOL Pulse](https://kolpulse.com) Discovery, which returns physicians' whole quotes with x.com source
links, Open Payments context, and an explicit statement of coverage. Not medical advice.

## What's included

| Component | What it does |
| --- | --- |
| MCP server `kolpulse-discovery` | Remote HTTP MCP server, read-only. |
| `suggest_conferences` | Lists conference corpus tags, optionally for a disease (lung, myeloma, GU…). |
| `set_corpus` | Validates one conference tag. Stores nothing between calls. |
| `oe_check` | For one trial at one conference: whole physician quotes with source links, Open Payments states, and coverage. |
| `trial_posts` | A trial's curated posts, newest first, verbatim, optionally for one conference. Paginated. |
| `trial_kols` | Which KOLs posted most about a trial, with category, institution, top post and Open Payments state. |
| `kol_profile` | One KOL's category, institution, Open Payments state, and curated posts by conference and tag. |
| `kol_posts` | One KOL's curated posts, verbatim, optionally for one trial or conference tag. Paginated. |
| `digest_delta` | **Temporarily unavailable.** Returns `status: "unavailable"` and reads nothing. Use `oe_check` instead. |
| Skill `kolpulse-discovery` | Tells Claude how to answer: one conference at a time, verbatim quotes with sources, Open Payments states shown as returned (a missing record is never "$0"), coverage stated plainly, no summaries of results. |

## Requirements

- Claude Code (or Claude Desktop with plugin support).
- A KOL Pulse Discovery key for the Claude plugin, issued by KOL Pulse. The four trial and KOL tools (`trial_posts`,
  `trial_kols`, `kol_profile`, `kol_posts`) appear only with a Claude plugin key; other Discovery keys see the first four
  tools. Never share a key or paste it into chat, a config file or an issue.

## Install

```bash
claude plugin marketplace add Uptempo/kolpulse-claude-plugin
claude plugin install kolpulse@kolpulse
```

Claude Code asks for the **KOL Pulse Discovery key** when the plugin is enabled. The option is marked sensitive, so the
key is kept in Claude Code's secure credential store, not in `settings.json` or this repository. To change it later, open `/plugin`, pick
KOL Pulse, and edit its options.

Until a key is set, the `kolpulse-discovery` MCP server shows as failing in `/mcp`.

## Without a key

The plugin installs without a key, but the MCP server returns no data until one is set. Claude then says a key is
needed and points to the free public KOL Pulse pages instead (https://kolpulse.com/trials,
https://kolpulse.com/kol-pulse-conferences, https://kolpulse.com/kols). It never answers from memory.

The plugin ships an index of every public KOL Pulse page (`skills/kolpulse-discovery/public-index.md`), so without a
key Claude links the exact trial, conference or KOL page and can read it (page reading is limited to kolpulse.com).
Maintainers rebuild it with `python3 scripts/build_public_index.py` (`--check` reports whether it is stale), then
bump the version.

## Updates

Claude Code does not auto-update plugins from third-party marketplaces unless you turn it on:

- **Turn on auto-update (recommended):** run `/plugin`, open **Marketplaces**, select **kolpulse**, and enable
  auto-update. Claude Code then checks after your first message in a session and applies updates with
  `/reload-plugins` or on the next start.
- **Or update by hand:**

  ```bash
  claude plugin marketplace update kolpulse
  claude plugin update kolpulse@kolpulse
  ```

Each release bumps the version in `.claude-plugin/plugin.json`; see [CHANGELOG.md](CHANGELOG.md).

## Network endpoint and credentials

The plugin's MCP server calls one endpoint, the KOL Pulse Discovery API:

- `https://rujebmedz7.execute-api.us-east-1.amazonaws.com/prod/mcp`, authenticated with the `x-api-key` header, whose
  value comes from the plugin option `discovery_key` (`${user_config.discovery_key}` in `.mcp.json`).

The plugin calls no other network endpoint, runs no local code, and needs no other credential.

## Example prompts

- "Which KOL Pulse conferences cover lung cancer?"
- "What did oncologists say about OptiTROP-Lung06 at ESMO26? Include source links and Open Payments context."
- "Which physicians posted most about KEYNOTE-905?"
- "Show me @StephenVLiu's KOL Pulse profile and his ESMO26 posts."
- "Compare what KOLs said about DeLLphi-305 at WCLC26 and at ESMO26." (two separate checks, never merged)

## Data and limits

- Public posts curated by KOL Pulse. Quotes are verbatim; follow the source link to read the original post.
- Open Payments figures come from CMS (2025 General payments). A missing or failed lookup is shown as such, never as $0.
- When a trial has more matching posts than are examined, results say they come from a sample.
- Slide OCR is machine-read text for discovery only; verify against the source post.
- Usage is rate-limited per key.

## Tests

```bash
./tests/run_tests.sh            # offline: manifests, skill, secrets scan, claude plugin validate, MCP contract (mocked)
KOLPULSE_LIVE=1 ./tests/run_tests.sh   # also calls the live server; needs KOLPULSE_DISCOVERY_KEY in the environment
```

## License

MIT. See [LICENSE](LICENSE).
