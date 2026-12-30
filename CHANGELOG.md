# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- **The command line documents itself.** `oxml-lsp --completions bash|zsh|fish`
  writes a completion script and `oxml-lsp --manpage` a manual page. Both
  come from the one definition the help text is written from.
- **Releases carry programs.** Static Linux binaries (x86-64 and ARM64),
  macOS and Windows binaries, Debian packages, and recipes for Homebrew,
  Arch, Nix and RPM, all under the release's checksums and provenance.
- `make install` and `make uninstall`, honouring `PREFIX` and `DESTDIR`.
- `oxml-lsp --version` and `-V`.
- CI checks that two builds give the same bytes, that no API break goes
  unannounced, that the README's install and Quick Start run, that links
  resolve, and that the development container builds and opens in under a
  minute. `scripts/gate.sh` runs all but the container.
- `scripts/dependency-gate.py`: the set of third-party crates, actions,
  images and tools can only shrink.

### Changed

- **The documentation moved from `doc/` to `docs/`.** A link to a file
  under `doc/` on GitHub needs the new path.
- Updated `taiki-e/install-action` 2.91.10 and
  `github/codeql-action` 4.39.7.
- The README's images are served from cloudcdn.pro.

## [0.0.22] - 2026-12-09

### Changed

- Depends on the published oxml and oxml-json 0.0.22 (`=0.0.22`), the family's
  release this crate ships with. oxml 0.0.22 fixes GHSA-jxm2-mmgm-ggm5:
  the streaming reader held memory in proportion to the number of
  distinct names in a document.

## [0.0.21] - 2026-12-08

### Added

- **Repository files for contributors and verifiers:** `AGENTS.md`,
  `SUPPORT.md`, `DEVELOPMENT.md`, `.editorconfig`, a local-only
  pre-commit config, a dev container, `KEYS.asc` with the signing keys'
  fingerprints, and `doc/VERIFYING.md`, whose tag, checksum and
  provenance steps were run against v0.0.20. `SECURITY.md` states the
  support period.
- **REUSE-style licensing:** `LICENSES/` holds both licence texts,
  every Rust, Python and shell file carries an SPDX header, and
  `scripts/check-spdx.py` enforces both in the gate and CI.

### Changed

- Depends on the published oxml and oxml-json 0.0.21 (`=0.0.21`), the family's
  release this crate ships with. oxml 0.0.21 fixes GHSA-ccjf-58vf-f66c
  (CVE pending): denial of service through `<!ATTLIST>` defaults,
  quadratic entity expansion and deep serialisation.
- The ClusterFuzzLite base image moves to its current digest.
- `.github/allowed_signers` trusts the CachyOS workstation's ED25519
  key (`SHA256:6ikFVl77+EMgfPWWJIlHX5RFh3JMONgPABu/dT6nir8`), and every
  entry names the GitHub noreply address. Earlier tags still verify.

## [0.0.20] - 2026-12-05

### Added

- **Fuzzing on every pull request.** ClusterFuzzLite builds the fuzz
  targets from `.clusterfuzzlite/` and fuzzes the code a pull request
  changes for five minutes, starting from the tracked seeds.
- **The gate replays the fuzz seeds.** `make fuzz-replay`, also a step
  of `scripts/gate.sh`, runs every tracked seed through its target on
  the stable toolchain, without cargo-fuzz, so an input that once
  found a bug stays checked.

### Changed

- Depends on the published oxml 0.0.20 and oxml-json 0.0.20
  (`=0.0.20`), the family's release this crate ships with.
- The ClusterFuzzLite base image moves to its current digest.

## [0.0.19] - 2026-12-03

### Changed

- **No personal email address.** Security and conduct reports go
  through GitHub's private vulnerability reporting, and the Cargo
  `authors` field and SPDX headers name the GitHub noreply address.
  `.github/allowed_signers` keeps the original key's principal, so the
  0.0.17 tags still verify.
- **Provenance on the release page.** Each GitHub release attaches the
  build's SLSA attestation as `oxml-lsp-<version>.sigstore.json` (check it
  with `gh attestation verify <file> --bundle`) and its in-toto envelope
  as `oxml-lsp-<version>.intoto.jsonl`. The Checksums block lists every
  attached asset; it used to leave out the `.sha256` file.
- **Scorecard can read branch protection.** The Scorecard analysis uses
  a read-only `SCORECARD_TOKEN` when the secret is set, so the
  Branch-Protection check no longer ends in an internal error.
- **CI on the latest actions and tools.** Every pinned action and
  CI-installed tool moves to its latest release (codeql-action 4.39.5,
  install-action 2.90.12, cargo-deny-action 2.1.5, cargo-audit 0.23.0,
  cargo-llvm-cov 0.9.2 and others), the same in every family repository.
- **Built on the family's 0.0.19.** The `oxml` and `oxml-json` pins move
  from `=0.0.18` to `=0.0.19`, published on crates.io, so every
  member of the suite ships the same version.

## [0.0.18] - 2026-12-02

### Added

- **Markdown lint.** markdownlint-cli2 runs in CI (`markdown` job), in
  `scripts/gate.sh` and as `make markdown`, with the rule exceptions
  and their reasons in `.markdownlint-cli2.jsonc` (ADR 0001). The first
  run found no issue.
- **Decision records** in `doc/adr/`, starting with the Markdown lint
  dependency and Scorecard publication. `CONTRIBUTING.md` states that a
  new dependency needs the maintainer's approval, recorded there.

### Changed

- **Release tags may be signed with the maintainer's Secretive key.**
  `.github/allowed_signers` lists it beside the original ED25519 key,
  and the trust test proves an ECDSA signer verifies.
- **The OpenSSF Scorecard score is published again.** The workflow uses
  `ossf/scorecard-action` pinned by commit SHA in a job that passes the
  publishing service's checks; the README shows the template's score
  badge (ADR 0002).
- **The README links the family manual** at
  <https://oxmllib.com/lsp/>.

- **Built on the family's 0.0.18.** The `oxml` and `oxml-json` pins move
  from `=0.0.17` to `=0.0.18`, published on crates.io, so every
  member of the suite ships the same version.

### Fixed

- The README's Security section and badge described an unpublished
  Scorecard scan; they now match the publishing workflow.

## [0.0.17] - 2026-12-02

### Changed

- **Family version re-synchronised at 0.0.17.** The oxml family had
  drifted between 0.0.13 and 0.0.16; every member now ships 0.0.17.
  oxml-lsp moves from 0.0.14 to 0.0.17, and 0.0.15 and 0.0.16 are not
  published, on the maintainer's authorization.
- **Sibling pins at 0.0.17.** `oxml = "=0.0.17"` and
  `oxml-json = "=0.0.17"`, the published family release, with both
  lockfiles regenerated from the registry.
- **CI action updates.** `github/codeql-action` 4.39.1 to 4.39.3,
  `taiki-e/install-action` 2.88.0 to 2.90.10,
  `EmbarkStudios/cargo-deny-action` 2.1.1 to 2.1.4.
- **README follows the repository template.** New Requirements,
  Capabilities at a glance, Features, Configuration and Stability
  guarantees sections; the FAQ moves to `doc/FAQ.md`; new
  `doc/ARCHITECTURE.md`; issue and pull request templates.

### Fixed

- **Diagnostics documentation.** `doc/DIAGNOSTICS.md` and the README
  said only `not-well-formed` exists and a document gets at most one
  diagnostic. They now list `duplicate-id` (Warning) and
  `empty-element` (Hint) as well.
- **Action-pin policy tests.** `test-fuzz-license-policy.py` and
  `test-scorecard-policy.py` check that an action is pinned to a full
  commit SHA rather than to one revision, so a Dependabot bump no
  longer fails them.

### Added

- **Complexity ceilings in CI.** `scripts/check-complexity.py` (oxml's
  ratchet, measured with `rust-code-analysis-cli` 0.0.25) against
  `complexity-baseline.tsv`, which records the one existing offender;
  clippy also enforces cognitive complexity 15 and 60 lines.
- **README template check.** `scripts/check-readme.py` fails CI on a
  missing, extra or reordered level-2 heading or an unresolved
  template variable.

## [0.0.14] - 2026-11-01

### Changed

- **Upgrade to `oxml` 0.0.13 and `oxml-json` 0.0.13.** Pin `oxml = "=0.0.13"`
  and `oxml-json = "=0.0.13"` across root and fuzz lockfiles.
- **Ecosystem release cycle v0.0.14.** Align package and fuzz harness
  metadata at `0.0.14` across the `oxml` suite.

## [0.0.13] - 2026-10-31

### Security

- **Dual-lockfile security auditing.** Enforce `cargo audit --deny warnings`
  across both `Cargo.lock` and `fuzz/Cargo.lock` in
  `.github/workflows/security.yml`.

### Changed

- **Upgrade to `oxml-json` 0.0.12.** Lock `oxml-json = "=0.0.12"` across
  root and fuzz lockfiles.
- **Ecosystem release cycle v0.0.13.** Align package and fuzz harness
  metadata at `0.0.13` across the `oxml` suite.

## [0.0.12] - 2026-10-31

### Changed

- **Upgrade to `oxml` 0.0.12.** Align package and fuzz harness metadata
  at `0.0.12` and refresh root and fuzz lockfiles.
- **Automated GitHub release pipeline.** Add the `release-page` workflow
  job to verify the published crates.io archive, generate CycloneDX SBOMs
  and SHA-256 checksums, and attach SLSA build provenance attestations.
- **Scorecard pull-request SARIF parity.** Normalize `pull_request`
  Scorecard SARIF output so `supply-chain/branch-protection` and
  `supply-chain/online-scm` configurations are always reported.
- **CI and release action updates.** Advance `Swatinem/rust-cache` to
  v2.9.3, `taiki-e/install-action` to v2.88.0, `github/codeql-action` to
  v4.39.1, and `rust-lang/crates-io-auth-action` to v1.0.6.

## [0.0.11] - 2026-10-17

### Changed

- Pin Scorecard execution by verified container digest and disable public
  results publication. Retain SARIF artifacts, categorize posture findings
  in GitHub code scanning, and display workflow status instead of a score.

- Permit NCSA only for libfuzzer-sys 0.4.13 in the fuzz workspace;
  retain the root license policy and check both graphs in CI.
- Require an annotated tag signed by the approved public key, with the
  exact project/version subject, and use crates.io Trusted Publishing
  instead of a stored publishing token. Registry configuration still
  requires independent confirmation before tagging.

- Align unpublished harnesses at 0.0.11 and match example coverage to
  exact source paths, with negative regression contracts in local/CI gates.
- Wait for all actual release prerequisites before compiling, propagate
  publication failures and keep the laptop helper dry-run-only.

- Reject requests after shutdown with InvalidRequest and ignore document
  notifications until exit, as required by the LSP lifecycle contract.
- Reject structured/boolean request IDs before cloning or echoing them,
  retaining string, number and null identifiers.
- Convert diagnostic ranges to UTF-16 at the stdio boundary while
  preserving the native Unicode scalar API and diagnostic order.
- Bound LSP headers at 8 KiB and bodies at 16 MiB before allocation.
- Stop CLI file/stdin reads at the 8 MiB source budget without waiting
  for an oversized stream to close.
- Use the bounded, lexically strict JSON parser from oxml-json 0.0.11.
- Keep the laptop release helper dry-run-only and enforce it in CI.

- Apply explicit untrusted-document resource limits at the application
  boundary; query frontends also use per-call XPath evaluation budgets.

- Align the publishable package and family dependencies at 0.0.11,
  refresh root/fuzz lockfiles, and retain Rust 1.89.0 as the minimum.
- Validate closed issue/dependency changes against current sources and
  use pinned compiler, coverage, fuzz and audit tools in CI.

- **Breaking: the MSRV is now Rust 1.89.0** (was 1.86.0), one floor
  shared with the maintainer's other Rust crates.
- **The MSRV job checks its toolchain first.** It already set
  `RUSTUP_TOOLCHAIN`; it now also asserts `rustc --version` before
  building.

## [0.0.10] - 2026-10-05

### Changed

- **Upgrade to `oxml` 0.0.10.** Duplicate `xmlns` declarations and a
  `<?xml-stylesheet ...?>` impersonating the XML declaration are now
  diagnosed as the parser reports them.
- **Ecosystem release cycle v0.0.10.** Begin next iteration cycle across the
  entire lockstep suite.
- **Documentation migration.** Migrated website and rendered manual to
  `oxmllib.com/lsp` (`oxmllib.github.io`) using the Lucid SSG theme.

## [0.0.9] - 2026-10-04

### Changed

- **Upgrade to `oxml` 0.0.9 and `oxml-json` 0.0.9.** Accelerated XML parsing
  via chunked SWAR scanning and generational arena slot recycling.

## [0.0.8] - 2026-08-29

### Added

- **It speaks the Language Server Protocol.** `lsp::serve` reads and
  writes JSON-RPC over stdio with `Content-Length` framing, handling
  `initialize`, `shutdown`, `exit`, `textDocument/didOpen`,
  `didChange`, `didClose` and `publishDiagnostics`. Until now the
  crate was named for a protocol it did not speak, and said so.

  `Content-Length` counts **bytes**, not characters. A document
  containing an emoji makes the two differ, and a client that counts
  characters desynchronises the stream on its first such message;
  there is a test for exactly that. Sync is full-document
  (`textDocumentSync: 1`), which is correct before it is fast.

  `serve` is generic over its two ends, so it is driven from a buffer
  in tests rather than from a spawned process.

- A fuzz target over `analyse`, run for 300 seconds on every pull
  request, and a TESTING document describing what is checked and how.

### Changed

- JSON is now parsed by `oxml-json` rather than a private copy, so the
  MCP server and the language server cannot disagree about what a
  number means.

### Fixed

- The README and roadmap described the transport as forthcoming after
  it had shipped -- including an FAQ entry explaining why the crate
  was not a language server. Documentation that describes shipped work
  as pending is worse than none.

### Security

- Branch coverage measured and gated, CodeQL added, the Developer
  Certificate of Origin adopted and enforced, and Scorecard results
  kept out of code scanning.

## [0.0.7] - 2026-08-28

### Added

- **Benchmarks.** `analyse()` runs on every keystroke in an editor, so
  the figure that matters is latency on a small buffer rather than
  throughput on a large file. The benchmark earned its place
  immediately: it is what found `analyse()` being quadratic in the
  number of attributes, which cost 1,088 ms on a document that now
  takes 9.5.

- A **gate script** (`./scripts/gate.sh`) running everything CI runs,
  and a **publish script** running the same checks a release does.

- An **Examples** job in CI. `examples/lint.sh` asserts its output and
  says so in its own header, and the README said the invocations in it
  "fail CI when they stop being true" -- but nothing ran them.

### Changed

- Built on oxml 0.0.7, which reads a document from any `BufRead`. The
  suite ships one version number across all six crates.

- The README now follows the same shape as the rest of the suite, and
  gained the Benchmarks, Ecosystem comparison, Documentation and
  Acknowledgements sections it lacked. The comparison says plainly
  that `lemminx` is what to use if you want a working XML language
  server today.

### Removed

- `criterion` from dev-dependencies. Nothing referenced it -- the
  benchmark is `harness = false` and times with `Instant` -- and it
  cost about a minute of compilation on every `cargo bench`.

## [0.0.6] - 2026-08-26

### Changed

- Built on oxml 0.0.6 and xmlschema 0.0.6. The suite ships one version
  number across all six crates.

  xmlschema 0.0.6 is the substantial half of this release: its W3C
  conformance pass rate moved from 71.7% to 95.6%, and its coverage of
  the suite -- the share of tests that produce an answer meaning
  anything -- from 27.0% to 87.6%. Schemas this crate previously read
  as valid, and did not enforce, are now either enforced or reported
  as unenforceable.

## [0.0.5] - 2026-08-24

### Changed

- Built on oxml 0.0.5, which completes `XPath` 1.0: all thirteen axes
  and all 27 functions.

  **One behaviour change reaches expressions passed through this
  crate.** A function name outside the specification's library, or a
  call with the wrong number of arguments, used to compile and evaluate
  to an empty node-set. Both are now compile errors, reported with an
  offset. `starts-with("abc")` answered `true` before, because the
  absent argument read as the empty string.

  Six functions that previously answered `""` now work:
  `substring-before`, `substring-after`, `translate`, `name`, `id` and
  `lang`. So do the `following`, `preceding` and `namespace` axes.

## [0.0.4] - 2026-08-24

### Added

- Rebuilt on oxml 0.0.4. No new surface here; the diagnostics come
  from the core parser, which gained a great deal of correctness.

## [0.0.3] - 2026-08-22

### Added

- Initial release. Language server for XML documents, powered by oxml
- Tracks the version line of the [`oxml`](https://github.com/sebastienrousseau/oxml)
  core, so a given version of any suite member is built and tested against
  the matching core.

[0.0.3]: https://github.com/sebastienrousseau/oxml-lsp/releases/tag/v0.0.3
