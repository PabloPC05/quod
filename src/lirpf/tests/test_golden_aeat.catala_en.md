> Using Filing_obligation_and_modelo100
> Using Employment_gross
> Using Employment_net
> Using Minimo_personal
> Using State_gross_tax
> Using State_deductions
> Using Fiscal_types
> Using Joint_filing
> Using Differential_deductions

# Golden tests AEAT — cadena completa de la parte estatal (Fase II, `docs/PLAN.md` §3.E, punto 5)

Cuatro casos de extremo a extremo que encadenan los módulos de la Oleada 1 y fijan **casillas
intermedias**, no solo el resultado: rendimientos del trabajo (arts. 17 a 20) → base imponible general
(arts. 45 a 49) → base liquidable general (arts. 50 a 55) → cuota íntegra estatal (arts. 56.2 y 62 a 66)
→ cuota líquida estatal (art. 67) → cuota diferencial (art. 79). El cuarto caso entra directamente en la
deducción por doble imposición internacional (art. 80) porque su reparto de la cuota líquida total por
tipos de renta se comprueba con dos invocaciones del *scope*, no con la cadena del Modelo 100.

Ninguna cifra esperada se ha calculado aquí. Todas proceden de ejemplos numéricos del **Manual
práctico de Renta 2025 de la AEAT** (ejercicio 2025) y están localizadas en el apartado que se cita en
cada caso y en el JSON correspondiente de `tests/golden_aeat/`:

1. `aeat_caso_practico_trabajo.json` — capítulo 3, «Caso práctico»,
   <https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c03-rendimientos-trabajo/caso-practico.html>.
2. `aeat_cuota_integra_estatal.json` — capítulo 15, «Ejemplo práctico: cálculo de las cuotas íntegras
   estatal y autonómica»,
   <https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c15-calculo-impuesto-determinacion-cuotas-integras/ejemplo-practico-calculo-cuotas-integras-autonomica.html>.
3. `aeat_minimo_personal_familiar.json` — capítulo 14, «Ejemplos prácticos», ejemplo 3, y
   «Cuadro-resumen del mínimo personal, por descendientes, por ascendientes y por discapacidad»,
   <https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c14-adecuacion-impuesto-circunstancias-personales/ejemplos-practicos/ejemplo-3.html>.
4. `aeat_doble_imposicion_internacional.json` — capítulo 18, «Ejemplo: Deducción por doble imposición
   internacional»,
   <https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c18-cuota-liquida-resultante-autoliquidacion/deducciones-cuota-liquida-total/deduccion-doble-imposicion-internacional/ejemplo-deduccion-doble-imposicion-internacional.html>.

El ejercicio modelado es **2026** y los ejemplos son de 2025. Antes de usarlos se ha comprobado,
parámetro a parámetro, que los tramos de los arts. 63.1 y 66.1, la reducción del art. 20, los gastos del
art. 19.2.f) y los mínimos de los arts. 57 a 60 son idénticos en el texto fijado en
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`; el detalle está en
`source_parameters_checked_against_2026_text` de cada JSON y ninguno de los preceptos usados figura
entre los que tienen reforma con efectos 1-1-2027 (`sources/README.md`).

Las aserciones marcadas «derivado» en los JSON son sumas o identidades de cifras impresas en el mismo
ejemplo (cuota íntegra estatal = cuota de la base general + cuota de la base del ahorro; base
liquidable = base imponible cuando el ejemplo no aplica reducciones de los arts. 50 a 55; cuota cero
cuando la base coincide con el mínimo). No son cifras publicadas por la AEAT y así se declaran.

## 1. Caso práctico de rendimientos del trabajo (capítulo 3 del Manual)

Don L.M.H., con discapacidad del 33 por 100, fue despedido improcedentemente el 12-03-2025. El
certificado de retenciones da 10.100 euros de retribuciones ordinarias y 75.000 de indemnización, de la
que 64.800 están exentas por el art. 7.e) y 10.200 sujetas con la reducción del 30 por 100 del art. 18.2;
las cotizaciones a la Seguridad Social son 3.600 y las rentas no exentas distintas de las del trabajo,
5.500. El Manual llega al rendimiento neto reducido de 838 euros, que es la base imponible general
(arts. 45 y 48) porque el ejemplo no tiene otras rentas ni reducciones de los arts. 50 a 55.

El ejemplo termina ahí y no publica ninguna cuota: el test ejecuta la cadena hasta el final, pero no
compara ninguna casilla de cuota contra la AEAT. Los ceros que se afirman son los del art. 56.2 (el
mínimo de 5.550 supera la base de 838, así que esta no aporta cuota y el resto del mínimo no cabe en una
base del ahorro de cero).

```catala
#[test]
declaration scope Test_Golden_Aeat_Caso_Practico_Trabajo:
  output bruto scope Employment_gross.GrossEmploymentIncome
  output reduccion_18_2 scope Employment_gross.IrregularWorkReduction
  output gastos scope Employment_net.DeductibleEmploymentExpenses
  output reduccion_20 scope Employment_net.EmploymentIncomeReduction
  output neto scope Employment_net.NetEmploymentIncome
  output declaracion scope Filing_obligation_and_modelo100.Modelo100StateReturn

scope Test_Golden_Aeat_Caso_Practico_Trabajo:
  # Art. 17.1: retribuciones dinerarias. 10.100 de retribuciones ordinarias más 10.200 de exceso de la
  # indemnización sobre la cuantía obligatoria; la parte exenta del art. 7.e) (64.800) no es rendimiento.
  definition bruto.monetary_compensations equals $20,300.00
  definition bruto.taxable_travel_and_subsistence_allowances equals $0.00
  definition bruto.reclassified_as_business_income equals false
  definition bruto.in_kind_income equals $0.00

  # Art. 18.2: 30 por 100 sobre el exceso no exento de la indemnización, con período de generación
  # superior a dos años e imputación en un único período impositivo.
  definition reduccion_18_2.gross_amount equals $10,200.00
  definition reduccion_18_2.generation_period_over_two_years equals true
  definition reduccion_18_2.notoriously_irregular_in_time equals false
  definition reduccion_18_2.imputed_in_single_tax_period equals true
  definition reduccion_18_2.paid_as_income_stream equals false
  definition reduccion_18_2.article_17_2_a_benefit equals false
  definition reduccion_18_2.reduction_applied_in_previous_five_tax_periods equals false
  definition reduccion_18_2.derives_from_termination_of_employment_or_mercantile_relationship equals true
  definition reduccion_18_2.is_article_17_2_a_1_or_2_benefit equals false
  definition reduccion_18_2.received_in_capital_form equals false
  definition reduccion_18_2.more_than_two_years_since_first_contribution equals false
  definition reduccion_18_2.invalidity_benefit equals false
  definition reduccion_18_2.employer_contributions_imputed_reducing_tax_base equals false

  # Art. 19.2: el Manual calcula el límite del apartado f) y el rendimiento neto del art. 20 sobre los
  # 17.240 euros de «total ingresos computables» (20.300 - 3.060 de reducción del art. 18.2). La
  # reducción entra por el contrato W1-02 → W1-03: el *scope* la descuenta del rendimiento íntegro.
  definition gastos.gross_employment_income equals $20,300.00
  definition gastos.irregular_work_reduction equals reduccion_18_2.irregular_work_reduction
  definition gastos.social_security_contributions equals $3,600.00
  definition gastos.passive_rights_deductions equals $0.00
  definition gastos.orphan_school_contributions equals $0.00
  definition gastos.union_fees equals $0.00
  definition gastos.professional_college_fees equals $0.00
  definition gastos.legal_defence_expenses equals $0.00
  definition gastos.disability_level equals Between33And65
  definition gastos.active_worker equals true
  definition gastos.requires_assistance_or_reduced_mobility equals false
  definition gastos.unemployed_registered_at_employment_office equals false
  definition gastos.relocation_requires_change_of_residence equals false
  definition gastos.relocation_period_offset equals Absent

  # Art. 20: rentas distintas de las del trabajo de 5.500 euros, por debajo del límite de 6.500.
  definition reduccion_20.gross_employment_income equals $20,300.00
  definition reduccion_20.irregular_work_reduction equals reduccion_18_2.irregular_work_reduction
  definition reduccion_20.expenses_excluding_other_expenses equals $3,600.00
  definition reduccion_20.non_employment_income_excluding_exempt equals $5,500.00

  # Arts. 19.1 y 20: rendimiento neto y saldo no negativo.
  definition neto.gross_employment_income equals $20,300.00
  definition neto.irregular_work_reduction equals reduccion_18_2.irregular_work_reduction
  definition neto.deductible_employment_expenses equals $9,100.00
  definition neto.employment_income_reduction equals $7,302.00

  # Art. 56.2: mínimo general del art. 57.1 (el ejemplo no lo cuantifica para don L.M.H.); base
  # imponible general = rendimiento neto reducido del trabajo, sin otras rentas ni reducciones.
  definition declaracion.net_employment_income equals $838.00
  definition declaracion.net_real_estate_income equals $0.00
  definition declaracion.net_general_movable_capital_income equals $0.00
  definition declaracion.business_net_income_after_reductions equals $0.00
  definition declaracion.imputed_real_estate_income equals $0.00
  definition declaracion.cfc_imputed_income equals $0.00
  definition declaracion.image_rights_imputed_income equals $0.00
  definition declaracion.tax_haven_iic_imputed_income equals $0.00
  definition declaracion.corporate_transparency_imputed_income equals $0.00
  definition declaracion.excess_related_party_income equals $0.00
  definition declaracion.general_capital_gain_or_loss equals $0.00
  definition declaracion.pending_capital_losses_from_prior_years equals $0.00
  definition declaracion.net_movable_capital_income equals $0.00
  definition declaracion.savings_capital_gain_or_loss equals $0.00
  definition declaracion.pending_movable_capital_income_loss_from_prior_years equals $0.00
  definition declaracion.pending_savings_capital_loss_from_prior_years equals $0.00
  definition declaracion.filing_mode equals Individual
  definition declaracion.family_unit_modality equals NotInFamilyUnit
  definition declaracion.lives_with_parent_of_a_member_child equals false
  definition declaracion.prevision_social_reduction equals $0.00
  definition declaracion.disability_plan_reduction equals $0.00
  definition declaracion.protected_patrimony_reduction equals $0.00
  definition declaracion.compensatory_pension_and_alimony_reduction equals $0.00
  definition declaracion.professional_athletes_mutuality_reduction equals $0.00
  definition declaracion.state_personal_and_family_allowance equals $5,550.00
  definition declaracion.food_annuities_to_children equals $0.00
  definition declaracion.children_entitled_to_descendants_allowance equals false
  definition declaracion.article_68_1_and_68_6_deductions equals $0.00
  definition declaracion.article_68_2_to_68_5_deductions equals $0.00
  definition declaracion.energy_efficiency_housing_deduction equals $0.00
  definition declaracion.electric_vehicle_and_charging_point_deduction equals $0.00
  definition declaracion.regional_general_gross_tax equals $0.00
  definition declaracion.regional_savings_gross_tax equals $0.00
  definition declaracion.regional_net_tax_liability equals $0.00
  definition declaracion.foreign_tax_paid_general equals $0.00
  definition declaracion.foreign_tax_paid_savings equals $0.00
  definition declaracion.foreign_income_general equals $0.00
  definition declaracion.foreign_income_savings equals $0.00
  definition declaracion.positive_income_components_general equals $838.00
  definition declaracion.positive_income_components_savings equals $0.00
  definition declaracion.article_91_and_92_deductions equals $0.00
  definition declaracion.withholdings_art_99_11 equals $0.00
  definition declaracion.prior_regime_payments_on_residence_change equals $0.00
  definition declaracion.withholdings_and_payments_on_account equals $0.00
  definition declaracion.maternity_deduction_against_final_tax_due equals $0.00
  definition declaracion.large_family_and_disability_deduction_against_final_tax_due equals $0.00

  # Cifras del ejemplo de la AEAT (capítulo 3, «Caso práctico», apartado 3 y notas (1) a (3)).
  assertion bruto.gross_employment_income = $20,300.00
  assertion reduccion_18_2.irregular_work_reduction = $3,060.00
  assertion gastos.expenses_excluding_other_expenses = $3,600.00
  assertion gastos.other_deductible_expenses = $5,500.00
  assertion reduccion_20.employment_income_reduction = $7,302.00
  assertion neto.net_employment_income = $838.00

  # Suma de dos cifras impresas (3.600 + 5.500) y magnitudes internas del mismo ejemplo: 17.240 y 8.140.
  assertion gastos.deductible_employment_expenses = $9,100.00

  # Identidades: única renta del ejemplo y sin reducciones de los arts. 50 a 55.
  assertion declaracion.general_tax_base = $838.00
  assertion declaracion.general_taxable_base = $838.00
  assertion declaracion.savings_taxable_base = $0.00

  # Art. 56.2 y art. 63.1 con base igual al mínimo: cuota cero (derivado, no cifra de la AEAT).
  assertion declaracion.state_gross_tax = $0.00
  assertion declaracion.state_net_tax_liability = $0.00
  assertion declaracion.final_tax_due = $0.00
```

## 2. Cuota íntegra estatal de un contribuyente con base general y del ahorro (capítulo 15 del Manual)

Don A.B.C. tiene una base liquidable general de 23.900 euros y una base liquidable del ahorro de 2.800,
con un mínimo personal y familiar de 5.550. El Manual aplica la escala del art. 63.1 a la base
(2.112,75 hasta 20.200 y 3.700 al 15 por 100 = 2.667,75), la vuelve a aplicar a los 5.550 del mínimo
(527,25) y obtiene una cuota íntegra general estatal de 2.140,50; el gravamen estatal del ahorro es
2.800 × 9,50 por 100 = 266 y la cuota íntegra estatal, 2.406,50.

La cuota íntegra autonómica del ejemplo (2.360,64) entra como cuota líquida autonómica, porque el
ejemplo no aplica deducciones autonómicas: la parte autonómica es materia de la Oleada 2 y el módulo la
recibe como `input`. Los importes de cuota líquida total y de cuota diferencial son por tanto sumas de
dos cifras impresas.

```catala
#[test]
declaration scope Test_Golden_Aeat_Cuota_Integra_Estatal:
  output escala_general scope State_gross_tax.StateGeneralScale
  output escala_ahorro scope State_gross_tax.StateSavingsScale
  output cuota_integra scope State_gross_tax.StateGrossTax
  output cuota_liquida scope State_deductions.StateNetTaxLiability
  output declaracion scope Filing_obligation_and_modelo100.Modelo100StateReturn

scope Test_Golden_Aeat_Cuota_Integra_Estatal:
  # Art. 63.1: escala general estatal sobre la base liquidable general.
  definition escala_general.general_taxable_base equals $23,900.00
  definition escala_general.state_personal_and_family_allowance equals $5,550.00
  definition escala_general.minimum_in_general_base equals $5,550.00
  definition escala_general.food_annuities_to_children equals $0.00
  definition escala_general.children_entitled_to_descendants_allowance equals false

  # Art. 66.1: escala del ahorro sin parte del mínimo en esa base (art. 56.2, párrafo primero).
  definition escala_ahorro.savings_taxable_base equals $2,800.00
  definition escala_ahorro.minimum_in_savings_base equals $0.00

  # Art. 56.2 y art. 62.
  definition cuota_integra.general_taxable_base equals $23,900.00
  definition cuota_integra.savings_taxable_base equals $2,800.00
  definition cuota_integra.state_personal_and_family_allowance equals $5,550.00
  definition cuota_integra.food_annuities_to_children equals $0.00
  definition cuota_integra.children_entitled_to_descendants_allowance equals false

  # Art. 67.1 sin deducciones de los arts. 68 a 70, DA 50.ª y DA 58.ª.
  definition cuota_liquida.state_gross_tax equals $2,406.50
  definition cuota_liquida.article_68_1_and_68_6_deductions equals $0.00
  definition cuota_liquida.article_68_2_to_68_5_deductions equals $0.00
  definition cuota_liquida.energy_efficiency_housing_deduction equals $0.00
  definition cuota_liquida.electric_vehicle_and_charging_point_deduction equals $0.00

  # Arts. 45 a 49 y 67 a 79: la cadena completa con las dos bases del ejemplo.
  definition declaracion.net_employment_income equals $23,900.00
  definition declaracion.net_real_estate_income equals $0.00
  definition declaracion.net_general_movable_capital_income equals $0.00
  definition declaracion.business_net_income_after_reductions equals $0.00
  definition declaracion.imputed_real_estate_income equals $0.00
  definition declaracion.cfc_imputed_income equals $0.00
  definition declaracion.image_rights_imputed_income equals $0.00
  definition declaracion.tax_haven_iic_imputed_income equals $0.00
  definition declaracion.corporate_transparency_imputed_income equals $0.00
  definition declaracion.excess_related_party_income equals $0.00
  definition declaracion.general_capital_gain_or_loss equals $0.00
  definition declaracion.pending_capital_losses_from_prior_years equals $0.00
  definition declaracion.net_movable_capital_income equals $2,800.00
  definition declaracion.savings_capital_gain_or_loss equals $0.00
  definition declaracion.pending_movable_capital_income_loss_from_prior_years equals $0.00
  definition declaracion.pending_savings_capital_loss_from_prior_years equals $0.00
  definition declaracion.filing_mode equals Individual
  definition declaracion.family_unit_modality equals NotInFamilyUnit
  definition declaracion.lives_with_parent_of_a_member_child equals false
  definition declaracion.prevision_social_reduction equals $0.00
  definition declaracion.disability_plan_reduction equals $0.00
  definition declaracion.protected_patrimony_reduction equals $0.00
  definition declaracion.compensatory_pension_and_alimony_reduction equals $0.00
  definition declaracion.professional_athletes_mutuality_reduction equals $0.00
  definition declaracion.state_personal_and_family_allowance equals $5,550.00
  definition declaracion.food_annuities_to_children equals $0.00
  definition declaracion.children_entitled_to_descendants_allowance equals false
  definition declaracion.article_68_1_and_68_6_deductions equals $0.00
  definition declaracion.article_68_2_to_68_5_deductions equals $0.00
  definition declaracion.energy_efficiency_housing_deduction equals $0.00
  definition declaracion.electric_vehicle_and_charging_point_deduction equals $0.00
  definition declaracion.regional_general_gross_tax equals $2,360.64
  definition declaracion.regional_savings_gross_tax equals $0.00
  definition declaracion.regional_net_tax_liability equals $2,360.64
  definition declaracion.foreign_tax_paid_general equals $0.00
  definition declaracion.foreign_tax_paid_savings equals $0.00
  definition declaracion.foreign_income_general equals $0.00
  definition declaracion.foreign_income_savings equals $0.00
  definition declaracion.positive_income_components_general equals $23,900.00
  definition declaracion.positive_income_components_savings equals $2,800.00
  definition declaracion.article_91_and_92_deductions equals $0.00
  definition declaracion.withholdings_art_99_11 equals $0.00
  definition declaracion.prior_regime_payments_on_residence_change equals $0.00
  definition declaracion.withholdings_and_payments_on_account equals $0.00
  definition declaracion.maternity_deduction_against_final_tax_due equals $0.00
  definition declaracion.large_family_and_disability_deduction_against_final_tax_due equals $0.00

  # Cifras del ejemplo de la AEAT (capítulo 15, «Ejemplo práctico…», apartados 1 a 5).
  assertion escala_general.general_base_gross_tax = $2,140.50
  assertion escala_ahorro.savings_base_gross_tax = $266.00
  assertion cuota_integra.minimum_in_general_base = $5,550.00
  assertion cuota_integra.minimum_in_savings_base = $0.00
  assertion cuota_integra.state_gross_tax = $2,406.50
  assertion cuota_liquida.state_net_tax_liability = $2,406.50
  assertion declaracion.general_tax_base = $23,900.00
  assertion declaracion.savings_tax_base = $2,800.00
  assertion declaracion.general_taxable_base = $23,900.00
  assertion declaracion.savings_taxable_base = $2,800.00
  assertion declaracion.state_gross_tax = $2,406.50

  # Sumas de cifras impresas: 2.406,50 + 2.360,64 de cuota líquida total y sin pagos a cuenta.
  assertion declaracion.total_net_tax_liability = $4,767.14
  assertion declaracion.final_tax_due = $4,767.14
  assertion declaracion.self_assessment_result = $4,767.14
```

## 3. Mínimo personal y familiar con 65 años cumplidos (capítulo 14 del Manual, ejemplo 3)

El matrimonio del ejemplo 3 de la AEAT, en tributación conjunta: el marido tiene 67 años y la mujer 65.
La Administración aplica el incremento de 1.150 euros a **los dos**, de modo que el total del mínimo del
contribuyente es 7.850. Con los descendientes (16.400), el ascendiente de 95 años (2.550, es decir
1.150 + 1.400) y la discapacidad (27.000), el mínimo personal y familiar es 53.800.

El caso valida el criterio del `docs/ADR/002-umbrales-de-edad.md` con una cifra de la AEAT: «edad
superior a 65 años» se aplica a los 65 años cumplidos, no a los 66. Para ejecutar la cadena se toma una
base imponible general igual al mínimo (supuesto de trabajo, no cifra del ejemplo): el art. 56.2 lleva
todo el mínimo a la base general y el art. 63.1 anula la cuota porque aplica la misma escala al mismo
importe.

```catala
#[test]
declaration scope Test_Golden_Aeat_Minimo_Personal_Familiar:
  output minimo_contribuyente scope Minimo_personal.TaxpayerPersonalAllowance
  output minimo_familiar scope Minimo_personal.TotalPersonalAndFamilyAllowance
  output cuota_integra scope State_gross_tax.StateGrossTax
  output declaracion scope Filing_obligation_and_modelo100.Modelo100StateReturn

scope Test_Golden_Aeat_Minimo_Personal_Familiar:
  # Art. 57.2 y art. 61.3.ª: contribuyente que cumple 65 años dentro del ejercicio y los tiene
  # cumplidos a la fecha de devengo. La mujer del ejemplo 3 tiene 65 años y recibe el incremento.
  definition minimo_contribuyente.taxpayer_birth_date equals |1961-03-20|
  definition minimo_contribuyente.accrual_date equals |2026-12-31|

  # Art. 56.3: los cuatro mínimos del ejemplo 3, tal como los cuantifica la AEAT.
  definition minimo_familiar.taxpayer_personal_allowance equals $7,850.00
  definition minimo_familiar.descendants_allowance equals $16,400.00
  definition minimo_familiar.ascendants_allowance equals $2,550.00
  definition minimo_familiar.disability_allowance equals $27,000.00
  definition minimo_familiar.regional_allowance_adjustment equals $0.00

  # Arts. 56.2, 62 y 63.1 con base liquidable general igual al mínimo.
  definition cuota_integra.general_taxable_base equals $53,800.00
  definition cuota_integra.savings_taxable_base equals $0.00
  definition cuota_integra.state_personal_and_family_allowance equals $53,800.00
  definition cuota_integra.food_annuities_to_children equals $0.00
  definition cuota_integra.children_entitled_to_descendants_allowance equals true

  # Art. 79 sin parte autonómica, sin deducciones y sin pagos a cuenta. La base imponible general es el
  # mínimo del ejemplo más la reducción por tributación conjunta de 3.400 euros del art. 84.2.3.º
  # (nota (2) del ejemplo), de modo que la base liquidable general coincide con el mínimo (53.800).
  definition declaracion.net_employment_income equals $57,200.00
  definition declaracion.net_real_estate_income equals $0.00
  definition declaracion.net_general_movable_capital_income equals $0.00
  definition declaracion.business_net_income_after_reductions equals $0.00
  definition declaracion.imputed_real_estate_income equals $0.00
  definition declaracion.cfc_imputed_income equals $0.00
  definition declaracion.image_rights_imputed_income equals $0.00
  definition declaracion.tax_haven_iic_imputed_income equals $0.00
  definition declaracion.corporate_transparency_imputed_income equals $0.00
  definition declaracion.excess_related_party_income equals $0.00
  definition declaracion.general_capital_gain_or_loss equals $0.00
  definition declaracion.pending_capital_losses_from_prior_years equals $0.00
  definition declaracion.net_movable_capital_income equals $0.00
  definition declaracion.savings_capital_gain_or_loss equals $0.00
  definition declaracion.pending_movable_capital_income_loss_from_prior_years equals $0.00
  definition declaracion.pending_savings_capital_loss_from_prior_years equals $0.00
  definition declaracion.filing_mode equals Joint
  definition declaracion.family_unit_modality equals SpousesModality
  definition declaracion.lives_with_parent_of_a_member_child equals false
  definition declaracion.prevision_social_reduction equals $0.00
  definition declaracion.disability_plan_reduction equals $0.00
  definition declaracion.protected_patrimony_reduction equals $0.00
  definition declaracion.compensatory_pension_and_alimony_reduction equals $0.00
  definition declaracion.professional_athletes_mutuality_reduction equals $0.00
  definition declaracion.state_personal_and_family_allowance equals $53,800.00
  definition declaracion.food_annuities_to_children equals $0.00
  definition declaracion.children_entitled_to_descendants_allowance equals true
  definition declaracion.article_68_1_and_68_6_deductions equals $0.00
  definition declaracion.article_68_2_to_68_5_deductions equals $0.00
  definition declaracion.energy_efficiency_housing_deduction equals $0.00
  definition declaracion.electric_vehicle_and_charging_point_deduction equals $0.00
  definition declaracion.regional_general_gross_tax equals $0.00
  definition declaracion.regional_savings_gross_tax equals $0.00
  definition declaracion.regional_net_tax_liability equals $0.00
  definition declaracion.foreign_tax_paid_general equals $0.00
  definition declaracion.foreign_tax_paid_savings equals $0.00
  definition declaracion.foreign_income_general equals $0.00
  definition declaracion.foreign_income_savings equals $0.00
  definition declaracion.positive_income_components_general equals $57,200.00
  definition declaracion.positive_income_components_savings equals $0.00
  definition declaracion.article_91_and_92_deductions equals $0.00
  definition declaracion.withholdings_art_99_11 equals $0.00
  definition declaracion.prior_regime_payments_on_residence_change equals $0.00
  definition declaracion.withholdings_and_payments_on_account equals $0.00
  definition declaracion.maternity_deduction_against_final_tax_due equals $0.00
  definition declaracion.large_family_and_disability_deduction_against_final_tax_due equals $0.00

  # Cifras del ejemplo 3 de la AEAT: 5.550 + 1.150 por los 65 años de la mujer = 6.700 de mínimo del
  # contribuyente, y 53.800 del total del mínimo personal y familiar.
  assertion minimo_contribuyente.taxpayer_personal_allowance = $6,700.00
  assertion minimo_familiar.state_personal_and_family_allowance = $53,800.00

  # Art. 56.2 con base igual al mínimo: todo el mínimo en la base general y cuota cero (derivado).
  assertion cuota_integra.minimum_in_general_base = $53,800.00
  assertion cuota_integra.minimum_in_savings_base = $0.00
  assertion cuota_integra.state_gross_tax = $0.00
  assertion declaracion.general_tax_base = $57,200.00
  assertion declaracion.general_taxable_base = $53,800.00
  assertion declaracion.state_gross_tax = $0.00
  assertion declaracion.final_tax_due = $0.00
```

## 4. Deducción por doble imposición internacional (capítulo 18 del Manual)

Don A.B.T., 30 años, soltero y residente en Málaga, declara en el ejercicio 2025 una base imponible
general de 36.000 euros, con reducciones de 4.800, y una base imponible del ahorro de 12.000. Dentro de la
base general, cuyos componentes son todos positivos, hay 6.000 euros obtenidos en el extranjero con 1.100
satisfechos allí; en la base del ahorro hay 6.000 de rendimientos netos del capital mobiliario y 6.000 de
ganancia patrimonial, por la que se han satisfecho 1.080 en el extranjero. Las deducciones de la cuota
suman 1.500.

La cadena de cuotas de este ejemplo —escalas general y del ahorro, mínimo personal del art. 56.2— ya está
cubierta por los casos 2 y 3 de este fichero y por `State_gross_tax`, y sus cifras se dan por reproducidas
aquí como datos de partida: cuota íntegra general 6.430,25 (estatal 3.235,50 + autonómica 3.194,75), cuota
íntegra del ahorro 2.400 (1.200 + 1.200), cuota íntegra total 8.830,25 y cuota líquida total 7.330,25.

Lo que se comprueba es el reparto que el Manual hace en B.1 a B.5, con una invocación por tipo de renta
(nota 4 de `Differential_deductions`): el tipo medio efectivo del art. 80.2 es la cuota líquida total
multiplicada por la proporción de la cuota íntegra del tipo de renta sobre la cuota íntegra total y
dividida por la base liquidable de ese tipo; la parte de base gravada en el extranjero es la reducción
proporcional de B.3 —(31.200 × 6.000) ÷ 36.000 = 5.200 para la general— y para el ahorro coincide con la
renta extranjera porque todos sus componentes son positivos y no hay reducciones (B.4); y la deducción es
la menor de las dos cantidades en cada tipo de renta: 889,20 por los rendimientos y 996 por la ganancia
patrimonial, 1.885,20 en total.

El tipo publicado en B.1 es `17,10 %` y el cociente exacto es 17,1087… %: el Manual trunca a dos decimales
y no redondea (ADR 003 §3.e.1 y §3.e.6). Este caso es la prueba de ese criterio.

```catala
#[test]
declaration scope Test_Golden_Aeat_Doble_Imposicion_Internacional:
  output general scope Differential_deductions.InternationalDoubleTaxation
  output ahorro scope Differential_deductions.InternationalDoubleTaxation

scope Test_Golden_Aeat_Doble_Imposicion_Internacional:
  # Art. 80.2 y Manual, B.1: tipo medio efectivo de las rentas generales.
  # [7.330,25 x (6.430,25 / 8.830,25)] / 31.200 x 100 = 17,1087... %, que el Manual
  # publica truncado a dos decimales como 17,10 % (fracción 0,1710).
  definition general.foreign_tax_paid equals $1,100.00
  definition general.net_tax_liability equals $7,330.25
  definition general.total_gross_tax equals $8,830.25
  definition general.income_type_gross_tax equals $6,430.25
  definition general.taxable_base equals $31,200.00
  definition general.positive_income_components equals $36,000.00
  definition general.foreign_income equals $6,000.00

  # Art. 80.2 y Manual, B.2: tipo medio efectivo de las rentas del ahorro.
  # [7.330,25 x (2.400 / 8.830,25)] / 12.000 x 100 = 16,6026... % => 16,60 %.
  definition ahorro.foreign_tax_paid equals $1,080.00
  definition ahorro.net_tax_liability equals $7,330.25
  definition ahorro.total_gross_tax equals $8,830.25
  definition ahorro.income_type_gross_tax equals $2,400.00
  definition ahorro.taxable_base equals $12,000.00
  definition ahorro.positive_income_components equals $12,000.00
  definition ahorro.foreign_income equals $6,000.00

  # B.1 y B.2: los dos tipos publicados, como fracciones de cuatro decimales
  # (ADR 003 §3.e.2).
  assertion general.effective_average_tax_rate = Present content 0.171
  assertion ahorro.effective_average_tax_rate = Present content 0.166

  # B.3: (31.200 x 6.000) / 36.000 = 5.200. B.4: 6.000, la renta extranjera del
  # ahorro, porque todos sus componentes son positivos y no hay reducciones.
  assertion general.foreign_taxed_taxable_base = $5,200.00
  assertion ahorro.foreign_taxed_taxable_base = $6,000.00

  # B.5: 5.200 x 17,10 % = 889,20 y 6.000 x 16,60 % = 996. El impuesto satisfecho en
  # el extranjero (1.100 y 1.080) es mayor en los dos casos, así que la letra b) es
  # la menor de las cantidades y la deducción coincide con el límite.
  assertion general.effective_rate_limit = $889.20
  assertion ahorro.effective_rate_limit = $996.00
  assertion general.international_double_taxation_deduction = $889.20
  assertion ahorro.international_double_taxation_deduction = $996.00

  # Importe de la deducción por doble imposición internacional: «Por rendimientos
  # (889,20) + Por ganancia patrimonial (996) = 1.885,20».
  assertion general.international_double_taxation_deduction
    + ahorro.international_double_taxation_deduction = $1,885.20
```

## 5. Ejemplo localizado que no se ha convertido en caso

El caso del capítulo 18, «Ejemplo 3: trabajadora con pensión inferior a 6.500 euros»
(<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c18-cuota-liquida-resultante-autoliquidacion/deducciones-cuota-liquida-total/deduccion-obtencion-rendimientos-trabajo/ejemplos-deduccion-obtencion-rendimientos-trabajo/ejemplo-3-trabajadora-pension-inferior-euros.html>)
se ha leído y descartado como caso. Es el único caso localizado de contribuyente que cumple 65 años
**dentro del ejercicio** (agosto de 2025), pero cuantifica la deducción de la disposición adicional 61.ª
LIRPF, que no está modelada en `src/lirpf/2026/`, y no publica el mínimo ni ninguna cuota de la cadena.
