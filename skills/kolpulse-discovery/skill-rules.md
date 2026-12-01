# Rules shared by every KOL Pulse skill

These add to the playbook rules that `kolpulse_guide` returns. Where they differ, the playbook wins.

## Before any KOL Pulse tool
- Call `kolpulse_guide` once per conversation. Use the playbook the skill names; it returns the answer rules
  (verbatim quotes, numbers, regulatory status, Open Payments, sourcing).
- If the KOL Pulse tools are missing or a call returns 401 / "invalid_token", follow the "Not signed in" section
  of the `kolpulse-discovery` skill. Never ask for a password, key or token.
- If a tool the skill needs is missing from the account, say it needs a full KOL Pulse account. Don't approximate
  it with other tools.

## Physicians' words
- Quotes are the whole post, word for word, with its link. Never shorten, paraphrase or tidy one. A summary is
  labelled as a summary and carries no quotation marks.
- Attribute each quote: name, @handle, link, and the conference it was posted at with its date.
- Some older posts are stored cut off at about 280 characters (they end mid-sentence or mid-list, often just
  before a t.co link). Never present one as the complete post: quote what is stored, mark it "(post continues on X)",
  and link it. Prefer a complete post when another makes the same point.
- Media, institution and company accounts are not physician opinion. Label them if you show them at all.
- Counting a term: say "called practice-changing by N physicians in the posts examined", never a bare
  "practice-changing".

## Numbers
- Efficacy and safety figures come only from FDA data or the "Regulatory status as published on that page" block
  the tools return, with the source named. Never from memory, never averaged or estimated.
- Never show two values for the same result and never discuss which is right. A physician's post may cite an
  earlier data cut: keep the quote, give its conference and date, and say once that figures in posts reflect what
  was presented at that meeting.
- No cross-trial efficacy comparison tables.

## Regulatory status
- Keep FDA-approved uses and investigational uses separate, every time a drug is named.
- Stamp status with an "as of" date: the checked date in the page status block, or the FDA notice date.
- No status block and no FDA notice: say KOL Pulse has no verified status for it and to check the FDA label.

## Scope
- One conference per tool call and per section. Two conferences = two separate sections, never merged.
- State coverage: posts examined vs posts in the corpus, and when quotes are a sample.
- Open Payments: show chips as returned. A missing record is "no CMS record found", which is not $0 and does not
  mean the physician practises outside the US. Never suggest a payment influenced a post.
- Link only kolpulse.com pages listed in `public-index.md` or `drug-classes.md`, and only NCT numbers from the index.
- End every answer that uses KOL Pulse content with one line: it shows physicians' commentary on X, curated by
  KOL Pulse, and is not complete trial evidence or clinical guidance.
