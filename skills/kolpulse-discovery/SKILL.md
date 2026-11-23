---
name: kolpulse-discovery
description: Use when the user asks about KOL Pulse or kolpulse.com conference intelligence - what oncologists said about a named clinical trial at a specific conference (for example "what did KOLs say about OptiTROP-Lung06 at ESMO26"), which KOLs posted most about a trial, one KOL's profile and curated posts, which conference corpora exist for a disease, or the Open Payments context of those physicians. Do not use for general web search, ClinicalTrials.gov lookups, or medical advice.
allowed-tools:
  - mcp__plugin_kolpulse_kolpulse-discovery__suggest_conferences
  - mcp__plugin_kolpulse_kolpulse-discovery__set_corpus
  - mcp__plugin_kolpulse_kolpulse-discovery__oe_check
  - mcp__plugin_kolpulse_kolpulse-discovery__digest_delta
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_posts
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_kols
  - mcp__plugin_kolpulse_kolpulse-discovery__kol_profile
  - mcp__plugin_kolpulse_kolpulse-discovery__kol_posts
  - Read
  - WebFetch(domain:kolpulse.com)
---

# KOL Pulse Discovery

KOL Pulse (https://kolpulse.com) curates public posts by oncologists, tagged by conference and clinical trial. This plugin
reads that public content through the `kolpulse-discovery` MCP server. It is not medical advice.

## Tools

| Need | Tool |
| --- | --- |
| Which conference corpora exist (optionally for a disease such as lung, myeloma, GU) | `suggest_conferences` |
| Check that one conference tag is valid | `set_corpus` (validates only; it stores nothing between calls) |
| What physicians said about one trial at one conference | `oe_check(trial, corpus)` |
| Browse a trial's posts, newest first (optionally one conference) | `trial_posts(trial, corpus?, voices?, limit?, cursor?)` |
| Which KOLs posted most about a trial | `trial_kols(trial, corpus?, voices?)` |
| One KOL's profile: category, institution, Open Payments, posts by conference and tag | `kol_profile(handle)` |
| One KOL's curated posts, optionally for one tag (a trial or a conference) | `kol_posts(handle, tag?, limit?, cursor?)` |
| "What's new" across a whole conference | `digest_delta` is **temporarily unavailable** (see below) |

`oe_check` is the curated pack (podium slides plus the best quote per physician). `trial_posts` is the full stream of
posts; page through it with `nextCursor`. Both default to physician and patient-advocate voices; `voices: "all"` adds
media, institutions and other curated accounts, which you must label as such and never present as physician opinion.
Without `corpus`, `trial_posts` / `trial_kols` span all conferences: say so, and use each post's `tags` to name its
conference.

Pass the trial by its name as physicians write it (for example `OptiTROP-Lung06`, `KEYNOTE-905`, `DeLLphi-305`); the
server normalizes it to the KOL Pulse trial tag.

## Which trials were at a conference

There is no tool that lists a conference's trials. Do not read a whole conference page to find them (they are very
long). Instead, use the "Trials featured on each conference page" table in [public-index.md](public-index.md): find
the conference tag (for example `asco26`, `wclc26`, `esmo26`), list its featured trials with their KOL Pulse page
links, and say this is what the public conference page features, not every trial discussed. Then offer `oe_check` for
the trials the user cares about, using that conference tag. If the tool rejects a conference tag, call
`suggest_conferences` and use one it lists.

## digest_delta is temporarily unavailable

`digest_delta` currently always returns `status: "unavailable"` and reads nothing. Do not present that as "nothing new".
Tell the user the conference-wide digest is temporarily unavailable, then offer `oe_check` for the specific trials they
care about. If they do not know which trials, call `suggest_conferences` and ask which trial to check.

## Rules for every answer

1. **One conference at a time.** Every `oe_check` call takes exactly one corpus tag (for example `esmo26`). Never combine
   corpora, and never present results from one conference as if they came from another. If the user names no
   conference, ask, or use `suggest_conferences`. If they ask about two conferences, make two calls and keep two
   clearly separated sections.
2. **Whole quotes, with sources.** Quote each physician's `text` verbatim and in full. Never paraphrase inside quotation
   marks and never shorten a quote, even when it is long. Give every quote's `sourceTweet` link (x.com) next to it.
3. **Open Payments states.** Show each quote's `opChip` / `opStatus` as returned, with the `opUrl` link when present:
   - `ok`: the label carries the 2025 General payments total.
   - `none_reported_2025`: no 2025 General payments were reported to CMS.
   - `no_cms_record`: no CMS Open Payments record. This is **not** $0. Do not say why (for example "non-US") unless
     the tool or the profile says so; the record may simply be unmatched.
   - `unavailable`: the CMS lookup failed; say so and suggest retrying later.
   Never turn a missing or unavailable state into "$0", and never imply wrongdoing from a payment.
4. **Coverage.** Report `coverage` and `postsExamined` / `postsInCorpus` (or `matchingPosts`). `matchingPosts` counts
   every curated post on the trial, not only physicians' posts; describe it that way. If coverage is not complete, say plainly that
   the quotes come from a sample (the newest posts examined), not from every matching post.
   KOL rankings and profile counts are KOL Pulse curated posts only, not everything a physician posted on X.
5. **Slide text.** OCR captions are machine-read slide text for discovery only. Never treat them as ground truth; point
   the user to the source post.
6. **No summaries of results.** Do not summarize, characterize or paraphrase trial results (efficacy, safety,
   "positive", "practice-changing", approval status) beyond the quotes the tools return. Let the physicians' own words
   carry the results.
7. **No gap-filling.** If a call fails or returns no posts, say so. Do not fill gaps from memory, web search or other
   sources, and never state a statistic the tool did not return.
8. **Key errors.** If the server reports `discovery_key_required`, HTTP 403 or "Forbidden", or the
   `kolpulse-discovery` server is missing or failed, follow "Without a key" below. Never ask the user to paste a key
   into chat.

9. **What this is, every time.** End every answer that uses KOL Pulse content with one plain line saying it shows
   physicians' commentary on X, curated by KOL Pulse, and is not complete trial evidence or clinical guidance. Point to
   the trial registry and the primary publication or presentation for the evidence itself.
10. **Trial registry link.** For each trial you discuss, look it up in [public-index.md](public-index.md) by name,
    alias or trial tag. If the index lists an NCT number, add `Trial registry: https://clinicaltrials.gov/study/<NCT>`
    and the trial's KOL Pulse page from the index. Use only NCT numbers from the index; never guess or construct one,
    and if the index has none, say no registry number is listed rather than looking one up from memory.

## Without a key

The tools need a KOL Pulse key. When they are unavailable, do not answer the question from memory or web search, and
do not invent quotes, statistics, rankings or page addresses. Instead:

1. Say in one line that live KOL Pulse data needs a KOL Pulse key, and that they can add one with `/plugin` (KOL Pulse
   plugin options). Keys are available from KOL Pulse at https://kolpulse.com.
2. Find the matching free public page in [public-index.md](public-index.md), the index of every public KOL Pulse
   page: trial profiles with aliases and NCT numbers, conference pages, networks, slide libraries, rankings and KOL
   profiles. Match on trial name, alias, NCT number, drug or conference, and give the exact address from the index.
   If nothing matches, use the index pages:
   - Trial questions: https://kolpulse.com/trials (search the KOL Pulse trial profiles)
   - Conference questions: https://kolpulse.com/kol-pulse-conferences (conference intelligence pages)
   - KOL or ranking questions: https://kolpulse.com/kols (KOL rankings and profiles)
3. Never build a page address yourself, and never link a kolpulse.com address that is not in the index or the list
   above. Page slugs vary, and a guessed link may not exist.
4. You may read a listed kolpulse.com page (WebFetch is allowed for kolpulse.com only) and answer from it. Quote it
   verbatim, link it, and say it is the public KOL Pulse page, not a live tool result, and may lag behind live data.
   Do not summarise trial results beyond what the page itself states, and keep FDA-approved and investigational
   status exactly as the page words it.
