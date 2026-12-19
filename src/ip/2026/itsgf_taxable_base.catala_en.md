> Module Itsgf_taxable_base

# W5-IP-22 — Titularidad de los elementos patrimoniales y base imponible del ITSGF por remisión al capítulo IV de la LIP

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/ip_itsgf.json`, ticket `W5-IP-22`; artículos: L38/2022 3.7, L38/2022 3.8). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `0676fda731f92790e0e5ae7c5cefe13f4fdb1090630eae52b5624f8f5220309b`) al implementar el bloque `catala`.

```catala-metadata
# Art. 3, apartados Siete y Ocho, de la Ley 38/2022: titularidad de los elementos patrimoniales por
# remisión a los arts. 7 y 8 de la Ley 19/1991 y base imponible del Impuesto Temporal de Solidaridad
# de las Grandes Fortunas, con las reglas del capítulo IV de la LIP para la valoración.
declaration scope ItsgfNetTaxableBase:
  # Art. 3.Ocho.3 L38/2022: «Para la determinación de la base imponible de este impuesto resultarán
  # aplicables las reglas contenidas en el capítulo IV de la Ley 19/1991».
  input assets_and_rights_value content money
  # Art. 3.Ocho.2 L38/2022: «El patrimonio neto se determinará por diferencia entre el valor de los
  # bienes y derechos [...] y las cargas y gravámenes de naturaleza real [...] y las deudas u
  # obligaciones personales de las que deba responder el sujeto pasivo».
  input real_charges_value content money
  input deductible_debts_value content money
  # Art. 3.Siete L38/2022: «resultarán de aplicación las reglas sobre titularidad de los elementos
  # patrimoniales y sobre bienes o derechos adquiridos con precio aplazado o reserva de dominio
  # establecidas en la Ley 19/1991» (arts. 7 y 8).
  input attributed_share content decimal
  output net_wealth content money
  output taxable_base content money
```
