#!/usr/bin/env bash
# Bouwt de verkleinde bestanden die de site laadt.
# Bronbestanden: assets/css/styles.css + techbuilds-tokens.css en assets/js/main.js.
# Gebruik: bash tools/build.sh   (vereist Node.js; npx haalt de tools op)
set -euo pipefail
cd "$(dirname "$0")/.."
npx --yes clean-css-cli@5 -O1 --inline local -o assets/css/site.min.css assets/css/styles.css
npx --yes terser@5 assets/js/main.js --compress --mangle --comments false -o assets/js/main.min.js
npx --yes terser@5 assets/js/product-story.js --compress --mangle --module --comments false -o assets/js/product-story.min.js
ls -l assets/css/site.min.css assets/js/main.min.js assets/js/product-story.min.js
