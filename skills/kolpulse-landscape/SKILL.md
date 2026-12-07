---
name: kolpulse-landscape
description: Use when a pharma competitive-intelligence or strategy user wants a pipeline or competitive landscape by drug class and tumor type from KOL Pulse - which trials and agents are in a class, setting and phase, FDA-approved vs investigational status with dates, and how physicians are receiving each - for example "map KRAS G12C inhibitors in NSCLC", "ADC landscape in breast cancer", "ALK TKIs by line as of today". Covers trials with KOL Pulse pages only; says so.
allowed-tools:
  - mcp__plugin_kolpulse_kolpulse-discovery__kolpulse_guide
  - mcp__plugin_kolpulse_kolpulse-discovery__suggest_conferences
  - mcp__plugin_kolpulse_kolpulse-discovery__oe_check
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_posts
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_kols
  - mcp__plugin_kolpulse_kolpulse-discovery__list_segments
  - mcp__plugin_kolpulse_kolpulse-discovery__segment_overview
  - Read
  - WebFetch(domain:clinicaltrials.gov)
---

# KOL Pulse landscape

A class x tumor grid of the trials KOL Pulse covers, with status and physician reception per trial.

Read [skill-rules.md](../kolpulse-discovery/skill-rules.md) first. Load the `trial-briefing` playbook with
`kolpulse_guide`.

## Steps
1. **Scope.** Class(es) and tumor type(s). Find the classes in
   [drug-classes.md](../kolpulse-discovery/drug-classes.md) and list the trials, filtered by tumor. Show the list
   and let the user add or drop trials. Say plainly that the map covers trials with KOL Pulse pages, not the
   whole field. When the request is a disease segment rather than a drug class (for example "landscape of
   HER2-low breast cancer"), find the segment with `list_segments` and add the trials `segment_overview` maps to
   it; its landscape talks (overview posts) are good context for the reception column.
2. **Registry facts.** For each trial with an NCT in [public-index.md](../kolpulse-discovery/public-index.md),
   fetch `https://clinicaltrials.gov/api/v2/studies/<NCT>?fields=protocolSection.identificationModule,protocolSection.designModule,protocolSection.sponsorCollaboratorsModule,protocolSection.statusModule`
   for phase, lead sponsor, enrollment and overall status. Use only NCTs from the index.
3. **Status.** For each trial, get the page's regulatory status block (`oe_check` or `trial_posts` return it).
   Quote its scope and checked date. Split approved uses from investigational ones, and stamp "as of".
4. **Reception.** For each trial, the newest conference where physicians discussed it: post count, two quotes in
   full, and (on full accounts) the top three voices from `trial_kols`. For scored sentiment, hand off to
   kolpulse-class-sentiment.

## Output
- Grid: one row per trial, sorted by tumor then setting: trial (page link) · agent(s) · setting / line (from the
  index indication) · phase and sponsor (ClinicalTrials.gov) · FDA-approved use (status block, date) ·
  investigational use · latest conference discussed · posts · top voices.
- Under the grid, the quotes per trial.
- Offer the grid as a CSV or Google Sheet if the user has that connector.
- No efficacy figures except those inside the status blocks; never compare efficacy across rows.
- The plain-language line from skill-rules.md.
