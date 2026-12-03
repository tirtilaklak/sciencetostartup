# Working on the ScienceToStartup field guide

The public pages are built from the source in this repository. Edit the appropriate generator in `scripts/`, the shared interface in `web/` or the reviewed record in `data/`. The README’s build instructions explain how to produce a new snapshot and verify the committed files.

Keep a figure’s source, date, unit and business scope together. Distinguish company statements from third-party estimates. Use the editorial instructions when changing a record and the contribution guide when proposing a correction. Keep frozen research editions and the provenance of attributed material intact.

Install the pinned frontend packages with `npm ci`. Build into an empty directory with `python3 scripts/build_public_snapshot.py --output build/public-snapshot`. Run the tests for the changes and use `python3 scripts/build_public_snapshot.py --verify` to compare the committed snapshot with a fresh build.

See [README.md](README.md), [EDITORIAL.md](EDITORIAL.md) and [CONTRIBUTING.md](CONTRIBUTING.md).
