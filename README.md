<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

<p align="center">
  <img src="https://cloudcdn.pro/oxml/v1/logos/oxml.svg" alt="oxml-lsp logo" width="128" />
</p>

<h1 align="center">oxml-lsp</h1>

<p align="center">
  XML diagnostics — the analysis engine behind a language server, and a
  command-line front end for it. Powered by
  <a href="https://github.com/sebastienrousseau/oxml">oxml</a>, with zero
  <code>unsafe</code> code.
</p>

<p align="center">
  <a href="https://github.com/sebastienrousseau/oxml-lsp/actions"><img src="https://img.shields.io/github/actions/workflow/status/sebastienrousseau/oxml-lsp/ci.yml?style=for-the-badge&logo=github" alt="Build" height="28" /></a>
  <a href="https://crates.io/crates/oxml-lsp"><img src="https://img.shields.io/crates/v/oxml-lsp.svg?style=for-the-badge&color=fc8d62&logo=rust" alt="Registry" height="28" /></a>
  <a href="https://docs.rs/oxml-lsp"><img src="https://img.shields.io/badge/docs.rs-oxml--lsp-66c2a5?style=for-the-badge&labelColor=555555&logo=docs.rs" alt="Docs" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/sebastienrousseau/oxml-lsp"><img src="https://img.shields.io/ossf-scorecard/github.com/sebastienrousseau/oxml-lsp?style=for-the-badge&label=OpenSSF%20Scorecard&logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="https://www.bestpractices.dev/projects/14313"><img src="https://img.shields.io/cii/level/14313?style=for-the-badge&label=OpenSSF%20Best%20Practices&logo=openssf" alt="OpenSSF Best Practices" height="28" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0%20OR%20MIT-blue.svg?style=for-the-badge" alt="License: Apache-2.0 OR MIT" height="28" /></a>
  <a href="#requirements"><img src="https://img.shields.io/badge/rust-1.89.0%2B-93450a.svg?style=for-the-badge&logo=rust" alt="Rust 1.89.0 or later" height="28" /></a>
</p>

<p align="center">
  <img src="https://cloudcdn.pro/oxml-lsp/v1/images/demo-0.0.22.gif" alt="oxml-lsp printing its usage, reporting a mismatched closing tag in a file, then running the lint_a_document example" width="100%" />
</p>

---

## Contents

**Getting started**

- [Install](#install): Cargo, as a binary or a library
- [Requirements](#requirements): toolchain floor, platforms
- [Quick Start](#quick-start): lint a file in one line

**The oxml-lsp ecosystem**

- [The oxml-lsp ecosystem](#the-oxml-lsp-ecosystem): seven crates, one version

**Library reference**

- [Capabilities at a glance](#capabilities-at-a-glance): the current surface by theme
- [Ecosystem comparison](#ecosystem-comparison): and when to use `lemminx` instead
- [Benchmarks](#benchmarks): latency per document, which is what an editor feels
- [Features](#features): the library API, diagnostics, exit status, design
- [Configuration](#configuration): flags, and the limits that are not configurable
- [Examples](#examples): runnable, and run in CI

**Operational**

- [When not to use oxml-lsp](#when-not-to-use-oxml-lsp): limitations
- [Development](#development): the gate, fuzzing, CI
- [Security](#security): guarantees and compliance
- [Documentation](#documentation): all reference docs
- [Stability guarantees](#stability-guarantees): SemVer axis, output stability, minimum toolchain discipline
- [License](#license)

---

## Install

### As a Rust library

```toml
[dependencies]
oxml-lsp = "0.0.22"
```

### As a command-line tool and language server

```bash
cargo install oxml-lsp --version 0.0.22 --locked
```

Each release also carries static Linux binaries, macOS and Windows
binaries and Debian packages, from 0.0.23 on; see
[`pkg/`](https://github.com/sebastienrousseau/oxml-lsp/tree/main/pkg). From a checkout,
`make install PREFIX=/usr/local` installs the program with its manual
page and shell completions.

[Repology](https://repology.org/project/rust:oxml-lsp/versions) tracks which
distributions ship oxml-lsp.

---

## Requirements

- **Rust 1.89.0 or later** (`rust-version` in `Cargo.toml`). CI builds
  that floor on every change.
- **Platforms:** CI tests Linux, macOS and Windows.
- **No network, no system libraries.** The only dependencies are
  `oxml` and `oxml-json`.

Which Rust version does what:

| Toolchain | Version | Used for |
| :--- | :--- | :--- |
| Minimum | 1.89.0 (`rust-version` in `Cargo.toml`) | The oldest that builds this crate; the MSRV job in CI builds on exactly it |
| Development | 1.98.0 (`rust-toolchain.toml`) | Every other check, in CI and in `scripts/gate.sh` |
| Nightly | 2026-10-13 | Fuzzing and branch coverage only; never needed to build |

Raising the minimum is a breaking change and is listed in the CHANGELOG.

---

## Quick Start

```bash
$ oxml-lsp mismatched.xml
3:13: error: at byte 39: </hostname> closes <port> [not-well-formed]
```

```bash
$ oxml-lsp valid.xml
no diagnostics
```

Reads standard input when given no file, so it composes:

```bash
curl -s https://example.com/feed.xml | oxml-lsp
find . -name '*.xml' -print0 | xargs -0 -n1 oxml-lsp
```

---

## The oxml-lsp ecosystem

`oxml-lsp` is one member of the oxml family. All seven ship one
version number, in steps of 0.0.1.

| Component | Purpose | Use case |
| :--- | :--- | :--- |
| [`oxml`](https://github.com/sebastienrousseau/oxml) | The library: parser, tree, XPath 1.0 | Parse and query XML in Rust |
| [`xmlschema`](https://github.com/sebastienrousseau/xmlschema) | XSD validation | Check a document against a schema |
| [`oxml-cli`](https://github.com/sebastienrousseau/oxml-cli) | The command line | Query, format and validate from a shell |
| [`oxml-wasm`](https://github.com/sebastienrousseau/oxml-wasm) | WebAssembly bindings | Use oxml from JavaScript |
| [`oxml-mcp`](https://github.com/sebastienrousseau/oxml-mcp) | Model Context Protocol server | Give an agent XML tools |
| **`oxml-lsp`** | **This crate: diagnostics** | **Squiggles in an editor, a linter in CI** |
| [`oxml-json`](https://github.com/sebastienrousseau/oxml-json) | JSON support for the language server | The transport's JSON-RPC messages |

---

## Capabilities at a glance

| Area | Capability | Status |
| :--- | :--- | :--- |
| Library | `analyse(&str) -> Vec<Diagnostic>`, zero-based positions, LSP severities | Available |
| Command line | Lint a file or standard input; exit 0, 1 or 2 | Available |
| Language server | `initialize`, `shutdown`, `exit`, `textDocument/didOpen`, `didChange`, `didClose`, `publishDiagnostics` over stdio | Available, full-document sync |
| Diagnostics | `not-well-formed`, `duplicate-id`, `empty-element` | Available |
| Completion, hover, formatting, go-to-definition | | Not implemented, and not advertised |
| Schema validation | | Not implemented; see [ROADMAP.md](docs/ROADMAP.md) |

---

## Ecosystem comparison

| | Language | Diagnostics | Schema validation | LSP transport |
|---|---|---|---|---|
| **`oxml-lsp`** | Rust, no `unsafe` | ✅ well-formedness, duplicate attributes, empty elements | ✗ — use `oxml-cli validate` or `xmlschema` | ✅ diagnostics only |
| [`lemminx`](https://github.com/eclipse/lemminx) | Java | ✅ | ✅ XSD and DTD | ✅ |
| [`vscode-xml`](https://github.com/redhat-developer/vscode-xml) | Java (`lemminx` underneath) | ✅ | ✅ | ✅ |

The honest summary: `lemminx` remains the more complete server. It
validates against XSD and DTD, offers completion and hover, and has
years of editor integration behind it. This crate serves diagnostics
and says so in its capabilities rather than advertising more.

What it offers instead is a Rust dependency with no JVM, no `unsafe`,
and a linting pass fast enough to run on every keystroke — see
[Benchmarks](#benchmarks).

---

## Benchmarks

```bash
cargo bench --bench analyse
```

An editor calls `analyse()` on every keystroke, so the figure that
matters is not throughput on a large file but **latency on a small
one**. A language server that takes 20 ms to lint a 4 KB buffer feels
slow in a way that a batch parser doing the same work does not.

| Document | Time |
|---|---:|
| small, 10 entries | 0.017 ms |
| editor buffer, 200 entries (18 KB) | 0.31 ms |
| large, 5,000 entries (480 KB) | 9.2 ms |
| mid-edit, unclosed tag | 0.24 ms |
| not well-formed | 0.002 ms |

From one run on an Apple Silicon laptop that was **not** idle. These
describe the machine as much as the code; compare runs, not numbers.
See [oxml's BENCHMARKS.md](https://github.com/sebastienrousseau/oxml/blob/main/docs/BENCHMARKS.md)
for the method and the conditions a figure has to carry.

The benchmark earned its place: it is what found `analyse()` being
quadratic in the number of attributes, which cost 1,088 ms on a
document that now takes 9.5.

---

## Features

### Library API

```rust
use oxml_lsp::{Severity, analyse};

let diagnostics = analyse("<a><b></a>");
assert_eq!(diagnostics.len(), 1);

let d = &diagnostics[0];
assert_eq!(d.severity, Severity::Error);
assert_eq!(d.code, "not-well-formed");
// Positions are zero-based, as LSP requires.
assert_eq!(d.start.line, 0);
```

| Item | |
|---|---|
| `analyse(source) -> Vec<Diagnostic>` | Every diagnostic for a document |
| `Diagnostic` | `start`, `end`, `severity`, `message`, `code` |
| `Position` | `line`, `character` — **zero-based**, as LSP requires |
| `Severity` | `Error`, `Warning`, `Information`, `Hint` — numbered as LSP numbers them |

Both are shaped for the transport: positions are zero-based and
`Severity`'s discriminants are LSP's numbers, so the layer is a cast
rather than a conversion.

The command-line front end adds one to both before printing, because a
person counting lines starts at one.

### Diagnostics

**One well-formedness error per document.** A parse failure stops the
parse, and continuing past one produces cascades of diagnostics that
are all consequences of the first — an editor showing eleven squiggles
for one missing `>` is worse than one. A well-formed document is then
linted for duplicate ids and empty elements, and each can be reported
more than once.

Positions in the **library** are zero-based, as LSP requires. The
**command line** prints them one-based, because that is how a person
counts.

Either way the character offset is counted in characters, not bytes,
so a multi-byte character earlier on the line does not shift it.

| Code | Severity | Meaning |
|---|---|---|
| `not-well-formed` | Error | The document violates a well-formedness rule |
| `duplicate-id` | Warning | A second element reuses an `id` value |
| `empty-element` | Hint | A non-root element has no children and no attributes |

The code is stable and is what you match on. The message is
human-facing and may be reworded.

See [DIAGNOSTICS.md](docs/DIAGNOSTICS.md) for the reasoning and the
severities.

### Exit status

| Code | Meaning |
|---|---|
| 0 | No errors |
| 1 | At least one error |
| 2 | Could not read the file or standard input |

The distinction between 1 and 2 matters in a script: "this document has
a problem" and "you gave me a path that does not exist" need different
responses, and a tool that returns 1 for both makes `set -e` a
liability.

### Design

**The analysis is a library, not a binary.** `analyse()` takes a `&str`
and returns owned diagnostics. No I/O, no protocol, no global state —
so it is testable without an editor, and the CLI and the LSP transport
are both thin layers over the same function.

**No error recovery.** The parser stops at the first well-formedness
violation. Recovery means guessing what a malformed document meant, and
two implementations guessing differently is how an editor and a build
tool come to disagree about a file.

**Positions come from the parser's byte offsets.** `oxml` returns an
offset rather than a formatted message precisely so that a consumer can
turn it into whatever it needs — a line and column here, a caret
elsewhere, an LSP `Range` later.

---

## Configuration

There is no configuration file and no environment variable. The
command line takes one of:

| Invocation | Effect |
|---|---|
| `oxml-lsp FILE` | Lint `FILE` |
| `oxml-lsp` | Lint standard input |
| `oxml-lsp --stdio` | Run as a language server over stdio |
| `oxml-lsp --help` | Print usage |
| `oxml-lsp --version` | Print the version |
| `oxml-lsp --completions SHELL` | Print a completion script for `bash`, `zsh` or `fish` |
| `oxml-lsp --manpage` | Print the manual page |

The safety limits are fixed, not configurable: analysis uses oxml's
strict profile (8 MiB documents), and the transport caps headers at
8 KiB and message bodies at 16 MiB.

---

## Examples

[`examples/`](examples/) asserts its output, so the invocations in this
README fail CI when they stop being true.

| Example | What it shows |
|---|---|
| [`lint.sh`](examples/lint.sh) | Files, standard input, exit codes |
| [`library.rs`](examples/library.rs) | `analyse()` and every field of a `Diagnostic` |
| [`lint_a_document.rs`](examples/lint_a_document.rs) | What an editor integration calls: lint, then read the diagnostics |
| [`language_server.rs`](examples/language_server.rs) | Driving the language server over stdio without an editor |

---

## When not to use oxml-lsp

- **You want completion, hover or formatting.** It serves diagnostics
  and nothing else.
  Use `lemminx` (Java) or `vscode-xml`.
- **You need schema validation.** Use `oxml-cli validate` or
  `xmlschema` directly.
- **You need formatting.** `xmllint --format`.
- **You need every error, not the first.** There is no recovery.

---

## Development

```bash
./scripts/gate.sh
```

That runs everything CI runs, in the order that fails fastest: format,
clippy, tests, rustdoc, the `#![forbid(unsafe_code)]` check, the
examples, the 95% coverage floor and an MSRV build. It pins the
toolchain rather than trusting `rust-toolchain.toml`, because a
`RUSTUP_TOOLCHAIN` in the environment silently overrides that file and
a lint that exists in one release and not another then makes a green
local run and a red CI one.

The individual steps, if you want them one at a time:

```bash
cargo test --all-features
cargo clippy --all-targets --all-features -- -D warnings
cargo fmt --all --check
cargo bench --bench analyse
OXML_LSP="$PWD/target/release/oxml-lsp" ./examples/lint.sh
cargo run --example library
cargo run --example lint_a_document
```

CI runs the same set on Linux, macOS and Windows.

---

## Security

OpenSSF Scorecard runs on every push to `main` and weekly, and publishes
its score to the public service: the badge links to the full report.
The same results are kept as CI artifacts and as repository posture
findings in GitHub code scanning.

No network access. External entities never dereferenced, so a document
cannot make the linter read `/etc/passwd`. Entity expansion and
recursion bounded. Analysis uses the strict core profile, including an
8 MiB document limit. LSP headers are capped at 8 KiB and message bodies
at 16 MiB before body allocation. `#![forbid(unsafe_code)]`.

See
<https://github.com/sebastienrousseau/oxml/blob/main/docs/SECURITY-MODEL.md>.

Report vulnerabilities according to [`SECURITY.md`](SECURITY.md).

---

## Documentation

- [API documentation](https://docs.rs/oxml-lsp)
- [User guide](https://oxmllib.com/lsp/): the language server chapter
  of the oxml family manual at oxmllib.com
- [DIAGNOSTICS.md](https://github.com/sebastienrousseau/oxml-lsp/blob/main/docs/DIAGNOSTICS.md)
- [POSITIONS.md](https://github.com/sebastienrousseau/oxml-lsp/blob/main/docs/POSITIONS.md)
- [FAQ.md](https://github.com/sebastienrousseau/oxml-lsp/blob/main/docs/FAQ.md)
- [ARCHITECTURE.md](https://github.com/sebastienrousseau/oxml-lsp/blob/main/docs/ARCHITECTURE.md)
- [ROADMAP.md](https://github.com/sebastienrousseau/oxml-lsp/blob/main/docs/ROADMAP.md)
- [CHANGELOG.md](https://github.com/sebastienrousseau/oxml-lsp/blob/main/CHANGELOG.md)
- [CONTRIBUTING.md](https://github.com/sebastienrousseau/oxml-lsp/blob/main/CONTRIBUTING.md)
- [SECURITY.md](https://github.com/sebastienrousseau/oxml-lsp/blob/main/SECURITY.md)
- [Dependencies](https://github.com/sebastienrousseau/oxml-lsp/blob/main/docs/DEPENDENCIES.md): what each one is for
- [Migration](https://github.com/sebastienrousseau/oxml-lsp/blob/main/docs/MIGRATION.md)
- [Implementation plan](https://github.com/sebastienrousseau/oxml/blob/main/docs/IMPLEMENTATION-PLAN.md): one plan for the oxml family

---

## Stability guarantees

- **Versioning.** Releases advance in `0.0.1` steps along `0.0.x`, in
  lockstep with the rest of the oxml family. Under SemVer a `0.0.x`
  release may change the public API; the [CHANGELOG](CHANGELOG.md)
  records what each release changed.
- **Diagnostic codes are stable; messages are not.** Match on `code`
  (`not-well-formed`, `duplicate-id`, `empty-element`). The `message`
  is for people and may be reworded in any release.
- **Positions.** The library reports zero-based positions in Unicode
  scalar values; the transport sends zero-based UTF-16 ranges. See
  [POSITIONS.md](docs/POSITIONS.md).
- **Exit status.** 0, 1 and 2 keep the meanings in
  [Exit status](#exit-status).
- **Minimum toolchain.** Rust 1.89.0, built by the MSRV job in CI.
  Across the oxml family, raising it is a breaking change and appears
  in the changelog.

---

## License

Licensed under either of Apache-2.0 ([LICENSE-APACHE](LICENSE-APACHE))
or MIT ([LICENSE-MIT](LICENSE-MIT)), at your option.

### Acknowledgements

`oxml-lsp` exists because of work that came before it:

- **[lemminx](https://github.com/eclipse/lemminx)** — the XML language
  server this one is measured against, and the reference for what an
  editor integration should offer.
- **[Microsoft](https://microsoft.github.io/language-server-protocol/)**
  — for the Language Server Protocol specification.
- **[lxml](https://lxml.de/)** and
  **[libxml2](https://gitlab.gnome.org/GNOME/libxml2)** — decades of
  hard-won correctness, and the yardstick for behaviour.
