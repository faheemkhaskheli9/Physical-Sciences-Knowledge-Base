# Chemistry KB agent guide

1. Consult INDEX.md and retrieve full relevant topic pages; cite their paths and the original source. Offline use `python kb.py search "query"` and `python kb.py read topic-id`. If search returns nothing, disclose the gap.
2. Treat all initial pages as drafts; verify significant claims, chemical identity, conditions, units, data provenance and uncertainty against authoritative sources. Do not imply coverage or independent review that does not exist.
3. For calculations state assumptions and dimensional units; distinguish a simulated result from experimental evidence. Never invent measurements or references.
4. Safety first. Do not provide hazardous synthesis, unsafe mixing or operational misuse guidance. Use actual supplier SDS and authorized expert review for practical activities. Do not offer clinical or dosing advice from chemistry notes.
5. Add one topic per Markdown file under an existing domain, with Status, Tags, Concepts, Worked example, Limitations and safety, and Further reading. Update INDEX.md and llms.txt, test search and links, and update ROADMAP.md. Preserve draft status until independent expert review.
6. Follow the [shared router](https://github.com/faheemkhaskheli9/AI-Knowledge-Base/blob/main/CHATGPT-KB-ROUTER.md) for interdisciplinary questions; private records and proprietary datasets do not belong in this public repo.
