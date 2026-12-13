> Module Iva_taxable_base
> Using Fiscal_types

# W4-IVA-01 — Base imponible: importe total de la contraprestación y partidas que se incluyen y se excluyen (art. 78)

Texto literal copiado sin modificar de `sources/liva_37_1992/2026/BOE-A-1992-28740.md` (norma
`LIVA_37_1992` del `sources/MANIFEST.json`: `BOE-A-1992-28740`, commit
`0867881142a53c353d9a33b19995bfa3eec1d349`, líneas 3089 a 3156). El ticket no fija ninguna línea
del RIVA (`sources/liva_37_1992/2026/BOE-A-1992-28925.md`, norma `RIVA_1624_1992`), de modo que no
se transcribe texto suyo: las cuatro reglas que se modelan son las de los apartados uno a cuatro
del art. 78 de la Ley.

El artículo se compone de una regla general (apartado uno), una enumeración de siete partidas que
se incluyen en el concepto de contraprestación (apartado dos, con el número 2.º **derogado**), tres
partidas que no se incluyen en la base (apartado tres) y una presunción sobre la cuota no
repercutida expresamente con dos excepciones (apartado cuatro). El módulo publica una sola salida,
la base imponible del apartado uno, y el llamador elige con qué importes invoca las partidas de los
apartados dos y tres.

Decisiones de modelado que la letra no cierra por sí sola y que se aplican aquí:

1. **Todo el módulo es una cadena de sumas y restas sobre importes legales en `money`.** Cada
   partida llega ya redondeada por quien la determina y las siete magnitudes del artículo son
   importes que se suman o se restan, no cocientes: la suma de `money` es exacta y no introduce
   ningún redondeo adicional (ADR 003 §3.b y §3.d). Ni `included_amounts_total` ni
   `excluded_amounts_total` son un paso intermedio de un producto, así que el redondeo único de
   ADR 003 §3.d no se rompe: no hay producto ni división en el módulo. El único producto del
   impuesto lo aplica el módulo de tipos sobre la base ya determinada, nunca aquí
   (`rounding_notes` del ticket).
2. **`consideration_amount` lleva dentro el interés por aplazamiento y su exceso sobre el tipo
   usual de mercado** (ADR 026 §1.1). El campo es «el importe total de la contraprestación» del
   apartado uno: es lo que el destinatario paga. `price_deferral_interest_amount` es solo la parte
   que el apartado dos, número 1.º, párrafo segundo, excluye —la que es retribución de una
   operación financiera de aplazamiento exenta por el art. 20.uno.18.ª.c) y consta separadamente
   en factura—, y es lo único que se resta. `interest_excess_over_usual_market_amount` **no entra
   en la aritmética**: el párrafo cuarto dice que el exceso es «parte de la contraprestación» y
   que «en ningún caso» es interés, de modo que sumarlo lo contaría dos veces y restarlo lo
   excluiría contra el texto. El campo se declara para que el llamador publique el reparto y para
   que ninguna lectura posterior pueda restarlo.
3. **Las partidas del apartado dos se reciben separadas y se suman sin condiciones.** Las seis
   partidas que integran el concepto de contraprestación (comisiones, portes, transporte, seguros
   y primas por prestaciones anticipadas; subvenciones vinculadas al precio; tributos y
   gravámenes; percepciones retenidas en caso de resolución; envases y embalajes; deudas asumidas
   por el destinatario) se entregan cada una por su campo para que el llamador decida qué parte de
   cada una concurre. El número 2.º está derogado y no genera campo.
4. **Las tres partidas del apartado tres se restan sin condición.** Las indemnizaciones que no son
   contraprestación, los descuentos y bonificaciones previos o simultáneos y las sumas pagadas en
   nombre y por cuenta del cliente concurren cada una por su importe y ninguna excluye a otra: el
   precepto no ordena prelación entre ellas, así que no hay `label`/`exception` que encadenar y
   tampoco ninguna condición negativa, que es lo que `AGENTS.md` §1.2 prohíbe. La única prelación
   que el artículo impone es la del apartado cuatro y va encadenada en la decisión 5.
5. **La cuota del apartado cuatro: la presunción es la regla general y sus dos excepciones se
   encadenan** (ADR 003 §4.3 y ADR 026 §1.2). El párrafo primero presume que la contraprestación
   no incluyó la cuota no repercutida expresamente, y en ese caso no hay ningún ajuste. Las dos
   excepciones invierten la presunción y, como el propio Impuesto está excluido del concepto de
   contraprestación por el número 4.º del apartado dos, la cuota se aparta de la base: se **resta**
   y no se suma nunca. Las dos excepciones son dos caminos a la misma exclusión y el importe a
   apartar es el mismo, así que el módulo lo acumula en un solo campo interno
   (`vat_quota_included_in_consideration`) que vale `$0.00` cuando no concurre ninguna y el importe
   de la cuota cuando concurre cualquiera de las dos: con las dos concurrentes se resta una sola
   vez. Esa acumulación es la que impide sumar dos veces el mismo importe.
6. **`express_vat_repercussion_is_mandatory` se lee como su nombre, no como su complementario**
   (ADR 026 §1.3). El campo dice si la repercusión expresa del Impuesto sobre la operación es
   obligatoria: con `verdadero` la presunción del párrafo primero juega y no hay resta; con `falso`
   concurre la excepción 1.ª —«los casos en que la repercusión expresa del impuesto no fuese
   obligatoria»— y la cuota se resta. La condición se escribe `= false` y no como una negación
   para no dejar un `not` en la rama que el precepto nombra en negativo, y nunca sirve para
   silenciar un `Conflict`: las dos excepciones están encadenadas.
7. **La base conserva el signo** (ADR 026 §1.4, ADR 003 §4.1 y ADR 023 §2). El apartado uno no
   contiene ninguna cláusula de no negatividad y una base imponible no es una deducción en cuota:
   no se acota en `$0`. Si las partidas excluidas superan la contraprestación, el dato es un error
   del llamador y el signo se ve, que es lo que permite detectarlo (ADR 003 §4.4).
8. **Las subvenciones vinculadas al precio entran ya depuradas.** El apartado dos, número 3.º,
   considera vinculadas al precio las que se determinan con anterioridad a la operación en función
   de las unidades entregadas o del volumen de los servicios, y su párrafo cuarto deja fuera las
   aportaciones dinerarias de las letras a) y b). El módulo recibe la parte que el precepto
   considera vinculada y no valora la financiación: es un hecho del llamador (ADR 003 §4.2).

Esta es la `catala-metadata` congelada por el Planner (`docs/wave4_backlog/iva_nucleo.json`,
ticket `W4-IVA-01`, huella
`eabbca6092595a35cdb3105970f7280e5133f60739c67276a7f5064cbfc73790`, la de la recongelación del
ADR 026). Se pega completa y sin cambios:

```catala-metadata
declaration scope IvaTaxableBase:
  # Art. 78.uno: la base imponible es el importe total de la contraprestación.
  # Art. 78.dos y 78.tres: partidas que se incluyen y que no se incluyen en ella.
  # Art. 78.cuatro: cuotas repercutidas que no se consignaron expresamente en factura.
  # `consideration_amount` es «el importe total de la contraprestación» del 78.uno: llega
  # con todo lo que el destinatario paga dentro, incluidos el interés por aplazamiento y su
  # exceso sobre el tipo usual de mercado (ADR 026 §1.1).
  input consideration_amount content money
  input commissions_freight_transport_and_insurance_amount content money
  # Art. 78.dos.1.º, párrafos segundo a cuarto: se resta de la contraprestación la parte que
  # el precepto excluye —retribución de una operación financiera de aplazamiento exenta por
  # el art. 20.uno.18.ª.c) y constada separadamente en factura— y nada más.
  # `interest_excess_over_usual_market_amount` se declara para que el llamador publique el
  # reparto, pero no entra en la aritmética: «en ningún caso se considerará interés la parte
  # de la contraprestación que exceda del usualmente aplicado en el mercado», de modo que el
  # exceso no es un interés excludable y ya está dentro de la contraprestación del campo
  # anterior. Sumarlo lo contaría dos veces; restarlo lo excluiría contra el texto (ADR 026
  # §1.1).
  input price_deferral_interest_amount content money
  input interest_excess_over_usual_market_amount content money
  input subsidies_linked_to_price_amount content money
  input taxes_and_levies_amount content money
  input retained_perceptions_amount content money
  input packaging_and_containers_amount content money
  input debts_assumed_by_recipient_amount content money
  input indemnities_amount content money
  input prior_or_simultaneous_discounts_amount content money
  input sums_paid_in_name_and_on_behalf_of_client_amount content money
  # Art. 78.cuatro: la presunción del párrafo primero —la contraprestación no incluyó la
  # cuota no repercutida expresamente— no produce ningún ajuste; sus dos excepciones la
  # invierten, de modo que la cuota, que el 78.dos.4.º aparta del concepto de
  # contraprestación, se resta de la base UNA sola vez aunque concurran las dos. La cuota no
  # se suma nunca (ADR 026 §1.2).
  # `express_vat_repercussion_is_mandatory` publica el hecho del que depende la excepción
  # 1.ª y no su consecuencia: verdadero si la repercusión expresa del impuesto es obligatoria
  # —la presunción juega y no hay resta— y falso si no lo es —concurre la excepción y la
  # cuota se resta—; su determinación depende de los arts. 84, 86 y 88 de la Ley (ADR 026
  # §1.3).
  input vat_quota_not_expressly_charged_amount content money
  input express_vat_repercussion_is_mandatory content boolean
  input transaction_is_resolved_with_retained_perceptions content boolean
  internal included_amounts_total content money
  internal excluded_amounts_total content money
  # Art. 78.cuatro: la cuota que la contraprestación comprende cuando concurre una de las
  # dos excepciones y que por el 78.dos.4.º se aparta de la base; vale $0 si no concurre
  # ninguna.
  internal vat_quota_included_in_consideration content money
  # Art. 78.uno: la base conserva el signo. El precepto no manda acotarla en $0 y una
  # contraprestación que no cubre las exclusiones es error del llamador (ADR 003 §4.4,
  # ADR 023 §2 y ADR 026 §1.4).
  output taxable_base content money
```

## Artículo 78. Base imponible. Regla general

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

- <small>Se modifica el apartado 2.3 y se suprime el 3.4 por la disposición final 10.2 y 4 de la Ley 9/2017, de 8 de noviembre. [Ref. BOE-A-2017-12902#df-10](https://www.boe.es/buscar/doc.php?id=BOE-A-2017-12902)</small>

- <small>Se añade el apartado 3.4º por el art. 1.16 de la Ley 28/2014, de 27 de noviembre. [Ref. BOE-A-2014-12329](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12329).</small>

- <small>Se modifica el apartado 4 por el art. 4.7 de la Ley 53/2002, de 30 de diciembre. [Ref. BOE-A-2002-25412](https://www.boe.es/buscar/doc.php?id=BOE-A-2002-25412).</small>

- <small>Redactado conforme a la corrección de errores publicada en BOE núm.81, de 4 de abril de 2003. [Ref. BOE-A-2003-6800](https://www.boe.es/buscar/doc.php?id=BOE-A-2003-6800).</small>

- <small>Se modifica el apartado 2.3º por el art. 5.2 de la Ley 14/2000, de 29 de diciembre. [Ref. BOE-A-2000-24357](https://www.boe.es/buscar/doc.php?id=BOE-A-2000-24357).</small>

- <small>Se añade el tercer párrafo al apartado 2.3º por el art. 6.9 de la Ley 66/1997, de 30 de diciembre. [Ref. BOE-A-1997-28053](https://www.boe.es/buscar/doc.php?id=BOE-A-1997-28053)</small>

- <small>Se modifica el apartado 2.1º y se deroga el 2.2º por el art. único.7 y 8 de la Ley 23/1994, de 6 de julio. [Ref. BOE-A-1994-15798](https://www.boe.es/buscar/doc.php?id=BOE-A-1994-15798)</small>

La base se compone de la contraprestación del apartado uno, más las seis partidas que el apartado
dos incluye y que el llamador entrega por separado, menos el interés excludable del número 1.º del
apartado dos y las tres partidas del apartado tres, menos la cuota que el apartado cuatro aparta de
la base cuando concurre una de sus dos excepciones (decisiones 2, 3, 4 y 5). Los dos agregados
intermedios que la `catala-metadata` congela existen para que las dos restas se lean por separado y
para que la cuota del apartado cuatro no pueda restarse dos veces; ninguno de los dos es un paso de
un producto, así que no hay redondeo que desplazar (decisión 1). La salida no se acota en `$0`
(decisión 7).

```catala
scope IvaTaxableBase:
  # Contrato del llamador (art. 78.uno): «el importe total de la contraprestación de las
  # operaciones sujetas al mismo procedente del destinatario o de terceras personas».
  # -- consideration_amount: importe total de la contraprestación, con el interés por aplazamiento
  #    y su exceso sobre el tipo usual de mercado ya dentro (decisión 2).
  # Contrato del llamador (art. 78.dos.1.º, párrafo primero): «Los gastos de comisiones, portes y
  # transporte, seguros, primas por prestaciones anticipadas y cualquier otro crédito efectivo a
  # favor de quien realice la entrega o preste el servicio, derivado de la prestación principal o
  # de las accesorias a la misma».
  # -- commissions_freight_transport_and_insurance_amount: importe de esas partidas accesorias de
  #    la prestación principal.
  # Contrato del llamador (art. 78.dos.1.º, párrafos segundo y tercero): «no se incluirán en la
  # contraprestación los intereses por el aplazamiento en el pago del precio en la parte en que
  # dicho aplazamiento corresponda a un período posterior a la entrega de los bienes o la
  # prestación de los servicios», y solo son intereses «las retribuciones de las operaciones
  # financieras de aplazamiento o demora en el pago del precio, exentas del impuesto en virtud de
  # lo dispuesto en el artículo 20, apartado uno, número 18., letra c), de esta Ley que se haga
  # constar separadamente en la factura emitida por el sujeto pasivo».
  # -- price_deferral_interest_amount: solo esa parte excludable; es lo único que se resta de la
  #    contraprestación.
  # Contrato del llamador (art. 78.dos.1.º, párrafo cuarto): «En ningún caso se considerará
  # interés la parte de la contraprestación que exceda del usualmente aplicado en el mercado para
  # similares operaciones».
  # -- interest_excess_over_usual_market_amount: el exceso del interés sobre el tipo usual de
  #    mercado. Se declara para que el llamador publique el reparto y NO entra en la aritmética:
  #    no se suma ni se resta, porque ya está dentro de `consideration_amount` (decisión 2).
  # Contrato del llamador (art. 78.dos.3.º): «Las subvenciones vinculadas directamente al precio
  # de las operaciones sujetas al Impuesto», con el párrafo segundo —las establecidas en función
  # del número de unidades entregadas o del volumen de los servicios, determinadas antes de la
  # operación— y el párrafo cuarto, que deja fuera las aportaciones dinerarias de las letras a) y
  # b).
  # -- subsidies_linked_to_price_amount: solo la parte que el precepto considera vinculada al
  #    precio; las aportaciones dinerarias de las letras a) y b) no integran la contraprestación
  #    (decisión 8).
  # Contrato del llamador (art. 78.dos.4.º): «Los tributos y gravámenes de cualquier clase que
  # recaigan sobre las mismas operaciones gravadas, excepto el propio Impuesto sobre el Valor
  # Añadido».
  # -- taxes_and_levies_amount: esos tributos y gravámenes, sin la cuota de este Impuesto, que
  #    tiene su propio campo en el apartado cuatro.
  # Contrato del llamador (art. 78.dos.5.º): «Las percepciones retenidas con arreglo a derecho por
  # el obligado a efectuar la prestación en los casos de resolución de las operaciones sujetas al
  # impuesto».
  # -- retained_perceptions_amount: importe de esas percepciones retenidas.
  # Contrato del llamador (art. 78.dos.6.º): «El importe de los envases y embalajes, incluso los
  # susceptibles de devolución, cargado a los destinatarios de la operación, cualquiera que sea el
  # concepto por el que dicho importe se perciba».
  # -- packaging_and_containers_amount: ese importe, con independencia del concepto del cobro.
  # Contrato del llamador (art. 78.dos.7.º): «El importe de las deudas asumidas por el destinatario
  # de las operaciones sujetas como contraprestación total o parcial de las mismas».
  # -- debts_assumed_by_recipient_amount: importe de las deudas asumidas por el destinatario.
  # Contrato del llamador (art. 78.tres.1.º): «Las cantidades percibidas por razón de
  # indemnizaciones, distintas de las contempladas en el apartado anterior que, por su naturaleza y
  # función, no constituyan contraprestación o compensación de las entregas de bienes o
  # prestaciones de servicios sujetas al impuesto».
  # -- indemnities_amount: solo las indemnizaciones que no son contraprestación ni compensación;
  #    las que lo son entran dentro de `consideration_amount` y no se restan (decisión 4).
  # Contrato del llamador (art. 78.tres.2.º): «Los descuentos y bonificaciones que se justifiquen
  # por cualquier medio de prueba admitido en derecho y que se concedan previa o simultáneamente al
  # momento en que la operación se realice y en función de ella», con el párrafo segundo, que no
  # los admite «cuando las minoraciones de precio constituyan remuneraciones de otras
  # operaciones».
  # -- prior_or_simultaneous_discounts_amount: solo los concedidos antes o a la vez que la
  #    operación y en función de ella; ni los posteriores ni los que remuneran otra operación se
  #    restan (decisión 4).
  # Contrato del llamador (art. 78.tres.3.º): «Las sumas pagadas en nombre y por cuenta del cliente
  # en virtud de mandato expreso del mismo».
  # -- sums_paid_in_name_and_on_behalf_of_client_amount: cuantía efectiva de esos gastos, que el
  #    sujeto pasivo está obligado a justificar.
  # Contrato del llamador (art. 78.cuatro, párrafo primero): «Cuando las cuotas del impuesto sobre
  # el Valor Añadido que graven las operaciones sujetas a dicho tributo no se hubiesen repercutido
  # expresamente en factura».
  # -- vat_quota_not_expressly_charged_amount: la cuota de este Impuesto que grava la operación y
  #    no se repercutió expresamente en factura.
  # Contrato del llamador (art. 78.cuatro, excepción 1.ª): «Los casos en que la repercusión expresa
  # del impuesto no fuese obligatoria».
  # -- express_vat_repercussion_is_mandatory: verdadero si la repercusión expresa del Impuesto es
  #    obligatoria —la presunción del párrafo primero juega y la cuota no se resta— y falso si no
  #    lo es —concurre la excepción y la cuota se resta—. Su determinación depende de los arts. 84,
  #    86 y 88 de la Ley (ADR 026 §1.3 y decisión 6).
  # Contrato del llamador (art. 78.cuatro, excepción 2.ª): «Los supuestos a que se refiere el
  # apartado dos, número 5.º de este artículo».
  # -- transaction_is_resolved_with_retained_perceptions: la operación es uno de esos supuestos, en
  #    los que el obligado a efectuar la prestación retiene percepciones con arreglo a derecho.

  # Art. 78.uno con el apartado dos, números 1.º y 3.º a 7.º: las seis partidas que se incluyen en
  # el concepto de contraprestación. Son importes legales en `money` que el llamador entrega ya
  # redondeados, así que la suma es exacta y no hay producto ni cociente que redondear (decisión
  # 1). No se suman aquí el interés —que se resta— ni su exceso, que no entra en la aritmética
  # (decisión 2); el número 2.º está derogado y no tiene campo (decisión 3).
  definition included_amounts_total equals
    commissions_freight_transport_and_insurance_amount
    + subsidies_linked_to_price_amount
    + taxes_and_levies_amount
    + retained_perceptions_amount
    + packaging_and_containers_amount
    + debts_assumed_by_recipient_amount

  # Art. 78.dos.1.º, párrafo segundo, y art. 78.tres, números 1.º a 3.º: las cuatro partidas que se
  # apartan de la base. Las tres del apartado tres concurren cada una por su importe y ninguna
  # excluye a otra ni se encadena con la del interés, así que no hay prelación que modelar con
  # `label`/`exception` ni condición negativa que la silencie (decisión 4).
  definition excluded_amounts_total equals
    price_deferral_interest_amount
    + indemnities_amount
    + prior_or_simultaneous_discounts_amount
    + sums_paid_in_name_and_on_behalf_of_client_amount

  # Art. 78.cuatro, párrafo primero: la presunción de que la contraprestación no incluyó la cuota
  # no repercutida expresamente. Es la regla general de la cadena y no produce ningún ajuste: la
  # cuota queda fuera de la base porque la contraprestación no la comprendía (decisión 5).
  label art_78_cuatro_presumption_no_adjustment
  definition vat_quota_included_in_consideration equals
    $0.00

  # Art. 78.cuatro, excepción 1.ª: «Los casos en que la repercusión expresa del impuesto no fuese
  # obligatoria». Con la repercusión no obligatoria la presunción no juega y la cuota que el
  # importe pactado comprende se aparta de la base, porque el número 4.º del apartado dos excluye
  # del concepto de contraprestación «el propio Impuesto sobre el Valor Añadido»: se resta
  # (decisión 5). El booleano se lee como su nombre —la repercusión es obligatoria—, así que la
  # excepción concurre cuando vale falso (ADR 026 §1.3 y decisión 6).
  label art_78_cuatro_exception_one_repercussion_not_mandatory
  exception art_78_cuatro_presumption_no_adjustment
  definition vat_quota_included_in_consideration
  under condition express_vat_repercussion_is_mandatory = false
  consequence equals vat_quota_not_expressly_charged_amount

  # Art. 78.cuatro, excepción 2.ª: «Los supuestos a que se refiere el apartado dos, número 5.º de
  # este artículo». Se encadena a la excepción 1.ª y no a la presunción, porque las dos pueden
  # concurrir sobre la misma operación (ADR 003 §4.3). La consecuencia es la misma y el importe se
  # acumula en el único campo interno que la base resta, de modo que con las dos concurrentes la
  # cuota se aparta una sola vez y nunca se suma (ADR 026 §1.2 y decisión 5).
  label art_78_cuatro_exception_two_retained_perceptions_resolution
  exception art_78_cuatro_exception_one_repercussion_not_mandatory
  definition vat_quota_included_in_consideration
  under condition transaction_is_resolved_with_retained_perceptions
  consequence equals vat_quota_not_expressly_charged_amount

  # Art. 78.uno: «el importe total de la contraprestación», más las partidas del apartado dos,
  # menos el interés excludable y las tres partidas del apartado tres, menos la cuota que el
  # apartado cuatro aparta. Todas las operaciones son sumas y restas de importes legales en
  # `money`, exactas y sin redondeo que encadenar (decisión 1). La base conserva el signo: el
  # precepto no la acota en `$0` y una contraprestación que no cubre las exclusiones es error del
  # llamador (decisión 7 y ADR 026 §1.4).
  definition taxable_base equals
    consideration_amount
    + included_amounts_total
    - excluded_amounts_total
    - vat_quota_included_in_consideration
```
