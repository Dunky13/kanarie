# Findings

Every app has its own folder below [findings/](../findings), with one file per version from which a finding holds:

```
findings/t3-code/0.json                              from the first version
findings/t3-code/0.1.11-nightly.20261117.4814.json   from that build onward
findings/t3-code/NOTES.md                            optional: why the files differ
```

A file is named after the first version it applies to and stays valid until a file with a higher version exists, so a range of versions needs one file and no end. Add a file only when something changed: the opt-out, the default, or what is collected. Each file is complete on its own; nothing is inherited from the file before it. An item belongs to one folder, and every folder starts with `0.json`, so no installed version is left without a finding.

Versions are compared the way people read them: `1.10` is after `1.9`, a leading `v` is ignored, `3.0.0_1` is after `3.0.0`, and a pre-release such as `0.1.11-nightly.20261117.4814`, `2.0-beta.3` or `1.0-rc.1` is before its release and after the release before it. Sometimes the installed version does not say which file applies: it cannot be read at all, it is a pre-release on another channel than a file's (`0.1.11-rc.1` against `0.1.11-nightly.20261117.4814`: nothing says which was built first), it, or a file's version, ends in a dash and a number (`1.2.0-1` is a pre-release of `1.2.0` for npm and a later build elsewhere), or its numbers are followed by a word that is not a usual pre-release name such as `beta`, `rc` or `nightly` (`9.9p2` is a patch level of `9.9`, and `5.4.0-0ubuntu1` a packager's build of `5.4.0`). For a dash number the app reads the versions both ways, and for such a word it also counts the file for exactly that release. When the answers differ, or in the first two cases, it judges every finding that might hold and shows the strictest result, with a note.

Each file is one finding. It matches one or more item IDs:

| Prefix | Example |
| --- | --- |
| `app:` bundle identifier | `app:com.microsoft.VSCode` |
| `brew:` formula | `brew:gh` (`brew:homebrew` is Homebrew itself, `brew:homebrew-usr-local` the install in `/usr/local`) |
| `cask:` command-line cask | `cask:codex` |
| `bin:` command in `~/.local/bin` | `bin:claude` |
| `npm:` package | `npm:next` |
| `ext:` extension, lower case | `ext:ms-python.python` |

```json
{
  "match": ["brew:example"],
  "name": "Example CLI",
  "telemetry": "opt-out",
  "summary": "Sends anonymous usage events unless disabled.",
  "policyURL": "https://example.com/privacy",
  "optOut": {
    "instructions": "Set the variable in your shell profile.",
    "command": "export EXAMPLE_TELEMETRY=0",
    "url": "https://example.com/docs/telemetry"
  },
  "disabledWhen": [{ "env": "EXAMPLE_TELEMETRY", "equals": "0" }],
  "sources": ["https://example.com/docs/telemetry"]
}
```

`telemetry` is `none`, `opt-in`, `opt-out` or `forced`. `disabledWhen` and `enabledWhen` are lists of checks; one matching check is enough. On an opt-out rule, `enabledWhen` lists switches that force telemetry on, and a match there wins over `disabledWhen`. For a product with several switches that must all be off, `disabledWhenAll` is a list of groups of checks: it counts as off when every group has a matching check, for example `[[{ "json": "~/a.json", "key": "metrics", "equals": "false" }], [{ "json": "~/a.json", "key": "crashes", "equals": "false" }]]`. Apps before 0.1.7 ignore it. A check reads one value:

- `{ "env": "NAME", "equals": "0" }`: a variable in your login shell. Without `equals`, any non-empty value matches. `{ "env": "NAME", "notIn": ["0", "false"] }` matches when the variable is set to anything else, ignoring case and surrounding spaces.
- `{ "defaults": "bundle.id", "key": "name", "equals": "0" }`: a macOS preference. Booleans read as `1` and `0`.
- `{ "json": "~/path/settings.json", "key": "a.b", "equals": "false" }`: a value in a JSON or JSONC file. Booleans read as `true` and `false`.
- `{ "file": "~/path/config", "contains": "text" }`: text in a file. Lines commented out with `#`, `//` or `;` are ignored.

File paths must start with `~/` or a Homebrew prefix. Checks cannot run commands, by design: a finding's `command` only runs when you choose **Run** and confirm it. In an extension rule, a path below `~/Library/Application Support/Code/` is read from each editor that has the extension.

A `command` is one line, and it should make the change permanent: `echo 'export NAME=1' >> ~/.zshrc`, not `export NAME=1`.

Found a wrong or missing finding? Use **Submit a Finding…** (**Suggest a Correction…** for a finding, **Edit or Submit…** for an AI lookup) on the item in the app (removed items stay in the list for this), or select several items (or all of them) and use **Submit Findings…** to send the AI lookups not sent before in one issue, or open a pull request with a source. `swift test` validates every file.

## Submitting from the app

The form starts from the item's AI lookup or current finding, or empty, and can be edited by hand. It only lets you continue with a finding that passes the checks every curated finding passes. Then the app:

1. reads the finding's checks on your Mac and notes whether each one matches, never the value it read. For an extension the note names each editor that has it, so the issue shows which of those editors you use. For checks that came from an AI lookup this is shown in the form only and left out of the issue, because whatever the lookup read chose those checks,
2. fetches the pages you cite and looks for the variable and setting names on them, word for word. A name that no cited page mentions is shown before you continue, because an invented name is the main risk of an AI lookup. A name counts only as a whole, not as part of a longer one. Only links over HTTPS on its standard port, to a name that resolves to public addresses, are fetched: a link to this Mac or to a private or local network address, or one that redirects there, is skipped. A name server that changes its answer between the check and the fetch can still make the app open a connection to a private address, but no request is sent over it, because nothing there holds a certificate for that name,
3. opens a prefilled issue in this repository in your browser. Nothing is sent until you submit it there with your own GitHub account, and the issue is public.

A submission is a proposal. It reaches other users only after the maintainer has reviewed it and merged it below `findings/`, where the index gets signed. A workflow turns each issue titled "Finding: " or "Findings: " into a draft pull request that closes it, with the index unsigned, because pull requests never get a signing key. Merging it publishes it: on `main`, CI runs the tests and then signs the index with a findings key that only `main` can use. For the maintainer, accepting is one command, `scripts/accept-finding.py <issue number>...`: it writes the findings from those issues to their files, runs the tests and shows the change. Only after a yes at the terminal does it sign the index and open a pull request that closes the issues when it is merged (for one issue it takes over the workflow's draft and marks it ready), because a signed index is what the app trusts, wherever it is found. It takes only the JSON block and a file name of the expected form from an issue. It refuses a finding that would silently replace another, a field that no finding has, text with invisible characters, and anything but plain ASCII in identifiers, links, commands and checks. Whether the vendor really stops collecting when the switch is set cannot be checked automatically; that is what the sources and the review are for.

The app only accepts downloaded findings that match `findings/index.json`, the list of every file with its SHA-256, and only when that list is signed with the same key as app updates or with the findings key. After a merge to `main` that changed `findings/`, CI signs with the findings key, kept as a secret of the `findings-signing` environment; locally, the maintainer runs `scripts/sign-findings.sh` with the update key (`scripts/accept-finding.py` does it for submitted findings). Until then the app keeps the findings it already has. Apps before 0.1.6 only know the update key, so they keep their findings until they update. Every signing gives the index a higher serial number, and the app never goes back to a lower one.

