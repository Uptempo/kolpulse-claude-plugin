---
name: kolpulse-segment-update
description: Use when the user wants KOL Pulse's view of one disease segment - a tumor plus a biomarker or setting, such as EGFR-mutant NSCLC, HER2-low breast cancer, muscle-invasive bladder cancer or myeloma at first relapse - rather than one trial or one meeting - what is new, which trials physicians are discussing, the landscape talks and the debates, grouped by meeting - for example "what's new in EGFR-mutant NSCLC", "catch me up on MIBC", "landscape of HER2-low breast cancer this fall", "segment update on early relapse myeloma for my team". Needs a full KOL Pulse account. For one trial use kolpulse-discovery; for a drug-class pipeline grid use kolpulse-landscape.
allowed-tools:
  - mcp__plugin_kolpulse_kolpulse-discovery__kolpulse_guide
  - mcp__plugin_kolpulse_kolpulse-discovery__list_segments
  - mcp__plugin_kolpulse_kolpulse-discovery__segment_overview
  - mcp__plugin_kolpulse_kolpulse-discovery__oe_check
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_posts
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_kols
  - Read
---

# KOL Pulse segment update

A catch-up on one disease segment across trials and meetings: the landscape talks physicians posted, the trials
drawing discussion, and where they disagree, with every post labelled by the meeting it came from.

Read [skill-rules.md](../kolpulse-discovery/skill-rules.md) first. Load the `segment-update` playbook with
`kolpulse_guide` and follow it. This needs a full account (`list_segments`, `segment_overview`); on a free account
say so and offer `oe_check` for trials the user names.

## Ask first
- The segment, in the user's words. Map it with `list_segments` (pass `tumor_type` when known: lung, breast,
  myeloma, gu, gi). If two segments fit, say which you chose or ask. Topic-only tags are not segments; use one only
  when the user asks about that topic.
- The window: "what's new" means a `since` date (default the last 90 days); a landscape means no `since`.

## Steps
1. `segment_overview` (segment, optional since; default voices). Read both parts: `overview` (landscape talks and
   guideline graphics) for the big picture, `trials` and `trialActivity` for where the news is. Page with
   `part=trials` and `cursor` when needed, and say how many posts you read of how many matched.
2. For each trial you write about, get its regulatory status block and page link with `oe_check` (trial, corpus)
   or `trial_posts` (trial). On a full account, `trial_kols` names its leading voices.
3. Debates: name a disagreement only when posts on the same trial or question actually disagree, in their own words.

## Output
1. Header: segment label and definition as `list_segments` gives them, window, posts read of posts matching.
2. By meeting, newest first: per trial, its status line ("as of" date, approved and investigational uses apart),
   physicians' posts quoted whole with name, @handle, link, meeting and date, and the leading voices.
3. Landscape talks: the overview posts, quoted whole and attributed, with their meeting and date.
4. Debates, if any, and the trials with the most activity in the window (`trialActivity` counts).
5. Coverage: this is curated KOL Pulse posts on the trials mapped to the segment plus tagged landscape talks, not
   every trial in the segment. Then the plain-language line from skill-rules.md.

Old data is not new: landscape talks re-show earlier results, so never present a figure from an earlier meeting as
a new result. If the window has no new posts, say so instead of filling in with older ones. No efficacy figures
outside the status blocks, and never rank the trials or call one practice-changing unless a quoted post says so.
