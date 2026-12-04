<div align="center">

# Kanarie

<p><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/hero-dark.svg">
  <img src="docs/readme/hero-light.svg" width="760" alt="Arie, a yellow canary with a blue shield, on his perch. Arie hates the hum. No humming on this Mac.">
</picture></p>

<p>
<img src="docs/readme/badge-macos.svg" height="28" alt="macOS 15 or later">
<img src="docs/readme/badge-mit.svg" height="28" alt="MIT license">
<img src="docs/readme/badge-telemetry.svg" height="28" alt="Kanarie sends no telemetry">
</p>

<p>
<a href="https://github.com/Dunky13/kanarie/releases/latest"><img src="docs/readme/btn-download.svg" width="220" alt="Download for Mac"></a>
<a href="https://dunky13.github.io/kanarie/"><img src="docs/readme/btn-homepage.svg" width="150" alt="Homepage"></a>
<a href="findings/"><img src="docs/readme/btn-findings.svg" width="150" alt="Findings"></a>
</p>

**A free, open-source menu bar app for macOS.** It lists the software on your Mac, tells you which of it sends telemetry, and shows you how to switch that off.

<sub>Kanarie is Dutch for canary, as in the canary in a coal mine. Its canary is Arie, and he has a complaint.</sub>

</div>

<details>
<summary><b>Read Arie's complaint</b></summary>

> **Noise complaint**<br>
> **To:** whatever drones in the background<br>
> **From:** Arie, canary, in your menu bar<br>
> **About:** the hum
>
> I do not sing. Not for seed, not for company, not for anyone. But a hum in the background I cannot stand.
>
> So I keep an ear on this Mac. I go through your apps, Homebrew, the commands in `~/.local/bin`, your global npm and pnpm packages and your editor extensions, and I give each one a colour.
>
> I run in the background and start at login. When something new or updated may send telemetry, I send you a notification. Otherwise I keep my beak shut.
>
> Kanarie itself sends no telemetry. Obviously.
>
> Yours, crossly, Arie

</details>

<table>
  <tr>
    <td width="33%" valign="top" align="center">
      <img src="docs/readme/icon-listens.svg" width="56" alt=""><br>
      <b>Arie listens</b><br>
      Apps, Homebrew, commands in <code>~/.local/bin</code>, global npm and pnpm packages and editor extensions. Each gets a colour. He runs in the background and starts at login.
    </td>
    <td width="33%" valign="top" align="center">
      <img src="docs/readme/icon-points.svg" width="56" alt=""><br>
      <b>He points</b><br>
      When something sends telemetry and there is a switch, he shows what it collects and how to switch it off, with sources.
    </td>
    <td width="33%" valign="top" align="center">
      <img src="docs/readme/icon-decide.svg" width="56" alt=""><br>
      <b>You decide</b><br>
      Arie never flips a switch himself. <b>Run</b> and <b>Add</b> ask first and show you the exact command or lines.
    </td>
  </tr>
</table>

<p align="center"><img src="docs/screenshots/list.png" width="760" alt="The Kanarie window: a list of items that send telemetry, with Homebrew selected and the steps to switch its analytics off"></p>

## Install

Quiet wanted? Free, for macOS 15 or later.

<p><a href="https://github.com/Dunky13/kanarie/releases/latest"><img src="docs/readme/btn-download.svg" width="220" alt="Download for Mac"></a></p>

1. Download `Kanarie-<version>-universal.dmg` from the [latest release](https://github.com/Dunky13/kanarie/releases/latest).
2. Open it and drag Kanarie onto Applications.
3. Open Kanarie from Applications, then look for the bird in your menu bar.

While its list window is open it is also in the Dock and the app switcher (Command-Tab). If you use a menu bar manager, or your Mac has a notch and a full menu bar, the icon may be hidden: opening the app again from Finder shows the list.

<details>
<summary><b>Prefer Homebrew?</b></summary>

With [Homebrew](https://brew.sh), in two steps:

```sh
brew tap dunky13/kanarie https://github.com/Dunky13/kanarie
brew install --cask dunky13/kanarie/kanarie
```

The cask lives in this repository ([Casks/kanarie.rb](Casks/kanarie.rb)), which is why the tap needs the address. Use the full name as shown for the first install: Homebrew refuses a short name from a tap it has not been told to trust. Then continue with step 3.

</details>

Both installs update themselves through [Sparkle](https://sparkle-project.org).

Uninstalling is in the [FAQ](#faq).

## His demands, colour-coded

Every item gets one of four colours, and Arie has a mood for each. Items you removed get a fifth mark.

| Colour | Arie says | What it means |
| --- | --- | --- |
| <img src="docs/readme/red.svg" width="18" alt="cross" align="top"> **Red** | *Stop that hum!* | Telemetry is on and no opt-out is known. Arie sings at it, loudly. |
| <img src="docs/readme/yellow.svg" width="18" alt="warning" align="top"> **Yellow** | *We want opt-outs!* | Telemetry is on, or on by default where the setting cannot be read, and there is a way to switch it off. Arie ruffles his feathers and shows you where. The item shows how, with a link, and a button for the command: **Run** it, **Add** the variable it sets to your shell profile, or **Copy** it. |
| <img src="docs/readme/green.svg" width="18" alt="check" align="top"> **Green** | *Thank you for keeping it down.* | No telemetry, or you switched it off on this Mac. Arie dozes. |
| <img src="docs/readme/grey.svg" width="18" alt="question mark" align="top"> **Grey** | *Missing: the facts.* | Unknown. Arie cocks his head. Know the answer? Suggest a finding from the app. |
| <img src="docs/readme/removed.svg" width="18" alt="crossed-out circle" align="top"> **Crossed-out circle** | *Gone.* | No longer installed. Listed last, so a finding can still be submitted for it; its verdict is in the detail pane. |

**Lost: one opt-out.** Last seen in an issue tracker. Answers to the name of an environment variable. Many tools collect usage data unless you opt out, and the switch is easy to miss. Kanarie keeps those switches in one folder of findings, one per app, and checks them against your Mac.

<details>
<summary><b>Where a verdict comes from, and how Run and Add work</b></summary>

A verdict comes from, in this order:

1. **The findings** ([findings/](findings)), curated by hand with sources, per app and per version.
2. **An AI lookup**, only when you ask for one. The result is marked as unverified and lists its sources.
3. **An offline hint.** For other apps, Homebrew items and commands, the app searches the program file for the names of well-known analytics services. A match stays grey: it is a lead worth looking up, not proof. npm packages and extensions are not searched.

Kanarie changes nothing on its own. When the switch is a command, you can have it run once (**Run**), or, when the command only sets a variable, have the variable added to the profile your login shell reads (**Add to** followed by the file: `.zshrc` for zsh, also below `ZDOTDIR`; for bash the first of `~/.bash_profile`, `~/.bash_login` and `~/.profile` that exists; `~/.profile` for sh; `config.fish` for fish, also below `XDG_CONFIG_HOME`; each in its own syntax). Both ask first and show the exact command or lines. **Copy** is offered instead for another shell, a command that is not plain short ASCII, and a variable that cannot be added safely: quoting, other redirections or files, a value other than a switch (`0`, `1`, `true`, `false`, `yes`, `no`, `on`, `off`, `disabled`), or a variable that changes what runs, where traffic goes or what is trusted (`PATH`, `DYLD_*`, `*_PROXY`, `*TLS*`, `*VERIFY*` and the like). A yellow item stays yellow until the app can see the switch: variables are read from your login shell, so a variable must be in your shell profile, and some switches (a setting inside an app, or a tool's own `telemetry disable` command) cannot be read at all. The item says which case applies.

An item with a finding shows what it collects, whether that is switched off on this Mac, and how to switch it off, with sources. Arie never flips a switch himself. When the switch is a command, you get one button, whichever fits:

- **Run** runs the command once.
- **Add to** your shell profile (`~/.zshrc` for zsh) puts the variable in the profile your login shell reads.
- **Copy** is for anything else: you paste it wherever you like.

When an app's telemetry cannot be switched off, **Move to Trash…** on the app removes it. It asks first and refuses while the app or a helper inside it is running. The app's data in your Library folder, background helpers it installed elsewhere and Homebrew's record of it stay.

</details>

## What it checks

- Apps in `/Applications` and `~/Applications`, including one folder below them
- Homebrew itself, formulae you installed on request (not their dependencies) and casks that install commands rather than an app
- Commands in `~/.local/bin`, where installers such as the one for Claude Code put standalone tools
- Global npm and pnpm packages
- Extensions of VS Code, VS Code Insiders, VSCodium, Cursor, Windsurf and Kiro. An extension is green only when every editor that has it is switched off.

It runs in the background, starts at login, watches those locations, and sends a notification when something new or updated may send telemetry. Otherwise Arie keeps his beak shut.

## Privacy

Kanarie itself sends no telemetry. Obviously. It talks to the network in four cases:

- **Findings.** At launch and then once a day it downloads the findings from this repository. Settings can make that every hour, every 6 hours or every week, or switch it off. It fetches every file that changed, not only those for apps you have, so the requests say nothing about your Mac. Files are only used if they match the signed list. With the same setting, it reads the list of open finding issues (when you look at an item or submit several, at most every ten minutes, or a minute after the network was not there), to link to a finding that is waiting for review. That list is the same for everyone too.
- **Updates.** Sparkle checks this repository for updates, after asking you once. The anonymous system profile is disabled.
- **AI lookups,** when you ask for them.
- **Submitting a finding,** when you choose to: the app fetches the pages the finding cites, then opens GitHub in your browser.

At launch and when you choose Rescan, the app starts your login shell once to read its variables, which runs your shell startup files, and asks `npm` and `pnpm` for their global folder with their update check switched off. Other rescans reuse that answer, so a change to your shell profile shows up after Rescan.

## FAQ

<details>
<summary><b>How does the AI lookup work?</b></summary>

Lookups run only when you ask for them:

- **Look Up with AI** on one item.
- Select several items in the list (Shift or Command click, or Command-A) and look them up together. Items the Kanarie findings already cover are left out.
- The sparkles button in the toolbar, for every item in the current list that has no verdict yet.

Several items go out in groups of five per request, which costs less than one request for each. Stopping a batch ends the request that is running, and its items get no answer. The price of a group is that the model reads the names and the pages for all five in one conversation: a page or an item name written to mislead it could colour the answers for the other items of that group, where a lookup of one item can only spoil its own. In a group, an answer is filed under an item only when it carries both that item's number in the list and its identifier, kind included. A lookup of one item takes the one answer it gets, unless that answer names another item. Choose the backend in Settings:

- **Claude Code CLI** (default): runs your local `claude` command with web search, using your own Claude login.
- **OpenAI-compatible API**: any chat completions endpoint, for example [OpenRouter](https://openrouter.ai). The API key is stored in your keychain. On OpenRouter the web search plugin is switched on; other endpoints answer from what the model already knows.

A lookup sends the item's name, identifier and version to that backend. Answers can be wrong, so check the listed sources before relying on one. Items judged by a lookup carry a sparkles mark in the list. Each row also shows where its verdict comes from: a cloud for the Kanarie findings, a computer for a hint from a search of its files on this Mac. In the detail pane a computer marks a state read on this Mac, from a setting or the file search; a state read with checks an AI lookup suggested keeps its sparkles. A cited link that only lacks https (`http://`) is written as https when the answer arrives, so the lookup can be submitted as it is; its log keeps the answer as it came. To correct a lookup yourself, use **Edit or Submit…** on the item and **Save on This Mac**: your version replaces the lookup on this Mac, is marked as edited by you, and stays until you look the item up again. **Continue on GitHub…** in the same form proposes it as a finding instead.

The search field looks in names and identifiers. The filter menu next to it narrows the list by status (red, yellow, green, grey), by where the verdict comes from (Kanarie findings, AI lookup, analytics code found, nothing known, or everything that is not from an AI lookup) and by kind. Filters and search work together, and both bulk lookups follow them.

**Show Lookup Log…** on an item shows what the lookup behind its verdict asked and what came back, as a small chat log: the prompt, the model's messages and, folded away between them, its web searches and page fetches with their results. JSON is set as a code block and spread over lines, with nothing else about it changed. A later lookup that failed follows under its own heading, with the reason. The logs, failure reasons included, are kept on your Mac only (an API endpoint's own words are left out when it refuses the key, because such a message tends to quote part of it), in `~/Library/Application Support/Kanarie/lookups`. A long tool result is shortened. With the API backend a log holds the prompt and the answer or the error: Kanarie does not read the searches an endpoint may report.

The Claude Code CLI is started without your Claude settings, and with its own metrics and error reports switched off (`DISABLE_TELEMETRY`, `DISABLE_ERROR_REPORTING`).

</details>

<details>
<summary><b>What is the macOS "Data Access Blocked" notice?</b></summary>

Some apps keep their settings in a protected folder, for example Docker Desktop. macOS can then stop Kanarie from reading the setting and show a "Data Access Blocked" notice. The item says so instead of guessing. To allow the read, open System Settings > Privacy & Security > Files & Folders, then choose Rescan. Kanarie does not retry a blocked file until you rescan.

</details>

<details>
<summary><b>How do I uninstall it?</b></summary>

If you installed the disk image, quit Kanarie and move it from Applications to the Trash. Its settings and the API key of the AI lookup stay.

If you installed it with Homebrew, this removes it, with its settings and the API key of the AI lookup:

```sh
brew uninstall --cask --zap dunky13/kanarie/kanarie && brew untap dunky13/kanarie
```

</details>

<details>
<summary><b>What does it not cover?</b></summary>

Apps kept anywhere else, iPhone and iPad apps running on a Mac, and Homebrew outside `/opt/homebrew` and `/usr/local`. You are notified about installs and version changes, not when a rule or one of your settings changes a verdict later.

</details>

<details>
<summary><b>Something is wrong or missing. How do I suggest a finding?</b></summary>

![The form to suggest a correction, filled in with the Homebrew finding](docs/screenshots/submit.png)

A wrong or missing finding? Propose or correct it from the app. Kanarie checks it, then hands it to GitHub as a prefilled issue in your browser. When a finding for the item is already waiting for review, the app links to that issue instead (**Open Finding #…**), so you can add to it rather than open another. The full steps are in [docs/findings.md](docs/findings.md).

</details>

## Contribute

- [Findings: the file format and submitting from the app](docs/findings.md)
- [Build and release](CONTRIBUTING.md)

## License

[MIT](LICENSE)
