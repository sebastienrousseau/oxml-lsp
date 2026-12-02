<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# FAQ

## Is it a language server?

Yes, since 0.0.8. It speaks LSP over stdio: `initialize`, `shutdown`,
`exit`, `textDocument/didOpen`, `didChange`, `didClose` and
`publishDiagnostics`, with `Content-Length` framing.

Sync is full-document rather than incremental, which is correct but
reparses on every keystroke; that is the next thing on the roadmap.
The linter and the library remain, and all three are thin layers over
the same `analyse()`.

## Can I use it in CI now?

Yes — that is the useful part today:

```yaml
- run: find . -name '*.xml' -print0 | xargs -0 -n1 oxml-lsp
```

Exits non-zero on the first malformed document.

## Why only one diagnostic for a malformed document?

Because the parser stops at the first well-formedness violation, and a
recovering parser produces cascades where every diagnostic after the
first is a consequence of it. One accurate diagnostic beats eleven
guesses. A well-formed document can get several: one per duplicate id
and one per empty element.

## How do I get diagnostics for schema violations?

Not from here yet. Use `oxml-cli validate schema.xsd doc.xml`.

## Are the positions LSP-compatible?

The stdio transport sends zero-based UTF-16 ranges, LSP's mandatory
default encoding, including for emoji and other non-BMP characters.
The native `Position` API continues to count Unicode scalar values;
the conversion is isolated at the transport boundary. `Severity` uses
LSP's numeric values directly.

## Does it fetch anything?

No. No network code, and external entities are never dereferenced.

## Which editors work with it?

Editors that can launch a stdio language server can use
`oxml-lsp --stdio` for diagnostics. Completion, hover and schema
validation are not advertised.
