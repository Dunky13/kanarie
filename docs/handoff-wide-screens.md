# Handoff: the homepage on wide screens

Status on 2026-12-03: built on branch `dunky13/responsive-large-screen-layout`, not merged or deployed. Merging to `main` deploys `site/` to GitHub Pages.

## What changed

- The page grows with the window: CSS `zoom` on `html`, from 1.2 at 1800px wide to 2.4 at 4600px. Below 1800px nothing is scaled. The 404 page uses the same steps.
- Old bills, scraps and stencils hang beside the column from 1500px wide. They are hidden from screen readers. Each has its place in its `style` (`--y`, `--out`, `--turn`, `--bg`).
- The wall repeats less: two see-through tiles of odd bricks (`--odd`), and damp and faded spots that repeat at other sizes. The 404 page has the odd bricks only.
- The strip of small bills has 27 bills and reaches the window edge up to 7680px wide.
- At night the light is centred on the lamp.

## Evidence

- Chrome 158 and WebKit 27.2, 360 to 7680px wide: no sideways scrolling, and the strip reaches the edge. At 360, 860 and 1440px the measured column, heading, poster, lamp and page height match the old page.
- Firefox: dark screenshots of the homepage and the 404 page at 3840px only.
- Headings and Arie's caption on the wall: lowest contrast measured 5.31 to 1 (Chrome, light and dark, 360 to 3840px).

## Known limits

- Browser zoom partly cancels the scaling, because zooming in makes the window count as narrower. At 3840px, 200% zoom makes text about 1.2 times as big and 400% makes it twice as big.
- The app screenshots are 1400px wide and may look soft on a wide screen with one pixel per point.
- Chrome rejects `min()` as the size of a radial gradient and then drops the whole `background`. It accepts `min()` in the position.

## Next

1. Merge the pull request when its checks and reviews pass and the maintainer agrees.
2. After the Pages deploy, look at https://dunky13.github.io/kanarie/ on the wide screen that showed the problem.
