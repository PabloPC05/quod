> Module Lgt_enforcement_surcharges

# W6-LGT-03 — Recargos del período ejecutivo: 5, 10 y 20 por ciento, incompatibilidad entre sí y compatibilidad con los intereses de demora

Determina el recargo del período ejecutivo que resulta exigible y su importe —el devengo y los tres
tipos incompatibles del art. 28 de la Ley 58/2003, la prelación del cobro de los apartados 2 a 4 y la
exclusión de la asistencia mutua del apartado 6— y publica la relación de ese recargo con los
intereses de demora del período ejecutivo: qué recargo los deja convivir con él, desde y hasta qué
fecha corren y sobre qué base se aplican (art. 28.5 de la Ley y arts. 72.1 y 72.2 del Reglamento
general de recaudación).

## Alcance del módulo

- `LgtEnforcementSurcharge` — el recargo exigible: el tipo único de la enumeración, su porcentaje en
  fracción y el importe sobre la totalidad de la deuda no ingresada en período voluntario (arts. 28.1
  a 28.4 y 28.6).
- `LgtEnforcementInterestCompatibility` — la compatibilidad del recargo con los intereses de demora
  del período ejecutivo, la base sobre la que se aplican y la ventana de devengo (art. 28.5 y
  arts. 72.1 y 72.2 RGR).

*Preceptos del bloque que **no** se modelan aquí:*

- Art. 28.1, primera frase, y art. 161: el devengo se produce «con el inicio de dicho período», pero
  cuándo empieza el período ejecutivo es un acto del procedimiento de recaudación, no una regla de
  cuantificación; entra como fecha del llamador.
- Art. 62.5: el plazo de pago de las deudas apremiadas pertenece al procedimiento de apremio, fuera
  del alcance de la oleada (ADR 018 §10); su cumplimiento llega como hecho ya calificado
  (`paid_before_reduced_enforcement_deadline`).
- RGR 72.1, párrafo segundo: la deuda satisfecha totalmente antes de que concluya el plazo del
  art. 62.5, sin suspensión, aplazamiento ni fraccionamiento, es la misma frontera que el art. 28.3 y
  no se duplica: la clasificación del recargo ya la resuelve.
- RGR 72.3 y 72.4: el tipo de interés aplicable y la forma de liquidarlo los fija la normativa
  tributaria o presupuestaria y el procedimiento de recaudación; el tipo es un dato del llamador en
  el módulo que lo necesita (`Lgt_late_payment_interest`).
- RGR 72.5: el importe mínimo de liquidación que fija el Ministro de Economía y Hacienda es una cifra
  que no está en `sources/` y entra, si acaso, como dato del llamador (ADR 018 §16).

## 1. Devengo, tipos e incompatibilidad (art. 28.1)

###### Artículo 28. Recargos del período ejecutivo.

1\. Los recargos del período ejecutivo se devengan con el inicio de dicho período, de acuerdo con lo establecido en el artículo 161 de esta ley.

Los recargos del período ejecutivo son de tres tipos: recargo ejecutivo, recargo de apremio reducido y recargo de apremio ordinario.

Dichos recargos son incompatibles entre sí y se calculan sobre la totalidad de la deuda no ingresada en período voluntario.

- **Modelado.** `LgtEnforcementSurcharge.enforcement_surcharge_type` publica **un solo** recargo: el
  texto declara los tres «incompatibles entre sí», así que el scope nunca suma dos tipos ni devuelve
  una lista. Los cuatro constructores de la enumeración son los tres recargos del párrafo segundo y
  el supuesto de no devengo del art. 28.6.
- La base del cálculo es la que nombra el párrafo tercero —«la totalidad de la deuda no ingresada en
  período voluntario»— y entra como importe del llamador (`unpaid_in_voluntary_period_amount`): la
  liquidación de la deuda no es de este módulo.

## 2. Recargo ejecutivo del 5 por ciento (art. 28.2)

2\. El recargo ejecutivo será del cinco por ciento y se aplicará cuando se satisfaga la totalidad de la deuda no ingresada en periodo voluntario antes de la notificación de la providencia de apremio.

- **Modelado.** El 5 por ciento se aplica con un único hecho: que la deuda se haya satisfecho por
  completo antes de la notificación de la providencia de apremio (`paid_before_enforcement_notice`).
  La notificación y su fecha son actos del procedimiento y los acredita el llamador.
- El porcentaje se publica como fracción en `[0, 1]` —`0.05`, `0.10` y `0.20`— y no en escala 0–100
  (ADR 003 §3.e.2).

## 3. Recargo de apremio reducido del 10 por ciento (art. 28.3)

3\. El recargo de apremio reducido será del 10 por ciento y se aplicará cuando se satisfaga la totalidad de la deuda no ingresada en periodo voluntario y el propio recargo antes de la finalización del plazo previsto en el apartado 5 del artículo 62 de esta ley para las deudas apremiadas.

- **Modelado.** El 10 por ciento entra con su propio hecho ya calificado
  (`paid_before_reduced_enforcement_deadline`): el módulo no reconstruye el plazo del art. 62.5 ni
  comprueba que el pago alcance también «el propio recargo», que es una circunstancia del
  procedimiento (ADR 018 §10).
- La prelación es la del cobro, así que el recargo reducido solo se aplica cuando no concurre antes el
  hecho del art. 28.2: un pago anterior a la providencia de apremio es también anterior al plazo del
  art. 62.5 y el texto le da el tipo menor.

## 4. Recargo de apremio ordinario del 20 por ciento (art. 28.4)

4\. El recargo de apremio ordinario será del 20 por ciento y será aplicable cuando no concurran las circunstancias a las que se refieren los apartados 2 y 3 de este artículo.

- **Modelado.** El 20 por ciento es la rama residual del texto —«cuando no concurran las
  circunstancias a las que se refieren los apartados 2 y 3»—, de modo que la cadena de decisión se
  resuelve sin ninguna condición negativa escrita a mano: es el último caso de la prelación.

## 5. Compatibilidad con los intereses de demora (art. 28.5)

5\. El recargo de apremio ordinario es compatible con los intereses de demora. Cuando resulte exigible el recargo ejecutivo o el recargo de apremio reducido no se exigirán los intereses de demora devengados desde el inicio del período ejecutivo.

- **Modelado.** `LgtEnforcementInterestCompatibility.interest_chargeable_from_enforcement_start` es
  cierto con el recargo de apremio ordinario y falso con el ejecutivo y el reducido: la exclusión de
  la segunda frase alcanza **exactamente** a los dos recargos que nombra.
- El supuesto de no devengo del art. 28.6 no está en la lista de la exclusión, así que los intereses
  del período ejecutivo se siguen exigiendo desde su inicio (RGR 72.1 y art. 72 bis).

## 6. Asistencia mutua (art. 28.6)

6\. No se devengarán los recargos del periodo ejecutivo en el caso de deudas de titularidad de otros Estados o de entidades internacionales o supranacionales cuya actuación recaudatoria se realice en el marco de la asistencia mutua, salvo que la normativa sobre dicha asistencia establezca otra cosa.

- **Modelado.** La asistencia mutua es un supuesto de **no devengo**, no un cuarto tipo de recargo: se
  publica con el constructor `NoEnforcementSurcharge` de la enumeración y con porcentaje `0`.
- Puede concurrir con cualquiera de las tres ramas de la prelación, así que se modela como excepción
  encadenada sobre la regla general, nunca como una condición negativa dentro de ella (AGENTS.md
  §1.2; ADR 003 §4.4.3).
- La salvedad final —«salvo que la normativa sobre dicha asistencia establezca otra cosa»— es la
  frontera del hecho del llamador: si esa normativa establece otra cosa, `mutual_assistance_debt`
  llega a falso.

## 7. Interés de demora del período ejecutivo (RGR 72.1 y 72.2)

###### Artículo 72. Interés de demora del periodo ejecutivo.

1\. Las cantidades adeudadas devengarán interés de demora desde el inicio del periodo ejecutivo hasta la fecha de su ingreso.

Cuando sin mediar suspensión, aplazamiento o fraccionamiento una deuda se satisfaga totalmente antes de que concluya el plazo establecido en el artículo 62.5 de la Ley 58/2003, de 17 de diciembre, General Tributaria, para el pago de las deudas apremiadas, no se exigirán los intereses de demora devengados desde el inicio del periodo ejecutivo.

2\. La base sobre la que se aplicará el tipo de interés no incluirá el recargo de apremio.

- **Modelado.** La ventana de devengo del párrafo primero es la que publica el scope: empieza el día
  del inicio del período ejecutivo y termina la fecha del ingreso
  (`enforcement_interest_start_date` y `enforcement_interest_end_date`). Las dos fechas son datos del
  llamador; el cómputo de días y el tipo no son de este módulo.
- El párrafo segundo del apartado 1 no añade un hecho nuevo: describe el mismo supuesto del art. 28.3
  —pago total dentro del plazo del art. 62.5— y su consecuencia es la que ya publica
  `interest_chargeable_from_enforcement_start`.
- El apartado 2 fija la base: `enforcement_interest_base` es la deuda no ingresada, **sin** el
  recargo. El recargo no es una entrada de este scope, de modo que la exclusión del precepto se cumple
  por construcción y no hay segundo producto ni segundo redondeo.

## 8. Contrato de las entradas

`LgtEnforcementSurcharge`

- `mutual_assistance_debt` — la deuda es de titularidad de otros Estados o de entidades
  internacionales o supranacionales y su recaudación se realiza en el marco de la asistencia mutua
  (art. 28.6); `false` cuando esa normativa establece otra cosa.
- `unpaid_in_voluntary_period_amount` — la totalidad de la deuda no ingresada en período voluntario,
  que es la base del recargo (art. 28.1, párrafo tercero).
- `paid_before_enforcement_notice` — la deuda se satisfizo por completo antes de la notificación de la
  providencia de apremio (art. 28.2).
- `paid_before_reduced_enforcement_deadline` — la deuda y el propio recargo se satisfacieron antes de
  la finalización del plazo del art. 62.5 (art. 28.3).

`LgtEnforcementInterestCompatibility`

- `enforcement_surcharge_type` — el recargo exigible que publica `LgtEnforcementSurcharge`; se recibe
  ya clasificado para que la prelación se resuelva una sola vez.
- `enforcement_period_start_date` — la fecha de inicio del período ejecutivo (art. 28.1 y RGR 72.1).
- `payment_date` — la fecha del ingreso de la deuda apremiada (RGR 72.1).
- `unpaid_in_voluntary_period_amount` — la deuda no ingresada sobre la que se calculan los intereses,
  sin el recargo de apremio (RGR 72.2).

```catala-metadata
declaration enumeration LgtEnforcementSurchargeType:
  # Art. 28.1: los tres recargos del período ejecutivo, que son incompatibles entre sí.
  -- Executive
  -- ReducedEnforcement
  -- OrdinaryEnforcement
  -- NoEnforcementSurcharge

declaration scope LgtEnforcementSurcharge:
  # Arts. 28.1 a 28.4 y 28.6: 5, 10 y 20 por ciento sobre la totalidad de la deuda no ingresada en
  # período voluntario, con el orden de prelación y la exclusión de la asistencia mutua.
  input mutual_assistance_debt content boolean
  input unpaid_in_voluntary_period_amount content money
  input paid_before_enforcement_notice content boolean
  input paid_before_reduced_enforcement_deadline content boolean
  internal surcharge_type content LgtEnforcementSurchargeType
  output enforcement_surcharge_type content LgtEnforcementSurchargeType
  output applicable_surcharge_percentage content decimal
  output enforcement_surcharge_amount content money

declaration scope LgtEnforcementInterestCompatibility:
  # Art. 28.5 y art. 26.2.d); RGR 72.1 y 72.2: el recargo de apremio ordinario es compatible con los
  # intereses de demora, los otros dos no los devengan desde el inicio del período ejecutivo, y la
  # base de los intereses no incluye el recargo de apremio.
  input enforcement_surcharge_type content LgtEnforcementSurchargeType
  input enforcement_period_start_date content date
  input payment_date content date
  input unpaid_in_voluntary_period_amount content money
  output interest_chargeable_from_enforcement_start content boolean
  output enforcement_interest_base content money
  output enforcement_interest_start_date content date
  output enforcement_interest_end_date content date
```

```catala
scope LgtEnforcementSurcharge:
  # Arts. 28.2 a 28.4: la prelación es la del cobro. El 5 por ciento se aplica «cuando se
  # satisfaga la totalidad de la deuda no ingresada en periodo voluntario antes de la
  # notificación de la providencia de apremio», el 10 por ciento cuando se satisfaga «antes
  # de la finalización del plazo previsto en el apartado 5 del artículo 62» y el 20 por
  # ciento «cuando no concurran las circunstancias a las que se refieren los apartados 2 y
  # 3». Una sola definición, porque el art. 28.1 declara los tres recargos incompatibles
  # entre sí: no se suma nunca más de un recargo.
  label art_28_2_a_28_4_prelacion_del_cobro
  definition surcharge_type equals
    if paid_before_enforcement_notice then Executive
    else if paid_before_reduced_enforcement_deadline then ReducedEnforcement
    else OrdinaryEnforcement

  # Art. 28.6: «No se devengarán los recargos del periodo ejecutivo en el caso de deudas de
  # titularidad de otros Estados o de entidades internacionales o supranacionales cuya
  # actuación recaudatoria se realice en el marco de la asistencia mutua, salvo que la
  # normativa sobre dicha asistencia establezca otra cosa.» Es un supuesto de no devengo que
  # puede concurrir con cualquiera de los tres recargos, así que se modela como excepción
  # encadenada sobre la regla general y no con una condición negativa dentro de ella
  # (AGENTS.md §1.2).
  label art_28_6_asistencia_mutua
  exception art_28_2_a_28_4_prelacion_del_cobro
  definition surcharge_type
  under condition mutual_assistance_debt
  consequence equals
    NoEnforcementSurcharge

  # Art. 28.1: el recargo publicado es el mismo tipo único que resuelve la prelación, no una
  # segunda clasificación.
  definition enforcement_surcharge_type equals surcharge_type

  # Arts. 28.2, 28.3 y 28.4: los tres tipos del texto en fracción de la unidad —5 por ciento
  # es 0.05— (ADR 003 §3.e.2). El supuesto de no devengo del art. 28.6 no tiene tipo.
  definition applicable_surcharge_percentage equals
    match surcharge_type with pattern
    -- Executive: 5%
    -- ReducedEnforcement: 10%
    -- OrdinaryEnforcement: 20%
    -- NoEnforcementSurcharge: 0%

  # Art. 28.1: «se calculan sobre la totalidad de la deuda no ingresada en período
  # voluntario». Un solo producto de un importe por un tipo, que redondea al céntimo una sola
  # vez (ADR 003 §3.d). Sin deuda no ingresada el producto es de cero.
  definition enforcement_surcharge_amount equals
    unpaid_in_voluntary_period_amount * applicable_surcharge_percentage
```

```catala
scope LgtEnforcementInterestCompatibility:
  # Art. 28.5: «El recargo de apremio ordinario es compatible con los intereses de demora.
  # Cuando resulte exigible el recargo ejecutivo o el recargo de apremio reducido no se
  # exigirán los intereses de demora devengados desde el inicio del período ejecutivo.» La
  # exclusión alcanza exactamente a los dos recargos que la frase nombra; con el recargo de
  # apremio ordinario y con el supuesto de no devengo del art. 28.6 los intereses del período
  # ejecutivo se siguen exigiendo desde su inicio (RGR 72.1 y art. 72 bis).
  definition interest_chargeable_from_enforcement_start equals
    match enforcement_surcharge_type with pattern
    -- Executive: false
    -- ReducedEnforcement: false
    -- OrdinaryEnforcement: true
    -- NoEnforcementSurcharge: true

  # RGR 72.2: «La base sobre la que se aplicará el tipo de interés no incluirá el recargo de
  # apremio.» La base es la deuda no ingresada que entrega el llamador; el recargo no es una
  # entrada del scope, así que la exclusión se cumple por construcción y el scope no vuelve a
  # multiplicar por ningún porcentaje.
  definition enforcement_interest_base equals unpaid_in_voluntary_period_amount

  # RGR 72.1, párrafo primero: «Las cantidades adeudadas devengarán interés de demora desde el
  # inicio del periodo ejecutivo hasta la fecha de su ingreso.» Las dos fechas son datos del
  # llamador; la ventana que publica el scope es la que el precepto nombra.
  definition enforcement_interest_start_date equals enforcement_period_start_date
  definition enforcement_interest_end_date equals payment_date
```
