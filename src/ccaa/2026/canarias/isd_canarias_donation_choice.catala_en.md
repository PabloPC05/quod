> Module Isd_canarias_donation_choice

# W8-CA-14 · ISD 2026 · Canarias · Donaciones · opción estatal y exclusión por bien

## `sources/ccaa/2026/canarias/BOC-j-2009-90008.md:1163-1183`

###### Artículo 25. Base liquidable.

1\. En los términos previstos en el artículo 48 de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, en las adquisiciones lucrativas inter vivos sujetas al Impuesto sobre Sucesiones y Donaciones cuyo rendimiento se entienda producido en el territorio de la Comunidad Autónoma de Canarias, la base liquidable del Impuesto estará constituida por el resultado de aplicar en la base imponible las siguientes reducciones:

a) La reducción por donación de una empresa individual o un negocio profesional, que se establece en el artículo 26 del presente texto refundido, que mejora la reducción análoga del Estado establecida en el artículo 20.6 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones.

b) La reducción por donación de participaciones en entidades, que se establece en el artículo 26 bis del presente texto refundido, que mejora la reducción análoga del Estado establecida en el artículo 20.6 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones.

c) La reducción por donación de bienes del Patrimonio Histórico o Cultural, que se establece en el artículo 20.7 de la citada Ley 29/1987, de 18 de diciembre.

d) Las siguientes reducciones propias de la Comunidad Autónoma de Canarias:

– La reducción por la donación de cantidades en metálico con destino a la adquisición o rehabilitación de la vivienda habitual, establecida por el artículo 26 ter del presente texto refundido.

– La reducción por la donación de cantidades en metálico con destino a la constitución o adquisición de una empresa individual o un negocio familiar o para adquirir participaciones en entidades, establecida por el artículo 26 quater del presente texto refundido.

– La reducción por aportaciones a patrimonios protegidos de personas con discapacidad, establecida por el artículo 26 quinquies del presente texto refundido.

2\. No puede aplicarse en ningún caso sobre un mismo bien, o sobre la misma porción de un bien, más de una reducción, ni pueden añadirse a la reducción que se aplique otros beneficios fiscales establecidos precisamente en consideración a la naturaleza del bien bonificado.

3\. No obstante lo anterior, siempre serán de aplicación las reducciones establecidas en la normativa estatal reguladora del Impuesto cuando las mismas determinen unas condiciones más favorables para el obligado tributario.

```catala-metadata
declaration scope IsdCanariasDonationChoice:
  input regional_amount content money
  input state_business_reduction content money
  input state_heritage_reduction content money
  input regional_improvement content boolean
  input state_preferred_on_tie content boolean
  input other_nature_benefit_claimed content boolean
  output selected_reduction content money
  output replaced_state_reduction_amount content money
  output regional_selected content boolean
```

```catala
scope IsdCanariasDonationChoice:
  assertion regional_amount >= $0 and state_business_reduction >= $0 and state_heritage_reduction >= $0

  label single_benefit
  definition selected_reduction equals
    Money.max of regional_amount, (Money.max of state_business_reduction, state_heritage_reduction)

  exception single_benefit
  definition selected_reduction
  under condition other_nature_benefit_claimed
  consequence equals $0

  definition regional_selected equals
    let state_amount equals Money.max of state_business_reduction, state_heritage_reduction in
    selected_reduction > $0 and (regional_amount > state_amount or
      (regional_amount = state_amount and not state_preferred_on_tie))

  definition replaced_state_reduction_amount equals
    if regional_selected and regional_improvement then state_business_reduction else $0
```
