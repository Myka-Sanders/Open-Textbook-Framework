# Figures

The class picks these up by name. Any that are missing are left out, and a plain brand colour is used instead.

| File | Used for |
| --- | --- |
| `headers/cover-art.jpg` | the cover, A4 portrait |
| `headers/ch<N>.jpg` | the band across the top of chapter N (no leading zero) |
| `headers/howto.jpg` | the band on How to use this book |
| `headers/review-lowpoly.png` | the texture on the review band (`tools/lowpoly.py`) |
| `units/unit<N>.jpg` | the divider page for `\PBunit{N}...`, A4 portrait |

The print editions leave out all of them except the cover.
Drawings made in TikZ go in the chapter's `figs.tex`, not here.
