---
name: kolpulse-conference-digest
description: Use when the user wants a digest of a whole oncology conference from KOL Pulse across tumor types or for one tumor type - the trials physicians discussed most, the leading voices, what they praised or criticised, and the themes - for example "ESMO 2026 digest", "what moved at ASH 2026", "SABCS 2026 breast highlights for my team", "daily congress recap". For one disease area as a quick catch-up, the conference-catchup playbook in kolpulse-discovery is enough.
allowed-tools:
  - mcp__plugin_kolpulse_kolpulse-discovery__kolpulse_guide
  - mcp__plugin_kolpulse_kolpulse-discovery__suggest_conferences
  - mcp__plugin_kolpulse_kolpulse-discovery__set_corpus
  - mcp__plugin_kolpulse_kolpulse-discovery__oe_check
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_kols
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_posts
  - mcp__plugin_kolpulse_kolpulse-discovery__digest_delta
  - Read
---

# KOL Pulse conference digest

A digest of one conference: trials by tumor type, each with status, page link and physicians' own words, plus the
voices and themes that ran across the meeting.

Read [skill-rules.md](../kolpulse-discovery/skill-rules.md) first. Load the `conference-catchup` playbook with
`kolpulse_guide`.

## Steps
1. **Conference.** Validate the tag with `set_corpus`; if rejected, call `suggest_conferences`. One conference per
   digest; a second conference is a second digest.
2. **Scope.** All tumor types, or the ones the user names. Ask how long: a one-screen brief (top 5 trials) or a full
   digest (every featured trial).
3. **Trials.** Take the conference's featured trials from the "Trials featured on each conference page" table in
   [public-index.md](../kolpulse-discovery/public-index.md), grouped by tumor type from the trial profiles table.
   Say this is what the public conference page features, not every trial discussed.
4. **Per trial,** call `oe_check` (trial, corpus). On full accounts add `trial_kols` with the corpus to name the
   leading voices. Stop early for a short brief; tell the user how many trials you covered.
5. **Themes.** From the posts you read, list three to six themes physicians kept returning to (for example ADC
   sequencing, crossover criticism, MRD-guided therapy). Back each theme with at least two quoted posts from
   different physicians; a theme with one source is not a theme.

For "what changed since yesterday" or a day recap, call `digest_delta` (corpus, since, optional until; at most 7
days) on a full account and page with `cursor`; it ranks trials by new physician voices and states coverage. On a
free account, show the newest posts instead (`trial_posts`, newest first, corpus filter) with their dates.

## Output
- Opening: conference, dates as the index lists them, trials covered of trials featured, posts examined.
- One section per tumor type; per trial: name with page link, regulatory status from the page block (checked
  date), two to four physicians' posts quoted whole with links, and leading voices.
- Themes, each with its quoted evidence.
- Coverage notes and the plain-language line from skill-rules.md.

No figures outside the status blocks; describe results in words and send readers to the page for numbers.
