% ==================================================================
%  textbook.cls  -  shared class for the open textbook series
%  (Physics, Systems Engineering, and later subjects)
%  Myka Sanders.  CC BY-NC-SA 4.0.
%
%  A book's main.tex:
%      \documentclass{textbook}
%      \begin{document} ... \end{document}
%
%  Each book supplies its own settings in a book/ folder beside main.tex:
%      book/colours.tex   brand colours PBblue and PBaccent (+ subject colours)
%      book/boxes.tex     subject boxes, incl. \PBcontextbox{...}{...}
%      book/meta.tex      \booktitle, \booksubtitle, \bookyear, \bookversion, \bookauthor
%      book/extras.tex    subject notation, exercise helpers, diagram libraries
%  Shared files (core/tb-*.tex) are found through TEXINPUTS; see latexmkrc.
%
%  Editions (defined before \documentclass by a thin wrapper file):
%      \def\PBdyslexiamode{}   one column, 12 pt sans, 1.5 spacing, ragged right,
%                              #121212 text on a #FFF4E5 page (#FFF4E5 on #121212 with dark mode)
%      \def\PBprintmode{}      print / high contrast: black headings, no fills or photos
%      \def\PBdarkmode{}       dark mode: #121212 page, white text and line work, lifted colours
%                              (can be combined with \PBdyslexiamode; ignored with \PBprintmode)
%  Macro names keep the PB prefix ("project book") so existing chapters need no change.
% ==================================================================
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{textbook}[2026/11/25 shared textbook class]

% Print edition = no coloured links.  Digital edition = coloured, clickable links.
\newif\ifdigitaledition
\digitaleditiontrue
\newif\ifPBdyslexia
\newif\ifPBprint
\ifdefined\PBdyslexiamode \PBdyslexiatrue \fi
\ifdefined\PBprintmode    \PBprinttrue \digitaleditionfalse \fi
\newif\ifPBdark
\ifdefined\PBdarkmode     \ifPBprint\else\PBdarktrue\fi \fi

\ifPBdyslexia
\LoadClass[a4paper,twoside,onecolumn,fontsize=12pt,open=any,
           parskip=full,numbers=noenddot,
           chapterprefix=false,appendixprefix=false]{scrbook}
\else
\LoadClass[a4paper,twoside,twocolumn,fontsize=10pt,open=any,
           parskip=half,numbers=noenddot,
           chapterprefix=false,appendixprefix=false]{scrbook}
\fi

\input{core/tb-colours}    % box families; loads book/colours
\input{core/tb-fonts}
\input{core/tb-layout}
\input{core/tb-maths}
\input{core/tb-headings}
\input{core/tb-floats}
\input{core/tb-boxes}      % loads book/boxes
\input{core/tb-exercises}
\input{book/extras}
\input{core/tb-refs}       % keep near the end (hyperref, cleveref)
\input{core/tb-meta}       % loads book/meta
\input{core/tb-access}
\input{core/tb-editions}   % dyslexia / print / dark overrides (keep last)

\AtBeginDocument{\let\cleardoublepage\clearpage}
\endinput
