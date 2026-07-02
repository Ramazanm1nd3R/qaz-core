# qaz-core

[![CI](https://github.com/Ramazanm1nd3R/qaz-core/actions/workflows/ci.yml/badge.svg)](https://github.com/Ramazanm1nd3R/qaz-core/actions/workflows/ci.yml)

Foundational NLP toolkit for the **Kazakh language** — the base layer of the
`qazaq-nlp` stack.

Kazakh is a low-resource language: open tooling is scarce, and most multilingual
models treat it as an afterthought. `qaz-core` provides the building blocks that
downstream projects (safety guardrails, RAG assistants, benchmarks) depend on.

## Features

- [x] **Transliteration** — Kazakh Cyrillic ↔ Latin, with a pluggable **scheme
  registry** (`kz-2021` official alphabet, `ascii` slug-friendly)
- [x] **Reverse transliteration** — best-effort Latin → Cyrillic
- [x] **Script detection** — classify text as Cyrillic / Latin / Mixed
- [x] **CLI** — `qaz` with auto direction detection and stdin support
- [ ] Tokenization tuned for Kazakh morphology
- [ ] Sentence embeddings fine-tuned for Kazakh

## Why this matters

In 2021 Kazakhstan approved a Latin-based alphabet, and a huge corpus of text now
lives in **both** scripts. Reliable transliteration is a prerequisite for search,
deduplication, and training-data cleaning — yet it is genuinely hard because
several competing standards exist and some mappings are ambiguous (`и` and `і`
both become `i`). The scheme registry makes those trade-offs explicit instead of
hidden.

## Install

```bash
pip install -e ".[dev]"
```

## Library usage

```python
from qaz_core import to_latin, to_cyrillic, detect_script

to_latin("Сәлем, әлем!")                  # 'Sälem, älem!'
to_latin("Қарағанды", scheme="ascii")     # 'Qaragandy'
to_cyrillic("Sälem!")                      # 'Сәлем!'
detect_script("Qazaqstan — Қазақстан")     # <Script.MIXED: 'mixed'>
```

## CLI usage

```bash
qaz "Сәлем, әлем!"                 # auto-detect -> Sälem, älem!
qaz --to cyrillic "Salem, alem!"   # force reverse
qaz --scheme ascii "Шымкент"       # -> Shymkent
echo "Қазақстан" | qaz             # read from stdin
```

## Development

```bash
pip install -e ".[dev]"
ruff check .
pytest -q
```

## License

MIT
