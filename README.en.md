# #OPENSOURCEWARE · Lutheran Institute · #opensourcesince1517

[Español](README.md) · **English** · [Live registry](https://lutheraninstitute.github.io/opensourceware/) · [SPEC](SPEC.md) · [History](HISTORY.md)

> *“I want to be the Unicode of #opensourceware.”* — Yael Méndez

## Manifesto

All of Yael Méndez's work is published in the open: code, films, voices, courses and the mark. “My nature is #opensourceware, and that's why I work in public.”

**MIT is the tip of the iceberg.** A license says what you may do with a work. Beneath it you need more: knowing *which* work it is, where it came from, who made it and what its fingerprint is. That is this registry.

## The registry: the Unicode of #opensourceware

Unicode doesn't own the letters: it gives each one **a stable number, for everyone**. Once a character is encoded, it is not moved or removed.

Here, every open work gets:

1. **an æ code**, stable (`æ+0000`, `æ+0001`, …), assigned once and never reassigned or reused;
2. **a manifest** (`registry/ae-XXXX.json`): name, kind, repository, authors, attribution and provenance with SHA-256 where known;
3. **its license**: recognized licenses by SPDX id (MIT, CC BY 4.0, GPL-3.0-or-later…).

The registry does not own the works. It only names them, for good.

| code | work | licenses |
| --- | --- | --- |
| `æ+0000` | OPENSOURCEWARE REGISTRY (this repository) | MIT · CC-BY-4.0 |
| `æ+0001` | æ dude, the mark · [ae-dude](https://github.com/LutheranInstitute/ae-dude) | MIT · CC-BY-4.0 |
| `æ+0002` | æ://motion_pictures film room · [molt-photos](https://github.com/LutheranInstitute/molt-photos) | GPL-3.0-or-later · CC-BY-SA-4.0 |
| `æ+0003` | film [#opensourcesince1517](https://lutheraninstitute.github.io/molt-photos/films/opensourcesince1517-es/) | CC-BY-4.0 · GPL-3.0-or-later (code) |
| `æ+0004` | [tiny-voca-latam](https://github.com/LutheranInstitute/tiny-voca-latam) | GPL-3.0-or-later |
| `æ+0300` | [Axioma](https://github.com/LutheranInstitute/axioma) · release evidence v0.2.6, v0.3.2 | Apache-2.0 |

Every entry is **provisional** with `approved_by_principal: false` until Yael approves it.

## How to register a work

1. Fork, then create `registry/ae-XXXX.json` with the next free code in the block for its kind (see [SPEC.md](SPEC.md)). Copy an existing entry as a template.
2. Add the matching row to `registry/registry.json`.
3. Use `"status": "provisional"` and `"approved_by_principal": false`.
4. Run `python3 tools/validate.py` and open a pull request. GitHub Actions runs the same validator.
5. **Yael approves.** *Evidence ≠ Authority*: evidence (the validator, hashes, agent review) informs; the human decides. The human is root. Only with that approval does an entry become `approved_by_principal: true` and, later, `stable`.

## The film

**#opensourcesince1517**: from 95 theses on a door to a license that adds freedoms (59.7 s, es-419, ES/EN captions).
<https://lutheraninstitute.github.io/molt-photos/films/opensourcesince1517-es/>

## Licenses

- Code (`tools/`, `index.html`, `.github/`): **MIT** ([LICENSE](LICENSE)).
- Documents and registry data (`README*`, `SPEC.md`, `HISTORY.md`, `LICENSE-DRAFT.md`, `schema/`, `registry/`): **CC BY 4.0** ([LICENSE-CONTENT.md](LICENSE-CONTENT.md)).
- æ dude favicon: CC BY 4.0, from [ae-dude](https://github.com/LutheranInstitute/ae-dude). Fonts: see [fonts/README.md](fonts/README.md).
- The own OPENSOURCEWARE license is a **draft, not for use yet**: [LICENSE-DRAFT.md](LICENSE-DRAFT.md). About #OPENSOURCEWARE: [OPENSOURCEWARE.md](OPENSOURCEWARE.md).

---
*Make something agents want.* · æ · #opensourceware · © 2026 Yael Méndez · Lutheran Institute (OPENSOURCEWARE)
