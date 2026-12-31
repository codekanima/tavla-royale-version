# Tavla Royale version file

The game reads `version.json` to tell players about updates:
https://dasunlakshitha.github.io/tavla-royale-version/version.json

**When a release is live for everyone in the store:** Actions > Release live in store >
Run workflow, and type its version name (like `1.1.0`).

**To force an update:** edit `minimum` in `version.json` by hand. Players below it cannot play
until they update, so it can never be above `latest`.
