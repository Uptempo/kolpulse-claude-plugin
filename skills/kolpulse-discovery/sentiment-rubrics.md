# Sentiment rubrics

Sentiment in KOL Pulse skills is the skill's own reading of each post's verbatim text against a rubric the
user chooses. Stored sentiment labels are never used: they were assigned by different people and are subjective.

## Rubric format

A rubric is a short Markdown file. Keep this shape so it can be saved, duplicated and edited:

```markdown
# Rubric: <name>
version: <n>
created: <YYYY-MM-DD>   based_on: <rubric name and version, or "default">

## Dimensions
### <dimension name>
scale: <e.g. enthusiastic / supportive / neutral / skeptical / critical, or 0-3, or yes / no / unclear>
counts when: <what in a post puts it on this dimension>
does not count: <common false hits>
examples: "<phrase>" -> <value>; "<phrase>" -> <value>
```

## Default rubric (version 1)

Use this when the user has no rubric of their own.

### Overall stance on the result
- scale: enthusiastic / supportive / neutral / skeptical / critical / mixed
- counts when: the post judges the result itself ("practice-changing", "modest benefit", "not convinced").
- does not count: congratulations, session logistics, retweets of the abstract title without comment.
- examples: "New standard of care" -> enthusiastic; "Excellent points all around" alone -> neutral.

### Trial-design critique
- scale: yes / no
- counts when: the post questions the control arm, crossover, endpoint, population, statistics or follow-up.
- examples: "lack of crossover in a study with a PFS endpoint as unjust" -> yes, even when the post opens with praise.

### Safety concern
- scale: none / noted / major
- counts when: the post raises toxicity, tolerability or discontinuation.

### Practice intent
- scale: will change practice / would consider / wait for more data / would not use / not stated

### Open question
- scale: yes / no
- counts when: the post asks something unresolved (sequencing, which patients, cost).

## Commands the skill supports
- **create**: start from the default (or a blank one), ask for the user's dimensions, scales and examples.
- **save**: in Claude Code or Cowork, write it to `kolpulse-rubrics/<name>.md` in the user's project (ask before
  writing). In claude.ai, print the whole rubric in a code block for the user to keep in Project knowledge and
  paste back later.
- **duplicate**: copy a rubric under a new name with version 1 and `based_on` set to the source.
- **edit**: change a dimension, bump the version, and keep the earlier version's text in the conversation.
- **switch**: use another saved rubric for the next analysis.
- **re-run**: classify the same posts under another rubric or version and show what changed, post by post.

## How to classify
- Read the whole verbatim post. Classify every dimension; use "not stated" rather than guessing.
- For each value, quote the exact phrase it rests on.
- Physicians only, unless the user asks for all voices; then label the others.
- Every answer and chart states: rubric name and version, number of posts classified, conference, and that the
  classification is the skill's reading of public posts.

## Charts
Build one self-contained HTML page (an HTML artifact in claude.ai; an `.html` file in Claude Code):
- **One trial:** stacked bar of stance share per conference, n under each bar.
- **A class:** stacked bars per trial, same rubric, one conference per chart.
- **KOL x trial heatmap:** each physician's stance per trial, cell links to the post.
- **Quote wall:** every classified post, verbatim, colour-coded by stance, with its link.
Use a colour-blind-safe palette, label every axis, show n, and put the rubric name and version in the caption.
Images from pbs.twimg.com need `referrerpolicy="no-referrer"`.
