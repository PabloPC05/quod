# AEAT Open HTTP CLIs

`renta-open-cli/` and `sociedades-open-cli/` were recovered from
[`PabloPC05/quod-loop@846749c2`](https://github.com/PabloPC05/quod-loop/commit/846749c2677359bf1301a9c471188cdd8902b08c).
They use direct HTTP requests and do not automate a browser.

Run with Node.js 24 or newer, which can execute the TypeScript files directly:

```sh
node tests/golden_aeat/capture/renta-open-cli/cli.ts probe --json --min-delay-ms 2000
node tests/golden_aeat/capture/renta-open-cli/cli.ts simulate --input declaration.json --cache-dir .cache/renta-open --min-delay-ms 2000 --json
node tests/golden_aeat/capture/sociedades-open-cli/cli.ts probe --json --min-delay-ms 2000
node tests/golden_aeat/capture/sociedades-open-cli/cli.ts simulate --input declaration.json --cache-dir .cache/sociedades-open --min-delay-ms 2000 --json
```

`probe` checks whether the official simulator responds. `simulate` accepts the
CLI's supported input formats and caches retrieved results under `--cache-dir`;
the 2000 ms minimum delay spaces requests to the AEAT. Keep and inspect that
cache as official evidence for Renta WEB Open 2025 (phase 1.3 of
[`docs/PLAN.md`](../../../docs/PLAN.md)) and Sociedades WEB Open 2025 (phase 3).

Renta input JSON can set `declarante`, `conyuge`, `hijo_menor`, and
`descendiente_mayor` fields. A spouse selects married status by default and
requests joint calculation (`individual: false`); set `individual: true` to
calculate only the declarant. `aportacion_plan_pensiones` writes casilla `0465`
(the same value can be supplied under `casillas`). Example:

```json
{
  "individual": false,
  "conyuge": { "nif": "87654321X", "nombre": "PERSONA PRUEBA", "fnac": "02/02/1990", "sexo": "M", "ccaa": "MADRID" },
  "hijo_menor": { "nombre": "MENOR PRUEBA", "fnac": "03/03/2018" },
  "aportacion_plan_pensiones": "1200,00"
}
```

The result's `casillas` object includes codes parsed from the summary table and
recognized labels when Renta WEB omits the code column. Amounts are returned in
euros as numeric values with cent precision. The label map includes `0505`,
`0519`, `0520`, `0545`, `0546`, `0570`, `0571`, and `0595`.

Renta CLI unit tests are self-contained and can be run with:

```sh
node --test tests/golden_aeat/capture/renta-open-cli/cli.test.ts
```

The Renta tests use an inline ZK HTML fixture and do not require a separate
sample file. The Sociedades tests still expect `tmp/sociedades_open_sample.html`.
