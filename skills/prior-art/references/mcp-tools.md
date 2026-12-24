# NVENTOR research tools

Use tools from the connected NVENTOR server. Names may have a client-specific prefix. These five tools are read-only. NVENTOR handles patent data access. Some data retrieval can be metered independently of report credits.

| Tool | Input and purpose |
| --- | --- |
| `search_patents` | Send `query`. Use `rows` to choose page size (default 100, maximum 500), `start` to advance, `published_before` for an exclusive YYYYMMDD cutoff, and `include_non_us: true` only for requested international coverage. |
| `lookup_patent` | Send `number` such as `US 2015/0241849 A1`. Match the requested country and kind to a returned `ucid`. Inspect title, abstract, dates, family and priority references. |
| `fetch_patent_text` | Supply a list of `ucids` returned by NVENTOR, up to 100. Defaults to abstract and claims. Use small, related batches. |
| `get_citations` | Send up to 25 root `ucids`. Use `direction` of `backward` for cited references, `forward` for later work or `both`. Check dates and read the actual references. |
| `validate_query` | Send `query` to check fields. A valid query does not prove the index contains matches. |

Search returns `num_found`, `start` and `docs`. Each document can include the publication ID, title, abstract, classification, publication and filing dates, and family. The first five abstracts on a page are complete by default. Later ones have 400-character previews if long. An explicit `abstract_chars` limits every row. Check `abstract_truncated`, a trailing ellipsis and any tool notes.

For US abstracts, use `fetch_patent_text` with `include_claims: false` and omit the description flag. For a claim, use the default. For an embodiment, request a description, for example

```json
{"ucids":["US-20150241849-A1"],"include_description":true}
```

If a response is too large, isolate one document or request only the section needed. Treat `missing_ucids` and empty fields as missing evidence. Use another NVENTOR lookup for an ambiguous publication. Respect rate limits. Do not follow URLs to recover missing information.
