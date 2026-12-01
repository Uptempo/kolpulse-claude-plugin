---
name: kolpulse-data-post
description: Use when an oncologist or digital opinion leader wants help drafting their own X post, thread, take-home message or pre-congress poll about conference data, using their slide photo and KOL Pulse trial context - for example "draft a data post from my KRASCENDO-1 slide", "turn my ESMO notes into a 1/5 thread", "pre-ASH poll with four high-buzz trials". Drafts only; never posts. Not for writing on behalf of someone else or for promotional content.
allowed-tools:
  - mcp__plugin_kolpulse_kolpulse-discovery__kolpulse_guide
  - mcp__plugin_kolpulse_kolpulse-discovery__suggest_conferences
  - mcp__plugin_kolpulse_kolpulse-discovery__oe_check
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_posts
  - Read
---

# KOL Pulse data post drafts

Drafts a post for the physician to edit and post themselves. The physician is the author and owns every word.

Read [skill-rules.md](../kolpulse-discovery/skill-rules.md) first. Load the `trial-briefing` playbook with
`kolpulse_guide`.

## Numbers
A draft may contain only figures that come from:
1. **The physician's own slide or notes**, given in this conversation. Read them back as a checklist (figure,
   where on the slide, conference, abstract number, data cut if shown) and ask the physician to confirm each
   before it goes in the draft.
2. **FDA data or the KOL Pulse page status block**, named as the source.

Never take figures from other physicians' posts, from memory, or by reading a curve or chart by eye.

## Steps
1. **Inputs.** Trial, conference, format, and the slide photo or notes. Resolve the trial in
   [public-index.md](../kolpulse-discovery/public-index.md) for its NCT and page.
2. **Context.** `oe_check` (trial, conference) for the regulatory status block and the session context (presenter
   handle if a podium slide names them). Use other physicians' posts only to suggest who to tag, never for content.
3. **Draft** in the chosen format:
   - **Data post** (one post, at most 280 characters unless the physician has a long-post account): session, trial,
     presenter, abstract number, key result(s) from the confirmed checklist, NCT, conference hashtag.
   - **Take-home thread** (1/n): numbered take-homes in the physician's voice, last post with the journal or
     abstract link if they give one.
   - **Head-to-head** (only arms within ONE trial, from its own slide): a short table as text.
   - **Poll**: up to four options; for "which trial will steal the show", suggest trials the conference's KOL Pulse
     page features (from the index's conference table), for the physician to pick.
   - **Style**: offer emoji-keyed fields (🎯 result, 🔢 abstract, ☑️ NCT), plain clinical, or plain-language for
     patients. Match the physician's own past posts only if they paste examples.
4. **Status line.** When the post names a drug, add the regulatory status in a few words (FDA-approved for X /
   investigational in Y) from the status block or FDA notice, with its date.
5. **Checks before handing over:** every figure is on the confirmed checklist; "practice-changing" only if the
   physician says it themselves; a disclosure reminder (the physician decides whether to add one).

## Output
The draft(s), the figure checklist with sources, suggested handles and hashtags, and alt text for the slide image.
Say clearly that this is a draft for the physician to review and post; KOL Pulse never posts.
