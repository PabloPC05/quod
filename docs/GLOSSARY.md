# Glosario canónico BOE (ES) <-> Catala (EN)

Toda declaración (`scope`, `structure`, `enumeration`, campo o variable) en `src/` debe usar
exactamente el identificador inglés de esta tabla o de `docs/SYMBOLS_INDEX.md`.

El glosario tiene **dos destinos** desde `F3-05`, y conviene no confundirlos:

1. **Aquí, a mano,** solo lo que no se puede deducir del código: los tipos transversales (§1 y
   §2), los términos compartidos entre módulos o entre contratos `produces`/`consumes` (§4 y §5)
   y las **decisiones y notas de interpretación** de cada módulo (§6). Un término nuevo se
   propone en `docs/glossary_proposals/<ticket>.md` y lo incorpora el Integrador.
2. **En `docs/SYMBOLS_INDEX.md`, autogenerado,** el inventario completo de símbolos de `src/`
   (scopes, estructuras, enumeraciones, campos y variantes, con su tipo y su fichero). Se
   regenera con `python3 scripts/generate_symbol_index.py` y `check_repo.py` falla si está
   desactualizado, así que **no se edita a mano**: un campo local de un módulo no necesita fila
   aquí, porque nadie más lo consume y ya está indexado.

La tabla de §5 se refresca al cerrar cada tanda leyendo `src/` (identificadores que aparecen en
más de un módulo o en un contrato del backlog).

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

## Territorios forales (Oleada 2C)

Los cuatro territorios del art. 4.2 LIRPF con régimen foral propio (`docs/ADR/001-territorio-fiscal.md`).
Cada uno tiene **ley propia del IRPF**, no un tramo autonómico: su backlog es la ley foral completa
y no consume nada de `src/lirpf/2026/`. El slug nombra la carpeta de `sources/ccaa/2026/` y de
`src/ccaa/2026/`, el fragmento `docs/wave2_backlog/<slug>.json` y el prefijo de los módulos
(`<Constructor>_<bloque>`, p. ej. `Navarre_scale`); la sigla da los `id` `W2-<sigla>-NN`.

| Término BOE | Slug | Identificador Catala | Enumeración | Sigla | Régimen | ADR del territorio |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Comunidad Foral de Navarra | `navarra` | `Navarre` | `ForalTerritory` | `NA` | Convenio económico | `docs/ADR/ADR_2C_navarra_bizkaia.md` |
| Territorio Histórico de Bizkaia | `bizkaia` | `Bizkaia` (`Basque content Bizkaia`) | `BasqueHistoricalTerritory` | `BI` | Concierto económico | `docs/ADR/ADR_2C_navarra_bizkaia.md` |
| Territorio Histórico de Gipuzkoa | `gipuzkoa` | `Gipuzkoa` (`Basque content Gipuzkoa`) | `BasqueHistoricalTerritory` | `SS` | Concierto económico | `docs/ADR/ADR_2C_gipuzkoa_alava.md` |
| Territorio Histórico de Álava | `alava` | `Alava` (`Basque content Alava`) | `BasqueHistoricalTerritory` | `VI` | Concierto económico | `docs/ADR/ADR_2C_gipuzkoa_alava.md` |

| Término | Identificador / uso |
| :--- | :--- |
| Régimen foral de convenio (Navarra) o concierto (País Vasco) | `ForalRegime content ForalTerritory` en `ResidenceTerritory` |
| Ley foral del IRPF del territorio | Norma fijada en `sources/MANIFEST.json` con `ccaa: <slug>` (Navarra: Decreto Foral Legislativo 4/2008, `BON-n-2008-90013`) |
| Fragmento foral | `docs/wave2_backlog/<slug>.json` con `regime: "foral"` e `identifier: <Constructor>` |

La tabla de slugs, constructores, siglas y ADR vive en código en `scripts/orchestrate_wave2.py`
(`FORAL_TERRITORIES`); un test comprueba que los constructores existen en `Fiscal_types` y aquí.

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

## 5. Términos compartidos entre módulos (Oleada 1)

Identificadores que aparecen en **más de un módulo** de `src/lirpf/2026/` o que forman parte
de un contrato `produces`/`consumes` de `docs/WAVE1_BACKLOG.json`, y que no están ya en las
tablas transversales de arriba: son los que un agente nuevo puede reutilizar sin inventar
otro nombre para el mismo concepto legal. El inventario completo —incluidos los campos
locales de cada módulo, que no necesitan glosario porque nadie más los consume— está en
`docs/SYMBOLS_INDEX.md`, autogenerado por `scripts/generate_symbol_index.py`.

| Identificador | Módulos | Término BOE / AEAT | Artículo, tipo o nota |
| :--- | :--- | :--- | :--- |
| `abatement_amount` | `Capital_gains_exemptions` | Importe de la reducción por abatimiento | DT 9.ª, regla 1.ª, letras c) a e) |
| `abroad_general_scale` | `State_gross_tax` | — | — |
| `abroad_savings_scale` | `State_gross_tax` | — | — |
| `acquisition_value` | `Capital_gains_rules`, `Employment_gross` | Precio, contraprestación o valor de la adquisición | Art. 43.1.1.º a), párrafo 3.º |
| `article_68_1_and_68_6_deductions` | `Filing_obligation_and_modelo100`, `State_deductions` | Deducciones de los apartados 1 y 6 del art. 68 | Art. 67.1.a) |
| `article_68_2_to_68_5_deductions` | `Filing_obligation_and_modelo100`, `State_deductions` | Importe total de las deducciones de los apartados 2, 3, 4 y 5 del art. 68 | Art. 67.1.b) |
| `article_91_and_92_deductions` | `Filing_obligation_and_modelo100` | Deducciones de los arts. 91.10 y 92.4 | LIRPF 79 b) |
| `Ascendant` | `Differential_deductions`, `Minimo_personal` | Ascendiente | Arts. 59.1 y 60.2 |
| `base_scale` | `State_gross_tax` | — | — |
| `business_income_determined_by_direct_estimation` | `Business_objective_and_reductions` | Rendimiento neto de la actividad determinado con arreglo al método de estimación directa | LIRPF 32.2.2.º a) |
| `business_net_income` | `Business_objective_and_reductions` | Rendimiento neto de las actividades económicas | LIRPF 32.2.1.º y 32.3 |
| `business_net_income_after_reductions` | `Business_objective_and_reductions`, `Filing_obligation_and_modelo100`, `Tax_bases_integration` | Rendimiento neto de actividades económicas una vez aplicadas las reducciones del artículo 32 | LIRPF 32 |
| `capital_gain` | `Capital_gains_exemptions` | Ganancia patrimonial obtenida | 38 LIRPF |
| `capital_gain_or_loss` | `Capital_gains_rules` | Importe de la ganancia o pérdida patrimonial | `money` |
| `cfc_imputed_income` | `Filing_obligation_and_modelo100`, `Imputed_income`, `Tax_bases_integration` | renta imputable por transparencia fiscal internacional | 91 |
| `children` | `Differential_deductions`, `Joint_filing` | Hijos del contribuyente a 31 de diciembre | Arts. 82.1 y 82.3 |
| `children_entitled_to_descendants_allowance` | `Filing_obligation_and_modelo100`, `State_gross_tax`, `Withholdings` | Derecho de los hijos a la aplicación del mínimo por descendientes del artículo 58 | Arts. 64 y 58 |
| `company_collective_dependency_premium_reduction` | `Tax_base_reductions` | Reducción de las primas a seguros colectivos de dependencia satisfechas por la empresa, con el límite propio de 5.000 euros anuales | Arts. 51.5 y 52.1, último párrafo |
| `compensatory_pension_and_alimony_reduction` | `Filing_obligation_and_modelo100`, `Tax_base_reductions` | Reducciones del art. 55 (pensiones compensatorias y anualidades por alimentos) | Art. 55 |
| `computed_capital_gain_or_loss` | `Capital_gains_rules` | Pérdida patrimonial computada en el período | `money` |
| `corporate_transparency_imputed_income` | `Filing_obligation_and_modelo100`, `Tax_bases_integration` | Imputación de rentas del Capítulo II del Título VII del texto refundido de la Ley del Impuesto sobre Sociedades | Art. 45 |
| `deductible_expenses` | `Movable_capital_income`, `Real_estate_income` | — | — |
| `deferred_capital_loss` | `Capital_gains_rules` | Pérdida patrimonial pendiente de integrar (con signo negativo) | `money` |
| `Descendant` | `Differential_deductions`, `Minimo_personal` | Descendiente (hijo o persona asimilada por tutela o acogimiento) | Arts. 58.1 y 60.2 |
| `direct_business_net_income` | `Business_direct_estimation` | Rendimiento neto de actividades económicas | LIRPF 28.1 |
| `direct_estimation_modality` | `Business_direct_estimation` | Modalidad de estimación directa aplicable al contribuyente | LIRPF 30.1 |
| `disability_level` | `Business_objective_and_reductions`, `Differential_deductions`, `Employment_net`, `Minimo_personal` | Grado de discapacidad del contribuyente | Art. 19.2.f) LIRPF |
| `disability_plan_reduction` | `Filing_obligation_and_modelo100`, `Tax_base_reductions` | Reducciones del art. 53 (sistemas constituidos a favor de personas con discapacidad) | Art. 53 |
| `donations_deduction` | `State_deductions` | Deducciones por donativos y otras aportaciones | Art. 68.3 |
| `economic_activity_net_income_for_period` | `Withholdings` | Rendimiento neto del período | Art. 110.1.a) RIRPF |
| `effective_rate_limit` | `Differential_deductions` | Resultado de aplicar el tipo medio efectivo de gravamen a la parte de base liquidable gravada en el extranjero | Art. 80.1 b) |
| `electric_vehicle_and_charging_point_deduction` | `Filing_obligation_and_modelo100`, `State_deductions` | Deducción por adquisición de vehículos eléctricos y por instalación de puntos de recarga | DA 58.ª |
| `employment_income` | `Business_objective_and_reductions` | Rendimientos del trabajo percibidos en el período impositivo (requisito de su ausencia) | LIRPF 32.2.2.º e) |
| `employment_withholding_amount` | `Beckham_regime` | Importe de la retención sobre rendimientos del trabajo | Arts. 93.2.f) LIRPF y 114.3 RIRPF |
| `energy_efficiency_housing_deduction` | `Filing_obligation_and_modelo100`, `State_deductions` | Deducción por obras de mejora de la eficiencia energética de viviendas | DA 50.ª |
| `excess_related_party_income` | `Filing_obligation_and_modelo100`, `Tax_bases_integration` | Rendimientos del capital mobiliario correspondientes al exceso que forman parte de la renta general | Art. 46.a), párrafo segundo |
| `exempt_capital_gain` | `Capital_gains_exemptions`, `Capital_gains_rules` | Ganancia patrimonial exenta | `money` |
| `exempt_severance_income` | `Exemptions_and_accrual` | Indemnización exenta | Art. 7.e |
| `family_regime_applies` | `Beckham_regime` | El régimen especial se aplica al familiar | Arts. 93.3, 113.3, 115 y 118.4 RIRPF |
| `family_unit_modality` | `Filing_obligation_and_modelo100`, `Joint_filing`, `Tax_base_reductions` | — | — |
| `filing_mode` | `Filing_obligation_and_modelo100`, `Joint_filing`, `Tax_base_reductions` | Modalidad de tributación resultante (individual o conjunta) | Arts. 83.1 y 83.2 |
| `filing_obligation` | `Filing_obligation_and_modelo100` | Obligación de presentar declaración | LIRPF 96 |
| `food_annuities_to_children` | `Filing_obligation_and_modelo100`, `State_gross_tax` | Anualidades por alimentos a favor de los hijos previstas en la letra k) del artículo 7 | Arts. 64 y 7.k |
| `foreign_income` | `Differential_deductions` | Rentas obtenidas y gravadas en el extranjero | Art. 80.1 LIRPF |
| `foreign_income_general` | `Filing_obligation_and_modelo100` | — | — |
| `foreign_income_savings` | `Filing_obligation_and_modelo100` | — | — |
| `foreign_tax_paid_general` | `Filing_obligation_and_modelo100` | — | — |
| `foreign_tax_paid_savings` | `Filing_obligation_and_modelo100` | — | — |
| `foreign_taxed_taxable_base` | `Differential_deductions` | Parte de base liquidable gravada en el extranjero | Art. 80.1 b) |
| `foreign_work_exempt_income` | `Exemptions_and_accrual` | Rendimientos del trabajo exentos por trabajos en el extranjero | Art. 7.p |
| `general_base_gross_tax` | `State_gross_tax` | Cuota de la escala general estatal sobre la base liquidable general | Art. 63.1 |
| `general_capital_gain_or_loss` | `Filing_obligation_and_modelo100`, `Tax_bases_integration` | Ganancias y pérdidas patrimoniales excluidas las previstas en el artículo siguiente | Art. 48.b) |
| `general_exempt_income` | `Exemptions_and_accrual` | Rentas exentas del contribuyente | Art. 7 |
| `general_gross_tax` | `Filing_obligation_and_modelo100` | — | — |
| `general_tax_base_after_joint_filing` | `Tax_base_reductions` | Base imponible general una vez practicada la reducción por tributación conjunta | Arts. 50.1 y 84.2.3.º |
| `general_tax_base_after_joint_filing_reduction` | `Joint_filing` | Base imponible general una vez aplicada la reducción por tributación conjunta | Art. 84.2.3.º y 4.º |
| `gross_tax` | `Beckham_regime` | Cuota íntegra del régimen especial | Art. 93.2.e) |
| `image_rights_imputed_income` | `Filing_obligation_and_modelo100`, `Imputed_income`, `Tax_bases_integration` | cantidad a imputar por la cesión de derechos de imagen | 92.3 |
| `imputed_in_single_tax_period` | `Business_objective_and_reductions`, `Employment_gross` | Rendimiento imputado en un único período impositivo | Art. 18.2 y art. 12.1 RIRPF |
| `imputed_income` | `Real_estate_income` | Renta imputada resultante de las reglas del art. 85 (módulo `Imputed_income`, W1-10) | LIRPF 24 con remisión al 85 |
| `imputed_real_estate_income` | `Filing_obligation_and_modelo100`, `Imputed_income`, `Tax_bases_integration` | renta inmobiliaria imputada | 85.1 |
| `income_class` | `Employment_gross`, `Withholdings` | Clase de renta sujeta a tipo fijo | Arts. 101.1 a 101.10 LIRPF |
| `income_subject_to_irpf` | `Exemptions_and_accrual` | Renta sujeta al Impuesto sobre la Renta de las Personas Físicas | Art. 6.4 |
| `income_type_gross_tax` | `Differential_deductions` | Cuota íntegra del tipo de renta (general o del ahorro) | Art. 80.2 LIRPF |
| `installment_payment` | `Withholdings` | Importe a ingresar del pago fraccionado | Arts. 110 y 111.1 RIRPF |
| `international_double_taxation` | `Beckham_regime` | Deducción por doble imposición internacional del art. 80 LIRPF, reutilizada | Art. 114.2.b) b') RIRPF |
| `international_double_taxation_deduction` | `Beckham_regime`, `Differential_deductions`, `Filing_obligation_and_modelo100` | Deducción por doble imposición internacional (la menor de las dos cantidades) | Art. 80.1 |
| `irregular_work_reduction` | `Employment_gross` | Reducción del 30 por ciento por rendimientos irregulares | Art. 18.2 y 18.3 |
| `large_family_and_disability_deduction_against_final_tax_due` | `Differential_deductions`, `Filing_obligation_and_modelo100` | Importe de las deducciones del art. 81 bis que minora la cuota diferencial | Art. 81 bis.3; RIRPF 60 bis.5.3.º |
| `ley_49_2002_deduction_base` | `State_deductions` | Base de las deducciones de la Ley 49/2002 (computa en el límite del 10 % del art. 69.1) | Art. 68.3.a) y 69.1 |
| `ley_49_2002_effective_rate` | `State_deductions` | Tipo efectivo de la escala de la Ley 49/2002 aplicado por el llamador (fracción) | Art. 68.3.a); escala fuera de `sources/` |
| `lives_with_parent_of_a_member_child` | `Filing_obligation_and_modelo100`, `Joint_filing`, `Tax_base_reductions` | Convive con el padre o la madre de alguno de los hijos que forman parte de su unidad familiar | Art. 84.2.4.º, párrafo final |
| `maternity_deduction_against_final_tax_due` | `Differential_deductions`, `Filing_obligation_and_modelo100` | Importe de la deducción por maternidad que minora la cuota diferencial | Art. 81.4; RIRPF 60.5.3.º |
| `minimum_scale` | `State_gross_tax` | — | — |
| `must_file` | `Filing_obligation_and_modelo100` | Debe presentar declaración (obligación legal o solicitud de devolución) | LIRPF 96 y RIRPF 61.4 |
| `net_general_movable_capital_income` | `Filing_obligation_and_modelo100`, `Movable_capital_income`, `Tax_bases_integration` | Rendimientos netos del capital mobiliario de la renta general (apartado 4 del artículo 25) | Art. 25.4 y art. 45 |
| `net_income_before_reduction` | `Movable_capital_income`, `Real_estate_income` | Rendimiento neto calculado con arreglo al apartado 1 | LIRPF 23.2 |
| `net_movable_capital_income` | `Filing_obligation_and_modelo100`, `Movable_capital_income`, `Tax_bases_integration` | Rendimiento neto del capital mobiliario | Art. 26.1 |
| `net_real_estate_income` | `Filing_obligation_and_modelo100`, `Real_estate_income`, `Tax_bases_integration` | Rendimiento neto del capital inmobiliario (rendimiento neto total del art. 24) | LIRPF 23.1 y 24 |
| `other_income_scale` | `Beckham_regime` | Escala del art. 93.2.e).1.º sobre el resto de rentas | Art. 93.2.e).1.º |
| `other_income_scale_applied` | `Beckham_regime` | Escala del art. 93.2.e).1.º aplicada | Art. 93.2.e).1.º |
| `payments_on_account` | `Filing_obligation_and_modelo100` | Importes que minoran la cuota líquida total (letras a) a e) del art. 79) | LIRPF 79 a) a e) |
| `pending_capital_losses_from_prior_years` | `Filing_obligation_and_modelo100`, `Tax_bases_integration` | Saldo negativo de ganancias y pérdidas patrimoniales pendiente de los cuatro ejercicios anteriores | Art. 48.b), párrafos tercero y final |
| `pending_movable_capital_income_loss_from_prior_years` | `Filing_obligation_and_modelo100`, `Tax_bases_integration` | Saldo negativo de los rendimientos del ahorro pendiente de los cuatro ejercicios anteriores | Art. 49.1.a), párrafo tercero |
| `pending_savings_capital_loss_from_prior_years` | `Filing_obligation_and_modelo100`, `Tax_bases_integration` | Saldo negativo de ganancias y pérdidas patrimoniales del ahorro pendiente de los cuatro ejercicios anteriores | Art. 49.1.b), párrafo tercero |
| `personal_and_family_allowance_for_withholding_rate` | `Withholdings` | Mínimo personal y familiar para calcular el tipo de retención | Art. 84 RIRPF |
| `positive_income_components` | `Differential_deductions` | Componentes positivos de la base imponible del tipo de renta | Art. 80.1.b) LIRPF; Manual AEAT cap. 18, B.3 |
| `positive_income_components_general` | `Filing_obligation_and_modelo100` | — | — |
| `positive_income_components_savings` | `Filing_obligation_and_modelo100` | — | — |
| `prevision_social_reduction` | `Filing_obligation_and_modelo100`, `Tax_base_reductions` | Reducciones del art. 51 (aportaciones y contribuciones a sistemas de previsión social) | Art. 51 |
| `primary_residence_transitional_deduction` | `State_deductions` | Deducción por inversión en vivienda habitual del régimen transitorio | DT 18.ª |
| `professional_athletes_mutuality_reduction` | `Filing_obligation_and_modelo100`, `Tax_base_reductions` | Reducción de la disposición adicional 11.ª (mutualidades de previsión social de deportistas profesionales) | DA 11.ª |
| `protected_patrimony_reduction` | `Filing_obligation_and_modelo100`, `Tax_base_reductions` | Reducciones del art. 54 (aportaciones a patrimonios protegidos) | Art. 54 |
| `reduction_applied_to_savings_base` | `Joint_filing`, `Tax_base_reductions` | Importe del remanente aplicado a la base imponible del ahorro | Art. 84.2.3.º y 4.º |
| `regime_applies_in_tax_period` | `Beckham_regime` | El régimen se aplica en el período impositivo | Arts. 93.1 y 115 RIRPF |
| `regional_general_gross_tax` | `Filing_obligation_and_modelo100` | — | — |
| `regional_net_tax_liability` | `Filing_obligation_and_modelo100` | — | — |
| `regional_savings_gross_tax` | `Filing_obligation_and_modelo100` | — | — |
| `requirements_met` | `Differential_deductions`, `Exemptions_and_accrual` | Requisitos de la letra correspondiente cumplidos | Art. 81 bis.1 |
| `requirements_not_met` | `Differential_deductions`, `Exemptions_and_accrual` | Requisitos de la letra correspondiente no cumplidos | Art. 81 bis.1 |
| `savings_base_gross_tax` | `State_gross_tax` | Cuota de la escala del ahorro sobre la base liquidable del ahorro | Art. 66.1 |
| `savings_capital_gain_or_loss` | `Filing_obligation_and_modelo100`, `Tax_bases_integration` | Saldo de las ganancias y pérdidas patrimoniales puestas de manifiesto con ocasión de transmisiones de elementos patrimoniales | Art. 46.b) y art. 49.1.b) |
| `savings_gross_tax` | `Filing_obligation_and_modelo100` | — | — |
| `savings_tax_base_after_joint_filing` | `Tax_base_reductions` | Base imponible del ahorro una vez practicada la reducción por tributación conjunta | Arts. 50.2 y 84.2.3.º |
| `savings_tax_base_after_joint_filing_reduction` | `Joint_filing` | Base imponible del ahorro una vez aplicada la reducción por tributación conjunta | Art. 84.2.3.º y 4.º |
| `scale_quota_on_base` | `Withholdings` | Escala aplicada a la base para calcular el tipo de retención | Art. 85.1.1.º RIRPF |
| `self_assessment_result` | `Filing_obligation_and_modelo100` | Resultado de la declaración (a ingresar o a devolver) | LIRPF 97.1; AEAT Modelo 100 |
| `social_security_contributions` | `Differential_deductions`, `Employment_net` | Cotizaciones a la Seguridad Social o a mutualidades generales obligatorias de funcionarios | Art. 19.2.a) LIRPF |
| `spouse_prevision_social_reduction` | `Tax_base_reductions` | Reducción por aportaciones a los sistemas de previsión social del cónyuge, con el límite de 1.000 euros anuales | Art. 51.7 |
| `startup_investment_deduction` | `State_deductions` | Deducción por inversión en empresas de nueva o reciente creación | Art. 68.1.1.º |
| `state_gross_tax_scope` | `Filing_obligation_and_modelo100` | — | — |
| `state_net_tax_liability` | `Filing_obligation_and_modelo100`, `State_deductions` | Cuota líquida estatal | Art. 67 |
| `state_net_tax_liability_after_additional_state_deductions` | `State_deductions` | Cuota líquida estatal después de las deducciones de la DA 50.ª y de la DA 58.ª | Art. 67, DA 50.ª.6 y DA 58.ª.5 |
| `state_personal_and_family_allowance` | `Filing_obligation_and_modelo100`, `Minimo_personal`, `State_gross_tax` | Mínimo personal y familiar antes de la modulación autonómica | Art. 56.3 |
| `state_savings_scale` | `State_gross_tax` | — | — |
| `tax_haven_iic_imputed_income` | `Filing_obligation_and_modelo100`, `Tax_bases_integration` | Imputación de rentas por instituciones de inversión colectiva constituidas en paraísos fiscales | Art. 95 |
| `taxable_base` | `Beckham_regime`, `Differential_deductions` | Base liquidable del tipo de renta de que se trate | Art. 80.2 |
| `taxpayer_age` | `Capital_gains_exemptions`, `Capital_gains_rules`, `Minimo_personal` | Edad cumplida del contribuyente en la fecha de la transmisión | `integer` |
| `total_gross_tax` | `Differential_deductions`, `Filing_obligation_and_modelo100` | Cuota íntegra total (estatal + autonómica, general + ahorro) | Art. 80.2 LIRPF; salida también de `Modelo100StateReturn` |
| `total_net_tax_liability` | `Filing_obligation_and_modelo100` | Cuota líquida total del Impuesto (suma de las cuotas líquidas estatal y autonómica) | LIRPF 79 |
| `total_personal_and_family_allowance` | `Minimo_personal` | Mínimo personal y familiar con la modulación autonómica | Art. 56.3 |
| `total_prevision_social_reduction` | `Tax_base_reductions` | — | — |
| `transmission_value` | `Capital_gains_exemptions`, `Capital_gains_rules` | Valor de transmisión | `money` |
| `unjustified_capital_gain` | `Capital_gains_exemptions` | Ganancia patrimonial no justificada | 39 LIRPF |
| `withholding_amount` | `Withholdings` | Importe de la retención | Art. 82.5.ª RIRPF |
| `withholding_rate_base` | `Withholdings` | Base para calcular el tipo de retención | Art. 83 RIRPF |
| `withholding_scale` | `Beckham_regime`, `Withholdings` | Escala del art. 85.1 RIRPF | Art. 85.1 RIRPF; art. 101.1 LIRPF |
| `withholdings_and_payments_on_account` | `Filing_obligation_and_modelo100` | Retenciones, ingresos a cuenta y pagos fraccionados | LIRPF 79 e) |

## 6. Decisiones y notas por módulo (Oleada 1)

Incorporados desde `docs/glossary_proposals/` en la Wave Gate 1 (2026-12-10). Se conserva aquí,
junto a su módulo, todo lo que un agente necesita saber y no cabe en un nombre: decisiones de
modelado, prelaciones entre `label`/`exception`, colisiones posibles y términos del BOE que no se
modelan. Las tablas de cada módulo se reducen a sus términos compartidos (§5) —los campos son
locales a su *scope*, y un mismo identificador en dos módulos (p. ej. `transmission_value` en
`Capital_gains_rules` y `Capital_gains_exemptions`) designa el mismo concepto legal—; para el
resto (nombre, tipo y fichero de cada símbolo) la referencia es `docs/SYMBOLS_INDEX.md`.

### Exemptions_and_accrual (W1-01) — `src/lirpf/2026/exemptions_and_accrual.catala_en.md`

Términos nuevos que introduce `src/lirpf/2026/exemptions_and_accrual.catala_en.md`, con el formato de `docs/GLOSSARY.md`. Todos los identificadores van en inglés y ninguno reutiliza un nombre ya presente en el glosario ni en `Fiscal_types` / `Fiscal_math`.

#### Scopes

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### Exención por despido o cese (`SeveranceExemption`, art. 7.e LIRPF y art. 1 RIRPF)

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Indemnización exenta | `exempt_severance_income` | Art. 7.e |

#### Exención por trabajos en el extranjero (`ForeignWorkExemption`, art. 7.p LIRPF y art. 6 RIRPF)

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Rendimientos del trabajo exentos por trabajos en el extranjero | `foreign_work_exempt_income` | Art. 7.p |

#### Resto de rentas exentas (`GeneralExemptions`, arts. 6 y 7 LIRPF)

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Renta sujeta al Impuesto sobre la Renta de las Personas Físicas | `income_subject_to_irpf` | Art. 6.4 |
| Rentas exentas del contribuyente | `general_exempt_income` | Art. 7 |

#### Imputación temporal (`TemporalImputation`, art. 14 LIRPF)

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### Notas para el Integrador

- `statutory_exempt_limit`, `exempt_legally_recognised_damages`, `exempt_mediated_damages`, `exempt_accident_insurance_damages`, `requirements_met`, `requirements_not_met`, `mediation_requirements_not_met` y `has_deceased` son variables `internal`: no forman parte de la interfaz del *scope* y no hace falta que entren en el glosario si el Integrador prefiere no publicarlas.
- `deceased_on`, `tax_year`, `period`, `period_start`, `accrual_date` y `period_end` ya están en `docs/GLOSSARY.md` (§ `Fiscal_types`): aquí solo se consumen.
- Posible colisión a vigilar en la fusión: `GeneralExemptions` usa `general_exempt_income`, que resume rentas exentas del art. 7 sin incluir las de `SeveranceExemption` ni `ForeignWorkExemption`. Si otro ticket de la tanda usa un nombre parecido para un total de rentas exentas, el total completo debe componerse fuera de este módulo.
- La lista `other_article_7_exempt_income` cubre las letras del art. 7 que no tienen regla cuantitativa propia. Si un ticket posterior modela alguna de esas letras (por ejemplo, con el RIRPF art. 2 para becas), este `input` debe dejar de absorberla.

### Employment_gross (W1-02) — `src/lirpf/2026/employment_gross.catala_en.md`

Filas nuevas que necesita el ticket, en el formato de `docs/GLOSSARY.md`. Los nombres de los
tres *scopes* (`GrossEmploymentIncome`, `IrregularWorkReduction`, `InKindValuation`) no se
proponen: vienen fijados por `docs/WAVE1_BACKLOG.json`. `gross_employment_income` ya está en
`docs/GLOSSARY.md` (art. 17 LIRPF) y se reutiliza tal cual.

#### Artículo 17 LIRPF — rendimiento íntegro del trabajo (`GrossEmploymentIncome`)

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### Artículo 18 LIRPF y artículo 12 RIRPF — reducción por irregularidad (`IrregularWorkReduction`)

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Reducción del 30 por ciento por rendimientos irregulares | `irregular_work_reduction` | Art. 18.2 y 18.3 |
| Rendimiento imputado en un único período impositivo | `imputed_in_single_tax_period` | Art. 18.2 y art. 12.1 RIRPF |

#### Artículos 42 y 43 LIRPF — rentas en especie (`InKindValuation`)

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Precio, contraprestación o valor de la adquisición | `acquisition_value` | Art. 43.1.1.º a), párrafo 3.º |

#### Nota para el Integrador

`PayerCost` agrupa las letras d) y e) del art. 43.1.1.º («por el coste para el pagador» y «por su
importe»): el valor coincide en ambos casos y separarlas obligaría a duplicar la entrada
`amount_satisfied_by_payer`. Si la tanda 2 necesita discriminarlas, se añaden dos constructores
sin cambiar la valoración.

### Employment_net (W1-03) — `src/lirpf/2026/employment_net.catala_en.md`

Términos nuevos introducidos por `src/lirpf/2026/employment_net.catala_en.md` (arts. 19 y 20 LIRPF; arts. 10 y 11 RIRPF). Los identificadores que ya figuran en `docs/GLOSSARY.md` (`gross_employment_income`, `deductible_employment_expenses`, `net_employment_income`, `employment_income_reduction`, `requires_assistance_or_reduced_mobility`, `DisabilityLevel`) se reutilizan sin cambios y no se repiten aquí.

#### Entradas de entrada (`input`)

| Término BOE | Identificador | Artículo |
| :--- | :--- | :--- |
| Cotizaciones a la Seguridad Social o a mutualidades generales obligatorias de funcionarios | `social_security_contributions` | Art. 19.2.a) LIRPF |
| Grado de discapacidad del contribuyente | `disability_level` (`Fiscal_types.DisabilityLevel`) | Art. 19.2.f) LIRPF |

#### Entradas de salida (`output`)

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### Variables internas (`internal`)

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### Notas de interpretación

1. **Art. 19.2.d) LIRPF y art. 10 RIRPF (límite de 500 euros).** La Ley remite el límite a la norma reglamentaria y el Reglamento lo fija solo para las cuotas de colegios profesionales. Por eso se separan `union_fees` (sin límite, art. 10 RIRPF, primera frase) y `professional_college_fees` (con el límite de 500 euros anuales). No se aplica el límite a las cuotas sindicales.
2. **Art. 19.2.f) LIRPF, incremento por discapacidad.** El incremento de 7.750 euros sustituye al de 3.500 euros, no se acumula: ambos son «el incremento» de la misma cuantía de 2.000 euros. El modelo lo expresa con `label`/`exception` sobre `disability_increment`.
3. **Art. 19.2.f) LIRPF, límite de la letra f).** El límite (rendimiento íntegro menos el resto de gastos deducibles) se acota inferiormente en cero: un gasto deducible negativo no está previsto por el texto.
4. **Art. 20 LIRPF, umbral de 19.747,5 euros.** El texto exige rendimientos netos «inferiores a», así que el umbral es estricto; el de 6.500 euros es «superiores a», de modo que la reducción se mantiene exactamente en 6.500 euros.

### Real_estate_income (W1-04) — `src/lirpf/2026/real_estate_income.catala_en.md`

Identificadores nuevos que necesita `Real_estate_income` y que no figuran en
`docs/GLOSSARY.md`. Todos van en inglés, sin acentos y con el término del BOE al que responden.
Ninguno reutiliza ni redefine un nombre de `Fiscal_types` o `Fiscal_math`, y ninguno coincide con
los identificadores ya usados en `src/` (`gross_real_estate_income` es el único que podría
confundirse con `gross_employment_income` de la LIRPF 17 y no colisiona).

#### Scopes

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### Enumeración y constructores

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### Campos y variables — `RealEstateDeductibleExpenses` (art. 23.1 LIRPF y arts. 13 y 14 RIRPF)

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### Campos y variables — `ResidentialLeaseReduction` (art. 23.2 LIRPF)

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Rendimiento neto calculado con arreglo al apartado 1 | `net_income_before_reduction` | LIRPF 23.2 |

#### Campos y variables — `NetRealEstateIncome` (arts. 22, 23 y 24 LIRPF)

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Renta imputada resultante de las reglas del art. 85 (módulo `Imputed_income`, W1-10) | `imputed_income` | LIRPF 24 con remisión al 85 |
| Rendimiento neto del capital inmobiliario (rendimiento neto total del art. 24) | `net_real_estate_income` | LIRPF 23.1 y 24 |

`gross_real_estate_income`, `net_income_before_reduction`, `residential_lease_reduction` y los
campos de gastos y de arrendamiento de `NetRealEstateIncome` repiten los identificadores ya
propuestos arriba para los dos *scopes* que compone: son los mismos conceptos del BOE y no
necesitan fila nueva.

### Movable_capital_income (W1-05) — `src/lirpf/2026/movable_capital_income.catala_en.md`

Identificadores nuevos que usa `src/lirpf/2026/movable_capital_income.catala_en.md`.
Ninguno repite una entrada de `docs/GLOSSARY.md`; el Integrador los incorpora al fusionar.

#### Scopes

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

`SavingsMovableCapital` y `GeneralMovableCapital` recogen la clasificación del art. 46.a)
LIRPF (rendimientos de los apartados 1, 2 y 3 del art. 25 frente a los del apartado 4). El
exceso sobre el triple de los fondos propios de la entidad vinculada al que se refiere el
párrafo segundo del art. 46.a) no se modela aquí: pertenece a `Tax_bases_integration`
(W1-13), que es quien integra y compensa las rentas.

#### Campos

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Rendimiento neto del capital mobiliario | `net_movable_capital_income` | Art. 26.1 |

#### Variables internas (no forman interfaz pública)

`applicable_equity_value`, `equity_value_difference`, `deductible_expenses`,
`net_income_before_reduction`, `net_general_movable_capital_income`, `reduction_qualifies`,
`reduction_base`, `qualifying_intellectual_property_income`,
`qualifying_technical_assistance_income`, `qualifying_movable_property_lease_income` y
`qualifying_image_rights_income`. Se proponen con el mismo criterio (inglés, sin abreviaturas)
solo para que el Integrador las fije si otro módulo las necesita.

### Business_direct_estimation (W1-06) — `src/lirpf/2026/business_direct_estimation.catala_en.md`

Identificadores nuevos que necesita `Business_direct_estimation` y que no figuran en
`docs/GLOSSARY.md`. Todos van en inglés, sin acentos y con el término del BOE al que responden.
Ninguno reutiliza ni redefine un nombre de `Fiscal_types` o `Fiscal_math`.

#### Scopes

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### Enumeración y sus constructores

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### Campos y variables

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Modalidad de estimación directa aplicable al contribuyente | `direct_estimation_modality` | LIRPF 30.1 |
| Rendimiento neto de actividades económicas | `direct_business_net_income` | LIRPF 28.1 |

#### Notas para el Integrador

- `Normal` y `Simplified` son constructores de una enumeración nueva y no colisionan con
  `FilingMode` (`Individual`/`Joint`) ni con `DisabilityLevel` (`None`/`Between33And65`/
  `AtLeast65`), que son los otros dos enumerados de `Fiscal_types`.
- `capped_amount` y `five_percent_of_net_income` son `internal`: no se exportan, pero se
  documentan para que otro ticket de la misma tanda no reutilice esos nombres con otro
  significado.
- `net_income_before_provisions` describe el «rendimiento neto, excluido este concepto» del
  art. 30 RIRPF; si otro ticket necesita la misma magnitud con otro nombre, el canónico es
  éste.
- No se propone renombrar nada existente y no se toca `docs/GLOSSARY.md` (lo hace el
  Integrador al fusionar, resolviendo colisiones entre tickets).

### Business_objective_and_reductions (W1-07) — `src/lirpf/2026/business_objective_and_reductions.catala_en.md`

Términos nuevos que introduce el módulo `Business_objective_and_reductions` (LIRPF arts. 31 y
32; RIRPF arts. 32 a 39), con el formato de `docs/GLOSSARY.md`: término BOE | identificador
Catala | artículo.

#### Scopes

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### Entradas de `ObjectiveEstimationLimits`

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### Salida de `ObjectiveEstimationLimits`

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### Entradas de `BusinessIncomeReductions`

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Rendimiento neto de las actividades económicas | `business_net_income` | LIRPF 32.2.1.º y 32.3 |
| Imputación de los rendimientos en un único período impositivo | `imputed_in_single_tax_period` | LIRPF 32.1 |
| Rendimiento neto de la actividad determinado con arreglo al método de estimación directa | `business_income_determined_by_direct_estimation` | LIRPF 32.2.2.º a) |
| Rendimientos del trabajo percibidos en el período impositivo (requisito de su ausencia) | `employment_income` | LIRPF 32.2.2.º e) |

#### Salidas de `BusinessIncomeReductions`

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Rendimiento neto de actividades económicas una vez aplicadas las reducciones del artículo 32 | `business_net_income_after_reductions` | LIRPF 32 |

#### Identificadores internos (no forman parte del glosario público, se listan por trazabilidad)

`reducible_generation_income`, `employment_income_requirement_met`,
`reduction_requirements_met`, `low_income_addition`, `disability_addition`,
`low_total_income_amount`, `art_20_combined_limit`, `low_total_income_activity_reduction`,
`computed_activity_income_reduction`, `startup_reduction_base`.

#### Identificadores de `Fiscal_types` y del glosario reutilizados, no propuestos

- `Fiscal_types.DisabilityLevel` (`None` / `Between33And65` / `AtLeast65`) y
  `requires_assistance_or_reduced_mobility`: ya existen en `docs/GLOSSARY.md` y sostienen la
  letra b) del art. 32.2.1.º.
- `employment_income_reduction`: ya existe en `docs/GLOSSARY.md` (reducción del art. 20) y es
  la que limita conjuntamente con el número 3.º del art. 32.2 a 3.700 euros.
- `Fiscal_types` no se modifica: el módulo no declara tipos nuevos.

### Capital_gains_rules (W1-08) — `src/lirpf/2026/capital_gains_rules.catala_en.md`

Términos nuevos que necesita `Capital_gains_rules` (arts. 33 a 37 LIRPF y art. 40.1 RIRPF). Ninguno existe todavía en `docs/GLOSSARY.md`.

#### Scopes

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### Enumeraciones y sus constructores

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### Campos de `CapitalGainOrLoss`

| Término BOE / AEAT | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Valor de adquisición | `acquisition_value` | `money` | Arts. 35.1 y 36 |
| Valor de transmisión | `transmission_value` | `money` | Arts. 35.2 y 37 |
| Importe de la ganancia o pérdida patrimonial | `capital_gain_or_loss` | `money` | Art. 34.1 |

#### Campos de `Over65PrimaryResidenceExemption`

| Término BOE / AEAT | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Edad cumplida del contribuyente en la fecha de la transmisión | `taxpayer_age` | `integer` | Art. 33.4.b |
| Importe de la ganancia o pérdida patrimonial | `capital_gain_or_loss` | `money` | Art. 34.1 |
| Ganancia patrimonial exenta | `exempt_capital_gain` | `money` | Art. 33.4 |

#### Campos de `WashSaleLossBlock`

| Término BOE / AEAT | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Importe de la ganancia o pérdida patrimonial | `capital_gain_or_loss` | `money` | Art. 34.1 |
| Pérdida patrimonial computada en el período | `computed_capital_gain_or_loss` | `money` | Art. 33.5 |
| Pérdida patrimonial pendiente de integrar (con signo negativo) | `deferred_capital_loss` | `money` | Art. 33.5.e, f y g, último párr. |

#### Notas para el Integrador

- `taxpayer_age` ya lo usa `Minimo_personal.TaxpayerPersonalAllowance` y no figura en la tabla de `docs/GLOSSARY.md`: conviene añadirlo una sola vez con el significado "edad cumplida en la fecha que fije el precepto" (art. 61.3.ª LIRPF para los mínimos; fecha de la transmisión para el art. 33.4.b).
- `capital_gain_or_loss` aparece como entrada en `Over65PrimaryResidenceExemption` y en `WashSaleLossBlock` y como salida de `CapitalGainOrLoss`: es el mismo término del art. 34 y debe tener una única fila de glosario.
- `asset_kind` es un nombre genérico. Si otro ticket de la tanda propone un identificador distinto para la misma idea (p. ej. en `Capital_gains_exemptions`), unificar en `CapitalAssetKind` para no duplicar tipos.
- No se reutiliza `Fiscal_types.DisabilityLevel`: mide el grado de discapacidad de los arts. 60 y ss. LIRPF, no la situación de dependencia de la Ley 39/2006 que cita el art. 33.4.b.

### Capital_gains_exemptions (W1-09) — `src/lirpf/2026/capital_gains_exemptions.catala_en.md`

Módulo `Capital_gains_exemptions` (arts. 38 y 39 y DT 9.ª LIRPF; arts. 41 y 42 RIRPF). Formato de `docs/GLOSSARY.md`: término BOE | identificador Catala | tipo / artículo.

#### Scopes y enumeración

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### Campos

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Valor de transmisión | `transmission_value` | 38.1, 38.2 y 38.3 LIRPF; DT 9.ª letra b) |
| Ganancia patrimonial obtenida | `capital_gain` | 38 LIRPF |
| Ganancia patrimonial excluida de gravamen | `exempt_capital_gain` | 38.1, 38.2 y 38.3 LIRPF |
| Edad del contribuyente a la fecha de transmisión | `taxpayer_age` | 38.3 LIRPF, 42.1 RIRPF (ya usado por `Minimo_personal`) |
| Importe de la reducción por abatimiento | `abatement_amount` | DT 9.ª, regla 1.ª, letras c) a e) |
| Ganancia patrimonial no justificada | `unjustified_capital_gain` | 39 LIRPF |

#### Notas de integración para el Integrador

1. **Nombres compartidos con otros tickets.** `capital_gain`, `transmission_value`, `total_amount_obtained` y `reinvested_amount` son candidatos naturales también en W1-08 (`Capital_gains_rules`), W1-16 (`StartupInvestmentDeduction`) y W1-07. Conviene fijar una sola fila para cada uno al fusionar, con estos mismos identificadores.
2. **`taxable_pre_2006_gain`** es la parte de la ganancia anterior a 2006 que sigue sujeta; su integración en la base del ahorro la decide `Tax_bases_integration` (W1-13), no este módulo.
3. **`unjustified_capital_gain`** (art. 39 LIRPF) se integra en la base liquidable general del período en que se descubre, no en la base del ahorro: dato para W1-13.
4. **`taxpayer_age`** ya existe en el repo como entrada de `Minimo_personal`. Se propone formalizarlo en el glosario como edad a la fecha de devengo calculada por `Fiscal_types.CompletedAge`.
5. **Lectura de «mayores de 65 años».** El módulo exige edad estrictamente superior a 65 (art. 38.3 LIRPF y 42.1 RIRPF, literal). Si el proyecto adopta el criterio de la AEAT (65 años cumplidos), el cambio es una comparación en `Over65AnnuityReinvestment`; debe quedar decidido antes de la integración con `Minimo_personal`, que usa `taxpayer_age > 65` para el art. 57.2.

### Imputed_income (W1-10) — `src/lirpf/2026/imputed_income.catala_en.md`

Formato de `docs/GLOSSARY.md`. Todos los identificadores están en inglés y no repiten ninguno de los ya existentes.

#### Scopes

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

`IncomeAttributionRegime` es un *scope* adicional al mínimo exigido por el ticket: los arts. 86 a 90 forman parte de los artículos asignados y no tienen cabida en `ImputedRealEstateIncome` ni en `ImageRightsAndCFC`.

#### Artículo 85. Imputación de rentas inmobiliarias

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| renta inmobiliaria imputada | `imputed_real_estate_income` | 85.1 |

Internos: `reference_cadastral_value`, `cadastral_value_missing`, `collective_valuation_in_force`, `imputable_estate`, `non_imputable_estate`, `shared_use_right_within_two_weeks`, `imputation_base`, `imputation_rate`, `imputation_days`, `day_share`.

#### Artículos 86 a 90. Régimen de atribución de rentas

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

Internos: `equal_attribution_share`, `equal_attribution_required`, `regime_not_applicable`, `foreign_negative_income_limit_applies`, `information_return_exempted`.

#### Artículos 91 y 92. Transparencia fiscal internacional y derechos de imagen

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| renta imputable por transparencia fiscal internacional | `cfc_imputed_income` | 91 |
| cantidad a imputar por la cesión de derechos de imagen | `image_rights_imputed_income` | 92.3 |

Internos: `cfc_shareholding_condition_met`, `cfc_taxation_condition_met`, `cfc_imputation_applies`, `cfc_imputation_not_applicable`, `cfc_total_income_imputation`, `cfc_de_minimis_not_exceeded`, `cfc_imputable_base`, `image_rights_conditions_met`, `image_rights_conditions_not_met`, `image_rights_employment_income_threshold_met`, `deductible_image_rights_consideration`.

### Minimo_personal (W1-11) — `src/lirpf/2026/minimo_personal.catala_en.md`

Identificadores nuevos que introduce `src/lirpf/2026/minimo_personal.catala_en.md` y que no están en `docs/GLOSSARY.md`. Todos en inglés y en el estilo del glosario; se proponen para que el Planner los incorpore antes de la integración de la tanda.

Los identificadores `taxpayer_personal_allowance`, `descendants_allowance`, `ascendants_allowance`, `disability_allowance`, `requires_assistance_or_reduced_mobility`, `DisabilityLevel`, `CompletedAge`, `accrual_date` y `period_start` ya figuran en `docs/GLOSSARY.md` y se han usado con el nombre que allí consta.

#### Scopes

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### Estructuras

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Descendiente (hijo o persona asimilada por tutela o acogimiento) | `Descendant` | Arts. 58.1 y 60.2 |
| Ascendiente | `Ascendant` | Arts. 59.1 y 60.2 |

#### Campos de `Descendant`

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Grado de discapacidad acreditado por el descendiente | `disability_level` | Arts. 58.1, 60.2 y 60.3 |

#### Campos de `Ascendant`

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Grado de discapacidad acreditado por el ascendiente | `disability_level` | Arts. 59.1, 60.2 y 60.3 |

#### Entradas, salidas y variables

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Mínimo personal y familiar antes de la modulación autonómica | `state_personal_and_family_allowance` | Art. 56.3 |
| Mínimo personal y familiar con la modulación autonómica | `total_personal_and_family_allowance` | Art. 56.3 |

#### Términos del BOE que no se modelan en este ticket

| Término BOE | Motivo |
| :--- | :--- |
| «pensionistas de la Seguridad Social con incapacidad permanente total, absoluta o gran invalidez» | Art. 60.3, párrafo 2: supuestos de acreditación del grado, no un importe distinto; se representan con `disability_level`. |

### Joint_filing (W1-12) — `src/lirpf/2026/joint_filing.catala_en.md`

Filas nuevas en el formato de `docs/GLOSSARY.md`. Ningún identificador reutiliza ni redefine un tipo de `Fiscal_types`; `FilingMode` (`Individual` / `Joint`) se toma prestado de allí.

#### Scopes

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### Tipos

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### `FamilyUnitEligibility` — entradas

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Hijos del contribuyente a 31 de diciembre | `children` | Arts. 82.1 y 82.3 |

#### `FamilyUnitEligibility` — cálculos y salidas

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Modalidad de tributación resultante (individual o conjunta) | `filing_mode` | Arts. 83.1 y 83.2 |

#### `JointFilingReduction` — entradas, cálculos y salidas

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Importe del remanente aplicado a la base imponible del ahorro | `reduction_applied_to_savings_base` | Art. 84.2.3.º y 4.º |
| Base imponible general una vez aplicada la reducción por tributación conjunta | `general_tax_base_after_joint_filing_reduction` | Art. 84.2.3.º y 4.º |
| Base imponible del ahorro una vez aplicada la reducción por tributación conjunta | `savings_tax_base_after_joint_filing_reduction` | Art. 84.2.3.º y 4.º |
| Convive con el padre o la madre de alguno de los hijos que forman parte de su unidad familiar | `lives_with_parent_of_a_member_child` | Art. 84.2.4.º, párrafo final |

#### Notas para el Integrador

1. `general_tax_base` y `savings_tax_base` son entradas de `JointFilingReduction` con los nombres ya fijados en `docs/GLOSSARY.md` (arts. 48 y 49), no identificadores nuevos.
2. `reduction_remaining` está declarado `internal`: solo alimenta el reparto entre las dos bases y no se consume fuera del *scope*.
3. `filing_mode` es un campo de salida, no un tipo: el tipo es `Fiscal_types.FilingMode` (`Individual` / `Joint`), que ya existe y no se redefine.

### Tax_bases_integration (W1-13) — `src/lirpf/2026/tax_bases_integration.catala_en.md`

Términos nuevos que introduce `src/lirpf/2026/tax_bases_integration.catala_en.md` (LIRPF arts. 44 a 49), en el formato de `docs/GLOSSARY.md`. Todos los identificadores van en inglés y ninguno reutiliza ni redefine un nombre de `Fiscal_types` ni de `Fiscal_math`.

Los identificadores que ya figuran en `docs/GLOSSARY.md` se usan con el nombre que allí consta y no se proponen: `general_tax_base` (art. 48), `savings_tax_base` (art. 49), `net_employment_income`, `net_real_estate_income`, `net_movable_capital_income`.

#### Scopes

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### `RelatedEntityCapitalIncomeSplit` — art. 46.a)

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Rendimientos del capital mobiliario correspondientes al exceso que forman parte de la renta general | `excess_related_party_income` | Art. 46.a), párrafo segundo |

Internos (no forman interfaz pública, se listan por trazabilidad): `relevant_participation_percentage`, `excess_capital`, `excess_capital_share`.

#### `GeneralTaxBase` — arts. 45, 47.2.a y 48

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Rendimientos netos del capital mobiliario de la renta general (apartado 4 del artículo 25) | `net_general_movable_capital_income` | Art. 25.4 y art. 45 |
| Imputación de rentas por instituciones de inversión colectiva constituidas en paraísos fiscales | `tax_haven_iic_imputed_income` | Art. 95 |
| Imputación de rentas del Capítulo II del Título VII del texto refundido de la Ley del Impuesto sobre Sociedades | `corporate_transparency_imputed_income` | Art. 45 |
| Ganancias y pérdidas patrimoniales excluidas las previstas en el artículo siguiente | `general_capital_gain_or_loss` | Art. 48.b) |
| Saldo negativo de ganancias y pérdidas patrimoniales pendiente de los cuatro ejercicios anteriores | `pending_capital_losses_from_prior_years` | Art. 48.b), párrafos tercero y final |

#### `SavingsTaxBase` — arts. 46, 47.2.b y 49

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Saldo de las ganancias y pérdidas patrimoniales puestas de manifiesto con ocasión de transmisiones de elementos patrimoniales | `savings_capital_gain_or_loss` | Art. 46.b) y art. 49.1.b) |
| Saldo negativo de los rendimientos del ahorro pendiente de los cuatro ejercicios anteriores | `pending_movable_capital_income_loss_from_prior_years` | Art. 49.1.a), párrafo tercero |
| Saldo negativo de ganancias y pérdidas patrimoniales del ahorro pendiente de los cuatro ejercicios anteriores | `pending_savings_capital_loss_from_prior_years` | Art. 49.1.b), párrafo tercero |

#### Notas para el Integrador

1. **`net_general_movable_capital_income` ya existe, pero no se puede cablear.** `Movable_capital_income.NetMovableCapitalIncome` (W1-05) lo declara `internal`; al integrar hay que publicarlo como `output` o pasar el importe ya calculado. No se recalcula en `Tax_bases_integration` para no duplicar el art. 26.
2. **`general_capital_gain_or_loss` y `unjustified_capital_gain`.** El art. 39 LIRPF manda integrar la ganancia patrimonial no justificada en la base liquidable general, así que su destino es la letra b) del art. 48: `Capital_gains_exemptions.UnjustifiedCapitalGain.unjustified_capital_gain` (W1-09) alimenta `general_capital_gain_or_loss`. Ninguno de los dos nombres se sustituye por el otro: el primero designa el saldo de la categoría, el segundo el importe del supuesto del art. 39.
3. **`savings_capital_gain_or_loss` frente a `computed_capital_gain_or_loss`.** `computed_capital_gain_or_loss` (W1-08) es el resultado por elemento tras los bloqueos del art. 33.5; `savings_capital_gain_or_loss` es el saldo del período ya depurado de las exenciones de los arts. 33.4 y 38 y del abatimiento de la DT 9.ª (W1-09). El llamador compone el segundo a partir de los dos módulos.
4. **`tax_haven_iic_imputed_income` y `corporate_transparency_imputed_income`** no tienen módulo en la Oleada 1: la primera pertenece al art. 95 LIRPF (fuera de los artículos de `Imputed_income`, que cubre los arts. 85 a 92) y la segunda a una norma que no está en `sources/`. Se declaran como entradas ya cuantificadas por no perder la literalidad del art. 45.
5. **Colisión a vigilar.** `Joint_filing.JointFilingReduction` (W1-12) usa `general_tax_base` y `savings_tax_base` como entradas y devuelve `general_tax_base_after_joint_filing_reduction` y `savings_tax_base_after_joint_filing_reduction`; aquí son salidas. Es el mismo concepto del art. 48 y del art. 49 y debe tener una única fila de glosario por cada uno.

### Tax_base_reductions (W1-14) — `src/lirpf/2026/tax_base_reductions.catala_en.md`

Filas nuevas que introduce `src/lirpf/2026/tax_base_reductions.catala_en.md`, en el formato de `docs/GLOSSARY.md`. Todos los identificadores van en inglés y ninguno redefine un tipo de `Fiscal_types` ni de `Joint_filing`.

Reutilizados del glosario y no propuestos: `general_tax_base` (art. 48), `savings_tax_base` (art. 49), `general_taxable_base` y `savings_taxable_base` (art. 50), `filing_mode` (arts. 83 y 84), `family_unit_modality` y `lives_with_parent_of_a_member_child` (art. 84.2.4.º), `FilingMode` y el resto de tipos de `Fiscal_types`.

#### Scopes

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### `TaxableBases` — entradas, cálculos y salidas

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Reducciones del art. 51 (aportaciones y contribuciones a sistemas de previsión social) | `prevision_social_reduction` | Art. 51 |
| Reducciones del art. 53 (sistemas constituidos a favor de personas con discapacidad) | `disability_plan_reduction` | Art. 53 |
| Reducciones del art. 54 (aportaciones a patrimonios protegidos) | `protected_patrimony_reduction` | Art. 54 |
| Reducciones del art. 55 (pensiones compensatorias y anualidades por alimentos) | `compensatory_pension_and_alimony_reduction` | Art. 55 |
| Reducción de la disposición adicional 11.ª (mutualidades de previsión social de deportistas profesionales) | `professional_athletes_mutuality_reduction` | DA 11.ª |
| Base imponible general una vez practicada la reducción por tributación conjunta | `general_tax_base_after_joint_filing` | Arts. 50.1 y 84.2.3.º |
| Base imponible del ahorro una vez practicada la reducción por tributación conjunta | `savings_tax_base_after_joint_filing` | Arts. 50.2 y 84.2.3.º |
| Importe del remanente del art. 55 aplicado a la base imponible del ahorro | `reduction_applied_to_savings_base` | Art. 50.2 |

#### `PensionPlanReductionLimit` — entradas

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### `PensionPlanReductionLimit` — cálculos y salidas

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Reducción por aportaciones y contribuciones a sistemas de previsión social | `prevision_social_reduction` | Art. 51 |
| Reducción por aportaciones a los sistemas de previsión social del cónyuge, con el límite de 1.000 euros anuales | `spouse_prevision_social_reduction` | Art. 51.7 |
| Reducción de las primas a seguros colectivos de dependencia satisfechas por la empresa, con el límite propio de 5.000 euros anuales | `company_collective_dependency_premium_reduction` | Arts. 51.5 y 52.1, último párrafo |
| Reducción por aportaciones a sistemas de previsión social a favor de personas con discapacidad | `disability_plan_reduction` | Art. 53.1 |
| Reducción por aportaciones a patrimonios protegidos, minorada de forma proporcional | `protected_patrimony_reduction` | Art. 54.1 |

#### Notas para el Integrador

1. `TaxableBases` no recalcula las reducciones de los arts. 51 a 55 ni de la DA 11.ª: las recibe con los nombres de este documento, que son a la vez las salidas de `PensionPlanReductionLimit` para los sistemas de previsión social. Es el mismo patrón de agregación de `TotalPersonalAndFamilyAllowance` en `Minimo_personal` (art. 56.3).
2. `filing_mode`, `family_unit_modality` y `lives_with_parent_of_a_member_child` son entradas de `Joint_filing.JointFilingReduction`, cuyos nombres ya están en el glosario; no se redefinen.
3. `other_declarants_disability_plan_reductions` y `other_declarants_protected_patrimony_reductions` son los únicos datos que pertenecen a otras declaraciones; sin ellos ($0) el reparto proporcional coincide con la cuantía propia.
4. Los límites sin nombre propio en este documento (1.500, 8.500, 4.250, 5.000, 1.000, 8.000, 10.000 y 24.250 euros) son importes literales del texto y viven en el código del módulo, no como identificadores del glosario.

### State_gross_tax (W1-15) — `src/lirpf/2026/state_gross_tax.catala_en.md`

Identificadores nuevos que introduce `src/lirpf/2026/state_gross_tax.catala_en.md` y que no están en `docs/GLOSSARY.md`. Todos en inglés y en el estilo del glosario; se proponen para que el Planner los incorpore antes de la integración de la tanda.

#### Scopes

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### Campos

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Cuota de la escala general estatal sobre la base liquidable general | `general_base_gross_tax` | Art. 63.1 |
| Cuota de la escala del ahorro sobre la base liquidable del ahorro | `savings_base_gross_tax` | Art. 66.1 |
| Anualidades por alimentos a favor de los hijos previstas en la letra k) del artículo 7 | `food_annuities_to_children` | Arts. 64 y 7.k |
| Derecho de los hijos a la aplicación del mínimo por descendientes del artículo 58 | `children_entitled_to_descendants_allowance` | Arts. 64 y 58 |

#### Identificadores del glosario que este módulo reutiliza sin redefinir

- `state_general_scale` (Art. 63): la tabla de tramos del art. 63.1, salida de `StateGeneralScale`. El glosario ya la recoge; aquí se concreta que es la tabla, no la cuota.
- `state_savings_scale` (Art. 66.1): propuesta nueva con el mismo criterio; la tabla de tramos del art. 66.1, salida de `StateSavingsScale`.
- `abroad_general_scale` (Art. 65) y `abroad_savings_scale` (Art. 66.2): las dos tablas de los residentes en el extranjero, salidas de `AbroadTaxScales`.
- `state_gross_tax` (Arts. 62-66): salida de `StateGrossTax`, ya en el glosario.
- `general_taxable_base` y `savings_taxable_base` (Art. 50): entradas del módulo, del glosario y de los módulos de reducciones de la base imponible.
- `state_personal_and_family_allowance` (Art. 56.3): entrada del módulo, del glosario, salida de `Minimo_personal.TotalPersonalAndFamilyAllowance`.
- `ScaleBracket`, `ProgressiveScale`, `scale_brackets`, `base_amount` y `scale_gross_tax`: de `Fiscal_math`, sin cambios.

### State_deductions (W1-16) — `src/lirpf/2026/state_deductions.catala_en.md`

Identificadores nuevos que necesita el módulo `State_deductions` (arts. 67, 68, 69 y 70, DT 18.ª, DA 50.ª y DA 58.ª LIRPF). Todos los nombres ya fijados en `docs/GLOSSARY.md` se reutilizan tal cual: `state_gross_tax` (cuota íntegra estatal, arts. 62-66), `general_taxable_base` y `savings_taxable_base` (arts. 50 y 51).

#### `StartupInvestmentDeduction` — art. 68.1.1.º y art. 70

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Deducción por inversión en empresas de nueva o reciente creación | `startup_investment_deduction` | Art. 68.1.1.º |

#### `DonationsDeduction` — art. 68.3 y art. 69.1

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Base de las deducciones de la Ley 49/2002 (computa en el límite del 10 % del art. 69.1) | `ley_49_2002_deduction_base` | Art. 68.3.a) y 69.1 |
| Tipo efectivo de la escala de la Ley 49/2002 aplicado por el llamador (fracción) | `ley_49_2002_effective_rate` | Art. 68.3.a); escala fuera de `sources/` |
| Deducciones por donativos y otras aportaciones | `donations_deduction` | Art. 68.3 |

#### `PrimaryResidenceTransitionalDeduction` — disposición transitoria 18.ª

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Deducción por inversión en vivienda habitual del régimen transitorio | `primary_residence_transitional_deduction` | DT 18.ª |

#### `StateNetTaxLiability` — art. 67, DA 50.ª.6 y DA 58.ª.5

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Deducciones de los apartados 1 y 6 del art. 68 | `article_68_1_and_68_6_deductions` | Art. 67.1.a) |
| Importe total de las deducciones de los apartados 2, 3, 4 y 5 del art. 68 | `article_68_2_to_68_5_deductions` | Art. 67.1.b) |
| Cuota líquida estatal | `state_net_tax_liability` | Art. 67 |
| Deducción por obras de mejora de la eficiencia energética de viviendas | `energy_efficiency_housing_deduction` | DA 50.ª |
| Deducción por adquisición de vehículos eléctricos y por instalación de puntos de recarga | `electric_vehicle_and_charging_point_deduction` | DA 58.ª |
| Cuota líquida estatal después de las deducciones de la DA 50.ª y de la DA 58.ª | `state_net_tax_liability_after_additional_state_deductions` | Art. 67, DA 50.ª.6 y DA 58.ª.5 |

#### Notas para el Integrador

1. **`contributor_taxable_base` (art. 69.1) no duplica `general_taxable_base` ni `savings_taxable_base`.** El art. 69.1 limita la base de las deducciones del art. 68.3 al 10 por ciento de «la base liquidable del contribuyente», que es la suma de las dos bases liquidables de los arts. 50 y 51. El *scope* recibe las dos por separado, con los identificadores ya fijados en el glosario, y las suma en `contributor_taxable_base`.
2. **`maximum_deduction_base` y `maximum_annual_deduction_base` son identificadores distintos a propósito.** El primero es la base máxima del art. 68.1.1.º vigente (100.000 euros); el segundo, la base máxima anual del art. 68.1 en su redacción a 31-12-2012, a la que remite la DT 18.ª.2 y que no está en `sources/` (ver nota de modelado 3 del módulo). Fusionarlos ocultaría que una cifra está en la fuente fijada y la otra no.
3. **`base_scale_factor` es un `decimal`, no un `money`.** Es el coeficiente con el que el art. 69.1 reduce proporcionalmente las deducciones del art. 68.3 cuando el límite del 10 por ciento recorta su base; se aplica sobre importes ya en `money` y no representa ninguna magnitud fiscal con nombre propio en el BOE.
4. **`state_net_tax_liability` conserva el nombre ya usado en `docs/COVERAGE.md` y en el backlog** para la cuota líquida estatal del art. 67. `state_net_tax_liability_after_additional_state_deductions` es el resultado de restar después los importes de la DA 50.ª y de la DA 58.ª, operación que el art. 67.2 no acota con un suelo.
5. **`amounts_paid_in_the_period` es un nombre genérico que el Integrador debería vigilar.** Solo se usa en `PrimaryResidenceTransitionalDeduction` (DT 18.ª.2, por remisión al art. 68.1 de 2012); si otro ticket de la Oleada 1 propone el mismo identificador para otra remisión, conviene cualificarlo como `transitional_housing_amounts_paid_in_the_period`.

### Differential_deductions (W1-17) — `src/lirpf/2026/differential_deductions.catala_en.md`

Filas nuevas que introduce `src/lirpf/2026/differential_deductions.catala_en.md` (arts. 79 a 81 bis LIRPF y 60 y 60 bis RIRPF). Todos los identificadores son nuevos salvo los que se reutilizan de `docs/GLOSSARY.md` con el nombre que allí consta: `net_tax_liability` (cuota líquida, arts. 67 y 77), `accrual_date` (`Fiscal_types.TaxPeriod`), `DisabilityLevel` con sus constructores `None`, `Between33And65` y `AtLeast65` y `CompletedAge` (`Fiscal_types`).

#### Scopes

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### Tipos

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Descendiente con discapacidad a cargo | `Descendant` (constructor de `DisabledRelativeKind`) | Art. 81 bis.1 a) |
| Ascendiente con discapacidad a cargo | `Ascendant` (constructor de `DisabledRelativeKind`) | Art. 81 bis.1 b) |

#### `Differential_deductions.InternationalDoubleTaxation`

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Base liquidable del tipo de renta de que se trate | `taxable_base` | Art. 80.2 |
| Parte de base liquidable gravada en el extranjero | `foreign_taxed_taxable_base` | Art. 80.1 b) |
| Resultado de aplicar el tipo medio efectivo de gravamen a la parte de base liquidable gravada en el extranjero | `effective_rate_limit` | Art. 80.1 b) |
| Deducción por doble imposición internacional (la menor de las dos cantidades) | `international_double_taxation_deduction` | Art. 80.1 |

#### `Differential_deductions.MaternityDeduction`

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Importe de la deducción por maternidad que minora la cuota diferencial | `maternity_deduction_against_final_tax_due` | Art. 81.4; RIRPF 60.5.3.º |

#### `Differential_deductions.LargeFamilyAndDisabilityDeduction`

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Importe de las deducciones del art. 81 bis que minora la cuota diferencial | `large_family_and_disability_deduction_against_final_tax_due` | Art. 81 bis.3; RIRPF 60 bis.5.3.º |

#### Campos de `DisabledRelative`, `LargeFamilySituation` y `DisabledSpouse`

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Cotizaciones y cuotas totales a la Seguridad Social y Mutualidades devengadas con posterioridad al cumplimiento de los requisitos, por sus importes íntegros | `social_security_contributions` (campo de `DisabledRelative`, `LargeFamilySituation` y `DisabledSpouse`) | Art. 81 bis.2; RIRPF 60 bis.1 |

#### Internos de los sub-*scopes* de la letra que corresponda

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Requisitos de la letra correspondiente cumplidos | `requirements_met` (interno) | Art. 81 bis.1 |
| Requisitos de la letra correspondiente no cumplidos | `requirements_not_met` (interno) | Art. 81 bis.1 |

#### Términos del BOE que no se modelan en este ticket

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### Entradas y salidas añadidas al aplicar el método de la AEAT (art. 80.2, Wave Gate 3)

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Cuota íntegra total (estatal + autonómica, general + ahorro) | `total_gross_tax` | Art. 80.2 LIRPF; salida también de `Modelo100StateReturn` |
| Cuota íntegra del tipo de renta (general o del ahorro) | `income_type_gross_tax` | Art. 80.2 LIRPF |
| Componentes positivos de la base imponible del tipo de renta | `positive_income_components` | Art. 80.1.b) LIRPF; Manual AEAT cap. 18, B.3 |
| Rentas obtenidas y gravadas en el extranjero | `foreign_income` | Art. 80.1 LIRPF |
| Parte de base liquidable gravada en el extranjero (salida) | `foreign_taxed_taxable_base` | Art. 80.1.b) LIRPF |

### Withholdings (W1-18) — `src/lirpf/2026/withholdings.catala_en.md`

Términos nuevos de `src/lirpf/2026/withholdings.catala_en.md` (LIRPF 99, 100 y 101; RIRPF 74 a 112). Los identificadores de `Fiscal_types` (`DisabilityLevel`), de `Fiscal_math` (`ScaleBracket`, `ProgressiveScale`, `scale_brackets`, `base_amount`, `scale_gross_tax`) y los del glosario ya fijados en otras tandas se reutilizan sin cambios y no se repiten aquí.

#### 1. Tipos nuevos

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### 2. `WithholdingExclusionLimit` (art. 81 RIRPF)

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### 3. `EmploymentWithholdingRate` (arts. 82 a 86 RIRPF; arts. 80 y 101.1 LIRPF)

| Término BOE | Identificador | Artículo |
| :--- | :--- | :--- |
| Base para calcular el tipo de retención | `withholding_rate_base` | Art. 83 RIRPF |
| Mínimo personal y familiar para calcular el tipo de retención | `personal_and_family_allowance_for_withholding_rate` | Art. 84 RIRPF |
| Hijos con derecho a la aplicación del mínimo por descendientes | `children_entitled_to_descendants_allowance` | Art. 85.2 RIRPF |
| Escala del art. 85.1 RIRPF | `withholding_scale` | Art. 85.1 RIRPF; art. 101.1 LIRPF |
| Escala aplicada a la base para calcular el tipo de retención | `scale_quota_on_base` | Art. 85.1.1.º RIRPF |
| Importe de la retención | `withholding_amount` | Art. 82.5.ª RIRPF |

#### 4. `FixedWithholdings` (arts. 101.1 a 101.10 LIRPF; arts. 80.2 y 95.1 RIRPF)

| Término BOE | Identificador | Artículo |
| :--- | :--- | :--- |
| Clase de renta sujeta a tipo fijo | `income_class` (`WithholdingIncomeClass`) | Arts. 101.1 a 101.10 LIRPF |

#### 5. `QuarterlyInstallmentsMod130` (arts. 109 a 111 RIRPF; art. 101.11 LIRPF)

| Término BOE | Identificador | Artículo |
| :--- | :--- | :--- |
| Rendimiento neto del período | `economic_activity_net_income_for_period` | Art. 110.1.a) RIRPF |
| Importe a ingresar del pago fraccionado | `installment_payment` | Arts. 110 y 111.1 RIRPF |

#### 6. Colisiones a resolver por el Integrador

1. `withholding_rate` aparece en dos *scopes* del mismo módulo (`EmploymentWithholdingRate` y `FixedWithholdings`). Es el mismo término del BOE («tipo de retención» / «porcentaje de retención») en dos procedimientos distintos; no colisiona en Catala porque cada uno es un campo de un *scope* distinto, pero el glosario debe documentarlo como un identificador con dos sedes.
2. `withheld_income_at_least_70_percent` ya existe en el glosario para el art. 32.2.2.º f) LIRPF (renuncia a la estimación objetiva). El hecho del art. 109.2 RIRPF se propone como `prior_year_withheld_income_percentage` / `reference_withheld_income_percentage`, que son porcentajes y no un booleano, para no reutilizar un identificador con otro artículo.
3. `income_obtained_in_ceuta_or_melilla_with_deduction` se usa en tres *scopes* del módulo con el mismo significado del art. 68.4 LIRPF; conviene fijarlo en el glosario como término transversal si otra tanda lo necesita.

### Beckham_regime (W1-19) — `src/lirpf/2026/beckham_regime.catala_en.md`

Filas nuevas que introduce `src/lirpf/2026/beckham_regime.catala_en.md` (art. 93 LIRPF y arts. 113 a 120 RIRPF). Todos los identificadores son nuevos salvo los que se reutilizan de `docs/GLOSSARY.md` con el nombre que allí consta: `final_tax_due` (cuota diferencial, art. 79), `ScaleBracket` con `bracket_floor`, `bracket_width` y `applicable_rate`, `ProgressiveScale` con `scale_brackets`, `base_amount` y `scale_gross_tax` (`Fiscal_math`), `CompletedAge` con `birth_date`, `reference_date` y `completed_age` (`Fiscal_types`), y `foreign_tax_paid`, `net_tax_liability`, `taxable_base`, `foreign_taxed_taxable_base`, `effective_rate_limit` e `international_double_taxation_deduction` de `Differential_deductions.InternationalDoubleTaxation` (`docs/GLOSSARY.md`, W1-17).

#### 1. Scopes

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### 2. Tipos

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### 3. `Beckham_regime.BeckhamEligibility`

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| El régimen se aplica en el período impositivo | `regime_applies_in_tax_period` (salida) | Arts. 93.1 y 115 RIRPF |

#### 4. `Beckham_regime.BeckhamFamilyMemberEligibility`

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| El régimen especial se aplica al familiar | `family_regime_applies` (salida) | Arts. 93.3, 113.3, 115 y 118.4 RIRPF |

#### 5. `Beckham_regime.BeckhamTaxLiability`

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Escala del art. 93.2.e).1.º sobre el resto de rentas | `other_income_scale` (interno) | Art. 93.2.e).1.º |
| Escala del art. 93.2.e).1.º aplicada | `other_income_scale_applied` (sub-*scope* `Fiscal_math.ProgressiveScale`) | Art. 93.2.e).1.º |
| Base liquidable del régimen especial | `taxable_base` (salida) | Art. 93.2.d) |
| Cuota íntegra del régimen especial | `gross_tax` (salida) | Art. 93.2.e) |
| Deducción por doble imposición internacional aplicable al régimen | `international_double_taxation_deduction` (salida) | Art. 114.2.b) b') RIRPF y art. 80 LIRPF |
| Deducción por doble imposición internacional del art. 80 LIRPF, reutilizada | `international_double_taxation` (sub-*scope* `Differential_deductions.InternationalDoubleTaxation`) | Art. 114.2.b) b') RIRPF |

#### 6. `Beckham_regime.BeckhamEmploymentWithholding`

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Escala de retención del régimen especial | `withholding_scale` (interno) | Arts. 93.2.f) LIRPF y 114.3 RIRPF |
| Importe de la retención sobre rendimientos del trabajo | `employment_withholding_amount` (salida) | Arts. 93.2.f) LIRPF y 114.3 RIRPF |

#### 7. Colisiones a resolver por el Integrador

1. **`withholding_rate` frente a `ordinary_withholding_rate` y `excess_withholding_rate`.** `Withholdings` (W1-18) usa `withholding_rate` para el tipo único de retención de sus *scopes*. Aquí el BOE fija dos porcentajes sobre la misma base (24 por ciento y 47 por ciento sobre el exceso), así que un tipo único exigiría elegir uno de los dos y perder el otro; se proponen dos identificadores con el término del BOE que los distingue («el porcentaje de retención» y «el porcentaje aplicable al exceso»).
2. **`taxable_base` frente a `general_taxable_base` y `savings_taxable_base`.** El régimen del art. 93.2 no tiene base general y base del ahorro: tiene una sola base liquidable con dos partes gravadas por escalas distintas (`art. 93.2.d)`). Se propone `taxable_base`, y las dos partes entran como `savings_income_art_25_1_f` y `other_income`, para no reutilizar identificadores del art. 50 LIRPF con otro contenido.
3. **`net_tax_liability` no se propone.** En `InternationalDoubleTaxation` es la cuota líquida del art. 80.2 LIRPF; el art. 114.2.b) b') RIRPF ordena calcular el tipo medio efectivo con la **cuota íntegra** del resto de rentas, de modo que el *scope* del régimen le pasa `other_income_gross_tax` a ese parámetro reutilizado. La diferencia es la que fija el Reglamento y no un cambio de nombre.
4. **`acquires_fiscal_residence_in_spain` y `resident_in_spain_in_previous_five_tax_periods` se usan en dos *scopes* del módulo** (arts. 93.1 y 93.3.c), con el mismo significado del art. 93.1.a) y del art. 93.1, párrafo primero. Conviene fijarlos en el glosario como términos transversales si otra tanda modela la residencia fiscal.

#### 8. Términos del BOE que no se modelan en este ticket

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

### Filing_obligation_and_modelo100 (W1-20) — `src/lirpf/2026/filing_obligation_and_modelo100.catala_en.md`

Filas nuevas que introduce `src/lirpf/2026/filing_obligation_and_modelo100.catala_en.md` (LIRPF arts. 79, 96 y 97; RIRPF art. 61; AEAT Modelo 100), en el formato de `docs/GLOSSARY.md`. Todos los identificadores van en inglés y ninguno redefine un tipo ni un nombre de `Fiscal_types`, de `Fiscal_math` ni de los módulos de las tandas anteriores.

Los identificadores que ya figuran en `docs/GLOSSARY.md` se usan con el nombre que allí consta y **no se proponen**: `final_tax_due` (cuota diferencial, art. 79), `net_tax_liability` (cuota líquida, arts. 67 y 77, que aquí llega por `State_deductions`), `general_tax_base`, `savings_tax_base`, `general_taxable_base`, `savings_taxable_base`, `state_gross_tax`, `gross_employment_income`, `imputed_real_estate_income`, `net_movable_capital_income`, `filing_mode`, `family_unit_modality` y `FilingMode`, `ResidenceTerritory`.

#### Scopes

_Sin identificadores compartidos con otros módulos: el inventario completo de este bloque está en `docs/SYMBOLS_INDEX.md`._

#### `FilingObligation`

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Obligación de presentar declaración | `filing_obligation` | LIRPF 96 |
| Debe presentar declaración (obligación legal o solicitud de devolución) | `must_file` | LIRPF 96 y RIRPF 61.4 |

#### `Modelo100StateReturn`

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Cuota líquida total del Impuesto (suma de las cuotas líquidas estatal y autonómica) | `total_net_tax_liability` | LIRPF 79 |
| Importes que minoran la cuota líquida total (letras a) a e) del art. 79) | `payments_on_account` | LIRPF 79 a) a e) |
| Deducciones de los arts. 91.10 y 92.4 | `article_91_and_92_deductions` | LIRPF 79 b) |
| Retenciones, ingresos a cuenta y pagos fraccionados | `withholdings_and_payments_on_account` | LIRPF 79 e) |
| Importe de la deducción por maternidad que minora la cuota diferencial | `maternity_deduction_against_final_tax_due` | LIRPF 81.1 y 81.4 |
| Importe de las deducciones del art. 81 bis que minora la cuota diferencial | `large_family_and_disability_deduction_against_final_tax_due` | LIRPF 81 bis.1 y 81 bis.3 |
| Resultado de la declaración (a ingresar o a devolver) | `self_assessment_result` | LIRPF 97.1; AEAT Modelo 100 |

#### Notas para el Integrador

1. **`payments_on_account` no es una retención aislada.** Es la suma de las cinco letras del art. 79, que es exactamente el «total pagos a cuenta» de la casilla 0609 del Modelo 100. Las retenciones que el contribuyente sufre por cada pagador siguen llamándose `withholding_rate` / `withholding_amount` en `Withholdings`; no es el mismo concepto y no deben fusionarse.

2. **`self_assessment_result` frente a `final_tax_due`.** `final_tax_due` (cuota diferencial, art. 79) ya está en el glosario y **no se sustituye**. `self_assessment_result` es el resultado de restar a esa cuota las deducciones de los arts. 81 y 81 bis, que el art. 79 no enumera sino que el propio art. 81.1 y el art. 81 bis.1 mandan minorar de la cuota diferencial. Puede ser negativo (a devolver) y conserva el signo.

3. **`total_taxable_base` es suma, no una base nueva.** El art. 80.1.b) necesita «la base liquidable del artículo 50» del tipo de renta de que se trate; cuando el llamador trocea la base extranjera por tipo de renta, pasa el total aquí y el tipo medio se calcula sobre él. No colisiona con `general_taxable_base` ni con `savings_taxable_base`, que son sus sumandos.

4. **`applicable_employment_income_limit` es una salida, no una constante.** Publica el umbral que el art. 96.3 rebaja de 22.000 a 15.876 euros según los hechos del contribuyente; sirve de traza para los tests de frontera y evita repetir la condición del apartado 3.

5. **Colisión potencial.** `FilingObligation.total_gross_income` es el importe conjunto de rentas que exige el párrafo «En ningún caso» del art. 96.2, no la suma de rendimientos íntegros de los módulos de rentas, que se agregaría en las bases imponibles. Si la Oleada 2 necesita un total de rendimientos íntegros, debe usar otro identificador (`aggregate_gross_income` o similar) para no atribuir a este nombre dos magnitudes distintas.

6. **`gross_employment_income` se reutiliza.** Ya existe en el glosario con el art. 17 LIRPF; aquí es el importe del ejercicio a efectos del umbral del art. 96.2.a) y no un rendimiento íntegro recalculado. Mismo nombre y mismo concepto: no se propone una fila nueva.
