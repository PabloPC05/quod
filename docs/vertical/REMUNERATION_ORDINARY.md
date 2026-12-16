# Caso ordinario de remuneración: trabajo, administrador y profesional

Generado por `python3 engine/vertical_remuneration.py docs --write`. No editar a mano: el test
`tests/engine/test_vertical_remuneration.py` compara este texto con el fichero.

Perfil **sintético**: `socio_a` (persona física residente en Galicia) y `sociedad_x` (no cotizada,
territorio común). Ninguna cifra es un dato real ni una recomendación; ningún módulo está
`validado_aeat` y esta ejecución **no** acredita exactitud frente a la AEAT.

## 1. Qué hay en cada canal

| Canal | Base liquidable general | Retención | Cotización | IVA |
| :--- | ---: | :--- | :--- | :--- |
| `laboral` | `determined` 31.804,00 | `determined` 7.416,00 | `determined` 183,00 | `not_applicable` |
| `administrador` | `determined` 42.400,00 | `unavailable` | `unavailable` | `not_applicable` |
| `profesional` | `determined` 12.000,00 | `determined` 1.950,00 | `unavailable` | `determined` 2.730,00 |

## 2.1. Canal `laboral`

| Concepto | Actor | Estado | Importe | Evidencia |
| :--- | :--- | :--- | ---: | :--- |
| base de cotización mensual del Régimen General (arts. 147 y 148 LGSS) | `socio_a` | determined | 3.000,00 | `Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase.contribution_base` |
| cuota del trabajador de un mes (art. 145 LGSS) | `socio_a` | determined | 183,00 | `Ss_contribution_quota.SsGeneralRegimeContributionQuota.employee_contribution` |
| retención del trabajo a cuenta del IRPF (art. 101.1 LIRPF) | `socio_a` | determined | 7.416,00 | `Withholdings.EmploymentWithholdingRate.withholding_amount` |
| IVA de la remuneración | `socio_a` | not_applicable | — | `compensation.contract_kind` |
| retribución íntegra del trabajo (arts. 17 y 18 LIRPF) | `socio_a` | determined | 36.000,00 | `Employment_gross.GrossEmploymentIncome.gross_employment_income` |
| rendimiento neto del trabajo (arts. 19 y 20 LIRPF) | `socio_a` | determined | 31.804,00 | `Employment_net.NetEmploymentIncome.net_employment_income` |
| base liquidable general (arts. 50-55 LIRPF) | `socio_a` | determined | 31.804,00 | `Tax_base_reductions.TaxableBases.general_taxable_base` |
| base liquidable del ahorro (arts. 50-55 LIRPF) | `socio_a` | determined | 0,00 | `Tax_base_reductions.TaxableBases.savings_taxable_base` |
| cuota íntegra estatal (art. 62 LIRPF) | `socio_a` | determined | 3.326,10 | `State_gross_tax.StateGrossTax.state_gross_tax` |
| cuota líquida estatal (art. 67 LIRPF, con las deducciones de los arts. 68 y 69) | `socio_a` | determined | 3.326,10 | `State_deductions.StateNetTaxLiability.state_net_tax_liability` |
| cuota líquida autonómica de Galicia (art. 77 LIRPF) | `socio_a` | determined | 3.188,94 | `Galicia_tax_liability.GaliciaTaxLiability.regional_net_tax_liability` |
| cuota diferencial (arts. 79 y 99 LIRPF): cuota líquida menos retenciones | `socio_a` | determined | -900,96 | `State_deductions.StateNetTaxLiability.state_net_tax_liability` |

Flujos (no se suman a la carga):

- `cotizacion_ss` de `socio_a`: 2.196,00 — arts. 147, 145 y 146 LGSS: base de 3.000,00 y cuota del trabajador de 183,00 al mes, con 12 mensualidades declaradas; tipos y bases son parámetros sintéticos (ADR 016 §1). Es gasto deducible del art. 19.2.a) LIRPF y, a la vez, caja del trabajador: se publica una vez y no se suma a la carga
- `retencion` de `socio_a`: 7.416,00 — art. 101.1 LIRPF y arts. 82 a 86 RIRPF: tipo 0,2060 sobre 36.000,00, con la base del art. 83 y el mínimo del art. 84 declarados (no hay módulo que los calcule). Art. 99 LIRPF: minora la cuota diferencial

- perfil sintético: no corresponde a ninguna persona ni sociedad real
- la cotización del Régimen General la calculan W4-SS-01 y W4-SS-02 y se pasa al art. 19.2.a) LIRPF: 2.196,00 al año, no el cero que declaraba el hecho
- retribución del trabajo imputada a 2026 por exigibilidad (2026-06-30)

## 2.2. Canal `administrador`

| Concepto | Actor | Estado | Importe | Evidencia |
| :--- | :--- | :--- | ---: | :--- |
| retribución devengada por el cargo (art. 217.2 LSC) | `socio_a` | determined | 30.000,00 | `Lsc_director_remuneration.LscDirectorRemunerationMaximum.total_annual_remuneration` |
| exceso sobre el máximo aprobado por la junta (art. 217.3 LSC) | `socio_a` | determined | 0,00 | `Lsc_director_remuneration.LscDirectorRemunerationMaximum.excess_remuneration` |
| participación en beneficios máxima que permite el art. 218 LSC (tope, no devengo) | `socio_a` | determined | 5.000,00 | `Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount.profit_sharing_amount` |
| retribución ejecutiva percibible (art. 249.4 LSC) | `socio_a` | determined | 18.000,00 | `Lsc_director_remuneration.LscExecutiveDirectorContract.payable_executive_remuneration` |
| cuantías que la LSC deja fuera de la retribución | `socio_a` | `unavailable` (W4-LSC-05, ADR-020) | — | `—` |
| gasto no deducible en la sociedad (art. 15.a) LIS) | `sociedad_x` | determined | 30.000,00 | `Lis_non_deductible_expenses.LisNonDeductibleExpenses.non_deductible_expenses` |
| gasto deducible en la sociedad (art. 15.e), párrafo cuarto, LIS) | `sociedad_x` | determined | 18.000,00 | `Lis_non_deductible_expenses.LisNonDeductibleExpenses.deductible_expenses` |
| renta computable de la autónoma societaria (art. 308.1.c) regla 1.ª LGSS) | `socio_a` | determined | 48.000,00 | `Ss_autonomo_societario.SsCorporateAutonomoComputableIncome.computable_income` |
| base de cotización definitiva del RETA (art. 308.1.c) regla 3.ª LGSS) | `socio_a` | determined | 3.500,00 | `Ss_autonomo_societario.SsCorporateAutonomoContributionFloor.definitive_base` |
| cuota de RETA de la autónoma societaria (art. 308.1.b LGSS) | `socio_a` | `unavailable` (W4-SS-04, W4-SS-05) | — | `—` |
| retención del cargo (art. 101.2 LIRPF) | `socio_a` | `unavailable` (W1-18) | — | `—` |
| IVA de la retribución de la administradora | `socio_a` | not_applicable | — | `compensation.contract_kind` |
| retribución íntegra del trabajo (arts. 17 y 18 LIRPF) | `socio_a` | determined | 48.000,00 | `Employment_gross.GrossEmploymentIncome.gross_employment_income` |
| rendimiento neto del trabajo (arts. 19 y 20 LIRPF) | `socio_a` | determined | 42.400,00 | `Employment_net.NetEmploymentIncome.net_employment_income` |
| base liquidable general (arts. 50-55 LIRPF) | `socio_a` | determined | 42.400,00 | `Tax_base_reductions.TaxableBases.general_taxable_base` |
| base liquidable del ahorro (arts. 50-55 LIRPF) | `socio_a` | determined | 0,00 | `Tax_base_reductions.TaxableBases.savings_taxable_base` |
| cuota íntegra estatal (art. 62 LIRPF) | `socio_a` | determined | 5.167,50 | `State_gross_tax.StateGrossTax.state_gross_tax` |
| cuota líquida estatal (art. 67 LIRPF, con las deducciones de los arts. 68 y 69) | `socio_a` | determined | 5.167,50 | `State_deductions.StateNetTaxLiability.state_net_tax_liability` |
| cuota líquida autonómica de Galicia (art. 77 LIRPF) | `socio_a` | determined | 5.019,75 | `Galicia_tax_liability.GaliciaTaxLiability.regional_net_tax_liability` |
| cuota diferencial (arts. 79 y 99 LIRPF) | `socio_a` | `unavailable` (W1-18) | — | `—` |

Flujos (no se suman a la carga):

- `cotizacion_ss` de `socio_a`: 3.600,00 — cotización de RETA satisfecha según los hechos (dato declarado, no un cero): es gasto de la renta y caja de la actora; la cuota marginal sigue bloqueada por W4-SS-04

- perfil sintético: administradora de una sociedad no cotizada en territorio común
- art. 217.1 LSC: la gratuidad del cargo y el sistema estatutario los publica el módulo, no se presumen
- art. 217.3 LSC: el exceso se mide sobre el agregado del consejo, no administrador a administrador
- art. 218.2 LSC: el porcentaje estatutario y el acordado por la junta entran declarados y el módulo publica el aplicable (0,1000); W4-LSC-06 sigue `pendiente`
- la retribución entra en el IRPF como rendimiento del trabajo (art. 17.2.e) LIRPF, ADR 020 §1) y el gasto de la sociedad se separa en fondos propios (art. 15.a) LIS) y alta dirección (art. 15.e) LIS)
- art. 305.2.b) LGSS: la inclusión en el RETA del administrador societario que publica el módulo es obligatoria con los hechos declarados
- la renta computable del RETA (art. 308.1.c) regla 1.ª) se compone con la retribución que la LSC califica: la cuantía fuera de cobertura no entra porque su calificación fiscal está en unknown, y la participación en beneficios se publica como tope estatutario, no como devengo
- el 2.000,00 del art. 19.2.f) LIRPF entra con el hecho `active_worker = renta del trabajo > 0` que usa el resto de la ruta; que la retribución del cargo sea trabajo en activo a ese efecto es una calificación previa que esta ejecución no decide
- retribución del trabajo imputada a 2026 por exigibilidad (2026-12-31)

## 2.3. Canal `profesional`

| Concepto | Actor | Estado | Importe | Evidencia |
| :--- | :--- | :--- | ---: | :--- |
| retención de la actividad profesional (art. 95.1 RIRPF) | `socio_a` | determined | 1.950,00 | `Pf_professional_activity_withholding.PfProfessionalActivityWithholding.withholding_amount` |
| base imponible del IVA de la factura (art. 78 LIVA) | `socio_a` | determined | 13.000,00 | `Iva_taxable_base.IvaTaxableBase.taxable_base` |
| cuota de IVA devengada y repercutida (arts. 88 y 90 LIVA) | `socio_a` | determined | 2.730,00 | `Iva_tax_rate.IvaTaxAmount.accrued_vat_amount` |
| techo formal de la cuota de IVA deducible del pagador (art. 97 LIVA) | `sociedad_x` | determined | 2.730,00 | `Iva_deduction_requirements.IvaDeductionFormalRequirements.deductible_amount` |
| cuota de IVA soportada deducible por el pagador (arts. 92 a 94 LIVA) | `sociedad_x` | `unavailable` (W4-IVA-05) | — | `—` |
| renta computable de la actividad para el RETA (art. 308.1.c) regla 1.ª LGSS) | `socio_a` | determined | 15.600,00 | `Ss_reta_computable_income.SsRetaComputableIncome.computable_income` |
| promedio mensual de la renta computable neta (art. 308.1.a) regla 1.ª y 308.1.c) regla 3.ª LGSS) | `socio_a` | determined | 1.261,00 | `Ss_reta_computable_income.SsRetaMonthlyAverageIncome.monthly_average_net_income` |
| cuota de RETA de la autónoma (art. 308.1.b LGSS) | `socio_a` | `unavailable` (W4-SS-04, W4-SS-05) | — | `—` |
| base liquidable general (arts. 50-55 LIRPF) | `socio_a` | determined | 12.000,00 | `Tax_base_reductions.TaxableBases.general_taxable_base` |
| base liquidable del ahorro (arts. 50-55 LIRPF) | `socio_a` | determined | 0,00 | `Tax_base_reductions.TaxableBases.savings_taxable_base` |
| cuota íntegra estatal (art. 62 LIRPF) | `socio_a` | determined | 612,75 | `State_gross_tax.StateGrossTax.state_gross_tax` |
| cuota líquida estatal (art. 67 LIRPF, con las deducciones de los arts. 68 y 69) | `socio_a` | determined | 612,75 | `State_deductions.StateNetTaxLiability.state_net_tax_liability` |
| cuota líquida autonómica de Galicia (art. 77 LIRPF) | `socio_a` | determined | 558,99 | `Galicia_tax_liability.GaliciaTaxLiability.regional_net_tax_liability` |
| cuota diferencial (arts. 79 y 99 LIRPF): cuota líquida menos retenciones | `socio_a` | determined | -778,26 | `State_deductions.StateNetTaxLiability.state_net_tax_liability` |

Flujos (no se suman a la carga):

- `retencion` de `socio_a`: 1.950,00 — art. 95.1 RIRPF: tipo aplicado 0.1500 sobre los ingresos íntegros, con el tramo de inicio resuelto por W4-PF-03 y el tipo entregado por W1-18. Art. 99 LIRPF: minora la cuota diferencial
- `iva_repercutido_recuperable` de `socio_a`: 2.730,00 — art. 78 LIVA: el IVA repercutido es caja que la profesional ingresa en Hacienda, no ingreso de la actividad; la renta neta entra como hecho declarado (arts. 27-32 LIRPF)
- `cotizacion_ss` de `socio_a`: 3.600,00 — cotización de RETA satisfecha según los hechos (dato declarado, no un cero): es gasto de la actividad y caja de la actora; la cuota marginal sigue bloqueada por W4-SS-04

- perfil sintético: la renta de actividad entra declarada como neta (arts. 27-32 LIRPF)
- la renta de actividad entra declarada como neta (arts. 27-32 LIRPF) y la retención del art. 95.1 la calcula la cadena W1-18 → W4-PF-03; el IVA repercutido es flujo, no ingreso
- art. 308.1.c) regla 2.ª LGSS: el tipo de la deducción por gastos genéricos sale del hecho declarado —alta al amparo de las letras b) y e) del art. 305.2: sí— y no de una constante del motor; la letra del art. 305.2 es una calificación jurídica sobre el control efectivo que esta ejecución no presume
- renta de actividad profesional declarada como neta (arts. 27-32 LIRPF); la retención del art. 95.1 la calcula la cadena: art. 95.1 RIRPF: tipo aplicado 0.1500 sobre los ingresos íntegros, con el tramo de inicio resuelto por W4-PF-03 y el tipo entregado por W1-18

## 3. Marginal real (Δcuota por Δrenta, dos ejecuciones)

| Canal | Δrenta | Δbase liquidable general | Δcuota estatal | Δcuota autonómica | Tasa estatal sobre la base | Tasa autonómica sobre la base |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `laboral` | 1.000,00 | 939,04 | 140,86 | 139,92 | 0.150004 | 0.149003 |
| `administrador` | 1.000,00 | 1.000,00 | 185,00 | 184,00 | 0.185000 | 0.184000 |
| `profesional` | 1.000,00 | 1.000,00 | 108,75 | 90,39 | 0.108750 | 0.090390 |

Las tasas son Δcuota/Δbase en fracción exacta; no hay ninguna tabla de tipos escrita en el motor.
Δcuota/Δrenta no coincide con la del tramo cuando el incremento mueve también la cotización.

## 4. Frontera del umbral de la escala estatal

Tramos que publica `State_gross_tax.StateGeneralScale` (suelo, anchura, tipo):

| Suelo | Anchura | Tipo |
| ---: | ---: | ---: |
| 0,00 | 12.450,00 | 0,0950 |
| 12.450,00 | 7.750,00 | 0,1200 |
| 20.200,00 | 15.000,00 | 0,1500 |
| 35.200,00 | 24.800,00 | 0,1850 |
| 60.000,00 | 240.000,00 | 0,2250 |
| 300.000,00 | en adelante | 0,2450 |

| Base declarada | Base liquidable general | Δcuota estatal | Δcuota autonómica | Tasa estatal | Tasa autonómica | Tasa total |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 11.450,00 | 11.450,00 | 95,00 | 90,00 | 0.095000 | 0.090000 | 0.185000 |
| 12.449,99 | 12.449,99 | 120,00 | 102,31 | 0.120000 | 0.102310 | 0.222310 |
| 12.450,00 | 12.450,00 | 120,00 | 102,31 | 0.120000 | 0.102310 | 0.222310 |
| 12.450,01 | 12.450,01 | 120,00 | 102,31 | 0.120000 | 0.102310 | 0.222310 |

`u − Δ` es el incremento que **termina** exactamente en el umbral y por eso paga el tramo bajo;
`u − 0,01` es el mismo incremento cruzando el umbral por un céntimo y paga ya el tramo alto: la
frontera está en el último céntimo, y el céntimo de diferencia lo pone el test, no este informe.

## 5. Lo que queda en unknown

- **W1-18**: el importe de la retención del art. 101.2 no tiene *scope* que lo aplique
- **W4-IVA-05**: sin `IvaDeductionRight` no hay cuota deducible del pagador, solo el techo del art. 97
- **W4-SS-04**: la cuota de RETA de la autónoma societaria no tiene módulo con código
- **Calificación fiscal de las cuantías fuera de la LSC**: sin ADR; no se presentan como
  retribución del trabajo ni como liberalidad.
- **Validación AEAT**: ninguna. No hay golden ni casilla del Manual que recorra estos canales; el
  techo de cada módulo es el que declara `docs/COVERAGE.md`.

## 6. Parámetros sintéticos de cotización

No están en `sources/` (ADR 016 §1) y **no son la tabla de 2026**:

- Base mínima (salario mínimo de prueba): 1.200,00 al mes.
- Base máxima: 4.000,00 al mes.
- Base mínima del grupo 7 del Régimen General: 1.200,00.
- Mensualidades declaradas: 12.

| Contingencia | Empresa | Trabajadora |
| :--- | ---: | ---: |
| `CommonContingencies` | 0.20 | 0.05 |
| `Unemployment` | 0.05 | 0.01 |
| `VocationalTraining` | 0.005 | 0.001 |

