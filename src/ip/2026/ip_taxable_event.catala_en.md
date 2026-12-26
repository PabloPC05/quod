> Module Ip_taxable_event

# W5-IP-01 — Naturaleza y hecho imponible del Impuesto sobre el Patrimonio: patrimonio neto y presunción de continuidad

Fuente fijada: `sources/ip_19_1991/2026/BOE-A-1991-14392.md` (IP_19_1991, ejercicio 2026).

###### Artículo 1. Naturaleza y objeto del Impuesto.

El Impuesto sobre el Patrimonio es un tributo de carácter directo y naturaleza personal que grava el patrimonio neto de las personas físicas en los términos previstos en esta Ley.

A los efectos de este Impuesto, constituirá el patrimonio neto de la persona física el conjunto de bienes y derechos de contenido económico de que sea titular, con deducción de las cargas y gravámenes que disminuyan su valor, así como de las deudas y obligaciones personales de las que deba responder.

###### Artículo 3. Hecho imponible.

Constituirá el hecho imponible del Impuesto la titularidad por el sujeto pasivo en el momento del devengo, del patrimonio neto a que se refiere el párrafo segundo del artículo I de esta Ley.

Se presumirá que forman parte del patrimonio los bienes y derechos que hubieran pertenecido al sujeto pasivo en el momento del anterior devengo, salvo prueba de transmisión o pérdida patrimonial.

```catala-metadata
# Arts. 1 y 3 de la Ley 19/1991: naturaleza del Impuesto sobre el Patrimonio, definición del
# patrimonio neto y hecho imponible. La valoración de los bienes y el cálculo del neto viven en
# W5-IP-07 (arts. 9 y 25); este scope publica la titularidad en el devengo y la presunción de
# continuidad del art. 3, párrafo 2.
declaration scope IpTaxableEvent:
  # Art. 1.1 LIP: «grava el patrimonio neto de las personas físicas en los términos previstos en
  # esta Ley». La naturaleza del titular es un hecho del llamador.
  input subject_is_natural_person content boolean
  # Art. 3, párr. 1 LIP: «la titularidad por el sujeto pasivo en el momento del devengo, del
  # patrimonio neto». El importe llega calculado por W5-IP-07 y conserva el signo.
  input net_wealth content money
  # Art. 3, párr. 2 LIP: «Se presumirá que forman parte del patrimonio los bienes y derechos que
  # hubieran pertenecido al sujeto pasivo en el momento del anterior devengo».
  input prior_accrual_assets_value content money
  # Art. 3, párr. 2 LIP: «salvo prueba de transmisión o pérdida patrimonial». La prueba es un
  # hecho del llamador y el scope no la presume (ADR 003 §4.2).
  input transmission_or_loss_proven content boolean
  internal continuity_presumed content boolean
  internal assets_to_presume content money
  output presumption_of_continuity content boolean
  output presumed_assets_value content money
  output taxable_net_wealth content money
  # Art. 1.1 y art. 3 LIP: solo las personas físicas son sujetos del impuesto y el hecho
  # imponible es la titularidad del patrimonio neto en el devengo.
  output subject_to_ip content boolean
```

```catala
scope IpTaxableEvent:
  label current_net_wealth_art_3
  definition continuity_presumed equals not transmission_or_loss_proven
  definition assets_to_presume equals if continuity_presumed then prior_accrual_assets_value else $0.00
  definition presumption_of_continuity equals continuity_presumed
  definition presumed_assets_value equals assets_to_presume
  definition taxable_net_wealth equals net_wealth + assets_to_presume
  definition subject_to_ip equals subject_is_natural_person
```
