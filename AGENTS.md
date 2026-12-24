# AGENTS.md — flext-tap-ldif

Law: `~/.agents/rules/law.md`. Workspace contract: the branch-matched
[FLEXT root](https://github.com/flext-sh/flext/blob/0.12.0-dev/AGENTS.md)
(`../AGENTS.md` inside the workspace). This file holds only this package's facts.

**Package:** `flext_tap_ldif` · deps: `flext-core`, `flext-ldif`, `flext-meltano`,
`flext-observability`

## Overview

Singer **tap** (extractor) for LDIF-format data. Thin driver over `flext-meltano`
(ADR-006), delegating parsing to `flext-ldif`.

## Structure

```text
src/flext_tap_ldif/
├── tap.py            # FlextTapLdif(m.Meltano.SingerTapBase) — discover_streams() → EntriesStream
├── api.py cli.py     # FlextTapLdifService(FlextMeltanoTapServiceBase)
├── _utilities/       # entries_stream.py, processor.py, state_management.py (LDIF processing)
├── constants.py typings.py protocols.py models.py utilities.py   # AUTO-GENERATED facets
└── _models/
```

## Code Map

| Symbol                | Kind  | Location | Role                                                              |
| --------------------- | ----- | -------- | ----------------------------------------------------------------- |
| `FlextTapLdif`        | class | `tap.py` | `m.Meltano.SingerTapBase`; `discover_streams()` → `EntriesStream` |
| `FlextTapLdifService` | class | `api.py` | `FlextMeltanoTapServiceBase`                                      |

## Anti-Patterns / Gotchas

- The **active** entrypoint is `tap.py` (not a `.bak`). LDIF parsing is delegated to
  `flext-ldif`'s registry.

## Conventions (specific to this package)

- Config/settings canonical pattern: ADR-005 (SSOT) and ADR-024 (DI config contract).
- Codemod governance (ast-grep + make mod): ADR-014.

## Commands

```bash
make check
make test # tests/unit
```
