# Glosario canónico BOE (ES) <-> Catala (EN)

Toda declaración (`scope`, `structure`, `enumeration`, campo o variable) en `src/` debe usar
exactamente el identificador inglés de esta tabla o de `docs/SYMBOLS_INDEX.md`.

El glosario tiene **dos destinos** desde `F3-05`, y conviene no confundirlos:

1. **Aquí, a mano,** solo lo que no se puede deducir del código: los tipos transversales (§1 y
   §2), los términos compartidos entre módulos o entre contratos `produces`/`consumes` (§4, §5 y
   §7) y las **decisiones y notas de interpretación** de cada módulo (§6 y §8). Un término nuevo se
   propone en `docs/glossary_proposals/<ticket>.md` y lo incorpora el Integrador.
2. **En `docs/SYMBOLS_INDEX.md`, autogenerado,** el inventario completo de símbolos de `src/`
   (scopes, estructuras, enumeraciones, campos y variantes, con su tipo y su fichero). Se
   regenera con `python3 scripts/generate_symbol_index.py` y `check_repo.py` falla si está
   desactualizado, así que **no se edita a mano**: un campo local de un módulo no necesita fila
   aquí, porque nadie más lo consume y ya está indexado.

La tabla de §5 se refresca al cerrar cada tanda leyendo `src/` (identificadores que aparecen en
más de un módulo o en un contrato del backlog); la de §7 hace lo mismo para la capa autonómica.

## Tipos transversales (`Fiscal_types`)

| Término BOE / AEAT | Identificador Catala | Tipo / Notas |
| :--- | :--- | :--- |
| Período impositivo (arts. 12 y 13 LIRPF) | `TaxPeriod` | `scope` con `tax_year`, `deceased_on`, `period_start`, `accrual_date`, `period_end` |
| Ejercicio fiscal | `tax_year` | `integer` (ej. `2026`); entrada de `TaxPeriod` |
| Fecha de fallecimiento del contribuyente | `deceased_on` | `optional of date`; entrada de `TaxPeriod` (art. 13 LIRPF) |
| Inicio del período impositivo | `period_start` | `date`; salida de `TaxPeriod` (1 de enero del ejercicio) |
| Fecha de devengo | `accrual_date` | `date`; salida de `TaxPeriod` (31-12 o fecha de fallecimiento, arts. 12.2 y 13.2) |
| Fin del período impositivo | `period_end` | `date`; salida de `TaxPeriod` (coincide con `accrual_date`) |
| Precondición del contrato de `deceased_on` (ADR 001 §6) | `TaxPeriodPrecondition` | `scope` con `tax_year`, `deceased_on` y `deceased_on_within_tax_year`; `TaxPeriod` la exige con un `assertion`, así que la rama rechazada solo se puede probar aquí |
| ¿El fallecimiento cae dentro del ejercicio? | `deceased_on_within_tax_year` | `boolean`; salida de `TaxPeriodPrecondition` (contrato de uso, no regla de los arts. 12 y 13) |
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
| `acquisition_value` | `Capital_gains_rules`, `Employment_gross`, `Madrid_investment_deductions` | Precio, contraprestación o valor de la adquisición | Art. 43.1.1.º a), párrafo 3.º; CCAA_MADRID 17 bis.1 (valor de adquisición de los elementos patrimoniales) |
| `article_68_1_and_68_6_deductions` | `Filing_obligation_and_modelo100`, `State_deductions` | Deducciones de los apartados 1 y 6 del art. 68 | Art. 67.1.a) |
| `article_68_2_to_68_5_deductions` | `Filing_obligation_and_modelo100`, `State_deductions`, `<CCAA>_tax_liability` (Oleada 2) | Importe total de las deducciones de los apartados 2, 3, 4 y 5 del art. 68 | Art. 67.1.b) y 77.1.a) |
| `article_91_and_92_deductions` | `Filing_obligation_and_modelo100` | Deducciones de los arts. 91.10 y 92.4 | LIRPF 79 b) |
| `Ascendant` | `Differential_deductions`, `Minimo_personal` | Ascendiente | Arts. 59.1 y 60.2 |
| `base_scale` | `State_gross_tax` | — | — |
| `business_income_determined_by_direct_estimation` | `Business_objective_and_reductions` | Rendimiento neto de la actividad determinado con arreglo al método de estimación directa; es `internal` y se deriva de `estimation_method` (normal o simplificada sí, objetiva no) | LIRPF 32.2.2.º a) y 32.3 |
| `business_net_income` | `Business_objective_and_reductions` | Rendimiento neto de las actividades económicas | LIRPF 32.2.1.º y 32.3 |
| `business_net_income_after_reductions` | `Business_objective_and_reductions`, `Filing_obligation_and_modelo100`, `Tax_bases_integration` | Rendimiento neto de actividades económicas una vez aplicadas las reducciones del artículo 32 | LIRPF 32 |
| `capital_gain` | `Capital_gains_exemptions` | Ganancia patrimonial obtenida | 38 LIRPF |
| `capital_gain_or_loss` | `Capital_gains_rules` | Importe de la ganancia o pérdida patrimonial | `money` |
| `cfc_imputed_income` | `Filing_obligation_and_modelo100`, `Imputed_income`, `Tax_bases_integration` | renta imputable por transparencia fiscal internacional | 91 |
| `children` | `Differential_deductions`, `Joint_filing` | Hijos del contribuyente a 31 de diciembre | Arts. 82.1 y 82.3 |
| `children_entitled_to_descendants_allowance` | `Filing_obligation_and_modelo100`, `Galicia_scale`, `Madrid_regional_gross_tax`, `State_gross_tax`, `Withholdings` | Derecho de los hijos a la aplicación del mínimo por descendientes del artículo 58 | Arts. 64, 75 y 58 |
| `company_collective_dependency_premium_reduction` | `Tax_base_reductions` | Reducción de las primas a seguros colectivos de dependencia satisfechas por la empresa, con el límite propio de 5.000 euros anuales | Arts. 51.5 y 52.1, último párrafo |
| `compensatory_pension_and_alimony_reduction` | `Filing_obligation_and_modelo100`, `Tax_base_reductions` | Reducciones del art. 55 (pensiones compensatorias y anualidades por alimentos) | Art. 55 |
| `computed_capital_gain_or_loss` | `Capital_gains_exemptions`, `Capital_gains_rules` | Pérdida patrimonial computada en el período | `money` |
| `corporate_transparency_imputed_income` | `Filing_obligation_and_modelo100`, `Tax_bases_integration` | Imputación de rentas del Capítulo II del Título VII del texto refundido de la Ley del Impuesto sobre Sociedades | Art. 45 |
| `deductible_expenses` | `BalearicIslands_landlord_and_occupied_home_deductions`, `Movable_capital_income`, `Real_estate_income` | Gastos deducibles del rendimiento o de la deducción en que se declaran | El del precepto que los enumera en cada módulo |
| `deferred_capital_loss` | `Capital_gains_rules` | Pérdida patrimonial pendiente de integrar (con signo negativo) | `money` |
| `Descendant` | `Differential_deductions`, `Minimo_personal` | Descendiente (hijo o persona asimilada por tutela o acogimiento) | Arts. 58.1 y 60.2 |
| `direct_business_net_income` | `Business_direct_estimation` | Rendimiento neto de actividades económicas | LIRPF 28.1 |
| `direct_estimation_modality` | `Business_direct_estimation` | Modalidad de estimación directa aplicable al contribuyente | LIRPF 30.1 |
| `disability_level` | `Business_objective_and_reductions`, `Differential_deductions`, `Employment_net`, `Madrid_foster_care_deductions`, `Minimo_personal` | Grado de discapacidad acreditado (del contribuyente, del ascendiente, del descendiente o de la persona acogida) | Arts. 19.2.f), 58.1, 59.1 y 60.3 LIRPF; CCAA_MADRID 7.1 |
| `disability_plan_reduction` | `Filing_obligation_and_modelo100`, `Tax_base_reductions` | Reducciones del art. 53 (sistemas constituidos a favor de personas con discapacidad) | Art. 53 |
| `donations_deduction` | `Cantabria_donations_deduction`, `Madrid_donations_deduction`, `State_deductions` | Deducción por donativos y otras aportaciones | Art. 68.3 LIRPF (estatal); CCAA_CANTABRIA y CCAA_MADRID 9 (autonómicas) |
| `economic_activity_net_income_for_period` | `Withholdings` | Rendimiento neto del período | Art. 110.1.a) RIRPF |
| `effective_rate_limit` | `Differential_deductions` | Resultado de aplicar el tipo medio efectivo de gravamen a la parte de base liquidable gravada en el extranjero | Art. 80.1 b) |
| `electric_vehicle_and_charging_point_deduction` | `Filing_obligation_and_modelo100`, `State_deductions` | Deducción por adquisición de vehículos eléctricos y por instalación de puntos de recarga | DA 58.ª |
| `employment_income` | `Business_objective_and_reductions` | Rendimientos del trabajo percibidos en el período impositivo (requisito de su ausencia) | LIRPF 32.2.2.º e) |
| `employment_withholding_amount` | `Beckham_regime` | Importe de la retención sobre rendimientos del trabajo | Arts. 93.2.f) LIRPF y 114.3 RIRPF |
| `energy_efficiency_housing_deduction` | `Filing_obligation_and_modelo100`, `State_deductions` | Deducción por obras de mejora de la eficiencia energética de viviendas | DA 50.ª |
| `excess_related_party_income` | `Filing_obligation_and_modelo100`, `Tax_bases_integration` | Rendimientos del capital mobiliario correspondientes al exceso que forman parte de la renta general | Art. 46.a), párrafo segundo |
| `estimation_method` | `Business_direct_estimation`, `Business_objective_and_reductions` | Método de determinación del rendimiento neto de las actividades económicas: estimación directa normal, directa simplificada u objetiva | LIRPF 27.1, 30.1 y 31.1 |
| `exempt_capital_gain` | `Capital_gains_exemptions`, `Capital_gains_rules` | Ganancia patrimonial exenta | `money` |
| `exempt_severance_income` | `Exemptions_and_accrual` | Indemnización exenta | Art. 7.e |
| `family_regime_applies` | `Beckham_regime` | El régimen especial se aplica al familiar | Arts. 93.3, 113.3, 115 y 118.4 RIRPF |
| `family_unit_modality` | `Filing_obligation_and_modelo100`, `Joint_filing`, `Tax_base_reductions` | — | — |
| `filing_mode` | `Filing_obligation_and_modelo100`, `Joint_filing`, `Tax_base_reductions` | Modalidad de tributación resultante (individual o conjunta) | Arts. 83.1 y 83.2 |
| `filing_obligation` | `Filing_obligation_and_modelo100` | Obligación de presentar declaración | LIRPF 96 |
| `food_annuities_to_children` | `Filing_obligation_and_modelo100`, `Galicia_scale`, `Madrid_regional_gross_tax`, `State_gross_tax` | Anualidades por alimentos a favor de los hijos previstas en la letra k) del artículo 7 | Arts. 64, 75 y 7.k |
| `foreign_income` | `Differential_deductions` | Rentas obtenidas y gravadas en el extranjero | Art. 80.1 LIRPF |
| `foreign_income_general` | `Filing_obligation_and_modelo100` | — | — |
| `foreign_income_savings` | `Filing_obligation_and_modelo100` | — | — |
| `foreign_tax_paid_general` | `Filing_obligation_and_modelo100` | — | — |
| `foreign_tax_paid_savings` | `Filing_obligation_and_modelo100` | — | — |
| `foreign_taxed_taxable_base` | `Differential_deductions` | Parte de base liquidable gravada en el extranjero | Art. 80.1 b) |
| `foreign_work_exempt_income` | `Exemptions_and_accrual` | Rendimientos del trabajo exentos por trabajos en el extranjero | Art. 7.p |
| `general_base_gross_tax` | `State_gross_tax` | Cuota de la escala general estatal sobre la base liquidable general | Art. 63.1 |
| `general_capital_gain_or_loss` | `Capital_gains_exemptions`, `Filing_obligation_and_modelo100`, `Tax_bases_integration` | Ganancias y pérdidas patrimoniales excluidas las previstas en el artículo siguiente | Art. 48.b) |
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
| `irregular_work_reduction` | `Employment_gross`, `Employment_net` | Reducción del 30 por ciento por rendimientos irregulares; W1-03 la descuenta del rendimiento íntegro (art. 18.1) en sus tres *scopes* | Art. 18.1, 18.2 y 18.3 |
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
| `primary_residence_exemption` | `Capital_gains_exemptions` | Ganancia exenta por transmisión de la vivienda habitual de mayores de 65 años o en situación de dependencia severa o gran dependencia, que el agregador descuenta del saldo | Art. 33.4.b) |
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
| `regional_general_gross_tax` | `Filing_obligation_and_modelo100`, `<CCAA>_scale` y `<CCAA>_tax_liability` (Oleada 2) | Cuota de la escala autonómica general sobre la base liquidable general | Arts. 74 y 75 LIRPF |
| `regional_net_tax_liability` | `Filing_obligation_and_modelo100`, `<CCAA>_tax_liability` (Oleada 2) | Cuota líquida autonómica | Art. 77 |
| `regional_savings_gross_tax` | `Filing_obligation_and_modelo100`, `<CCAA>_scale` y `<CCAA>_tax_liability` (Oleada 2) | Cuota de la escala autonómica del ahorro sobre la base liquidable del ahorro | Art. 76 LIRPF |
| `requirements_met` | `BalearicIslands_landlord_and_occupied_home_deductions`, `Differential_deductions`, `Exemptions_and_accrual`, `Extremadura_care_deductions`, `Madrid_investment_deductions`, `Murcia_household_care_deductions` | Requisitos del precepto o de la letra correspondiente cumplidos (booleano genérico) | Art. 81 bis.1 en `Differential_deductions`; el del precepto en los demás módulos |
| `requirements_not_met` | `Differential_deductions`, `Exemptions_and_accrual` | Requisitos de la letra correspondiente no cumplidos (booleano genérico) | Art. 81 bis.1 |
| `savings_base_gross_tax` | `State_gross_tax` | Cuota de la escala del ahorro sobre la base liquidable del ahorro | Art. 66.1 |
| `savings_capital_gain_or_loss` | `Capital_gains_exemptions`, `Filing_obligation_and_modelo100`, `Tax_bases_integration` | Saldo de las ganancias y pérdidas patrimoniales puestas de manifiesto con ocasión de transmisiones de elementos patrimoniales, ya depurado de las exenciones de los arts. 33.4.b) y 38 y del abatimiento de la DT 9.ª | Art. 46.b) y art. 49.1.b) |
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
| `state_personal_and_family_allowance` | `Filing_obligation_and_modelo100`, `Minimo_personal`, `State_gross_tax`, `<CCAA>_minimum` y `<CCAA>_tax_liability` (Oleada 2) | Mínimo personal y familiar antes de la modulación autonómica | Art. 56.3 |
| `state_savings_scale` | `State_gross_tax` | — | — |
| `tax_haven_iic_imputed_income` | `Filing_obligation_and_modelo100`, `Tax_bases_integration` | Imputación de rentas por instituciones de inversión colectiva constituidas en paraísos fiscales | Art. 95 |
| `taxable_base` | `Beckham_regime`, `Differential_deductions` | Base liquidable del tipo de renta de que se trate | Art. 80.2 |
| `taxpayer_age` | `Andalucia_housing_deductions`, `Capital_gains_exemptions`, `Capital_gains_rules`, `Catalonia_minimum`, `Madrid_ascendants_and_selfemployment_deductions`, `Madrid_housing_lease_deductions`, `Madrid_taxpayer_and_ascendants_minimum`, `Madrid_vacant_and_depopulation_housing_deductions`, `Minimo_personal` | Edad cumplida del contribuyente en la fecha de referencia del precepto (la de devengo, salvo los arts. 33.4.b y 38.3, que usan la de la transmisión) | `integer`, calculado con `Fiscal_types.CompletedAge` (arts. 33.4.b, 38.3, 57.2 y 61.3.ª LIRPF) |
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
5. **Art. 18.1 LIRPF: la reducción del art. 18 entra por `irregular_work_reduction`.** Los tres *scopes* del módulo reciben el rendimiento íntegro y la reducción que publica `Employment_gross.IrregularWorkReduction` (W1-02), y calculan con ellos la cuantía computable del art. 18.1 (`income_computed_after_art_18_2`). Así quien llama no tiene que restar el art. 18 por su cuenta ni pasar dos «rendimientos íntegros» distintos a *scopes* de la misma cadena; el ejemplo del capítulo 3 del Manual (`tests/golden_aeat/aeat_caso_practico_trabajo.json`) cuadra al céntimo con esta lectura: 20.300 − 3.060 = 17.240.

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
| Método de determinación del rendimiento neto (directa normal, directa simplificada u objetiva) | `estimation_method` (`EstimationMethod`) | LIRPF 27.1, 30.1 y 31.1 |
| Rendimiento neto de actividades económicas | `direct_business_net_income` | LIRPF 28.1 |

#### Notas para el Integrador

- `EstimationMethod` (`DirectNormal` / `DirectSimplified` / `Objective`) es la clasificación completa del
  art. 27.1 LIRPF y la consume `Business_objective_and_reductions.BusinessIncomeReductions`
  (W1-07) para el requisito «por el método de estimación directa» de los arts. 32.2 y 32.3.
  No se amplía `DirectEstimationModality` con la objetiva: el art. 30.1 solo enumera las dos
  modalidades de la directa.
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
| Método de estimación con el que se determina el rendimiento neto (lo publica W1-06) | `estimation_method` (`Business_direct_estimation.EstimationMethod`) | LIRPF 32.2 y 32.3 |
| Rendimientos del trabajo percibidos en el período impositivo (requisito de su ausencia) | `employment_income` | LIRPF 32.2.2.º e) |

#### Salidas de `BusinessIncomeReductions`

| Término BOE / AEAT | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Rendimiento neto de actividades económicas una vez aplicadas las reducciones del artículo 32 | `business_net_income_after_reductions` | LIRPF 32 |

#### Identificadores internos (no forman parte del glosario público, se listan por trazabilidad)

`reducible_generation_income`, `business_income_determined_by_direct_estimation` (derivado de
`estimation_method`), `employment_income_requirement_met`,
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
| Valor del patrimonio neto **que corresponda a los valores transmitidos** (balance del último ejercicio cerrado antes del devengo) | `net_equity_value` | `money` | Art. 37.1.b), párr. 3.º. Ya prorrateado por la fracción transmitida; nunca el total de la sociedad (B0-B, ADR 010 §4.2) |
| Promedio de los resultados de los tres ejercicios sociales cerrados antes del devengo, en la parte que corresponda a los valores transmitidos | `three_year_average_results` | `money` | Art. 37.1.b), párr. 4.º. Mismo prorrateo que el patrimonio neto (B0-B, ADR 010 §4.2) |
| Valor de transmisión «así calculado» que se tiene en cuenta para el valor de adquisición del adquirente | `acquirer_acquisition_amount` | `optional of money` | Art. 37.1.b), párr. 5.º. `Present` solo en la transmisión onerosa de valores no admitidos (B0-A, ADR 010 §4.1) |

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

#### Scope agregador `NetCapitalGainsAndLosses` (Oleada 3)

Publica el saldo depurado de cada grupo con el nombre que consume `Tax_bases_integration`
(`savings_capital_gain_or_loss` y `general_capital_gain_or_loss`) y cierra el contrato
W1-08/W1-09 → W1-13. Sus entradas son `computed_capital_gain_or_loss` y
`primary_residence_exemption` (de W1-08) y, del propio módulo, las tres exenciones del art. 38
(`primary_residence_reinvestment_exemption`, `startup_reinvestment_exemption`,
`over65_annuity_reinvestment_exemption`), `abatement_amount` y `unjustified_capital_gain`. La suma
de las cinco minoraciones es `total_savings_exemptions` (`internal`). El saldo del ahorro puede
salir negativo: la compensación del art. 49 es de `Tax_bases_integration`, no de este *scope*.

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
2. **`general_capital_gain_or_loss` y `unjustified_capital_gain`.** El art. 39 LIRPF manda integrar la ganancia patrimonial no justificada en la base liquidable general, así que su destino es la letra b) del art. 48. Desde la Oleada 3 el productor es el agregador `Capital_gains_exemptions.NetCapitalGainsAndLosses` (W1-09), que recibe `unjustified_capital_gain` y lo publica como `general_capital_gain_or_loss` sin minorarlo. Ninguno de los dos nombres se sustituye por el otro: el primero designa el saldo de la categoría, el segundo el importe del supuesto del art. 39.
3. **`savings_capital_gain_or_loss` frente a `computed_capital_gain_or_loss`.** `computed_capital_gain_or_loss` (W1-08) es el resultado por elemento tras los bloqueos del art. 33.5; `savings_capital_gain_or_loss` es el saldo del período ya depurado de las exenciones de los arts. 33.4 y 38 y del abatimiento de la DT 9.ª, y desde la Oleada 3 lo publica `Capital_gains_exemptions.NetCapitalGainsAndLosses` (W1-09), que es su único productor: el llamador ya no compone el saldo a mano.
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

## 7. Términos compartidos entre módulos (Oleada 2)

Identificadores de la capa autonómica y foral (`src/ccaa/2026/<slug>/`) que aparecen en **más de un
módulo** de la Oleada 2 o que forman parte de un contrato `produces`/`consumes` de
`docs/wave2_backlog/<slug>.json`, y que no figuran ya en §1, §2 ni §5. Se incorporan al fusionar las
propuestas de `docs/glossary_proposals/W2-*.md` en la consolidación P4 de la Oleada 2; las decisiones
de cada módulo y los términos del BOE que no se modelan están en §8.

En la columna de módulos, `<CCAA>_scale`, `<CCAA>_minimum` y `<CCAA>_tax_liability` son las tres
piezas que repiten las quince comunidades de régimen común (p. ej. `Galicia_scale`,
`Catalonia_minimum` y `CastileAndLeon_tax_liability`): no se enumeran comunidad a comunidad. Un campo
que solo vive dentro de un *scope* y las etiquetas de regla de un módulo no necesitan fila aquí —los
indexa `docs/SYMBOLS_INDEX.md`—, salvo que encierren una decisión, y entonces están en §8.

| Identificador | Módulos | Término BOE / AEAT | Artículo, tipo o nota |
| :--- | :--- | :--- | :--- |
| `allowance_generating_ascendants` | `Madrid_disability_minimum`, `Madrid_taxpayer_and_ascendants_minimum` (y `Minimo_personal.AllowanceGeneratingAscendants`, W1-11) | Ascendientes con derecho al mínimo por ascendientes, ya depurados por la Oleada 1 | Arts. 59.1, 61.2.ª y 61.5.ª LIRPF; `list of Ascendant` |
| `allowance_generating_descendants` | `Madrid_disability_minimum` (y `Minimo_personal.AllowanceGeneratingDescendants`, W1-11) | Descendientes con derecho al mínimo por descendientes, ya depurados por la Oleada 1 | Arts. 58.1, 61.2.ª y 61.5.ª LIRPF; `list of Descendant` |
| `article_4_income_limit_met` | `Madrid_birth_and_adoption_deductions` (consume), `Madrid_deduction_limits` (produce) | Base imponible del contribuyente dentro del límite de la deducción del art. 4 | CCAA_MADRID 18.1, párrafo segundo; `boolean` |
| `articles_6_7_8_income_limit_met` | `Madrid_deduction_limits` (produce), `Madrid_foster_care_deductions`, `Madrid_housing_lease_deductions` | Base imponible del contribuyente dentro del límite de las deducciones de los arts. 6, 7 y 8 | CCAA_MADRID 18.1, párrafo primero; `boolean` |
| `articles_10_to_13_bis_income_limit_met` | `Madrid_deduction_limits` (produce), `Madrid_education_deductions`, `Madrid_vacant_and_depopulation_housing_deductions` | Base imponible dentro del límite de las deducciones de los arts. 10 a 13 bis (30.930 euros por miembro) | CCAA_MADRID 18.2; `boolean` |
| `birth_or_adoption_deduction` | `CastileLaMancha_birth_and_family_deductions`, `Catalonia_birth_and_foster_deductions`, `Galicia_birth_deduction`, `Madrid_birth_and_adoption_deductions` | Deducción autonómica por nacimiento o adopción de hijos | CCAA_CASTILLA_LA_MANCHA 1; CCAA_CATALUNA 612-1.1; CCAA_GALICIA 5.Dos; CCAA_MADRID 4 |
| `donations_base_limit` | `Madrid_deduction_limits` (produce), `Madrid_donations_deduction` (consume) | Tope de la base de la deducción por donativos: el 10 por 100 de la base liquidable general más ahorro, acotado en cero | CCAA_MADRID 18.3; `money` (euros de tope, no porcentaje) |
| `family_unit_income_limit_met` | `Madrid_deduction_limits` (produce), `Madrid_birth_and_adoption_deductions`, `Madrid_housing_lease_deductions` | Suma de las bases imponibles de la unidad familiar dentro del límite de 61.860 euros | CCAA_MADRID 18.1, párrafo tercero; `boolean` |
| `family_unit_members` | `Madrid_deduction_limits` | Número de miembros computables de la unidad familiar (entero ≥ 1; el contribuyente computa como uno) | CCAA_MADRID 18.2; `integer` |
| `family_unit_tax_bases_sum` | `Madrid_deduction_limits`, `Murcia_household_care_deductions` | Suma de las bases imponibles general y del ahorro de todos los miembros de la unidad familiar de la que el contribuyente pueda formar parte, cada miembro una sola vez | CCAA_MADRID 18.1 y 18.2; CCAA_MURCIA 1.Once.2.b); `money` |
| `foster_care_deduction` | `Catalonia_birth_and_foster_deductions`, `Galicia_family_deductions` | Deducción autonómica por acogimiento familiar de menores | CCAA_CATALUNA 612-1.2; CCAA_GALICIA 5.Cuatro |
| `household_employee_contributions` | `Madrid_education_deductions`, `Murcia_household_care_deductions`, `Valencia_household_employee_deduction` | Cuotas ingresadas por el Sistema Especial de Empleados del Hogar del Régimen General de la Seguridad Social | CCAA_MADRID 11 bis; CCAA_MURCIA 1.Once; CCAA_COMUNITAT_VALENCIANA 4.Uno.i); variantes de nombre en §8 |
| `income_limit_met` | `Andalucia_housing_deductions`, `BalearicIslands_landlord_and_occupied_home_deductions`, `BalearicIslands_selfemployment_and_hard_to_fill_deductions`, `CastileLaMancha_birth_and_family_deductions`, `Murcia_household_care_deductions` | Cumplimiento del límite de base imponible o de renta que fija el precepto de cada módulo | `boolean`; el umbral y el precepto son de cada módulo |
| `large_family_deduction` | `CastileLaMancha_birth_and_family_deductions`, `Galicia_family_deductions` | Deducción autonómica por familia numerosa | CCAA_CASTILLA_LA_MANCHA 2; CCAA_GALICIA 5.Tres.2 |
| `large_family_special_category` | `CastileLaMancha_birth_and_family_deductions`, `Galicia_family_deductions` | Título de familia numerosa de categoría especial (frente a la general) | CCAA_CASTILLA_LA_MANCHA 2.1.b); CCAA_GALICIA 5.Tres.2.a); `boolean` |
| `large_family_title` | `CastileLaMancha_birth_and_family_deductions`, `Galicia_family_deductions` | Título de familia numerosa vigente a la fecha de devengo (Ley 40/2003, fuera de `sources/`) | CCAA_CASTILLA_LA_MANCHA 2.1; CCAA_GALICIA 5.Tres.2; `boolean` |
| `municipality_population` | `Galicia_birth_deduction`, `Madrid_vacant_and_depopulation_housing_deductions` | Población del municipio de residencia, en habitantes (en Madrid, la del INE a 1 de enero del ejercicio anterior al del devengo) | CCAA_GALICIA 5.Dos.1, último párrafo; CCAA_MADRID 10 bis.1; `integer` |
| `ownership_share` | `Cantabria_vacant_dwelling_deduction` y las demás deducciones de vivienda arrendada de la Oleada 2 (en `Madrid_vacant_and_depopulation_housing_deductions` el nombre de la spec es `property_ownership_share`) | Porcentaje de participación del contribuyente en la propiedad del inmueble, en plena propiedad o en usufructo, acotado en [0, 1] | CCAA_CANTABRIA 2.17.3; `decimal` |
| `period_days` | `BalearicIslands_landlord_and_occupied_home_deductions`, `BalearicIslands_selfemployment_and_hard_to_fill_deductions` y los módulos de la Comunitat Valenciana | Días del período impositivo del contribuyente, para la «parte proporcional correspondiente al periodo impositivo» de los máximos por vivienda y por isla | Art. 12 LIRPF; `integer` (divisor blindado con `Integer.max of (period_days, 1)`) |
| `proration_share` | `CastileLaMancha_birth_and_family_deductions` | Proporción del prorrateo del mínimo por descendientes aplicable a la deducción | CCAA_CASTILLA_LA_MANCHA 13.4, párrafo segundo, con art. 61.1.ª LIRPF; `decimal` |
| `regional_allowance_adjustment` | `CastileAndLeon_tax_liability`, `Madrid_regional_settlement` | Ajuste del mínimo personal y familiar por los importes aprobados por la Comunidad Autónoma (diferencia entre el mínimo autonómico y el estatal antes de la modulación) | Art. 56.3 LIRPF; `money` |
| `regional_ascendants_allowance` | `Madrid_taxpayer_and_ascendants_minimum` | Mínimo por ascendientes con las cuantías autonómicas | CCAA_MADRID 2 ter a) y b) |
| `regional_disability_allowance` | `Madrid_disability_minimum` | Mínimo por discapacidad con las cuantías autonómicas (contribuyente, ascendientes y descendientes) | CCAA_MADRID 2 quater a) a d) |
| `regional_personal_and_family_allowance` | `Catalonia_minimum` (salida) y los cierres autonómicos que la consumen | Mínimo personal y familiar autonómico: suma de los cuatro mínimos con las cuantías que aprueba la comunidad | Arts. 56.3 y 57 a 60 LIRPF |
| `regional_taxpayer_personal_allowance` | `Catalonia_minimum`, `Madrid_taxpayer_and_ascendants_minimum` | Mínimo del contribuyente con las cuantías autonómicas | CCAA_CATALUNA 611-2; CCAA_MADRID 2 a) y b) |
| `sharing_share` | `Galicia_birth_deduction`, `Galicia_family_deductions` (y `Andalucia_family_deductions`, W2-AN-05, pendiente en §8) | Fracción de la deducción que corresponde a cada contribuyente, en `decimal` | Reparto por partes iguales del art. 61.1.ª LIRPF o del precepto de la deducción |
| `single_parent_family` | `CastileLaMancha_birth_and_family_deductions`, `Catalonia_birth_and_foster_deductions`, `Valencia_household_employee_deduction` | Condición de familia monoparental a la fecha de devengo | CCAA_CASTILLA_LA_MANCHA 2 bis.1 a 3; CCAA_CATALUNA 612-1.1.c); CCAA_COMUNITAT_VALENCIANA 4.Uno.i); `boolean` |
| `single_parent_family_deduction` | `CastileLaMancha_birth_and_family_deductions` (y `Andalucia_family_deductions`, W2-AN-05, pendiente en §8) | Deducción autonómica por familia monoparental | CCAA_CASTILLA_LA_MANCHA 2 bis.1; CCAA_ANDALUCIA 13 |
| `state_ascendants_allowance`, `state_descendants_allowance`, `state_disability_allowance` | `Catalonia_minimum` (entradas) | Importe estatal del mínimo de cada clase que el llamador entrega al mínimo autonómico, ya depurado y prorrateado | Arts. 56.3, 58, 59 y 60 LIRPF; salidas de `Minimo_personal` (W1-11) con el prefijo `state_` |
| `taxpayer_birth_date` | `Andalucia_housing_deductions`, `Catalonia_minimum` | Fecha de nacimiento del contribuyente, para calcular la edad a la fecha de devengo | Art. 61.3.ª LIRPF; `date` |
| `taxpayers_sharing_deduction` | `Catalonia_widowhood_and_celiac_deductions`, `Extremadura_care_deductions`, `Galicia_family_deductions`, `Madrid_ascendants_and_selfemployment_deductions`, `Madrid_birth_and_adoption_deductions`, `Madrid_education_deductions`, `Madrid_foster_care_deductions`, `Valencia_household_employee_deduction` | Contribuyentes con derecho a la deducción respecto de la misma persona o el mismo hecho, entre los que el importe se prorratea por partes iguales | Art. 61.1.ª LIRPF y el precepto de cada deducción; `integer` |

### 7.1 Nombres genéricos con varias sedes

La Oleada 2 repite en módulos distintos nombres que solo coinciden en el tipo, porque cada precepto
los define para su propia magnitud. No son términos canónicos de un concepto legal único: **no se
reutilizan fuera de su módulo** sin comprobar el precepto y, si un ticket nuevo necesita la misma
magnitud, el Planner debe cualificarlo en la `catala-metadata` congelada (AGENTS.md §5.1).

| Identificador | Tipo | Qué es en cada módulo | Riesgo |
| :--- | :--- | :--- | :--- |
| `coefficient` | `decimal` | Porcentaje de la deducción: 6 % y 15 % en Andalucía (arts. 9 y 10), 15 % en Galicia (art. 5.Veinticinco), 20 % en Murcia (1.Once) | Cada *scope* tiene el suyo; el mismo nombre con tres porcentajes distintos |
| `deduction_amount` | `decimal` | Producto del porcentaje y de la base, arrastrado en `decimal` hasta el único redondeo (ADR 003 §3.d): Cantabria 2.17, Illes Balears 7 ter, Madrid arts. 7 bis, 8, 8 bis, 8 ter, 9, 11 bis y 17 | Es el nombre genérico de «lo que se deduce antes de redondear»; no hay término del BOE detrás |
| `income_limit_met` | `boolean` | Cumplimiento del umbral de renta del precepto de cada módulo | El umbral cambia en cada comunidad y a veces en cada artículo de la misma comunidad |
| `maximum_deduction` | `money` | Límite de la **deducción** (no de la base): 1.200 y 1.500 euros en Andalucía (art. 10.1 y 10.2), 105 euros en Galicia (art. 5.Veinticinco.1), 400 euros en Murcia (1.Once) | Se confunde con `maximum_deduction_base`, que es el tope de la base |
| `maximum_deduction_base` | `money` | Tope de la **base** de la deducción: 9.040 euros en Andalucía (art. 9.3); en `PrimaryResidenceTransitionalDeduction` (W1-16), la base máxima del art. 68.1.1.º (100.000 euros) | Dos cuantías y dos leyes detrás del mismo nombre; citar siempre el precepto |
| `total_amount` | `money` | Importe total de la deducción antes del reparto: 250 euros por persona celiaca en Cataluña (art. 612-15.1) | No es `total_amount_obtained` (importe obtenido en la transmisión, W1-09) ni `total_gross_tax` |

### 7.2 Colisión detectada y no incorporada: `base_amount`

`docs/glossary_proposals/W2-AN-05.md` propone `base_amount` como «cuantía base de la deducción por
familia monoparental (100 euros)» —`internal` de `Andalucia_family_deductions`, con `$100.00` y
`$200.00` según la categoría— y lo da por reutilizado del glosario. **No es el mismo término** que
`base_amount` de §2 (`Fiscal_math.ProgressiveScale`: base sobre la que se aplica la escala, `money`
que entra en `progressive_scale`), de modo que la fila habría dejado dos definiciones incompatibles
en el mismo documento.

La propuesta **queda sin consolidar** en `docs/glossary_proposals/W2-AN-05.md` junto con sus demás
filas, y el módulo sigue usando el nombre que fijó su `catala-metadata` congelada: renombrarlo exige
recongelar la spec (AGENTS.md §5.1) y no es de esta tarea. El mismo nombre, con el mismo significado
de «cuantía de la deducción», aparece ya en `CastileAndLeon_large_family_deduction`,
`CastileAndLeon_multiple_birth_and_adoption_expenses_deductions` y
`Extremadura_employment_and_widowhood_deductions`: el Planner debe decidir si se cualifica en toda la
capa autonómica antes de que otro ticket lo confunda con la base de una escala.

## 8. Decisiones y notas por módulo (Oleada 2)

Incorporadas desde `docs/glossary_proposals/W2-*.md` en la consolidación P4 de la Oleada 2. Cada
apartado conserva lo que un agente necesita saber y no cabe en un nombre: decisiones de modelado,
prelaciones entre `label`/`exception`, colisiones posibles y términos del BOE que no se modelan, con
su motivo y el ADR que lo sostiene (`docs/ADR/003-convenciones-de-modelado.md` §2.3, §3 y §4). La
columna de oficio de cada identificador (entrada, salida o `internal`) y las etiquetas de regla están
en el módulo y en `docs/SYMBOLS_INDEX.md`; aquí solo se repiten las que encierran una decisión.

`docs/glossary_proposals/W2-AN-05.md` no está incorporada: ver la colisión de `base_amount` en §7.2.

### Andalucia_housing_deductions (W2-AN-03) — `src/ccaa/2026/andalucia/andalucia_housing_deductions.catala_en.md`

Ley 5/2021 (Andalucía), arts. 9 y 10: deducción por inversión en vivienda habitual (protegida y de
menores de 35 años) y por el alquiler de la vivienda habitual. Dos `scope`:
`AndaluciaPrimaryResidenceInvestmentDeduction` y `AndaluciaPrimaryResidenceRentDeduction`.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Cantidades satisfechas en el período por la adquisición o rehabilitación de la vivienda habitual | `housing_investment_amounts` | CCAA_ANDALUCIA 9.1 y 9.3 |
| Vivienda con la calificación de protegida conforme a la normativa andaluza | `protected_housing` | CCAA_ANDALUCIA 9.1.a) |
| Condición de «menor de 35 años» del adquirente | `age_requirement_met` | CCAA_ANDALUCIA 9.1.b) |
| Base máxima de la deducción por inversión en vivienda habitual | `maximum_deduction_base` | CCAA_ANDALUCIA 9.3; ver §7.1 |
| Deducción autonómica por inversión en vivienda habitual protegida y por personas jóvenes | `primary_residence_investment_deduction` | CCAA_ANDALUCIA 9 |
| Cantidades satisfechas en el período por el alquiler de la vivienda habitual | `rent_deduction_base` | CCAA_ANDALUCIA 10.1 y 10.2 |
| Condición de víctima de violencia doméstica | `victim_of_domestic_violence` | CCAA_ANDALUCIA 10.1 y 6 |
| Condición de víctima del terrorismo o persona afectada | `victim_of_terrorism_or_affected_person` | CCAA_ANDALUCIA 10.1 y 7 |
| NIF del arrendador identificado en la autoliquidación | `landlord_tax_identification_number_provided` | CCAA_ANDALUCIA 10.1.b) |
| Grado de discapacidad del contribuyente | `taxpayer_disability_level` | CCAA_ANDALUCIA 10.2; art. 60.3 LIRPF |
| Concurrencia de alguna situación subjetiva del art. 10 | `subjective_requirement_met` | CCAA_ANDALUCIA 10.1, 10.2 y 10.3 |
| Límite máximo de la deducción por alquiler | `maximum_deduction` | CCAA_ANDALUCIA 10.1 y 10.2; ver §7.1 |
| Deducción autonómica por las cantidades invertidas en el alquiler de vivienda habitual | `primary_residence_rent_deduction` | CCAA_ANDALUCIA 10 |

Notas:

1. `general_tax_base`, `savings_tax_base`, `filing_mode`, `accrual_date`, `taxpayer_age` y
   `taxpayer_birth_date` son del glosario (§5 y §7) y se consumen con su nombre.
2. `coefficient` no es un término compartido: la spec congelada repite el nombre en los dos `scope`
   y cada uno lo define con su porcentaje (6 % y 15 %). Ver §7.1.
3. `maximum_deduction_base` (cota de la **base**, art. 9.3) y `maximum_deduction` (cota del
   **importe deducible**, art. 10.1 y 10.2) son identificadores distintos a propósito: en el art. 9.3
   el tope se aplica antes del producto y en el art. 10 después.
4. Etiquetas de regla locales: `no_right_to_primary_residence_investment_deduction_art_9`,
   `primary_residence_investment_deduction_art_9`,
   `no_right_to_primary_residence_rent_deduction_art_10` y
   `primary_residence_rent_deduction_art_10`.
5. No se modelan: «vivienda habitual» (art. 2) y «rehabilitación» (art. 9.6), que el art. 2 remite a
   la normativa estatal vigente a 31-12-2012 y llegan como cantidades ya depuradas; los supuestos de
   nulidad, divorcio o separación (art. 9.4) y la adquisición habiendo disfrutado de la deducción por
   vivienda anterior o con reinversión exenta (art. 9.5), hechos del llamador; el tramo autonómico de
   la deducción estatal de vivienda habitual, porque el art. 78 LIRPF está suprimido desde 1-1-2013
   (W2-AN-01); el concepto de persona con discapacidad del art. 60.3 LIRPF, que llega como
   `Fiscal_types.DisabilityLevel`; la acreditación documental de los arts. 6 y 7.2, que entra como
   booleano ya depurado; y el reparto entre declarantes de una misma vivienda (art. 10.4), que hace el
   llamador sobre los pagos (ADR 005 §3).

### Cantabria_vacant_dwelling_deduction (W2-CB-13) — `src/ccaa/2026/cantabria/cantabria_vacant_dwelling_deduction.catala_en.md`

Decreto Legislativo 62/2008 (Cantabria), art. 2.17: deducción por el arrendamiento de viviendas
vacías. `scope` `CantabriaVacantDwellingRentalDeduction` y estructura `CantabriaVacantDwellingLease`.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Porcentaje de participación del contribuyente en la propiedad del inmueble arrendado, en plena propiedad o en usufructo, acotado en [0, 1] | `ownership_share` | Art. 2.17.3 |
| Inmueble vacío arrendado que devenga la deducción: el llamador solo entrega los que cumplen la vacancia del apartado 1 y los requisitos del apartado 4 | `qualifying_vacant_dwellings` | Art. 2.17.1 y 2.17.4 |
| Importe de la deducción por inmueble prorrateado por la participación y sumado, arrastrado en `decimal` hasta la conversión única a `money` | `deduction_amount` | Art. 2.17.1 y 2.17.3; ver §7.1 |
| Deducción por el arrendamiento de viviendas vacías | `vacant_dwelling_rental_deduction` | Art. 2.17 |

Notas:

1. `ownership_share` es el mismo dato que usan las demás deducciones de vivienda arrendada de la
   Oleada 2 con otro nombre en la spec (`property_ownership_share` en Madrid): conviene una sola fila,
   la de §7, y no una por comunidad.
2. `CantabriaVacantDwellingLease` lleva el prefijo de la comunidad a propósito: describe inmuebles
   vacíos con menos campos que las estructuras equivalentes de Galicia y Madrid (aquí solo la fracción
   de propiedad; allí también el número de viviendas y el precio de la renta), así que no se fusionan.

### CastileAndLeon_tax_liability (W2-CL-15) — `src/ccaa/2026/castilla_y_leon/castileandleon_tax_liability.catala_en.md`

Cierre de la comunidad de Castilla y León: cuota líquida autonómica y modulación del mínimo personal y
familiar del Decreto Legislativo 1/2013. `scope` `CastileAndLeonTaxLiability`.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias de la Ley 22/2009 | `regional_deductions` | LIRPF 77.1.b) |
| Ajuste del mínimo personal y familiar por los importes aprobados por la Comunidad Autónoma | `regional_allowance_adjustment` | LIRPF 56.3; §7 |
| El 50 por ciento del importe total de las deducciones de los apartados 2, 3, 4 y 5 del art. 68 | `regional_half_of_article_68_deductions` | LIRPF 77.1.a) |
| Suma de los importes de las deducciones autonómicas que el contribuyente aplica | `regional_deductions_total` | LIRPF 77.1.b) |
| Cuota íntegra autonómica menos las dos minoraciones del art. 77.1, antes del suelo del apartado 2 | `regional_net_tax_liability_before_floor` | LIRPF 77.1 y 77.2 |

Ampliaciones aplicadas en §5: `article_68_2_to_68_5_deductions` añade el art. 77.1.a) como segundo
destino; `regional_general_gross_tax`, `regional_savings_gross_tax` y `regional_net_tax_liability`
suman los módulos de cierre y escala autonómicos; `regional_net_tax_liability` deja de estar en «—»
(cuota líquida autonómica, art. 77); `state_personal_and_family_allowance` añade el módulo, porque el
art. 56.3 lo compara con el mínimo autonómico y no lo modula.

Notas: no se modelan los «límites y requisitos de situación patrimonial» de los arts. 69 y 70 a los que
remite el art. 77.1.a) —operan sobre la base de cada deducción y los aplica el *scope* que la calcula—,
ni las deducciones concretas del capítulo I del título I (arts. 3 a 9 y las del art. 2.1), que suman
otros tickets (W2-CL-03 a W2-CL-14), ni las cuantías del mínimo autonómico del art. 1 bis, que llegan
ya sumadas de `CastileAndLeonPersonalAndFamilyAllowance` (W2-CL-02), ni las escalas del art. 1 y de
los arts. 74 y 76 LIRPF, que aplica `CastileAndLeon_scale`.

### CastileLaMancha_birth_and_family_deductions (W2-CM-02) — `src/ccaa/2026/castilla_la_mancha/castilelamancha_birth_and_family_deductions.catala_en.md`

Decreto Legislativo 1/2013 (Castilla-La Mancha), arts. 1, 2 y 2 bis: deducciones por nacimiento o
adopción, por familia numerosa y por familia monoparental. Tres `scope`:
`CastileLaManchaBirthOrAdoptionDeduction`, `CastileLaManchaLargeFamilyDeduction` y
`CastileLaManchaSingleParentFamilyDeduction`.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Hijos de cada parto o adopción del período impositivo (un elemento por parto, ya depurado por el derecho al mínimo por descendientes) | `children_per_birth` | CCAA_CASTILLA_LA_MANCHA 1, con arts. 58 y 61 LIRPF |
| Deducción por nacimiento o adopción de hijos | `birth_or_adoption_deduction` | CCAA_CASTILLA_LA_MANCHA 1; §7 |
| Cuantía del art. 1 por el conjunto de los partos o adopciones, antes del prorrateo | `amount_per_birth` | CCAA_CASTILLA_LA_MANCHA 1.a) a c) |
| Deducción del art. 1 ya sujeta al límite del art. 13.2, antes del prorrateo | `birth_deduction_before_sharing` | CCAA_CASTILLA_LA_MANCHA 1 y 13.2 |
| Título de familia numerosa reconocido a la fecha de devengo (Ley 40/2003) | `large_family_title` | CCAA_CASTILLA_LA_MANCHA 2.1; §7 |
| Categoría especial de familia numerosa (frente a la general) | `large_family_special_category` | CCAA_CASTILLA_LA_MANCHA 2.1.b); §7 |
| Cónyuge o descendiente con grado de discapacidad igual o superior al 65 por 100 que genera el mínimo por discapacidad | `family_member_with_disability_at_least_65` | CCAA_CASTILLA_LA_MANCHA 2.2, con arts. 60 y 61 LIRPF |
| Cuantía del art. 2 según la categoría y el grado de discapacidad | `large_family_amount` | CCAA_CASTILLA_LA_MANCHA 2.1 y 2.2 |
| Deducción por familia numerosa | `large_family_deduction` | CCAA_CASTILLA_LA_MANCHA 2; §7 |
| Condición de familia monoparental a la fecha de devengo en el sentido del art. 2 bis.2 y sin la exclusión del art. 2 bis.3 | `single_parent_family` | CCAA_CASTILLA_LA_MANCHA 2 bis.1 a 3; §7 |
| Cuantía de la deducción por familia monoparental | `single_parent_amount` | CCAA_CASTILLA_LA_MANCHA 2 bis.1 |
| Deducción por familia monoparental | `single_parent_family_deduction` | CCAA_CASTILLA_LA_MANCHA 2 bis.1; §7 |
| Proporción del prorrateo del mínimo por descendientes aplicable a la deducción | `proration_share` | CCAA_CASTILLA_LA_MANCHA 13.4, párrafo segundo, con art. 61.1.ª LIRPF; §7 |

Etiquetas de regla locales: `birth_deduction_over_income_limit_art_13_2`,
`birth_deduction_within_income_limit_art_13_2`, `general_category_amount_art_2_1_a`,
`special_category_amount_art_2_1_b`, `disability_general_category_amount_art_2_2`,
`disability_special_category_amount_art_2_2`,
`large_family_deduction_over_income_limit_or_without_title_art_13_2`, `large_family_deduction_art_2`,
`single_parent_family_deduction_not_applicable_art_2_bis_2` y
`single_parent_family_deduction_art_2_bis_1`.

No se modelan: los requisitos del mínimo por descendientes y por discapacidad (arts. 58, 60 y 61
LIRPF), que entrega depurados la Oleada 1 y el llamador (AGENTS.md §1.3 y ADR 003 §4.4); la categoría
general o especial de familia numerosa (arts. 2 y 3 de la Ley 40/2003), que es un título acreditado y
cuya ley no está en `sources/`; el grado de discapacidad y su reconocimiento, que entra como booleano
ya resuelto contra el 65 por 100 (ADR 003 §4.2); el cómputo de la proporción del prorrateo (art. 61.1.ª
LIRPF), que llega resuelto en `proration_share`; las medidas de apoyo para el ejercicio de la capacidad
jurídica y los hijos que viven independientes (art. 2 bis.2), condiciones que acredita el llamador; la
sentencia firme por homicidio doloso (art. 2 bis.3), que el llamador entrega como
`single_parent_family = false`; y las incompatibilidades del art. 13.3 con los arts. 9 ter y 9 quater,
que se resuelven en el llamador (las de los arts. 1, 2 y 2 bis entre sí no existen en el texto).

### Catalonia_minimum (W2-CT-02) — `src/ccaa/2026/cataluna/catalonia_minimum.catala_en.md`

Mínimo personal y familiar del gravamen autonómico catalán (art. 611-2): Cataluña solo aprueba la
cuantía general del contribuyente, de modo que los demás mínimos llegan depurados de la Oleada 1.
`scope` `CataloniaTaxpayerAllowance` y `CataloniaPersonalAndFamilyAllowance`.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Mínimo del contribuyente con la cuantía general autonómica | `regional_taxpayer_personal_allowance` | CCAA_CATALUNA 611-2 y arts. 56.3 y 57.2 LIRPF; §7 |
| Cuantía general del mínimo del contribuyente que aprueba la Comunidad | `regional_general_taxpayer_allowance` | CCAA_CATALUNA 611-2 |
| Aumento del mínimo por edad a la fecha de devengo | `taxpayer_age_increase` | Arts. 57.2 y 61.3.ª LIRPF (ADR 002 y ADR 004 §4) |
| Mínimo personal y familiar autonómico (suma de los cuatro mínimos) | `regional_personal_and_family_allowance` | Arts. 56.3 y 57 a 60 LIRPF; §7 |
| Mínimos estatales de descendientes, ascendientes y discapacidad, ya depurados y prorrateados | `state_descendants_allowance`, `state_ascendants_allowance`, `state_disability_allowance` | Arts. 56.3, 58, 59 y 60 LIRPF; §7 |

Notas:

1. El prefijo `state_` distingue el importe estatal que entrega el llamador del autonómico que calcula
   el módulo con la única cuantía que Cataluña aprueba: son las salidas `descendants_allowance`,
   `ascendants_allowance` y `disability_allowance` de `Minimo_personal` (W1-11) renombradas por el
   `consumes` del backlog de Cataluña.
2. Etiquetas de regla locales: `no_age_increase_art_57_2`, `over_65_increase_art_57_2` y
   `over_75_additional_increase_art_57_2`.
3. No se modelan los requisitos de derecho a los mínimos (arts. 58 a 61.2.ª a 61.5.ª LIRPF), que ya
   aplica `Minimo_personal`; la sustitución de la cuantía del descendiente o ascendiente fallecido
   (art. 61.4.ª), que Cataluña no aprueba con cuantía propia (ADR 004 §4); el prorrateo del art. 61.1.ª,
   que no alcanza al mínimo del contribuyente; y el ajuste del mínimo autonómico sobre el estatal
   (arts. 56.2 y 56.3), que es la salida `regional_allowance_adjustment` del cierre W2-CT-13.

### Catalonia_birth_and_foster_deductions (W2-CT-03) — `src/ccaa/2026/cataluna/catalonia_birth_and_foster_deductions.catala_en.md`

Deducción catalana del art. 612-1 por nacimiento o adopción de un hijo y por acogimiento familiar.
`filing_mode` es del glosario (arts. 83.1 y 83.2 LIRPF) y el tipo es `Fiscal_types.FilingMode`.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Progenitor o progenitora de una familia monoparental | `single_parent_family` | CCAA_CATALUNA 612-1.1.c); §7 |
| Hijos e hijas nacidos o adoptados en el período impositivo | `children_born_or_adopted_in_period` | CCAA_CATALUNA 612-1.1 y 612-1.2 |
| Menores en acogimiento familiar no adoptados en el período impositivo | `fostered_minors_not_adopted_in_period` | CCAA_CATALUNA 612-1.2 y 612-1.3 |
| Cuantía en la declaración conjunta de los progenitores (300 euros) | `joint_declaration_amount` | CCAA_CATALUNA 612-1.1.a) |
| Cuantía de cada progenitor en la declaración individual (150 euros) | `individual_declaration_amount` | CCAA_CATALUNA 612-1.1.b) |
| Cuantía en la declaración del progenitor de una familia monoparental (300 euros) | `single_parent_family_amount` | CCAA_CATALUNA 612-1.1.c) |
| Cuantía del apartado 1 aplicable a cada hijo o menor acogido | `amount_per_child` | CCAA_CATALUNA 612-1.1 y 612-1.2 |
| Número de hijos e hijas que generan la deducción del apartado 1 | `children_generating_deduction` | CCAA_CATALUNA 612-1.1 |
| Deducción por nacimiento o adopción de un hijo o de una hija | `birth_or_adoption_deduction` | CCAA_CATALUNA 612-1.1; §7 |
| Deducción por acogimiento familiar de personas menores de edad | `foster_care_deduction` | CCAA_CATALUNA 612-1.2; §7 |

Etiquetas de regla locales: `joint_declaration_art_612_1_1_a`, `individual_declaration_art_612_1_1_b`
y `single_parent_family_art_612_1_1_c`.

No se modelan: la incompatibilidad entre la deducción por adopción y la de acogimiento (art. 612-1.3),
que no deja elección al contribuyente y entra en el contrato de
`fostered_minors_not_adopted_in_period` (ADR 004 §2); el acogimiento acordado conforme a la Ley 14/2010,
que es un requisito de acreditación documental (ADR 003 §4.2 y §4.4); la identidad del progenitor que
declara en la individual, porque la letra b) ya reparte los 300 euros de la conjunta en 150 por
progenitor; y los límites de base imponible o de renta, que el art. 612-1 no fija.

### Catalonia_widowhood_and_celiac_deductions (W2-CT-04) — `src/ccaa/2026/cataluna/catalonia_widowhood_and_celiac_deductions.catala_en.md`

Deducción catalana por viudedad (art. 612-2) y por enfermedad celiaca (art. 612-15). Las dos solo
comparten la cuota íntegra autonómica: no hay incompatibilidad ni límite común.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Ejercicios transcurridos desde el ejercicio en que el contribuyente queda viudo (0 en ese ejercicio) | `years_since_widowhood` | CCAA_CATALUNA 612-2.1 |
| Descendientes a cargo que computan a efectos del mínimo por descendientes y mantienen los requisitos | `dependent_descendants_computing_for_allowance` | CCAA_CATALUNA 612-2.2 |
| Ejercicio dentro de la ventana de la deducción por viudedad (el de la viudedad y los dos posteriores) | `deduction_applies` | CCAA_CATALUNA 612-2.1 y 612-2.2 |
| Cuantía general de la deducción por viudedad (150 euros) | `general_amount` | CCAA_CATALUNA 612-2.1 |
| Cuantía con descendientes a cargo (300 euros) | `with_dependent_descendants_amount` | CCAA_CATALUNA 612-2.2 |
| Deducción para los contribuyentes que queden viudos | `widowhood_deduction` | CCAA_CATALUNA 612-2.1 y 612-2.2 |
| Artículo 612-15 en vigor (condición de la disposición final 8.2 de la Ley 11/2026) | `celiac_deduction_in_force` | CCAA_CATALUNA 612-15 (nota de vigencia) |
| Personas integrantes de la unidad familiar del art. 612-15.2 con enfermedad celiaca diagnosticada | `celiac_family_members` | CCAA_CATALUNA 612-15.1 y 612-15.2 |
| Contribuyentes con derecho a la deducción por razón de una misma persona | `taxpayers_sharing_deduction` | CCAA_CATALUNA 612-15.3; §7 |
| Importe total de la deducción por celiaquía antes del reparto (250 euros por persona) | `total_amount` | CCAA_CATALUNA 612-15.1; ver §7.1 |
| Parte de la deducción por celiaquía que corresponde a cada contribuyente, arrastrada en `decimal` | `prorated_amount` | CCAA_CATALUNA 612-15.3 |
| Deducción por enfermedad celiaca | `celiac_deduction` | CCAA_CATALUNA 612-15.1 y 612-15.3 |

Etiquetas de regla locales: `outside_widowhood_window_art_612_2_1`, `general_amount_art_612_2_1`,
`dependent_descendants_art_612_2_2`, `celiac_deduction_not_in_force_ley_11_2026_df_8_2` y
`celiac_deduction_art_612_15_1`.

Notas:

1. `total_amount` es un nombre genérico (§7.1): no es `total_amount_obtained` (W1-09). Si el Planner
   prefiere un nombre propio para esta magnitud, el cambio afecta solo a este módulo y a sus tests.
2. No se modelan el mantenimiento de los requisitos de los descendientes (art. 612-2.2), que el
   llamador entrega resuelto en `dependent_descendants_computing_for_allowance`; la unidad familiar a
   los efectos exclusivos de la deducción por celiaquía (art. 612-15.2), que entra contada en
   `celiac_family_members`; el certificado médico del art. 612-15.4, requisito documental; el sistema
   específico de ayudas de la disposición final 8.2 de la Ley 11/2026, que no está en `sources/` y
   entra como el booleano `celiac_deduction_in_force` (ADR 005 §10); y los límites de base imponible o
   de renta, que ninguno de los dos artículos fija.

### Valencia_household_employee_deduction (W2-CV-08) — `src/ccaa/2026/comunitat_valenciana/valencia_household_employee_deduction.catala_en.md`

Ley 13/1997 (Comunitat Valenciana), art. 4.Uno.i): deducción por contratar personal del Sistema
Especial de Empleados del Hogar.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Cuotas satisfechas por las cotizaciones del personal del Sistema Especial de Empleados del Hogar | `household_employee_contributions` | CCAA COMUNITAT VALENCIANA 4.Uno.i), párrafo primero; §7 |
| Personas de edad menor de cinco años a cargo que generan el mínimo por descendientes | `dependent_minors_under_five` | CCAA COMUNITAT VALENCIANA 4.Uno.i).a), primer guion |
| Personas ascendientes a cargo que generan el mínimo por ascendientes | `dependent_ascendants` | CCAA COMUNITAT VALENCIANA 4.Uno.i).a), segundo guion |
| Condición de familia monoparental reconocida por el Decreto 19/2018 | `single_parent_family` | CCAA COMUNITAT VALENCIANA 4.Uno.i), párrafo tercero; §7 |
| Contribuyente que desarrolla actividades por cuenta propia o ajena con rendimientos del trabajo o de actividades económicas | `taxpayer_works_for_third_parties` | CCAA COMUNITAT VALENCIANA 4.Uno.i).b) |
| Cumplimiento del límite de base liquidable general más ahorro del apartado cuatro | `general_income_limit_met` | CCAA COMUNITAT VALENCIANA 4.Cuatro, párrafo primero (remitido por 4.Uno.i), párrafo sexto) |
| Porcentaje del art. 4.Cinco que minora el importe o límite de la deducción | `deduction_amount_coefficient` | CCAA COMUNITAT VALENCIANA 4.Cinco.1 |
| Número de contribuyentes con derecho a la deducción entre los que se reparte | `taxpayers_sharing_deduction` | CCAA COMUNITAT VALENCIANA 4.Uno.i), párrafo quinto; §7 |
| Tramo de límite que corresponde a los descendientes (0, 660 o 1.100 euros) | `descendants_limit` | CCAA COMUNITAT VALENCIANA 4.Uno.i), párrafo tercero |
| Tramo de límite que corresponde a los ascendientes (0, 330 o 550 euros) | `ascendants_limit` | CCAA COMUNITAT VALENCIANA 4.Uno.i), párrafo cuarto |
| Límite de la deducción (suma de tramos, por el coeficiente y prorrateado) | `deduction_limit` | CCAA COMUNITAT VALENCIANA 4.Uno.i), párrafos tercero a quinto |
| Deducción autonómica por contratar personal del Sistema Especial de Empleados del Hogar | `household_employee_deduction` | CCAA COMUNITAT VALENCIANA 4.Uno.i) |

Etiquetas de regla en el módulo: `requirements_of_article_4_uno_i_not_met` y
`deduction_limited_by_contributions_art_4_uno_i` (la primera como `label` y `exception` de la segunda).
La propuesta de la tanda la citaba como `activity_requirement_art_4_uno_i_b`: ese nombre no existe en
la `catala-metadata` congelada y aquí se recoge el que el módulo declara.

### Extremadura_care_deductions (W2-EX-04) — `src/ccaa/2026/extremadura/extremadura_care_deductions.catala_en.md`

Deducción extremeña por cuidado de familiares con discapacidad (art. 5) y por cuidado de hijos menores
de hasta 14 años (art. 6). Estructura `ExtremaduraDisabledRelative`.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Ascendiente o descendiente con discapacidad con sus requisitos acreditados; el grado del 65 % o la incapacitación judicial o curatela abren la vía del art. 5.1 | `ExtremaduraDisabledRelative` (`disabled_relatives`) | Art. 5.1 |
| Renta general y del ahorro del familiar con discapacidad, incluidas las exentas, comparada con el doble del IPREM | `relative_income` | Art. 5.1.c) |
| Doble del indicador público de renta de efectos múltiples del ejercicio; el IPREM no está en `sources/` y entra como dato del llamador | `double_iprem` | Art. 5.1.c) |
| Contribuyentes con derecho a la deducción respecto de una misma persona con discapacidad, entre los que el importe se prorratea por partes iguales | `taxpayers_sharing_deduction` | Art. 5.1.a); §7 |
| Ayuda a la dependencia reconocida por los servicios sociales y no percibida efectivamente a 31 de diciembre | `dependency_assistance_pending_payment` | Art. 5.2 |
| Deducción por cuidado de familiares con discapacidad | `disabled_relative_care_deduction` | Arts. 5.1 y 5.2 |
| Cantidades satisfechas por el contribuyente por el cuidado de hijos menores de hasta 14 años | `child_care_expenses` | Art. 6.1 |
| Suma de las cantidades satisfechas por toda la unidad de convivencia por el mismo cuidado; prorratea el tope de 400 euros | `family_unit_child_care_expenses` | Art. 6.1 y Manual práctico de Renta 2025 |
| Deducción por cuidado de hijos menores de hasta 14 años | `child_care_deduction` | Art. 6.1 |
| Supresión del límite de bases imponibles en municipios y entidades locales menores de 3.000 habitantes | `article_12_bis_applies` | Art. 12 bis |

Notas:

1. `requirements_met` se reutiliza con su nombre de §5: aquí recoge las letras a) a e) del art. 6.1 y no
   se propone de nuevo.
2. `cohabitation_at_least_half_period` es específico del art. 5.1.a): el nombre no describe solo la
   mitad del período, sino la convivencia ininterrumpida con el familiar con discapacidad y la
   acreditación de la letra d). Si el Planner prefiere el nombre compartido
   (`cohabited_at_least_half_period`, que usa `Valencia_disabled_and_ascendants_deductions`), es un
   cambio de la `catala-metadata` congelada.

### Galicia_birth_deduction (W2-GA-03) — `src/ccaa/2026/galicia/galicia_birth_deduction.catala_en.md`

Decreto Legislativo 1/2011 (Galicia), art. 5.Dos: deducción por nacimiento o adopción de hijos, con la
cuantía escalonada por la base imponible total menos los mínimos, el incremento del 20 % de los
residentes en municipios pequeños o fusionados, la duplicación por discapacidad del hijo y el reparto
entre los progenitores.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Período respecto del nacimiento o adopción (0 el del hecho, 1 y 2 los dos siguientes) | `periods_since_birth_or_adoption` | CCAA_GALICIA 5.Dos.2 |
| Parto múltiple | `multiple_birth` | CCAA_GALICIA 5.Dos.1.a) |
| Posición del hijo entre los que generan el derecho (segundo hijo, tercero y siguientes) | `child_position_among_qualifying_children` | CCAA_GALICIA 5.Dos.1.b) y 2.b) |
| Base imponible total menos los mínimos personal y familiar a efectos del IRPF | `tax_base_minus_personal_and_family_allowance` | CCAA_GALICIA 5.Dos.1; arts. 50 y 56.3 LIRPF |
| Municipio resultante de procedimientos de fusión o incorporación | `municipality_from_merger_or_incorporation` | CCAA_GALICIA 5.Dos.1, último párrafo |
| Número de declaraciones entre las que se reparte la deducción | `taxpayers_sharing_deduction` | CCAA_GALICIA 5.Dos.3; §7 |
| Grado de discapacidad del nacido o adoptado | `child_disability_level` | CCAA_GALICIA 5.Dos.4; art. 60.3 LIRPF |
| Cuantía base de la deducción antes del incremento, la duplicación y el reparto | `base_deduction_amount` | CCAA_GALICIA 5.Dos.1 y 2 |
| Coeficiente del incremento del 20 % y de la duplicación, en `decimal` | `increment_coefficient` | CCAA_GALICIA 5.Dos.1, último párrafo y 5.Dos.4 |
| Fracción del reparto entre declarantes, en `decimal` | `sharing_share` | CCAA_GALICIA 5.Dos.3; §7 |
| Deducción por nacimiento o adopción de hijos (el `scope` se invoca una vez por hijo) | `birth_or_adoption_deduction` | CCAA_GALICIA 5.Dos.1 y 2; §7 |

Etiquetas de regla locales: `amount_art_5_dos_uno_a`, `multiple_birth_amount_art_5_dos_uno_a`,
`amount_art_5_dos_uno_b`, `second_child_amount_art_5_dos_uno_b`,
`third_or_later_child_amount_art_5_dos_uno_b` e `income_limit_art_5_dos_dos`.

Notas: `municipality_population` es de §7. `base_deduction_amount` no es la `base_amount` de §2 ni la
`base_amount` que la propuesta de W2-AN-05 quería documentar (§7.2): es la cuantía de partida antes de
los ajustes, y el nombre ya la distingue. Las decisiones de frontera de los dos tramos (22.000,01 y
22.000; techo de 31.000 solo en los períodos 1 y 2; parto múltiple solo en el apartado 1) están en el
módulo y en ADR 003 §1.1 y §1.2.

### Galicia_family_deductions (W2-GA-04) — `src/ccaa/2026/galicia/galicia_family_deductions.catala_en.md`

Decreto Legislativo 1/2011 (Galicia), arts. 5.Tres y 5.Cuatro: deducción por dos descendientes y por
familia numerosa, y deducción por acogimiento.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Descendientes que generan a su favor el derecho al mínimo por descendientes | `descendants_generating_allowance` | Art. 5.Tres.1 y art. 58 LIRPF |
| Título de familia numerosa | `large_family_title` | Art. 5.Tres.2 y art. 3.Cuatro; §7 |
| Título de familia numerosa de categoría especial | `large_family_special_category` | Art. 5.Tres.2.a); §7 |
| Hijos e hijas de la unidad familiar a efectos de la letra b) del número 2 | `qualifying_children_count` | Art. 5.Tres.2.a) y b) |
| Grado de discapacidad igual o superior al 65 % del contribuyente o de alguno de los descendientes con derecho | `taxpayer_or_descendant_disability_at_least_65` | Art. 5.Tres.1 y 5.Tres.2, párrafos segundos |
| Más de un contribuyente con derecho a la deducción respecto de los mismos descendientes o menores | `taxpayers_sharing_deduction` | Arts. 5.Tres.3 y 5.Cuatro, párrafo tercero; §7 |
| Prorrateo por partes iguales de la deducción | `sharing_share` | Arts. 5.Tres.3 y 5.Cuatro, párrafo tercero; §7 |
| Duplicación de la deducción por grado de discapacidad del 65 % | `disability_coefficient` | Arts. 5.Tres.1 y 5.Tres.2, párrafos segundos |
| Deducción para familias con hijos e hijas por dos descendientes | `two_descendants_family_deduction` | Art. 5.Tres.1 |
| Deducción para familias con hijos e hijas por familia numerosa | `large_family_deduction` | Art. 5.Tres.2; §7 |
| Menor en régimen de acogimiento familiar simple, permanente, provisional o preadoptivo, administrativo o judicial | `fostered_minors_count` | Art. 5.Cuatro, párrafo primero |
| Menor acogido en régimen preadoptivo adoptado durante el período impositivo | `preadoptive_fostered_minors_adopted_in_period` | Art. 5.Cuatro, párrafo segundo |
| Deducción por acogimiento | `foster_care_deduction` | Art. 5.Cuatro; §7 |

Notas:

1. La propuesta citaba el input de adopción como `adoption_of_fostered_minor_in_period`; el nombre que
   declara la `catala-metadata` congelada es `preadoptive_fostered_minors_adopted_in_period` y aquí se
   recoge ese.
2. `large_family_title`, `large_family_special_category`, `qualifying_children_count`,
   `taxpayers_sharing_deduction`, `sharing_share` y `fostered_minors_count` son términos compartidos con
   la capa de Madrid y deben conservar el mismo significado (§7). Los que llevan el nombre de la
   comunidad o del artículo (`two_descendants_family_deduction`, `large_family_deduction`,
   `foster_care_deduction`) son salidas del `scope` gallego y no se reutilizan fuera de él.
3. `disability_coefficient` **no** es un grado de discapacidad: es el factor 2 del párrafo segundo, ya
   resuelto desde el hecho acreditado. El término del glosario de discapacidad sigue siendo
   `DisabilityLevel` y su umbral `AtLeast65` (§1).

### Galicia_school_materials_deduction (W2-GA-14) — `src/ccaa/2026/galicia/galicia_school_materials_deduction.catala_en.md`

Decreto Legislativo 1/2011 (Galicia), art. 5.Veinticinco: deducción por libros de texto y material
escolar. `scope` `GaliciaSchoolMaterialsDeduction` y estructura `GaliciaSchoolMaterialsExpense`.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Gasto del descendiente que corresponde al contribuyente, ya acotado por los límites de la Orden de 26 de marzo de 2026 y ya prorrateado (art. 5.Veinticinco.3) | `deductible_expense` | Art. 5.Veinticinco.1 y 3 |
| Beca o ayuda pública percibida por el descendiente que cubre libros de texto y material escolar del mismo curso | `public_scholarship_for_same_school_year` | Art. 5.Veinticinco.5 |
| Renta de la unidad familiar del ejercicio fiscal inmediatamente anterior | `family_income` | Art. 5.Veinticinco.4 |
| Número de miembros computables de la unidad familiar, con los que acreditan discapacidad igual o superior al 33 % o pensión de incapacidad permanente computando por dos | `computable_family_members` | Art. 5.Veinticinco.4 |
| Renta per cápita de la unidad familiar (cociente exacto en `decimal`) | `per_capita_family_income` | Art. 5.Veinticinco.4 |
| Porcentaje de deducción del 15 por 100 | `coefficient` | Art. 5.Veinticinco.1; ver §7.1 |
| Límite de la deducción por descendiente matriculado (105 euros) | `maximum_deduction` | Art. 5.Veinticinco.1; ver §7.1 |
| Deducción por la adquisición de libros de texto y material escolar | `school_materials_deduction` | Art. 5.Veinticinco |

Notas:

1. **`descendants` cambia de tipo respecto de `Minimo_personal`.** Aquí es `list of
   GaliciaSchoolMaterialsExpense` —un registro de gasto por descendiente— y en el mínimo por
   descendientes es `list of Descendant`. El glosario recoge las dos lecturas para que no se fusionen:
   el campo del mínimo describe a la persona, el de esta deducción describe su gasto en libros y
   material escolar. El `scope` no consume `Minimo_personal`: el llamador filtra a los descendientes
   del apartado 2.
2. `coefficient` y `maximum_deduction` son los nombres genéricos del solapamiento (§7.1).
   `maximum_deduction` es un tope de la **deducción**, no de la base, y el sufijo `_base` no le
   corresponde; un nombre con la comunidad exigiría recongelar la `catala-metadata` (AGENTS.md §5.1).
3. `deductible_expense` (singular) no es `deductible_expenses` de §5: el primero es el gasto
   prorrateado de un descendiente en esta deducción y el segundo, la magnitud de los módulos de rentas.
4. `GaliciaSchoolMaterialsExpense` lleva el prefijo de la comunidad a propósito: las deducciones por
   estudios de Madrid no tienen por qué coincidir en campos ni en límites.

### BalearicIslands_landlord_and_occupied_home_deductions (W2-IB-05) — `src/ccaa/2026/illes_balears/balearicislands_landlord_and_occupied_home_deductions.catala_en.md`

Illes Balears, arts. 4 quater y 4 sexties: deducciones del arrendador de vivienda permanente y por los
gastos de una vivienda ocupada ilegalmente. Cuatro `scope`; el único identificador que no estaba en el
glosario es `period_days` (§7).

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Deducción por las primas de seguros que cubren el impago de las rentas del arrendamiento | `landlord_insurance_premium_deduction` | CCAA_ILLES_BALEARS 4 quater.1 |
| Deducción por los demás gastos del arrendador de vivienda | `landlord_expenses_deduction` | CCAA_ILLES_BALEARS 4 quater.2 |
| Deducción por la renovación temporal del arrendamiento de vivienda | `lease_renewal_deduction` | CCAA_ILLES_BALEARS 4 quater.3 |
| Deducción por los gastos de una vivienda ocupada ilegalmente o con el lanzamiento suspendido | `illegally_occupied_home_deduction` | CCAA_ILLES_BALEARS 4 sexties.1 |
| Primas de seguros satisfechas por el arrendador | `insurance_premiums_paid` | CCAA_ILLES_BALEARS 4 quater.1 |
| Gastos deducibles del art. 4 quater.2 satisfechos por el arrendador | `expenses_paid` | CCAA_ILLES_BALEARS 4 quater.2 |
| Vivienda arrendada a la Administración autonómica o a su sector público instrumental | `rented_to_public_administration` | CCAA_ILLES_BALEARS 4 quater.2, párrafo final |
| Rendimiento neto del capital inmobiliario de los arrendamientos renovados | `net_rental_income` | CCAA_ILLES_BALEARS 4 quater.3 y art. 23 LIRPF |
| Gastos de la vivienda ocupada, en la parte proporcional al tiempo de la ocupación o de la suspensión del lanzamiento | `deductible_expenses` | CCAA_ILLES_BALEARS 4 sexties.1 y 4 sexties.2; §5 |
| Días del período impositivo, para la parte proporcional del máximo por vivienda | `period_days` | CCAA_ILLES_BALEARS 4 quater.3; art. 12 LIRPF; §7 |

Etiquetas de regla locales (llevan el artículo y el apartado en el nombre):
`no_right_to_landlord_insurance_premium_deduction_art_4_quater_1`,
`landlord_insurance_premium_deduction_art_4_quater_1`,
`no_right_to_landlord_expenses_deduction_art_4_quater_2`,
`landlord_expenses_deduction_art_4_quater_2`, `no_right_to_lease_renewal_deduction_art_4_quater_3`,
`lease_renewal_deduction_art_4_quater_3`,
`no_right_to_illegally_occupied_home_deduction_art_4_sexties_3` e
`illegally_occupied_home_deduction_art_4_sexties_1`.

Notas: `general_tax_base`, `savings_tax_base`, `requirements_met` y `income_limit_met` llegan del
glosario (§5 y §7); el divisor de `period_days` se blinda con `Integer.max of (period_days, 1)` y la
parte proporcional se calcula sobre los 365 días del período impositivo del art. 12 LIRPF.

### BalearicIslands_selfemployment_and_hard_to_fill_deductions (W2-IB-14) — `src/ccaa/2026/illes_balears/balearicislands_selfemployment_and_hard_to_fill_deductions.catala_en.md`

Illes Balears, arts. 7 bis y 7 ter: deducción por autoocupación y por ocupación de puestos de trabajo de
difícil cobertura.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Deducción para el fomento de la autoocupación | `selfemployment_startup_deduction` | CCAA_ILLES_BALEARS 7 bis, párrafo primero |
| Alta por primera vez en el Censo de Empresarios, Profesionales y Retenedores | `first_time_census_registration` | CCAA_ILLES_BALEARS 7 bis, párrafo primero (RD 1065/2007) |
| Actividad desarrollada principalmente en el territorio de las Illes Balears | `activity_mainly_in_the_balearic_islands` | CCAA_ILLES_BALEARS 7 bis, párrafo segundo |
| Permanencia en el censo durante al menos un año desde el alta | `remains_in_census_at_least_one_year` | CCAA_ILLES_BALEARS 7 bis, párrafo segundo |
| Base imponible total dentro del límite de renta | `income_limit_met` | CCAA_ILLES_BALEARS 7 bis, párrafo cuarto y 7 ter.3; §7 |
| Deducción por ocupación de puestos de trabajo de difícil cobertura | `hard_to_fill_post_deduction` | CCAA_ILLES_BALEARS 7 ter |
| Gastos satisfechos en vivienda o en transporte aéreo o marítimo interinsular | `eligible_expenses` | CCAA_ILLES_BALEARS 7 ter.1 y 7 ter.4 |
| Isla de destino efectivo | `destination_island` | CCAA_ILLES_BALEARS 7 ter.5 |
| Enumeración de la isla de destino | `BalearicIslandsDestinationIsland` (`Mallorca`, `Formentera`, `OtherIsland`) | CCAA_ILLES_BALEARS 7 ter.5 |
| Días de destino en la isla y días del período impositivo | `days_at_destination`, `period_days` | CCAA_ILLES_BALEARS 7 ter.5, párrafo segundo; §7 |
| Coeficiente de ajuste del límite máximo por isla de destino (70 %, 130 %, 100 %) | `island_adjustment_coefficient` | CCAA_ILLES_BALEARS 7 ter.5, párrafo primero |
| Límite máximo anual de la deducción, ajustado por isla y prorrateado por días | `annual_cap` | CCAA_ILLES_BALEARS 7 ter.3 y 7 ter.5 |
| Importe de la deducción antes de la conversión única a `money` | `deduction_amount` | CCAA_ILLES_BALEARS 7 ter.1; ver §7.1 |

Notas:

1. `general_tax_base`, `savings_tax_base` y `filing_mode` son de la Oleada 1 (`TaxableBases`, W1-14) y
   se consumen sin variantes.
2. `OtherIsland` no es un término del BOE: es el valor que el llamador entrega cuando el ajuste del
   art. 7 ter.5 no procede —destino en islas distintas de Mallorca y Formentera, y contribuyentes del
   art. 7 ter.1, a quienes el apartado 5 no alcanza— y lleva el coeficiente de la unidad.
3. No se modelan el complemento de difícil o muy difícil cobertura del art. 7 ter.1 y el destino
   efectivo de la Policía Nacional y la Guardia Civil del art. 7 ter.2, hechos que el llamador entrega
   como `eligible_expenses` en `$0` cuando no concurren; la vivienda habitual y la separación de los
   intereses hipotecarios del art. 7 ter.4, que llegan depurados (ADR 003 §4.2); el reparto del gasto
   entre islas del art. 7 ter.5, que hace el llamador invocando el `scope` una vez por isla; y la suma
   de las dos deducciones con la cuota líquida autonómica, que resuelve el ticket de cierre de la
   comunidad.

Etiquetas de regla locales (llevan el artículo y el apartado en el nombre):
`no_right_to_selfemployment_startup_deduction_art_7_bis`,
`selfemployment_startup_deduction_art_7_bis`, `no_right_to_hard_to_fill_post_deduction_art_7_ter` y
`hard_to_fill_post_deduction_art_7_ter`.

### Madrid_regional_gross_tax (W2-M-01) — `src/ccaa/2026/madrid/madrid_regional_gross_tax.catala_en.md`

Escala y cuota íntegra autonómica de Madrid (Decreto Legislativo 1/2010) con la técnica del art. 75
LIRPF. No propone términos nuevos: todos sus identificadores están ya en el glosario o en la
`catala-metadata` congelada (`general_taxable_base`, `minimum_in_general_base`,
`savings_taxable_base`, `minimum_in_savings_base`, `regional_general_scale`,
`general_base_regional_gross_tax`, `savings_base_regional_gross_tax`, `general_average_tax_rate`,
`regional_personal_and_family_allowance`, `regional_general_gross_tax`, `regional_savings_gross_tax` y
`regional_gross_tax`).

Lo que cambia es el alcance de dos filas de §5, ya aplicado aquí: `food_annuities_to_children` y
`children_entitled_to_descendants_allowance` llegan también al art. 75 LIRPF y a la capa autonómica, con
los módulos `Madrid_regional_gross_tax` y `Galicia_scale` (W2-GA-01 reproduce el mismo patrón).

### Madrid_taxpayer_and_ascendants_minimum (W2-M-02) — `src/ccaa/2026/madrid/madrid_taxpayer_and_ascendants_minimum.catala_en.md`

Mínimo del contribuyente y mínimo por ascendientes con las cuantías autonómicas de Madrid (Decreto
Legislativo 1/2010, arts. 2 y 2 ter), con los nombres que Galicia usa para el mismo concepto.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Mínimo del contribuyente con las cuantías autonómicas de Madrid | `regional_taxpayer_personal_allowance` | CCAA_MADRID 2 a) y b); §7 |
| Mínimo por ascendientes con las cuantías autonómicas de Madrid | `regional_ascendants_allowance` | CCAA_MADRID 2 ter a) y b); §7 |
| Edad del contribuyente a la fecha de devengo | `taxpayer_age` | CCAA_MADRID 2 b) y 61.3.ª LIRPF; §5 |
| Edad de cada ascendiente a la fecha de referencia | `ascendant_ages` | CCAA_MADRID 2 ter b), 61.3.ª y 61.4.ª LIRPF |
| Cuantía prorrateada por ascendiente, en `decimal` hasta el redondeo final | `amount_per_ascendant` | CCAA_MADRID 2 ter y 61.1.ª LIRPF |
| Ascendientes con derecho al mínimo, ya depurados por la Oleada 1 | `allowance_generating_ascendants` | Arts. 59.1, 61.2.ª y 61.5.ª LIRPF; §7 |

Etiquetas de regla locales: `general_minimum_art_2_a`, `over_65_increase_art_2_b`,
`over_75_additional_increase_art_2_b`, `ascendant_amount_art_2_ter_a` y
`deceased_ascendant_amount_art_61_4`.

No se modelan la convivencia, las rentas anuales excluidas las exentas y la presentación de declaración
con rentas superiores a 1.800 euros (arts. 59.1, 61.2.ª y 61.5.ª LIRPF), que ya aplica
`Minimo_personal.AllowanceGeneratingAscendants` y llegan como lista depurada; ni el prorrateo por grado
de parentesco más cercano (art. 61.1.ª, segundo párrafo), que exigiría un modelo de parentescos fuera
del alcance del ticket: el prorrateo por persona se aplica con `Ascendant.taxpayers_sharing_minimum`.

### Madrid_disability_minimum (W2-M-04) — `src/ccaa/2026/madrid/madrid_disability_minimum.catala_en.md`

Mínimo por discapacidad con las cuantías autonómicas de Madrid (art. 2 quater), siguiendo el patrón de
`Galicia_minimum`.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Mínimo por discapacidad con las cuantías autonómicas (contribuyente, ascendientes y descendientes) | `regional_disability_allowance` | CCAA_MADRID 2 quater a), b), c) y d); §7 |
| Cuantía del contribuyente por discapacidad antes del aumento por gastos de asistencia | `taxpayer_amount` | CCAA_MADRID 2 quater a) |
| Aumento por gastos de asistencia del contribuyente | `taxpayer_assistance_increase` | CCAA_MADRID 2 quater b) |
| Cuantía prorrateada de cada ascendiente o descendiente con discapacidad, en `decimal` hasta el redondeo final | `relative_amounts` | CCAA_MADRID 2 quater c) y d) y art. 61.1.ª LIRPF |
| Grado de discapacidad acreditado por el contribuyente | `taxpayer_disability_level` | CCAA_MADRID 2 quater a) y b) y art. 60.3 LIRPF |
| Ayuda de terceras personas o movilidad reducida del contribuyente | `taxpayer_requires_assistance_or_reduced_mobility` | CCAA_MADRID 2 quater b) y art. 60.1 LIRPF |
| Ascendientes y descendientes con derecho al mínimo, ya depurados por la Oleada 1 | `allowance_generating_ascendants`, `allowance_generating_descendants` | Arts. 59.1 y 58.1, 61.2.ª y 61.5.ª LIRPF; §7 |

Etiquetas de regla locales: `taxpayer_amount_art_2_quater_a`, `taxpayer_amount_art_2_quater_a_severe`,
`taxpayer_assistance_increase_art_2_quater_b` y `taxpayer_assistance_increase_art_2_quater_b_severe`.

Notas:

1. `docs/GLOSSARY.md` ya registra `disability_allowance` como «Mínimo por discapacidad» del art. 60
   (§5): esta fila añade la variante autonómica de la cuantía con la misma forma que las demás salidas
   territoriales. `DisabilityLevel`, `requires_assistance_or_reduced_mobility` y
   `taxpayers_sharing_minimum` son de `Fiscal_types` y de `Minimo_personal`.
2. No se modelan los requisitos de derecho al mínimo de los arts. 58.1, 59.1, 61.2.ª y 61.5.ª LIRPF, que
   llegan como listas depuradas; la cuantía del art. 61.4.ª para el descendiente o ascendiente
   fallecido, que sustituye la cuantía de los arts. 58 y 59 y no la del art. 60.2 (W2-M-02 y W2-M-03,
   ADR 004 §4); el prorrateo por grado de parentesco más cercano (art. 61.1.ª, segundo párrafo); ni
   «persona con discapacidad» del art. 60.3 LIRPF, que es `Fiscal_types.DisabilityLevel` distinto de
   `None`.

### Madrid_birth_and_adoption_deductions (W2-M-05) — `src/ccaa/2026/madrid/madrid_birth_and_adoption_deductions.catala_en.md`

Madrid, arts. 4 y 5: deducción por nacimiento o adopción de hijos y por adopción internacional.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Número de hijos nacidos o adoptados en el período impositivo | `children_count` | CCAA_MADRID 4.1 |
| Parto o adopción múltiple | `multiple_birth_or_adoption` | CCAA_MADRID 4.2 |
| Primer período impositivo en que se aplica la deducción | `first_period` | CCAA_MADRID 4.1 y 4.2 |
| Convivencia de los hijos con ambos progenitores | `lives_with_both_parents` | CCAA_MADRID 4.3 |
| Número de hijos adoptados internacionalmente en el período impositivo | `adopted_children_count` | CCAA_MADRID 5.1 |
| Convivencia del niño adoptado con ambos padres adoptivos | `lives_with_both_adoptive_parents` | CCAA_MADRID 5.3 |
| Contribuyentes con derecho a la deducción (prorrateo por partes iguales) | `taxpayers_sharing_deduction` | CCAA_MADRID 4.3 y 5.3 y art. 61.1.ª LIRPF; §7 |
| Base imponible del contribuyente y suma de bases de la unidad familiar dentro del límite del art. 4 | `article_4_income_limit_met`, `family_unit_income_limit_met` | CCAA_MADRID 18.1, párrafos segundo y tercero; §7 |
| Coeficiente que multiplica la cuantía legal (hijos, incremento y prorrateo, en `decimal`) | `amount_coefficient` | CCAA_MADRID 4.1 a 4.3 y 5.1 y 5.3 (ADR 003 §3.c.1) |
| Deducción por nacimiento o adopción de hijos | `birth_or_adoption_deduction` | CCAA_MADRID 4; §7 |
| Deducción por adopción internacional de niños | `international_adoption_deduction` | CCAA_MADRID 5 |

Notas:

1. **`taxpayers_sharing_deduction` frente a `taxpayers_sharing_minimum`.** Es el mismo concepto
   —contribuyentes con derecho al prorrateo «por partes iguales» del art. 61.1.ª LIRPF— con el sufijo
   del objeto prorrateado: `Minimo_personal` lo llama `taxpayers_sharing_minimum` y las deducciones de
   Madrid, `taxpayers_sharing_deduction` (§7). El módulo no puede renombrarlo porque el nombre viene de
   la spec congelada; la unificación, si procede, es del Planner (AGENTS.md §5.1).
2. Etiquetas de regla locales: `amount_coefficient_art_4_1`,
   `multiple_birth_or_adoption_increase_art_4_2`, `birth_or_adoption_deduction_art_4_1`,
   `article_4_income_limit_art_18_1`, `family_unit_income_limit_art_18_1`,
   `amount_coefficient_art_5_1` y `both_adoptive_parents_increase_art_5_3`.
3. No se modelan el carácter internacional de la adopción (art. 5.1, párrafo segundo), que entra resuelto
   en `adopted_children_count` (ADR 003 §4.2); la serie de tres ejercicios del art. 4.1, que encadena el
   llamador marcando `first_period`; la compatibilidad con el art. 4 (art. 5.2), que no es una regla de
   exclusión; ni los límites del art. 18.1, que publica `Madrid_deduction_limits` (W2-M-17).

### Madrid_foster_care_deductions (W2-M-06) — `src/ccaa/2026/madrid/madrid_foster_care_deductions.catala_en.md`

Madrid, arts. 6 y 7: deducción por acogimiento familiar de menores y por acogimiento no remunerado de
mayores de 65 años y/o con discapacidad. Estructuras `MadridFosteredMinor` y `MadridFosteredPerson`.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Menor en régimen de acogimiento familiar | `MadridFosteredMinor` | CCAA_MADRID 6.1 |
| Persona acogida en régimen de acogimiento no remunerado | `MadridFosteredPerson` | CCAA_MADRID 7.1 |
| Días de convivencia con el menor o la persona acogida en el período impositivo | `foster_care_days` | CCAA_MADRID 6.1, 6.2 y 7.1 |
| Menor adoptado por el contribuyente durante el período impositivo | `adopted_during_period` | CCAA_MADRID 6.2 y 6.3 |
| Edad cumplida de la persona acogida a la fecha de devengo | `age` | CCAA_MADRID 7.1 y 7.2, art. 61.3.ª LIRPF |
| Grado de discapacidad acreditado por la persona acogida | `disability_level` | CCAA_MADRID 7.1 y art. 60.3 LIRPF; §5 |
| Ayudas o subvenciones de la Comunidad de Madrid obtenidas por el acogimiento | `received_regional_grants` | CCAA_MADRID 7.1 |
| Grado de parentesco de consanguinidad o afinidad del acogido (0 = sin vínculo) | `relationship_degree` | CCAA_MADRID 7.2 |
| Contribuyentes con derecho a la deducción (prorrateo por partes iguales) | `taxpayers_sharing_deduction` | CCAA_MADRID 6.4 y 7.3 y art. 61.1.ª LIRPF; §7 |
| Menores en acogimiento familiar que entrega el llamador, ordenados por el número de orden del art. 6.1 | `fostered_minors` | CCAA_MADRID 6.1 y 6.2 |
| Personas en acogimiento no remunerado que entrega el llamador | `fostered_persons` | CCAA_MADRID 7.1 |
| Menores y personas acogidas con derecho a la deducción | `qualifying_minors`, `qualifying_persons` | CCAA_MADRID 6.1, 6.2, 7.1 y 7.2 |
| Cuantía por menor y por persona acogida, en `decimal` | `amount_per_minor`, `amount_per_person` | CCAA_MADRID 6.1 a 6.4 y 7.1 y 7.3 |
| Deducción por acogimiento familiar de menores | `family_foster_care_deduction` | CCAA_MADRID 6 |
| Deducción por acogimiento no remunerado de mayores de 65 años y/o con discapacidad | `unpaid_elderly_foster_care_deduction` | CCAA_MADRID 7 |
| Base imponible del contribuyente dentro del límite de los arts. 6, 7 y 8 | `articles_6_7_8_income_limit_met` | CCAA_MADRID 18.1, párrafo primero; §7 |

Notas:

1. **`disability_level`** se reutiliza con el nombre de §5: la fila admite como sujeto a la persona
   acogida, igual que `Minimo_personal` la usa para descendientes y ascendientes. `age` no es
   `taxpayer_age`: es la edad de la persona acogida, y la fixa la `catala-metadata` congelada.
2. **`relationship_degree`** necesita una convención que la spec congelada no fija: el módulo interpreta
   `0`, y cualquier grado mayor que 4, como «sin vínculo de consanguinidad o afinidad» a efectos del
   art. 7.2. Cualquier otra convención del llamador tiene que respetar que solo los grados 1 a 4 activan
   la exclusión.
3. `taxpayers_sharing_deduction` mantiene el mismo criterio que W2-M-05 y W2-M-08 (ver §7).
4. Etiquetas de regla locales: `qualifying_minors_art_6_1`, `family_foster_care_deduction_art_6_1`,
   `qualifying_persons_art_7_1`, `unpaid_elderly_foster_care_deduction_art_7_1` y
   `articles_6_7_8_income_limit_art_18_1`.
5. No se modelan los regímenes de acogimiento del art. 6.1 y el «sin contraprestación» del art. 7.1,
   condiciones del llamador sobre las listas; los certificados del art. 18.4.a y b), requisitos
   documentales; los límites del art. 18.1, que llegan como booleanos de `Madrid_deduction_limits`
   (W2-M-17); ni la deducción del art. 4 a la que remite el art. 6.3, que calcula W2-M-05.

### Madrid_housing_lease_deductions (W2-M-07) — `src/ccaa/2026/madrid/madrid_housing_lease_deductions.catala_en.md`

Madrid, arts. 8 y 8 bis: deducción por arrendamiento de vivienda habitual y por gastos derivados del
arrendamiento de viviendas.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Cantidades satisfechas en el período por el arrendamiento de la vivienda habitual | `rent_amounts_paid` | CCAA_MADRID 8, párrafo primero |
| Cantidades satisfechas por gastos de conservación y reparación, formalización de contratos, primas de seguros por daños e impagos y certificados de eficiencia energética | `lease_expenses_amount` | CCAA_MADRID 8 bis |
| Edad cumplida del contribuyente a la fecha de devengo (menor de cuarenta años) | `taxpayer_age` | CCAA_MADRID 8 y art. 61.3.ª LIRPF; §5 |
| Base imponible del contribuyente y suma de bases de la unidad familiar dentro del límite de los arts. 6, 7 y 8 | `articles_6_7_8_income_limit_met`, `family_unit_income_limit_met` | CCAA_MADRID 18.1, párrafos primero y tercero; §7 |
| Condición de que lo abonado supere el 20 % de la base imponible | `rent_over_twenty_percent` | CCAA_MADRID 8, párrafo segundo |
| Coeficiente porcentual de la deducción aplicado en `decimal` (30 % y 10 %) | `deduction_amount` | CCAA_MADRID 8 y 8 bis (ADR 003 §3.c.1); ver §7.1 |
| Deducción por arrendamiento de vivienda habitual | `primary_residence_lease_deduction` | CCAA_MADRID 8 |
| Deducción por gastos derivados del arrendamiento de viviendas | `lease_expenses_deduction` | CCAA_MADRID 8 bis |

Notas: `deduction_amount` no es un término compartido —la spec lo repite en los dos `scope` y cada uno
lo define con su porcentaje (30 % y 10 %)—; `general_tax_base` y `savings_tax_base` se consumen del
glosario sin redefinirse. Etiquetas de regla locales:
`no_right_to_primary_residence_lease_deduction_art_8` y `primary_residence_lease_deduction_art_8`. No se
modelan «vivienda habitual» y la condición de arrendatario (art. 8, párrafo primero), porque `sources/`
no contiene el concepto del art. 41 bis RIRPF y las cantidades llegan resueltas en `rent_amounts_paid`
(ADR 003 §4.2); la condición de tener inmuebles arrendados del art. 8 bis, que no modula ningún importe;
los límites del art. 18.1, que publica W2-M-17; el resguardo de la fianza del art. 18.4.c), requisito
documental; ni el desglose del art. 8 bis por concepto de gasto, que entra agregado en
`lease_expenses_amount`.

### Madrid_ascendants_and_selfemployment_deductions (W2-M-08) — `src/ccaa/2026/madrid/madrid_ascendants_and_selfemployment_deductions.catala_en.md`

Madrid, arts. 7 bis y 16: deducción por cuidado de ascendientes y por el fomento del autoempleo de
jóvenes menores de treinta y cinco años.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Número de ascendientes con derecho al mínimo por ascendientes del art. 59 LIRPF | `entitled_ascendants_count` | CCAA_MADRID 7 bis.1 |
| Contribuyentes con derecho a la deducción (prorrateo por partes iguales) | `taxpayers_sharing_deduction` | CCAA_MADRID 7 bis.2; §7 |
| Cuantía por ascendiente y prorrateo, arrastrados en `decimal` | `deduction_amount` | CCAA_MADRID 7 bis.1 y 7 bis.2 (ADR 003 §3.c.1); ver §7.1 |
| Deducción por cuidado de ascendientes | `ascendants_care_deduction` | CCAA_MADRID 7 bis |
| Edad cumplida del contribuyente a la fecha de devengo | `taxpayer_age` | CCAA_MADRID 16 y art. 61.3.ª LIRPF (ADR 003 §1.3); §5 |
| Alta por primera vez en el Censo de Empresarios, Profesionales y Retenedores | `first_census_registration` | CCAA_MADRID 16, párrafo primero |
| Actividad desarrollada principalmente en el territorio de la Comunidad de Madrid | `activity_mainly_in_madrid` | CCAA_MADRID 16, párrafo segundo |
| Permanencia de al menos un año en el censo desde el alta | `registered_for_one_year` | CCAA_MADRID 16, párrafo segundo |
| Deducción para el fomento del autoempleo de jóvenes menores de treinta y cinco años | `young_selfemployment_deduction` | CCAA_MADRID 16 |

Etiquetas de regla locales: `deduction_amount_art_7_bis_1` (cuantía y reparto por ascendiente,
art. 7 bis.1) y `young_selfemployment_deduction_art_16` (deducción del art. 16). La propuesta de la tanda
asignaba la segunda al cuidado de ascendientes; la etiqueta pertenece al *scope*
`MadridYoungSelfEmploymentDeduction` y aquí se recoge con su término.

No se modelan los requisitos del art. 59 LIRPF, que resuelve la Oleada 1 en
`Minimo_personal.AllowanceGeneratingAscendants`; el Censo del RD 1065/2007, que entra como
`first_census_registration` (ADR 003 §4.2); los criterios de «principalmente en Madrid» y de permanencia
de un año, que entran resueltos como `activity_mainly_in_madrid` y `registered_for_one_year`; el
ejercicio del alta, porque el llamador solo invoca el `scope` en ese período; ni los límites del
art. 18.1, que el art. 18 no impone a estas deducciones.

### Madrid_vacant_and_depopulation_housing_deductions (W2-M-09) — `src/ccaa/2026/madrid/madrid_vacant_and_depopulation_housing_deductions.catala_en.md`

Madrid, arts. 8 ter y 10 bis: deducción por el arrendamiento de viviendas vacías y por el cambio de
residencia a un municipio en riesgo de despoblación.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Bienes inmuebles destinados al arrendamiento de una vivienda formalizados en el ejercicio | `leased_dwellings_count` | CCAA_MADRID 8 ter.1 |
| Porcentaje de participación en la propiedad del inmueble, como fracción en [0, 1] | `property_ownership_share` | CCAA_MADRID 8 ter.3; equivalente a `ownership_share` (§7) |
| Inmuebles destinados a vivienda de los que el contribuyente es titular, excluidos garajes y trasteros | `owned_dwelling_count` | CCAA_MADRID 8 ter.4.c) |
| Requisitos del contrato: vivienda vacía un año antes, formalización en el ejercicio, duración efectiva de tres años y arrendatario no cónyuge ni pariente hasta el tercer grado | `lease_requirements_met` | CCAA_MADRID 8 ter.1, 8 ter.2 y 8 ter.4.a) y b) |
| Producto de la cuantía unitaria, el número de inmuebles y la cuota de propiedad, en `decimal` | `deduction_amount` | CCAA_MADRID 8 ter.1 y 8 ter.3 (ADR 003 §3.d.1); ver §7.1 |
| Deducción por el arrendamiento de viviendas vacías | `vacant_housing_lease_deduction` | CCAA_MADRID 8 ter |
| Edad cumplida del contribuyente a la fecha de devengo (menor de treinta y cinco años) | `taxpayer_age` | CCAA_MADRID 10 bis.1 y art. 61.3.ª LIRPF; §5 |
| Población del municipio según el INE a 1 de enero del ejercicio anterior al del devengo | `municipality_population` | CCAA_MADRID 10 bis.1; §7 |
| Permanencia de la residencia en el municipio el período del traslado y los tres siguientes | `residence_maintained` | CCAA_MADRID 10 bis.1 |
| Base imponible dentro del límite de los arts. 10 a 13 bis | `articles_10_to_13_bis_income_limit_met` | CCAA_MADRID 18.2; §7 |
| Deducción por cambio de residencia a un municipio en riesgo de despoblación | `depopulation_residence_change_deduction` | CCAA_MADRID 10 bis |

Notas:

1. **`property_ownership_share` no es `ownership_share`.** El dato es el mismo tipo (la fracción de
   propiedad del art. 8 ter.3 y del art. 2.17.3 cántabro) y el glosario lo documenta en una sola fila
   (§7), pero el identificador de cada módulo es el que fijó su spec congelada y no se renombra aquí.
2. `taxpayer_age`, `deduction_amount` y `articles_10_to_13_bis_income_limit_met` son nombres que la spec
   comparte con otros módulos de la tanda: cada *scope* los define con su propio perímetro.
3. Etiquetas de regla locales: `no_right_to_vacant_housing_lease_deduction_art_8_ter`,
   `vacant_housing_lease_deduction_art_8_ter`,
   `no_right_to_depopulation_residence_change_deduction_art_10_bis` y
   `depopulation_residence_change_deduction_art_10_bis`.
4. No se modelan «vivienda vacía» (art. 8 ter.2) ni el año anterior al contrato, que llegan resueltos en
   `lease_requirements_met` (ADR 003 §4.2); la duración efectiva de tres años y la salvedad de la
   expectativa de alquiler con seis meses (art. 8 ter.4.a), que la spec no recibe como fechas; el
   perímetro de los cinco inmuebles (art. 8 ter.4.c) según el Manual de ayuda Renta 2025, 10.12.20), que
   entra ya contado; la regularización de los arts. 8 ter.5 y 10 bis.2, que es de ejercicios posteriores;
   las declaraciones de compatibilidad de los arts. 8 ter.6 y 10 bis.3, que no excluyen nada; la fecha del
   traslado y los datos del padrón, que llegan ya calculados con su fecha de referencia documentada en el
   módulo; el límite del art. 18.2, que publica W2-M-17; ni el resguardo de la fianza del art. 18.4.c),
   requisito documental.

### Madrid_education_deductions (W2-M-11) — `src/ccaa/2026/madrid/madrid_education_deductions.catala_en.md`

Madrid, arts. 11 y 11 bis: deducción por gastos educativos y por cuidado de hijos menores de tres años,
mayores dependientes y personas con discapacidad. Estructura `MadridStudentEducationExpenses`.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Gastos educativos de un hijo o descendiente: escolaridad e idiomas, vestuario escolar, primer ciclo de Educación Infantil, becas y número de contribuyentes entre los que se prorratea | `MadridStudentEducationExpenses` | CCAA_MADRID 11.2, 11.4 y 11.5 |
| Cantidades satisfechas por escolaridad y por enseñanza de idiomas | `schooling_and_languages_amount` | CCAA_MADRID 11.2 |
| Cantidades satisfechas por adquisición de vestuario de uso exclusivo escolar | `school_uniform_amount` | CCAA_MADRID 11.2 |
| Hijo o descendiente escolarizado en el primer ciclo de Educación Infantil (art. 14.1 de la Ley Orgánica 2/2006) | `first_cycle_infant_education` | CCAA_MADRID 11.2 y 11.4 |
| Becas y ayudas de la Comunidad de Madrid o de cualquier otra Administración Pública que cubran todos o parte de los gastos | `grants_covering_expenses` | CCAA_MADRID 11.2 |
| Número de contribuyentes entre los que se prorratea la deducción del hijo o descendiente (entero ≥ 1) | `taxpayers_sharing_deduction` | CCAA_MADRID 11.5; §7 |
| Hijos o descendientes que generan el derecho a la deducción y con los que convive el contribuyente | `students` | CCAA_MADRID 11.1 y 11.5 |
| Importe de la deducción de cada hijo, en `decimal`: porcentajes, tope y prorrateo antes del único redondeo | `amount_per_student` | CCAA_MADRID 11.3 a 11.5 (ADR 003 §3.d.1) |
| Deducción por gastos educativos | `education_expenses_deduction` | CCAA_MADRID 11 |
| Cuotas ingresadas por el Sistema Especial de Empleados de Hogar de los meses con alguna de las circunstancias del apartado 2 | `household_employee_contributions` | CCAA_MADRID 11 bis.1 y 11 bis.2; §7 |
| Titular de una familia numerosa (elige el 40 % y el tope de 618,60 euros) | `large_family_titleholder` | CCAA_MADRID 11 bis.1, párrafo segundo |
| Producto del porcentaje y de las cuotas ingresadas, en `decimal` | `deduction_amount` | CCAA_MADRID 11 bis.1 (ADR 003 §3.d.1); ver §7.1 |
| Deducción por cuidado de hijos menores de tres años, mayores dependientes y personas con discapacidad | `household_employee_contributions_deduction` | CCAA_MADRID 11 bis |
| Base imponible dentro del límite del art. 18.2 | `articles_10_to_13_bis_income_limit_met` | CCAA_MADRID 18.2; §7 |

Notas:

1. **`household_employee_contributions` tiene tres nombres en la capa autonómica.** Es la misma
   magnitud del Sistema Especial de Empleados de Hogar que Andalucía llama
   `social_security_household_employee_contributions` (W2-AN-08) y Cantabria y Castilla y León,
   `household_employee_social_security_contributions` (W2-CB-08). El glosario los documenta en una sola
   fila (§7) y el Planner debe unificar el nombre al recongelar; ningún módulo lo renombra aquí.
2. Etiquetas de regla locales: `no_right_to_education_expenses_deduction_art_11`,
   `education_expenses_deduction_art_11`,
   `no_right_to_household_employee_contributions_deduction_art_11_bis` y
   `household_employee_contributions_deduction_art_11_bis`.
3. No se modelan las etapas educativas del art. 11.2 y los conceptos que no dan derecho (comedor,
   transporte, libros, extranjero, campamentos), porque el llamador solo declara las cantidades que
   cumplen el art. 11.2 (ADR 003 §4.2); la retribución en especie exenta por escolarización, que el
   Manual práctico de Renta 2025 excluye de la base; el derecho al mínimo por descendientes y la
   convivencia del art. 11.1 y 11.5, porque `students` solo lleva a quien cumple los dos; las
   circunstancias de las letras a) a d) del art. 11 bis.2 y los requisitos de los apartados 3 y 4 (183
   días, rentas no superiores a 8.000 euros, alta como empleador, 40 horas mensuales), que llegan
   resueltos en `household_employee_contributions` (ADR 003 §2.3 y §4.2); el límite del art. 18.2, que
   publica W2-M-17; ni la justificación documental del art. 18.4.d).

### Madrid_investment_deductions (W2-M-15) — `src/ccaa/2026/madrid/madrid_investment_deductions.catala_en.md`

Madrid, arts. 15, 17 y 17 bis: deducciones por inversión en nuevas entidades, en entidades del Mercado
Alternativo Bursátil y por inversiones de nuevos contribuyentes procedentes del extranjero. Estructura
`MadridEntityInvestment`.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Inversión del contribuyente en acciones, participaciones o aportaciones sociales de una entidad: cantidad invertida, si la crean o participan universidades o centros de investigación (o si es sociedad laboral o cooperativa) y si cumple los requisitos del precepto | `MadridEntityInvestment` | CCAA_MADRID 15.1, 15.3, 15.4 y 15.5 |
| Cantidades invertidas durante el ejercicio en la adquisición de acciones y participaciones sociales | `investment_amount` | CCAA_MADRID 15.1, 17.1 y 17 bis.1 |
| Inversiones del ejercicio en el tipo del 50 por 100 y el tope de 12.372,00 euros (sociedades creadas o participadas por universidades o centros de investigación, sociedades anónimas y limitadas laborales y sociedades cooperativas) | `university_or_research_entity` | CCAA_MADRID 15.4 y 15.5 |
| Requisitos del precepto acreditados por el llamador para la inversión, la cantidad o el valor de que se trate | `requirements_met` | CCAA_MADRID 15.3, 17.2, 17.3 y 17 bis.2 a 17 bis.4; §5 |
| Inversiones del ejercicio, una por adquisición, con su tipo y sus requisitos | `investments` | CCAA_MADRID 15.1 y 15.3 |
| Importe de la deducción de cada inversión en el tipo general del art. 15.1, en `decimal` | `amount_per_investment` | CCAA_MADRID 15.1 y 15.2 (ADR 003 §3.d.1) |
| Deducción por inversión en acciones y participaciones de nuevas entidades o de reciente creación | `new_entity_investment_deduction` | CCAA_MADRID 15 |
| Producto del porcentaje y de las cantidades invertidas, en `decimal` | `deduction_amount` | CCAA_MADRID 17.1 y 17 bis.1 (ADR 003 §3.d.1); ver §7.1 |
| Deducción por inversiones realizadas en entidades cotizadas en el Mercado Alternativo Bursátil | `mab_investment_deduction` | CCAA_MADRID 17 |
| Valor de adquisición de los elementos patrimoniales, con los gastos y tributos inherentes y sin los intereses | `acquisition_value` | CCAA_MADRID 17 bis.1; §5 |
| Deducciones de los arts. 15 y 17 aplicadas por el contribuyente sobre las mismas inversiones (art. 17 bis.5) | `articles_15_and_17_deductions_applied` | CCAA_MADRID 17 bis.5 |
| Deducción por inversiones de nuevos contribuyentes procedentes del extranjero | `new_resident_investment_deduction` | CCAA_MADRID 17 bis |

Etiquetas de regla locales: `new_entity_investment_deduction_art_15`,
`no_right_to_mab_investment_deduction_art_17`, `mab_investment_deduction_art_17_1`,
`no_right_to_new_resident_investment_deduction_art_17_bis`,
`new_resident_investment_deduction_art_17_bis` y
`new_resident_investment_deduction_precluded_by_articles_15_and_17_art_17_bis_5`.

Notas:

1. `acquisition_value` y `requirements_met` se reutilizan con el nombre de §5: el primero es el valor de
   adquisición del art. 17 bis.1 y el segundo, el booleano genérico de requisitos acreditados; la fila de
   §5 ya cita este módulo y el art. 17 bis.1.
2. No se modelan el límite de participación del 40 y del 10 por 100, el mantenimiento de tres y dos años y
   los requisitos de la entidad (domicilio en Madrid, actividad, plantilla media), porque la
   `catala-metadata` congelada recibe un booleano por inversión (ADR 003 §4.2 y §4.4); la
   incompatibilidad del art. 17.4 con la deducción del art. 15, que el llamador resuelve poniendo
   `requirements_met` en `false`; el período de seis años, la reinversión en el plazo de un mes y la
   pérdida de la deducción del art. 17 bis.2.b y 17 bis.4, que se verifican después del ejercicio; ni la
   insuficiencia de cuota y el reparto plurianual del art. 17 bis.3, que resuelven `Madrid_regional_settlement`
   (W2-M-18) y el llamador. Las sociedades laborales y cooperativas del art. 15.5 viajan en
   `university_or_research_entity` porque comparten porcentaje y límite con el art. 15.4.

### Madrid_donations_deduction (W2-M-16) — `src/ccaa/2026/madrid/madrid_donations_deduction.catala_en.md`

Madrid, art. 9 y art. 18.3: deducción por donativos a fundaciones y a clubes deportivos.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Cantidades donadas a fundaciones inscritas en el Registro de Fundaciones de la Comunidad de Madrid que persigan fines culturales, asistenciales, educativos o sanitarios o análogos | `donations_to_foundations` | CCAA_MADRID 9.1 |
| Cantidades donadas a clubes deportivos elementales y básicos inscritos en el Registro de Asociaciones Deportivas de la Comunidad de Madrid | `donations_to_sports_clubs` | CCAA_MADRID 9.2 |
| Tope de la base de la deducción: el 10 por 100 de la base liquidable, general más ahorro | `donations_base_limit` | CCAA_MADRID 18.3; §7 |
| Base de la deducción: suma de los dos donativos acotada por el tope del art. 18.3, en `decimal` | `donations_base` | CCAA_MADRID 9.1, 9.2 y 18.3 |
| Producto del 15 por 100 y de la base, en `decimal`, antes del único redondeo | `deduction_amount` | CCAA_MADRID 9.1 y 9.2 (ADR 003 §3.d.1); ver §7.1 |
| Deducción por donativos a fundaciones y a clubes deportivos | `donations_deduction` | CCAA_MADRID 9; §5 |

Notas:

1. **`donations_deduction` tiene dos sedes.** En `State_deductions` (W1-16) es la deducción estatal del
   art. 68.3 LIRPF; aquí y en `Cantabria_donations_deduction` es la deducción autonómica por donativos.
   La fila de §5 cita ya los tres módulos y las dos leyes: es el mismo concepto legal en dos
   administraciones y no se renombra en esta tarea.
2. `donations_base_limit` cruza el contrato `produces`/`consumes` de la tanda: lo publica
   `Madrid_deduction_limits` (W2-M-17) y este módulo lo consume como `input`. Su unidad es el euro de
   tope ya calculado —no el porcentaje ni la base liquidable—, así que el módulo no vuelve a aplicar el
   10 por 100.
3. El `scope` no tiene `label` ni `exception`: el art. 18.3 es aritmética —un tope— y no un supuesto
   alternativo que pueda concurrir con otro sobre la misma salida.

### Madrid_deduction_limits (W2-M-17) — `src/ccaa/2026/madrid/madrid_deduction_limits.catala_en.md`

Madrid, art. 18: límites y requisitos formales de las deducciones. Es el **productor** de las cuatro
salidas booleanas que consumen los tickets de los arts. 4, 6, 7, 8, 10 bis, 12 bis, 13 y 13 bis.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Suma de las bases imponibles general y del ahorro de todos los miembros de la unidad familiar de la que el contribuyente pueda formar parte (cada miembro una sola vez, contribuyente incluido) | `family_unit_tax_bases_sum` | CCAA_MADRID 18.1, párrafos primero y tercero, y 18.2; §7 |
| Número de miembros de la unidad familiar (entero ≥ 1; el contribuyente computa como uno) | `family_unit_members` | CCAA_MADRID 18.2; §7 |
| Derecho a las deducciones de los arts. 6, 7 y 8: base imponible no superior a 26.414,22 euros en individual o a 37.322,20 en conjunta | `articles_6_7_8_income_limit_met` | CCAA_MADRID 18.1, párrafo primero; §7 |
| Derecho a la deducción del art. 4: base imponible no superior a 30.930 euros en individual o a 37.322,20 en conjunta | `article_4_income_limit_met` | CCAA_MADRID 18.1, párrafo segundo; §7 |
| Derecho a las deducciones de los arts. 4 y 8: suma de las bases imponibles de la unidad familiar no superior a 61.860 euros | `family_unit_income_limit_met` | CCAA_MADRID 18.1, párrafo tercero; §7 |
| Derecho a las deducciones de los arts. 10, 10 bis, 10 ter, 11, 11 bis, 13 y 13 bis: la suma familiar no supera 30.930 euros por miembro | `articles_10_to_13_bis_income_limit_met` | CCAA_MADRID 18.2; §7 |
| Base máxima de la deducción del art. 9: el 10 por ciento de la base liquidable (general más ahorro), acotada en cero | `donations_base_limit` | CCAA_MADRID 18.3; §7 |

Notas:

1. `article_4_income_limit_met` y `family_unit_income_limit_met` figuran en §7 como salidas de este
   productor y como entradas de `Madrid_birth_and_adoption_deductions` (W2-M-05) y
   `Madrid_housing_lease_deductions` (W2-M-07): mismo nombre y mismo significado, una sola fila.
2. `general_tax_base`, `savings_tax_base`, `general_taxable_base`, `savings_taxable_base` y `filing_mode`
   se reutilizan del glosario y no se proponen.
3. No se modelan «unidad familiar» como concepto del art. 82 LIRPF —el módulo recibe la suma de bases y
   el número de miembros, y en tributación individual el contribuyente puede formar parte de más de una
   unidad (ADR 003 §4.4)— ni los certificados y justificantes del art. 18.4 (acogimiento, ausencia de
   ayudas, fianza, gastos, matrícula, destino del préstamo), que son atestaciones documentales y quedan
   como precondiciones del llamador (ADR 003 §4.4).

### Madrid_regional_settlement (W2-M-18) — `src/ccaa/2026/madrid/madrid_regional_settlement.catala_en.md`

Cierre de Madrid: cuota líquida autonómica y modulación del mínimo (Decreto Legislativo 1/2010, arts. 4
a 18, y arts. 56.3 y 77 LIRPF).

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Importe de las deducciones establecidas por la Comunidad de Madrid en el ejercicio de las competencias de la Ley 22/2009 | `total_regional_deductions` | LIRPF 77.1.b) |
| Ajuste del mínimo personal y familiar por los importes aprobados por la Comunidad Autónoma | `regional_allowance_adjustment` | LIRPF 56.3; §7 |
| El 50 por ciento del importe total de las deducciones de los apartados 2, 3, 4 y 5 del art. 68, arrastrado en `decimal` | `half_of_article_68_2_to_68_5_deductions` | LIRPF 77.1.a) |
| Suma de las dos minoraciones de la cuota íntegra autonómica, arrastrada en `decimal` hasta el único redondeo | `total_deductions_against_regional_gross_tax` | LIRPF 77.1.a) y b) |

Ampliaciones aplicadas en §5: `article_68_2_to_68_5_deductions` añade el art. 77.1.a) y los módulos de
cierre autonómicos; `regional_general_gross_tax`, `regional_savings_gross_tax` y
`regional_net_tax_liability` suman la capa autonómica y este último deja de estar en «—» (cuota líquida
autonómica, art. 77). `regional_gross_tax` (cuota íntegra autonómica, arts. 73 a 77) no se reutiliza con
otro significado y no cambia.

Notas: no se modelan los «límites y requisitos de situación patrimonial» de los arts. 69 y 70 a los que
remite el art. 77.1.a), porque operan sobre la base de cada deducción y los aplica el *scope* que la
calcula; las deducciones concretas de los arts. 4 a 18, que suman otros tickets (W2-M-05 a W2-M-17); las
cuantías del mínimo autonómico de los arts. 2, 2 bis, 2 ter y 2 quater, que llegan ya sumadas de
`Madrid_regional_gross_tax` (W2-M-01); ni la escala del art. 1, que aplica ese mismo módulo.

### Murcia_household_care_deductions (W2-MU-12) — `src/ccaa/2026/murcia/murcia_household_care_deductions.catala_en.md`

Murcia, art. 1.Once: deducciones por conciliación por el cuidado de descendientes menores y de mayores
de sesenta y cinco años, con el tope conjunto del apartado 4.

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Cuotas ingresadas por la contratación de una persona para atender o cuidar a descendientes menores o a mayores de 65 años por el Sistema Especial de Empleados de Hogar del Régimen General | `household_employee_contributions` | CCAA_MURCIA 1.Once.1 y 1.Once.3; §7 |
| Suma de la base imponible general y de la del ahorro de la unidad familiar (34.000 euros) | `family_unit_tax_bases_sum` | CCAA_MURCIA 1.Once.2.b); §7 |
| Suma de las bases imponibles del contribuyente frente al umbral de 34.000 euros | `income_limit_met` | CCAA_MURCIA 1.Once.2.b) y 1.Once.3.b); §7 |
| Concurrencia de los requisitos de las letras a) a d) del apartado 2 y de las letras a) y c) del apartado 3, acreditados por el llamador | `requirements_met` | CCAA_MURCIA 1.Once.2 y 1.Once.3; §5 |
| Límite de deducción de 400 euros anuales del apartado 1 y del apartado 3 | `maximum_deduction` | CCAA_MURCIA 1.Once.1 y 1.Once.3; ver §7.1 |
| Porcentaje del 20 por 100 aplicado en `decimal` | `coefficient` | CCAA_MURCIA 1.Once.1 y 1.Once.3 (ADR 003 §3.c.1); ver §7.1 |
| Deducción por conciliación por el cuidado de descendientes menores | `childcare_reconciliation_deduction` | CCAA_MURCIA 1.Once.1 y 1.Once.2 |
| Deducción por conciliación por el cuidado de mayores de sesenta y cinco años | `ascendant_care_reconciliation_deduction` | CCAA_MURCIA 1.Once.3 |
| Contratación de personas distintas para el cuidado de descendientes y de ascendientes | `has_contracted_distinct_persons` | CCAA_MURCIA 1.Once.4 |
| Suma de las dos deducciones por conciliación antes de aplicar el tope conjunto | `combined_deduction` | CCAA_MURCIA 1.Once.4 |
| Deducciones por conciliación aplicables conjuntamente, con el límite de 800 euros anuales | `combined_household_care_deductions` | CCAA_MURCIA 1.Once.4 |

Notas:

1. **Unificación pendiente del nombre de las cuotas del Sistema Especial de Empleados de Hogar.** La
   misma magnitud se llama `household_employee_contributions` en Murcia, Madrid y la Comunitat Valenciana
   (§7), `social_security_household_employee_contributions` en Andalucía (W2-AN-08) y
   `household_employee_social_security_contributions` en Cantabria (W2-CB-08) y Castilla y León. El
   glosario documenta una sola fila y el Planner decide el nombre canónico al recongelar; ningún módulo
   se renombra en esta tarea.
2. Etiquetas de regla locales: `no_right_to_childcare_reconciliation_deduction_art_once_2`,
   `childcare_reconciliation_deduction_art_once_1`,
   `no_right_to_ascendant_care_reconciliation_deduction_art_once_3`,
   `ascendant_care_reconciliation_deduction_art_once_3`,
   `combined_household_care_deductions_without_simultaneous_contract` y
   `combined_household_care_deductions_art_once_4`.
3. No se modelan el hijo menor de 12 años por el que se aplica el mínimo por descendientes (apartado 1,
   párrafo segundo) ni los mayores de 65 con derecho al mínimo por ascendientes (apartado 3): la edad y
   el derecho llegan resueltos y el llamador entrega ya depuradas las cuotas de los meses con derecho
   (ADR 003 §4.2), con el corte de las cotizaciones pagadas desde que el ascendiente cumple 65 años que
   precisa el Manual 2025 (duda D-3 del Planner); el alta como empleador titular de un hogar familiar y
   los rendimientos del trabajo o de actividades económicas de las letras a), c) y d), que llegan en
   `requirements_met`; ni «persona para atender o cuidar» y «razones de conciliación», conceptos del
   hecho de la contratación.
