> Module Isd_castilla_la_mancha_donation_reductions

# W8-CM-03 · ISD 2026 · Castilla-La Mancha · donaciones · empresa

```catala-metadata
declaration scope IsdCastillaLaManchaDonationReductions:
  input taxable_base_after_state_reductions content money
  input business_net_value content money
  input is_shareholding content boolean
  input unlisted_shares content boolean
  input eligible_assets_net_of_debt content money
  input entity_net_equity content money
  input regional_location_and_domicile content boolean
  input retention_met content boolean
  input operating_business content boolean
  input state_business_requirements_except_term content boolean
  input cultural_reduction content money
  input accumulated_previous_taxable_bases content money
  output additional_business_reduction content money
  output reduced_taxable_base content money
  output theoretical_taxable_base content money
```

## CCAA_CASTILLA_LA_MANCHA 16 · sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md:748-764

###### Artículo 16. Reducción en adquisiciones «inter vivos» de una empresa individual, un negocio profesional o participaciones en entidades.

1\. Como reducción propia de la Comunidad Autónoma, en las adquisiciones «inter vivos» de participaciones sobre una empresa individual, un negocio profesional o participaciones en entidades del donante que no coticen en mercados organizados, a las que fuese de aplicación la reducción establecida en el artículo 20.6 de la Ley 29/1987, de 18 de diciembre, para obtener la base liquidable se aplicará sobre el valor neto de la adquisición una reducción de un 4 por ciento en la base imponible.

2\. Para la aplicación de la reducción será necesario que se cumplan los siguientes requisitos:

a) La empresa individual, el negocio profesional o las entidades deberán tener su domicilio fiscal y estar ubicados en Castilla-La Mancha. Ambos requisitos deberán mantenerse durante los cinco años posteriores a la fecha de la transmisión.

b) Deberán cumplirse los requisitos previstos en el artículo 20.6 de la Ley 29/1987, de 18 de diciembre, salvo el período de permanencia de la adquisición en el patrimonio del donatario que se establece en cinco años.

3\. La presente reducción es compatible y se aplicará con posterioridad a la reducción establecida en el artículo 20.6 de la Ley 29/1987, de 18 de diciembre.

4\. En caso de incumplirse alguno de los requisitos establecidos en el apartado 2 del presente artículo, los adquirentes beneficiarios de esta reducción quedarán obligados a pagar el impuesto dejado de ingresar junto a los correspondientes intereses de demora y a presentar las autoliquidaciones complementarias procedentes, en el plazo de un mes desde la fecha en la que se produzca el incumplimiento.

5\. En el supuesto de adquisición de participaciones en entidades, la reducción sólo alcanzará al valor de las mismas, determinado conforme a las reglas que se establecen en el artículo 16.uno de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, en la parte que corresponda a la proporción existente entre los activos necesarios para el ejercicio de la actividad empresarial o profesional, minorados en el importe de las deudas derivadas de la misma, y el valor del patrimonio neto de la entidad.

6\. Las reducciones establecidas en este artículo no serán aplicables a las adquisiciones lucrativas de empresas individuales, negocios profesionales o participaciones en entidades cuya actividad principal sea la gestión de un patrimonio mobiliario o inmobiliario en los términos establecidos en el artículo 4.8.Dos.a) de la Ley 19/1991, de 6 de junio.

## W8-CM-03 · ADR 082

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

declaration business_share content decimal
  depends on assets content money, equity content money
  equals if equity <= $0.00 then 0.0
    else Decimal.min of 1.0, ((positive of assets) / (decimal of equity))

# El valor se aporta antes de descontar la reducción estatal.
declaration additional_amount content decimal
  depends on original_value content money, shares content boolean, unlisted content boolean,
    assets content money, equity content money, regional content boolean,
    retained content boolean, operating content boolean, eligible content boolean
  equals
    if regional and retained and operating and eligible
    then (positive of original_value) * 4%
      * (if shares then (if unlisted then business_share of assets, equity else 0.0) else 1.0)
    else 0.0

scope IsdCastillaLaManchaDonationReductions:
  definition additional_business_reduction equals
    $1 * (additional_amount of business_net_value, is_shareholding, unlisted_shares,
      eligible_assets_net_of_debt, entity_net_equity, regional_location_and_domicile,
      retention_met, operating_business, state_business_requirements_except_term)

  definition reduced_taxable_base equals
    let balance equals decimal of taxable_base_after_state_reductions in
    let additional equals (additional_amount of business_net_value, is_shareholding, unlisted_shares,
      eligible_assets_net_of_debt, entity_net_equity, regional_location_and_domicile,
      retention_met, operating_business, state_business_requirements_except_term) in
    $1 * (Decimal.max of 0.0, (balance - additional - (positive of cultural_reduction)))

  definition theoretical_taxable_base equals
    $1 * ((decimal of reduced_taxable_base) + (positive of accumulated_previous_taxable_bases))
```
