# Changelog

Installed copies of this plugin update only when the `version` in `.claude-plugin/plugin.json` changes. Every release
bumps it, adds an entry here, and gets a matching git tag (`v<version>`). The test suite fails if plugin files change
without a bump.

## [0.6.0] - 2026-12-07

### Added
- `kolpulse-segment-update`: what's new in one disease segment (a tumor plus a biomarker or setting, such as
  EGFR-mutant NSCLC, HER2-low breast cancer or muscle-invasive bladder cancer) from the new `list_segments` and
  `segment_overview` tools and the server's `segment-update` playbook: landscape talks and the segment's trials,
  grouped by meeting, every post labelled with its meeting so older figures never read as new (full account).

### Changed
- The discovery router lists the `segment-update` playbook and the two segment tools, and sends segment and
  landscape questions to them. `kolpulse-landscape` uses them when the request is a disease segment rather than a
  drug class.
- Test fixtures re-recorded from the live server: 11 signed-in tools and 5 playbooks.

## [0.5.0] - 2026-12-03

### Added
- Five skills that turn KOL Pulse results into congress and KOL deliverables for medical affairs, competitive
  intelligence and the agencies that serve them. Each reads the shared rules, loads a server playbook first and
  uses only the server's tools:
  - `kolpulse-congress-debrief`: a reaction report on 1-10 named trials at one meeting: summary table, physicians'
    posts quoted whole with links, Open Payments context and a gaps section.
  - `kolpulse-competitor-brief`: your trial and competitors' trials at one meeting, side by side by reception
    (praise, questions, physicians who compared them); never a verdict or efficacy comparison.
  - `kolpulse-share-of-voice`: trials, physicians and institutions ranked by curated posts at one meeting for a
    named, class or featured trial set, always with a method note; not an influence or sentiment score.
  - `kolpulse-dol-map`: a shortlist of the physicians leading the conversation in a tumor type, drug class or trial
    set, with focus groups and one quoted post each (full account).
  - `kolpulse-kol-compare`: two to four KOLs side by side: focus, coverage, shared trials in their own words, Open
    Payments (full account).
  - `kolpulse-congress-alert`: a short "what's new since" alert for one conference from `digest_delta`, for a
    morning check during a meeting or a scheduled run (full account).

### Changed
- `digest_delta` works again (server rebuilt 2026-12-03): one conference, a window of at most 7 days, trials ranked
  by new physician voices, posts quoted whole, coverage stated, paged by trial. Full accounts. The discovery and
  conference-digest skills use it for "what changed since" questions.

## [0.4.0] - 2026-12-01

### Added
- Eight task skills for KOLs, pharma competitive intelligence and MSLs. Each reads the shared rules, loads a
  server playbook first, and uses only the server's tools (plus the named public sites):
  - `kolpulse-oe-check`: check a pasted OpenEvidence or other answer against newer KOL Pulse data and status.
  - `kolpulse-trial-sentiment`: one trial's physician sentiment on a user-defined rubric (create, save, duplicate,
    edit, switch, re-run), with charts. Stored sentiment labels are never used.
  - `kolpulse-class-sentiment`: the same rubric across every trial in a drug class, one conference per chart;
    sentiment only, never cross-trial efficacy.
  - `kolpulse-conference-digest`: a whole conference by tumor type, with themes backed by two or more physicians.
  - `kolpulse-fda-approvals`: recent FDA oncology approvals in the FDA notice's own words, with KOL reaction
    (reads fda.gov).
  - `kolpulse-landscape`: drug class x tumor map with phase and sponsor from ClinicalTrials.gov, status with dates,
    and reception (reads clinicaltrials.gov).
  - `kolpulse-msl-prep`: a non-promotional pre-call brief on one physician.
  - `kolpulse-data-post`: drafts of a physician's own data post, thread or poll; figures only from the physician's
    confirmed slide or FDA / status-block data; never posts.
- Shared references in `skills/kolpulse-discovery/`: `skill-rules.md`, `sentiment-rubrics.md` (default rubric,
  rubric format, chart spec; posts stored cut off are marked "(post continues on X)", never shown as complete)
  and `drug-classes.md` (built offline by `scripts/build_drug_classes.py` from the index).

### Changed
- `kolpulse-discovery` lists the task skills and hands matching requests to them.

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
