# OPENSOURCEWARE Registry · SPEC v0.1

> **BORRADOR · DRAFT.** This specification is a draft. It may change before v1.0, except for the stability rules in §3, which apply to every code from the day it is assigned.

Español resumido al final · Spanish summary at the end.

## 1. Purpose

The registry gives each open work by Yael Méndez and the Lutheran Institute a **stable code**, a **manifest** and its **license(s)**, the way Unicode gives each character a stable code point. The registry does not own the works; it names them.

The model is the Unicode Consortium's [Character Encoding Stability Policies](https://www.unicode.org/policies/stability_policy.html): “Once a character is encoded, it will not be moved or removed”, its name “will not be changed”, an outright error in a name is handled with a formal name alias, and formal aliases “will not be changed or removed”.

## 2. Codes

- A code is written `æ+XXXX`: the æ ligature (U+00E6), a plus sign, and **uppercase hexadecimal, 4 to 6 digits** (`æ+0000` … `æ+FFFFFF`). Regex: `^æ\+[0-9A-F]{4,6}$`.
- Leading zeros pad to at least four digits; `æ+0001` and `æ+00001` are not both allowed — use the shortest form with at least four digits.
- Entry files are named for the code without the ligature: `æ+00A1` → `registry/ae-00A1.json`.

## 3. Stability policy

1. **Assigned once.** A code is assigned by merging its entry into `main`.
2. **Never reassigned, never reused.** A code always refers to the same work. If a work goes away, its entry becomes `deprecated`; the code stays reserved forever.
3. **Never removed.** Entries are not deleted from the registry.
4. **The kind never changes.** A work registered as a `film` stays a `film`.
5. **Names.** While `provisional`, the formal name may be corrected. Once `stable`, the formal name never changes; a better or corrected name is added as an **alias**.
6. **Aliases only grow.** An alias, once added, is not changed or removed. The same holds for **release evidence**: a recorded release is never removed or rewritten; a later finding is a new release or a note in a new row.
7. **Status only moves forward:** `provisional` → `stable` → `deprecated` (or `provisional` → `deprecated`).
8. **Licenses already granted are never revoked.** An entry may record additional licenses; it never records the withdrawal of a freedom already granted under a recognized license.

`tools/validate.py --base <ref>` enforces rules 2–7 on every pull request.

## 4. Blocks

| range | block | kinds |
| --- | --- | --- |
| `æ+0000`–`æ+00FF` | **Founding block** — the registry, its marks and the founding works registered with it at genesis | any (normally `registry`, `mark`) |
| `æ+0100`–`æ+01FF` | Sites & salas | `site` |
| `æ+0200`–`æ+02FF` | Films & motion pictures | `film` |
| `æ+0300`–`æ+03FF` | Software & tools | `software` |
| `æ+0400`–`æ+04FF` | Models, voices & datasets | `model`, `dataset` |
| `æ+0500`–`æ+05FF` | Courses & teaching | `course` |
| `æ+0600`–`æ+06FF` | Documents & texts | `document` |
| `æ+0700`–`æ+FFFF` | Unallocated (reserved for future blocks) | — |

Kind `other` has no block yet; it is reserved for the founding block until one is allocated. The five genesis entries (`æ+0000`–`æ+0004`) sit in the founding block. From `æ+0100` on, the validator requires the kind to match its block. New blocks are allocated by amending this table; allocated ranges never shrink.

## 5. Manifest (entry) fields

JSON Schema: [`schema/ae.osw.entry-0.1.json`](schema/ae.osw.entry-0.1.json).

| field | required | meaning |
| --- | --- | --- |
| `$schema` | yes | `../schema/ae.osw.entry-0.1.json` |
| `code` | yes | `æ+XXXX` |
| `name` | yes | formal name (uppercase by convention, like Unicode character names) |
| `aliases` | no | other names; only grow |
| `kind` | yes | `registry` · `mark` · `site` · `film` · `software` · `model` · `dataset` · `course` · `document` · `other` |
| `summary` | no | `{ "es": …, "en": … }` |
| `repo` · `url` | no | source repository; where to see or use the work (https) |
| `licenses` | yes | list of `{ "spdx": SPDX id, "applies_to": what it covers }` |
| `authors` | yes | list of `{ name, role?, url? }` |
| `attribution` | yes | the attribution line to keep on reuse |
| `upstream` | no | works this one builds on, with their SPDX ids |
| `created` | yes | first publication date, `YYYY-MM-DD` (UTC) |
| `registered` | no | date the code was assigned |
| `status` | yes | `provisional` · `stable` · `deprecated` |
| `provenance` | yes | `{ repo, ref, commit (40-hex or null if self-referential), observed, files: [{ path, sha256, git_blob? }], note }` |
| `approved_by_principal` | yes | `true` only after Yael Méndez approves |
| `releases` | no | **release evidence**: one row per published release — `tag`, the exact `commit`, `published`, `prerelease`, `url`, a one-line `statement` (what the release claims), `evidence` (each `{kind: ci·receipt·review·hash, url, commit, result: pass·fail·partial, measured?, note?}`) and `open` (what it does **not** claim). Rows only grow; a recorded release is never rewritten (§3, enforced by `--base`). |
| `notes` | no | free text |

`registry/registry.json` is the index: the block table plus one row per entry (`code`, `name`, `kind`, `status`, `licenses`, `repo`, `url`, `file`, `approved_by_principal`), which must match the entry files exactly.

## 6. Governance

*Evidence ≠ Authority: supervision informs, the human decides.* Anyone (person or agent) may propose an entry by pull request. The validator and reviewers produce evidence. **The principal, Yael Méndez, decides**: only the principal sets `approved_by_principal: true`, and an entry can become `stable` only after that. `tools/validate.py` rejects `stable` without approval.

## 7. Versioning

This is `ae.osw.entry 0.1`. A later schema version may add fields; it will not change the meaning of a code or remove a field an existing entry relies on.

---

## Resumen en español

- **Código:** `æ+XXXX`, hexadecimal en mayúsculas, 4 a 6 dígitos. Se asigna una vez; **nunca se reasigna ni se reutiliza**; las entradas no se borran (se marcan `deprecated`).
- **Nombres:** mientras es `provisional` se puede corregir; ya `stable`, el nombre no cambia: se agrega un **alias**. Los alias solo crecen.
- **Estados:** `provisional` → `stable` → `deprecated`, nunca hacia atrás.
- **Bloques:** `æ+0000`–`æ+00FF` bloque fundacional (registro y marcas, y las obras fundadoras); desde `æ+0100`, por tipo (sitios, películas, software, modelos y datos, cursos, documentos).
- **Evidencia de release:** cada versión publicada queda con su commit exacto, las pruebas medidas sobre ese commit y lo que **no** promete. Solo crece; nunca se reescribe. La evidencia informa; Yael decide.
- **Gobierno:** cualquiera propone por pull request; la evidencia informa; **Yael decide** (`approved_by_principal`). Evidence ≠ Authority: el humano es la raíz.
- Es un **borrador** (v0.1); las reglas de estabilidad valen desde ya.
