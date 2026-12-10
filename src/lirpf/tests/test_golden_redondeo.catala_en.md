> Using Exemptions_and_accrual
> Using Imputed_income
> Using Tax_base_reductions
> Using Real_estate_income
> Using Fiscal_types

# Golden tests de redondeo — contraste de la hipótesis del ADR 003 §3.d con cifras oficiales

El ADR 003 §3.d deja **abierta** una hipótesis: que el redondeo por operación de `money`
(`src/core/fiscal_types.catala_en.md` §4.3: cada producto y cada suma redondean a céntimos)
coincide al céntimo con el cálculo de la AEAT en las magnitudes del IRPF de varios pasos. Los
cuatro casos de `test_golden_aeat.catala_en.md` no la ponen a prueba porque todos sus productos
dan céntimos exactos. Este fichero la contrasta con cuatro ejemplos numéricos **publicados por la
AEAT** en los que algún producto o cociente intermedio **no** es un número exacto de céntimos.

Método, idéntico para los cuatro casos. Para la cifra que publica el Manual se calculan tres
variantes —(a), (b) y (c)— y, donde Catala permite expresarla sin forzarla, una cuarta (a′). Todas
se comparan con la cifra oficial, sin ajustar nada a posteriori:

- **(a) Módulo de Quod** — el *scope* real, ejecutado con los datos del ejemplo. Es el
  comportamiento que el proyecto tiene hoy, y en las cuatro cadenas es un solo redondeo por
  magnitud legal (ADR 003 §3.c.1): el coeficiente se compone en `decimal` y se aplica una vez.
- **(b) Un solo redondeo final en `decimal`** — el valor exacto de la cadena, redondeado a
  céntimos (mitad al alza) solo al final.
- **(c) Truncamiento** — el valor exacto truncado a céntimos.
- **(a′) Redondeo por operación en sentido literal**, donde Catala permite expresarlo con dos
  operaciones sobre `money` encadenadas sin pasar por `decimal` (caso 1): el resultado intermedio
  se redondea a céntimos antes de la segunda operación.

Ninguna cifra de las que aquí se afirman se ha calculado en este fichero: todas están impresas en
el ejemplo del Manual que se cita, con su URL, y el JSON
`tests/golden_aeat/aeat_redondeo_manual_2025.json` guarda la transcripción literal de cada línea
de la fuente y la tabla comparativa.

**Aviso sobre el ejercicio:** el Manual es de Renta **2025** y el proyecto modela **2026**. Los
importes legales que usan estos casos (3 por 100 del art. 23.1.b) y del art. 14.2.a) RIRPF, 1,1 por
100 del art. 85.1, límites de 10.000 y 24.250 euros del art. 54.1, reparto proporcional del art. 6.2
RIRPF) son idénticos en el texto fijado en `sources/lirpf_35_2006/2026/`, así que lo que se prueba
—el criterio de redondeo— es el mismo en los dos ejercicios.

## 1. Art. 6.2 RIRPF — prorrateo del salario por días de estancia en el extranjero (caso que refuta el redondeo por operación)

Manual práctico de Renta 2025, capítulo 2, «Rendimientos del trabajo percibidos por trabajos
efectivamente realizados en el extranjero», ejemplo de don J.L.M.:

El Manual imprime, en el apartado a) «Retribuciones devengadas durante los días de estancia en el
extranjero»:

*«Correspondiente al salario: (75.000 ÷ 365) x 91 = 18.698,63»*.

<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c02-irpf-cuestiones-generales/sujecion-irpf-aspectos-materiales/delimitacion-negativa-hecho-imponible-rentas-sujetas/rentas-exentas-articulo-7-ley-irpf/rendimientos-trabajo-percibidos-trabajos-efectivamente-realizados.html>

`ForeignWorkExemption.prorated_foreign_income` aplica el art. 6.2 RIRPF con el criterio del
art. 7.p) LIRPF: el reparto proporcional por días, con el límite de 60.100 euros del párrafo
tercero. La cifra del Manual es la de la división exacta: 75.000 × 91 ÷ 365 = 18.698,6301…, que
redondeada a céntimos es 18.698,63.

| Variante | Cálculo | Resultado | ¿Coincide con el Manual? |
| :--- | :--- | ---: | :--- |
| (a) módulo de Quod | 75.000,00 × (91 ÷ 365) | 18.698,63 | sí |
| (b) un solo redondeo final | 18.698,6301… → 18.698,63 | 18.698,63 | sí |
| (c) truncamiento | 18.698,6301… → 18.698,63 | 18.698,63 | sí (no discrimina) |
| (a′) redondeo por operación literal | (75.000,00 ÷ 365 = 205,48) × 91 | **18.698,68** | **no: 5 céntimos de más** |

La variante (a′) es `money` puro, sin `decimal`: dividir el importe anual entre los días del año y
redondear el cociente a céntimos antes de multiplicar por los 91 días. Catala la admite (es la
misma operación que fija `src/core/fiscal_types.catala_en.md` §4.2 con `$1 / 8 = $0.13`) y da
18.698,68, cinco céntimos por encima de la cifra oficial. **El Manual no redondea el importe diario
a céntimos**: arrastra el cociente exacto hasta el final. Es el único de los cuatro casos en que la
variante literal por operación se puede escribir en Catala sin trucos, y es la única de las cuatro
variantes que se separa de la cifra del Manual.

```catala
#[test]
declaration scope Test_Redondeo_C01_Art_7p_Trabajos_En_Extranjero:
  output result scope Exemptions_and_accrual.ForeignWorkExemption
  internal per_operation_prorated content money

scope Test_Redondeo_C01_Art_7p_Trabajos_En_Extranjero:
  # Datos del ejemplo: salario anual de 75.000 euros, desplazamiento del 1 de abril
  # al 30 de junio de 2025 (91 días), 365 días en el año, retribución específica de
  # los servicios en el extranjero de 15.200 euros.
  definition result.annual_fixed_employment_income equals $75,000.00
  definition result.specific_foreign_services_income equals $15,200.00
  definition result.days_abroad equals 91
  definition result.days_in_year equals 365
  definition result.works_for_non_resident_entity equals true
  definition result.taxed_abroad_on_identical_or_analogous_tax equals true
  definition result.excess_regime_applies equals false

  # Cifra del Manual: «Correspondiente al salario: (75.000 ÷ 365) x 91 = 18.698,63».
  assertion result.prorated_foreign_income = $18,698.63

  # «Correspondiente a los servicios prestados en el extranjero (*) = 15.200» y
  # «Total (18.698,63 + 15.200) = 33.898,63», dentro del límite de 60.100 euros.
  assertion result.foreign_work_income = $33,898.63
  assertion result.foreign_work_exempt_income = $33,898.63
  assertion result.foreign_work_taxable_income = $0.00

  # Contraste de la hipótesis del ADR 003 §3.d con la variante literal: el importe
  # diario redondeado a céntimos (205,48) multiplicado por 91 da 18.698,68, que NO
  # es la cifra publicada. Se afirma a propósito para dejar fijado el artefacto: es
  # la prueba de que el redondeo por operación del §3.d no coincide con la AEAT en
  # los prorrateos por días, y de que Quod hace bien en componer el coeficiente en
  # `decimal` (§3.c.1).
  definition per_operation_prorated equals ($75,000.00 / 365) * 91
  assertion per_operation_prorated = $18,698.68
```

## 2. Art. 85.1, párrafo tercero — renta imputada sin valor catastral notificado (caso que refuta el truncamiento)

Manual práctico de Renta 2025, capítulo 10, «Ejemplo: Imputación de rentas inmobiliarias»
(don J.V.C.), apartado del apartamento adquirido el 1 de julio de 2025:

*«1,1 por 100 s/ (50% x 105.000) x 62 ÷ 365 = 98,10»*.

<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c10-regimenes-especiales-imputacion-atribucion-rentas/regimen-imputacion-rentas-inmobiliarias/ejemplo-imputacion-rentas-inmobiliarias.html>

La nota (2) del ejemplo concreta los tres datos del cálculo: el 1,1 por 100 se aplica «sobre el 50
por 100 del valor de adquisición» porque a 31 de diciembre de 2025 no se le había notificado el
valor catastral, y la renta «debe determinarse en proporción al número de días en que el inmueble
ha estado a disposición de su titular (del 1 de julio al 31 de agosto)», esto es, 62 días.

| Variante | Cálculo | Resultado | ¿Coincide con el Manual? |
| :--- | :--- | ---: | :--- |
| (a) módulo de Quod | 52.500,00 × (1,1 % × 62 ÷ 365) | 98,10 | sí |
| (b) un solo redondeo final | 98,0958… → 98,10 | 98,10 | sí |
| (c) truncamiento | 98,0958… → 98,09 | 98,09 | **no** |

El cociente exacto es 52.500 × 0,011 × 62 ÷ 365 = 3.580,5 ÷ 365 = 98,09589…, a menos de una
milésima de céntimo del punto medio (98,095) en que el redondeo y el truncamiento se separan. Es el
caso que decide el criterio de la FAQ del Impuesto sobre las Transacciones Financieras que cita el
ADR 003 §3.d: se redondea al céntimo más próximo, no se trunca. (a′) coincide con (a) aquí porque el primer producto, 52.500 × 1,1 %, es exacto en céntimos.

```catala
#[test]
declaration scope Test_Redondeo_C02_Art_85_1_Renta_Imputada_62_Dias:
  output result scope Imputed_income.ImputedRealEstateIncome

scope Test_Redondeo_C02_Art_85_1_Renta_Imputada_62_Dias:
  # Inmueble urbano comprado por 105.000 euros el 1 de julio de 2025 y alquilado el
  # 1 de septiembre: está a disposición del titular 62 días y no genera rendimientos
  # del capital en ese período.
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.is_shared_use_right equals false
  # Art. 85.1, párrafo tercero: a la fecha de devengo el inmueble carece de valor
  # catastral notificado, de modo que la base es el 50 por 100 del mayor de los
  # valores comprobado y de adquisición, y el porcentaje es el 1,1 por 100.
  definition result.cadastral_value equals Absent
  definition result.cadastral_value_notified equals false
  definition result.value_verified_by_administration equals $0.00
  definition result.acquisition_or_consideration_value equals $105,000.00
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 62
  definition result.tax_period_days equals 365
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00

  # Cifra del Manual: «1,1 por 100 s/ (50% x 105.000) x 62 ÷ 365 = 98,10». El
  # truncamiento daría 98,09 y no coincide.
  assertion result.imputed_real_estate_income = $98.10
```

## 3. Arts. 52.1, 53.1 y 54.1 — límites de las reducciones por aportaciones a patrimonios protegidos (caso que refuta el truncamiento y el reparto con el cociente redondeado)

Manual práctico de Renta 2025, capítulo 13, «Caso práctico. Aportaciones a plan de pensiones y
patrimonio protegido de hijo con discapacidad» (don P.J.J.):

El Manual imprime, entre otras, estas cuatro líneas de la solución: *«Límite porcentual de
reducción (30% s/55.500) = 16.650»; «Reducción aplicable por aportaciones y contribuciones 2025:
4.000»; «Reducción aplicable (1) = 4.250»; «Aportación reducible proporcional (24.250 ÷ 26.250) x
6.250 (2) = 5.773,81»*.

<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c13-determinacion-renta-contribuyente-sujeta-gravamen/caso-practico.html>

La nota (2) transcribe la operación del art. 54.1, tercer párrafo —«las reducciones
correspondientes a dichas aportaciones habrán de ser minoradas de forma proporcional»— y la repite
para cada hermano: `(24.250 ÷ 26.250) x 5.000 = 4.619,05`.

| Variante | Cálculo | Resultado | ¿Coincide con el Manual? |
| :--- | :--- | ---: | :--- |
| (a) módulo de Quod | 24.250,00 × (6.250,00 ÷ 26.250,00) | 5.773,81 | sí |
| (b) un solo redondeo final | 5.773,8095… → 5.773,81 | 5.773,81 | sí |
| (c) truncamiento | 5.773,8095… → 5.773,80 | 5.773,80 | **no** |
| (a″) cociente redondeado a céntimos antes de multiplicar | (24.250 ÷ 26.250 = 0,92) × 6.250 | **5.750,00** | **no: 23,81 euros de menos** |

La variante (a″) no es una expresión que Catala acepte sin forzarla —`money / money` no existe y el
cociente se calcula entre `decimal`—, pero se transcribe porque es la lectura que haría del reparto
un cálculo que redondease cada operación: el porcentaje que el Manual imprime es 92,3810… %, y
aplicado a 6.250 euros sobre el cociente redondeado daría 5.750,00. La AEAT no hace eso: publica el
reparto con el cociente exacto. La misma cifra del Manual se replica para el hermano (4.619,05) y
para el exceso del padre (6.250 − 5.773,81 = 476,19).

```catala
#[test]
declaration scope Test_Redondeo_C03_Art_54_1_Reparto_Proporcional:
  output result scope Tax_base_reductions.PensionPlanReductionLimit

scope Test_Redondeo_C03_Art_54_1_Reparto_Proporcional:
  # Datos del caso: rendimientos íntegros del trabajo de 61.000 euros, rendimiento
  # neto (y base imponible general) de 55.500, aportación propia al plan de empleo de
  # 1.500 con 2.500 de contribuciones empresariales, 4.250 aportados por el padre al
  # plan del hijo con discapacidad y 20.000 aportados por el propio hijo; 6.250
  # aportados al patrimonio protegido y 5.000 por cada uno de los cuatro hermanos.
  definition result.net_employment_and_business_income equals $55,500.00
  definition result.business_contributions equals $2,500.00
  definition result.employee_contributions_to_same_instrument equals $1,500.00
  definition result.gross_employment_income_from_contributing_employer equals $61,000.00
  definition result.sectoral_and_own_business_plan_contributions equals $0.00
  definition result.pension_plan_contributions equals $4,000.00
  definition result.carried_forward_contributions equals $0.00
  definition result.dependency_insurance_premiums equals $0.00
  definition result.company_collective_dependency_premiums equals $0.00
  definition result.spouse_prevision_social_contributions equals $0.00
  definition result.spouse_net_employment_and_business_income equals $0.00
  definition result.disability_plan_contributions_by_taxpayer equals $0.00
  definition result.disability_plan_contributions_by_related_persons equals $4,250.00
  definition result.other_declarants_disability_plan_reductions equals $20,000.00
  definition result.protected_patrimony_contributions equals $6,250.00
  definition result.other_declarants_protected_patrimony_reductions equals $20,000.00

  # «Límite porcentual de reducción (30% s/55.500) = 16.650» y «Reducción aplicable
  # por aportaciones y contribuciones 2025: 4.000».
  assertion result.net_income_percentage_limit = $16,650.00
  assertion result.prevision_social_reduction = $4,000.00

  # «Reducción aplicable (1) = 4.250»: la aportación del padre al plan del hijo cabe
  # entera en el límite conjunto de 24.250 del art. 53.1.b).
  assertion result.disability_plan_reduction = $4,250.00

  # «Aportación reducible proporcional (24.250 ÷ 26.250) x 6.250 (2) = 5.773,81»,
  # art. 54.1, párrafo tercero. El truncamiento daría 5.773,80.
  assertion result.protected_patrimony_reduction = $5,773.81
```

El mismo reparto, para uno de los cuatro hermanos (5.000 aportados, 21.250 reclamados por los
demás), con la cifra del Manual `(24.250 ÷ 26.250) x 5.000 = 4.619,05`:

```catala
#[test]
declaration scope Test_Redondeo_C03_Art_54_1_Reparto_Proporcional_Hermano:
  output result scope Tax_base_reductions.PensionPlanReductionLimit

scope Test_Redondeo_C03_Art_54_1_Reparto_Proporcional_Hermano:
  definition result.net_employment_and_business_income equals $0.00
  definition result.business_contributions equals $0.00
  definition result.employee_contributions_to_same_instrument equals $0.00
  definition result.gross_employment_income_from_contributing_employer equals $0.00
  definition result.sectoral_and_own_business_plan_contributions equals $0.00
  definition result.pension_plan_contributions equals $0.00
  definition result.carried_forward_contributions equals $0.00
  definition result.dependency_insurance_premiums equals $0.00
  definition result.company_collective_dependency_premiums equals $0.00
  definition result.spouse_prevision_social_contributions equals $0.00
  definition result.spouse_net_employment_and_business_income equals $0.00
  definition result.disability_plan_contributions_by_taxpayer equals $0.00
  definition result.disability_plan_contributions_by_related_persons equals $0.00
  definition result.other_declarants_disability_plan_reductions equals $0.00
  definition result.protected_patrimony_contributions equals $5,000.00
  definition result.other_declarants_protected_patrimony_reductions equals $21,250.00

  # «Para las aportaciones realizadas por cada uno de los hermanos, dicha cantidad es
  # el resultado de la siguiente operación: (24.250 ÷ 26.250) x 5.000 = 4.619,05».
  assertion result.protected_patrimony_reduction = $4,619.05
```

## 4. Art. 23.1.b) LIRPF y art. 14.2.a) RIRPF — techo de la amortización del inmueble arrendado (caso del céntimo exacto a la mitad)

Manual práctico de Renta 2025, capítulo 4, «Caso práctico» (matrimonio don R.J.R. y doña M.A.T.),
solución de la vivienda arrendada en zona no tensionada:

*«Vivienda (3% x 66.228,60) (2) = 1.986,86»*.

y, en la solución de la vivienda arrendada en zona tensionada, con el prorrateo de los nueve meses
de alquiler:

*«Vivienda (3% x 45.990) x 9/12 (2) = 1.034,78»*.

<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c04-rendimientos-capital-inmobiliario/caso-practico.html>

El primer importe es el techo anual del art. 23.1.b) LIRPF y del art. 14.2.a) RIRPF: el 3 por 100
del mayor entre el coste de adquisición sin el suelo (66.228,60) y el valor catastral de
construcción (39.120). El segundo es el mismo techo sobre 45.990 euros, prorrateado por los nueve
meses en que el inmueble estuvo alquilado —prorrateo que hace quien llama, porque el art. 23.1 solo
admite el gasto de la parte del período en que el inmueble está arrendado— y da **exactamente medio
céntimo**: 1.034,775.

| Variante | Cálculo | Resultado | ¿Coincide con el Manual? |
| :--- | :--- | ---: | :--- |
| (a) módulo de Quod | 66.228,60 × 3 % | 1.986,86 | sí |
| (b) un solo redondeo final | 1.986,858 → 1.986,86 | 1.986,86 | sí |
| (c) truncamiento | 1.986,858 → 1.986,85 | 1.986,85 | **no** |
| (a) módulo, techo de 45.990 y prorrateo por 9/12 | 1.379,70 × 75 % | 1.034,78 | sí |
| (c) truncamiento del mismo prorrateo | 1.034,775 → 1.034,77 | 1.034,77 | **no** |

El segundo bloque fija el criterio del céntimo exacto a la mitad con aritmética de `money` real
—1.379,70 × 75 % = 1.034,775— y coincide con la FAQ de la AEAT que cita el ADR 003 §3.d: la mitad
de un céntimo se redondea al céntimo superior.

```catala
#[test]
declaration scope Test_Redondeo_C04_Art_23_1_b_Techo_Amortizacion:
  output result scope Real_estate_income.RealEstateDeductibleExpenses

scope Test_Redondeo_C04_Art_23_1_b_Techo_Amortizacion:
  # Vivienda 1 del caso práctico: ingresos íntegros del ejercicio 4.500 + 7.000 =
  # 11.500, intereses de 400 y reparaciones de 500, IBI de 320, comunidad de 900.
  # La amortización reclamada se deja por encima del techo para que la salida sea el
  # techo del art. 23.1.b).
  definition result.gross_real_estate_income equals $11,500.00
  definition result.financing_and_repair_expenses equals $900.00
  definition result.non_state_taxes_and_charges equals $320.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals false
  definition result.third_party_personal_services equals $900.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $5,000.00
  definition result.asset equals Property
  # Coste de adquisición sin el suelo (129.000 x 51,34% segun el Manual) y valor
  # catastral de construcción (39.120): el mayor de los dos, 66.228,60.
  definition result.acquisition_cost_satisfied equals $66,228.60
  definition result.cadastral_value_excluding_land equals $39,120.00
  definition result.simplified_amortization_coefficient equals 10%
  definition result.use_right_term_years equals 1
  definition result.use_right_is_lifelong equals false

  # «* Vivienda (3% x 66.228,60) (2) = 1.986,86». El truncamiento daría 1.986,85.
  assertion result.deductible_amortization = $1,986.86

  # Suma de los gastos deducibles del ejemplo sin la amortización del mobiliario (que
  # es otro bien y otra invocación del scope): 900 + 320 + 900 + 1.986,86.
  assertion result.total_deductible_expenses = $4,106.86
```

```catala
#[test]
declaration scope Test_Redondeo_C04b_Art_23_1_b_Prorrateo_Medio_Centimo:
  output result scope Real_estate_income.RealEstateDeductibleExpenses
  internal prorated_amortization content money

scope Test_Redondeo_C04b_Art_23_1_b_Prorrateo_Medio_Centimo:
  # Vivienda de Granollers del mismo caso práctico: techo anual sobre el coste de
  # adquisición sin el suelo (73.000 x 63% = 45.990 segun el Manual) y 9 meses de
  # alquiler (1 de abril a 31 de diciembre), con gastos anuales de 200 de intereses,
  # 210 de reparaciones, 260 de IBI y 850 de comunidad.
  definition result.gross_real_estate_income equals $5,850.00
  definition result.financing_and_repair_expenses equals $410.00
  definition result.non_state_taxes_and_charges equals $260.00
  definition result.doubtful_balances equals $0.00
  definition result.doubtful_balances_meet_requirements equals false
  definition result.third_party_personal_services equals $850.00
  definition result.other_necessary_expenses equals $0.00
  definition result.claimed_amortization equals $5,000.00
  definition result.asset equals Property
  definition result.acquisition_cost_satisfied equals $45,990.00
  definition result.cadastral_value_excluding_land equals $29,120.00
  definition result.simplified_amortization_coefficient equals 10%
  definition result.use_right_term_years equals 1
  definition result.use_right_is_lifelong equals false

  # Techo anual: 45.990 x 3% = 1.379,70, exacto en céntimos.
  assertion result.deductible_amortization = $1,379.70

  # «* Vivienda (3% x 45.990) x 9/12 (2) = 1.034,78»: el prorrateo por los nueve
  # meses deja exactamente medio céntimo (1.034,775) y el Manual redondea al alza.
  # El truncamiento daría 1.034,77.
  definition prorated_amortization equals result.deductible_amortization * 75%
  assertion prorated_amortization = $1,034.78
```

## 5. Ejemplos revisados que no se convierten en aserción

Rastreo: se han descargado y revisado las 1.110 páginas del índice del Manual práctico de Renta
2025 de la sede de la AEAT (`irpf-2025/c01` a `c18`), no solo las 63 con «ejemplo» o «caso
práctico» en la URL, y se han buscado los productos y cocientes con fracción de céntimo. Los
ejemplos con cantidades no redondas son escasos porque el Manual elige casi siempre importes
redondos, y varias operaciones con fracción no son de magnitudes modeladas en `src/lirpf/2026/`:

1. **Art. 41.1 LIRPF (cesión de capitales propios a entidad vinculada)**, capítulo 5 del Manual,
   nota (1) del ejemplo de rendimientos del capital mobiliario: `10.000 / 70.000 x 100 = 14,29%` y
   `5.000 x 14,29% = 714,50`. La proporción exacta es 714,2857…, es decir 714,29 euros: los 714,50
   publicados salen de redondear **el porcentaje** a dos decimales (14,29 %) y aplicarlo después.
   No se convierte en caso porque el art. 41.1 no se modela en `movable_capital_income` (entra como
   dato de quien llama). Es la evidencia más clara de que la AEAT sí redondea los tipos a dos
   decimales antes de aplicarlos, lo que sostiene el ADR 003 §3.e.2.
2. **Art. 14.2.a) RIRPF — la proporción construcción/suelo**, mismo capítulo 4:
   `39.120 ÷ 76.200 x 100 = 51,34%` y `29.120 ÷ 46.200 x 100 = 63%`, aplicadas después como
   `129.000 x 51,34% = 66.228,60` y `73.000 x 63% = 45.990`. Con la proporción exacta saldrían
   66.226,77 y 46.012,12. Quod no puede divergir aquí porque recibe el coste ya repartido
   (`acquisition_cost_satisfied` es una entrada), pero conviene dejarlo escrito: el Manual trunca o
   redondea la proporción a dos decimales (63 %) antes de multiplicar.
3. **Disp. transitoria 9.ª LIRPF (coeficientes de abatimiento)**, capítulo 11, ejemplo de
   transmisión de valores no cotizados: `(28.500 ÷ 12.725 días) x 5.496 días = 12.309,31`, con
   cociente exacto 12.309,3124…. Se descarta por dos motivos: el régimen es anterior a 2015 y no
   se modela, y el cociente diario redondeado a céntimos (2,24) daría 12.311,04, de modo que la
   cifra oficial vuelve a ser la de la cadena exacta.
4. **Art. 85.1, párrafo segundo, del caso práctico del capítulo 4**: `1,1% (46.200 euros x (90/365)
   = 125,31`, cociente exacto 125,3095… (el truncamiento daría 125,30). No se convierte en
   aserción porque el hecho del ejemplo —valor catastral «revisado en 2012»— no encaja con la regla
   de los «diez períodos impositivos anteriores» del art. 85.1 tal como está fijado para 2026: el
   *scope* devolvería el 2 por 100 y 227,84 euros. La nota (1) del ejemplo de imputación
   (`c10/.../ejemplo-imputacion-rentas-inmobiliarias.html`) atribuye el 1,1 por 100 a la
   modificación de la disposición adicional 55.ª por el Real Decreto-ley 16/2025 («revisión
   posterior a 1 de enero de 2012»), criterio distinto del que recoge el texto fijado. Es una
   divergencia de hecho, no de redondeo, y se deja a lo que decida el ADR.
5. **Prorrateos por meses de las deducciones de las disposiciones adicionales 60.ª (ascendientes) y
   61.ª (maternidad) LIRPF y de las deducciones autonómicas** (`600 ÷ 12 x 10 = 500`, `1.000 ÷ 12 x
   2 = 166,67`, `(7.200 x 3) ÷ 12 x 6 = 10.800`): cocientes con fracción en los que el Manual
   redondea (166,67) y que no se modelan en esta oleada.

## 6. Qué deja fijado este fichero sobre el ADR 003 §3.d

1. La parte **afirmada** del §3.d —para importes positivos, `money` redondea al céntimo más próximo
   y al alza cuando el dígito siguiente es exactamente medio céntimo— se confirma con cifras
   oficiales en los casos 2, 3 (padre y hermano) y 4 (los dos bloques): en todos ellos el
   truncamiento se separa un céntimo de la cifra publicada y el redondeo coincide.
2. La parte **hipotética** —que el redondeo *por operación* coincide con la AEAT en los cálculos de
   varios pasos— **no se sostiene tal como está redactada**. El caso 1 es el único de los cuatro en
   que la variante literal se puede escribir con dos operaciones de `money` encadenadas, y difiere
   en cinco céntimos de la cifra del Manual; los casos 3 (a″) y 5.3 muestran lo mismo en los
   cocientes: la AEAT arrastra la proporción exacta y redondea una sola vez, al final.
3. Esa conclusión no obliga a cambiar ningún módulo: es exactamente lo que el ADR 003 §3.c.1 manda
   hacer en Quod —componer el coeficiente en `decimal` y convertir a `money` en el último
   producto— y lo que hacen los cuatro *scopes* que se ejercitan aquí. El §3.d necesita, si acaso,
   una corrección de redacción: el redondeo por operación describe cómo se comporta `money`, no cómo
   calcula la AEAT, y la coincidencia se produce porque las cadenas de Quod tienen un solo producto
   sobre `money` por magnitud legal. Los *scopes* que hoy encadenan dos productos sobre `money` son
   los que quedan expuestos, y el único de la Oleada 1 con esa forma —
   `ResidentialLeaseReduction`, `net_income_before_reduction * age_qualifying_tenant_share * 85%`—
   no tiene ejemplo oficial con cotitulares y porcentaje en el Manual.
