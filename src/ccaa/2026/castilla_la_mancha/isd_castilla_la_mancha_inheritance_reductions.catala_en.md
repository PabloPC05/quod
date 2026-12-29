> Module Isd_castilla_la_mancha_inheritance_reductions
> Using Fiscal_types

# W8-CM-02 · ISD 2026 · Castilla-La Mancha · sucesiones · empresa y discapacidad

```catala-metadata
declaration scope IsdCastillaLaManchaInheritanceReductions:
  input taxable_base content money
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input relationship_reduction content money
  input life_insurance_reduction content money
  input habitual_home_reduction content money
  input family_business_reduction content money
  input other_compatible_reductions content money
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
  output disability_reduction content money
  output reduced_taxable_base content money
  output theoretical_taxable_base content money
```

## CCAA_CASTILLA_LA_MANCHA 14 · sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md:718-734

###### Artículo 14. Reducción en adquisiciones «mortis causa» de una empresa individual, un negocio profesional o participaciones en entidades.

1\. Como reducción propia de la Comunidad Autónoma, en las adquisiciones «mortis causa» de derechos sobre una empresa individual, un negocio profesional o participaciones en entidades que no coticen en mercados organizados, a las que fuese de aplicación la reducción establecida en el artículo 20.2.c) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, para obtener la base liquidable se aplicará sobre el valor neto de la adquisición una reducción de un 4 por ciento en la base imponible.

2\. Para la aplicación de la reducción será necesario que se cumplan los siguientes requisitos:

a) La empresa individual, el negocio profesional o las entidades deberán tener su domicilio fiscal y estar ubicados en Castilla-La Mancha. Ambos requisitos deberán mantenerse durante los cinco años posteriores a la fecha del fallecimiento del causante.

b) Deberán cumplirse los requisitos previstos en el artículo 20.2.c) de la Ley 29/1987, de 18 de diciembre, salvo el período de permanencia de la adquisición en el patrimonio del causahabiente que se establece en cinco años.

3\. La presente reducción es compatible y se aplicará con posterioridad a la reducción establecida en el artículo 20.2.c) de la Ley 29/1987, de 18 de diciembre.

4\. En caso de incumplirse alguno de los requisitos establecidos en el apartado 2 del presente artículo, los adquirentes beneficiarios de esta reducción quedarán obligados a pagar el impuesto dejado de ingresar junto a los correspondientes intereses de demora y a presentar las autoliquidaciones complementarias procedentes, en el plazo de un mes desde la fecha en la que se produzca el incumplimiento.

5\. En el supuesto de adquisición de participaciones en entidades, la reducción sólo alcanzará al valor de las mismas, determinado conforme a las reglas que se establecen en el artículo 16.uno de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, en la parte que corresponda a la proporción existente entre los activos necesarios para el ejercicio de la actividad empresarial o profesional, minorados en el importe de las deudas derivadas de la misma, y el valor del patrimonio neto de la entidad.

6\. Las reducciones establecidas en este artículo no serán aplicables a las adquisiciones lucrativas de empresas individuales, negocios profesionales o participaciones en entidades cuya actividad principal sea la gestión de un patrimonio mobiliario o inmobiliario en los términos establecidos en el artículo 4.8.Dos.a) de la Ley 19/1991, de 6 de junio.

## CCAA_CASTILLA_LA_MANCHA 15 · sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md:740-746

###### Artículo 15. Reducciones por discapacidad.

1\. En las adquisiciones «mortis causa» por personas con un grado de discapacidad acreditado igual o superior al 33 por ciento e inferior al 65 por ciento se aplicará una reducción de 125.000 euros. La reducción será de 225.000 euros para aquellas personas que acrediten un grado de discapacidad igual o superior 65 por ciento.

2\. Estas reducciones se aplicarán además de las que pudieran corresponder en función del grado de parentesco con el causante.

3\. Las reducciones de la base imponible reguladas en este artículo constituyen mejoras de las reducciones estatales, en los términos previstos en el artículo 48.1.a) de la Ley 22/2009, de 18 de diciembre.

## W8-CM-02 · ADR 082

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

scope IsdCastillaLaManchaInheritanceReductions:
  definition additional_business_reduction equals
    $1 * (additional_amount of business_net_value, is_shareholding, unlisted_shares,
      eligible_assets_net_of_debt, entity_net_equity, regional_location_and_domicile,
      retention_met, operating_business, state_business_requirements_except_term)

  definition disability_reduction equals
    match taxpayer_disability_level with pattern
    -- None: $0.00
    -- Between33And65: $125,000.00
    -- AtLeast65: $225,000.00

  definition reduced_taxable_base equals
    let balance equals (decimal of taxable_base) - (positive of relationship_reduction)
      - (positive of life_insurance_reduction) - (positive of habitual_home_reduction)
      - (positive of family_business_reduction) - (positive of other_compatible_reductions)
      - (decimal of disability_reduction) in
    let additional equals (additional_amount of business_net_value, is_shareholding, unlisted_shares,
      eligible_assets_net_of_debt, entity_net_equity, regional_location_and_domicile,
      retention_met, operating_business, state_business_requirements_except_term) in
    $1 * (Decimal.max of 0.0, (balance - additional - (positive of cultural_reduction)))

  definition theoretical_taxable_base equals
    $1 * ((decimal of reduced_taxable_base) + (positive of accumulated_previous_taxable_bases))
```
