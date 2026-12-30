// SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
// SPDX-License-Identifier: Apache-2.0 OR MIT

//! What the `oxml-lsp` command line accepts, defined once.

use crate::command_line::{COMPLETIONS, HELP, MANPAGE, Opt, Spec, VERSION};

/// Run as a language server.
pub const STDIO: Opt = Opt {
    short: None,
    long: "stdio",
    value: "",
    choices: &[],
    help: "Run as a language server over standard input and output",
};

/// The command line. The help text, the manpage and the completions
/// are written from this, and `main` reads its options from it.
pub const SPEC: Spec = Spec {
    name: "oxml-lsp",
    about: "XML diagnostics",
    version: env!("CARGO_PKG_VERSION"),
    usage: &["oxml-lsp [FILE]", "oxml-lsp --stdio"],
    commands: &[],
    options: &[STDIO, HELP, VERSION, COMPLETIONS, MANPAGE],
    sections: &[
        (
            "INPUT",
            "Reads standard input when no file is given.\n\
             \n\
             --stdio is the mode an editor starts; it speaks the Language\n\
             Server Protocol and is not useful from a terminal.",
        ),
        (
            "EXIT STATUS",
            "0   no errors\n\
             1   at least one error\n\
             2   a usage or I/O error",
        ),
    ],
};
