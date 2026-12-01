---
name: kolpulse-trial-sentiment
description: Use when the user wants physician sentiment on one clinical trial from KOL Pulse - how oncologists received a readout, enthusiasm vs criticism, sentiment by conference, or sentiment scored against their own rubric - for example "KOL sentiment on KRASCENDO-1 at ESMO 2026", "score DESTINY-Breast09 posts with my rubric", or "create / duplicate / edit a sentiment rubric". Includes sentiment charts. For comparing several trials in a drug class use kolpulse-class-sentiment.
allowed-tools:
  - mcp__plugin_kolpulse_kolpulse-discovery__kolpulse_guide
  - mcp__plugin_kolpulse_kolpulse-discovery__suggest_conferences
  - mcp__plugin_kolpulse_kolpulse-discovery__set_corpus
  - mcp__plugin_kolpulse_kolpulse-discovery__oe_check
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_posts
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_kols
  - Read
---

# KOL Pulse trial sentiment

Classifies every physician post on one trial against the user's rubric, quotes the phrase behind each call, and
charts the result. The classification is the skill's reading of public posts, never a stored label.

Read [skill-rules.md](../kolpulse-discovery/skill-rules.md) and
[sentiment-rubrics.md](../kolpulse-discovery/sentiment-rubrics.md) first. Load the `trial-kol-map` playbook with
`kolpulse_guide` (`trial-briefing` on a free account).

## Steps
1. **Rubric.** Ask which rubric to use: one the user pastes, a saved file in `kolpulse-rubrics/`, or the default.
   Handle create / save / duplicate / edit / switch as sentiment-rubrics.md describes. Name the rubric and version
   before classifying.
2. **Trial and conference.** Resolve the trial in [public-index.md](../kolpulse-discovery/public-index.md). Ask for
   the conference or offer `suggest_conferences`. "All conferences" is allowed, but results are grouped and charted
   per conference, never pooled into one number.
3. **Collect posts.** `trial_posts` with `voices: "physicians"` and the corpus filter; page with `nextCursor` until
   done or 100 posts, then say how many you read of `matchingPosts`. Add `trial_kols` on full accounts to rank voices.
4. **Classify** each post on every rubric dimension with the evidence phrase. Leave a dimension "not stated" when
   the post doesn't address it.
5. **Re-run on request** under another rubric or version, and show which posts changed value and why.

## Output
1. One line: trial, conference(s), rubric name + version, posts classified of posts available.
2. Summary table per conference: dimension values with counts and shares (n shown).
3. The most informative posts per stance, quoted whole with name, @handle, link, date.
4. Charts per sentiment-rubrics.md (stance by conference; quote wall), offered as an HTML page.
5. Regulatory status from the page block, with its checked date, kept separate from sentiment.
6. The plain-language line from skill-rules.md.

Never turn sentiment into an efficacy claim, and never imply consensus from counts alone: say "N of M physicians
whose posts we examined".
