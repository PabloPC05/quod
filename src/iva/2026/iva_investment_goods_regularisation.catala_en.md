> Module Iva_investment_goods_regularisation
> Using Fiscal_types

# W4-IVA-11 — Regularización de deducciones por bienes de inversión: años, concepto de bien de inversión y cuantía

## Texto legal literal de la LIVA

###### Artículo 107. Regularización de deducciones por bienes de inversión.

Uno. Las cuotas deducibles por la adquisición o importación de bienes de inversión deberán regularizarse durante los cuatro años naturales siguientes a aquel en que los sujetos pasivos realicen las citadas operaciones.

No obstante, cuando la utilización efectiva o entrada en funcionamiento de los bienes se inicien con posterioridad a su adquisición o importación, la regularización se efectuará el año en que se produzcan dichas circunstancias y los cuatro siguientes.

Las regularizaciones indicadas en este apartado sólo se practicarán cuando, entre el porcentaje de deducción definitivo correspondiente a cada uno de dichos años y el que prevaleció en el año en que se soportó la repercusión, exista una diferencia superior a diez puntos.

Dos. Asimismo se aplicará la regularización a que se refiere el apartado anterior cuando los sujetos pasivos hubiesen realizado, durante el año de adquisición de los bienes de inversión, exclusivamente operaciones que originen derecho a deducción o exclusivamente operaciones que no originen tal derecho y, posteriormente, durante los años siguientes indicados en dicho apartado se modificase esta situación en los términos previstos en el apartado anterior.

Tres. Tratándose de terrenos o edificaciones, las cuotas deducibles por su adquisición deberán regularizarse durante los nueve años naturales siguientes a la correspondiente adquisición.

Sin embargo, si su utilización efectiva o entrada en funcionamiento se inician con posterioridad a su adquisición la regularización se efectuará el año en que se produzcan dichas circunstancias y los nueve años naturales siguientes.

Cuatro. La regularización de las cuotas impositivas que hubiesen sido soportadas con posterioridad a la adquisición o importación de los bienes de inversión o, en su caso, del inicio de su utilización o de su entrada en funcionamiento, deberá efectuarse al finalizar el año en que se soporten dichas cuotas con referencia a la fecha en que se hubieran producido las circunstancias indicadas y por cada uno de los años transcurridos desde entonces.

Cinco. Lo dispuesto en este artículo no será de aplicación en las operaciones a que se refiere el artículo 7, número 1.º de esta Ley, quedando el adquirente automáticamente subrogado en la posición del transmitente.

En tales casos, la porrata de deducción aplicable para practicar la regularización de deducciones de dichos bienes durante el mismo año y los que falten para terminar el período de regularización será la que corresponda al adquirente.

Seis. En los supuestos de pérdida o inutilización definitiva de los bienes de inversión, por causa no imputable al sujeto pasivo debidamente justificada, no procederá efectuar regularización alguna durante los años posteriores a aquel en que se produzca dicha circunstancia.

Siete. Los ingresos o, en su caso, deducciones complementarias resultantes de la regularización de deducciones por bienes de inversión deberán efectuarse en la declaración-liquidación correspondiente al último período de liquidación del año natural a que se refieran, salvo en el supuesto mencionado en el apartado cuatro, en el que deberá realizarse en el mismo año en que se soporten las cuotas repercutidas.


###### Artículo 108. Concepto de bienes de inversión.

Uno. A los efectos de este impuesto, se considerarán de inversión los bienes corporales, muebles, semovientes o inmuebles que, por su naturaleza y función, estén normalmente destinados a ser utilizados por un período de tiempo superior a un año como instrumentos de trabajo o medios de explotación.

Dos. No tendrán la consideración de bienes de inversión:

1.º Los accesorios y piezas de recambio adquiridos para la reparación de los bienes de inversión utilizados por el sujeto pasivo.

2.º Las ejecuciones de obra para la reparación de otros bienes de inversión.

3.º Los envases y embalajes, aunque sean susceptibles de reutilización.

4.º Las ropas utilizadas para el trabajo por los sujetos pasivos o el personal dependiente.

5.º Cualquier otro bien cuyo valor de adquisición sea inferior a quinientas mil pesetas.

###### Artículo 109. Procedimiento para practicar la regularización de deducciones por bienes de inversión.

La regularización de las deducciones a que se refiere el artículo 107 de esta Ley se realizará del siguiente modo:

1.º Conocido el porcentaje de deducción definitivamente aplicable en cada uno de los años en que deba tener lugar la regularización, se determinará el importe de la deducción que procedería si la repercusión de las cuotas se hubiese soportado en el año que se considere.

2.º Dicho importe se restará del de la deducción efectuada en el año en que tuvo lugar la repercusión.

3.º La diferencia positiva o negativa se dividirá por cinco o, tratándose de terrenos o edificaciones, por diez, y el cociente resultante será la cuantía del ingreso o de la deducción complementarios a efectuar.

## Catala

```catala-metadata
declaration enumeration IvaNonInvestmentGoodClass:
  # Art. 108.dos, números 1.º a 5.º
  -- AccessoryOrSparePartForRepair
  -- RepairWorkOnOtherInvestmentGoods
  -- PackagingEvenIfReusable
  -- WorkClothing
  -- OtherGoodUnderTheLegacyThreshold

declaration enumeration IvaRegularisationLiquidationPeriod:
  # Art. 107.siete
  -- LastPeriodOfTheNaturalYear
  -- SameYearAsQuotasSupported

declaration scope IvaInvestmentGoodConcept:
  # Art. 108.uno y 108.dos: concepto de bien de inversión.
  input asset_is_corporeal_movable_semoviente_or_immovable content boolean
  input normally_used_more_than_one_year_as_working_means content boolean
  input non_investment_good_class content optional of IvaNonInvestmentGoodClass
  input other_good_value_below_the_applicable_threshold content boolean
  output is_investment_good content boolean

declaration scope IvaInvestmentGoodsRegularisationYears:
  # Art. 107.uno, párrafo segundo, y 107.tres: años de regularización.
  input is_land_or_building content boolean
  input acquisition_year content integer
  input effective_use_or_entry_into_service_year content optional of integer
  internal first_regularisation_year content integer
  internal regularisation_year_count content integer
  output regularisation_years content integer
  output regularisation_first_year content integer
  output regularisation_last_year content integer

declaration scope IvaInvestmentGoodsRegularisationTrigger:
  # Art. 107.uno, párrafo tercero, y 107.dos: cuándo procede regularizar.
  input definitive_deduction_percentage content integer
  input percentage_applied_in_repurcusion_year content integer
  input exclusively_granting_operations_in_acquisition_year content boolean
  input exclusively_non_granting_operations_in_acquisition_year content boolean
  input situation_modified_in_a_later_year content boolean
  internal percentage_difference content integer
  output regularisation_applies content boolean
  output difference_exceeds_ten_points content boolean

declaration scope IvaInvestmentGoodsRegularisationAmount:
  # Art. 109 con el art. 107.siete: cuantía del ingreso o de la deducción
  # complementarios y periodo de liquidación en que se efectúa.
  input investment_goods_quotas_amount content money
  input definitive_deduction_percentage content integer
  input percentage_applied_in_repurcusion_year content integer
  input is_land_or_building content boolean
  input quotas_supported_after_acquisition_or_entry_into_service content boolean
  internal deduction_that_would_proceed_amount content decimal
  internal deduction_actually_practised_amount content decimal
  internal difference_amount content decimal
  internal divisor content integer
  output regularisation_amount content money
  output regularisation_amount_is_complementary_income content boolean
  output regularisation_period_of_liquidation content IvaRegularisationLiquidationPeriod

declaration scope IvaInvestmentGoodsRegularisationExclusion:
  # Art. 107.cinco y 107.seis: subrogación y pérdida o inutilización definitiva.
  input operation_under_article_7_one content boolean
  input definitive_loss_or_unusability_duly_justified content boolean
  output regularisation_required content boolean
```

```catala
scope IvaInvestmentGoodConcept:
  definition is_investment_good equals asset_is_corporeal_movable_semoviente_or_immovable and normally_used_more_than_one_year_as_working_means and (match non_investment_good_class with pattern
      -- Present content excluded_class: false
      -- Absent: not other_good_value_below_the_applicable_threshold)

scope IvaInvestmentGoodsRegularisationYears:
  definition first_regularisation_year equals match effective_use_or_entry_into_service_year with pattern
    -- Present content effective_year: effective_year
    -- Absent: acquisition_year
  definition regularisation_year_count equals if is_land_or_building then 10 else 5
  definition regularisation_years equals regularisation_year_count
  definition regularisation_first_year equals first_regularisation_year
  definition regularisation_last_year equals first_regularisation_year + regularisation_year_count - 1

scope IvaInvestmentGoodsRegularisationTrigger:
  definition percentage_difference equals if definitive_deduction_percentage >= percentage_applied_in_repurcusion_year then definitive_deduction_percentage - percentage_applied_in_repurcusion_year else percentage_applied_in_repurcusion_year - definitive_deduction_percentage
  definition difference_exceeds_ten_points equals percentage_difference > 10
  definition regularisation_applies equals difference_exceeds_ten_points or ((exclusively_granting_operations_in_acquisition_year or exclusively_non_granting_operations_in_acquisition_year) and situation_modified_in_a_later_year)

scope IvaInvestmentGoodsRegularisationAmount:
  definition divisor equals if is_land_or_building then 10 else 5
  definition deduction_that_would_proceed_amount equals (decimal of investment_goods_quotas_amount) * (decimal of definitive_deduction_percentage) / 100.0
  definition deduction_actually_practised_amount equals (decimal of investment_goods_quotas_amount) * (decimal of percentage_applied_in_repurcusion_year) / 100.0
  definition difference_amount equals (deduction_that_would_proceed_amount - deduction_actually_practised_amount) / (decimal of divisor)
  definition regularisation_amount equals $1.00 * difference_amount
  definition regularisation_amount_is_complementary_income equals difference_amount < 0.0
  definition regularisation_period_of_liquidation equals if quotas_supported_after_acquisition_or_entry_into_service then SameYearAsQuotasSupported else LastPeriodOfTheNaturalYear

scope IvaInvestmentGoodsRegularisationExclusion:
  definition regularisation_required equals not operation_under_article_7_one and not definitive_loss_or_unusability_duly_justified
```
