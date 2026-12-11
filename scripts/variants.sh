#!/bin/bash
# The same documentation built with each layout code, side by side, in parallel.
OUT="$1"
build() { uv run --group docs sphinx-build -q -a -b html docs "$OUT/$1" -d "docs/_build/doctrees-${1//\//-}"; }
for code in "lHh LpR lff" "hHh LpR fff" "hhh lpr fff" "hHr LpR lfr" "Hhh lpr fff" "Lhh lpr lff"; do
  DAISY_LAYOUT="$code" build "layouts/${code// /-}" &
done
DAISY_NAVBAR_CENTER=navbar-nav build "header-links" &
DAISY_SOURCE_SIDEBAR=1 build "source-sidebar" &
DAISY_FOOTER_ICONS=1 build "footer-icons" &
DAISY_NAVBAR_IN_SIDEBAR=1 build "header-links-in-sidebar" &
DAISY_SECONDARY_BY_PAGE=1 build "secondary-by-page" &
DAISY_VERSION_BANNER=dev build "versions/banner" &
DAISY_VERSION_BANNER=none build "versions/no-match" &
wait
