<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Migration

## From `xmllint --noout`

| `xmllint` | `oxml-lsp` |
| :--- | :--- |
| `xmllint --noout f.xml` | `oxml-lsp f.xml` |
| `xmllint --noout - < f.xml` | `oxml-lsp < f.xml` |
| exits 1 on a document that is not well-formed | exits 1 |
| exits 1 or more, by cause, on other failures | exits 2 when the input cannot be read |
| reports several errors, after recovering from each | reports the first one: there is no error recovery |
| reads an external DTD or entity when told to | never opens another file or a socket |

A report is one line: `line:column: severity: message [code]`. Match on
the code; the message is for people and may be reworded. Two of the
codes, `duplicate-id` and `empty-element`, are for documents that are
well-formed, which `xmllint --noout` accepts without a word.

To validate against an XML Schema, use
[oxml-cli](https://github.com/sebastienrousseau/oxml-cli): this crate
does not read schemas.

## From another XML language server

Point the editor at `oxml-lsp --stdio`. It publishes diagnostics and
nothing else: no completion, hover, formatting or go-to-definition. If
you use those, keep the server you have.

## Between versions of oxml-lsp

| Upgrading from | What changes for you |
| :--- | :--- |
| 0.0.22 or older | `--version`, `--completions` and `--manpage` are new. A file with one of these names now needs a path: `oxml-lsp ./--version` |
| 0.0.10 or older | Rust 1.89.0 is the minimum (it was 1.86.0) |
| 0.0.7 or older | The language server exists: `oxml-lsp --stdio`. The one-shot command is unchanged |
