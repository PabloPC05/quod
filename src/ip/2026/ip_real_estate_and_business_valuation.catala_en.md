> Module Ip_real_estate_and_business_valuation

# W5-IP-08 — Valoración de los bienes inmuebles y de los bienes afectos a actividades empresariales

Fuente fijada: `sources/ip_19_1991/2026/BOE-A-1991-14392.md` (IP_19_1991, ejercicio 2026).

Los bienes de naturaleza urbana o rústica se computarán de acuerdo a las siguientes reglas:

Uno. Por el mayor valor de los tres siguientes: El valor catastral, el determinado o comprobado por la Administración a efectos de otros tributos o el precio, contraprestación o valor de la adquisición.

Dos. Cuando los bienes inmuebles estén en fase de construcción, se estimará como valor patrimonial las cantidades que efectivamente se hubieran invertido en dicha construcción hasta la fecha del devengo del Impuesto, además del correspondiente valor patrimonial del solar. En caso de propiedad horizontal, la parte proporcional en el valor del solar se determinará según el porcentaje fijado en el título.

Tres. Los derechos sobre bienes inmuebles adquiridos en virtud de contratos de multipropiedad, propiedad a tiempo parcial o fórmulas similares, se valorarán según la siguientes reglas:

a) Si suponen la titularidad parcial del inmueble, según las reglas del apartado uno anterior.

b) Si no comportan la titularidad parcial del inmueble, por el precio de adquisición de los certificados u otros títulos representativos de los mismos.

Los bienes y derechos de las personas físicas afectos a actividades empresariales o profesionales según las normas del Impuesto sobre la Renta de las Personas Físicas, se computarán por el valor que resulte de su contabilidad, por diferencia entre el activo real y el pasivo exigible, siempre que aquélla se ajuste a lo dispuesto en el Código de Comercio.

No obstante lo dispuesto en el párrafo anterior, los bienes inmuebles afectos a actividades empresariales o profesionales, se valorarán en todo caso conforme a lo previsto en el artículo anterior, salvo que formen parte del activo circulante y el objeto de aquéllas consista exclusivamente en el desarrollo de actividades empresariales de construcción o promoción inmobiliaria.

En defecto de contabilidad la valoración será la que resulte de la aplicación de las demás normas de este Impuesto.

```catala-metadata
# Arts. 10 y 11 de la Ley 19/1991: valoración de los bienes inmuebles (mayor de catastral,
# comprobado y precio de adquisición; construcción en curso; multipropiedad) y de los bienes y
# derechos afectos a actividades empresariales o profesionales (valor contable con las excepciones
# del art. 11).
declaration scope IpRealEstateValue:
  # Art. 10.1 LIP: «Por el mayor valor de los tres siguientes: El valor catastral, el determinado o
  # comprobado por la Administración a efectos de otros tributos o el precio, contraprestación o
  # valor de la adquisición».
  input cadastral_value content money
  input administrative_checked_value content money
  input acquisition_price_value content money
  # Art. 10.2 LIP: «Cuando los bienes inmuebles estén en fase de construcción, se estimará como
  # valor patrimonial las cantidades que efectivamente se hubieran invertido [...] además del
  # correspondiente valor patrimonial del solar».
  input under_construction content boolean
  input construction_investment_value content money
  input land_value content money
  # Art. 10.3 LIP: multipropiedad, propiedad a tiempo parcial o fórmulas similares.
  input timeshare_gives_partial_ownership content boolean
  input timeshare_acquisition_price content money
  output real_estate_value content money

declaration scope IpBusinessAssetsValue:
  # Art. 11, párr. 1 LIP: «el valor que resulte de su contabilidad, por diferencia entre el activo
  # real y el pasivo exigible, siempre que aquélla se ajuste a lo dispuesto en el Código de
  # Comercio».
  input accounting_net_equity_value content money
  input has_accounting_records content boolean
  # Art. 11, párr. 2 LIP: los inmuebles afectos se valoran conforme al art. 10, salvo que sean
  # activo circulante de una actividad que consista exclusivamente en construcción o promoción
  # inmobiliaria.
  input business_real_estate_value content money
  input real_estate_is_current_assets_of_developer content boolean
  # Art. 11, párr. 3 LIP: «En defecto de contabilidad la valoración será la que resulte de la
  # aplicación de las demás normas de este Impuesto».
  input other_rules_value content money
  output business_assets_value content money
```

```catala
scope IpRealEstateValue:
  label real_estate_general_rule_art_10_1
  definition real_estate_value equals
    Money.max of cadastral_value,
      Money.max of administrative_checked_value, acquisition_price_value
  exception real_estate_general_rule_art_10_1
  definition real_estate_value
  under condition under_construction
  consequence equals land_value + construction_investment_value
  exception real_estate_general_rule_art_10_1
  definition real_estate_value
  under condition timeshare_gives_partial_ownership = false
  consequence equals timeshare_acquisition_price

scope IpBusinessAssetsValue:
  label business_other_rules_art_11_3
  definition business_assets_value equals other_rules_value
  exception business_other_rules_art_11_3
  definition business_assets_value
  under condition has_accounting_records and real_estate_is_current_assets_of_developer
  consequence equals accounting_net_equity_value
  exception business_other_rules_art_11_3
  definition business_assets_value
  under condition has_accounting_records and real_estate_is_current_assets_of_developer = false
  consequence equals accounting_net_equity_value + business_real_estate_value
```
