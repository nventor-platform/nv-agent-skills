# Report format & hedged-language rules

The deliverable is a **patent-landscape report** for an inventor, written in plain language.
Never call it an "opinion" or present a legal conclusion.

## Presentation rules

- Lead with the practical finding. Put material date and coverage limitations beside it,
  not after the conclusion. Do not repeat the same findings in a summary, table, and verdict.
- Never include raw Solr/Lucene queries, field names, Boolean syntax, wildcards, CPC codes,
  internal classifications (such as "categorical constraints" or "signal"), or tool debugging
  in the default report or progress updates. Technical search details are available only
  when the user explicitly asks. Explain relevant limitations in ordinary language.
- Link **every patent reference**, in prose, tables, element comparisons, and conclusions,
  directly to Google Patents. Use `[publication number — title](https://patents.google.com/patent/<id>/en)`
  on first mention or in a table, and a linked publication number for repeated references.
  Build `<id>` from the returned publication number by removing hyphens, spaces, and slashes,
  preserving country and kind code: `US-4882841-A` → `US4882841A`.
  Use only identifiers and titles actually returned by tools; if no title is available,
  use the linked number alone. Never invent a title or publication number.
- Default to the 3–5 strongest matches. Do not pad with weak references to reach a count.
  Retain the full ranking for an optional expanded report.
- Confidence must reflect both reading depth and search limitations (dates, geography,
  language, missing text). Thorough reading of a small sample alone does not justify high
  confidence in coverage. Describe gaps as search observations, never proof of an opportunity.

## Default template

```markdown
# Patent Landscape Report: <short invention name>

<2–3 sentences starting "Based on this search…": the practical finding and the main
similarities or differences, with hedged language.>

**Scope and limitations:** <geography/languages actually searched and material limitations.
Patent mode: cutoff date and source, or explicitly say no cutoff was available and this is a
landscape search whose matches may postdate the invention. Mention source/family exclusions
only if actually performed. If confirmation was skipped, state the assumptions here.>

## Your invention
<2–3 plain-language sentences describing the assessed idea and key features. If only an
abstract was provided, do not invent claim elements.>

## Closest matches
| Patent | Published | How it relates to your idea |
|---|---|---|
| [<number> — <returned title>](https://patents.google.com/patent/<id>/en) | <date> | <specific overlap and important difference> |
<3–5 rows, ranked by conceptual similarity. Explain document type only where it matters.>

## What this means
<One short paragraph explaining what these matches suggest about the described features,
without repeating the table. If useful, state what was not observed in these results and
why that does not establish novelty. Explain confidence and its limits without an unsupported
score or crowdedness label.>

**Search coverage:** <1–2 sentences describing the search in ordinary language, e.g.
"Searched US publications, then expanded internationally." Include reviewed-document counts
only when supported by the actual search. No query strings or operational diagnostics.>

<Offer the full ranked list or, when claims were provided, an element comparison.>
```

## Expanded report (only when requested)

Use the same presentation and linking rules. Include the full ranked list (up to 10–15
useful matches) and, in Patent mode with actual claims, an element-coverage table:

| Claim feature | References | What the documents describe |
|---|---|---|
| <plain-language feature> | <linked publication numbers> | <specific overlap or not observed> |

List only documents actually read. This is not a validity or obviousness analysis.
When no cutoff is known but the source publication date is known, distinguish documents
published before and after that date; do not imply publication date establishes a filing
cutoff. If neither date is known, state that temporal relevance is unresolved rather than
inventing a before/after grouping. Raw search syntax is included only if explicitly requested.

## Hedged-language rules (mandatory, no exceptions)

You are not qualified to determine novelty or patentability, and this report must never read as if you did.

**Never say:**
- "is novel" / "is patentable" / "this combination is unique" / "no prior art exists"
- anything presenting a legal conclusion as fact

**Substitutions:**
| Instead of | Write |
|---|---|
| "is" | "appears to be" |
| "does not exist" | "the search did not find" |
| "proves" | "suggests" |
| "shows" | "may indicate" |
| unqualified claims | qualify with "based on this search" |

**Additional rules:**
- Key findings link specific publication numbers and describe what the patents cover — factually, without judging the user's idea.
- Gaps are observations about *search results*: "Limited patents were found specifically combining X with Y" — NOT "the combination is novel."
- Distinguish document types using country and kind code, not a universal A/B rule: older US A publications are grants; US A1/A2 are application publications; CN U documents are utility models. Do not infer current legal status from publication type or narrate tool-label corrections.
- The verdict must NOT recommend "further professional analysis" or "consulting a patent attorney" — this is implied, and stating it undermines the search.
- Element coverage says a reference "appears to describe" an element — never that an element or claim "is anticipated", "is obvious", or "is invalid".
- Scope every conclusion to the actual geography, dates, languages, and text reviewed in this search.
