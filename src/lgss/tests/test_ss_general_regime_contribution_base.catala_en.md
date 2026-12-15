> Using Ss_general_regime_contribution_base

# Tests (Coder) — W4-SS-01 Base de cotización del Régimen General

Fronteras de los umbrales que impone el texto fijado a los cuatro *scopes* del módulo, con los tres
literales `u - 0.01`, `u` y `u + 0.01` en cada umbral y `$0` en `$0` y `$0.01`:

1. `SsGeneralRegimeComputableRemuneration` (art. 147.1 y 147.2): el `$0` de la remuneración computable
   —tanto en la remuneración mensual como tras las exclusiones—, el prorrateo a los **doce meses** con
   el cociente exacto por ambos lados (11.999,88 / 12 = 999,99 y 12.000,12 / 12 = 1.000,01), las cinco
   letras del apartado 2 una a una y las horas extraordinarias del art. 147.2.e) separadas de la base
   general.
2. `SsGeneralRegimeMinimumContributionBase` (art. 148.3 con el art. 19.2): el **un sexto** de incremento
   con el salario mínimo que da un cociente exacto y la frontera de redondeo del salario en 1.000,00
   (999,99 / 1.000,00 / 1.000,01 → 1.166,66 / 1.166,67 / 1.166,68), y las dos ramas del
   `label`/`exception` —la fórmula del art. 19.2 y la cuantía de la Ley de
   Presupuestos Generales del Estado— incluida la cuantía de la LPGE que queda por debajo de la fórmula,
   que sustituye y no se maximiza.
3. `SsGeneralRegimeContributionBase` (art. 148.1 a 148.3): el **tope mínimo** del art. 148.3 y el **tope
   máximo** de la LPGE —que entra como parámetro del llamador— en `u - 0.01`, `u` y `u + 0.01`, más el
   `$0` de la base y su primer céntimo.
4. `SsGeneralRegimeVacationSettlement` (art. 147.1, párrafos tercero y cuarto): el tope máximo del mes o
   meses afectados en `u - 0.01`, `u` y `u + 0.01`, el efecto de los meses afectados en el tope y el `$0`
   de la liquidación.

Clases de entrada del ticket: `negative_money` (remuneraciones, salario mínimo, importe excluido,
remuneración computable y retribución diaria de vacaciones negativas) y `empty_and_singleton_list`
(lista de percepciones vacía y de un solo elemento, lista de exclusiones vacía y de un solo elemento).

## 1. Remuneración computable (art. 147.1 y 147.2)

```catala
#[test]
declaration scope Test_Computable_Zero_Remuneration:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Computable_Zero_Remuneration:
  # Art. 147.1: sin remuneración de ningún tipo la base computable es $0.00, y no
  # un importe negativo.
  definition unit.entitled_monthly_remuneration equals $0.00
  definition unit.actually_received_monthly_remuneration equals $0.00
  definition unit.non_monthly_remunerations equals []
  definition unit.excluded_remunerations equals []
  assertion unit.monthly_computable_remuneration = $0.00
  assertion unit.overtime_remuneration = $0.00
```

```catala
#[test]
declaration scope Test_Computable_First_Cent_Of_Remuneration:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Computable_First_Cent_Of_Remuneration:
  # Frontera superior del $0 del art. 147.1: un céntimo de remuneración computable.
  definition unit.entitled_monthly_remuneration equals $0.01
  definition unit.actually_received_monthly_remuneration equals $0.00
  definition unit.non_monthly_remunerations equals []
  definition unit.excluded_remunerations equals []
  assertion unit.monthly_computable_remuneration = $0.01
  assertion unit.overtime_remuneration = $0.00
```

```catala
#[test]
declaration scope Test_Computable_Received_Above_Entitled:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Computable_Received_Above_Entitled:
  # Art. 147.1: «o la que efectivamente perciba de ser esta superior». Lo percibido
  # por encima de lo debido es la base.
  definition unit.entitled_monthly_remuneration equals $1,500.00
  definition unit.actually_received_monthly_remuneration equals $1,800.00
  definition unit.non_monthly_remunerations equals []
  definition unit.excluded_remunerations equals []
  assertion unit.monthly_computable_remuneration = $1,800.00
```

```catala
#[test]
declaration scope Test_Computable_Entitled_Above_Received:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Computable_Entitled_Above_Received:
  # Art. 147.1: lo debido por encima de lo percibido es la base.
  definition unit.entitled_monthly_remuneration equals $1,800.00
  definition unit.actually_received_monthly_remuneration equals $1,500.00
  definition unit.non_monthly_remunerations equals []
  definition unit.excluded_remunerations equals []
  assertion unit.monthly_computable_remuneration = $1,800.00
```

```catala
#[test]
declaration scope Test_Computable_Proration_Just_Below_One_Thousand:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Computable_Proration_Just_Below_One_Thousand:
  # Art. 147.1, párrafo segundo: 11.999,88 / 12 = 999,99 por mes.
  definition unit.entitled_monthly_remuneration equals $0.00
  definition unit.actually_received_monthly_remuneration equals $0.00
  definition unit.non_monthly_remunerations equals [$11,999.88]
  definition unit.excluded_remunerations equals []
  assertion unit.monthly_computable_remuneration = $999.99
```

```catala
#[test]
declaration scope Test_Computable_Proration_Exactly_Twelve_Months:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Computable_Proration_Exactly_Twelve_Months:
  # Art. 147.1, párrafo segundo: «se prorratearán a lo largo de los doce meses del
  # año». 12.000,00 / 12 = 1.000,00 por mes.
  definition unit.entitled_monthly_remuneration equals $0.00
  definition unit.actually_received_monthly_remuneration equals $0.00
  definition unit.non_monthly_remunerations equals [$12,000.00]
  definition unit.excluded_remunerations equals []
  assertion unit.monthly_computable_remuneration = $1,000.00
```

```catala
#[test]
declaration scope Test_Computable_Proration_Just_Above_One_Thousand:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Computable_Proration_Just_Above_One_Thousand:
  # Art. 147.1, párrafo segundo: 12.000,12 / 12 = 1.000,01 por mes.
  definition unit.entitled_monthly_remuneration equals $0.00
  definition unit.actually_received_monthly_remuneration equals $0.00
  definition unit.non_monthly_remunerations equals [$12,000.12]
  definition unit.excluded_remunerations equals []
  assertion unit.monthly_computable_remuneration = $1,000.01
```

```catala
#[test]
declaration scope Test_Computable_Proration_With_Fraction_Of_A_Cent:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Computable_Proration_With_Fraction_Of_A_Cent:
  # Art. 147.1, párrafo segundo, y ADR 003 §3.c.1: el cociente se arrastra en
  # `decimal` y se redondea una sola vez. 1.000,00 / 12 = 83,3333 → 83,33 y
  # 1,00 / 12 = 0,0833 → 0,08.
  definition unit.entitled_monthly_remuneration equals $0.00
  definition unit.actually_received_monthly_remuneration equals $0.00
  definition unit.non_monthly_remunerations equals [$1,000.00]
  definition unit.excluded_remunerations equals []
  assertion unit.monthly_computable_remuneration = $83.33
```

```catala
#[test]
declaration scope Test_Computable_Proration_First_Cent_Non_Monthly:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Computable_Proration_First_Cent_Non_Monthly:
  # Art. 147.1, párrafo segundo: el céntimo de una percepción de vencimiento superior al
  # mensual prorrateado a doce meses es 0,08 y no desaparece por el redondeo.
  definition unit.entitled_monthly_remuneration equals $0.00
  definition unit.actually_received_monthly_remuneration equals $0.00
  definition unit.non_monthly_remunerations equals [$1.00]
  definition unit.excluded_remunerations equals []
  assertion unit.monthly_computable_remuneration = $0.08
```

```catala
#[test]
declaration scope Test_Computable_Proration_Summed_Before_Dividing:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Computable_Proration_Summed_Before_Dividing:
  # Art. 147.1, párrafo segundo: las dos percepciones se suman antes de dividir.
  # (1.000,00 + 1,00) / 12 = 83,4166 → 83,42, no 83,33 + 0,08 = 83,41.
  definition unit.entitled_monthly_remuneration equals $0.00
  definition unit.actually_received_monthly_remuneration equals $0.00
  definition unit.non_monthly_remunerations equals [$1,000.00; $1.00]
  definition unit.excluded_remunerations equals []
  assertion unit.monthly_computable_remuneration = $83.42
```

```catala
#[test]
declaration scope Test_Computable_All_Five_Exclusions:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Computable_All_Five_Exclusions:
  # Art. 147.2: las cinco letras a) a e) se restan de la remuneración mensual. Las
  # horas extraordinarias de la letra e) salen de la base general y se publican en
  # `overtime_remuneration` (art. 19.4 y ADR 016 §5).
  definition unit.entitled_monthly_remuneration equals $2,000.00
  definition unit.actually_received_monthly_remuneration equals $0.00
  definition unit.non_monthly_remunerations equals []
  definition unit.excluded_remunerations equals
    [Ss_general_regime_contribution_base.SsExcludedRemuneration { -- amount: $100.00 -- exclusion_reason: TravelExpensesWithPublicTransport };
     Ss_general_regime_contribution_base.SsExcludedRemuneration { -- amount: $200.00 -- exclusion_reason: TravelAndSubsistenceAllowances };
     Ss_general_regime_contribution_base.SsExcludedRemuneration { -- amount: $300.00 -- exclusion_reason: DeathTransferSuspensionAndDismissalCompensations };
     Ss_general_regime_contribution_base.SsExcludedRemuneration { -- amount: $400.00 -- exclusion_reason: SocialSecurityBenefitsAndTrainingAllowances };
     Ss_general_regime_contribution_base.SsExcludedRemuneration { -- amount: $500.00 -- exclusion_reason: Overtime }]
  assertion unit.overtime_remuneration = $500.00
  assertion unit.monthly_computable_remuneration = $500.00
```

```catala
#[test]
declaration scope Test_Computable_Singleton_Overtime_Exclusion:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Computable_Singleton_Overtime_Exclusion:
  # Art. 147.2.e): una sola percepción excluida, la de horas extraordinarias, que
  # no entra en la base general pero sí en la de accidentes de trabajo y
  # enfermedades profesionales.
  definition unit.entitled_monthly_remuneration equals $1,000.00
  definition unit.actually_received_monthly_remuneration equals $0.00
  definition unit.non_monthly_remunerations equals []
  definition unit.excluded_remunerations equals
    [Ss_general_regime_contribution_base.SsExcludedRemuneration { -- amount: $200.00 -- exclusion_reason: Overtime }]
  assertion unit.overtime_remuneration = $200.00
  assertion unit.monthly_computable_remuneration = $800.00
```

```catala
#[test]
declaration scope Test_Computable_Singleton_Non_Monthly_Remuneration:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Computable_Singleton_Non_Monthly_Remuneration:
  # Art. 147.1, párrafo segundo: una sola percepción de vencimiento superior al
  # mensual, la página de paga extra, que se prorratea a doce meses.
  definition unit.entitled_monthly_remuneration equals $1,500.00
  definition unit.actually_received_monthly_remuneration equals $0.00
  definition unit.non_monthly_remunerations equals [$1,800.00]
  definition unit.excluded_remunerations equals []
  assertion unit.monthly_computable_remuneration = $1,650.00
```

```catala
#[test]
declaration scope Test_Computable_Exclusions_Exhaust_Remuneration:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Computable_Exclusions_Exhaust_Remuneration:
  # Art. 147.2: si lo excluido supera lo percibido, la base computable no puede ser
  # negativa (ADR 003 §4.1): se acota en $0.00 y no propaga el signo.
  definition unit.entitled_monthly_remuneration equals $100.00
  definition unit.actually_received_monthly_remuneration equals $0.00
  definition unit.non_monthly_remunerations equals []
  definition unit.excluded_remunerations equals
    [Ss_general_regime_contribution_base.SsExcludedRemuneration { -- amount: $500.00 -- exclusion_reason: TravelAndSubsistenceAllowances }]
  assertion unit.monthly_computable_remuneration = $0.00
```

```catala
#[test]
declaration scope Test_Computable_Negative_Remuneration:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Computable_Negative_Remuneration:
  # Clase `negative_money`: una remuneración negativa es un dato fuera de dominio
  # (ADR 003 §4.4) y no puede minorar la base de otro mes.
  definition unit.entitled_monthly_remuneration equals -$1,234.56
  definition unit.actually_received_monthly_remuneration equals $0.00
  definition unit.non_monthly_remunerations equals []
  definition unit.excluded_remunerations equals []
  assertion unit.monthly_computable_remuneration = $0.00
```

```catala
#[test]
declaration scope Test_Computable_Negative_Proration_And_Exclusion:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Computable_Negative_Proration_And_Exclusion:
  # Clase `negative_money` en los dos recorridos del scope: una percepción de
  # vencimiento superior al mensual negativa y una exclusión negativa. Ninguna de las
  # dos mueve la base, y la exclusión negativa no la aumenta.
  definition unit.entitled_monthly_remuneration equals $1,000.00
  definition unit.actually_received_monthly_remuneration equals $0.00
  definition unit.non_monthly_remunerations equals [-$1,234.56]
  definition unit.excluded_remunerations equals
    [Ss_general_regime_contribution_base.SsExcludedRemuneration { -- amount: -$1,234.56 -- exclusion_reason: Overtime }]
  assertion unit.overtime_remuneration = $0.00
  assertion unit.monthly_computable_remuneration = $1,000.00
```

## 2. Tope mínimo de la base (art. 148.3 con el art. 19.2)

```catala
#[test]
declaration scope Test_Minimum_Base_Formula_Of_The_Sixth:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Minimum_Base_Formula_Of_The_Sixth:
  # Art. 19.2: las cuantías del salario mínimo interprofesional vigente «incrementadas en
  # un sexto, salvo disposición expresa en contrario». 1.134,00 × 7/6 = 1.323,00.
  definition unit.minimum_interprofessional_wage equals $1,134.00
  definition unit.minimum_base_fixed_by_the_budget_law equals Absent
  assertion unit.minimum_contribution_base = $1,323.00
  assertion unit.budget_law_minimum_base_applies = false
```

```catala
#[test]
declaration scope Test_Minimum_Base_Just_Below_One_Thousand_One_Hundred_Sixty_Six:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Minimum_Base_Just_Below_One_Thousand_One_Hundred_Sixty_Six:
  # Art. 19.2: 999,99 × 7/6 = 1.166,655 → 1.166,66 con un solo redondeo
  # (ADR 003 §3.c.1). Es el céntimo de salario inmediatamente inferior al umbral de
  # 1.000,00.
  definition unit.minimum_interprofessional_wage equals $999.99
  definition unit.minimum_base_fixed_by_the_budget_law equals Absent
  assertion unit.minimum_contribution_base = $1,166.66
```

```catala
#[test]
declaration scope Test_Minimum_Base_At_One_Thousand:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Minimum_Base_At_One_Thousand:
  # Art. 19.2: 1.000,00 × 7/6 = 1.166,6666… → 1.166,67 con un solo redondeo
  # (ADR 003 §3.c.1). Es el umbral u del salario: el céntimo que separa 1.166,66 de
  # 1.166,68.
  definition unit.minimum_interprofessional_wage equals $1,000.00
  definition unit.minimum_base_fixed_by_the_budget_law equals Absent
  assertion unit.minimum_contribution_base = $1,166.67
```

```catala
#[test]
declaration scope Test_Minimum_Base_Just_Above_One_Thousand_One_Hundred_Sixty_Six:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Minimum_Base_Just_Above_One_Thousand_One_Hundred_Sixty_Six:
  # Art. 19.2: 1.000,01 × 7/6 = 1.166,6783… → 1.166,68 con un solo redondeo: el
  # céntimo de salario que sube el umbral mueve la base un céntimo, no dos.
  definition unit.minimum_interprofessional_wage equals $1,000.01
  definition unit.minimum_base_fixed_by_the_budget_law equals Absent
  assertion unit.minimum_contribution_base = $1,166.68
```

```catala
#[test]
declaration scope Test_Minimum_Base_Exact_Sixth:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Minimum_Base_Exact_Sixth:
  # Art. 19.2: un salario mínimo múltiplo de seis da un sexto exacto.
  # 900,00 × 7/6 = 1.050,00.
  definition unit.minimum_interprofessional_wage equals $900.00
  definition unit.minimum_base_fixed_by_the_budget_law equals Absent
  assertion unit.minimum_contribution_base = $1,050.00
```

```catala
#[test]
declaration scope Test_Minimum_Base_Zero_Wage:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Minimum_Base_Zero_Wage:
  # El $0 del art. 19.2: sin salario mínimo no hay tope mínimo y la fórmula no
  # produce un importe negativo.
  definition unit.minimum_interprofessional_wage equals $0.00
  definition unit.minimum_base_fixed_by_the_budget_law equals Absent
  assertion unit.minimum_contribution_base = $0.00
  assertion unit.budget_law_minimum_base_applies = false
```

```catala
#[test]
declaration scope Test_Minimum_Base_First_Cent_Of_Wage:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Minimum_Base_First_Cent_Of_Wage:
  # Primer céntimo de salario mínimo: 0,01 × 7/6 = 0,0116 → 0,01.
  definition unit.minimum_interprofessional_wage equals $0.01
  definition unit.minimum_base_fixed_by_the_budget_law equals Absent
  assertion unit.minimum_contribution_base = $0.01
```

```catala
#[test]
declaration scope Test_Minimum_Base_Budget_Law_Applies:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Minimum_Base_Budget_Law_Applies:
  # Art. 19.2 «salvo disposición expresa en contrario»: la cuantía de la Ley de
  # Presupuestos Generales del Estado sustituye a la fórmula del sexto.
  definition unit.minimum_interprofessional_wage equals $1,134.00
  definition unit.minimum_base_fixed_by_the_budget_law equals Present content $1,343.40
  assertion unit.minimum_contribution_base = $1,343.40
  assertion unit.budget_law_minimum_base_applies = true
```

```catala
#[test]
declaration scope Test_Minimum_Base_Budget_Law_Below_Formula:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Minimum_Base_Budget_Law_Below_Formula:
  # La disposición expresa en contrario sustituye a la fórmula y no se maximiza: una
  # cuantía de la LPGE por debajo de 1.323,00 rige tal cual (ADR 003 §4.3, cadena de
  # excepciones y no acumulación de ramas).
  definition unit.minimum_interprofessional_wage equals $1,134.00
  definition unit.minimum_base_fixed_by_the_budget_law equals Present content $1,300.00
  assertion unit.minimum_contribution_base = $1,300.00
  assertion unit.budget_law_minimum_base_applies = true
```

```catala
#[test]
declaration scope Test_Minimum_Base_Budget_Law_Zero:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Minimum_Base_Budget_Law_Zero:
  # El $0 del tope mínimo fijado por la LPGE: la rama de la excepción devuelve $0.00
  # y no cae en la fórmula del sexto.
  definition unit.minimum_interprofessional_wage equals $1,134.00
  definition unit.minimum_base_fixed_by_the_budget_law equals Present content $0.00
  assertion unit.minimum_contribution_base = $0.00
  assertion unit.budget_law_minimum_base_applies = true
```

```catala
#[test]
declaration scope Test_Minimum_Base_Negative_Wage:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Minimum_Base_Negative_Wage:
  # Clase `negative_money`: un salario mínimo negativo es un dato fuera de dominio y
  # el tope mínimo no puede ser negativo (ADR 003 §4.1 y §4.4).
  definition unit.minimum_interprofessional_wage equals -$1,234.56
  definition unit.minimum_base_fixed_by_the_budget_law equals Absent
  assertion unit.minimum_contribution_base = $0.00
  assertion unit.budget_law_minimum_base_applies = false
```

## 3. Topes de la base de cotización (art. 148.1 a 148.3)

```catala
#[test]
declaration scope Test_Base_Just_Below_Minimum_Cap:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Base_Just_Below_Minimum_Cap:
  # Art. 148.3: una remuneración computable a un céntimo del tope mínimo se eleva al
  # tope.
  definition unit.monthly_computable_remuneration equals $1,343.39
  definition unit.minimum_contribution_base equals $1,343.40
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.contribution_base = $1,343.40
  assertion unit.minimum_cap_applied = true
  assertion unit.maximum_cap_applied = false
```

```catala
#[test]
declaration scope Test_Base_At_Minimum_Cap:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Base_At_Minimum_Cap:
  # Art. 148.3: en el tope mínimo exacto la cota no se aplica —la base ya lo alcanza—
  # y el tope máximo tampoco.
  definition unit.monthly_computable_remuneration equals $1,343.40
  definition unit.minimum_contribution_base equals $1,343.40
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.contribution_base = $1,343.40
  assertion unit.minimum_cap_applied = false
  assertion unit.maximum_cap_applied = false
```

```catala
#[test]
declaration scope Test_Base_Just_Above_Minimum_Cap:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Base_Just_Above_Minimum_Cap:
  # Art. 148.3: un céntimo por encima del tope mínimo y la base se conserva tal cual.
  definition unit.monthly_computable_remuneration equals $1,343.41
  definition unit.minimum_contribution_base equals $1,343.40
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.contribution_base = $1,343.41
  assertion unit.minimum_cap_applied = false
  assertion unit.maximum_cap_applied = false
```

```catala
#[test]
declaration scope Test_Base_Below_Minimum_Cap:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Base_Below_Minimum_Cap:
  # Art. 148.3: la remuneración computable por debajo del tope mínimo se eleva a él.
  definition unit.monthly_computable_remuneration equals $1,000.00
  definition unit.minimum_contribution_base equals $1,343.40
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.contribution_base = $1,343.40
  assertion unit.minimum_cap_applied = true
  assertion unit.maximum_cap_applied = false
```

```catala
#[test]
declaration scope Test_Base_Just_Below_Maximum_Cap:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Base_Just_Below_Maximum_Cap:
  # Art. 148.1 y 148.2: el tope máximo es parámetro del llamador; a un céntimo por
  # debajo la base no se acota.
  definition unit.monthly_computable_remuneration equals $4,909.49
  definition unit.minimum_contribution_base equals $1,343.40
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.contribution_base = $4,909.49
  assertion unit.minimum_cap_applied = false
  assertion unit.maximum_cap_applied = false
```

```catala
#[test]
declaration scope Test_Base_At_Maximum_Cap:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Base_At_Maximum_Cap:
  # Art. 148.1: en el tope máximo exacto la base se conserva y la cota no se aplica.
  definition unit.monthly_computable_remuneration equals $4,909.50
  definition unit.minimum_contribution_base equals $1,343.40
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.contribution_base = $4,909.50
  assertion unit.minimum_cap_applied = false
  assertion unit.maximum_cap_applied = false
```

```catala
#[test]
declaration scope Test_Base_Just_Above_Maximum_Cap:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Base_Just_Above_Maximum_Cap:
  # Art. 148.1: un céntimo por encima del tope máximo y la base se acota en el tope.
  definition unit.monthly_computable_remuneration equals $4,909.51
  definition unit.minimum_contribution_base equals $1,343.40
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.contribution_base = $4,909.50
  assertion unit.minimum_cap_applied = false
  assertion unit.maximum_cap_applied = true
```

```catala
#[test]
declaration scope Test_Base_Well_Above_Maximum_Cap:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Base_Well_Above_Maximum_Cap:
  # Art. 148.1 y 148.2: el tope máximo es único para todas las actividades,
  # categorías profesionales y contingencias y se aplica igualmente en pluriempleo.
  definition unit.monthly_computable_remuneration equals $6,000.00
  definition unit.minimum_contribution_base equals $1,343.40
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.contribution_base = $4,909.50
  assertion unit.minimum_cap_applied = false
  assertion unit.maximum_cap_applied = true
```

```catala
#[test]
declaration scope Test_Base_Zero_Remuneration:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Base_Zero_Remuneration:
  # El $0 del art. 148: sin remuneración computable y con tope mínimo $0.00 no hay
  # base ni se aplica ninguna cota.
  definition unit.monthly_computable_remuneration equals $0.00
  definition unit.minimum_contribution_base equals $0.00
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.contribution_base = $0.00
  assertion unit.minimum_cap_applied = false
  assertion unit.maximum_cap_applied = false
```

```catala
#[test]
declaration scope Test_Base_Zero_Remuneration_With_Minimum:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Base_Zero_Remuneration_With_Minimum:
  # Art. 148.3: sin remuneración computable pero con tope mínimo vigente, la base es
  # el tope mínimo.
  definition unit.monthly_computable_remuneration equals $0.00
  definition unit.minimum_contribution_base equals $1,343.40
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.contribution_base = $1,343.40
  assertion unit.minimum_cap_applied = true
  assertion unit.maximum_cap_applied = false
```

```catala
#[test]
declaration scope Test_Base_First_Cent:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Base_First_Cent:
  # Frontera superior del $0: un céntimo de base que ni alcanza el tope mínimo ni
  # supera el máximo.
  definition unit.monthly_computable_remuneration equals $0.01
  definition unit.minimum_contribution_base equals $0.00
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.contribution_base = $0.01
  assertion unit.minimum_cap_applied = false
  assertion unit.maximum_cap_applied = false
```

```catala
#[test]
declaration scope Test_Base_Negative_Remuneration:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Base_Negative_Remuneration:
  # Clase `negative_money`: una remuneración computable negativa no puede restar de la
  # base; el tope mínimo del art. 148.3 la eleva a la cuantía legal.
  definition unit.monthly_computable_remuneration equals -$1,234.56
  definition unit.minimum_contribution_base equals $1,343.40
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.contribution_base = $1,343.40
  assertion unit.minimum_cap_applied = true
  assertion unit.maximum_cap_applied = false
```

## 4. Liquidación complementaria de vacaciones (art. 147.1, párrafos tercero y cuarto)

```catala
#[test]
declaration scope Test_Vacation_Zero_Days:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Vacation_Zero_Days:
  # El $0 de la liquidación: sin días devengados no hay liquidación complementaria.
  definition unit.vacation_days equals 0
  definition unit.daily_vacation_remuneration equals $50.00
  definition unit.affected_months equals 1
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.complementary_settlement_base = $0.00
```

```catala
#[test]
declaration scope Test_Vacation_First_Cent:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Vacation_First_Cent:
  # Frontera superior del $0: un día de vacaciones retribuido a un céntimo.
  definition unit.vacation_days equals 1
  definition unit.daily_vacation_remuneration equals $0.01
  definition unit.affected_months equals 1
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.complementary_settlement_base = $0.01
```

```catala
#[test]
declaration scope Test_Vacation_Settlement_Below_Cap:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Vacation_Settlement_Below_Cap:
  # Art. 147.1, párrafo tercero: «sin prorrateo alguno», treinta días a 50,00 euros son
  # 1.500,00 y no se reparten a doce meses. El tope del mes afectado no llega.
  definition unit.vacation_days equals 30
  definition unit.daily_vacation_remuneration equals $50.00
  definition unit.affected_months equals 1
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.complementary_settlement_base = $1,500.00
```

```catala
#[test]
declaration scope Test_Vacation_Settlement_Just_Below_Cap:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Vacation_Settlement_Just_Below_Cap:
  # Tope máximo del mes afectado a un céntimo por encima de la liquidación: no se acota.
  definition unit.vacation_days equals 1
  definition unit.daily_vacation_remuneration equals $4,909.49
  definition unit.affected_months equals 1
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.complementary_settlement_base = $4,909.49
```

```catala
#[test]
declaration scope Test_Vacation_Settlement_At_Cap:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Vacation_Settlement_At_Cap:
  # Liquidación exactamente en el tope máximo del mes afectado: se conserva.
  definition unit.vacation_days equals 30
  definition unit.daily_vacation_remuneration equals $163.65
  definition unit.affected_months equals 1
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.complementary_settlement_base = $4,909.50
```

```catala
#[test]
declaration scope Test_Vacation_Settlement_Just_Above_Cap:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Vacation_Settlement_Just_Above_Cap:
  # Un céntimo por encima del tope del mes afectado: la liquidación se acota.
  definition unit.vacation_days equals 1
  definition unit.daily_vacation_remuneration equals $4,909.51
  definition unit.affected_months equals 1
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.complementary_settlement_base = $4,909.50
```

```catala
#[test]
declaration scope Test_Vacation_Settlement_Above_One_Month_Cap:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Vacation_Settlement_Above_One_Month_Cap:
  # Art. 147.1, párrafo tercero: el tope es el del «mes o meses que resulten
  # afectados»; un mes se queda en 4.909,50.
  definition unit.vacation_days equals 30
  definition unit.daily_vacation_remuneration equals $200.00
  definition unit.affected_months equals 1
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.complementary_settlement_base = $4,909.50
```

```catala
#[test]
declaration scope Test_Vacation_Settlement_Within_Two_Month_Cap:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Vacation_Settlement_Within_Two_Month_Cap:
  # Art. 147.1, párrafo tercero: la liquidación puede alcanzar el mes siguiente, y
  # entonces el tope es el de los dos meses (9.819,00), que 6.000,00 no supera.
  definition unit.vacation_days equals 30
  definition unit.daily_vacation_remuneration equals $200.00
  definition unit.affected_months equals 2
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.complementary_settlement_base = $6,000.00
```

```catala
#[test]
declaration scope Test_Vacation_Zero_Affected_Months:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Vacation_Zero_Affected_Months:
  # Precondición del llamador: los meses afectados son un entero ≥ 1. Fuera de
  # contrato el scope no divide por ellos y la liquidación queda en $0.00 en lugar de
  # inventar un tope.
  definition unit.vacation_days equals 30
  definition unit.daily_vacation_remuneration equals $50.00
  definition unit.affected_months equals 0
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.complementary_settlement_base = $0.00
```

```catala
#[test]
declaration scope Test_Vacation_Negative_Days:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Vacation_Negative_Days:
  # Clase `negative_money` en la retribución diaria: una retribución negativa no resta
  # de la liquidación complementaria (ADR 003 §4.1 y §4.4).
  definition unit.vacation_days equals 10
  definition unit.daily_vacation_remuneration equals -$1,234.56
  definition unit.affected_months equals 1
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.complementary_settlement_base = $0.00
```

```catala
#[test]
declaration scope Test_Vacation_Negative_Day_Count:
  output unit scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Vacation_Negative_Day_Count:
  # Clase `negative_money` en el número de días: un cómputo de días negativo es un dato
  # fuera de dominio y la liquidación no se convierte en una minoración.
  definition unit.vacation_days equals -10
  definition unit.daily_vacation_remuneration equals $50.00
  definition unit.affected_months equals 1
  definition unit.maximum_contribution_base equals $4,909.50
  assertion unit.complementary_settlement_base = $0.00
```
