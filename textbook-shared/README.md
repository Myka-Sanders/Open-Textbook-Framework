# textbook-shared

Shared LaTeX class for the Open Textbook Framework.
Author: Myka Sanders. Licence: CC BY-NC-SA 4.0.

Books sit beside this folder. Each book's `latexmkrc` adds `.:../textbook-shared//` to `TEXINPUTS`
(the `.` must come first, so the book's own `book/` files are found before anything in here),
so `\documentclass{textbook}` finds the class and `core/` files.

## What a book supplies (in `book/` beside its main.tex)

| File | Holds |
| --- | --- |
| `book/colours.tex` | brand colours `PBblue`, `PBaccent`, plus any subject colours |
| `book/boxes.tex` | the subject's context box (`\PBcontextbox{env}{Label}`) and any subject-only boxes |
| `book/meta.tex` | `\booktitle`, `\booksubtitle`, `\bookyear`, `\bookversion`, `\bookauthor` |
| `book/extras.tex` | subject notation, exercise helpers, diagram libraries |

Everything else (fonts, layout, headings, box families, exercises, solutions, reviews, index,
alt text, dyslexia and print editions, build stamp) is shared. Macro names keep the `PB` prefix
so existing chapters need no change.

## Editions

`main-dyslexia.tex` and `main-print.tex` stay two-line wrappers (`\def\PBdyslexiamode{}` or
`\def\PBprintmode{}`, then `\input{main}`). The class reads the switch.

`main-dark.tex` (`\def\PBdarkmode{}`) builds the dark edition: a #121212 page with white text and
line work. It can be combined with the dyslexia switch (`main-dyslexia-dark.tex`); with the print
switch it is ignored. Add `'main-dark' => 'build-dark'` (and `'main-dyslexia-dark' =>
'build-dyslexia-dark'`) to the book's latexmkrc so each edition keeps its own build folder.

Paper and ink by edition:

| Edition | Page | Text and lines |
| --- | --- | --- |
| standard, print | #FFFFFF | #000000 |
| dyslexia | #FFF4E5 (warm off-white) | #121212 (off-black) |
| dark | #121212 | #FFFFFF |
| dyslexia + dark | #121212 | #FFF4E5 |
| dyslexia + print | #FFFFFF | #121212 (headings and box bars too) |

`main-dyslexia-print.tex` sets both `\PBdyslexiamode` and `\PBprintmode`: the dyslexia layout with
the print edition's black headings and no fills or photos, on plain white paper.

How it works (all in `core/tb-colours.tex` unless noted):

- **Paper and ink.** Whenever the page is not plain white or the ink not plain black, xcolor's
  `white` becomes the page and `black` the ink, and xcolor's built-in white shortcut for tints is
  switched off so tints mix with the page colour. So `fill=white` label masks, `draw=black`,
  tints such as `gray!20` or `colback=...!8!white`, and darkenings such as `X!70!black` (which
  become lightenings) all follow the page with no change to the diagrams.
- **Literal colours.** `PBtruewhite` and `PBtrueblack` never swap. Use them for anything that must
  keep its printed colour: text on a coloured fill (a `+` on a red charge), a black spectrum strip,
  the cover. They render the same as `white`/`black` in the other editions.
- **Brand colours.** `PBband` is the brand colour for solid fills (chapter bands, exercise banners,
  text on the accent band); `PBblue` is for text and lines. They are the same except in dark mode,
  where `PBblue` is lifted for contrast.
- **Lifted colours.** The box families are replaced by lighter versions of the same hues (at least
  7:1 against the page). A book can supply `book/colours-dark.tex` for its own colours (brand,
  diagram, periodic table, nuclide chart); without one, `PBblue` is lifted automatically.
- `core/tb-editions.tex` sets the page and text colour and, in dark mode, pins TikZ's `ball color` shading to
  literal white and black, so shaded spheres keep their highlight.

Raster images (photographs, chapter header art) are not changed.

## Build stamp

If a book has `tools/build-fingerprint.lua`, the class uses it; otherwise it uses
`tools/tb-build-fingerprint.lua` here (MD5 of every .tex file in the book folder).