> Using Iva_taxable_base

# Tests (Oracle) — W4-IVA-01 Base imponible: el importe total de la contraprestación y las partidas que se incluyen y se excluyen (art. 78)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado y
de la `catala-metadata` congelada por el Planner, con la aritmética escrita al lado de cada caso. No
procede de ninguna ejecución y no se ha leído el módulo del Coder ni sus tests (`AGENTS.md` §2 y
§5.2): si un caso falla, el hallazgo es que el módulo o la spec congelada están mal, y se escala con
el cierre JSON del ticket sin ajustar el caso.

Texto fijado (el único admisible): `sources/liva_37_1992/2026/BOE-A-1992-28740.md`
(BOE-A-1992-28740, commit `0867881142a53c353d9a33b19995bfa3eec1d349`) — art. 78 completo en las
líneas 3089-3156, con el apartado uno en la 3091, el dos en la 3093-3123 (su número 2.º, derogado,
en la 3103), el tres en la 3125-3133 y el cuatro en la 3135-3145. La norma complementaria fijada,
RIVA `BOE-A-1992-28925`, no interviene en este artículo.

Interfaz que se prueba: la `catala-metadata` recongelada por el ADR 026 (`ADR 026` §8.2), con huella
`eabbca6092595a35cdb3105970f7280e5133f60739c67276a7f5064cbfc73790`; un único *scope*,
`IvaTaxableBase`, con trece entradas de tipo `money`, dos de tipo `boolean` y la salida
`taxable_base` de tipo `money`. Todos los escenarios de este fichero se declaran con el prefijo
`Test_W4IVA01_`, que es la marca propia del ticket en el typecheck global del proyecto.

Las cuatro resoluciones del ADR 026 §1 gobiernan el fichero entero, y son las que hacen que varios
esperados difieran de la lectura ingenua del artículo:

1. El exceso del interés sobre el tipo usual de mercado ya está dentro de `consideration_amount` y
   **no entra en la aritmética**: ni se suma ni se resta (§1.1, probado en §3).
2. La cuota del art. 78.cuatro **no se suma nunca** y se resta **una sola vez** cuando concurre una
   de las dos excepciones (§1.2, probado en §5).
3. `express_vat_repercussion_is_mandatory` publica el hecho del que depende la excepción 1.ª y no su
   consecuencia: la excepción concurre cuando vale `false` (§1.3, probado en §5).
4. La base **no se acota en `$0`**: conserva el signo (§1.4, probado en §6).

## 0. Texto fijado que se aplica

```text
###### Artículo 78. Base imponible. Regla general.

Uno. La base imponible del impuesto estará constituida por el importe total de la contraprestación de las operaciones sujetas al mismo procedente del destinatario o de terceras personas.

Dos. En particular, se incluyen en el concepto de contraprestación:

1.º Los gastos de comisiones, portes y transporte, seguros, primas por prestaciones anticipadas y cualquier otro crédito efectivo a favor de quien realice la entrega o preste el servicio, derivado de la prestación principal o de las accesorias a la misma.

No obstante lo dispuesto en el párrafo anterior, no se incluirán en la contraprestación los intereses por el aplazamiento en el pago del precio en la parte en que dicho aplazamiento corresponda a un período posterior a la entrega de los bienes o la prestación de los servicios.

A efectos de lo previsto en el párrafo anterior sólo tendrán la consideración de intereses las retribuciones de las operaciones financieras de aplazamiento o demora en el pago del precio, exentas del impuesto en virtud de lo dispuesto en el artículo 20, apartado uno, número 18., letra c), de esta Ley que se haga constar separadamente en la factura emitida por el sujeto pasivo.

En ningún caso se considerará interés la parte de la contraprestación que exceda del usualmente aplicado en el mercado para similares operaciones.

2.º **(Derogado)**

3.º Las subvenciones vinculadas directamente al precio de las operaciones sujetas al Impuesto.

Se considerarán vinculadas directamente al precio de las operaciones sujetas al Impuesto las subvenciones establecidas en función del número de unidades entregadas o del volumen de los servicios prestados cuando se determinen con anterioridad a la realización de la operación.

No obstante, no se considerarán subvenciones vinculadas al precio ni integran en ningún caso el importe de la contraprestación a que se refiere el apartado Uno del presente artículo, las aportaciones dinerarias, sea cual sea su denominación, que las Administraciones Públicas realicen para financiar:

a) La gestión de servicios públicos o de fomento de la cultura en los que no exista una distorsión significativa de la competencia, sea cual sea su forma de gestión.

b) Actividades de interés general cuando sus destinatarios no sean identificables y no satisfagan contraprestación alguna.

4.º Los tributos y gravámenes de cualquier clase que recaigan sobre las mismas operaciones gravadas, excepto el propio Impuesto sobre el Valor Añadido.

Lo dispuesto en este número comprenderá los impuestos especiales que se exijan en relación con los bienes que sean objeto de las operaciones gravadas, con excepción del impuesto especial sobre determinados medios de transporte.

5.º Las percepciones retenidas con arreglo a derecho por el obligado a efectuar la prestación en los casos de resolución de las operaciones sujetas al impuesto.

6.º El importe de los envases y embalajes, incluso los susceptibles de devolución, cargado a los destinatarios de la operación, cualquiera que sea el concepto por el que dicho importe se perciba.

7.º El importe de las deudas asumidas por el destinatario de las operaciones sujetas como contraprestación total o parcial de las mismas.

Tres. No se incluirán en la base imponible:

1.º Las cantidades percibidas por razón de indemnizaciones, distintas de las contempladas en el apartado anterior que, por su naturaleza y función, no constituyan contraprestación o compensación de las entregas de bienes o prestaciones de servicios sujetas al impuesto.

2.º Los descuentos y bonificaciones que se justifiquen por cualquier medio de prueba admitido en derecho y que se concedan previa o simultáneamente al momento en que la operación se realice y en función de ella.

Lo dispuesto en el párrafo anterior no será de aplicación cuando las minoraciones de precio constituyan remuneraciones de otras operaciones.

3.º Las sumas pagadas en nombre y por cuenta del cliente en virtud de mandato expreso del mismo. El sujeto pasivo vendrá obligado a justificar la cuantía efectiva de tales gastos y no podrá proceder a la deducción del impuesto que eventualmente los hubiera gravado.

Cuatro. Cuando las cuotas del impuesto sobre el Valor Añadido que graven las operaciones sujetas a dicho tributo no se hubiesen repercutido expresamente en factura, se entenderá que la contraprestación no incluyó dichas cuotas.

Se exceptúan de lo dispuesto en el párrafo anterior:

1.º Los casos en que la repercusión expresa del impuesto no fuese obligatoria.

2.º Los supuestos a que se refiere el apartado dos, número 5.º de este artículo.

<small>Se modifica el apartado 2.3 y se suprime el 3.4 por la disposición final 10.2 y 4 de la Ley 9/2017, de 8 de noviembre. [Ref. BOE-A-2017-12902#df-10](https://www.boe.es/buscar/doc.php?id=BOE-A-2017-12902)</small>

<small>Se añade el apartado 3.4º por el art. 1.16 de la Ley 28/2014, de 27 de noviembre. [Ref. BOE-A-2014-12329](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12329).</small>

<small>Se modifica el apartado 4 por el art. 4.7 de la Ley 53/2002, de 30 de diciembre. [Ref. BOE-A-2002-25412](https://www.boe.es/buscar/doc.php?id=BOE-A-2002-25412).</small>

<small>Redactado conforme a la corrección de errores publicada en BOE núm.81, de 4 de abril de 2003. [Ref. BOE-A-2003-6800](https://www.boe.es/buscar/doc.php?id=BOE-A-2003-6800).</small>

<small>Se modifica el apartado 2.3º por el art. 5.2 de la Ley 14/2000, de 29 de diciembre. [Ref. BOE-A-2000-24357](https://www.boe.es/buscar/doc.php?id=BOE-A-2000-24357).</small>

<small>Se añade el tercer párrafo al apartado 2.3º por el art. 6.9 de la Ley 66/1997, de 30 de diciembre. [Ref. BOE-A-1997-28053](https://www.boe.es/buscar/doc.php?id=BOE-A-1997-28053)</small>

<small>Se modifica el apartado 2.1º y se deroga el 2.2º por el art. único.7 y 8 de la Ley 23/1994, de 6 de julio. [Ref. BOE-A-1994-15798](https://www.boe.es/buscar/doc.php?id=BOE-A-1994-15798)</small>

```

Las ocho notas de consolidación del BOE se copian sin el `>` inicial con el que las marca el
fichero de `sources/`: en un `.catala_en.md` cualquier `>` inicial es una directiva de módulo. Este
fichero no tiene más líneas que empiecen por `>` que su `> Using` de la primera línea.

## 1. La aritmética que se prueba, deducida del artículo

El artículo se compone con una suma y una resta de partidas, todas ellas importes legales:

```text
base imponible = consideration_amount                                   (78.uno)
               + commissions_freight_transport_and_insurance_amount     (78.dos.1.º)
               − price_deferral_interest_amount                         (78.dos.1.º, párrafos 2.º a 4.º)
               + subsidies_linked_to_price_amount                       (78.dos.3.º)
               + taxes_and_levies_amount                                (78.dos.4.º)
               + retained_perceptions_amount                            (78.dos.5.º)
               + packaging_and_containers_amount                        (78.dos.6.º)
               + debts_assumed_by_recipient_amount                      (78.dos.7.º)
               − indemnities_amount                                     (78.tres.1.º)
               − prior_or_simultaneous_discounts_amount                 (78.tres.2.º)
               − sums_paid_in_name_and_on_behalf_of_client_amount       (78.tres.3.º)
               − cuota del 78.cuatro, cuando concurre una de sus excepciones
```

El término del art. 78.cuatro —que la spec congelada declara como `internal
vat_quota_included_in_consideration`— vale:

```text
vat_quota_not_expressly_charged_amount   si  (not express_vat_repercussion_is_mandatory)
                                          or  transaction_is_resolved_with_retained_perceptions
$0.00                                    en el resto de los casos
```

Tres consecuencias que este fichero fija y que conviene tener escritas antes de leer los casos:

- **`interest_excess_over_usual_market_amount` no aparece en la cadena.** No es un olvido: el
  párrafo 4.º del número 1.º del apartado dos dice que el exceso es «parte de la contraprestación» y
  que «en ningún caso» es interés, de modo que ya está dentro de `consideration_amount` (ADR 026
  §1.1). El campo se entrega, y su valor no mueve la base.
- **Redondeo único y ninguna operación compuesta.** Todas las partidas llegan ya redondeadas al
  céntimo y la cadena es una suma exacta de `money`, sin producto ni división que arrastrar en
  `decimal` (ADR 003 §3.b y §3.d). Por eso este fichero no tiene ni un solo caso de redondeo: no hay
  nada que redondear.
- **La cuota se resta una sola vez.** Las dos excepciones del apartado cuatro son dos caminos a la
  misma exclusión y el importe a apartar es el mismo; con las dos concurrentes, dos restas
  deducirían dos veces el mismo importe (ADR 026 §1.2).

Los `internal` de la spec congelada —`included_amounts_total`, `excluded_amounts_total` y
`vat_quota_included_in_consideration`— **no se asertan**: un test de Catala no puede leer un
`internal` de un subscope, y el `typecheck` lo rechaza. El reparto se prueba **por la salida**: los
casos de §5 mueven la cuota y los dos booleanos dejando las demás partidas fuera, de modo que la
diferencia entre el caso con excepción y el caso sin ella es exactamente la cuota.


## 2. Art. 78.uno: la contraprestación y la frontera de `$0`

El art. 78.uno no tiene umbral: cualquier importe de contraprestación constituye base. La frontera
declarada por el ticket es `$0`, y se prueba en sus dos literales útiles —`$0.00` y `$0.01`—. El
punto `$0 − 0.01` sería un importe negativo, que el propio backlog no considera base liquidable: una
contraprestación negativa es un dato fuera de dominio del llamador y se prueba aparte, en §6, porque
ahí lo que se fija es que la base **conserva el signo** y no se acota.


```catala
#[test]
declaration scope Test_W4IVA01_Art78Uno_Consideration_Zero:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Uno_Consideration_Zero:
  # Art. 78.uno (línea 3091). Frontera u del umbral $0: contraprestación de $0,00 y ninguna otra
  # partida. 0,00 → base $0.00. El precepto no fija umbral mínimo: una operación sin
  # contraprestación tiene base nula, no indefinida.
  definition result.consideration_amount equals $0.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Uno_Consideration_One_Cent:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Uno_Consideration_One_Cent:
  # Frontera u + 0,01 del umbral $0: contraprestación de $0,01. 0,01 → base $0.01.
  # Un céntimo de contraprestación ya integra la base: el art. 78.uno no tiene umbral.
  definition result.consideration_amount equals $0.01
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Uno_Consideration_Only:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Uno_Consideration_Only:
  # Art. 78.uno: la base es «el importe total de la contraprestación» y nada más.
  # 1.000,00 → base $1,000.00.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,000.00
```

## 3. Art. 78.dos: las partidas que se incluyen (números 1.º y 3.º a 7.º)

El apartado dos enumera siete partidas. La número 2.º está **(Derogado)** por el art. único.8 de la
Ley 23/1994 y no genera campo: no hay nada que sumar ni que pasar, y por eso esta sección tiene seis
sumandos y no siete. Los seis restantes llegan como importes ya redondeados y se suman en `money`:
la suma es exacta y no hay redondeo adicional (ADR 003 §3.b y §3.d).

La partida 1.º es la única del apartado que también resta, y solo en parte: sus párrafos 2.º a 4.º
apartan de la contraprestación la retribución de una operación financiera de aplazamiento exenta por
el art. 20.uno.18.ª.c) que conste separadamente en factura, y cierran la mano con «En ningún caso se
considerará interés la parte de la contraprestación que exceda del usualmente aplicado en el
mercado». De ahí el par de campos: `price_deferral_interest_amount` es lo único que se resta y
`interest_excess_over_usual_market_amount` publica el reparto sin entrar en la aritmética
(ADR 026 §1.1).


```catala
#[test]
declaration scope Test_W4IVA01_Art78Dos_Uno_Commissions_Freight_Insurance:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Dos_Uno_Commissions_Freight_Insurance:
  # Art. 78.dos.1.º (línea 3095): comisiones, portes, transporte y seguros se incluyen.
  # 1.000,00 + 45,50 = 1.045,50.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $45.50
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,045.50
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Dos_Uno_Interest_Excess_Stays:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Dos_Uno_Interest_Excess_Stays:
  # Art. 78.dos.1.º, párrafos 2.º a 4.º, y ADR 026 §1.1: la contraprestación de 1.000,00 ya
  # comprende el interés de 70,00 y su exceso de 30,00; solo se resta el interés excludable.
  # 1.000,00 − 70,00 = 930,00. Sumar el exceso daría 960,00 y restarlo 900,00: las dos son
  # lecturas contra el párrafo 4.º («En ningún caso se considerará interés…»).
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $70.00
  definition result.interest_excess_over_usual_market_amount equals $30.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $930.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Dos_Uno_Excess_Alone_Stays:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Dos_Uno_Excess_Alone_Stays:
  # ADR 026 §1.1 con el interés excludable a cero: 1.000,00 − 0,00 = 1.000,00. El exceso de
  # 30,00 ya está dentro de la contraprestación: el campo existe para publicar el reparto, no
  # para mover la base.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $30.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Dos_Uno_Interest_Only:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Dos_Uno_Interest_Only:
  # Art. 78.dos.1.º, párrafo 2.º: el interés excludable se resta entero cuando no hay exceso.
  # 1.000,00 − 70,00 = 930,00.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $70.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $930.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Dos_Uno_Interest_Zero:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Dos_Uno_Interest_Zero:
  # Frontera u del umbral $0 aplicada al interés excludable: 100,00 − 0,00 = 100,00.
  definition result.consideration_amount equals $100.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $100.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Dos_Uno_Interest_One_Cent:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Dos_Uno_Interest_One_Cent:
  # Frontera u + 0,01 del interés excludable: 100,00 − 0,01 = 99,99.
  definition result.consideration_amount equals $100.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.01
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $99.99
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Dos_Tres_Subsidies_Linked_To_Price:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Dos_Tres_Subsidies_Linked_To_Price:
  # Art. 78.dos.3.º (línea 3107), párrafos 1.º y 2.º: subvención vinculada al precio, por
  # unidades entregadas y determinada antes de la operación. 1.000,00 + 200,00 = 1.200,00.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $200.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,200.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Dos_Tres_Subsidy_Not_Linked_Zero:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Dos_Tres_Subsidy_Not_Linked_Zero:
  # Art. 78.dos.3.º, párrafos 3.º y 4.º, letras a) y b): la aportación pública que financia la
  # gestión de servicios públicos o actividades de interés general no integra la
  # contraprestación. El llamador la entrega como $0,00 y la base no se mueve:
  # 1.000,00 + 0,00 = 1.000,00.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Dos_Cuatro_Taxes_Included:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Dos_Cuatro_Taxes_Included:
  # Art. 78.dos.4.º (línea 3115): los tributos y gravámenes distintos del propio IVA se
  # incluyen, y el párrafo 2.º comprende los impuestos especiales. 1.000,00 + 210,00 = 1.210,00.
  # El propio IVA no entra por aquí: su tratamiento es el del 78.cuatro (§5).
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $210.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,210.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Dos_Cinco_Retained_Perceptions_Included:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Dos_Cinco_Retained_Perceptions_Included:
  # Art. 78.dos.5.º (línea 3119): percepciones retenidas en caso de resolución.
  # 1.000,00 + 150,00 = 1.150,00.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $150.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,150.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Dos_Seis_Packaging_Included:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Dos_Seis_Packaging_Included:
  # Art. 78.dos.6.º (línea 3121): envases y embalajes, incluso los susceptibles de devolución.
  # 1.000,00 + 30,00 = 1.030,00.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $30.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,030.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Dos_Siete_Debts_Assumed_Included:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Dos_Siete_Debts_Assumed_Included:
  # Art. 78.dos.7.º (línea 3123): deudas asumidas por el destinatario como contraprestación
  # total o parcial. 1.000,00 + 500,00 = 1.500,00.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $500.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,500.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Dos_Uno_To_Siete_Together:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Dos_Uno_To_Siete_Together:
  # Las seis partidas del 78.dos que tienen campo —el número 2.º está derogado y no lo tiene—
  # más el interés excludable del 78.dos.1.º:
  # 1.000,00 + 45,50 + 200,00 + 210,00 + 150,00 + 30,00 + 500,00 = 2.135,50;
  # 2.135,50 − 70,00 = 2.065,50. El exceso de 30,00 no entra (ADR 026 §1.1).
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $45.50
  definition result.price_deferral_interest_amount equals $70.00
  definition result.interest_excess_over_usual_market_amount equals $30.00
  definition result.subsidies_linked_to_price_amount equals $200.00
  definition result.taxes_and_levies_amount equals $210.00
  definition result.retained_perceptions_amount equals $150.00
  definition result.packaging_and_containers_amount equals $30.00
  definition result.debts_assumed_by_recipient_amount equals $500.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $2,065.50
```

## 4. Art. 78.tres: las tres exclusiones

El apartado tres enumera tres partidas que no se incluyen en la base; las tres se restan, una detrás
de otra. Cada una tiene su propia frontera de hecho —la indemnización ha de no ser contraprestación,
el descuento ha de ser previo o simultáneo y no remunerar otras operaciones, y la suma ha de pagarse
en virtud de mandato expreso—, y la calificación es del llamador: el módulo recibe el importe que el
precepto excluye y el que no, como `$0,00`.


```catala
#[test]
declaration scope Test_W4IVA01_Art78Tres_Uno_Indemnities_Excluded:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Tres_Uno_Indemnities_Excluded:
  # Art. 78.tres.1.º (línea 3127): la indemnización que, por su naturaleza y función, no es
  # contraprestación ni compensación de la operación se excluye. 1.000,00 − 300,00 = 700,00.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $300.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $700.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Tres_Dos_Discounts_Excluded:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Tres_Dos_Discounts_Excluded:
  # Art. 78.tres.2.º (línea 3129): descuento justificado y concedido previa o simultáneamente a
  # la operación y en función de ella. 1.000,00 − 100,00 = 900,00.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $100.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $900.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Tres_Dos_Discount_For_Other_Operations_Zero:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Tres_Dos_Discount_For_Other_Operations_Zero:
  # Art. 78.tres.2.º, párrafo 2.º: «no será de aplicación cuando las minoraciones de precio
  # constituyan remuneraciones de otras operaciones». El llamador la entrega como $0,00 y la
  # base no se mueve: 1.000,00 − 0,00 = 1.000,00.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Tres_Tres_Sums_On_Behalf_Of_Client_Excluded:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Tres_Tres_Sums_On_Behalf_Of_Client_Excluded:
  # Art. 78.tres.3.º (línea 3133): sumas pagadas en nombre y por cuenta del cliente en virtud
  # de mandato expreso. 1.000,00 − 250,00 = 750,00.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $250.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $750.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Tres_Uno_To_Tres_Together:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Tres_Uno_To_Tres_Together:
  # Las tres exclusiones del 78.tres encadenadas sobre la misma operación:
  # 1.000,00 − 300,00 − 100,00 − 250,00 = 350,00.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $300.00
  definition result.prior_or_simultaneous_discounts_amount equals $100.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $250.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $350.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Tres_Each_Exclusion_One_Cent:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Tres_Each_Exclusion_One_Cent:
  # Frontera u + 0,01 del umbral $0 en cada una de las tres exclusiones:
  # 1.000,00 − 0,01 − 0,01 − 0,01 = 999,97. Tres exclusiones de un céntimo no se anulan entre
  # sí ni se redondean a cero.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.01
  definition result.prior_or_simultaneous_discounts_amount equals $0.01
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.01
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $999.97
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Tres_Indemnity_Zero:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Tres_Indemnity_Zero:
  # Frontera u del umbral $0: indemnización de $0,00, con descuentos y sumas también a cero.
  # 1.000,00 − 0,00 = 1.000,00.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,000.00
```

## 5. Art. 78.cuatro: la cuota no repercutida expresamente

Este apartado es el que la spec congelada resuelve con una resta única y un booleano que publica el
hecho y no su consecuencia (ADR 026 §1.2 y §1.3). Los seis escenarios del apartado cuatro se
construyen con los mismos dos importes —contraprestación de 1.210,00, que ya comprende la cuota, y
cuota de 210,00— y solo cambian los dos booleanos:

| Escenario | `express_vat_repercussion_is_mandatory` | `transaction_is_resolved_with_retained_perceptions` | Excepción que concurre | Ajuste | Base |
| :--- | :--- | :--- | :--- | :--- | ---: |
| Contraprestación de 1.210,00 sin excepción | `true` | `false` | ninguna: la presunción juega | ninguna | $1,210.00 |
| Contraprestación de 1.210,00, excepción 1.ª | `false` | `false` | 1.ª | resta la cuota | $1,000.00 |
| Contraprestación de 1.210,00, excepción 2.ª | `true` | `true` | 2.ª | resta la cuota | $1,000.00 |
| Contraprestación de 1.210,00, las dos | `false` | `true` | 1.ª y 2.ª | resta la cuota **una sola vez** | $1,000.00 |
| Contraprestación de 605,00, las dos | `false` | `true` | 1.ª y 2.ª | resta la cuota una sola vez | $395.00 |

El booleano del hecho vale `true` cuando la repercusión expresa del impuesto **es** obligatoria, y
entonces la excepción 1.ª —«los casos en que la repercusión expresa del impuesto no fuese
obligatoria»— **no** concurre. Invertir esa lectura es el error que este fichero fija por los dos
lados: `Art78Cuatro_Exception_Uno_Quota_Deducted` y `Art78Cuatro_Quota_Not_Deducted_By_Default`
tienen los mismos importes y difieren solo en el booleano, y sus bases difieren en la cuota entera.

La cuota **no se suma nunca**. El propio IVA está excluido del concepto de contraprestación por el
número 4.º del apartado dos, así que la cuota que la contraprestación comprende se aparta de la base;
sumarla —la lectura que da 1.420,00 en el primero de los seis casos— no tiene apoyo en el texto.


```catala
#[test]
declaration scope Test_W4IVA01_Art78Cuatro_Quota_Not_Deducted_By_Default:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Cuatro_Quota_Not_Deducted_By_Default:
  # Art. 78.cuatro, párrafo 1.º (línea 3135). La repercusión expresa es obligatoria, luego el
  # booleano vale true (ADR 026 §1.3) y no concurre la excepción 1.ª; tampoco hay resolución.
  # La presunción juega y no hay ajuste: 1.210,00 → base $1,210.00. La cuota NO se suma nunca
  # (ADR 026 §1.2): sumarla daría 1.420,00.
  definition result.consideration_amount equals $1,210.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $210.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,210.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Cuatro_Exception_Uno_Quota_Deducted:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Cuatro_Exception_Uno_Quota_Deducted:
  # Excepción 1.ª (línea 3139): «Los casos en que la repercusión expresa del impuesto no fuese
  # obligatoria», de modo que el booleano del hecho vale false (ADR 026 §1.3). La cuota de
  # 210,00 que la contraprestación comprende se aparta de la base, porque el 78.dos.4.º excluye
  # el propio IVA del concepto de contraprestación: 1.210,00 − 210,00 = 1.000,00.
  definition result.consideration_amount equals $1,210.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $210.00
  definition result.express_vat_repercussion_is_mandatory equals false
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Cuatro_Exception_Dos_Resolution:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Cuatro_Exception_Dos_Resolution:
  # Excepción 2.ª (línea 3141) por el 78.dos.5.º, y además la repercusión no es obligatoria:
  # concurren las dos excepciones y la cuota se resta UNA sola vez (ADR 026 §1.2).
  # 1.210,00 − 210,00 = 1.000,00; dos restas del mismo importe darían 790,00.
  definition result.consideration_amount equals $1,210.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $210.00
  definition result.express_vat_repercussion_is_mandatory equals false
  definition result.transaction_is_resolved_with_retained_perceptions equals true
  assertion result.taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Cuatro_Exception_Dos_Only_Quota_Deducted:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Cuatro_Exception_Dos_Only_Quota_Deducted:
  # Solo la excepción 2.ª: operación resuelta con percepciones retenidas y, a la vez,
  # repercusión expresa obligatoria. 1.210,00 − 210,00 = 1.000,00.
  definition result.consideration_amount equals $1,210.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $210.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals true
  assertion result.taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Cuatro_Resolution_False_Same_Data:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Cuatro_Resolution_False_Same_Data:
  # Los mismos datos que el caso anterior con transaction_is_resolved_with_retained_perceptions
  # a false: no concurre ninguna excepción y no hay resta. 1.210,00 → $1,210.00.
  definition result.consideration_amount equals $1,210.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $210.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,210.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Cuatro_Both_Exceptions_One_Deduction:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Cuatro_Both_Exceptions_One_Deduction:
  # Las dos excepciones concurrentes con contraprestación de 605,00 y cuota de 210,00:
  # 605,00 − 210,00 = 395,00. Un resultado de 290,00 sería restar dos veces el mismo importe.
  definition result.consideration_amount equals $605.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $210.00
  definition result.express_vat_repercussion_is_mandatory equals false
  definition result.transaction_is_resolved_with_retained_perceptions equals true
  assertion result.taxable_base = $395.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Cuatro_Quota_Zero_No_Adjustment:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Cuatro_Quota_Zero_No_Adjustment:
  # Frontera u del umbral $0 sobre la cuota: concurre la excepción 1.ª y la cuota vale $0,00.
  # 1.000,00 − 0,00 = 1.000,00.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals false
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Art78Cuatro_Quota_One_Cent:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Art78Cuatro_Quota_One_Cent:
  # Frontera u + 0,01 sobre la cuota, con la excepción 1.ª concurrente:
  # 1.000,00 − 0,01 = 999,99.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.01
  definition result.express_vat_repercussion_is_mandatory equals false
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $999.99
```

## 6. El signo de la base (clase `negative_money`)

El art. 78 no contiene ninguna frase que impida un resultado negativo, y la base imponible no es una
deducción en cuota: no se acota en `$0` (ADR 026 §1.4, ADR 003 §4.1 y ADR 023 §2). Los cuatro casos
de esta sección llevan un importe negativo literal en algún puerto —la contraprestación, una
exclusión o un sumando del apartado dos— y fijan las tres cosas que se pueden leer del texto: un
sumando negativo conserva su signo, restar un negativo suma, y una contraprestación que no cubre las
exclusiones deja la base en negativo en vez de en cero.


```catala
#[test]
declaration scope Test_W4IVA01_Sign_Exclusion_Negative_Keeps_Sign:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Sign_Exclusion_Negative_Keeps_Sign:
  # ADR 023 §2 y ADR 026 §1.4: una exclusión negativa conserva su signo y restar un importe
  # negativo suma. 1.000,00 − (−100,00) = 1.100,00. Acotarla en $0 habría dado 1.000,00, y la
  # base no se acota.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals -$100.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,100.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Sign_Inclusion_Negative_Keeps_Sign:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Sign_Inclusion_Negative_Keeps_Sign:
  # Un sumando negativo del 78.dos conserva su signo (ADR 023 §2):
  # 1.000,00 + (−250,00) = 750,00.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals -$250.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $750.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Sign_Null_Consideration_Positive_Exclusions:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Sign_Null_Consideration_Positive_Exclusions:
  # ADR 026 §1.4: el art. 78 no manda acotar la base en $0 y una contraprestación que no cubre
  # las exclusiones es error de quien llama. Contraprestación nula y exclusión de 550,00:
  # 0,00 − 550,00 = −550,00, y no $0.00.
  definition result.consideration_amount equals $0.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $550.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = -$550.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Sign_Consideration_Negative_Keeps_Sign:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Sign_Consideration_Negative_Keeps_Sign:
  # Contraprestación negativa literal y ninguna otra partida: −1.100,00 → base −$1,100.00.
  # La salida es money libre: el precepto no la acota.
  definition result.consideration_amount equals -$1,100.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = -$1,100.00
```

## 7. Casos de mezcla

Tres escenarios que combinan apartados: el primero suma las seis partidas del 78.dos, resta las tres
del 78.tres y la cuota del 78.cuatro con las dos excepciones concurrentes; el segundo prueba que el
78.tres y el 78.cuatro se acumulan sobre la misma base; el tercero fija que el hecho de la resolución
—que abre la excepción 2.ª del 78.cuatro— no anula la inclusión del 78.dos.5.º ni la duplica.


```catala
#[test]
declaration scope Test_W4IVA01_Full_Mix:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Full_Mix:
  # Mezcla completa, con las dos excepciones del 78.cuatro concurrentes y una cuota de 205,00:
  # 6.000,00 + 450,00 + 300,00 + 200,00 + 50,00 = 7.000,00;
  # 7.000,00 − 100,00 = 6.900,00;
  # 6.900,00 − 300,00 = 6.600,00;
  # 6.600,00 − 89,49 = 6.510,51;
  # 6.510,51 − 205,00 = 6.305,51. El exceso de 25,00 no entra.
  definition result.consideration_amount equals $6,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $450.00
  definition result.price_deferral_interest_amount equals $100.00
  definition result.interest_excess_over_usual_market_amount equals $25.00
  definition result.subsidies_linked_to_price_amount equals $300.00
  definition result.taxes_and_levies_amount equals $200.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $50.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $300.00
  definition result.prior_or_simultaneous_discounts_amount equals $89.49
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $205.00
  definition result.express_vat_repercussion_is_mandatory equals false
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $6,305.51
```

```catala
#[test]
declaration scope Test_W4IVA01_Tres_And_Cuatro_Coexist:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Tres_And_Cuatro_Coexist:
  # El 78.tres y el 78.cuatro se acumulan sobre la misma base imponible:
  # 1.000,00 − 100,00 − 50,00 = 850,00; 850,00 − 210,00 = 640,00.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $100.00
  definition result.prior_or_simultaneous_discounts_amount equals $50.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $210.00
  definition result.express_vat_repercussion_is_mandatory equals false
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $640.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Retained_Perceptions_And_Resolution_Exception:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Retained_Perceptions_And_Resolution_Exception:
  # Art. 78.dos.5.º por un lado y excepción 2.ª del 78.cuatro por otro, sobre el mismo hecho:
  # la percepción retenida de 150,00 SUMA (1.000,00 + 150,00 = 1.150,00) y la cuota de 210,00
  # RESTA (1.150,00 − 210,00 = 940,00). El hecho de la resolución no anula la inclusión, ni la
  # inclusión duplica la resta.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $150.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $210.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals true
  assertion result.taxable_base = $940.00
```

## 8. Lo que este fichero no prueba, y por qué

- **Los tres `internal`.** No son asertables desde un test (un `#[test]` no puede leer un `internal`
  de un subscope: `clerk typecheck` rechaza `result.included_amounts_total`). Se prueban por la
  salida, como se explica en §1.
- **El número 2.º del art. 78.dos.** Está derogado y la spec congelada no le da campo; no hay
  entrada que entregar ni sumando que comprobar.
- **La suma de la cuota.** No hay ningún caso en que la cuota sume: el texto solo la deja fuera de la
  base, y el ADR 026 §1.2 lo fija como resta única. Si el módulo la sumara en alguna rama, el
  hallazgo saldría por diferencia con los seis casos de §5.
- **La calificación jurídica de cada partida.** Qué es indemnización y no contraprestación, qué
  descuento es previo o simultáneo, qué minoración remunera otras operaciones, qué interés es
  excludable y qué parte excede del tipo usual de mercado, y si la repercusión expresa era o no
  obligatoria (arts. 84, 86 y 88) son hechos del llamador: el módulo recibe el importe que el
  precepto incluye o excluye, ya clasificado. Este fichero fija el efecto aritmético de esa
  clasificación, no la clasificación.
- **La base del art. 79 y la reducción del art. 80.** No son de este *scope*: el ADR 014 §9 manda que
  cada *scope* del art. 79 reciba la contraprestación ya ajustada en los términos de los apartados
  dos y tres del art. 78, y el alcance del art. 80 es del ticket W4-IVA-03.

## 9. Recuento y trazabilidad

38 escenarios `#[test]`, un valor esperado cada uno, todos sobre la salida `taxable_base`.

- **Frontera del umbral `$0`**: `$0.00` en `Test_W4IVA01_Art78Uno_Consideration_Zero`,
  `Test_W4IVA01_Art78Dos_Uno_Interest_Zero`, `Test_W4IVA01_Art78Tres_Indemnity_Zero` y
  `Test_W4IVA01_Art78Cuatro_Quota_Zero_No_Adjustment`; `$0.01` en
  `Test_W4IVA01_Art78Uno_Consideration_One_Cent`, `Test_W4IVA01_Art78Dos_Uno_Interest_One_Cent`,
  `Test_W4IVA01_Art78Tres_Each_Exclusion_One_Cent` y `Test_W4IVA01_Art78Cuatro_Quota_One_Cent`. El
  punto `$0 − 0.01` no se prueba como base: es un importe negativo, y la clase `negative_money` de
  §6 lo cubre por su propio camino.
- **Clase `negative_money`**: cuatro casos en §6, con el literal `-$1,100.00` y los negativos
  `-$100.00` y `-$250.00` en puertos distintos, y el resultado negativo `-$550.00` sin acotar.
- **Escala del impuesto**: este *scope* no tiene escala ni cuota íntegra —la base imponible no lleva
  tipo—, así que no hay tramos que probar aquí; el tipo y la cuota son de `IvaTaxAmount`.

| Escenario | Bloque | Base esperada |
| :--- | :--- | ---: |
| `Test_W4IVA01_Art78Uno_Consideration_Zero` | 2. Art. 78.uno | $0.00 |
| `Test_W4IVA01_Art78Uno_Consideration_One_Cent` | 2. Art. 78.uno | $0.01 |
| `Test_W4IVA01_Art78Uno_Consideration_Only` | 2. Art. 78.uno | $1,000.00 |
| `Test_W4IVA01_Art78Dos_Uno_Commissions_Freight_Insurance` | 3. Art. 78.dos | $1,045.50 |
| `Test_W4IVA01_Art78Dos_Uno_Interest_Excess_Stays` | 3. Art. 78.dos | $930.00 |
| `Test_W4IVA01_Art78Dos_Uno_Excess_Alone_Stays` | 3. Art. 78.dos | $1,000.00 |
| `Test_W4IVA01_Art78Dos_Uno_Interest_Only` | 3. Art. 78.dos | $930.00 |
| `Test_W4IVA01_Art78Dos_Uno_Interest_Zero` | 3. Art. 78.dos | $100.00 |
| `Test_W4IVA01_Art78Dos_Uno_Interest_One_Cent` | 3. Art. 78.dos | $99.99 |
| `Test_W4IVA01_Art78Dos_Tres_Subsidies_Linked_To_Price` | 3. Art. 78.dos | $1,200.00 |
| `Test_W4IVA01_Art78Dos_Tres_Subsidy_Not_Linked_Zero` | 3. Art. 78.dos | $1,000.00 |
| `Test_W4IVA01_Art78Dos_Cuatro_Taxes_Included` | 3. Art. 78.dos | $1,210.00 |
| `Test_W4IVA01_Art78Dos_Cinco_Retained_Perceptions_Included` | 3. Art. 78.dos | $1,150.00 |
| `Test_W4IVA01_Art78Dos_Seis_Packaging_Included` | 3. Art. 78.dos | $1,030.00 |
| `Test_W4IVA01_Art78Dos_Siete_Debts_Assumed_Included` | 3. Art. 78.dos | $1,500.00 |
| `Test_W4IVA01_Art78Dos_Uno_To_Siete_Together` | 3. Art. 78.dos | $2,065.50 |
| `Test_W4IVA01_Art78Tres_Uno_Indemnities_Excluded` | 4. Art. 78.tres | $700.00 |
| `Test_W4IVA01_Art78Tres_Dos_Discounts_Excluded` | 4. Art. 78.tres | $900.00 |
| `Test_W4IVA01_Art78Tres_Dos_Discount_For_Other_Operations_Zero` | 4. Art. 78.tres | $1,000.00 |
| `Test_W4IVA01_Art78Tres_Tres_Sums_On_Behalf_Of_Client_Excluded` | 4. Art. 78.tres | $750.00 |
| `Test_W4IVA01_Art78Tres_Uno_To_Tres_Together` | 4. Art. 78.tres | $350.00 |
| `Test_W4IVA01_Art78Tres_Each_Exclusion_One_Cent` | 4. Art. 78.tres | $999.97 |
| `Test_W4IVA01_Art78Tres_Indemnity_Zero` | 4. Art. 78.tres | $1,000.00 |
| `Test_W4IVA01_Art78Cuatro_Quota_Not_Deducted_By_Default` | 5. Art. 78.cuatro | $1,210.00 |
| `Test_W4IVA01_Art78Cuatro_Exception_Uno_Quota_Deducted` | 5. Art. 78.cuatro | $1,000.00 |
| `Test_W4IVA01_Art78Cuatro_Exception_Dos_Resolution` | 5. Art. 78.cuatro | $1,000.00 |
| `Test_W4IVA01_Art78Cuatro_Exception_Dos_Only_Quota_Deducted` | 5. Art. 78.cuatro | $1,000.00 |
| `Test_W4IVA01_Art78Cuatro_Resolution_False_Same_Data` | 5. Art. 78.cuatro | $1,210.00 |
| `Test_W4IVA01_Art78Cuatro_Both_Exceptions_One_Deduction` | 5. Art. 78.cuatro | $395.00 |
| `Test_W4IVA01_Art78Cuatro_Quota_Zero_No_Adjustment` | 5. Art. 78.cuatro | $1,000.00 |
| `Test_W4IVA01_Art78Cuatro_Quota_One_Cent` | 5. Art. 78.cuatro | $999.99 |
| `Test_W4IVA01_Sign_Exclusion_Negative_Keeps_Sign` | 6. El signo de la base (clase `negative_money`) | $1,100.00 |
| `Test_W4IVA01_Sign_Inclusion_Negative_Keeps_Sign` | 6. El signo de la base (clase `negative_money`) | $750.00 |
| `Test_W4IVA01_Sign_Null_Consideration_Positive_Exclusions` | 6. El signo de la base (clase `negative_money`) | -$550.00 |
| `Test_W4IVA01_Sign_Consideration_Negative_Keeps_Sign` | 6. El signo de la base (clase `negative_money`) | -$1,100.00 |
| `Test_W4IVA01_Full_Mix` | 7. Casos de mezcla | $6,305.51 |
| `Test_W4IVA01_Tres_And_Cuatro_Coexist` | 7. Casos de mezcla | $640.00 |
| `Test_W4IVA01_Retained_Perceptions_And_Resolution_Exception` | 7. Casos de mezcla | $940.00 |
