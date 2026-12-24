# Searching the NVENTOR patent index

Start by identifying what the invention is. For a vehicle door shade that extends on a spring roller when the door opens, the essential concepts are vehicle, door and shade. A manual version can still be relevant. Use the roller, spring and automatic action to compare candidates.

```text
ab_en:(vehicle OR car OR automobile) AND ab_en:door AND ab_en:(awning OR canopy OR shade OR sunshade)
```

Group related terms with `OR` and combine essential groups with `AND`. Begin with about 50 results. Adjust the page size to the client's limits. Check relevance, family duplication and dates before collecting more. Count distinct relevant documents separately from `num_found`.

If few results fit, broaden synonyms, try a prefix wildcard like `retract*`, or search title, abstract and claims with `tac`. Keep each essential concept. Use an observed classification to focus noisy results. Exclude terms with `NOT` only where unrelated products dominate. Avoid requiring every optional mechanism.

| Field | Use |
| --- | --- |
| `ab_en` | English abstract. Start here. |
| `ttl_en` | English title |
| `tac` | Title, abstract and claims together |
| `clm_en` | English claims. Read the actual claim using `fetch_patent_text`. |
| `text` | Broader coverage, including descriptions |
| `cpc` | Classification, for example `cpc:B60J*` |
| `pd` | Publication date. Prefer `published_before` for an exclusive cutoff. |
| `ucid` | Exact publication identifier |

Use plain Lucene syntax. Phrases such as `"roof rack"` and proximity such as `"door awning"~10` can focus a follow-up. Avoid leading wildcards, server-side parsers, local parameters and speculative field names. `validate_query` checks field names and basic syntax without searching.
