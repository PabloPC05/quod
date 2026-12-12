> Using Isd_transfer_and_taxable_event

# Tests (Oracle) — W5-ISD-01 Calificación de la entrega (donación del art. 618 CC frente a deuda exigible del art. 619 CC) y hecho imponible de la donación

Oracle ciego: cada valor esperado de este fichero está deducido a mano del texto legal fijado, sin
ejecutar el módulo y sin haber leído el código del Coder ni sus tests (`AGENTS.md` §2 y §5.2).
Fuente única: `sources/isd_29_1987/2026/BOE-A-1987-28141.md` (BOE-A-1987-28141, commit
`ecc4d995586c21893790b4a1b83594d88cdb9b58`), art. 3 (líneas 120-130);
`sources/aux/2026/BOE-A-1889-4763.md` (BOE-A-1889-4763, commit
`c95157bae0d7f24a9b5ade37aa6682854793658a`), arts. 618 y 619 (líneas 6536-6542); y
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764, commit
`688dc2066620c95c604b1d2673bcc8e1b8c5386b`), arts. 6.4 (294), 33.1 (1402-1404) y 36 (1520-1526).

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`a7bea0816b0b6229015d8ab67e91d73f90755755f853211b310b121517dee387`. Los dos *scopes* del ticket son
`IsdTransferClassification` y `IsdDonationTaxableEvent`, y todos los escenarios de este fichero se
declaran con el prefijo `Test_W5ISD01_`.

El ticket **no maneja ni un solo importe**: declara siete hechos booleanos del llamador más un octavo
(`assets_covered_by_article_20_6`) y publica una enumeración y cinco booleanos. Por eso este fichero
no tiene umbrales en dinero (`boundary_thresholds` del backlog vacío), ni clases de borde
(`edge_classes` vacías), ni redondeo que fijar (ADR 003 §3): la única frontera que se prueba es cada
una de las seis ramas de la calificación y la tabla de consecuencias.

## 0. Texto fijado que se aplica

```text
###### Artículo 3. Hecho imponible.

1\. Constituye el hecho imponible:

a) La adquisición de bienes y derechos por herencia, legado o cualquier otro título sucesorio.

b) La adquisición de bienes y derechos por donación o cualquier otro negocio jurídico a título gratuito, «intervivos».

c) La percepción de cantidades por los beneficiarios de contratos de seguros sobre la vida, cuando el contratante sea persona distinta del beneficiario, salvo los supuestos expresamente regulados en el artículo 16.2, a), de la Ley del Impuesto sobre la Renta de las Personas Físicas y otras Normas Tributarias.

2\. Los incrementos de patrimonio a que se refiere el número anterior, obtenidos por personas jurídicas, no están sujetos a este impuesto y se someterán al Impuesto sobre Sociedades.
```

```text
###### Artículo 618.

La donación es un acto de liberalidad por el cual una persona dispone gratuitamente de una cosa en favor de otra, que la acepta.

###### Artículo 619.

Es también donación la que se hace a una persona por sus méritos o por los servicios prestados al donante, siempre que no constituyan deudas exigibles, o aquella en que se impone al donatario un gravamen inferior al valor de lo donado.
```

```text
4\. No estará sujeta a este impuesto la renta que se encuentre sujeta al Impuesto sobre Sucesiones y Donaciones.

###### Artículo 33. Concepto.

1\. Son ganancias y pérdidas patrimoniales las variaciones en el valor del patrimonio del contribuyente que se pongan de manifiesto con ocasión de cualquier alteración en la composición de aquél, salvo que por esta Ley se califiquen como rendimientos.

###### Artículo 36. Transmisiones a título lucrativo.

Cuando la adquisición o la transmisión hubiera sido a título lucrativo se aplicarán las reglas del artículo anterior, tomando por importe real de los valores respectivos aquéllos que resulten de la aplicación de las normas del Impuesto sobre Sucesiones y Donaciones, sin que puedan exceder del valor de mercado.
```

## 1. Cómo se deduce cada salida, a mano

### 1.1 La calificación (`transfer_nature`)

El art. 3.1.b) grava dos supuestos y solo dos: «la adquisición de bienes y derechos **por donación**»
y «**cualquier otro negocio jurídico a título gratuito, «intervivos»**». La donación la definen los
arts. 618 y 619 CC, y la enumeración congelada tiene una variante por cada uno de esos supuestos, más
las dos figuras no gratuitas y el título de los arts. 3.1.a) y 3.1.c). La lectura, precepto a
precepto, da este orden de exclusión (ADR 024 §6), que se evalúa de arriba abajo:

| # | Hechos afirmados por el llamador | `transfer_nature` | Precepto |
| :-: | :--- | :--- | :--- |
| 1 | `title_is_succession_or_life_insurance` | `SuccessionOrLifeInsurance` | ISD 3.1.a) y 3.1.c) |
| 2 | `merit_or_service_rendered_to_donor` **y** `service_constitutes_payable_debt` | `PayableServicePayment` | CC 619, primera parte |
| 3 | `onerous_consideration_paid` | `OnerousTransmission` | ISD 3.1.b), «a título gratuito» |
| 4 | `merit_or_service_rendered_to_donor` **y no** `service_constitutes_payable_debt` **y** `donee_acceptance_proven` | `RemuneratoryInterVivos` | CC 619, primera parte, con CC 623 |
| 5 | (`liberality_proven` **o** `donee_bears_charge_below_value`) **y** `donee_acceptance_proven` | `LucrativeInterVivos` | CC 618 y CC 619, segunda parte, con CC 623 |
| 6 | cualquier otra combinación | `OtherGratuitousInterVivos` | ISD 3.1.b), cláusula residual |

Las cinco deducciones que hacen falta para leer la tabla sin olfato:

1. **La aceptación es requisito de toda donación.** El art. 618 CC la exige en su propia definición
   («en favor de otra, que la acepta») y el art. 619 empieza con «Es **también** donación»: añade la
   causa, no una figura exenta de aceptación (ADR 024 §3). Una entrega gratuita sin aceptación
   acreditada no es donación, pero **sigue siendo gratuita** y el art. 3.1.b) la grava por su
   cláusula residual: `OtherGratuitousInterVivos` (ADR 024 §1).
2. **La liberalidad sola no basta sin aceptación** (art. 618 CC) y **la aceptación sola tampoco** sin
   liberalidad ni gravamen ni méritos, porque entonces no hay donación de los arts. 618 ni 619 que
   afirmar: las dos caen en la cláusula residual. La consecuencia tributaria es la misma que la de la
   donación, y esa es justamente la razón de que el precepto tenga cláusula residual.
3. **«Siempre que no constituyan deudas exigibles»** es una condición de la donación remuneratoria y
   se aplica sobre la entrada positiva `service_constitutes_payable_debt` (ADR 012 §1, precisión 1):
   con deuda exigible no hay donación del art. 619, sino pago de un servicio.
4. **El gravamen inferior al valor no excluye la donación**: el art. 619 dice que también es donación
   la que lo impone, y el texto no menciona mérito ni servicio alguno, así que la naturaleza es
   `LucrativeInterVivos` y no `RemuneratoryInterVivos` (ADR 024 §2).
5. **La deuda exigible manda sobre la contraprestación onerosa**: el art. 619 nombra el supuesto
   concreto y lo excluye de la donación, y `OnerousTransmission` es la figura general; publicar la
   general dejaría la entrada del art. 619 prácticamente muerta (ADR 024 §4).

### 1.2 Las tres consecuencias de la calificación

| `transfer_nature` | `subject_to_inheritance_and_gift_tax` | `donee_income_subject_to_personal_income_tax` | `donor_capital_gain_subject_to_personal_income_tax` |
| :--- | :--- | :--- | :--- |
| `LucrativeInterVivos` | sí | no | sí, salvo `assets_covered_by_article_20_6` |
| `RemuneratoryInterVivos` | sí | no | sí, salvo `assets_covered_by_article_20_6` |
| `OtherGratuitousInterVivos` | sí | no | sí, salvo `assets_covered_by_article_20_6` |
| `PayableServicePayment` | no | sí | no |
| `OnerousTransmission` | no | sí | no |
| `SuccessionOrLifeInsurance` | sí | no | no |

- Las cuatro primeras filas sujetas lo están por el art. 3.1 del ISD; las dos no sujetas, por no ser
  la adquisición «a título gratuito» del art. 3.1.b).
- La renta del perceptor, por el art. 6.4 LIRPF, es **la negación exacta** de la sujeción al ISD.
- La ganancia del donante, por los arts. 33.1 y 36 LIRPF, existe en las tres naturalezas gratuitas
  —también en la de la cláusula residual, que no deja de ser una transmisión lucrativa— y desaparece
  en el título sucesorio (art. 33.3.b), que no es una transmisión «inter vivos»), en el pago de un
  servicio (que es rendimiento, no alteración lucrativa) y en la transmisión onerosa (donde la
  ganancia, si la hay, no se mide por las normas del ISD). `assets_covered_by_article_20_6` la anula
  en las tres gratuitas (art. 33.3.c) LIRPF) y no tiene efecto alguno en las otras tres.

### 1.3 El hecho imponible (art. 3.2 ISD)

El art. 3.2 alcanza solo a «los incrementos de patrimonio **a que se refiere el número anterior**»,
es decir, a los que estarían sujetos al ISD por el art. 3.1 (ADR 024 §5). Por tanto:

| `transfer_nature` | `recipient_is_legal_person` | `subject_to_inheritance_and_gift_tax` | `subject_to_corporate_income_tax` |
| :--- | :--- | :--- | :--- |
| `LucrativeInterVivos`, `RemuneratoryInterVivos`, `OtherGratuitousInterVivos`, `SuccessionOrLifeInsurance` | `false` | sí | no |
| las cuatro anteriores | `true` | no | sí |
| `PayableServicePayment`, `OnerousTransmission` | `false` | no | no |
| `PayableServicePayment`, `OnerousTransmission` | `true` | no | no |

Ni el ISD ni el Impuesto sobre Sociedades gravan dos veces el mismo incremento: el segundo inciso del
art. 3.2 es una exclusión **con destino**, y la renta que no nace del art. 3.1 no la declara este
`scope` porque su tributación societaria se rige por una ley que no está fijada en `sources/`.

## 2. Art. 618 CC: la donación de liberalidad

`Test_W5ISD01_Art618_Liberalidad_Con_Aceptacion` es el caso base del art. 618 CC: liberalidad
acreditada y aceptación acreditada, sin contraprestación, sin méritos y sin gravamen. El resultado es
`LucrativeInterVivos`, sujeta al ISD (art. 3.1.b), la renta del donatario no sujeta al IRPF (art. 6.4
LIRPF) y la ganancia del donante sí (arts. 33.1 y 36 LIRPF).

```catala
#[test]
declaration scope Test_W5ISD01_Art618_Liberalidad_Con_Aceptacion:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Art618_Liberalidad_Con_Aceptacion:
  # Art. 618 CC: liberalidad acreditada y aceptación acreditada; nada más afirmado.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.LucrativeInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
```

La misma donación sobre una empresa o participación del art. 20.6 del ISD: la sujeción al ISD no se
mueve (el art. 20.6 es una reducción de base, no una exclusión), la renta del donatario sigue no
sujeta (art. 6.4) y la ganancia del donante desaparece por el art. 33.3.c) LIRPF, que es el hecho que
publica `W5-ISD-04` y que aquí entra como `assets_covered_by_article_20_6`.

```catala
#[test]
declaration scope Test_W5ISD01_Art618_Empresa_Art20_6:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Art618_Empresa_Art20_6:
  # Art. 33.3.c) LIRPF: sin ganancia del donante en la donación del art. 20.6 ISD; el ISD no cambia.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals true
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.LucrativeInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

Las tres entregas gratuitas que **no** llegan a ser donación del art. 618 CC. En la primera falta la
aceptación (art. 618: «que la acepta»); en la segunda falta la liberalidad; en la tercera el llamador
no acredita ninguno de los dos hechos. Las tres son gratuitas —el llamador no afirma contraprestación
alguna—, así que el art. 3.1.b) las grava por su cláusula residual: `OtherGratuitousInterVivos`
(ADR 024 §1), con las mismas tres consecuencias que la donación.

```catala
#[test]
declaration scope Test_W5ISD01_Art618_Sin_Aceptacion:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Art618_Sin_Aceptacion:
  # Sin aceptación no hay donación (art. 618 CC), pero la entrega sigue gratuita: ISD 3.1.b) residual.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.OtherGratuitousInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
```

```catala
#[test]
declaration scope Test_W5ISD01_Sin_Liberalidad_Con_Aceptacion:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Sin_Liberalidad_Con_Aceptacion:
  # Aceptación sin liberalidad acreditada: no hay acto de liberalidad del art. 618 CC.
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.OtherGratuitousInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
```

```catala
#[test]
declaration scope Test_W5ISD01_Sin_Ningun_Hecho_Acreditado:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Sin_Ningun_Hecho_Acreditado:
  # Ningún hecho acreditado: sin contraprestación la entrega es gratuita y cae en la cláusula residual.
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.OtherGratuitousInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
```

## 3. Art. 619 CC, primera parte: méritos o servicios que no son deuda exigible

«Es también donación la que se hace a una persona por sus méritos o por los servicios prestados al
donante, **siempre que no constituyan deudas exigibles**». Con la deuda negada y la aceptación
acreditada, la naturaleza es `RemuneratoryInterVivos` (toma el nombre de la causa: el mérito o el
servicio) y las tres consecuencias son las de la donación.

```catala
#[test]
declaration scope Test_W5ISD01_Art619_Meritos_Sin_Deuda_Exigible:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Art619_Meritos_Sin_Deuda_Exigible:
  # Art. 619 CC: méritos o servicios que NO son deuda exigible, con aceptación acreditada.
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals true
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.RemuneratoryInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
```

Sin la aceptación, el art. 619 no basta para afirmar la donación (ADR 024 §3) y la entrega cae en la
cláusula residual del art. 3.1.b) con las mismas consecuencias.

```catala
#[test]
declaration scope Test_W5ISD01_Art619_Meritos_Sin_Aceptacion:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Art619_Meritos_Sin_Aceptacion:
  # Art. 619 sin aceptación acreditada: no hay donación remuneratoria, sí entrega gratuita residual.
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals true
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.OtherGratuitousInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
```

La donación remuneratoria de una empresa del art. 20.6: la reducción de base no cambia la sujeción,
pero sí anula la ganancia del donante (art. 33.3.c) LIRPF).

```catala
#[test]
declaration scope Test_W5ISD01_Art619_Meritos_Empresa_Art20_6:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Art619_Meritos_Empresa_Art20_6:
  # Art. 619 CC con la donación del art. 20.6 ISD: sin ganancia del donante (art. 33.3.c LIRPF).
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals true
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals true
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.RemuneratoryInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

Cuando el llamador afirma a la vez la liberalidad del art. 618 y el mérito del art. 619, las dos
donaciones son aplicables y prevalece la remuneratoria por especialidad (ADR 024 §6, nota a las filas
4 y 5). Las tres consecuencias no cambian.

```catala
#[test]
declaration scope Test_W5ISD01_Art619_Meritos_Y_Liberalidad:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Art619_Meritos_Y_Liberalidad:
  # Mérito y liberalidad a la vez: prevalece la causa específica del art. 619 CC.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals true
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.RemuneratoryInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
```

## 4. Art. 619 CC, segunda parte: el gravamen inferior al valor de lo donado

«O aquella en que se impone al donatario un gravamen inferior al valor de lo donado»: el gravamen no
excluye la donación, y el texto no menciona mérito ni servicio alguno, así que la naturaleza es
`LucrativeInterVivos` y no `RemuneratoryInterVivos` (ADR 024 §2). El gravamen minora la base por los
arts. 9.1.b) y 16, que es otro ticket.

```catala
#[test]
declaration scope Test_W5ISD01_Art619_Gravamen_Inferior_Con_Aceptacion:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Art619_Gravamen_Inferior_Con_Aceptacion:
  # Art. 619 CC, segunda parte: donación modal, sin mérito ni liberalidad alegados, con aceptación.
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals true
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.LucrativeInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
```

```catala
#[test]
declaration scope Test_W5ISD01_Art619_Gravamen_Sin_Aceptacion:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Art619_Gravamen_Sin_Aceptacion:
  # Donación modal sin aceptación acreditada: art. 619 leído con el art. 623 CC (ADR 024 §2 y §3).
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals true
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.OtherGratuitousInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
```

```catala
#[test]
declaration scope Test_W5ISD01_Art619_Gravamen_Con_Liberalidad:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Art619_Gravamen_Con_Liberalidad:
  # Las dos ramas del art. 618 y del art. 619, segunda parte, a la vez: la naturaleza es la misma.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals true
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.LucrativeInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
```

```catala
#[test]
declaration scope Test_W5ISD01_Art619_Gravamen_Empresa_Art20_6:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Art619_Gravamen_Empresa_Art20_6:
  # Donación modal de la empresa del art. 20.6: sujeta al ISD y sin ganancia del donante.
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals true
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals true
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.LucrativeInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

## 5. Art. 619 CC: méritos o servicios que sí son deuda exigible

La condición del art. 619 no se cumple cuando el servicio constituye una deuda exigible: **no hay
donación**, y lo que hay es el pago de un servicio, `PayableServicePayment`. Es la frontera que hace
que el art. 619 no sea una etiqueta civil sin efecto fiscal: no sujeta al ISD, la renta **sí** tributa
en el IRPF del perceptor —el art. 6.4 LIRPF no la ampara, porque no está sujeta al ISD— y el pagador
no tiene ganancia patrimonial alguna, porque no hay transmisión lucrativa.

```catala
#[test]
declaration scope Test_W5ISD01_Art619_Deuda_Exigible:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Art619_Deuda_Exigible:
  # Art. 619 CC: servicios que SÍ constituyen deuda exigible; el art. 6.4 LIRPF no los ampara.
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals true
  definition result.service_constitutes_payable_debt equals true
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.PayableServicePayment
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.donee_income_subject_to_personal_income_tax = true
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

La aceptación no interviene en esta rama: el pago de una deuda no es donación y no necesita
perfeccionarse como tal.

```catala
#[test]
declaration scope Test_W5ISD01_Art619_Deuda_Exigible_Sin_Aceptacion:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Art619_Deuda_Exigible_Sin_Aceptacion:
  # El pago de una deuda exigible no es donación: la aceptación del art. 618 CC es irrelevante.
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals true
  definition result.service_constitutes_payable_debt equals true
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.PayableServicePayment
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.donee_income_subject_to_personal_income_tax = true
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

Pagar una deuda exigible **es** entregar una contraprestación onerosa: cuando el llamador afirma las
dos cosas, prevalece el supuesto específico del art. 619 CC sobre la figura general del art. 3.1.b)
(ADR 024 §4).

```catala
#[test]
declaration scope Test_W5ISD01_Art619_Deuda_Exigible_Con_Contraprestacion:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Art619_Deuda_Exigible_Con_Contraprestacion:
  # ADR 024 §4: la deuda exigible del art. 619 CC manda sobre la contraprestación onerosa.
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals true
  definition result.service_constitutes_payable_debt equals true
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals true
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.PayableServicePayment
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.donee_income_subject_to_personal_income_tax = true
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

```catala
#[test]
declaration scope Test_W5ISD01_Art619_Deuda_Exigible_Con_Liberalidad:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Art619_Deuda_Exigible_Con_Liberalidad:
  # Una deuda exigible acreditada excluye la donación aunque el llamador alegue liberalidad.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals true
  definition result.service_constitutes_payable_debt equals true
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.PayableServicePayment
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.donee_income_subject_to_personal_income_tax = true
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

El art. 20.6 no alcanza a las naturalezas no lucrativas: en el pago de un servicio la ganancia del
pagador ya es falsa y la entrada no cambia nada.

```catala
#[test]
declaration scope Test_W5ISD01_Art20_6_En_Servicio_Exigible:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Art20_6_En_Servicio_Exigible:
  # Art. 33.3.c) LIRPF solo actúa sobre las transmisiones lucrativas: aquí no hay ganancia que anular.
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals true
  definition result.service_constitutes_payable_debt equals true
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals true
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.PayableServicePayment
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.donee_income_subject_to_personal_income_tax = true
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

La deuda exigible **sin** mérito ni servicio prestado al donante es un hecho que el art. 619 CC no
contempla («los servicios prestados **al donante**») y que el llamador afirma junto a la ausencia de
contraprestación: la combinación es incoherente como hecho y la tabla del ADR 024 §6 la resuelve por
la cláusula residual del art. 3.1.b), porque su fila 2 exige los dos hechos del art. 619. Se prueba
para que la calificación sea total y para que la prelación quede fijada por escrito.

```catala
#[test]
declaration scope Test_W5ISD01_Deuda_Exigible_Sin_Meritos:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Deuda_Exigible_Sin_Meritos:
  # Deuda exigible sin servicios al donante (ADR 024 §6, fila 2 exige el mérito): cláusula residual.
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals true
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.OtherGratuitousInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
```

## 6. Art. 3.1.b): la adquisición no es «a título gratuito»

Con contraprestación onerosa acreditada no se cumple el presupuesto del art. 3.1.b) y la naturaleza es
`OnerousTransmission`: fuera del ISD (su tributación es el ITP y AJD o el IVA, que esta oleada no
modela), la contraprestación del perceptor en el IRPF no tiene la exclusión del art. 6.4 y el
transmitente no tiene la ganancia del art. 36, porque el art. 36 mide las transmisiones lucrativas.

```catala
#[test]
declaration scope Test_W5ISD01_Contraprestacion_Onerosa:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Contraprestacion_Onerosa:
  # Art. 3.1.b) ISD: con contraprestación onerosa la adquisición no es «a título gratuito».
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals true
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.OnerousTransmission
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.donee_income_subject_to_personal_income_tax = true
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

Con liberalidad y aceptación acreditadas **y** contraprestación, la entrega sigue sin ser gratuita:
la contraprestación excluye la donación del art. 618 CC, que exige disponer «gratuitamente».

```catala
#[test]
declaration scope Test_W5ISD01_Contraprestacion_Con_Liberalidad:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Contraprestacion_Con_Liberalidad:
  # Art. 618 CC: «dispone gratuitamente». Con contraprestación no hay donación ni sujeción al ISD.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals true
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.OnerousTransmission
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.donee_income_subject_to_personal_income_tax = true
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

```catala
#[test]
declaration scope Test_W5ISD01_Contraprestacion_Con_Gravamen:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Contraprestacion_Con_Gravamen:
  # El gravamen del art. 619 CC es inferior al valor de lo donado; una contraprestación no lo es.
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals true
  definition result.onerous_consideration_paid equals true
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.OnerousTransmission
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.donee_income_subject_to_personal_income_tax = true
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

Con méritos y contraprestación, pero **sin** deuda exigible, la donación remuneratoria del art. 619
cede ante la contraprestación: el art. 619 exige que el mérito o el servicio no sea deuda exigible,
y aquí lo que hay es un pago (ADR 024 §6, fila 3 antes que la 4).

```catala
#[test]
declaration scope Test_W5ISD01_Contraprestacion_Con_Meritos_Sin_Deuda:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Contraprestacion_Con_Meritos_Sin_Deuda:
  # La contraprestación onerosa prevalece sobre la donación remuneratoria (ADR 024 §6, fila 3).
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals true
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals true
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.OnerousTransmission
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.donee_income_subject_to_personal_income_tax = true
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

## 7. Arts. 3.1.a) y 3.1.c): título sucesorio y seguro sobre la vida

El art. 3.1.a) grava «la adquisición de bienes y derechos por herencia, legado o cualquier otro título
sucesorio» y el art. 3.1.c) la percepción por el beneficiario del seguro sobre la vida cuando el
contratante es persona distinta. Las dos están fuera del alcance de la Oleada 5B, pero se declaran
para que la calificación sea total y no devuelva «donación» por omisión (ADR 012 §1, precisión 3).
Sujetas al ISD, la renta del perceptor no tributa en el IRPF (art. 6.4) y el transmitente no tiene la
ganancia del art. 36, que solo mide las transmisiones «inter vivos» (art. 33.3.b) LIRPF).

```catala
#[test]
declaration scope Test_W5ISD01_Sucesion_O_Seguro:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Sucesion_O_Seguro:
  # Arts. 3.1.a) y 3.1.c) ISD: sujeta al ISD, renta no sujeta al IRPF y sin ganancia del causante.
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals true
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.SuccessionOrLifeInsurance
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

El título de los arts. 3.1.a) y 3.1.c) es la primera fila de la tabla y desplaza a las demás: la
adquisición se hace «por herencia, legado o cualquier otro título sucesorio» aunque el llamador
afirme también una contraprestación, porque el precepto no la excluye.

```catala
#[test]
declaration scope Test_W5ISD01_Sucesion_Con_Contraprestacion:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Sucesion_Con_Contraprestacion:
  # ADR 024 §6, fila 1: el título sucesorio se evalúa antes que la contraprestación onerosa.
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals true
  definition result.title_is_succession_or_life_insurance equals true
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.SuccessionOrLifeInsurance
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

```catala
#[test]
declaration scope Test_W5ISD01_Sucesion_Con_Liberalidad_Y_Aceptacion:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Sucesion_Con_Liberalidad_Y_Aceptacion:
  # El título sucesorio prevalece también sobre los hechos de los arts. 618 y 619 CC.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals true
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.SuccessionOrLifeInsurance
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

```catala
#[test]
declaration scope Test_W5ISD01_Sucesion_Con_Empresa_Art20_6:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_W5ISD01_Sucesion_Con_Empresa_Art20_6:
  # En el título sucesorio la ganancia del art. 36 ya es falsa: la entrada del art. 20.6 no la mueve.
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals true
  definition result.assets_covered_by_article_20_6 equals true
  assertion result.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.SuccessionOrLifeInsurance
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

## 8. Art. 3.2 ISD: el incremento obtenido por persona jurídica

La tabla de §1.3 entera, naturaleza a naturaleza y con el adquirente en sus dos naturalezas. El
precepto literal: los incrementos «a que se refiere el número anterior» obtenidos por personas
jurídicas no están sujetos al ISD **y** se someten al Impuesto sobre Sociedades; los que no nacen del
art. 3.1 (`PayableServicePayment` y `OnerousTransmission`) no son alcanzados por ninguna de las dos
mitades del precepto (ADR 024 §5).

```catala
#[test]
declaration scope Test_W5ISD01_Art3_2_Lucrativa_Persona_Juridica:
  output result scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent

scope Test_W5ISD01_Art3_2_Lucrativa_Persona_Juridica:
  # Art. 3.2 ISD: el incremento del art. 3.1.b) obtenido por persona jurídica va al Impuesto sobre Sociedades.
  definition result.transfer_nature equals Isd_transfer_and_taxable_event.IsdTransferNature.LucrativeInterVivos
  definition result.recipient_is_legal_person equals true
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.subject_to_corporate_income_tax = true
```

```catala
#[test]
declaration scope Test_W5ISD01_Art3_2_Lucrativa_Persona_Fisica:
  output result scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent

scope Test_W5ISD01_Art3_2_Lucrativa_Persona_Fisica:
  # El art. 3.2 solo alcanza a las personas jurídicas: la donación a persona física tributa en el ISD.
  definition result.transfer_nature equals Isd_transfer_and_taxable_event.IsdTransferNature.LucrativeInterVivos
  definition result.recipient_is_legal_person equals false
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.subject_to_corporate_income_tax = false
```

```catala
#[test]
declaration scope Test_W5ISD01_Art3_2_Remuneratoria_Persona_Juridica:
  output result scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent

scope Test_W5ISD01_Art3_2_Remuneratoria_Persona_Juridica:
  # La donación remuneratoria del art. 619 CC es incremento del art. 3.1: art. 3.2 ISD.
  definition result.transfer_nature equals Isd_transfer_and_taxable_event.IsdTransferNature.RemuneratoryInterVivos
  definition result.recipient_is_legal_person equals true
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.subject_to_corporate_income_tax = true
```

```catala
#[test]
declaration scope Test_W5ISD01_Art3_2_Remuneratoria_Persona_Fisica:
  output result scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent

scope Test_W5ISD01_Art3_2_Remuneratoria_Persona_Fisica:
  # Sujeta al ISD del art. 3.1.b) cuando el perceptor es persona física.
  definition result.transfer_nature equals Isd_transfer_and_taxable_event.IsdTransferNature.RemuneratoryInterVivos
  definition result.recipient_is_legal_person equals false
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.subject_to_corporate_income_tax = false
```

```catala
#[test]
declaration scope Test_W5ISD01_Art3_2_Residual_Persona_Juridica:
  output result scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent

scope Test_W5ISD01_Art3_2_Residual_Persona_Juridica:
  # La cláusula residual del art. 3.1.b) es incremento del número anterior: art. 3.2 ISD.
  definition result.transfer_nature equals Isd_transfer_and_taxable_event.IsdTransferNature.OtherGratuitousInterVivos
  definition result.recipient_is_legal_person equals true
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.subject_to_corporate_income_tax = true
```

```catala
#[test]
declaration scope Test_W5ISD01_Art3_2_Residual_Persona_Fisica:
  output result scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent

scope Test_W5ISD01_Art3_2_Residual_Persona_Fisica:
  # La entrega gratuita no donativa sigue sujeta al ISD cuando el perceptor es persona física.
  definition result.transfer_nature equals Isd_transfer_and_taxable_event.IsdTransferNature.OtherGratuitousInterVivos
  definition result.recipient_is_legal_person equals false
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.subject_to_corporate_income_tax = false
```

```catala
#[test]
declaration scope Test_W5ISD01_Art3_2_Sucesion_Persona_Juridica:
  output result scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent

scope Test_W5ISD01_Art3_2_Sucesion_Persona_Juridica:
  # Arts. 3.1.a) y 3.1.c) leídos con el art. 3.2: el incremento va al Impuesto sobre Sociedades.
  definition result.transfer_nature equals Isd_transfer_and_taxable_event.IsdTransferNature.SuccessionOrLifeInsurance
  definition result.recipient_is_legal_person equals true
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.subject_to_corporate_income_tax = true
```

```catala
#[test]
declaration scope Test_W5ISD01_Art3_2_Sucesion_Persona_Fisica:
  output result scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent

scope Test_W5ISD01_Art3_2_Sucesion_Persona_Fisica:
  # Herencia o seguro percibido por persona física: sujeto al ISD por el art. 3.1.
  definition result.transfer_nature equals Isd_transfer_and_taxable_event.IsdTransferNature.SuccessionOrLifeInsurance
  definition result.recipient_is_legal_person equals false
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.subject_to_corporate_income_tax = false
```

```catala
#[test]
declaration scope Test_W5ISD01_Art3_2_Servicio_Exigible_Persona_Juridica:
  output result scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent

scope Test_W5ISD01_Art3_2_Servicio_Exigible_Persona_Juridica:
  # ADR 024 §5: el pago de un servicio no es incremento del art. 3.1 y este scope no declara su IS.
  definition result.transfer_nature equals Isd_transfer_and_taxable_event.IsdTransferNature.PayableServicePayment
  definition result.recipient_is_legal_person equals true
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.subject_to_corporate_income_tax = false
```

```catala
#[test]
declaration scope Test_W5ISD01_Art3_2_Servicio_Exigible_Persona_Fisica:
  output result scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent

scope Test_W5ISD01_Art3_2_Servicio_Exigible_Persona_Fisica:
  # Sin sujeción al ISD y sin remisión al Impuesto sobre Sociedades: no sujeta por este scope.
  definition result.transfer_nature equals Isd_transfer_and_taxable_event.IsdTransferNature.PayableServicePayment
  definition result.recipient_is_legal_person equals false
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.subject_to_corporate_income_tax = false
```

```catala
#[test]
declaration scope Test_W5ISD01_Art3_2_Onerosa_Persona_Juridica:
  output result scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent

scope Test_W5ISD01_Art3_2_Onerosa_Persona_Juridica:
  # La transmisión onerosa no es incremento del art. 3.1: ni ISD ni la remisión del art. 3.2 (ADR 024 §5).
  definition result.transfer_nature equals Isd_transfer_and_taxable_event.IsdTransferNature.OnerousTransmission
  definition result.recipient_is_legal_person equals true
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.subject_to_corporate_income_tax = false
```

```catala
#[test]
declaration scope Test_W5ISD01_Art3_2_Onerosa_Persona_Fisica:
  output result scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent

scope Test_W5ISD01_Art3_2_Onerosa_Persona_Fisica:
  # La contraprestación onerosa queda fuera del ISD en las dos naturalezas del adquirente.
  definition result.transfer_nature equals Isd_transfer_and_taxable_event.IsdTransferNature.OnerousTransmission
  definition result.recipient_is_legal_person equals false
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.subject_to_corporate_income_tax = false
```

## 9. La cadena de los dos scopes

La salida `transfer_nature` de la calificación es la entrada del hecho imponible: se prueba encadenada
en los dos extremos del art. 3.2, sin fijar la naturaleza a mano. Una donación del art. 618 CC a una
persona jurídica no está sujeta al ISD y se somete al Impuesto sobre Sociedades.

```catala
#[test]
declaration scope Test_W5ISD01_Cadena_Donacion_Persona_Juridica:
  output clasificacion scope Isd_transfer_and_taxable_event.IsdTransferClassification
  output hecho scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent

scope Test_W5ISD01_Cadena_Donacion_Persona_Juridica:
  # Art. 3.1.b) con el art. 3.2 ISD, encadenando la salida de la calificación.
  definition clasificacion.liberality_proven equals true
  definition clasificacion.donee_acceptance_proven equals true
  definition clasificacion.merit_or_service_rendered_to_donor equals false
  definition clasificacion.service_constitutes_payable_debt equals false
  definition clasificacion.donee_bears_charge_below_value equals false
  definition clasificacion.onerous_consideration_paid equals false
  definition clasificacion.title_is_succession_or_life_insurance equals false
  definition clasificacion.assets_covered_by_article_20_6 equals false
  definition hecho.transfer_nature equals clasificacion.transfer_nature
  definition hecho.recipient_is_legal_person equals true
  assertion clasificacion.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.LucrativeInterVivos
  assertion clasificacion.subject_to_inheritance_and_gift_tax = true
  assertion clasificacion.donee_income_subject_to_personal_income_tax = false
  assertion clasificacion.donor_capital_gain_subject_to_personal_income_tax = true
  assertion hecho.subject_to_inheritance_and_gift_tax = false
  assertion hecho.subject_to_corporate_income_tax = true
```

El mismo encadenado con la misma entrega a una persona física: sujeta al ISD y sin remisión al
Impuesto sobre Sociedades. Ni el ISD ni el IS coexisten para el mismo incremento.

```catala
#[test]
declaration scope Test_W5ISD01_Cadena_Donacion_Persona_Fisica:
  output clasificacion scope Isd_transfer_and_taxable_event.IsdTransferClassification
  output hecho scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent

scope Test_W5ISD01_Cadena_Donacion_Persona_Fisica:
  # Art. 3.1.b) con el art. 3.2 ISD leído a contrario: persona física, sujeta al ISD.
  definition clasificacion.liberality_proven equals true
  definition clasificacion.donee_acceptance_proven equals true
  definition clasificacion.merit_or_service_rendered_to_donor equals false
  definition clasificacion.service_constitutes_payable_debt equals false
  definition clasificacion.donee_bears_charge_below_value equals false
  definition clasificacion.onerous_consideration_paid equals false
  definition clasificacion.title_is_succession_or_life_insurance equals false
  definition clasificacion.assets_covered_by_article_20_6 equals false
  definition hecho.transfer_nature equals clasificacion.transfer_nature
  definition hecho.recipient_is_legal_person equals false
  assertion clasificacion.transfer_nature = Isd_transfer_and_taxable_event.IsdTransferNature.LucrativeInterVivos
  assertion clasificacion.subject_to_inheritance_and_gift_tax = true
  assertion clasificacion.donee_income_subject_to_personal_income_tax = false
  assertion clasificacion.donor_capital_gain_subject_to_personal_income_tax = true
  assertion hecho.subject_to_inheritance_and_gift_tax = true
  assertion hecho.subject_to_corporate_income_tax = false
```

## 10. Resumen de los escenarios

| Escenario | Hechos afirmados | Naturaleza esperada | ISD | IRPF perceptor | IRPF donante |
| :--- | :--- | :--- | :-: | :-: | :-: |
| `Art618_Liberalidad_Con_Aceptacion` | L, A | `LucrativeInterVivos` | sí | no | sí |
| `Art618_Empresa_Art20_6` | L, A, W | `LucrativeInterVivos` | sí | no | no |
| `Art618_Sin_Aceptacion` | L | `OtherGratuitousInterVivos` | sí | no | sí |
| `Sin_Liberalidad_Con_Aceptacion` | A | `OtherGratuitousInterVivos` | sí | no | sí |
| `Sin_Ningun_Hecho_Acreditado` | — | `OtherGratuitousInterVivos` | sí | no | sí |
| `Art619_Meritos_Sin_Deuda_Exigible` | M, A | `RemuneratoryInterVivos` | sí | no | sí |
| `Art619_Meritos_Sin_Aceptacion` | M | `OtherGratuitousInterVivos` | sí | no | sí |
| `Art619_Meritos_Empresa_Art20_6` | M, A, W | `RemuneratoryInterVivos` | sí | no | no |
| `Art619_Meritos_Y_Liberalidad` | M, L, A | `RemuneratoryInterVivos` | sí | no | sí |
| `Art619_Gravamen_Inferior_Con_Aceptacion` | C, A | `LucrativeInterVivos` | sí | no | sí |
| `Art619_Gravamen_Sin_Aceptacion` | C | `OtherGratuitousInterVivos` | sí | no | sí |
| `Art619_Gravamen_Con_Liberalidad` | C, L, A | `LucrativeInterVivos` | sí | no | sí |
| `Art619_Gravamen_Empresa_Art20_6` | C, A, W | `LucrativeInterVivos` | sí | no | no |
| `Art619_Deuda_Exigible` | M, D, A | `PayableServicePayment` | no | sí | no |
| `Art619_Deuda_Exigible_Sin_Aceptacion` | M, D | `PayableServicePayment` | no | sí | no |
| `Art619_Deuda_Exigible_Con_Contraprestacion` | M, D, P | `PayableServicePayment` | no | sí | no |
| `Art619_Deuda_Exigible_Con_Liberalidad` | M, D, L, A | `PayableServicePayment` | no | sí | no |
| `Art20_6_En_Servicio_Exigible` | M, D, W | `PayableServicePayment` | no | sí | no |
| `Deuda_Exigible_Sin_Meritos` | D | `OtherGratuitousInterVivos` | sí | no | sí |
| `Contraprestacion_Onerosa` | P | `OnerousTransmission` | no | sí | no |
| `Contraprestacion_Con_Liberalidad` | P, L, A | `OnerousTransmission` | no | sí | no |
| `Contraprestacion_Con_Gravamen` | P, C, A | `OnerousTransmission` | no | sí | no |
| `Contraprestacion_Con_Meritos_Sin_Deuda` | P, M, A | `OnerousTransmission` | no | sí | no |
| `Sucesion_O_Seguro` | T | `SuccessionOrLifeInsurance` | sí | no | no |
| `Sucesion_Con_Contraprestacion` | T, P | `SuccessionOrLifeInsurance` | sí | no | no |
| `Sucesion_Con_Liberalidad_Y_Aceptacion` | T, L, A | `SuccessionOrLifeInsurance` | sí | no | no |
| `Sucesion_Con_Empresa_Art20_6` | T, W | `SuccessionOrLifeInsurance` | sí | no | no |

(`L` = `liberality_proven`, `A` = `donee_acceptance_proven`, `M` = `merit_or_service_rendered_to_donor`,
`D` = `service_constitutes_payable_debt`, `C` = `donee_bears_charge_below_value`,
`P` = `onerous_consideration_paid`, `T` = `title_is_succession_or_life_insurance`,
`W` = `assets_covered_by_article_20_6`.) Los doce escenarios del art. 3.2 de §8 cubren la tabla de
§1.3 en sus dos naturalezas del adquirente, y los dos de §9 la encadenan.
