# AEAT Open HTTP CLIs

`renta-open-cli/` and `sociedades-open-cli/` were recovered from
[`PabloPC05/quod-loop@846749c2`](https://github.com/PabloPC05/quod-loop/commit/846749c2677359bf1301a9c471188cdd8902b08c).
They use direct HTTP requests and do not automate a browser.

Run with Node.js 24 or newer, which can execute the TypeScript files directly:

```sh
node tools/renta-open-cli/cli.ts probe --json --min-delay-ms 2000
node tools/renta-open-cli/cli.ts simulate --input declaration.json --cache-dir .cache/renta-open --min-delay-ms 2000 --json
node tools/sociedades-open-cli/cli.ts probe --json --min-delay-ms 2000
node tools/sociedades-open-cli/cli.ts simulate --input declaration.json --cache-dir .cache/sociedades-open --min-delay-ms 2000 --json
```

`probe` checks whether the official simulator responds. `simulate` accepts the
CLI's supported input formats and caches retrieved results under `--cache-dir`;
the 2000 ms minimum delay spaces requests to the AEAT. Keep and inspect that
cache as official evidence for Renta WEB Open 2025 (phase 1.3 of
[`docs/PLAN.md`](../docs/PLAN.md)) and Sociedades WEB Open 2025 (phase 3).

Unit tests can be run with:

```sh
node --test tools/renta-open-cli/cli.test.ts tools/sociedades-open-cli/cli.test.ts
```

The recovered tests expect `tmp/renta_open_sample.html` and
`tmp/sociedades_open_sample.html`. Those snapshots are not present in this
repository or in the archived commit, so the test command currently stops
before running assertions unless those original samples are supplied. No
runtime compatibility edits were needed for Node.js 24.
