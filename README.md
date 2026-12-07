# KOL Pulse plugin for Claude

What did oncologists say about a clinical trial at a specific conference? This plugin connects Claude Code to
[KOL Pulse](https://kolpulse.com), which returns physicians' whole quotes with x.com source links, the trial's
regulatory status and KOL Pulse page, Open Payments context, and an explicit statement of coverage. Not medical advice.

## What's included

| Component | What it does |
| --- | --- |
| MCP server `kolpulse-discovery` | Remote HTTP MCP server at `https://mcp.kolpulse.com/mcp`, read-only, with KOL Pulse sign-in. |
| `kolpulse_guide` | Returns the KOL Pulse playbook for the request (trial briefing, conference catch-up, trial KOL map, KOL brief) plus the answer rules. Claude calls it first. |
| `suggest_conferences` | Lists conference corpus tags, optionally for a disease (lung, myeloma, GU…). |
| `set_corpus` | Validates one conference tag. Stores nothing between calls. |
| `oe_check` | For one trial at one conference: whole physician quotes with source links, Open Payments states, coverage, and the trial's KOL Pulse page with its regulatory status. |
| `trial_posts` | A trial's curated posts, newest first, verbatim, optionally for one conference. Paginated. |
| `trial_kols` | Which KOLs posted most about a trial, with category, institution, top post and Open Payments state. Full accounts. |
| `kol_profile` | One KOL's category, institution, Open Payments state, and curated posts by conference and tag. Full accounts. |
| `kol_posts` | One KOL's curated posts, verbatim, optionally for one trial or conference tag. Paginated. Full accounts. |
| `list_segments` | The controlled disease segments (a tumor plus a biomarker or setting, such as `egfrnsclc` or `mibc`) across lung, breast, myeloma, GU and GI, with definitions and mapped-trial counts. Full accounts. |
| `segment_overview` | What physicians posted about one segment: landscape talks and posts on the segment's trials, grouped by meeting and trial, physicians first. Paginated. Full accounts. |
| `digest_delta` | What's new at one conference in a window of up to 7 days: trials ranked by new physician voices, posts quoted whole with links, Open Payments states and a coverage block. Paginated. Full accounts. |
| Skill `kolpulse-discovery` | Tells Claude to load the KOL Pulse playbook first, plus plugin rules: one conference at a time, Open Payments states shown as returned (a missing record is never "$0"), coverage, registry links from the bundled index, and a "commentary, not evidence" line. |
| Task skills (0.4.0) | `kolpulse-oe-check`, `kolpulse-trial-sentiment`, `kolpulse-class-sentiment`, `kolpulse-conference-digest`, `kolpulse-fda-approvals`, `kolpulse-landscape`, `kolpulse-msl-prep`, `kolpulse-data-post`. |
| Congress and KOL deliverables (0.5.0) | `kolpulse-congress-debrief` (reaction report on several trials at one meeting), `kolpulse-competitor-brief` (your trial vs competitors, no verdict), `kolpulse-share-of-voice` (trials, physicians and institutions ranked by curated posts, with a method note), `kolpulse-dol-map` (physicians leading an area), `kolpulse-kol-compare` (two to four KOLs side by side), `kolpulse-congress-alert` ("what's new since" for one conference).
| Segment updates (0.6.0) | `kolpulse-segment-update`: what's new in one disease segment, such as EGFR-mutant NSCLC or HER2-low breast cancer, grouped by meeting with every figure labelled by the meeting it came from. Shared rules, drug classes and the sentiment rubric format live in `skills/kolpulse-discovery/`. |

## Requirements

- Claude Code.
- A free KOL Pulse account. You create it the first time you sign in, with Google or with an email and password. No
  API key.

## Install and sign in

```bash
claude plugin marketplace add Uptempo/kolpulse-claude-plugin
claude plugin install kolpulse@kolpulse
```

Then start Claude Code, run `/mcp`, choose **kolpulse-discovery** and **Authenticate**. Your browser opens the KOL Pulse
sign-in page at `login.kolpulse.com`; sign in with Google or email and you're returned to Claude Code. Until you sign
in, `/mcp` shows the server as needing authentication.

### Account tiers

| Tier | Tools |
| --- | --- |
| Free (default) | `kolpulse_guide`, `suggest_conferences`, `set_corpus`, `oe_check`, `trial_posts` |
| Full (physicians in early access, pro, testers) | All of the above plus `trial_kols`, `kol_profile`, `kol_posts`, `digest_delta`, `list_segments`, `segment_overview` |

Each account has a daily tool-call limit that resets at 00:00 UTC.

### No sign-in

For a quick look without an account, a separate no-sign-in server offers the guide, `suggest_conferences`,
`set_corpus` and `oe_check`, under a shared daily limit:

```bash
claude mcp add --transport http kolpulse-public https://mcp.kolpulse.com/public/mcp
```

## Without signing in

Until you sign in, Claude says a free sign-in is needed and points to the free public KOL Pulse pages instead
(https://kolpulse.com/trials, https://kolpulse.com/kol-pulse-conferences, https://kolpulse.com/kols). It never
answers from memory.

The plugin ships an index of every public KOL Pulse page (`skills/kolpulse-discovery/public-index.md`), so Claude links
the exact trial, conference or KOL page and can read it (page reading is limited to kolpulse.com). Maintainers rebuild
it with `python3 scripts/build_public_index.py` (`--check` reports whether it is stale), then bump the version.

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

**Upgrading from 0.2.x:** the plugin no longer uses a Discovery key. After updating, run `/mcp`, choose
**kolpulse-discovery** and **Authenticate**.

## Network endpoints and credentials

- MCP server: `https://mcp.kolpulse.com/mcp`.
- Sign-in: OAuth 2.1 with PKCE through `https://auth.kolpulse.com`; the sign-in pages are at `https://login.kolpulse.com`.
  Claude Code handles the sign-in and stores the tokens; the plugin contains no credential.

The plugin calls no other network endpoint and runs no local code.

## Example prompts

- "Which KOL Pulse conferences cover lung cancer?"
- "What did oncologists say about OptiTROP-Lung06 at ESMO26? Include source links and Open Payments context."
- "Is EVERA FDA approved, and what are KOLs saying about it?"
- "Which physicians posted most about KEYNOTE-905?" (full account)
- "Show me @StephenVLiu's KOL Pulse profile and his ESMO26 posts." (full account)
- "Compare what KOLs said about DeLLphi-305 at WCLC26 and at ESMO26." (two separate checks, never merged)

## Data and limits

- Public posts curated by KOL Pulse. Quotes are verbatim; follow the source link to read the original post.
- Efficacy and safety numbers come from FDA data or the regulatory status published on the KOL Pulse trial page, never
  from posts.
- Open Payments figures come from CMS (2025 General payments). A missing or failed lookup is shown as such, never as $0.
- When a trial has more matching posts than are examined, results say they come from a sample.

## Tests

```bash
./tests/run_tests.sh                  # offline: manifests, skill, secrets scan, claude plugin validate, MCP contract (mocked)
KOLPULSE_LIVE=1 ./tests/run_tests.sh  # also calls the live servers (sign-in challenge and the no-sign-in endpoint)
```

## License

MIT. See [LICENSE](LICENSE).
