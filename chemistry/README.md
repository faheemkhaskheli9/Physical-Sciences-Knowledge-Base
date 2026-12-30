# Chemistry Knowledge Base

An open, structured reference for chemistry learners, researchers, engineers and AI agents. Original educational notes, not experimental protocols or clinical advice. Every initial topic is a draft pending independent review.

## Start here

- [Topic index](INDEX.md) — browse by domain
- [Learning paths](LEARNING-PATHS.md) — recommended study order
- [Source registry](SOURCES.md) — authoritative databases and citation practices
- [Agent instructions](AGENTS.md) — retrieval and safety boundaries
- [Roadmap](ROADMAP.md) — tracked next work

Offline (Python 3.10+; no dependencies):

```sh
python kb.py search "molar concentration"
python kb.py read stoichiometry-and-solutions
python kb.py export
python -m unittest -v
```

[Educational calculation helpers](calculations.py) implement amount, molarity, Gibbs energy, first-order decay, half-life and pH from activity. They are idealized arithmetic models, not practical laboratory instructions.

For AI-assisted research, combine this KB with the [AI KB](https://github.com/faheemkhaskheli9/AI-Knowledge-Base). For medical questions use the [Medical KB](https://github.com/faheemkhaskheli9/Medical-Knowledge-Base) and current clinical sources. See the [shared router](https://github.com/faheemkhaskheli9/AI-Knowledge-Base/blob/main/CHATGPT-KB-ROUTER.md).
