> Module Itsgf_taxable_base

# W5-IP-22 — Titularidad de los elementos patrimoniales y base imponible del ITSGF

La base se calcula con el valor neto y la participación atribuida conforme a la Ley 38/2022, art. 3.Siete y Ocho. El llamador aplica las reglas de valoración del capítulo IV de la LIP a los importes de entrada.

Siete. Titularidad de los elementos patrimoniales. Los bienes y derechos se atribuirán a los sujetos pasivos según las normas sobre titularidad jurídica aplicables en cada caso y en función de las pruebas aportadas por aquellos o de las descubiertas por la Administración. A este respecto, resultarán de aplicación las reglas sobre titularidad de los elementos patrimoniales y sobre bienes o derechos adquiridos con precio aplazado o reserva de dominio establecidas en la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

Ocho. Base imponible.

1\. Constituye la base imponible de este impuesto el valor del patrimonio neto del sujeto pasivo.

2\. El patrimonio neto se determinará por diferencia entre el valor de los bienes y derechos de que sea titular el sujeto pasivo y las cargas y gravámenes de naturaleza real, cuando disminuyan el valor de los respectivos bienes o derechos, y las deudas u obligaciones personales de las que deba responder el sujeto pasivo.

3\. Para la determinación de la base imponible de este impuesto resultarán aplicables las reglas contenidas en el capítulo IV de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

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

```catala
scope ItsgfNetTaxableBase:
  definition net_wealth equals assets_and_rights_value - real_charges_value - deductible_debts_value

  # Art. 3.Ocho.1 L38/2022 define la base por el patrimonio neto; conforme a ADR 003 §4.1,
  # la magnitud tributaria base imponible tiene suelo legal de cero.
  label taxable_base_nonnegative_art_3_ocho_1_l38_2022
  definition taxable_base equals $0.00
  exception taxable_base_nonnegative_art_3_ocho_1_l38_2022
  definition taxable_base
  under condition net_wealth > $0.00
  consequence equals money of ((decimal of net_wealth) * attributed_share)
```
