---
name: kolpulse-congress-alert
description: Use when the user wants a short KOL Pulse alert of what's new at ONE oncology or hematology conference since a time - the trials that drew new physician posts, who posted, and their words quoted whole with links - for a morning check during a meeting or a scheduled daily run, for example "what's new at SABCS since yesterday", "overnight ASH 2026 alert", "daily ESMO update for my team at 7am", "anything new on our trials at ASCO GU today". Needs a full KOL Pulse account. For a full write-up of a meeting use kolpulse-conference-digest.
allowed-tools:
  - mcp__plugin_kolpulse_kolpulse-discovery__kolpulse_guide
  - mcp__plugin_kolpulse_kolpulse-discovery__suggest_conferences
  - mcp__plugin_kolpulse_kolpulse-discovery__set_corpus
  - mcp__plugin_kolpulse_kolpulse-discovery__digest_delta
  - mcp__plugin_kolpulse_kolpulse-discovery__oe_check
  - Read
---

# KOL Pulse congress alert

A two-minute read of what physicians posted at one meeting since the last check. It reports new posts; it does not
judge which results matter.

Read [skill-rules.md](../kolpulse-discovery/skill-rules.md) first. Load the `conference-catchup` playbook with
`kolpulse_guide`. This needs a full account (`digest_delta`); on a free account say so and offer `oe_check` for the
trials the user names.

## Ask first (or take from a scheduled request)
- The conference (one). Validate it with `set_corpus`.
- Since when. Default: the last 24 hours. The window can be at most 7 days; for longer, use
  kolpulse-conference-digest.
- Optional watch list: trial names the user cares about most.

## Steps
1. `digest_delta` (corpus, since, optional until). Page with `cursor` until you have the trials you'll show (default
   the top 8) and every trial on the watch list that appears.
2. For a watch-list trial missing from the results, say "no new curated posts since [time]" for it. Don't call that
   silence about the trial at the meeting.
3. If the user wants more on one trial, `oe_check` (trial, corpus) gives the full pack.

## Output
1. One line: conference, window (with time zone), new posts and trials, and the coverage block's statement (all
   posts examined, or the newest N of M).
2. Watch-list trials first, then the rest in the order returned: trial name (page link from
   [public-index.md](../kolpulse-discovery/public-index.md) when listed), new physician voices and posts, then each
   returned post quoted whole with name, @handle, link and time, and the Open Payments chip as returned.
3. "More voices" counts as returned, pointing to a full check for that trial.
4. The plain-language line from skill-rules.md.

When the window has no new curated posts, say so in one line: "No new curated posts at [conference] since [time]."
In a scheduled run with nothing new, send only that line. If `digest_delta` returns an error, say the alert could
not run, and never report that as nothing new. No figures outside the regulatory status blocks, and no words like
"practice-changing" unless they appear in a quoted post.
