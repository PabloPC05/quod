> Module Isd_transfer_and_taxable_event

# Ley 29/1987 (ISD), art. 3, y Código Civil, arts. 618 y 619 — Calificación de la entrega y hecho imponible de la donación

*Módulo W5-ISD-01. Implementa el hecho imponible de la donación y de los demás negocios jurídicos gratuitos «inter vivos» (art. 3.1.b ISD), la exclusión de las personas jurídicas (art. 3.2 ISD) y la calificación civil de la entrega (arts. 618 y 619 del Código Civil), con las dos consecuencias que esa frontera arrastra en el IRPF: la renta del perceptor (art. 6.4 LIRPF) y la ganancia o pérdida del donante (arts. 33.1, 34.1.a y 36 LIRPF).*

## Alcance del módulo

- `IsdTransferClassification` — califica la entrega en una de las seis naturalezas de `IsdTransferNature` y publica sus tres consecuencias: la sujeción al ISD, la sujeción de la renta del perceptor al IRPF y la ganancia del donante en el IRPF.
- `IsdDonationTaxableEvent` — hecho imponible del art. 3.1 y exclusión del art. 3.2 para los incrementos de patrimonio obtenidos por personas jurídicas.

*Preceptos que este ticket **no** modela:*

- Art. 3.1.a) y 3.1.c) ISD: títulos sucesorios y seguros sobre la vida. La enumeración publica la naturaleza `SuccessionOrLifeInsurance` para que la calificación sea total y no devuelva «donación» por omisión ante una herencia (ADR 012 §1, precisión 3), pero su base, sus reducciones y su tarifa son de otros tickets.
- Art. 33.3.b) y 33.3.c) LIRPF: el primero es la razón por la que una adquisición por causa de muerte no genera ganancia en el transmitente; el segundo entra como hecho del llamador (`assets_covered_by_article_20_6`) y sus condiciones las comprueba `W5-ISD-04` sobre el art. 20.6 ISD (ADR 012 §2).
- Ley 27/2014 del Impuesto sobre Sociedades: la sujeción societaria de una renta que no nace del art. 3.1 ISD se rige por esa ley, que no está fijada en `sources/` para esta oleada; el módulo no la reproduce ni la parafrasea (ADR 003 §4.2, ADR 024 §5).
- ITP y AJD e IVA: las transmisiones onerosas quedan fuera de la oleada; el módulo solo publica que no son el hecho imponible de este impuesto.

## 1. Hecho imponible (art. 3.1 ISD)

###### Artículo 3. Hecho imponible.

1\. Constituye el hecho imponible:

a) La adquisición de bienes y derechos por herencia, legado o cualquier otro título sucesorio.

b) La adquisición de bienes y derechos por donación o cualquier otro negocio jurídico a título gratuito, «intervivos».

c) La percepción de cantidades por los beneficiarios de contratos de seguros sobre la vida, cuando el contratante sea persona distinta del beneficiario, salvo los supuestos expresamente regulados en el artículo 16.2, a), de la Ley del Impuesto sobre la Renta de las Personas Físicas y otras Normas Tributarias.

- **Modelado.** La letra b) no grava solo la donación: enumera dos supuestos, la donación y «cualquier otro negocio jurídico a título gratuito, «intervivos»». Por eso la enumeración `IsdTransferNature` tiene seis constructores y no cinco: `LucrativeInterVivos` y `RemuneratoryInterVivos` son las donaciones de los arts. 618 y 619 CC, `OtherGratuitousInterVivos` es la entrega gratuita que no llega a ser donación porque el llamador no acredita la liberalidad o la aceptación, y las tres restantes son las naturalezas que el precepto **no** grava por esta letra (ADR 024 §1).
- **Gratuidad frente a donación.** El único requisito que la letra b) pone a la cláusula residual es la gratuidad, no la calificación civil: la entrega gratuita sin liberalidad acreditada sigue siendo hecho imponible aunque no sea donación del Código Civil. Publicarla como `LucrativeInterVivos` afirmaría una donación que el texto no sostiene en esa rama (ADR 024 §1).

## 2. Exclusión de las personas jurídicas (art. 3.2 ISD)

2\. Los incrementos de patrimonio a que se refiere el número anterior, obtenidos por personas jurídicas, no están sujetos a este impuesto y se someterán al Impuesto sobre Sociedades.

- **Modelado.** La remisión alcanza solo a «los incrementos de patrimonio a que se refiere el número anterior», es decir a los que estarían sujetos al ISD por el art. 3.1. `IsdDonationTaxableEvent` publica la exclusión como hecho del perceptor (`recipient_is_legal_person`) y deja en `false` la sujeción societaria de las naturalezas que el art. 3.1 no grava: la entrega onerosa y el pago de una deuda exigible no son incrementos del número anterior y su tributación societaria, si la hay, no la declara este *scope* (ADR 024 §5).
- **No hay acumulación.** Los dos incisos del apartado 2 son una exclusión con destino, no una suma: para el mismo incremento y el mismo sujeto, o se está sujeto al ISD o se está sujeto al Impuesto sobre Sociedades, nunca a los dos.

## 3. La donación del art. 618 CC

###### Artículo 618.

La donación es un acto de liberalidad por el cual una persona dispone gratuitamente de una cosa en favor de otra, que la acepta.

- **Modelado.** El precepto exige tres hechos y ninguno se presume: la liberalidad (`liberality_proven`), la disposición gratuita —que es lo que el art. 3.1.b) ISD llama «a título gratuito»— y la aceptación del donatario (`donee_acceptance_proven`). Son pruebas del llamador, no operaciones aritméticas, conforme al ADR 003 §4.2 y §4.4 y al ADR 012 §1.
- **Sin liberalidad acreditada.** Una entrega gratuita a la que le falta la liberalidad o la aceptación no es esta donación, pero el art. 3.1.b) la grava igualmente: cae en `OtherGratuitousInterVivos` (ADR 024 §1).

## 4. La donación por méritos o servicios y la donación modal (art. 619 CC)

###### Artículo 619.

Es también donación la que se hace a una persona por sus méritos o por los servicios prestados al donante, siempre que no constituyan deudas exigibles, o aquella en que se impone al donatario un gravamen inferior al valor de lo donado.

- **Dos ramas que no son la misma figura.** Los méritos o servicios con deuda **no** exigible publican `RemuneratoryInterVivos`, porque la naturaleza toma el nombre de la causa; el gravamen inferior al valor de lo donado publica `LucrativeInterVivos`, porque el texto no menciona mérito ni servicio alguno y el gravamen minora la base (arts. 9.1.b y 16 ISD), no la naturaleza (ADR 024 §2).
- **La condición del art. 619 no es una negación artificial.** «Siempre que no constituyan deudas exigibles» se modela sobre la entrada positiva `service_constitutes_payable_debt`: es una condición del texto, no un `not condicion_B` para silenciar un `Conflict` (ADR 012 §1, precisión 1; `AGENTS.md` §1.2). Cuando la deuda **es** exigible la entrega no es donación y publica `PayableServicePayment`.
- **La aceptación rige también aquí.** El art. 623 CC perfecciona la donación «desde que el donante conoce la aceptación del donatario» y el art. 622 somete las remuneratorias a las disposiciones del título, de modo que `donee_acceptance_proven` se lee en las tres ramas de donación. Sin aceptación no hay donación del art. 619 y la entrega gratuita vuelve a la cláusula residual del art. 3.1.b) (ADR 024 §3).

## 5. La renta del perceptor que ya tributa en el ISD (art. 6.4 LIRPF)

###### Artículo 6. Hecho imponible.

4\. No estará sujeta a este impuesto la renta que se encuentre sujeta al Impuesto sobre Sucesiones y Donaciones.

- **Modelado.** `donee_income_subject_to_personal_income_tax` es la negación exacta de la sujeción al ISD: el precepto no dice que la donación no sea renta, dice que no está sujeta la renta **que se encuentre sujeta** al Impuesto sobre Sucesiones y Donaciones. Por eso el pago de una deuda exigible —que no es donación y no está sujeto al ISD— no puede ampararse en esta exclusión y es rendimiento del perceptor en el IRPF (ADR 012 §2).

## 6. La ganancia del donante (arts. 33.1 y 36 LIRPF)

###### Artículo 33. Concepto.

1\. Son ganancias y pérdidas patrimoniales las variaciones en el valor del patrimonio del contribuyente que se pongan de manifiesto con ocasión de cualquier alteración en la composición de aquél, salvo que por esta Ley se califiquen como rendimientos.

###### Artículo 36. Transmisiones a título lucrativo.

Cuando la adquisición o la transmisión hubiera sido a título lucrativo se aplicarán las reglas del artículo anterior, tomando por importe real de los valores respectivos aquéllos que resulten de la aplicación de las normas del Impuesto sobre Sucesiones y Donaciones, sin que puedan exceder del valor de mercado.

- **Modelado.** El *scope* no calcula la ganancia: publica si la hay. La donación —y también la entrega gratuita que no llega a serlo, porque es transmisión lucrativa en el sentido del art. 33.1— altera la composición del patrimonio del donante y su importe se mide por la diferencia del art. 34.1.a) con los valores del ISD que fija el art. 36, cuyo cálculo es de otro módulo (ADR 012 §2; ADR 024 §1).
- **Las tres excepciones que apagan la ganancia.** El pago de una deuda exigible y la contraprestación onerosa son rendimientos o alteraciones onerosas, no lucrativas; la adquisición por causa de muerte no produce ganancia en el transmitente por el art. 33.3.b); y la donación de empresas o participaciones del art. 20.6 ISD no la produce por el art. 33.3.c), hecho que entra como `assets_covered_by_article_20_6`.

## 7. Orden de calificación

El orden es el del texto y resuelve todas las combinaciones de los siete booleanos de entrada: se evalúa de arriba abajo y la primera fila que se cumple publica `transfer_nature` (ADR 024 §6).

| # | Condición (hechos del llamador) | `transfer_nature` | Precepto |
| :-: | :--- | :--- | :--- |
| 1 | `title_is_succession_or_life_insurance` | `SuccessionOrLifeInsurance` | ISD 3.1.a) y 3.1.c) |
| 2 | `merit_or_service_rendered_to_donor` **y** `service_constitutes_payable_debt` | `PayableServicePayment` | CC 619, primera parte; ADR 024 §4 |
| 3 | `onerous_consideration_paid` | `OnerousTransmission` | ISD 3.1.b), «a título gratuito» |
| 4 | `merit_or_service_rendered_to_donor` **y** **no** `service_constitutes_payable_debt` **y** `donee_acceptance_proven` | `RemuneratoryInterVivos` | CC 619, primera parte, y CC 623 |
| 5 | (`liberality_proven` **o** `donee_bears_charge_below_value`) **y** `donee_acceptance_proven` | `LucrativeInterVivos` | CC 618 y CC 619, segunda parte, con CC 623 |
| 6 | cualquier otra combinación | `OtherGratuitousInterVivos` | ISD 3.1.b), cláusula residual; ADR 024 §1 |

La deuda exigible del art. 619 CC manda sobre la contraprestación onerosa (fila 2 antes que fila 3): pagar una deuda exigible **es** entregar una contraprestación, y el supuesto específico describe la realidad con más precisión que la figura general del art. 3.1.b) (ADR 024 §4). La prelación es editorial, porque las dos naturalezas no lucrativas producen las mismas tres consecuencias.

## 8. Tipos del módulo

`catala-metadata` congelada por el Planner para este ticket (huella `a7bea0816b0b6229015d8ab67e91d73f90755755f853211b310b121517dee387`, la de la recongelación del ADR 024). El Coder la pega completa y sin cambios.

```catala-metadata
# Arts. 618 y 619 del Código Civil y art. 3.1.b) de la Ley 29/1987: calificación de la entrega
# y hecho imponible de la donación. Las naturalezas que grava el art. 3.1.b) son las gratuitas
# «inter vivos» —la donación de los arts. 618 y 619 y «cualquier otro negocio jurídico a título
# gratuito»—; el título sucesorio y el seguro sobre la vida lo están por los arts. 3.1.a) y 3.1.c).
# Las dos no lucrativas son la renta o la contraprestación del perceptor en el IRPF (art. 6.4
# LIRPF) o en el ITP y AJD, fuera de esta oleada.
declaration enumeration IsdTransferNature:
  -- LucrativeInterVivos
  -- RemuneratoryInterVivos
  # Art. 3.1.b) ISD: «cualquier otro negocio jurídico a título gratuito, «intervivos»». Es la
  # entrega gratuita que no llega a ser donación porque el llamador no acredita la liberalidad o
  # la aceptación, y la cláusula residual del precepto la sujeta igualmente al impuesto (ADR 024 §1).
  -- OtherGratuitousInterVivos
  -- PayableServicePayment
  -- OnerousTransmission
  -- SuccessionOrLifeInsurance

declaration scope IsdTransferClassification:
  # Art. 618 CC: «La donación es un acto de liberalidad por el cual una persona dispone
  # gratuitamente de una cosa en favor de otra, que la acepta». La liberalidad y la aceptación
  # son hechos que solo el llamador puede acreditar; el scope no los presume.
  input liberality_proven content boolean
  # Art. 618 CC, «en favor de otra, que la acepta», y art. 623 CC: «La donación se perfecciona
  # desde que el donante conoce la aceptación del donatario». La aceptación es requisito de toda
  # donación, también de las dos ramas del art. 619 (art. 622 CC), no solo de la del art. 618
  # (ADR 024 §3).
  input donee_acceptance_proven content boolean
  # Art. 619 CC: «Es también donación la que se hace a una persona por sus méritos o por los
  # servicios prestados al donante, siempre que no constituyan deudas exigibles».
  input merit_or_service_rendered_to_donor content boolean
  input service_constitutes_payable_debt content boolean
  # Art. 619 CC, segunda parte: «o aquella en que se impone al donatario un gravamen inferior
  # al valor de lo donado». El gravamen no excluye la donación: minora la base (arts. 9.1.b y
  # 16), y por eso la naturaleza sigue siendo lucrativa.
  input donee_bears_charge_below_value content boolean
  # Art. 3.1.b) ISD: la adquisición se hace «a título gratuito».
  input onerous_consideration_paid content boolean
  # Arts. 3.1.a) y 3.1.c) ISD: títulos sucesorios y seguros sobre la vida. Fuera del alcance de
  # la Oleada 5B, que solo modela la donación: se declaran para que la clasificación sea total.
  input title_is_succession_or_life_insurance content boolean
  # Art. 33.3.c) LIRPF: «No existe ganancia o pérdida patrimonial [...] con ocasión de las
  # transmisiones lucrativas de empresas o participaciones a las que se refiere el apartado 6
  # del artículo 20 de la Ley 29/1987». Lo decide el ticket W5-ISD-04, que modela el art. 20.6.
  input assets_covered_by_article_20_6 content boolean
  internal article_618_donation content boolean
  internal article_619_donation content boolean
  output transfer_nature content IsdTransferNature
  output subject_to_inheritance_and_gift_tax content boolean
  # Art. 6.4 LIRPF: «No estará sujeta a este impuesto la renta que se encuentre sujeta al
  # Impuesto sobre Sucesiones y Donaciones». Es la negación exacta de la sujeción al ISD.
  output donee_income_subject_to_personal_income_tax content boolean
  # Arts. 33.1, 34.1.a) y 36 LIRPF: la donación es una alteración en la composición del
  # patrimonio del donante y su ganancia o pérdida se mide por la diferencia entre los valores
  # de adquisición y de transmisión, tomando este último de las normas del ISD. La entrega
  # gratuita que no llega a ser donación también es transmisión lucrativa (ADR 024 §1).
  output donor_capital_gain_subject_to_personal_income_tax content boolean

declaration scope IsdDonationTaxableEvent:
  input transfer_nature content IsdTransferNature
  # Art. 3.2 ISD: «Los incrementos de patrimonio a que se refiere el número anterior, obtenidos
  # por personas jurídicas, no están sujetos a este impuesto y se someterán al Impuesto sobre
  # Sociedades».
  input recipient_is_legal_person content boolean
  output subject_to_inheritance_and_gift_tax content boolean
  # Art. 3.2 ISD: la remisión alcanza solo a los incrementos del número anterior, es decir a los
  # que estarían sujetos al ISD; la renta societaria que no nace de ellos se integra por la
  # normativa del Impuesto sobre Sociedades, que este scope no declara (ADR 024 §5).
  output subject_to_corporate_income_tax content boolean
```

## 9. Implementación

```catala
scope IsdTransferClassification:
  # Art. 618 CC: la donación exige liberalidad, disposición gratuita y aceptación. La
  # disposición gratuita es el presupuesto de la letra b) del art. 3.1 ISD y no una entrada
  # propia: la niega `onerous_consideration_paid`.
  definition article_618_donation equals
    liberality_proven and donee_acceptance_proven

  # Art. 619 CC: «Es también donación» la de méritos o servicios que no constituyen deuda
  # exigible y la que impone al donatario un gravamen inferior al valor de lo donado. Las dos
  # ramas exigen aceptación (arts. 622 y 623 CC, ADR 024 §3).
  definition article_619_donation equals
    donee_acceptance_proven
    and ((merit_or_service_rendered_to_donor and not (service_constitutes_payable_debt))
         or donee_bears_charge_below_value)

  # Orden de calificación del ADR 024 §6, que es el del texto: el título sucesorio y el seguro
  # sobre la vida salen primero (arts. 3.1.a y 3.1.c ISD), después la deuda exigible del
  # art. 619 CC (ADR 024 §4), después la contraprestación onerosa (art. 3.1.b ISD), después las
  # dos donaciones del Código Civil y, si ninguna se cumple, la cláusula residual del art. 3.1.b).
  definition transfer_nature equals
    let remuneratory_donation equals
      merit_or_service_rendered_to_donor
      and not (service_constitutes_payable_debt)
      and donee_acceptance_proven in
    let lucrative_donation equals
      article_618_donation
      or (article_619_donation and donee_bears_charge_below_value) in
    if title_is_succession_or_life_insurance then
      SuccessionOrLifeInsurance
    else if merit_or_service_rendered_to_donor and service_constitutes_payable_debt then
      PayableServicePayment
    else if onerous_consideration_paid then
      OnerousTransmission
    else if remuneratory_donation then
      RemuneratoryInterVivos
    else if lucrative_donation then
      LucrativeInterVivos
    else
      OtherGratuitousInterVivos

  # Art. 3.1 ISD: las cuatro naturalezas que grava el precepto. La entrega onerosa no es «a
  # título gratuito» y el pago de una deuda exigible no es donación ni negocio gratuito.
  definition subject_to_inheritance_and_gift_tax equals
    match transfer_nature with pattern
    -- LucrativeInterVivos: true
    -- RemuneratoryInterVivos: true
    -- OtherGratuitousInterVivos: true
    -- PayableServicePayment: false
    -- OnerousTransmission: false
    -- SuccessionOrLifeInsurance: true

  # Art. 6.4 LIRPF: es la negación exacta de la sujeción al ISD. La renta que no está sujeta al
  # ISD —el pago de una deuda exigible y la contraprestación onerosa— es rendimiento del
  # perceptor en el IRPF (ADR 012 §2).
  definition donee_income_subject_to_personal_income_tax equals
    not (subject_to_inheritance_and_gift_tax)

  # Arts. 33.1, 34.1.a y 36 LIRPF: la transmisión lucrativa genera ganancia en el donante, salvo
  # la donación de empresas o participaciones del art. 20.6 ISD, que el art. 33.3.c) LIRPF deja
  # sin ganancia. La adquisición por causa de muerte no la genera (art. 33.3.b), y la entrega
  # onerosa o el pago de una deuda son rendimientos, no alteraciones lucrativas.
  definition donor_capital_gain_subject_to_personal_income_tax equals
    match transfer_nature with pattern
    -- LucrativeInterVivos: not (assets_covered_by_article_20_6)
    -- RemuneratoryInterVivos: not (assets_covered_by_article_20_6)
    -- OtherGratuitousInterVivos: not (assets_covered_by_article_20_6)
    -- PayableServicePayment: false
    -- OnerousTransmission: false
    -- SuccessionOrLifeInsurance: false

scope IsdDonationTaxableEvent:
  # Art. 3.1 ISD: el hecho imponible alcanza a las cuatro naturalezas del precepto. La entrega
  # onerosa y el pago de una deuda exigible quedan fuera.
  definition subject_to_inheritance_and_gift_tax equals
    match transfer_nature with pattern
    -- LucrativeInterVivos: not (recipient_is_legal_person)
    -- RemuneratoryInterVivos: not (recipient_is_legal_person)
    -- OtherGratuitousInterVivos: not (recipient_is_legal_person)
    -- SuccessionOrLifeInsurance: not (recipient_is_legal_person)
    -- PayableServicePayment: false
    -- OnerousTransmission: false

  # Art. 3.2 ISD: los incrementos del número anterior obtenidos por personas jurídicas no están
  # sujetos al ISD y se someten al Impuesto sobre Sociedades. La remisión no alcanza a las
  # entregas que el art. 3.1 no grava (ADR 024 §5).
  definition subject_to_corporate_income_tax equals
    match transfer_nature with pattern
    -- LucrativeInterVivos: recipient_is_legal_person
    -- RemuneratoryInterVivos: recipient_is_legal_person
    -- OtherGratuitousInterVivos: recipient_is_legal_person
    -- SuccessionOrLifeInsurance: recipient_is_legal_person
    -- PayableServicePayment: false
    -- OnerousTransmission: false
```
