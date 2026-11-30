# groundwork-site

A one-page description of Groundwork, a personal research project for understanding a Colorado home before buying
it, published at [groundwork.anthonyradke.com](https://groundwork.anthonyradke.com). The page describes the idea
only; the app itself is private and not linked from here.

![The page in light mode](docs/screenshot.jpg)

## Stack

A single static `index.html` with inline CSS and no JavaScript, served by GitHub Pages under a custom domain
(`CNAME`, `.nojekyll`). It follows the system color scheme through `prefers-color-scheme`, uses the platform system
font, and drops its entrance animation under `prefers-reduced-motion`. The brand mark and favicon are copies of the
app's own files.

## How it works

The hero illustration is an inline SVG of a made-up city block, drawn by `tools/diorama.py` in an isometric
projection: a lawn slab whose side faces show soil layers in the mark's greens, two streets, houses with gable roofs
sorted back to front, trees, one lot outlined in gold with a pin, and the sun's path for the day. Inlining it lets
the sun path take its color from a CSS custom property, so it follows light and dark mode. Nothing in the drawing
comes from real addresses or data.

## Layout

| Path | Purpose |
|---|---|
| `index.html` | The page, with the illustration inlined |
| `tools/diorama.py` | Generates the illustration SVG |
| `mark.svg`, `favicon.svg`, `icon-180.png` | Brand mark, favicon and touch icon |
| `CNAME`, `.nojekyll` | Custom domain and plain static serving on GitHub Pages |
| `docs/screenshot.jpg` | Screenshot for this README |

## Running locally

```sh
python3 -m http.server 8000
```

Then open `http://localhost:8000`.

## Editing

Copy lives directly in `index.html`. To change the illustration, edit `tools/diorama.py`, run
`python3 tools/diorama.py`, and replace the `<svg … aria-label="An illustrated toy model…">` element in
`index.html` with the output. Pushing `main` publishes the page.

## License

All rights reserved.
