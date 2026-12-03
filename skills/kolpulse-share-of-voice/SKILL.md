---
name: kolpulse-share-of-voice
description: Use when the user wants a KOL Pulse share-of-voice ranking at ONE oncology or hematology meeting - which trials physicians posted about most, which physicians posted most, and which institutions they came from - counted from curated posts with a plain method note, for example "share of voice for the breast trials at SABCS 2026", "most-discussed lung trials at WCLC 2026", "which oncologists and centres led the conversation on ADCs at ESMO". Not an influence, impact or sentiment score.
allowed-tools:
  - mcp__plugin_kolpulse_kolpulse-discovery__kolpulse_guide
  - mcp__plugin_kolpulse_kolpulse-discovery__suggest_conferences
  - mcp__plugin_kolpulse_kolpulse-discovery__set_corpus
  - mcp__plugin_kolpulse_kolpulse-discovery__oe_check
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_kols
  - Read
---

# KOL Pulse share of voice

Rankings a CI or medical-insights team can drop into a congress readout, counted plainly from KOL Pulse's curated
posts so anyone can check them.

Read [skill-rules.md](../kolpulse-discovery/skill-rules.md) first. Load the `conference-catchup` playbook with
`kolpulse_guide`. KOL and institution rankings need a full account (`trial_kols`); on a free account rank trials
only and say so.

## Ask first
- The meeting (one), and the trial set: trials the user names, a drug class from
  [drug-classes.md](../kolpulse-discovery/drug-classes.md), or the meeting's featured trials from the "Trials
  featured on each conference page" table in [public-index.md](../kolpulse-discovery/public-index.md). The tools
  cannot rank every trial at a meeting yet; say which set you ranked.
- Physicians only (default) or all curated accounts.

## Steps
1. Validate the conference with `set_corpus`.
2. **Trials.** Per trial, `oe_check` (trial, corpus) and record posts in the corpus and the number of physicians
   quoted. On a full account `trial_kols` (corpus) also gives the number of physicians posting.
3. **Physicians.** From each `trial_kols` result, total each physician's curated posts across the trial set and the
   number of trials they posted on. Keep their category; leave media, institution and company accounts out of a
   physicians ranking (show them in a separate list if the user asked for all accounts).
4. **Institutions.** Group physicians by the institution KOL Pulse registers for them; count physicians and posts.
   Physicians with no registered institution go in an "institution not registered" row.
5. Add up only numbers the tools returned. Never estimate missing counts.

## Output
1. Header: meeting, trial set and how it was chosen, accounts counted, date prepared.
2. Trials ranked by curated posts at this meeting: rank | trial (page link) | posts | physicians posting | status
   with "as of" date. Show percent of the set's posts only as a share of this set.
3. Top physicians (default 15): rank | name, @handle | institution | posts | trials posted on | Open Payments chip
   as returned.
4. Top institutions (default 10): rank | institution | physicians | posts.
5. One quoted post per top-five trial, whole, with link, so the table has a voice behind it.
6. Method note, always: "Ranked by the number of posts KOL Pulse curated at this meeting for the trials listed.
   Not an influence, impact or sentiment score; not all posts on X." Then the plain-language line from
   skill-rules.md.

Never rank by impressions or views, never blend counts into a score, and never call the top trial the most
important. Offer an .xlsx or a chart of the trial ranking if the host supports it.
