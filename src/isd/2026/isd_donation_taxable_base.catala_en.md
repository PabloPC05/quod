> Module Isd_donation_taxable_base

# W5-ISD-03 — Base imponible de la donación: valor de los bienes, valor de referencia de los inmuebles, cargas y deudas deducibles

Determina la base imponible del Impuesto sobre Sucesiones y Donaciones en las donaciones y
demás transmisiones lucrativas «inter vivos» equiparables: qué valor se toma para los bienes y
derechos (apartados 2 y 3 del art. 9 de la Ley 29/1987), qué cargas son deducibles (art. 16, con
los requisitos del art. 12) y qué deudas lo son (art. 17), y el valor neto que resulta de minorar
el primero por las segundas (art. 9.1.b).

## Alcance del módulo

- `IsdDonationAssetValue` — valor de los bienes y derechos adquiridos: el de mercado del art. 9.2,
  el declarado por los interesados cuando es superior a aquel y, para los inmuebles, el valor de
  referencia del catastro del art. 9.3 (arts. 9.2 y 9.3).
- `IsdDonationDeductibleAmounts` — cargas deducibles del art. 16 con los requisitos del art. 12,
  deudas deducibles del art. 17 y el importe de la deuda no deducible del párrafo segundo del
  art. 17.
- `IsdDonationTaxableBase` — el valor neto del art. 9.1.b): el valor de los bienes y derechos
  minorado por las cargas y deudas que fueren deducibles.

*Preceptos del bloque que **no** se modelan aquí:*

- Art. 9.1.a) y 9.1.c): la base de las transmisiones «mortis causa» y la de los seguros sobre la
  vida no son la base de la donación.
- Art. 9.4 y 9.5: la impugnación del valor de referencia y el informe de la Dirección General del
  Catastro son actuaciones administrativas, no reglas de cuantificación de la base.
- Art. 18: la comprobación de valores es potestad de la Administración y el módulo no la anticipa.
- Art. 13: sus deudas deducibles son las de las adquisiciones «mortis causa», que este ticket no
  cubre.

## 1. Base imponible de la donación (art. 9.1.b)

###### Artículo 9. Base imponible.

1\. Constituye la base imponible del impuesto:

a) En las transmisiones «mortis causa», el valor neto de la adquisición individual de cada causahabiente, entendiéndose como tal el valor de los bienes y derechos minorado por las cargas y deudas que fueren deducibles.

b) En las donaciones y demás transmisiones lucrativas ''inter vivos'' equiparables, el valor neto de los bienes y derechos adquiridos, entendiéndose como tal el valor de los bienes y derechos minorado por las cargas y deudas que fueren deducibles.

- **Modelado.** `IsdDonationTaxableBase` recibe el valor de los bienes y derechos ya determinado
  por `IsdDonationAssetValue` y las dos minoraciones ya cuantificadas por
  `IsdDonationDeductibleAmounts`, y publica el valor neto del párrafo b).
- La cadena de este módulo es exactamente la del precepto: valor (arts. 9.2 y 9.3) menos cargas
  (art. 16) menos deudas (art. 17).
- Ni la base ni sus dos minoraciones se acotan en `$0`: el art. 9.1.b) ordena una minoración y no
  declara que el resultado no pueda ser negativo, y un importe negativo es un dato fuera de
  dominio del llamador que el *scope* no corrige ni esconde (ADR 003 §4.1 y §4.4, ADR 012 §5.6,
  ADR 023 §2, ADR 031 §1).

## 2. Valor de mercado (art. 9.2)

2\. A efectos de este impuesto, salvo que resulte de aplicación alguna de las reglas contenidas en los siguientes apartados de este artículo o en los artículos siguientes, se considerará valor de los bienes y derechos su valor de mercado. No obstante, si el valor declarado por los interesados es superior al valor de mercado, esa magnitud se tomará como base imponible.

Se entenderá por valor de mercado el precio más probable por el cual podría venderse, entre partes independientes, un bien libre de cargas.

- **Modelado.** `IsdDonationAssetValue.market_value` es un dato del llamador: el texto define el
  valor de mercado por su resultado («el precio más probable por el cual podría venderse, entre
  partes independientes, un bien libre de cargas») y no fija reglas de valoración propias de la
  donación; el módulo no inventa ninguna (ADR 003 §4.2, ADR 012 §5).
- El párrafo primero da la regla general —valor de mercado— y su segunda frase la excepción del
  valor declarado superior, que `asset_value` resuelve con un máximo entre las dos magnitudes.
- `declared_value` entra como `optional of money`: `Absent` cuando el interesado no ha declarado
  valor. Las dos ramas se modelan explícitamente (ADR 003 §4.2).

## 3. Valor de referencia de los bienes inmuebles (art. 9.3)

3\. En el caso de los bienes inmuebles, su valor será el valor de referencia previsto en la normativa reguladora del catastro inmobiliario, a la fecha de devengo del impuesto.

No obstante, si el valor del bien inmueble declarado por los interesados es superior a su valor de referencia, se tomará aquel como base imponible.

Cuando no exista valor de referencia o este no pueda ser certificado por la Dirección General del Catastro, la base imponible, sin perjuicio de la comprobación administrativa, será la mayor de las siguientes magnitudes: el valor declarado por los interesados o el valor de mercado.

- **Modelado.** El art. 9.3 solo alcanza a los bienes inmuebles, así que
  `reference_value_certifiable` exige a la vez `assets_are_real_estate` y que
  `cadastral_reference_value` venga `Present`: el párrafo tercero llama «no exista valor de
  referencia o este no pueda ser certificado» a lo que el llamador entrega como ausencia del dato.
  Lo certifica la Dirección General del Catastro y no está en `sources/` (ADR 003 §4.2).
- La tercera rama del precepto —el inmueble sin valor de referencia certificable— es un máximo
  entre el valor declarado y el de mercado, y coincide con la regla general del art. 9.2
  justamente porque la remisión es «la mayor de las siguientes magnitudes».

## 4. Cargas deducibles (art. 16, con los requisitos del art. 12)

###### Artículo 12. Cargas deducibles.

Del valor de los bienes, únicamente serán deducibles las cargas o gravámenes de naturaleza perpetua, temporal o redimibles que aparezcan directamente establecidos sobre los mismos y disminuyan realmente su capital o valor, como los censos y las pensiones, sin que merezcan tal consideración las cargas que constituyan obligación personal del adquirente ni las que, como las hipotecas y las prendas, no suponen disminución del valor de lo transmitido, sin perjuicio, en su caso, de que las deudas que garanticen puedan ser deducidas si concurren los requisitos establecidos en el artículo siguiente.

###### Artículo 16. Cargas deducibles.

En las donaciones y demás transmisiones lucrativas "inter vivos" equiparables, del valor de los bienes y derechos adquiridos se deducirán las cargas que reúnan los requisitos establecidos en el artículo 12 de esta Ley.

- **Modelado.** El art. 16 remite a los requisitos del art. 12, que está redactado para las
  adquisiciones «mortis causa»: lo remitido es el requisito de la carga —que aparezca
  directamente establecida sobre los bienes y disminuya realmente su valor—, no su cuantía, y ese
  requisito entra como hecho del llamador (`charges_meet_article_12_requirements`, ADR 012 §5).
- `charges_amount` es el importe de las cargas que gravan los bienes donados, acreditado por el
  llamador.
- El art. 16 ordena deducir «el importe» de la carga y no acota el resultado en `$0`, así que una
  carga negativa se propaga con su signo (ADR 031 §1).

## 5. Deudas deducibles (art. 17)

###### Artículo 17. Deudas deducibles.

Del valor de los bienes donados o adquiridos por otro título lucrativo «inter vivos» equiparable, sólo serán deducibles las deudas que estuviesen garantizadas con derechos reales que recaigan sobre los mismos bienes transmitidos, en el caso de que el adquirente haya asumido fehacientemente la obligación de pagar la deuda garantizada.

Si no asumiese fehacientemente esta obligación no será deducible el importe de la deuda, sin perjuicio del derecho del adquirente a la devolución de la porción de la cuota tributaria correspondiente a dicho importe, si acreditase fehacientemente el pago de la deuda por su cuenta dentro del plazo de prescripción del impuesto. Reglamentariamente se regulará la forma de practicar la devolución.

- **Modelado.** El párrafo primero exige a la vez las dos circunstancias —derechos reales sobre los
  mismos bienes transmitidos y asunción fehaciente de la deuda por el adquirente— y las dos entran
  como hechos del llamador.
- `non_deductible_debt_amount` es el importe afectado por el derecho de devolución del párrafo
  segundo: el de la deuda garantizada con derechos reales sobre los bienes transmitidos y no
  asumida, y `$0` en los demás casos. Una deuda sin derecho real no se deduce nunca y el párrafo
  segundo no le abre devolución, porque «esta obligación» es la del párrafo primero (ADR 031
  §2.3 y §3.1). La devolución exige la cuota, así que el módulo publica el importe y no la calcula
  (ADR 012 §5).
- La deuda deducible conserva su signo: como el art. 16, el art. 17 ordena deducir un importe y no
  lo acota en `$0` (ADR 031 §1).

## 6. Contrato de las entradas

`IsdDonationAssetValue`

- `market_value` — valor de mercado de los bienes y derechos donados (art. 9.2, párrafo segundo).
- `declared_value` — valor declarado por los interesados; `Absent` si no lo hay (arts. 9.2 y 9.3).
- `assets_are_real_estate` — el bien donado es inmueble (art. 9.3); la naturaleza del bien es un
  hecho del llamador.
- `cadastral_reference_value` — valor de referencia del catastro inmobiliario a la fecha de
  devengo; `Absent` cuando no exista o no pueda certificarse (art. 9.3).

`IsdDonationDeductibleAmounts`

- `charges_amount` — importe de las cargas que gravan los bienes donados (art. 16).
- `charges_meet_article_12_requirements` — la carga reúne los requisitos del art. 12.
- `debts_amount` — importe de las deudas que gravan los bienes donados (art. 17).
- `debts_secured_by_real_rights_on_donated_assets` — la deuda está garantizada con derechos reales
  que recaen sobre los mismos bienes transmitidos (art. 17, párrafo primero).
- `donee_feasibly_assumed_debt_payment` — el adquirente ha asumido fehacientemente la obligación de
  pagar la deuda garantizada (art. 17, párrafo primero).

`IsdDonationTaxableBase`

- `asset_value`, `deductible_charges` y `deductible_debts` — las tres salidas de los dos *scope*
  anteriores, en el orden del art. 9.1.b).

```catala-metadata
# Art. 9.1.b) de la Ley 29/1987 (base imponible de la donación), con las reglas de valoración
# de los apartados 2 y 3 y los dos preceptos que fijan qué cargas y deudas se deducen de ella
# (arts. 16 y 17).
declaration scope IsdDonationAssetValue:
  # Art. 9.2 ISD: «se considerará valor de los bienes y derechos su valor de mercado. No
  # obstante, si el valor declarado por los interesados es superior al valor de mercado, esa
  # magnitud se tomará como base imponible». El valor de mercado entra como dato del llamador:
  # el texto no fija reglas de valoración propias para la donación.
  input market_value content money
  input declared_value content optional of money
  # Art. 9.3 ISD: «En el caso de los bienes inmuebles, su valor será el valor de referencia
  # previsto en la normativa reguladora del catastro inmobiliario, a la fecha de devengo del
  # impuesto». Cuando no exista o no pueda certificarse, la base es «la mayor de las siguientes
  # magnitudes: el valor declarado por los interesados o el valor de mercado».
  input assets_are_real_estate content boolean
  input cadastral_reference_value content optional of money
  internal reference_value_certifiable content boolean
  output asset_value content money

declaration scope IsdDonationDeductibleAmounts:
  # Art. 16 ISD: «En las donaciones y demás transmisiones lucrativas "inter vivos"
  # equiparables, del valor de los bienes y derechos adquiridos se deducirán las cargas que
  # reúnan los requisitos establecidos en el artículo 12 de esta Ley».
  input charges_amount content money
  input charges_meet_article_12_requirements content boolean
  # Art. 17 ISD: «sólo serán deducibles las deudas que estuviesen garantizadas con derechos
  # reales que recaigan sobre los mismos bienes transmitidos, en el caso de que el adquirente
  # haya asumido fehacientemente la obligación de pagar la deuda garantizada».
  input debts_amount content money
  input debts_secured_by_real_rights_on_donated_assets content boolean
  input donee_feasibly_assumed_debt_payment content boolean
  # Las dos minoraciones conservan su signo: los arts. 16 y 17 ordenan deducir un importe y no
  # declaran que el resultado no pueda ser negativo; acotar en `$0` sin que el texto lo mande
  # corrige un dato fuera de dominio del llamador y lo esconde (ADR 003 §4.1 y §4.4, ADR 023 §2
  # y ADR 031 §1).
  output deductible_charges content money
  output deductible_debts content money
  # Art. 17, párrafo segundo ISD: «Si no asumiese fehacientemente esta obligación no será
  # deducible el importe de la deuda, sin perjuicio del derecho del adquirente a la devolución de
  # la porción de la cuota tributaria correspondiente a dicho importe». «Esta obligación» es la
  # del párrafo primero —«la obligación de pagar la deuda garantizada»—, de modo que la hipótesis
  # del párrafo segundo exige deuda garantizada con derechos reales sobre los bienes transmitidos
  # y no asumida. La salida es el importe afectado por el derecho de devolución —el de la deuda en
  # ese único caso y `$0` en los demás—, no «el importe no deducible»: una deuda sin derecho real
  # no se deduce nunca y el párrafo segundo no le abre devolución (ADR 031 §3.1). La devolución
  # exige la cuota, así que el scope publica el importe y no la calcula.
  output non_deductible_debt_amount content money

declaration scope IsdDonationTaxableBase:
  input asset_value content money
  input deductible_charges content money
  input deductible_debts content money
  internal net_value content money
  # Art. 9.1.b) ISD: «el valor neto de los bienes y derechos adquiridos, entendiéndose como tal
  # el valor de los bienes y derechos minorado por las cargas y deudas que fueren deducibles».
  output taxable_base content money
```

```catala
scope IsdDonationAssetValue:
  # Art. 9.3, párrafos primero y tercero: el valor de referencia sustituye al de mercado
  # en los bienes inmuebles cuando existe y la Dirección General del Catastro puede
  # certificarlo. La ausencia del dato es como el llamador declara las dos cosas que el
  # precepto llama «no exista valor de referencia o este no pueda ser certificado».
  definition reference_value_certifiable equals
    assets_are_real_estate and
      (match cadastral_reference_value with pattern
       -- Absent: false
       -- Present content value: true)

  # Art. 9.2: «se considerará valor de los bienes y derechos su valor de mercado. No
  # obstante, si el valor declarado por los interesados es superior al valor de mercado,
  # esa magnitud se tomará como base imponible». Es también la regla del párrafo tercero
  # del art. 9.3 para el inmueble sin valor de referencia certificable, porque el
  # precepto ordena allí «la mayor de las siguientes magnitudes: el valor declarado por
  # los interesados o el valor de mercado».
  label art_9_2_valor_de_mercado
  definition asset_value equals
    match declared_value with pattern
    -- Absent: market_value
    -- Present content declared: Money.max of market_value, declared

  # Art. 9.3: «En el caso de los bienes inmuebles, su valor será el valor de referencia
  # previsto en la normativa reguladora del catastro inmobiliario» y, si «el valor del
  # bien inmueble declarado por los interesados es superior a su valor de referencia, se
  # tomará aquel como base imponible».
  label art_9_3_valor_de_referencia
  exception art_9_2_valor_de_mercado
  definition asset_value
  under condition reference_value_certifiable
  consequence equals
    match cadastral_reference_value with pattern
    -- Absent: market_value
    -- Present content reference:
      match declared_value with pattern
      -- Absent: reference
      -- Present content declared: Money.max of reference, declared
```

El `Absent` del segundo `match` de `art_9_3_valor_de_referencia` es inalcanzable: la excepción
solo se aplica con `reference_value_certifiable` cierto, que ya exige `Present`. Está escrito para
que las dos ramas del opcional queden explícitas y el patrón no oculte ninguna (ADR 003 §4.2).

```catala
scope IsdDonationDeductibleAmounts:
  # Art. 16: «del valor de los bienes y derechos adquiridos se deducirán las cargas que
  # reúnan los requisitos establecidos en el artículo 12». El requisito es un hecho del
  # llamador; la cuantía de la carga es la que acredita. El precepto ordena deducir «el
  # importe» y no acota el resultado en `$0`: una carga negativa es un dato fuera de
  # dominio del llamador y el scope no la corrige ni la esconde (ADR 003 §4.1 y §4.4,
  # ADR 023 §2, ADR 031 §1).
  definition deductible_charges equals
    if charges_meet_article_12_requirements
    then charges_amount
    else $0

  # Art. 17, párrafo primero: «sólo serán deducibles las deudas que estuviesen
  # garantizadas con derechos reales que recaigan sobre los mismos bienes transmitidos, en
  # el caso de que el adquirente haya asumido fehacientemente la obligación de pagar la
  # deuda garantizada». Las dos circunstancias se exigen a la vez y ninguna se presume. El
  # importe de la deuda deducible conserva su signo por la misma razón que el de la carga
  # (ADR 031 §1).
  definition deductible_debts equals
    if debts_secured_by_real_rights_on_donated_assets and donee_feasibly_assumed_debt_payment
    then debts_amount
    else $0

  # Art. 17, párrafo primero: «sólo serán deducibles las deudas que estuviesen garantizadas
  # con derechos reales que recaigan sobre los mismos bienes transmitidos» (`:292`), y
  # párrafo segundo: «Si no asumiese fehacientemente esta obligación no será deducible el
  # importe de la deuda, sin perjuicio del derecho del adquirente a la devolución de la
  # porción de la cuota tributaria correspondiente a dicho importe» (`:294`). «Esta
  # obligación» es la del párrafo primero —«la obligación de pagar la deuda garantizada»—,
  # de modo que el importe afectado por el derecho de devolución es el de la deuda
  # garantizada con derechos reales sobre los bienes transmitidos y no asumida, y `$0` en
  # los demás casos: una deuda sin derecho real no se deduce nunca y el párrafo segundo no
  # le abre devolución (ADR 031 §2.3 y §3.1).
  definition non_deductible_debt_amount equals
    if debts_secured_by_real_rights_on_donated_assets and (not (donee_feasibly_assumed_debt_payment))
    then debts_amount
    else $0
```

```catala
scope IsdDonationTaxableBase:
  # Art. 9.1.b): «el valor neto de los bienes y derechos adquiridos, entendiéndose como
  # tal el valor de los bienes y derechos minorado por las cargas y deudas que fueren
  # deducibles». Las dos minoraciones son sumandos de la base y conservan el signo que el
  # llamador acredita: ni el art. 16 ni el art. 17 acotan su importe en `$0` (ADR 003 §4.1
  # y §4.4, ADR 023 §2, ADR 031 §1).
  definition net_value equals
    asset_value - deductible_charges - deductible_debts

  # El art. 9.1.b) no dice que el valor neto no pueda resultar negativo: unas cargas y
  # deudas que superan el valor de lo donado son un error del llamador y el signo se
  # conserva, sin acotar la base en `$0` donde la ley no lo manda (ADR 003 §4.1 y §4.4,
  # ADR 012 §5.6, ADR 031 §1).
  definition taxable_base equals net_value
```
