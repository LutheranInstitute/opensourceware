# #OPENSOURCEWARE · Lutheran Institute · #opensourcesince1517

**Español** · [English](README.en.md) · [Registro en vivo](https://lutheraninstitute.github.io/opensourceware/) · [SPEC](SPEC.md) · [Historia](HISTORY.md)

> *«Quiero ser el Unicode de #opensourceware».* — Yael Méndez

## Manifiesto

Todo el trabajo de Yael Méndez se publica en abierto: el código, las películas, las voces, los cursos y la marca. «Mi naturaleza es #opensourceware, por eso trabajo en público».

**MIT es la punta del iceberg.** Una licencia dice qué puedes hacer con una obra. Debajo hace falta algo más: saber *qué* obra es, de dónde viene, quién la hizo y con qué huella. Eso es este registro.

## El registro: el Unicode de #opensourceware

Unicode no es dueño de las letras: a cada una le da **un número estable, para todos**. Una vez codificado, un carácter no se mueve ni se quita.

Aquí, cada obra abierta recibe:

1. **un código æ** estable (`æ+0000`, `æ+0001`, …), asignado una vez y nunca reasignado ni reutilizado;
2. **un manifiesto** (`registry/ae-XXXX.json`): nombre, tipo, repositorio, autores, atribución y procedencia con SHA-256 cuando se conoce;
3. **su licencia**: licencias reconocidas por su identificador SPDX (MIT, CC BY 4.0, GPL-3.0-or-later…).

El registro no es dueño de las obras. Solo las nombra, para siempre.

| código | obra | licencias |
| --- | --- | --- |
| `æ+0000` | OPENSOURCEWARE REGISTRY (este repositorio) | MIT · CC-BY-4.0 |
| `æ+0001` | æ dude, la marca · [ae-dude](https://github.com/LutheranInstitute/ae-dude) | MIT · CC-BY-4.0 |
| `æ+0002` | sala æ://motion_pictures · [molt-photos](https://github.com/LutheranInstitute/molt-photos) | GPL-3.0-or-later · CC-BY-SA-4.0 |
| `æ+0003` | película [#opensourcesince1517](https://lutheraninstitute.github.io/molt-photos/films/opensourcesince1517-es/) | CC-BY-4.0 · GPL-3.0-or-later (código) |
| `æ+0004` | [tiny-voca-latam](https://github.com/LutheranInstitute/tiny-voca-latam) | GPL-3.0-or-later |
| `æ+0300` | [Axioma](https://github.com/LutheranInstitute/axioma) · evidencia de release v0.2.6, v0.3.2 | Apache-2.0 |

Todas las entradas están en estado **provisional** y con `approved_by_principal: false` hasta que Yael las apruebe.

## Cómo registrar una obra

1. Haz un fork y crea `registry/ae-XXXX.json` con el siguiente código libre del bloque que corresponde a su tipo (ver [SPEC.md](SPEC.md)). Copia una entrada existente como plantilla.
2. Agrega la misma fila a `registry/registry.json`.
3. Usa `"status": "provisional"` y `"approved_by_principal": false`.
4. Corre `python3 tools/validate.py` y abre un pull request. GitHub Actions corre el mismo validador.
5. **Yael aprueba.** *Evidence ≠ Authority*: la evidencia (validador, hashes, revisión de agentes) informa; la persona decide. El humano es la raíz. Solo con su aprobación una entrada pasa a `approved_by_principal: true` y, después, a `stable`.

## La película

**#opensourcesince1517**: de 95 tesis en una puerta a una licencia que suma libertades (59.7 s, es-419, subtítulos ES/EN).
<https://lutheraninstitute.github.io/molt-photos/films/opensourcesince1517-es/>

## Licencias

- Código (`tools/`, `index.html`, `.github/`): **MIT** ([LICENSE](LICENSE)).
- Documentos y datos del registro (`README*`, `SPEC.md`, `HISTORY.md`, `LICENSE-DRAFT.md`, `schema/`, `registry/`): **CC BY 4.0** ([LICENSE-CONTENT.md](LICENSE-CONTENT.md)).
- Favicon æ dude: CC BY 4.0, de [ae-dude](https://github.com/LutheranInstitute/ae-dude). Tipografías: ver [fonts/README.md](fonts/README.md).
- La licencia OPENSOURCEWARE propia es un **borrador** que no se debe usar todavía: [LICENSE-DRAFT.md](LICENSE-DRAFT.md). Sobre #OPENSOURCEWARE: [OPENSOURCEWARE.md](OPENSOURCEWARE.md).

---
*Make something agents want.* · æ · #opensourceware · © 2026 Yael Méndez · Lutheran Institute (OPENSOURCEWARE)
