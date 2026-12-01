---
name: kolpulse-fda-approvals
description: Use when the user asks about recent FDA oncology or hematology approvals, filtered by tumor type, drug class or date range, and how oncologists reacted on KOL Pulse - for example "FDA oncology approvals in lung since November", "anything approved in ALK+ NSCLC this month", "breast approvals this quarter with KOL reaction". Uses the FDA's own approval notifications for wording and figures. Not for predicting approvals or for drugs outside oncology and hematology.
allowed-tools:
  - mcp__plugin_kolpulse_kolpulse-discovery__kolpulse_guide
  - mcp__plugin_kolpulse_kolpulse-discovery__suggest_conferences
  - mcp__plugin_kolpulse_kolpulse-discovery__oe_check
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_posts
  - Read
  - WebFetch(domain:www.fda.gov)
  - WebFetch(domain:fda.gov)
---

# KOL Pulse FDA approvals

Recent FDA oncology and hematology approvals, filtered as the user asks, each in the FDA's own words, with the
KOL Pulse trial page and physicians' reaction.

Read [skill-rules.md](../kolpulse-discovery/skill-rules.md) first. Load the `trial-briefing` playbook with
`kolpulse_guide`.

## Steps
1. **Filters.** Tumor type and/or drug class, and a date range (default: the last 90 days). Say the range you used.
2. **List.** Fetch the FDA page
   https://www.fda.gov/drugs/cancer-approvals/oncology-cancerhematologic-malignancies-approval-notifications
   and take the notices in range, newest first. Open each matching notice page for its date and wording. Use only
   notices you opened; never list an approval from memory.
3. **Filter** by tumor type or class from the notice's own indication wording, using
   [drug-classes.md](../kolpulse-discovery/drug-classes.md) to recognise class members.
4. **Per approval:**
   - Indication: quote the FDA notice's sentence verbatim, including line of therapy, biomarker, combination
     partner, and any companion diagnostic the notice names.
   - Approval type: regular or accelerated, as the notice says. Don't infer "accelerated" from anything else.
   - Efficacy figures: only those the notice states, with the notice as the source.
   - Investigational uses of the same drug: list separately, plainly labelled investigational.
   - KOL Pulse: find the pivotal trial in [public-index.md](../kolpulse-discovery/public-index.md). If there is a
     page, link it and its NCT, and show two to four physicians' posts about the trial (`trial_posts`, physicians,
     newest first), quoted whole with conference and date. Posts that predate the approval keep their date.
   - No KOL Pulse page: say so; still list the approval.

## Output
- Table: date · drug (brand as the notice gives it) · indication (verbatim) · approval type · FDA notice link ·
  KOL Pulse page.
- Then one short section per approval with the reaction quotes and the investigational-uses note.
- The plain-language line from skill-rules.md.

Never call a drug "first" or "best-in-class" unless the FDA notice says so, and then attribute it to the FDA.
