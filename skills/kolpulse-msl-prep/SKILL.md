---
name: kolpulse-msl-prep
description: Use when a medical science liaison (MSL) or medical-affairs user is preparing to meet an oncology KOL and wants a KOL Pulse pre-call brief - what the physician posted at recent conferences, positions on named trials in their own words, Open Payments context, and scientific questions to ask - for example "pre-call brief for @StephenVLiu on KRAS G12C", "prep me for Dr. Choueiri tomorrow, ESMO 2026 only". For a general KOL profile use the kol-brief playbook in kolpulse-discovery.
allowed-tools:
  - mcp__plugin_kolpulse_kolpulse-discovery__kolpulse_guide
  - mcp__plugin_kolpulse_kolpulse-discovery__suggest_conferences
  - mcp__plugin_kolpulse_kolpulse-discovery__kol_profile
  - mcp__plugin_kolpulse_kolpulse-discovery__kol_posts
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_posts
  - mcp__plugin_kolpulse_kolpulse-discovery__oe_check
  - Read
---

# KOL Pulse MSL pre-call prep

A one-page, non-promotional brief so an MSL walks in knowing what the physician has said publicly.

Read [skill-rules.md](../kolpulse-discovery/skill-rules.md) first. Load the `kol-brief` playbook with
`kolpulse_guide`. It needs a full KOL Pulse account (`kol_profile`, `kol_posts`); on a free account, say so.

## Ask first
- The physician (name or X handle) and, if the MSL wants, the trials or disease area to focus on.
- The conferences to cover (default: the two most recent in the physician's profile).

## Steps
1. `kol_profile` for registry category, institution, country, Open Payments state, and posts by conference and tag.
   If the handle isn't in KOL Pulse, say so and stop; don't search X.
2. `kol_posts` filtered to each focus trial tag and each conference; newest first.
3. For each focus trial the physician posted on: their position in their own words (one or two posts quoted whole,
   with link, conference and date), and the trial's regulatory status from its page block (via `oe_check` or
   `trial_posts`) with its checked date. Keep the trial's FDA-approved and investigational uses separate.
4. **Not posted on.** Focus trials or major trials in the physician's disease area with no posts from them: list
   these as open topics, without guessing their view.
5. **Questions to ask.** Five neutral scientific questions drawn from what they posted and what they didn't (for
   example "You raised crossover in KRASCENDO-1; how do you weigh that against the OS data?"). No product claims,
   no off-label suggestions, no questions about payments.

## Output (one page)
1. Header: name, @handle, institution, country, as KOL Pulse registers them; conferences covered; posts examined.
2. Focus areas: their top tags by post count (from the profile).
3. Positions by trial: status (with date) + their words.
4. Open topics and questions to ask.
5. Open Payments: the chip exactly as returned, with the CMS link, year and category; "no CMS record found" when
   absent (not $0, not a statement about where they practise). Neutral wording only.
6. A compliance note: public posts and public CMS data only; for scientific exchange, not promotion; investigational
   uses are labelled as such.
7. The plain-language line from skill-rules.md.

Never speculate about advisory boards, consulting, private views or motives.
