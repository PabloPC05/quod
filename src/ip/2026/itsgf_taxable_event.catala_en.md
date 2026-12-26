> Module Itsgf_taxable_event
> Using Ip_taxpayer

# W5-IP-21 — Valoración y reglas de los artículos L38/2022 3.1, L38/2022 3.3, L38/2022 3.4 y L38/2022 3.5

Fuente fijada: `sources/ip_19_1991/2026/BOE-A-2022-22684.md`.

###### Artículo 3. Impuesto Temporal de Solidaridad de las Grandes Fortunas.

Se crea el Impuesto Temporal de Solidaridad de las Grandes Fortunas, que se regirá por las siguientes disposiciones:

Uno. Naturaleza y objeto del Impuesto. El Impuesto Temporal de Solidaridad de las Grandes Fortunas es un tributo de carácter directo, naturaleza personal y complementario del Impuesto sobre el Patrimonio que grava el patrimonio neto de las personas físicas de cuantía superior a 3.000.000 de euros, en los términos previstos en este artículo.

A los efectos de este impuesto, constituirá el patrimonio neto de la persona física el conjunto de bienes y derechos de contenido económico de que sea titular, con deducción de las cargas y gravámenes que disminuyan su valor, así como de las deudas y obligaciones personales de las que deba responder.

Tres. Hecho imponible. Constituirá el hecho imponible del impuesto la titularidad por el sujeto pasivo en el momento del devengo de un patrimonio neto superior a 3.000.000 de euros.

Se presumirá que forman parte del patrimonio los bienes y derechos que hubieran pertenecido al sujeto pasivo en el momento del anterior devengo, salvo prueba de transmisión o pérdida patrimonial.

Cuatro. Bienes y derechos exentos. Estarán exentos de este impuesto los bienes y derechos exentos del Impuesto sobre el Patrimonio conforme a lo dispuesto en la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

Cinco. Sujeto pasivo. Son sujetos pasivos de este impuesto, y en los mismos términos, los que lo sean del Impuesto sobre el Patrimonio conforme a lo dispuesto en la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

```catala-metadata
# Art. 3, apartados Uno a Cinco, de la Ley 38/2022: naturaleza y objeto del Impuesto Temporal de
# Solidaridad de las Grandes Fortunas, ámbito territorial (no cedible), hecho imponible de más de
# 3.000.000 de euros de patrimonio neto, exención por remisión al Impuesto sobre el Patrimonio y
# sujeto pasivo. La enumeración de sujetos pasivos es la de Ip_taxpayer y no se duplica.
declaration scope ItsgfTaxableEvent:
  # Art. 3.Uno L38/2022: el impuesto «grava el patrimonio neto de las personas físicas de cuantía
  # superior a 3.000.000 de euros».
  input subject_is_natural_person content boolean
  # Art. 3.Ocho.1 L38/2022: la base imponible es «el valor del patrimonio neto del sujeto pasivo»,
  # que calcula W5-IP-22.
  input net_wealth content money
  # Art. 3.Cinco L38/2022: «Son sujetos pasivos de este impuesto, y en los mismos términos, los que
  # lo sean del Impuesto sobre el Patrimonio».
  input ip_obligation_type content Ip_taxpayer.IpObligationType
  # Art. 3.Tres, párr. 2 L38/2022: también el ITSGF presume que «forman parte del patrimonio los
  # bienes y derechos que hubieran pertenecido al sujeto pasivo en el momento del anterior devengo
  # [...] salvo prueba de transmisión o pérdida patrimonial».
  input prior_accrual_assets_value content money
  input transmission_or_loss_proven content boolean
  internal continuity_presumed content boolean
  internal assets_to_presume content money
  output meets_wealth_threshold content boolean
  output subject_to_itsgf content boolean
  output presumed_assets_value content money
  output taxable_net_wealth content money

declaration scope ItsgfExemptAssets:
  # Art. 3.Cuatro L38/2022: «Estarán exentos de este impuesto los bienes y derechos exentos del
  # Impuesto sobre el Patrimonio conforme a lo dispuesto en la Ley 19/1991, de 6 de junio, del
  # Impuesto sobre el Patrimonio». La remisión alcanza a los apartados 4.1 a 4.9 de la LIP.
  input ip_exempt_assets_value content money
  output exempt_assets_value content money
```

```catala
scope ItsgfTaxableEvent:
  definition continuity_presumed equals not (transmission_or_loss_proven)
  definition assets_to_presume equals
    if continuity_presumed then Money.max of $0.00, prior_accrual_assets_value else $0.00
  definition meets_wealth_threshold equals net_wealth > $3,000,000.00
  definition subject_to_itsgf equals
    subject_is_natural_person and
      (match ip_obligation_type with pattern
       -- Personal: meets_wealth_threshold
       -- Real: meets_wealth_threshold
       -- NoObligation: false)
  definition presumed_assets_value equals assets_to_presume
  definition taxable_net_wealth equals net_wealth

scope ItsgfExemptAssets:
  definition exempt_assets_value equals ip_exempt_assets_value
```
