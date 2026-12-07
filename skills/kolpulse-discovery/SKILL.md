---
name: kolpulse-discovery
description: Use when the user asks about KOL Pulse or kolpulse.com conference intelligence - what oncologists said about a named clinical trial at a conference (for example "what did KOLs say about OptiTROP-Lung06 at ESMO26"), a trial's regulatory status as KOL Pulse reports it, which KOLs posted most about a trial, one KOL's profile and curated posts, which conference corpora exist for a disease, or the Open Payments context of those physicians. Do not use for general web search, ClinicalTrials.gov lookups, or medical advice.
allowed-tools:
  - mcp__plugin_kolpulse_kolpulse-discovery__kolpulse_guide
  - mcp__plugin_kolpulse_kolpulse-discovery__suggest_conferences
  - mcp__plugin_kolpulse_kolpulse-discovery__set_corpus
  - mcp__plugin_kolpulse_kolpulse-discovery__oe_check
  - mcp__plugin_kolpulse_kolpulse-discovery__digest_delta
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_posts
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_kols
  - mcp__plugin_kolpulse_kolpulse-discovery__kol_profile
  - mcp__plugin_kolpulse_kolpulse-discovery__kol_posts
  - mcp__plugin_kolpulse_kolpulse-discovery__list_segments
  - mcp__plugin_kolpulse_kolpulse-discovery__segment_overview
  - Read
  - WebFetch(domain:kolpulse.com)
---

# KOL Pulse Discovery

KOL Pulse (https://kolpulse.com) curates public posts by oncologists, tagged by conference and clinical trial. This plugin
reads that content through the signed-in `kolpulse-discovery` MCP server. It is not medical advice.

## Start with the playbook

Before any other KOL Pulse tool, call `kolpulse_guide` once per conversation with the playbook that fits the request:

- `trial-briefing`: a question about one trial (results, reception, criticism, approval status).
- `conference-catchup`: what physicians discussed at a meeting, usually in one disease area.
- `trial-kol-map`: who drives the discussion of a trial and what they think (KOL sentiment briefs).
- `kol-brief`: a brief on one physician.
- `segment-update`: what's new in one disease segment (a tumor plus a biomarker or setting, such as EGFR-mutant
  NSCLC, HER2-low breast cancer or muscle-invasive bladder cancer), across trials and meetings.

The guide returns the steps and the answer rules (numbers only from FDA data or the regulatory status block, whole
verbatim quotes with their links, older posts labelled with their conference, Open Payments wording, sourcing). **Follow
the playbook and its rules; where this skill and the playbook differ, the playbook wins.** The guide lists only the
playbooks your account's tier has; the trial KOL map and KOL brief need a full account.

## Other KOL Pulse skills

Hand the request to the matching skill when it fits better than a playbook:

- `kolpulse-oe-check`: check a pasted OpenEvidence (or other) answer against newer KOL Pulse data.
- `kolpulse-trial-sentiment`: one trial's physician sentiment on a user-defined rubric, with charts.
- `kolpulse-class-sentiment`: the same across every trial in a drug class (for example ALK+ TKIs).
- `kolpulse-conference-digest`: a whole conference, all or chosen tumor types.
- `kolpulse-fda-approvals`: recent FDA oncology approvals by tumor type or class, with physicians' reaction.
- `kolpulse-landscape`: pipeline map by drug class and tumor type, with status and reception.
- `kolpulse-msl-prep`: a non-promotional pre-call brief on one physician.
- `kolpulse-data-post`: draft a physician's own data post, thread or poll (drafts only).
- `kolpulse-congress-debrief`: a post-congress reaction report on several named trials at one meeting.
- `kolpulse-competitor-brief`: your trial vs competitors' trials at one meeting, side by side, no verdict.
- `kolpulse-share-of-voice`: trials, physicians and institutions ranked by curated posts at one meeting.
- `kolpulse-dol-map`: a shortlist of the physicians leading the conversation in an area (full account).
- `kolpulse-kol-compare`: two to four KOLs side by side (full account).
- `kolpulse-segment-update`: what's new in one disease segment, from landscape talks and the segment's trials (full account).
- `kolpulse-congress-alert`: a short daily or on-demand "what's new since" alert for one conference (full account).

Shared references: [skill-rules.md](skill-rules.md), [drug-classes.md](drug-classes.md),
[sentiment-rubrics.md](sentiment-rubrics.md).

## Which tools you have

Tools depend on the account tier. Free accounts have `suggest_conferences`, `set_corpus`, `oe_check` and
`trial_posts`; full accounts add `trial_kols`, `kol_profile`, `kol_posts`, `digest_delta`, `list_segments` and `segment_overview`. If the user asks for something whose tool
is missing, say that it needs a full KOL Pulse account; don't approximate it with other tools.

`digest_delta` (full accounts) answers "what's new at a conference since X": one conference, a window of at most
7 days (`since`, optional `until`), trials ranked by new physician voices, each with up to three posts quoted whole,
paged with `cursor`. Show its coverage block; an empty `items` list means no curated posts in that window, which
is not the same as nothing happening at the meeting. If it errors, say so and offer `oe_check` for the trials the
user cares about.

## Which trials were at a conference

There is no tool that lists a conference's trials, and conference pages are too long to read. Use the "Trials featured
on each conference page" table in [public-index.md](public-index.md): find the conference tag (for example `asco26`,
`wclc26`, `esmo26`), list its featured trials with their KOL Pulse page links, and say this is what the public
conference page features, not every trial discussed. Then offer `oe_check` for the trials the user cares about. If the
tool rejects a conference tag, call `suggest_conferences` and use one it lists.

## Plugin rules (in addition to the playbook)

1. **One conference at a time.** Every `oe_check` call takes exactly one corpus tag. Never combine corpora; for two
   conferences, make two calls and keep two clearly separated sections.
2. **Media is not physician opinion.** `voices: "all"` adds media, institutions and other curated accounts; label them
   and never present as physician opinion.
3. **Open Payments states.** Show each `opChip` / `opStatus` as returned, with `opUrl` when present. `no_cms_record`
   means "no CMS record found": it is **not** $0 and does not mean the physician practises outside the US (KOL Pulse may
   simply have no match). `unavailable` means the lookup failed; say so.
4. **Coverage.** Report `coverage` and `postsExamined` / `postsInCorpus` (or `matchingPosts`); say plainly when quotes
   come from a sample. KOL rankings and profile counts are KOL Pulse curated posts only, not everything a physician
   posted on X.
5. **Trial registry link.** For each trial you discuss, look it up in [public-index.md](public-index.md) by name, alias
   or trial tag. If the index lists an NCT number, add `Trial registry: https://clinicaltrials.gov/study/<NCT>`. Use
   only NCT numbers from the index; never guess or construct one.
6. **What this is, every time.** End every answer that uses KOL Pulse content with one plain line saying it shows
   physicians' commentary on X, curated by KOL Pulse, and is not complete trial evidence or clinical guidance.

## Not signed in

The server needs a free KOL Pulse sign-in. If its tools are missing, the server shows "needs authentication", or a call
returns 401 or "invalid_token":

1. Say in one line that live KOL Pulse data needs a free sign-in: run `/mcp`, choose **kolpulse-discovery**, then
   **Authenticate**, and sign in with Google or email. Never ask the user to paste a password, key or token into chat.
2. Meanwhile, find the matching free public page in [public-index.md](public-index.md) (trial profiles with aliases
   and NCT numbers, conference pages, networks, slide libraries, rankings and KOL profiles) and give its exact
   address. If nothing matches, use:
   - Trial questions: https://kolpulse.com/trials
   - Conference questions: https://kolpulse.com/kol-pulse-conferences
   - KOL or ranking questions: https://kolpulse.com/kols
3. Never build a page address yourself, and never link a kolpulse.com address that is not in the index or the list
   above.
4. You may read a listed kolpulse.com page (WebFetch is allowed for kolpulse.com only) and answer from it. Quote it
   verbatim, link it, say it is the public KOL Pulse page rather than a live tool result, and keep FDA-approved and
   investigational status exactly as the page words it. Never answer from memory or general web search.
