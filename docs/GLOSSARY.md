# Glosario canónico BOE (ES) <-> Catala (EN)

Toda declaración (`scope`, `structure`, `enumeration`, campo o variable) en `src/` debe usar exactamente el identificador inglés de esta tabla.

## Tipos transversales (`Fiscal_types`)

| Término BOE / AEAT | Identificador Catala | Tipo / Notas |
| :--- | :--- | :--- |
| Ejercicio fiscal | `tax_year` | `integer` (ej. `2026`) |
| Fecha de devengo | `accrual_date` | `date` (art. 12/13 LIRPF; por defecto 31-12) |
| Comunidad Autónoma | `AutonomousCommunity` | `enumeration` en `Fiscal_types` |
| Modalidad de tributación | `FilingMode` | `Individual` / `Joint` |
| Grado de discapacidad | `DisabilityLevel` | `None` / `Between33And65` / `AtLeast65` |
| Ayuda de terceras personas / movilidad reducida | `requires_assistance_or_reduced_mobility` | `boolean` |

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
