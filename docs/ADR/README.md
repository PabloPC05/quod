# Decisiones de modelado (ADR)

Cada ADR recoge una duda de interpretación o de modelado, su fuente y la decisión. La plantilla es
[`000-template.md`](000-template.md).

Los ADR, `docs/COVERAGE.md` y el texto de los módulos de `src/` citan rutas que salieron del árbol el
2026-12-31: `docs/wave*_backlog/`, `docs/WAVE*_BACKLOG.json`, `docs/ticket_reports/`, `docs/AUDIT_*`,
`docs/reports/`, `docs/glossary_proposals/`, `docs/archive/` y los orquestadores de `scripts/`. Se
conservan íntegras en el tag [`archive/2026-12/pre-limpieza-motor`](https://github.com/PabloPC05/quod/tree/archive/2026-12/pre-limpieza-motor).

| Ruta citada | Equivalente vigente |
| :--- | :--- |
| Backlogs y specs congeladas | [`contracts/`](../../contracts/): módulo, tests, artículos, umbrales e interfaz de cada ticket |
| `docs/ticket_reports/<ticket>__<rol>.json` | [`docs/AUDIT_REGISTRY.json`](../AUDIT_REGISTRY.json): resumen y SHA-256 de cada cierre |
