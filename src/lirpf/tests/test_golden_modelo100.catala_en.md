> Using Filing_obligation_and_modelo100
> Using State_gross_tax
> Using Fiscal_types
> Using Joint_filing

# Golden test — el ejemplo del capítulo 18 del Manual, de las rentas al resultado de la declaración

Reproduce el «Ejemplo: Deducción por doble imposición internacional» del Manual práctico de Renta 2025,
capítulo 18
(<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c18-cuota-liquida-resultante-autoliquidacion/deducciones-cuota-liquida-total/deduccion-doble-imposicion-internacional/ejemplo-deduccion-doble-imposicion-internacional.html>)
**pasando por `Filing_obligation_and_modelo100.Modelo100StateReturn`**, no por el *scope* del art. 80
invocado a mano: `test_golden_aeat.catala_en.md` §4 comprueba el reparto B.1 a B.5 con las cuotas dadas
como datos de partida, y este caso comprueba que el integrador del Modelo 100 llega a las mismas cifras
encadenando los arts. 45, 50, 62, 63.1, 66.1, 67 y 79.

El contribuyente del ejemplo es don A.B.T., de 30 años, soltero y residente en Málaga: base imponible
general de 36.000 euros con reducciones de 4.800, base imponible del ahorro de 12.000, 6.000 euros
obtenidos en el extranjero dentro de la base general con 1.100 satisfechos allí, 6.000 de rendimientos
netos del capital mobiliario y 6.000 de ganancia patrimonial en la base del ahorro con 1.080 satisfechos
en el extranjero, y deducciones de la cuota por 1.500.

Lo que publica el Manual y este caso comprueba, cifra a cifra:

| Magnitud | Manual, cap. 18 | Salida del *scope* |
| :--- | :--- | :--- |
| Cuota íntegra general (estatal + autonómica) | 6.430,25 (3.235,50 + 3.194,75) | `general_gross_tax` |
| Cuota íntegra del ahorro (estatal + autonómica) | 2.400,00 (1.200,00 + 1.200,00) | `savings_gross_tax` |
| Cuota íntegra total | 8.830,25 | `total_gross_tax` |
| Cuota líquida total | 7.330,25 | `total_net_tax_liability` |
| Deducción por rendimientos (B.5) | 889,20 | `general_income_double_taxation_deduction` |
| Deducción por ganancia patrimonial (B.5) | 996,00 | `savings_income_double_taxation_deduction` |
| Deducción por doble imposición internacional | 1.885,20 | `international_double_taxation_deduction` |
| Cuota diferencial | 5.445,05 | `final_tax_due` |

La parte estatal de las dos cuotas íntegras no es un dato del ejemplo: la calculan los arts. 62, 63.1 y
66.1 con la escala del BOE y el mínimo personal y familiar de 5.550 euros del art. 57.1, y sus dos valores
—3.235,50 y 1.200,00— son los que el Manual suma con la parte autonómica. La parte autonómica entra como
`input` con las cifras impresas: cuota íntegra 3.194,75 por las rentas generales y 1.200,00 por las del
ahorro (el art. 80.2 necesita la cuota íntegra de cada tipo de renta para repartir la cuota líquida total),
y cuota líquida 4.394,75, igual a la íntegra porque el ejemplo no aplica deducciones autonómicas.

Dos supuestos de trabajo, que el ejemplo no desglosa y que no alteran ninguna cifra publicada: las
reducciones de 4.800 euros son reducciones de la base imponible general del art. 51 (aportaciones a
sistemas de previsión social) y las deducciones de 1.500 euros son estatales del art. 68.1, de modo que la
cuota líquida estatal es 3.235,50 + 1.200,00 − 1.500,00 = 2.935,50 y la autonómica los 4.394,75 de arriba,
cuya suma es exactamente la cuota líquida total de 7.330,25 que publica el Manual.

```catala
#[test]
declaration scope Test_Golden_Modelo100_Doble_Imposicion_Internacional:
  output cuota_integra scope State_gross_tax.StateGrossTax
  output declaracion scope Filing_obligation_and_modelo100.Modelo100StateReturn

scope Test_Golden_Modelo100_Doble_Imposicion_Internacional:
  # Art. 62, 63.1 y 66.1 con las dos bases liquidables del ejemplo y el mínimo del
  # art. 57.1 de un contribuyente de 30 años. Es el mismo cálculo que hace el
  # integrador por dentro, y se pide aquí para comprobar la cuota de cada tipo de
  # renta por separado.
  definition cuota_integra.general_taxable_base equals $31,200.00
  definition cuota_integra.savings_taxable_base equals $12,000.00
  definition cuota_integra.state_personal_and_family_allowance equals $5,550.00
  definition cuota_integra.food_annuities_to_children equals $0.00
  definition cuota_integra.children_entitled_to_descendants_allowance equals false

  # Art. 45 y 46: base imponible general de 36.000 (30.000 de rendimientos del
  # trabajo y 6.000 de rendimientos del capital mobiliario obtenidos en el extranjero,
  # cuyos componentes son todos positivos) y base imponible del ahorro de 12.000
  # (6.000 de rendimientos netos y 6.000 de ganancia patrimonial).
  definition declaracion.net_employment_income equals $30,000.00
  definition declaracion.net_real_estate_income equals $0.00
  definition declaracion.net_general_movable_capital_income equals $6,000.00
  definition declaracion.business_net_income_after_reductions equals $0.00
  definition declaracion.imputed_real_estate_income equals $0.00
  definition declaracion.cfc_imputed_income equals $0.00
  definition declaracion.image_rights_imputed_income equals $0.00
  definition declaracion.tax_haven_iic_imputed_income equals $0.00
  definition declaracion.corporate_transparency_imputed_income equals $0.00
  definition declaracion.excess_related_party_income equals $0.00
  definition declaracion.general_capital_gain_or_loss equals $0.00
  definition declaracion.pending_capital_losses_from_prior_years equals $0.00
  definition declaracion.net_movable_capital_income equals $6,000.00
  definition declaracion.savings_capital_gain_or_loss equals $6,000.00
  definition declaracion.pending_movable_capital_income_loss_from_prior_years equals $0.00
  definition declaracion.pending_savings_capital_loss_from_prior_years equals $0.00

  # Arts. 50 a 55 y 84: tributación individual y reducciones de 4.800 euros de la base
  # imponible general, que son las que llevan la base liquidable general a 31.200.
  definition declaracion.filing_mode equals Individual
  definition declaracion.family_unit_modality equals NotInFamilyUnit
  definition declaracion.lives_with_parent_of_a_member_child equals false
  definition declaracion.prevision_social_reduction equals $4,800.00
  definition declaracion.disability_plan_reduction equals $0.00
  definition declaracion.protected_patrimony_reduction equals $0.00
  definition declaracion.compensatory_pension_and_alimony_reduction equals $0.00
  definition declaracion.professional_athletes_mutuality_reduction equals $0.00

  # Art. 57.1: mínimo del contribuyente de 5.550 euros, sin descendientes y sin
  # anualidades por alimentos.
  definition declaracion.state_personal_and_family_allowance equals $5,550.00
  definition declaracion.food_annuities_to_children equals $0.00
  definition declaracion.children_entitled_to_descendants_allowance equals false

  # Art. 67.1 y DA 50.ª y 58.ª: las deducciones de la cuota del ejemplo, 1.500 euros,
  # sin deducciones de las dos disposiciones adicionales.
  definition declaracion.article_68_1_and_68_6_deductions equals $1,500.00
  definition declaracion.article_68_2_to_68_5_deductions equals $0.00
  definition declaracion.energy_efficiency_housing_deduction equals $0.00
  definition declaracion.electric_vehicle_and_charging_point_deduction equals $0.00

  # Arts. 73 a 77 (Oleada 2): parte autonómica con las cifras impresas en el ejemplo,
  # estatal ya sumada por el integrador. La cuota íntegra entra por tipo de renta
  # porque el art. 80.2 reparte con ella la cuota líquida total.
  definition declaracion.regional_general_gross_tax equals $3,194.75
  definition declaracion.regional_savings_gross_tax equals $1,200.00
  definition declaracion.regional_net_tax_liability equals $4,394.75

  # Art. 80.1 a): lo satisfecho en el extranjero por las rentas de cada tipo.
  definition declaracion.foreign_tax_paid_general equals $1,100.00
  definition declaracion.foreign_tax_paid_savings equals $1,080.00

  # Art. 80.1 b) y Manual, B.3 y B.4: rentas obtenidas y gravadas en el extranjero
  # integradas en la base imponible de cada tipo y componentes positivos de esa misma
  # base imponible.
  definition declaracion.foreign_income_general equals $6,000.00
  definition declaracion.foreign_income_savings equals $6,000.00
  definition declaracion.positive_income_components_general equals $36,000.00
  definition declaracion.positive_income_components_savings equals $12,000.00

  # Art. 79, letras b) a e): ni deducciones de los arts. 91 y 92 ni retenciones,
  # ingresos a cuenta o pagos fraccionados en el ejemplo.
  definition declaracion.article_91_and_92_deductions equals $0.00
  definition declaracion.withholdings_art_99_11 equals $0.00
  definition declaracion.prior_regime_payments_on_residence_change equals $0.00
  definition declaracion.withholdings_and_payments_on_account equals $0.00

  # Arts. 81 y 81 bis: sin deducciones que minoren la cuota diferencial.
  definition declaracion.maternity_deduction_against_final_tax_due equals $0.00
  definition declaracion.large_family_and_disability_deduction_against_final_tax_due equals $0.00

  # Arts. 45, 46 y 50: las dos bases imponibles y las dos bases liquidables.
  assertion declaracion.general_tax_base = $36,000.00
  assertion declaracion.savings_tax_base = $12,000.00
  assertion declaracion.general_taxable_base = $31,200.00
  assertion declaracion.savings_taxable_base = $12,000.00
  assertion declaracion.total_taxable_base = $43,200.00

  # Arts. 62, 63.1 y 66.1: cuota íntegra estatal de cada tipo de renta, las dos que
  # el Manual suma con la autonómica. escala(31.200) - escala(5.550) = 3.762,75 -
  # 527,25 = 3.235,50, y 6.000 x 9,5 % + 6.000 x 10,5 % = 570 + 630 = 1.200.
  assertion cuota_integra.general_base_gross_tax = $3,235.50
  assertion cuota_integra.savings_base_gross_tax = $1,200.00
  assertion cuota_integra.state_gross_tax = $4,435.50
  assertion declaracion.state_gross_tax = $4,435.50

  # Art. 62 y 80.2: cuota íntegra de cada tipo de renta, estatal más autonómica, y
  # cuota íntegra total, «cuota íntegra del IRPF» del ejemplo (6.430,25 + 2.400 =
  # 8.830,25).
  assertion declaracion.general_gross_tax = $6,430.25
  assertion declaracion.savings_gross_tax = $2,400.00
  assertion declaracion.total_gross_tax = $8,830.25

  # Arts. 67 y 79: cuota líquida estatal (4.435,50 - 1.500 = 2.935,50) y cuota líquida
  # total, que es la suma de la estatal y la autonómica (2.935,50 + 4.394,75 =
  # 7.330,25).
  assertion declaracion.state_net_tax_liability_art_67 = $2,935.50
  assertion declaracion.state_net_tax_liability = $2,935.50
  assertion declaracion.total_net_tax_liability = $7,330.25

  # Art. 80.1 y 80.2 y Manual, B.1 a B.5: dos tipos medios efectivos, uno por tipo de
  # renta —17,10 % para las rentas generales (7.330,25 x 6.430,25 / 8.830,25 / 31.200,
  # truncado a dos decimales) y 16,60 % para las del ahorro—, dos partes de base
  # gravada en el extranjero —(31.200 x 6.000) / 36.000 = 5.200 y 6.000— y dos
  # deducciones: 5.200 x 17,10 % = 889,20 y 6.000 x 16,60 % = 996,00.
  assertion declaracion.general_income_double_taxation_deduction = $889.20
  assertion declaracion.savings_income_double_taxation_deduction = $996.00
  assertion declaracion.international_double_taxation_deduction = $1,885.20

  # Art. 79 y 97.1: sin otras letras ni pagos a cuenta, la cuota diferencial es
  # 7.330,25 - 1.885,20 = 5.445,05 y el resultado de la declaración coincide con ella
  # porque no se practica ninguna deducción de los arts. 81 y 81 bis.
  assertion declaracion.payments_on_account = $1,885.20
  assertion declaracion.final_tax_due = $5,445.05
  assertion declaracion.self_assessment_result = $5,445.05
```
