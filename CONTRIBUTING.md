# Contributing

## Build

Requires Xcode 16 or later.

```sh
swift test
scripts/build-app.sh            # ad-hoc signed app in build/
open "build/Kanarie.app"
```

Print the verdicts without the interface:

```sh
"build/Kanarie.app/Contents/MacOS/Kanarie" --list
```

## Release

`scripts/release.sh <version>` tests, builds, signs with a Developer ID, notarizes, staples, creates the GitHub release and updates `appcast.xml` and the Homebrew cask. It needs:

- a Developer ID Application certificate in the keychain,
- notarization credentials: `NOTARY_KEYCHAIN_PROFILE`, or `NOTARY_KEY_FILE` with `NOTARY_KEY_ID` and `NOTARY_ISSUER_ID`,
- the Sparkle EdDSA private key in the login keychain (or `SPARKLE_KEY_FILE`). Keep a backup: without it no update can be signed, and findings only by CI,
- the `gh` CLI, signed in.

Or let CI pick the version: Actions, Release, Run workflow, and choose `patch`, `minor` or `major`. It raises that part of the highest `vX.Y.Z` tag and runs the same script on `main`, with these secrets of the `release` environment: `DEVELOPER_ID_P12` (the certificate and its key, base64), `DEVELOPER_ID_P12_PASSWORD`, `NOTARY_KEY` (the contents of the `.p8`), `NOTARY_KEY_ID`, `NOTARY_ISSUER_ID` and `SPARKLE_PRIVATE_KEY` (the Sparkle key, not the findings key).

