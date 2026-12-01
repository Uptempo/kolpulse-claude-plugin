---
name: kolpulse-oe-check
description: Use when the user pastes an answer from OpenEvidence (or any AI or reference summary) about an oncology trial or treatment and asks whether it is still current against KOL Pulse conference data - for example "OE says sotorasib is the 2L standard for KRAS G12C NSCLC, check against ESMO 2026" or "is this OpenEvidence answer out of date". Finds the trials the answer relies on and shows where newer conference discussion or a newer regulatory status exists. Not for general medical advice.
allowed-tools:
  - mcp__plugin_kolpulse_kolpulse-discovery__kolpulse_guide
  - mcp__plugin_kolpulse_kolpulse-discovery__suggest_conferences
  - mcp__plugin_kolpulse_kolpulse-discovery__set_corpus
  - mcp__plugin_kolpulse_kolpulse-discovery__oe_check
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_posts
  - Read
---

# KOL Pulse OE check

Tells the user where a pasted answer has been overtaken by newer conference data, a newer regulatory status, or
physicians' discussion it doesn't reflect. It points to the newer evidence; it does not re-argue numbers.

Read [skill-rules.md](../kolpulse-discovery/skill-rules.md) first. Load the `trial-briefing` playbook with
`kolpulse_guide`.

## Steps
1. **Get the answer.** If the user hasn't pasted it, ask for it. There is no OpenEvidence connector.
2. **List its claims** in a short numbered list: each trial, drug, setting and status claim it makes, plus the
   date or source it cites if any.
3. **Map claims to trials.** Find each trial in [public-index.md](../kolpulse-discovery/public-index.md) by name,
   alias or drug. A drug with several trials: pick by setting and line of therapy, and say which you picked.
   A claim with no KOL Pulse trial page: say so and leave it out of the check.
4. **Pick the conference.** Use the one the user names. Otherwise call `suggest_conferences` for the disease and
   use the newest corpus that features the trial (the index's "Trials featured on each conference page" table
   helps). One `oe_check` per trial per conference. Two conferences = two calls, two sections.
5. **Check each trial** with `oe_check`. Use `trial_posts` with the corpus filter if you need more posts.
6. **Compare** each claim with the regulatory status block and the physicians' posts. Classify:
   - **Still current**: nothing newer in KOL Pulse contradicts or extends it.
   - **Newer status**: the page status block shows an approval, label change or failed trial after the answer's
     date. Quote the block's scope exactly, with its checked date.
   - **Newer data discussed**: physicians discussed a newer readout (new data cut, final OS, new conference).
     Name the conference and date and link the page; do not restate its figures unless they are in the status block.
   - **Missing context**: physicians raise caveats the answer omits (design criticism, safety, sequencing).
     Quote one or two posts in full.
   - **Can't check**: no KOL Pulse page or no posts.

## Output
- A table: Claim · Verdict · What's newer (status block scope, or conference + date) · Source (page link, post links).
- Under it, the quotes, each whole, with name, @handle, link, conference and date.
- Coverage per trial (posts examined vs in corpus).
- Never write "OpenEvidence is wrong". Say what is newer and where it is.
- End with the plain-language line from skill-rules.md.
