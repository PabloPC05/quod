> Using Galicia_isd_ordinary_liquidation
> Using Isd_transfer_and_taxable_event
> Using Isd_state_tariff_and_tax

# Tests — adaptador de la liquidación ordinaria de la donación (calificación → base → cuota)

Casos **sintéticos**, inventados y sin datos personales: no son liquidaciones reales ni se presentan
ante la AEAT. Cada valor esperado está calculado a mano desde el articulado que invocan los *scope*
encadenados —ISD arts. 3.1, 3.2, 5.b), 9.1.b), 20, 21 y 22; CC arts. 618, 619 y 623; Decreto
Legislativo 1/2011 de Galicia, arts. 9 y 10— y desde las tablas transcritas en
`Isd_state_tariff_and_tax`, `Galicia_isd_tariff` y `Galicia_isd_multiplier_coefficient`. El
adaptador no crea preceptos: se prueba que **calcula** la naturaleza de la entrega con
`IsdTransferClassification`, que distingue no sujeto de indeterminado, que elige **una sola** tarifa
y **un solo** coeficiente —decididos por separado— y que no publica importes si no hay liquidación
determinada (`ADR 042` §1.3 y §2.4).

Umbral del adaptador: `$0` sobre la base imponible, que es la frontera de la escala y de la magnitud
(`$0`, `$0.01` y un importe negativo fuera de dominio, `ADR 003` §4.4).

## 1. Donación sujeta con escala y coeficiente gallegos (art. 9.b y art. 10)

```catala
#[test]
declaration scope Test_Adapter_Donacion_Gallega_Escala_Y_Coeficiente_Autonomicos:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Donacion_Gallega_Escala_Y_Coeficiente_Autonomicos:
  # Hechos: donatario persona física, naturaleza lucrativa «inter vivos» acreditada, sin
  # presunciones del art. 4, donación en escritura pública, grupo II, patrimonio preexistente $0,
  # base imponible $100,000.00 y ninguna reducción.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Determined
  assertion result.transfer_nature = LucrativeInterVivos
  # Art. 9.1.b): $100,000.00 − $0.00 − $0.00. Sin reducciones, la liquidable coincide (art. 20.5).
  assertion result.taxable_base = Present content $100,000.00
  assertion result.taxable_base_after_reductions = Present content $100,000.00
  # Art. 21.1 y art. 9.b) gallego: $100,000.00 × 5 % = $5,000.00.
  assertion result.tariff_origin = Present content GaliciaRegionalTariff
  assertion result.gross_tax = Present content $5,000.00
  # Art. 10 gallego: grupo II con patrimonio preexistente de $0 → coeficiente 1.
  assertion result.multiplier_coefficient = Present content 1.0
  assertion result.tax_liability = Present content $5,000.00
```

## 2. Escala estatal y coeficiente estatal (arts. 21.2 y 22.2): una sola tarifa y un solo coeficiente

```catala
#[test]
declaration scope Test_Adapter_Escala_Y_Coeficiente_Estatales:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Escala_Y_Coeficiente_Estatales:
  # Los mismos hechos que el caso 1 con dos variables distintas: la Comunidad no ha aprobado ni la
  # escala ni el coeficiente, de modo que rigen la escala del art. 21.2 y la tabla del art. 22.2.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals false
  definition result.regional_coefficients_approved equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Determined
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.tariff_origin = Present content StateTariff
  # Art. 21.2: 9,166.06 del tramo hasta 79.880,52 más 20.119,48 × 16,15 % = 3.249,30 → 12.415,36.
  # No se suma la cuota gallega del caso 1: la suma de las dos escalas gravaría dos veces la misma
  # base liquidable.
  assertion result.gross_tax = Present content $12,415.36
  # Art. 22.2: grupo II con patrimonio preexistente $0 → coeficiente 1.
  assertion result.multiplier_coefficient = Present content 1.0
  assertion result.tax_liability = Present content $12,415.36
```

## 3. Escala gallega con coeficiente estatal (art. 22.2): un solo coeficiente

```catala
#[test]
declaration scope Test_Adapter_Escala_Gallega_Coeficiente_Estatal:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Escala_Gallega_Coeficiente_Estatal:
  # Art. 21.1 y art. 9.b) gallego: la escala autonómica rige. Art. 22.2 ISD: la Comunidad no ha
  # aprobado el coeficiente, así que se aplica el estatal sobre la cuota íntegra gallega.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  # Art. 22.2: «De más de 402.678,11 a 2.007.380,43» → coeficiente 1,0500 en los grupos I y II.
  definition result.preexisting_wealth equals $500,000.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Determined
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.tariff_origin = Present content GaliciaRegionalTariff
  assertion result.gross_tax = Present content $5,000.00
  assertion result.multiplier_coefficient = Present content 1.05
  # Art. 22.1: $5,000.00 × 1,0500 = $5,250.00, una sola vez.
  assertion result.tax_liability = Present content $5,250.00
```

## 4. Escala estatal con coeficiente autonómico (art. 22.1): las dos decisiones son independientes

```catala
#[test]
declaration scope Test_Adapter_Escala_Estatal_Coeficiente_Autonomico:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Escala_Estatal_Coeficiente_Autonomico:
  # Caso que la revisión 6356627577 exigía: escala autonómica no aprobada y coeficiente autonómico
  # sí aprobado y aplicable. El coeficiente gallego del grupo II es 1 en todos los tramos, mientras
  # que el estatal del art. 22.2 con patrimonio de $500,000.00 es 1,0500: si el adaptador atara el
  # coeficiente a la escala, daría $13,036.13 y el caso fallaría.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $500,000.00
  definition result.regional_scale_approved equals false
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Determined
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.tariff_origin = Present content StateTariff
  # Art. 21.2: la escala estatal sobre $100,000.00 → $12,415.36.
  assertion result.gross_tax = Present content $12,415.36
  # Art. 22.1 y art. 10 gallego: el coeficiente autonómico del grupo II es 1,0000.
  assertion result.multiplier_coefficient = Present content 1.0
  assertion result.tax_liability = Present content $12,415.36
```

## 5. Venta onerosa a persona física: no se deduce una donación

```catala
#[test]
declaration scope Test_Adapter_Venta_Onerosa_Indeterminada:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Venta_Onerosa_Indeterminada:
  # Art. 3.1.b) ISD: la entrega onerosa no es «a título gratuito» y no es el hecho imponible de la
  # donación. El perceptor es persona física, pero eso no convierte la venta en donación: la
  # calificación es la del llamador y el adaptador no la inventa (ADR 024 §1 y §4).
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals true
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Indeterminate
  assertion result.transfer_nature = OnerousTransmission
  assertion result.taxable_base = Absent
  assertion result.taxable_base_after_reductions = Absent
  assertion result.tariff_origin = Absent
  assertion result.gross_tax = Absent
  assertion result.multiplier_coefficient = Absent
  assertion result.tax_liability = Absent
```

## 6. Pago de una deuda exigible o retribución: tampoco es donación

```catala
#[test]
declaration scope Test_Adapter_Pago_Deuda_Exigible_Indeterminado:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Pago_Deuda_Exigible_Indeterminado:
  # CC art. 619, primera parte: los méritos o servicios que constituyen deuda exigible no son
  # donación. La retribución de una persona física no puede liquidarse como donación por el hecho
  # de que el perceptor sea persona física (ADR 024 §2 y §4).
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals true
  definition result.service_constitutes_payable_debt equals true
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Indeterminate
  assertion result.transfer_nature = PayableServicePayment
  assertion result.taxable_base = Absent
  assertion result.gross_tax = Absent
  assertion result.tax_liability = Absent
  assertion result.taxable_base_after_reductions = Absent
  assertion result.tariff_origin = Absent
  assertion result.multiplier_coefficient = Absent
```

## 7. Donación remuneratoria del art. 619: sí es donación

```catala
#[test]
declaration scope Test_Adapter_Donacion_Remuneratoria_Determinada:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Donacion_Remuneratoria_Determinada:
  # CC art. 619, primera parte: «Es también donación la que se hace a una persona por sus méritos o
  # por los servicios prestados al donante, siempre que no constituyan deudas exigibles». La
  # naturaleza remuneratoria es una donación y se liquida igual que la lucrativa, sin confundirla
  # con el pago de una deuda exigible del caso 6 (ADR 024 §2).
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals true
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Determined
  assertion result.transfer_nature = RemuneratoryInterVivos
  assertion result.tariff_origin = Present content GaliciaRegionalTariff
  assertion result.gross_tax = Present content $5,000.00
  assertion result.tax_liability = Present content $5,000.00
```

## 8. Adquirente persona jurídica (art. 3.2): no sujeto, sin importes

```catala
#[test]
declaration scope Test_Adapter_Persona_Juridica_No_Sujeta:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Persona_Juridica_No_Sujeta:
  # Art. 3.2 ISD: «Los incrementos de patrimonio [...] obtenidos por personas jurídicas, no están
  # sujetos a este impuesto». Con los hechos de una donación, la no sujeción se publica como estado
  # y no se convierte en una donación gratuita ni en una cuota cero.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals true
  definition result.recipient_is_physical_person equals false
  definition result.asset_value equals $250,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = NotSubjectArticle3Two
  assertion result.transfer_nature = LucrativeInterVivos
  # No hay contribuyente del art. 5.b) que publicar: la categoría no se inventa.
  assertion result.taxable_base = Absent
  assertion result.taxable_base_after_reductions = Absent
  assertion result.tariff_origin = Absent
  assertion result.gross_tax = Absent
  assertion result.multiplier_coefficient = Absent
  assertion result.tax_liability = Absent
```

## 9. Ente sin personalidad jurídica: no equivale a sociedad

```catala
#[test]
declaration scope Test_Adapter_Ente_Sin_Personalidad_Indeterminado:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Ente_Sin_Personalidad_Indeterminado:
  # El art. 3.2 solo excluye a las «personas jurídicas». Una comunidad de bienes o una herencia
  # yacente no es persona jurídica ni persona física, y el modelo no la trata como sociedad ni le
  # presupone un contribuyente: no hay desenlace y no se publican importes.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals false
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Indeterminate
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.taxable_base = Absent
  assertion result.gross_tax = Absent
  assertion result.tax_liability = Absent
  assertion result.taxable_base_after_reductions = Absent
  assertion result.tariff_origin = Absent
  assertion result.multiplier_coefficient = Absent
```

## 10. Hechos del perceptor contradictorios

```catala
#[test]
declaration scope Test_Adapter_Hechos_Del_Perceptor_Incoherentes:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Hechos_Del_Perceptor_Incoherentes:
  # Persona jurídica y persona física a la vez: no se elige un desenlace por precedencia ni se
  # silencia la contradicción. El estado es indeterminado y no hay importes.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals true
  definition result.recipient_is_physical_person equals true
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Indeterminate
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.gross_tax = Absent
  assertion result.tax_liability = Absent
  assertion result.taxable_base = Absent
  assertion result.taxable_base_after_reductions = Absent
  assertion result.tariff_origin = Absent
  assertion result.multiplier_coefficient = Absent
```

## 11. Fuera del dominio: obligación real, inmueble en el extranjero y no residente

```catala
#[test]
declaration scope Test_Adapter_Obligacion_Real_Indeterminada:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Obligacion_Real_Indeterminada:
  # Art. 21.3 y art. 22.4 ISD: con obligación real de contribuir rigen la tarifa y el coeficiente
  # estatales. Es otro contrato: el adaptador no aplica la tarifa estatal por defecto ni inventa
  # la residencia, y devuelve `Indeterminate` sin importes.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals true
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Indeterminate
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.tariff_origin = Absent
  assertion result.gross_tax = Absent
  assertion result.tax_liability = Absent
  assertion result.taxable_base = Absent
  assertion result.taxable_base_after_reductions = Absent
  assertion result.multiplier_coefficient = Absent
```

```catala
#[test]
declaration scope Test_Adapter_Inmueble_En_Extranjero_Indeterminado:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Inmueble_En_Extranjero_Indeterminado:
  # Art. 21.3 y art. 22.4 ISD: la donación de un inmueble situado en el extranjero fuerza la tarifa
  # y el coeficiente estatales; el adaptador no la liquida y no publica importes.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals true
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Indeterminate
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.gross_tax = Absent
  assertion result.tax_liability = Absent
  assertion result.taxable_base = Absent
  assertion result.taxable_base_after_reductions = Absent
  assertion result.tariff_origin = Absent
  assertion result.multiplier_coefficient = Absent
```

```catala
#[test]
declaration scope Test_Adapter_No_Residente_Indeterminado:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_No_Residente_Indeterminado:
  # Art. 21.3 y art. 22.4 ISD: con sujeto pasivo o causante no residente en territorio español
  # rigen la tarifa y el coeficiente estatales. El adaptador no deduce la residencia ni la inventa:
  # el hecho entra del llamador y, afirmado, deja la liquidación fuera de su dominio.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals true
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Indeterminate
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.gross_tax = Absent
  assertion result.tax_liability = Absent
  assertion result.taxable_base = Absent
  assertion result.taxable_base_after_reductions = Absent
  assertion result.tariff_origin = Absent
  assertion result.multiplier_coefficient = Absent
```

```catala
#[test]
declaration scope Test_Adapter_Competencia_No_Aplicable_Indeterminada:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Competencia_No_Aplicable_Indeterminada:
  # Art. 21.2 ISD: si la normativa propia de la Comunidad no resulta aplicable al sujeto pasivo,
  # no hay tarifa autonómica que elegir. El adaptador no supone la competencia gallega ni la
  # sustituye por la estatal: devuelve `Indeterminate`.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals false
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Indeterminate
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.gross_tax = Absent
  assertion result.tax_liability = Absent
  assertion result.taxable_base = Absent
  assertion result.taxable_base_after_reductions = Absent
  assertion result.tariff_origin = Absent
  assertion result.multiplier_coefficient = Absent
```

## 12. Negocio gratuito residual: tarifa gallega sin lectura cerrada

```catala
#[test]
declaration scope Test_Adapter_Negocio_Gratuito_Residual_Indeterminado:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Negocio_Gratuito_Residual_Indeterminado:
  # Art. 3.1.b) ISD, cláusula residual: la entrega gratuita sin liberalidad ni aceptación
  # acreditadas está sujeta, pero no es «la donación» de los arts. 618 y 619 CC. El art. 9.b)
  # gallego exige que «la donación se formalice en escritura pública» y con base $100,000.00 la
  # letra b) daría $5,000.00 y la letra a) $6,000.00. El texto no cierra si «la donación» designa
  # el hecho imponible del párrafo b) o la donación civil, así que el adaptador no elige doctrina:
  # devuelve `Indeterminate` sin importes y la duda queda para el auditor de contrato (ADR 042
  # §2.4).
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Indeterminate
  assertion result.transfer_nature = OtherGratuitousInterVivos
  assertion result.taxable_base = Absent
  assertion result.gross_tax = Absent
  assertion result.tax_liability = Absent
  assertion result.taxable_base_after_reductions = Absent
  assertion result.tariff_origin = Absent
  assertion result.multiplier_coefficient = Absent
```

## 13. Mortis causa y seguros sobre la vida: fuera de este adaptador

```catala
#[test]
declaration scope Test_Adapter_Sucesion_Indeterminada:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Sucesion_Indeterminada:
  # Arts. 3.1.a) y 3.1.c) ISD: la adquisición por herencia y el seguro sobre la vida están sujetos
  # al impuesto, pero no son la donación «inter vivos» que este adaptador liquida. La sujeción no
  # se convierte en una liquidación de donación.
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals true
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Indeterminate
  assertion result.transfer_nature = SuccessionOrLifeInsurance
  assertion result.gross_tax = Absent
  assertion result.tax_liability = Absent
  assertion result.taxable_base = Absent
  assertion result.taxable_base_after_reductions = Absent
  assertion result.tariff_origin = Absent
  assertion result.multiplier_coefficient = Absent
```

## 14. Fronteras de `$0` en la base imponible

```catala
#[test]
declaration scope Test_Adapter_Base_Cero:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Base_Cero:
  # Frontera inferior de la escala: base imponible exactamente $0. La cuota es $0 y la liquidación
  # existe, porque hay sujeto.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
  definition result.asset_value equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Determined
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.taxable_base = Present content $0.00
  assertion result.taxable_base_after_reductions = Present content $0.00
  assertion result.gross_tax = Present content $0.00
  assertion result.multiplier_coefficient = Present content 1.0
  assertion result.tax_liability = Present content $0.00
```

```catala
#[test]
declaration scope Test_Adapter_Base_Un_Centimo:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Base_Un_Centimo:
  # Punto superior de la frontera: $0.01 × 5 % = $0.0005, que redondea a $0.00. La base se publica
  # con su céntimo y la cuota es cero: el adaptador no inventa un importe para la escala.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
  definition result.asset_value equals $0.01
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Determined
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.taxable_base = Present content $0.01
  assertion result.taxable_base_after_reductions = Present content $0.01
  assertion result.gross_tax = Present content $0.00
  assertion result.tax_liability = Present content $0.00
```

```catala
#[test]
declaration scope Test_Adapter_Base_Negativa_Fuera_De_Dominio:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Base_Negativa_Fuera_De_Dominio:
  # Un valor transmitido negativo es un dato fuera de dominio del llamador (ADR 003 §4.4). El
  # adaptador no lo recorta: la base imponible se publica con su signo y la base liquidable aplica
  # el suelo del art. 20 ISD, de modo que la cuota es cero y el dato no se esconde.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
  definition result.asset_value equals -$1,234.56
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = Determined
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.taxable_base = Present content -$1,234.56
  assertion result.taxable_base_after_reductions = Present content $0.00
  assertion result.gross_tax = Present content $0.00
  assertion result.tax_liability = Present content $0.00
```

## 15. Donación sin escritura pública: letra a) del art. 9 gallego

```catala
#[test]
declaration scope Test_Adapter_Donacion_Sin_Escritura_Letra_A:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Donacion_Sin_Escritura_Letra_A:
  # Galicia art. 9.b): la tarifa de donación de la letra b) exige «la donación se formalice en
  # escritura pública». Sin escritura, el párrafo final de la letra b) devuelve la letra a):
  # $2,500.00 hasta $50,000.00 (5 %) más $50,000.00 × 7 % = $6,000.00.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals true
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals false
  assertion result.liquidation_status = Determined
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.tariff_origin = Present content GaliciaRegionalTariff
  assertion result.gross_tax = Present content $6,000.00
  assertion result.multiplier_coefficient = Present content 1.0
  assertion result.tax_liability = Present content $6,000.00
```

## 16. Persona jurídica con competencia no acreditada: la no sujeción no depende de la tarifa

```catala
#[test]
declaration scope Test_Adapter_Persona_Juridica_Sin_Competencia_No_Sujeta:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_Adapter_Persona_Juridica_Sin_Competencia_No_Sujeta:
  # Art. 3.2 ISD: la no sujeción del incremento obtenido por una persona jurídica no depende de si
  # la normativa gallega resulta aplicable. El adaptador comprueba el hecho imponible antes que el
  # dominio territorial y publica `NotSubjectArticle3Two`, sin importes.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals true
  definition result.recipient_is_physical_person equals false
  definition result.asset_value equals $250,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals false
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.liquidation_status = NotSubjectArticle3Two
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.taxable_base = Absent
  assertion result.taxable_base_after_reductions = Absent
  assertion result.tariff_origin = Absent
  assertion result.gross_tax = Absent
  assertion result.multiplier_coefficient = Absent
  assertion result.tax_liability = Absent
```

## Cobertura y límites de este fichero

- **Calificación calculada.** Los casos 5, 6 y 13 fijan que una venta onerosa, el pago de una deuda
  exigible y una adquisición `mortis causa` no obtienen liquidación de donación aunque el perceptor
  sea persona física: la clasificación publica `OnerousTransmission`, `PayableServicePayment` y
  `SuccessionOrLifeInsurance`, el estado es `Indeterminate` y no hay importes. El caso 7 fija que la
  donación remuneratoria del art. 619 sí se liquida.
- **No sujeto frente a indeterminado.** El caso 8 fija `NotSubjectArticle3Two` con las seis
  magnitudes `Absent`; los casos 5, 6, 9, 10, 11, 12, 13 y las tres variantes territoriales fijan
  `Indeterminate`, también sin importes. El caso 9 fija que un ente sin personalidad jurídica no se
  trata como sociedad; el caso 16 fija que la persona jurídica sigue no sujeta aunque la competencia
  no esté acreditada.
- **Una sola tarifa.** Los casos 1 y 2 fijan la cuota gallega y la estatal para la misma base: si el
  adaptador sumara las dos escalas, el esperado del caso 2 sería la suma y el test fallaría.
- **Un solo coeficiente y dos decisiones separadas.** El caso 3 aplica el coeficiente estatal sobre
  la cuota gallega y el caso 4 el coeficiente gallego sobre la cuota estatal; si el adaptador atara
  una decisión a la otra, uno de los dos esperados fallaría.
- **Negocio gratuito residual.** El caso 12 fija que el negocio gratuito residual del art. 3.1.b)
  ISD no se liquida con una lectura de tarifa que el texto no cierra: `Indeterminate` y duda
  declarada para el auditor de contrato.
- **Letra a) gallega.** El caso 15 fija que la donación sin escritura pública tributa por la letra
  a) del art. 9 ($6.000,00 con base $100.000,00), no por la letra b).
- **Fuera de alcance.** El adaptador no recalcula el valor del bien (arts. 9.2 y 9.3), las cargas y
  deudas (arts. 16 y 17) ni el importe de cada reducción (art. 20): entran ya determinados por el
  llamador. Tampoco modela la obligación real, el inmueble en el extranjero, la no residencia, las
  adquisiciones `mortis causa`, los pactos sucesorios ni la capa de Madrid o de Illes Balears.
- **Sin contraste AEAT.** Ninguna cifra está contrastada con el Manual Práctico ni con Renta WEB
  Open: el cierre es técnico y sintético, no una declaración ante la AEAT.
