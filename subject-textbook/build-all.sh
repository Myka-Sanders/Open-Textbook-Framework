#!/bin/bash
# build-all.sh: build every edition and copy the PDFs into compiled/
#
#     ./build-all.sh                        all six, one after another
#     ./build-all.sh --parallel             all six at once (faster, but heavy on CPU and memory)
#     ./build-all.sh main-dark main-print   only the editions named
#
# The PDFs are copied, not moved: if one left its build folder, latexmk would rebuild that edition
# from scratch next time. A failed edition does not stop the others.

ALL_EDITIONS="main main-dark main-dyslexia main-dyslexia-dark main-print main-dyslexia-print"

cd "$(dirname "$0")" || exit 1

PARALLEL=0
EDITIONS=""
for arg in "$@"; do
  case "$arg" in
    --parallel|-p) PARALLEL=1 ;;
    -h|--help) sed -n '2,9p' "$0"; exit 0 ;;
    *) EDITIONS="$EDITIONS ${arg%.tex}" ;;
  esac
done
[ -z "$EDITIONS" ] && EDITIONS="$ALL_EDITIONS"

# must match latexmkrc
build_dir() {
  case "$1" in
    main) echo build ;;
    *)    echo "build-${1#main-}" ;;
  esac
}

for ed in $EDITIONS; do
  if [ ! -f "$ed.tex" ]; then echo "No such edition: $ed.tex" >&2; exit 1; fi
done

mkdir -p compiled build-logs

# Exercises and solutions from each questions.txt, then the key-terms lists and glossary from the \term tags.
if command -v python3 >/dev/null 2>&1; then
  for q in chapters/*/questions.txt; do [ -f "$q" ] || continue
    python3 tools/questions.py "$(dirname "$q")" >/dev/null || echo "Warning: questions failed: $q" >&2; done
  python3 tools/keyterms.py || echo "Warning: tools/keyterms.py failed; using the existing key-terms files." >&2
else
  echo "Warning: python3 not found; exercises, key terms and glossary not regenerated." >&2
fi

# An interrupted build can leave a half-written .aux behind, and the next run then stops on
# "File ended while scanning use of \@newl@bel". This clears the files LaTeX writes afresh each run.
clean_aux() {
  dir="$1"
  [ -n "$dir" ] && [ -d "$dir" ] || return 0
  find "$dir" -type f \( -name '*.aux' -o -name '*.toc' -o -name '*.out' -o -name '*.lof' \
       -o -name '*.lot' -o -name '*.idx' -o -name '*.ind' -o -name '*.ilg' -o -name '*.xsl' \
       -o -name '*.fls' -o -name '*.fdb_latexmk' \) -delete
}

build_one() {
  ed="$1"
  dir=$(build_dir "$ed")
  log="build-logs/$ed.txt"
  start=$(date +%s)
  ok=0
  if latexmk "$ed.tex" > "$log" 2>&1; then
    ok=1
  else
    echo "  retry   $ed  (first attempt failed; clearing $dir/ auxiliary files)"
    clean_aux "$dir"
    { echo; echo "===== retry after clearing auxiliary files ====="; } >> "$log"
    latexmk -g "$ed.tex" >> "$log" 2>&1 && ok=1
  fi
  if [ $ok -eq 1 ] && cp "$dir/$ed.pdf" "compiled/$ed.pdf"; then
    echo "  OK      $ed  ($(( $(date +%s) - start ))s)"
    return 0
  fi
  echo "  FAILED  $ed  (see $log and $dir/$ed.log)"
  return 1
}

echo "Building:$EDITIONS"
[ $PARALLEL -eq 1 ] && echo "(in parallel)"
failed=0

if [ $PARALLEL -eq 1 ]; then
  pids=""
  for ed in $EDITIONS; do build_one "$ed" & pids="$pids $!"; done
  for pid in $pids; do wait "$pid" || failed=$((failed + 1)); done
else
  for ed in $EDITIONS; do build_one "$ed" || failed=$((failed + 1)); done
fi

echo
if [ $failed -eq 0 ]; then
  echo "All done. PDFs are in $(pwd)/compiled/"
else
  echo "$failed edition(s) failed. The others are in $(pwd)/compiled/"
  exit 1
fi
