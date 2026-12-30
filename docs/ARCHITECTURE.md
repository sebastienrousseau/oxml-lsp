<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Architecture

oxml-lsp is one pure function and two thin front ends over it.

```text
            oxml::parse_with(source, Limits::strict())
                              |
                 src/lib.rs   analyse(&str) -> Vec<Diagnostic>
                 /                                   \
   src/main.rs: command line             src/lsp.rs: language server
   file or stdin, one-based output,      Content-Length framing over stdio,
   exit 0 / 1 / 2                        JSON via oxml-json, UTF-16 ranges
                                         (src/lsp/positions.rs)
```

## Data

- **`Diagnostic`**: `start` and `end` (`Position`), `severity`,
  `message` (owned `String`) and `code` (`&'static str`). Owned, so a
  caller keeps it after the source is dropped.
- **`Position`**: zero-based `line` and `character`, the character
  counted in Unicode scalar values.
- **`Severity`**: discriminants are LSP's numbers (`Error = 1` to
  `Hint = 4`), so the transport casts rather than converts.
- **The server** stores no documents. It keeps two flags, `shutting_down`
  and `exited`. Sync is full-document, so every `didOpen` and
  `didChange` carries the whole text, which is analysed and dropped.

## `analyse()`

1. Parse with oxml's strict limits. A well-formedness error returns
   exactly one `not-well-formed` diagnostic; there is no recovery.
2. Otherwise lint the tree: `duplicate-id` (a `BTreeSet` of seen ids,
   so the pass is linear) and `empty-element`.
3. Positions for lint findings are recovered by searching the source,
   because the tree carries no spans, and only once a finding exists.

No I/O, no global state: the function is tested without an editor.

## The command line (`src/main.rs`)

Reads a file or standard input, bounded at 8 MiB before parsing,
prints diagnostics one-based, and exits 0 (no errors), 1 (an error) or
2 (could not read the input).

## The language server (`src/lsp.rs`)

`serve()` reads `Content-Length`-framed messages (headers capped at
8 KiB, bodies at 16 MiB before allocation), answers `initialize` with
full text-document sync and no other capability, and pushes
`textDocument/publishDiagnostics` after every `didOpen` and
`didChange`. A malformed message is answered with JSON-RPC `-32700`
rather than closing the stream. `src/lsp/positions.rs` converts the
native scalar positions to UTF-16 ranges at this boundary only.

## What is deliberately absent

Completion, hover, formatting and go-to-definition are not
implemented and not advertised: an editor that believes an
advertised capability stops offering its own fallback. See
[ROADMAP.md](ROADMAP.md) for the order of what comes next, and
[DIAGNOSTICS.md](DIAGNOSTICS.md) for why well-formedness stops at one
diagnostic.
