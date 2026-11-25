# Changelog

Installed copies of this plugin update only when the `version` in `.claude-plugin/plugin.json` changes. Every release
bumps it, adds an entry here, and gets a matching git tag (`v<version>`). The test suite fails if plugin files change
without a bump.

## [0.3.0] - 2026-11-24

### Changed
- Sign in instead of a key: the MCP server is now `https://mcp.kolpulse.com/mcp` (OAuth through auth.kolpulse.com;
  Google or email sign-in at login.kolpulse.com). The `discovery_key` option is removed. After updating, run `/mcp`,
  choose **kolpulse-discovery** and **Authenticate**.
- Skill: call the server's `kolpulse_guide` playbook first and follow its rules, which take precedence: numbers only
  from FDA data or the trial page's regulatory status, verbatim quotes including links, older posts labelled with their
  conference, sourced statements. The skill keeps only plugin rules (one conference at a time, Open Payments states,
  coverage, registry links from the index, "commentary, not evidence" line).
- `no_cms_record` is worded "no CMS record found" and never implies $0 or a non-US physician.
- "Without a key" fallback is now "Not signed in"; README documents tiers and the no-sign-in server
  (`https://mcp.kolpulse.com/public/mcp`).

### Removed
- Rule against summarizing results or approval status: trial tools now return the KOL Pulse page's regulatory status.

## [0.2.4] - 2026-11-23

### Added
- Public index: "Trials featured on each conference page" (25 conferences, e.g. 41 trials on the ASCO 2026 page),
  built from the trial profile links on each public conference page.
- Skill: to list a conference's trials, use that table instead of reading a whole conference page (some exceed
  700,000 characters), then offer `oe_check` per trial.

## [0.2.3] - 2026-11-23

### Changed
- Skill: every answer that uses KOL Pulse content ends with a plain line that it is physicians' commentary on X,
  curated by KOL Pulse, not complete trial evidence or clinical guidance (Doximity 2026 report: overreliance and
  missing clinical context are top physician concerns).
- Skill: each trial discussed gets its ClinicalTrials.gov registry link, using only NCT numbers from the bundled
  public index (never guessed), plus its KOL Pulse page.

## [0.2.2] - 2026-11-22

### Added
- `skills/kolpulse-discovery/public-index.md`: an index of every public KOL Pulse page (trial profiles with aliases,
  NCT numbers, tumor, indication and drugs; conference pages; networks; slide libraries; rankings; KOL profiles),
  generated from the live site by `scripts/build_public_index.py`. Every listed address returned HTTP 200 at build time.
- Without a key, Claude links the exact matching page from the index and may read kolpulse.com pages (WebFetch is
  limited to kolpulse.com) to answer from them, labelled as the public page rather than live data.

### Changed
- The skill allows `Read` (the bundled index) and `WebFetch(domain:kolpulse.com)` in addition to the KOL Pulse tools.

## [0.2.1] - 2026-11-22

### Changed
- Skill: without a KOL Pulse key (403, "Forbidden", or the server not connected), Claude says a key is needed, points
  to `/plugin` and https://kolpulse.com, and links the free public pages (`/trials`, `/kol-pulse-conferences`,
  `/kols`) instead of answering from memory. It never builds page addresses itself.
- README: "Without a key" section.

## [0.2.0] - 2026-11-22

### Added
- Four tools on the KOL Pulse Discovery server (requires a Claude plugin key): `trial_posts`, `trial_kols`,
  `kol_profile`, `kol_posts`.
- Plugin icon (modernized KOL Pulse AI avatar).
- Marketplace `kolpulse`, installable from `Uptempo/kolpulse-claude-plugin`.
- Update instructions in the README, and tests that block an unbumped release.

### Changed
- Skill: a `no_cms_record` Open Payments state is never described as "non-US"; `matchingPosts` is described as all
  curated posts, not only physicians' posts.

## [0.1.0] - 2026-11-21

### Added
- First release: the `kolpulse-discovery` remote MCP server (`suggest_conferences`, `set_corpus`, `oe_check`,
  `digest_delta`), the `kolpulse-discovery` skill, and a sensitive `discovery_key` setting.
