<div align="center">

# The Open Textbook Framework

**A LuaLaTeX template for teachers who want to write their own textbooks, and give them away.**

[![Licence: CC BY-NC-SA 4.0](https://img.shields.io/badge/licence-CC%20BY--NC--SA%204.0-ef9421.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)
[![Built with LuaLaTeX](https://img.shields.io/badge/built%20with-LuaLaTeX-3E4C5E.svg)](https://www.luatex.org/)
![Six editions from one source](https://img.shields.io/badge/editions-6%20from%201%20source-9ED0E6.svg)

</div>

---

You write your book once, in ordinary LaTeX. One command turns it into six PDFs:

- the **standard** edition
- a **print-friendly, high-contrast** edition
- a **dark mode** edition
- a **dyslexia-friendly** edition
- a **dyslexia-friendly print** edition
- a **dyslexia-friendly dark mode** edition

You don't keep six copies in sync or change settings before each build. Every edition comes out of the same source every time, so a student who needs the dyslexia edition gets the same book as everyone else, with the same chapters, the same exercises and the same corrections you made last night.

The framework is for anything you want to put in front of students: textbooks, class notes, revision guides, lab manuals, worksheets. The key condition of use is that: **the people reading it must not have to pay for it.** This framework is free to use and it will always stay free (see [Licence](#licence)).

<br>

## Contents

- [The six editions](#the-six-editions)
- [How it's laid out](#how-its-laid-out)
- [Getting started](#getting-started)
- [Building with `build-all.sh`](#building-with-build-allsh)
- [Writing a book](#writing-a-book)
- [One class, many books](#one-class-many-books)
- [Licence](#licence)

<br>

## The six editions

| Edition | Source file | What's different |
| --- | --- | --- |
| **Standard** | `main.tex` | Two columns, 10 pt Pagella, full colour, chapter art, clickable links. |
| **Print / high contrast** | `main-print.tex` | Black headings, no coloured fills or photographs, plain links. Easy on a printer and on tired eyes. |
| **Dark mode** | `main-dark.tex` | A `#121212` page with white text and line work. Brand and box colours are lightened to stay readable against the dark page. |
| **Dyslexia-friendly** | `main-dyslexia.tex` | One column, 12 pt Fira Sans, 1.5 line spacing, ragged right, no hyphenation, bold instead of italics for emphasis, off-black on a warm off-white page. If anyone out there has some suggestions as to how to make this template more friendly to readers with dyslexia, please reach out.|
| **Dyslexia-friendly print** | `main-dyslexia-print.tex` | The dyslexia layout with the print edition's black headings and no fills or photos on a plain white background (so you can print on white or off-white paper at your discretion) |
| **Dyslexia-friendly dark** | `main-dyslexia-dark.tex` | The dyslexia layout in dark mode: off-white text on a dark grey page. |

You only ever edit `main.tex`. Each of the other five files is two lines long: it sets a switch and then pulls in `main.tex`. The shared class reads the switch and does everything else.

Your diagrams come along too. In the dark and dyslexia editions the framework swaps what "white" and "black" mean, so a TikZ drawing with `fill=white` and `draw=black` follows the page colour without you touching it. When something really must stay white or black (e.g. text or numbers on a light/dark-coloured shape), use `PBtruewhite` and `PBtrueblack` and it will stay put. Photographs aren't recoloured.

> [!TIP]
> The colour values and the details of each edition are in [`textbook-shared/README.md`](textbook-shared/README.md).

<br>

## How it's laid out

The repository has two folders, and they need to sit side by side:

```
Open-Textbook-Framework/
├── textbook-shared/          the shared class: every book's look and behaviour
│   ├── textbook.cls
│   ├── core/                 fonts, layout, headings, boxes, exercises, editions …
│   └── tools/
│
└── subject-textbook/         a sample book; copy it to start your own
    ├── main.tex              the book itself
    ├── main-*.tex            the five edition wrappers
    ├── build-all.sh          builds everything
    ├── latexmkrc
    ├── book/                 this book's title, colours, boxes and notation
    ├── frontmatter/          title page, copyright page, how to use this book
    ├── chapters/             one folder per chapter
    ├── backmatter/           appendices, glossary, index topics
    ├── figures/              cover, chapter headers, unit divider pages
    ├── tools/                the generators and checkers
    └── compiled/             finished PDFs end up here
```

The book's `latexmkrc` tells LaTeX to look in `../textbook-shared` for the class, which is why the two folders must be in the same parent directory.

<br>

## Getting started

### What you need

- **A TeX distribution with LuaLaTeX and `latexmk`**: TeX Live (or MacTeX on a Mac). A full install already has every font the framework uses (TeX Gyre Pagella, Pagella Math and Fira Sans).
- **Python 3**, for the scripts that write the exercises, solutions, key-terms lists and glossary.
- **A bash shell**, for `build-all.sh`. macOS and Linux come with one. On Windows, use WSL.

Some extras are only needed by particular tools: `numpy` and `Pillow` for `tools/lowpoly.py`, and Ghostscript for `tools/index_check.py`.

### Starting a new book

1. **Copy `subject-textbook/`** and rename the copy, e.g. `underwater-basket-weaving-textbook/`. Keep it next to `textbook-shared/`.
2. **Fill in `book/meta.tex`**: title, subtitle, year, version and author. These go on the cover, the copyright page and into the PDF's metadata.
3. **Choose your brand colours** in `book/colours.tex`. `PBblue` and `PBaccent` are printed on top of each other, so make one dark and the other light.
4. **Add your subject's own pieces**: a context box in `book/boxes.tex` (for example, "Physics in context") and any notation or diagram libraries in `book/extras.tex`.
5. **Replace the lorem ipsum** chapters with your own.
6. **Update the copyright and acknowledgement** pages to include any credits or acknowledgements.
7. **Build it:**

   ```sh
   cd underwater-basket-weaving-textbook
   ./build-all.sh
   ```

Your six PDFs will be in `compiled/`.

<br>

## Building with `build-all.sh`

`build-all.sh` is the script you'll use most. Run it with no arguments and it:

1. **Regenerates every chapter's exercises and worked solutions** from that chapter's `questions.txt`.
2. **Regenerates the key-terms lists and the glossary** from the terms you've tagged in the text.
3. **Compiles all six editions** with `latexmk`. Each one gets its own build folder, so they never trip over each other's files.
4. **Copies the finished PDFs into `compiled/`.**

It's forgiving. If an edition fails, the script clears that edition's leftover build files and tries once more, which fixes the usual cause (half-written `.aux` files from build interruptions). It skips if the build fails again, but the other editions still get built and the full output is saved in `build-logs/<edition>.txt`.

### Options

| Command | What it does |
| --- | --- |
| `./build-all.sh` | Builds all six editions, one after another. |
| `./build-all.sh --parallel` | Builds all six at the same time. Much faster, but it is demanding on your CPU and RAM. `-p` works too. |
| `./build-all.sh main-dark` | Builds just the one edition that you name. The `.tex` on the end is optional. |
| `./build-all.sh main main-dyslexia` | Builds only the editions you name. The `.tex` on the end is optional. |
| `./build-all.sh -p main-print main-dyslexia-print` | Builds only the named editions, at the same time. |
| `./build-all.sh --help` | Prints a short summary of these options. |

The question and key-term generators run before every build, whichever editions you ask for. If Python isn't installed, the script warns you and uses the generated files you already have.

### Building from your editor

If you are using an editor that builds on save, it likely runs `latexmk`, which builds only the standard edition. `latexmk main-dark.tex` (or any other edition's file) builds just that one edition. Neither command runs the generators, so run `build-all.sh` after you change a `questions.txt` file or your key terms to make sure it's reflected in your compiled PDF.

<br>

## Writing a book

### Chapters

Each chapter has its own folder:

```
chapters/ch01-lorem-ipsum/
├── ch01.tex              the chapter: opener, sections, summary, review, solutions
├── s01-lorem-ipsum.tex   one file per section
├── s02-dolor-sit-amet.tex
├── figs.tex              this chapter's TikZ drawings
├── questions.txt         every exercise question in the chapter, each with its answer
│
├── exercises/            ┐
├── solutions*.tex        ├ built for you by a python script; don't edit these
└── keyterms.tex          ┘
```

Add the chapter to `main.tex` with `\include`, and it gets a chapter band, a contents entry, numbered sections, and its place in the index.

### Exercises and solutions

Each question in `questions.txt` sits right next to its answer, so an answer can't go missing or end up under the wrong question:

```
#EX 1A Lorem ipsum
#T Understanding
#Q
Which of these is correct?
- not this one
-* this one
- not this one either
#A
Because of the reasons.

#Q
Calculate the speed for each case:
+ $d=\qty{20}{\metre}$, $t=\qty{8}{\second}$
+ $d=\qty{30}{\metre}$, $t=\qty{6}{\second}$
#A
(a) \qty{2.5}{\metre\per\second} (b) \qty{5.0}{\metre\per\second}
```

`tools/questions.py` turns this into section exercises, the chapter review, the area-of-study reviews and the worked solutions at the end of each chapter. It works out the letter of each multiple-choice answer for you. If it would overwrite a file you wrote by hand, it stops and changes nothing. All the markers it understands are listed at the top of [`tools/questions.py`](subject-textbook/tools/questions.py).

### Key terms and the glossary

Tag a term where you introduce it:

```latex
A \term{vector} has both size and direction.
```

Write its definition once in `backmatter/glossary-data.tex`. The term then appears in that chapter's key-terms list and in the glossary at the back. To find terms that have no definition yet, or definitions nobody uses:

```sh
python3 tools/keyterms.py --check
```

### Boxes

The shared class comes with a set of box styles, including:

- `keyidea`, `definition`, `keyequation`
- `watchout` (printed as "Common mistake")
- `workedexample` and `tryyourself`
- `investigation`, `goingfurther`, `conventions`

Your book's own context box goes in `book/boxes.tex`, which is also where you can add additional book-specific custom boxes. Every box looks right in all six editions, because each one gets its look from the shared class.

### Figures and accessibility

- **Chapter art and covers** are picked up by filename: put `ch3.jpg` in `figures/headers/` and chapter 3 gets a header image. If there is no included image, then a plain band in your brand colour is used instead. The naming scheme is in [`figures/README.md`](subject-textbook/figures/README.md).
- **Alt text:** wrap each figure in `\PBaltbegin{a plain-words description}` … `\PBaltend`. The description is stored in the PDF for screen readers. When you change a figure, update its description too.
- **The build stamp:** the copyright page shows the build date and a six-character fingerprint of every source file. If a student shows up with an outdated copy, you can tell immediately which version they have.

### Other tools

| Tool | What it's for |
| --- | --- |
| `tools/lowpoly.py` | Makes a low-poly texture in the accent colour (I used it for the review pages, but you can use it for anything else or nothing at all should you wish). |
| `tools/figlist.py` | Lists every figure with its caption, label, and the text in its drawing as a JSON. |
| `tools/index_check.py` | Checks the index after a build: cross-references point somewhere, and indexed pages contain the word. |

<br>

## One class, many books
(If you're planning on building just one book then swearing off writing forever, then you probably don't care so much about this)

Everything that makes the books look like a series lives in `textbook-shared/`: fonts, page layout, headings, box styles, exercise and solution formatting, the index, alt text, the six editions and the build stamp. Each book brings only four small files of its own, in `book/`. 

So you can keep a whole shelf of subjects next to one copy of the class:

```
Textbook-Development/
├── textbook-shared/
├── physics-textbook/
├── chemistry-textbook/
└── systems-engineering-textbook/
```

If you change something in `textbook-shared/` (a box style, the heading font, how worked examples are numbered) then **every book will pick it up in the next build**. Fix a problem once and it's fixed in every subject, and your students get one consistent look from year to year and subject to subject.

A change to the shared class is a change to every book, so rebuild them all and look through them before you send anything out. Anything a book needs only for itself stays in that book's own `book/` folder. A book's own files are always found before the shared ones, so subject colours, subject boxes and subject notation never leak into the other books.

The details of what a book supplies and how the editions work are in [`textbook-shared/README.md`](textbook-shared/README.md).

<br>

## Licence

<p>
  <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">
    <img src="https://mirrors.creativecommons.org/presskit/icons/cc.svg" alt="Creative Commons" height="32">
    <img src="https://mirrors.creativecommons.org/presskit/icons/by.svg" alt="Attribution" height="32">
    <img src="https://mirrors.creativecommons.org/presskit/icons/nc.svg" alt="NonCommercial" height="32">
    <img src="https://mirrors.creativecommons.org/presskit/icons/sa.svg" alt="ShareAlike" height="32">
  </a>
</p>

The Open Textbook Framework is licensed under the [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/) licence (CC BY-NC-SA 4.0).

**In plain English:**

- ✅ **You can** use it, copy it, share it, and put what you make with it on a school website, a learning platform or anywhere else online.
- ✅ **You can** adapt it: edit it, translate it, cut it down, add to it, and reuse the scripts and tools.
- ☑️ **You must** give credit: name the framework and its author, link to the licence, and say whether you changed anything.
- ☑️ **You must** share any adapted version of the framework under this same licence, so it stays free for everyone else too.
- ❌ **You must not** use it to make money: no selling it, selling access to it, or putting it in a commercial product or paid course.

**Your words are yours.** The licence covers the framework (the class, the formatting and the tools). The content you write with it can go under any licence you choose, as long as it isn't released as part of a paid or for-profit product.

If you're a teacher or a student using this to make resources for learning and teaching, you're doing exactly what it's for. Go for it.

A suggested credit line:

> *Open Textbook Framework* by Myka Sanders, licensed under CC BY-NC-SA 4.0.

The sample book's copyright page (`frontmatter/copyright.tex`) already carries this credit, with a space above it for your own licence. This summary is only a guide; the full licence text, in [`LICENSE`](LICENSE), is what counts.

<br>

---

<div align="center">
<sub>Built by Myka Sanders. Written in LaTeX, compiled with LuaLaTeX, given away for free.</sub>
</div>
