# qaz-core

Foundational NLP toolkit for the **Kazakh language** — the base layer of the
[`qazaq-nlp`](https://github.com/Ramazanm1nd3R) stack.

Kazakh is a low-resource language: open tooling is scarce, and most multilingual
models treat it as an afterthought. `qaz-core` provides the building blocks that
downstream projects (safety guardrails, RAG assistants, benchmarks) depend on.

## Features

- [x] **Transliteration** — Kazakh Cyrillic ↔ Latin (2021 official alphabet)
- [ ] Tokenization tuned for Kazakh morphology
- [ ] Sentence embeddings fine-tuned for Kazakh

## Why this matters

In 2021 Kazakhstan approved a Latin-based alphabet, and a huge corpus of text now
lives in **both** scripts. Reliable, reversible transliteration is a prerequisite
for search, deduplication, and training data cleaning — yet it is genuinely hard
because several competing standards exist and some mappings are ambiguous.

## Install

```bash
pip install -e ".[dev]"
```

## Usage

```python
from qaz_core import to_latin

to_latin("Сәлем, әлем!")   # -> "Sälem, älem!"
```

## License

MIT
