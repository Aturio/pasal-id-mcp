# MK discovery output

Use a compact list or table:

| Case | Recorded date | Lane | Recorded outcome | Reviewed law | Reader link |
| --- | --- | --- | --- | --- | --- |
| Supplied case identity | Supplied date, with anomaly noted | Supplied lane | Supplied category/label | Returned citations | Supplied user-openable URL |

Omit fields not supplied rather than filling them from memory. Keep meaningful integrity/coverage notes alongside affected rows.

Do not translate an outcome category alone into a complete order. For example, a partial-grant category does not identify which provisions were granted, their effective dates, or the precise constitutional conditions unless you inspect the retrieved order text (`read_law` with `selector="amar"` or `selector="pertimbangan"` for parsed MK decisions) or the official judgment PDF.

Similarly, `has_dissent=true` supports only the recorded flag until you inspect the separate opinion (`selector="dissent"` when parsed). A judge filter may identify a case through a curated roster match; it does not prove that the named judge authored a dissent or specific reasoning. When `doctrinal_summary` is returned (MK or opt-in `lane="ma"`), label it clearly as a quote-grounded summary rather than verbatim full judgment text.

If a recorded date is future-dated or inconsistent with the returned case identity, identify it as unverified metadata. Do not invent a corrected date. Offer the supplied reader link for source inspection and a report only if the user asks.

For a topic search, state the filters, note bounded pagination (`offset` up to 200 when `has_more` is `true`), and state that the results are a bounded discovery list. Do not promise exhaustive cases, holdings or treatment history.
