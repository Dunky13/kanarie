# Handoff: the homepage on wide screens

Merging to `main` deploys `site/` to GitHub Pages.

## What changed

- The page grows with the window: ten CSS `zoom` steps on `html`, from 1.095 at 1800x808 to 2.47 at 5406x2428. A step needs both the width and the height. The 404 page has the same steps.
- Old bills, scraps and stencils hang beside the column from 1560px wide. They are hidden from screen readers. Each has its place in its `style` (`--y`, `--out`, `--turn`, `--bg`).
- The wall is laid in wildverband, long and short bricks in random order, on a tile of 1920x1472px. `scripts/bricks.py` writes it as `site/bricks-light.svg` and `site/bricks-dark.svg`, which both pages use. Damp and faded spots on the homepage repeat at other sizes.
- The strip of small bills has 57 bills, of which 27 show in windows under 3800px wide. Wide, short windows are not scaled much, so they need the rest.
- At night the light is centred on the lamp.

## Evidence

- Chrome 158 and WebKit 27.2, eleven window sizes from 1500x900 to 7680x4200: no sideways scrolling, the strip reaches the edge, the install button is on the first screen, no words are cut off, and the 404 page is centred without scrollbars.
- The same browsers, 14 widths from 360 to 7680px, each at heights 700, 1165, 1400 and 2100px: the strip reaches the edge and there is no sideways scrolling.
- The same browsers at 360, 641, 860 and 1440px: first bill, poster, lamp and page height match the old page.
- Headings and Arie's caption on the wall: lowest contrast measured 5.8 to 1 (Chrome and WebKit, worst pixel behind the text, light and dark, six widths from 360 to 3840px).
- Firefox: one dark screenshot of the homepage at 3840px, with the wall, scaling, lamp and strip in place. The main poster was still fading in.

## Known limits

- Browser zoom partly cancels the scaling, because zooming in makes the window count as narrower. At 3840x1990, 200% zoom makes text 1.16 times as big, 300% 1.59 times and 400% 2.12 times. At some sizes 300% gives only 1.33 times.
- Between two zoom levels text can get up to 6% smaller. Measured in Chrome with the zoom levels of Chrome, Firefox and Safari (from memory), imitated by a smaller window.
- At 7680px the outer part of each side is bare wall.
- The app screenshots are 1400px wide and may look soft on a wide screen with one pixel per point.
- Chrome leaves a background SVG without a `background-size` out of the zoom, so the bricks have one. It must match the tile in `scripts/bricks.py`.
- Chrome rejects `min()` as the size of a radial gradient and then drops the whole `background`. It accepts `min()` in the position.

## Next

After the Pages deploy, look at https://dunky13.github.io/kanarie/ on the wide screen that showed the problem.
