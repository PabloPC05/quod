# Glosario canónico BOE (ES) <-> Catala (EN)

Toda declaración (`scope`, `structure`, `enumeration`, campo o variable) en `src/` debe usar exactamente el identificador inglés de esta tabla.

## Tipos transversales (`Fiscal_types`)

| Término BOE / AEAT | Identificador Catala | Tipo / Notas |
| :--- | :--- | :--- |
| Período impositivo (arts. 12 y 13 LIRPF) | `TaxPeriod` | `scope` con `tax_year`, `deceased_on`, `period_start`, `accrual_date`, `period_end` |
| Ejercicio fiscal | `tax_year` | `integer` (ej. `2026`); entrada de `TaxPeriod` |
| Fecha de fallecimiento del contribuyente | `deceased_on` | `optional of date`; entrada de `TaxPeriod` (art. 13 LIRPF) |
| Inicio del período impositivo | `period_start` | `date`; salida de `TaxPeriod` (1 de enero del ejercicio) |
| Fecha de devengo | `accrual_date` | `date`; salida de `TaxPeriod` (31-12 o fecha de fallecimiento, arts. 12.2 y 13.2) |
| Fin del período impositivo | `period_end` | `date`; salida de `TaxPeriod` (coincide con `accrual_date`) |
| Edad cumplida a una fecha (art. 61.3.ª LIRPF) | `CompletedAge` | `scope` con `birth_date`, `reference_date` y `completed_age` |
| Fecha de nacimiento | `birth_date` | `date`; entrada de `CompletedAge` |
| Fecha de referencia del cómputo | `reference_date` | `date`; entrada de `CompletedAge` (usar `TaxPeriod.accrual_date`) |
| Edad cumplida | `completed_age` | `integer`; salida de `CompletedAge` |
| Comunidad Autónoma de régimen común | `CommonRegimeAutonomousCommunity` | `enumeration` de 15 valores (tabla siguiente) |
| Territorio Histórico del País Vasco | `BasqueHistoricalTerritory` | `Alava` / `Bizkaia` / `Gipuzkoa` |
| Territorio foral | `ForalTerritory` | `Navarre` / `Basque content BasqueHistoricalTerritory` |
| Ciudad con Estatuto de Autonomía | `AutonomousCity` | `Ceuta` / `Melilla` (art. 68.4 y DA 32.ª LIRPF) |
| Territorio de residencia habitual (art. 72 LIRPF) | `ResidenceTerritory` | `CommonRegime content …` / `ForalRegime content …` / `CityRegime content …` / `AbroadRegime` (arts. 8.2, 10.1 y 65) |
| Modalidad de tributación | `FilingMode` | `Individual` / `Joint` |
| Grado de discapacidad | `DisabilityLevel` | `None` / `Between33And65` / `AtLeast65` |
| Ayuda de terceras personas / movilidad reducida | `requires_assistance_or_reduced_mobility` | `boolean` |

La enumeración antigua `AutonomousCommunity` está retirada: mezclaba regímenes y territorios. Las decisiones están en `docs/ADR/001-territorio-fiscal.md`.

## Aritmética fiscal (`Fiscal_math`)

Escala progresiva por tramos, común a todas las escalas del Impuesto: la general del art. 63.1, las
del ahorro de los arts. 66.1 y 66.2, la de residentes en el extranjero del art. 65, las 15 escalas
autonómicas y la cuota de retención del art. 85.1 RIRPF. El módulo no contiene cifras legales: cada
escala entra como lista de tramos.

| Término BOE / AEAT | Identificador Catala | Tipo / Notas |
| :--- | :--- | :--- |
| Escala progresiva por tramos (arts. 63.1, 65 y 66 LIRPF) | `ProgressiveScale` | `scope` con `scale_brackets`, `base_amount` y `scale_gross_tax` |
| Tramo de la escala (fila de la tabla) | `ScaleBracket` | `structure` con `bracket_floor`, `bracket_width` y `applicable_rate` |
| Base liquidable – Hasta euros (límite inferior del tramo) | `bracket_floor` | `money`; campo de `ScaleBracket` |
| Resto base liquidable – Hasta euros (amplitud del tramo) | `bracket_width` | `optional of money`; `Absent` = «En adelante» |
| Tipo aplicable – Porcentaje | `applicable_rate` | `decimal`; tipo del tramo |
| Escala aplicada (tabla de tramos completa) | `scale_brackets` | `list of ScaleBracket`; entrada de `ProgressiveScale` |
| Base sobre la que se aplica la escala | `base_amount` | `money`; entrada de `ProgressiveScale` |
| Cuota íntegra de la escala (columna «Cuota íntegra – Euros») | `scale_gross_tax` | `money`; salida de `ProgressiveScale` |

`scale_gross_tax` no es la cuota íntegra estatal del art. 62 (`state_gross_tax`): es la cuota que
produce una escala, que la cuota íntegra estatal suma y minora con el mínimo personal y familiar
(art. 63.1.2.º).

## Comunidades Autónomas de régimen común (`CommonRegimeAutonomousCommunity`)

Las 15 comunidades autónomas del art. 4.1 LIRPF con régimen común (las 17 menos el País Vasco y Navarra):

| Término BOE | Identificador Catala |
| :--- | :--- |
| Andalucía | `Andalusia` |
| Aragón | `Aragon` |
| Asturias | `Asturias` |
| Illes Balears | `BalearicIslands` |
| Canarias | `CanaryIslands` |
| Cantabria | `Cantabria` |
| Castilla y León | `CastileAndLeon` |
| Castilla-La Mancha | `CastileLaMancha` |
| Cataluña | `Catalonia` |
| Extremadura | `Extremadura` |
| Galicia | `Galicia` |
| La Rioja | `LaRioja` |
| Madrid | `Madrid` |
| Murcia | `Murcia` |
| Comunidad Valenciana | `ValencianCommunity` |

## LIRPF — Ley 35/2006

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Rendimientos íntegros del trabajo | `gross_employment_income` | Art. 17 |
| Gastos deducibles del trabajo | `deductible_employment_expenses` | Art. 19 |
| Rendimiento neto del trabajo | `net_employment_income` | Art. 19 |
| Reducción por rendimientos del trabajo | `employment_income_reduction` | Art. 20 |
| Base imponible general | `general_tax_base` | Art. 48 |
| Base imponible del ahorro | `savings_tax_base` | Art. 49 |
| Base liquidable general | `general_taxable_base` | Art. 50 |
| Base liquidable del ahorro | `savings_taxable_base` | Art. 50 |
| Mínimo del contribuyente | `taxpayer_personal_allowance` | Art. 57 |
| Mínimo por descendientes | `descendants_allowance` | Art. 58 |
| Mínimo por ascendientes | `ascendants_allowance` | Art. 59 |
| Mínimo por discapacidad | `disability_allowance` | Art. 60 |
| Escala general estatal | `state_general_scale` | Art. 63 |
| Cuota íntegra estatal | `state_gross_tax` | Art. 62-66 |
| Cuota íntegra autonómica | `regional_gross_tax` | Art. 73-77 |
| Cuota líquida | `net_tax_liability` | Art. 67 / 77 |
| Cuota diferencial | `final_tax_due` | Art. 79 |
