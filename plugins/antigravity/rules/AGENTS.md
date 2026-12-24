# Pasal.id — Indonesian Law Research Rules

When answering questions about Indonesian legislation (`UU`, `PP`, `Perpres`, `Permen`, `Perda`, `UUD 1945`) or Constitutional Court (`Mahkamah Konstitusi` / MK) decisions:

1. **Always verify against Pasal.id MCP before quoting an article (`Pasal`/`Ayat`).** Never cite Indonesian statute text from memory.
2. **Named statute workflow:** Call `resolve_law` → `get_law_context` (check `berlaku`/`diubah`/`dicabut` status & recorded amendments) → `read_law` (read exact `Pasal`/`Penjelasan` text).
3. **Topic discovery workflow:** Call `search_legal` first (using Indonesian legal keywords and `regulation_types` / `region` filters when appropriate), then `get_law_context` → `read_law`.
4. **Court decision workflow:** Call `search_court_decisions` (defaults to `Putusan MK`; pass `lane="ma"` for opt-in `Putusan MA` decisions and quote-grounded `doctrinal_summary` cards).
5. **Ground every answer:** Keep verbatim Indonesian quotations intact (label translations separately), cite returned Pasal.id reader and official source links, and explicitly disclose missing, suppressed, or non-consolidated coverage limits. Legal research material only — not legal advice.
