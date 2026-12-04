# Handoff: the README as a short product page

## What changed

- The README opens with a centred `# Kanarie`, a hero image of Arie ("Arie hates the hum."), three badges, a **Download for Mac** button to the latest release, and a three-column summary: Arie listens, He points, You decide.
- The disk image is the main install: a download button and three numbered steps. Homebrew is folded into **Prefer Homebrew?**. The FAQ covers uninstalling both.
- The two colour tables are one table. Arie's noise complaint, the verdict order, the AI lookup and the other long answers are folded into `<details>`.
- The findings format and "Submitting from the app" moved word for word to `docs/findings.md`; Build and Release to `CONTRIBUTING.md`.
- `PRODUCT.md` allows this layout for the README only. The homepage keeps its own rules.
- The images are in `docs/readme/`: `hero-{light,dark}.svg` use `<foreignObject>` with CSS (Arie tilts his head and blinks, off under reduced motion); the badges, buttons and icons are plain SVG. `banner-{light,dark}.svg` are gone.

## How it was chosen

Five layouts were prototyped and rendered locally: tidy restructure, notice board, product page, animated scan and two audiences. The owner chose the product page, with the disk image ahead of Homebrew.

## Evidence

- Local render with GitHub's Markdown CSS (marked and github-markdown-css), light and dark, 1100 and 390 px wide, in Chromium: hero, buttons, install steps and colour table checked by eye.
- Every local link and image in the README exists; `docs/findings.md` and `CONTRIBUTING.md` match the old README sections apart from one link path and one heading level.
- Standards and Spec reviews (Claude Opus) found no blocker. Fixed: the missing top-level heading, empty alt text on the colour icons, a claim that every switch is a command, the hero saying "apps" for all software, a repeated note, the link text `FINDINGS.md`, and uninstalling the disk image.

## Open

- Not yet seen on github.com itself. Check the hero animation and `<picture>` theme switching there after merging.
- On a phone the three-column summary is narrow (GitHub scrolls tables sideways when needed), and the dark halves of the badges have little contrast with GitHub's dark background; the text inside stays readable.
- Outside links to old README anchors (`#findings`, `#what-the-colours-mean`, `#build`, `#release`) no longer land on a section.
