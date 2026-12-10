# ADR-002: «Edad superior a» y «mayores de» N años

- **Fecha:** 2026-12-10
- **Estado:** Aceptado
- **Artículos afectados:** LIRPF 33.4.b), 38.3, 57.2, 59.1, 59.2 (y cualquier umbral de edad futuro con la misma redacción); RIRPF 42.1.
- **Fuentes:** BOE (`legalize-es`, fijado en `sources/MANIFEST.json`); Manual Práctico de Renta 2025 de la AEAT, «Mínimo del contribuyente» (https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c14-adecuacion-impuesto-circunstancias-personales/minimo-contribuyente.html).

**Integrado en ADR 003.** La regla de este ADR es la fila «mayor de / edad superior a N años» de `docs/ADR/003-convenciones-de-modelado.md` §1.3, que sigue siendo la norma transversal de Quod; este documento conserva el razonamiento y la fuente AEAT del criterio.

## Contexto y ambigüedad detectada

La LIRPF fija umbrales de edad con dos redacciones: «una edad superior a 65 años» / «superior a 75 años» (art. 57.2) y «mayores de 65 años» (arts. 33.4.b, 38.3, 59.1). Leídas sobre la edad en años cumplidos, admiten dos interpretaciones: 66 o más años cumplidos (lectura estricta) o 65 o más (quien ha cumplido 65 ya tiene más de 65 años). Los agentes de la Oleada 1 habían modelado la estricta (`> 65`).

El Manual Práctico de la AEAT, al explicar el incremento del art. 57.2, habla de «contribuyentes de edad igual o superior a 65 años o a 75 años»: la Administración aplica el incremento con 65 o 75 años cumplidos a la fecha de devengo.

## Decisión adoptada

En todo Quod, «edad superior a N años» y «mayor de N años» se modelan como `completed_age >= N`, con `completed_age` de `Fiscal_types.CompletedAge` a la fecha que fije la norma (fecha de devengo por el art. 61.3.ª para los mínimos; fecha de la transmisión para los arts. 33.4.b y 38.3, que el llamador aporta). Se aplica a:

- `Minimo_personal`: arts. 57.2 (65 y 75) y 59.1–59.2 (65 y 75).
- `Capital_gains_rules`: art. 33.4.b).
- `Capital_gains_exemptions`: art. 38.3 / RIRPF 42.1.

## Consecuencias y pruebas asociadas (`tests/golden_aeat/`)

- Los tests de frontera en 65 y 75 años exactos esperan ahora el incremento o la exención.
- Validación pendiente en la Wave Gate 3: al menos un caso de Renta WEB con un contribuyente que cumpla 65 años dentro del ejercicio, para confirmar el criterio al céntimo.
- Si una consulta vinculante de la DGT fijara la lectura estricta, se cambia la comparación en los tres módulos y este ADR pasa a «Reemplazado».
