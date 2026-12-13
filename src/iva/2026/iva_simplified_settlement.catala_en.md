> Module Iva_simplified_settlement

# W4-IVR-02 — Régimen simplificado del IVA: cuota devengada por índices y módulos, cuotas soportadas deducibles, cuota mínima y periodificación

El régimen especial simplificado no grava por la base imponible del art. 78 LIVA, sino que determina la
cuota devengada por índices y módulos. `IvaSimplifiedAnnualSettlement` reproduce el procedimiento del
art. 123.uno de la Ley 37/1992 en su orden literal —letra A) con las reglas a) a e), letra B) con las
tres operaciones que se añaden y letra C) con la deducción de las cuotas soportadas por activos fijos—,
y `IvaSimplifiedInstalmentPayments` reproduce la periodificación del art. 39 RIVA: el ingreso a cuenta
de los tres primeros trimestres y la declaración final del año natural.

Texto literal copiado sin modificar de `sources/liva_37_1992/2026/BOE-A-1992-28740.md` (Ley 37/1992, de
28 de diciembre, del Impuesto sobre el Valor Añadido, commit
`0867881142a53c353d9a33b19995bfa3eec1d349`) y de `sources/liva_37_1992/2026/BOE-A-1992-28925.md` (Real
Decreto 1624/1992, de 29 de diciembre, por el que se aprueba el Reglamento del Impuesto, commit
`4e90a689cede4a4fd9acced448678cc731698503`), los dos fijados en `sources/MANIFEST.json`.

## Las tres magnitudes que ni la Ley ni el Reglamento contienen son datos del llamador (ADR 015 §4)

La cuota devengada por índices y módulos de la letra A), párrafo primero, se determina «en virtud de los
índices, módulos y demás parámetros, así como del procedimiento que establezca el Ministro de Economía y
Hacienda», y la RIVA 42 manda aprobarlos por Orden ministerial publicada antes del 1 de diciembre
anterior al período de aplicación; el importe mínimo de las cuotas a ingresar por actividad lo puede
establecer el Ministro «en el procedimiento que desarrolle el cálculo» (RIVA 38.1, párrafo segundo); y la
parte del resultado anual que se ingresa a cuenta en los tres primeros trimestres se calcula «conforme al
procedimiento que establezca el Ministro de Hacienda» (art. 39, párrafo primero, RIVA). Ninguna de las
tres está en `sources/` y ninguna se reconstruye aquí: entran como `input` del llamador con el contrato
escrito al lado del campo, y el módulo fija el procedimiento del art. 123 —el orden A → B → C, las reglas
a) a e) de la letra A y el suelo del importe mínimo—, no las cuantías de la Orden (ADR 015 §4).

`minimum_amount_fixed_by_the_minister` es `money` y no `optional of money`: si la Orden del ejercicio no
fija mínimo para la actividad, el llamador pasa `$0` y `Money.max` no altera el resultado. El contrato de
cada entrada está en el comentario que la precede en el bloque `catala`.

## El orden A → B → C se conserva y no es una suma conmutativa

La letra B) añade sus tres operaciones «al importe resultante de lo dispuesto en la letra anterior», es
decir al resultado de la letra A) —cuota devengada por módulos menos cuotas soportadas por operaciones
corrientes—, y la letra C) deduce el IVA soportado en activos fijos «del resultado de las dos letras
anteriores». El módulo reproduce esa cascada con los campos internos
`accrued_vat_from_article_123_operations` y `settlement_result_before_the_minimum`: la deducción de los
activos fijos opera sobre el resultado ya formado, no sobre la cuota devengada por módulos, así que no se
puede reordenar en una suma de deducciones.

## Las reglas a) a e) de la letra A), una por una

- **a) Servicios de desplazamiento o viajes, hostelería y restauración.** No son deducibles cuando la
  actividad se desarrolla en local determinado, y la deducción de las demás cuotas corrientes no se ve
  afectada. La excepción legal se modela con `label` y `exception` (AGENTS.md §1.2): la regla general
  deduce las cuotas corrientes íntegras y la letra a) las excluye en su supuesto, sin condiciones
  negativas que silencien el conflicto.
- **b) Imputación temporal.** Las cuotas soportadas solo son deducibles en la declaración-liquidación del
  último período impositivo del año en que se soportan. Es una regla de imputación y entra como hecho del
  llamador: este `scope` liquida el año natural, no el trimestre.
- **c) Prorrateo de las adquisiciones comunes.** Cuando los bienes o servicios se utilizan en común en
  varias actividades del régimen, la cuota a deducir se prorratea «en función de su utilización efectiva»;
  si el prorrateo no es posible, se imputan por partes iguales. El objeto del prorrateo es la adquisición
  común, no el total de las cuotas corrientes, así que la fracción multiplica solo a
  `input_vat_on_common_acquisitions`, mientras que `input_vat_on_current_operations` son las operaciones
  corrientes afectadas únicamente a esta actividad y no se prorratean: las dos bolsas son disjuntas (ADR 027
  §4.2). La fracción llega como `decimal` y se acota en `[0, 1]` antes de multiplicar (ADR 003 §3.e.2),
  porque una fracción de utilización fuera de ese intervalo no es una fracción legal.
- **d) Compensaciones agrícolas.** Las del art. 130 satisfechas a empresarios acogidos al régimen especial
  de la agricultura, ganadería y pesca se deducen con su propio sumando.
- **e) Cuotas de difícil justificación.** El 1 por ciento de la cuota devengada del párrafo primero —IVA y
  recargo de equivalencia— se deduce adicionalmente. Es un solo producto `money * decimal` sobre un
  importe legal y tiene un único redondeo al céntimo (ADR 003 §3.c.1 y §3.d.1).

## Redondeo

La cuota devengada por módulos llega ya calculada y redondeada al céntimo por el llamador: es un importe
legal, no un producto de este módulo. El 1 por ciento de la letra e) y el prorrateo de la letra c) son
sendos productos de un importe legal por una fracción `decimal`, cada uno con su único redondeo. El
importe mínimo de la RIVA 38.1 se aplica con `Money.max` sobre dos importes legales y no redondea. La
resta de la letra A) y la cascada de las letras B) y C) son sumas y restas de importes legales ya
redondeados (ADR 003 §3.c.2). La diferencia de la declaración final del art. 39 RIVA —el resultado anual
menos los ingresos a cuenta ya realizados— se compone en `decimal` y se convierte a `money` una sola vez,
porque es la única magnitud del módulo que combina una resta con un producto (ADR 003 §3.c.1 y §3.d.1).

## Suelos

El suelo de `$0` se aplica a cada sumando de la deducción por separado y al total (ADR 003 §4.1), también
al sumando de la letra C), que es una deducción en cuota (ADR 023 §2 y ADR 027 §4.2), a la cuota a ingresar
—que «puede resultar nula» cuando el resultado es negativo y la Orden no fija mínimo— y no al resultado
antes del mínimo, que conserva su signo para que el llamador vea la magnitud real. El resultado de la
declaración final del art. 39 RIVA y el ingreso a cuenta conservan su signo: la ley no los acota y un
resultado negativo no es un error de cálculo (ADR 003 §4.1).

## Ley 37/1992, artículo 123 (régimen simplificado)

Uno. A) Los empresarios o profesionales acogidos al régimen simplificado determinarán, para cada actividad a que resulte aplicable este régimen especial, el importe de las cuotas devengadas en concepto de Impuesto sobre el Valor Añadido y del recargo de equivalencia, en virtud de los índices, módulos y demás parámetros, así como del procedimiento que establezca el Ministro de Economía y Hacienda.

Del importe de las cuotas devengadas indicado en el párrafo anterior, podrá deducirse el importe de las cuotas soportadas o satisfechas por operaciones corrientes relativas a bienes o servicios afectados a la actividad por la que el empresario o profesional esté acogido a este régimen especial, de conformidad con lo previsto en el Capítulo I del Título VIII de esta Ley. No obstante, la deducción de las mismas se ajustará a las siguientes reglas:

a) No serán deducibles las cuotas soportadas por los servicios de desplazamiento o viajes, hostelería y restauración en el supuesto de empresarios o profesionales que desarrollen su actividad en local determinado. A estos efectos, se considerará local determinado cualquier edificación, excluyendo los almacenes, aparcamientos o depósitos cerrados al público.

b) Las cuotas soportadas o satisfechas sólo serán deducibles en la declaración-liquidación correspondiente al último período impositivo del año en el que deban entenderse soportadas o satisfechas, por lo que, con independencia del régimen de tributación aplicable en años sucesivos, no procederá su deducción en un período impositivo posterior.

c) Cuando se realicen adquisiciones o importaciones de bienes y servicios para su utilización en común en varias actividades por las que el empresario o profesional esté acogido a este régimen especial, la cuota a deducir en cada una de ellas será la que resulte del prorrateo en función de su utilización efectiva. Si no fuese posible aplicar dicho procedimiento, se imputarán por partes iguales a cada una de las actividades.

d) Podrán deducirse las compensaciones agrícolas a que se refiere el artículo 130 de esta Ley, satisfechas por los empresarios o profesionales por la adquisición de bienes o servicios a empresarios acogidos al régimen especial de la agricultura, ganadería y pesca.

e) Adicionalmente, los empresarios o profesionales tendrán derecho, en relación con las actividades por las que estén acogidos a este régimen especial, a deducir el 1 por ciento del importe de la cuota devengada a que se refiere el párrafo primero de este apartado, en concepto de cuotas soportadas de difícil justificación.

B) Al importe resultante de lo dispuesto en la letra anterior se añadirán las cuotas devengadas por las siguientes operaciones:

1.º Las adquisiciones intracomunitarias de bienes.

2.º Las operaciones a que se refiere el artículo 84, apartado uno, número 2.º de esta Ley.

3.º Las entregas de activos fijos materiales y las transmisiones de activos fijos inmateriales.

C) Del resultado de las dos letras anteriores se deducirá el importe de las cuotas soportadas o satisfechas por la adquisición o importación de activos fijos, considerándose como tales los elementos del inmovilizado y, en particular, aquéllos de los que se disponga en virtud de contratos de arrendamiento financiero con opción de compra, tanto si dicha opción es vinculante, como si no lo es.

El ejercicio de este derecho a la deducción se efectuará en los términos que reglamentariamente se establezcan.

D) La liquidación del impuesto correspondiente a las importaciones de bienes destinados a ser utilizados en actividades por las que el empresario o profesional esté acogido a este régimen especial, se efectuará con arreglo a las normas generales establecidas para la liquidación de las importaciones de bienes.

Dos. En la estimación indirecta del Impuesto sobre el Valor Añadido se tendrán en cuenta preferentemente los índices, módulos y demás parámetros establecidos para el régimen simplificado, cuando se trate de sujetos pasivos que hayan renunciado a este último régimen.

Tres. Los sujetos pasivos que hubiesen incurrido en omisión o falseamiento de los índices, módulos a que se refiere el apartado uno anterior, estarán obligados al pago de las cuotas tributarias totales que resulten de la aplicación del régimen simplificado, con las sanciones e intereses de demora que proceda.

Cuatro. Reglamentariamente se regulará este régimen simplificado y se determinarán las obligaciones formales y registrales que deberán cumplir los sujetos pasivos acogidos al mismo.

Cinco. En el supuesto de que el sujeto pasivo acogido al régimen especial simplificado realice otras actividades empresariales o profesionales sujetas al Impuesto sobre el Valor Añadido, las sometidas al referido régimen especial tendrán en todo caso la consideración de sector diferenciado de la actividad económica.

<small>Se modifica el apartado 1.A) y C) por el art. único.6 y 7 de la Ley 3/2006, de 29 de marzo. [Ref. BOE-A-2006-5691](https://www.boe.es/buscar/doc.php?id=BOE-A-2006-5691).</small>

<small>Se modifica el apartado 1 por el art. 4.20 de la Ley 53/2002, de 30 de diciembre. [Ref. BOE-A-2002-25412](https://www.boe.es/buscar/doc.php?id=BOE-A-2002-25412).</small>

<small>Se modifica por el art. 6.22 de la Ley 66/1997, de 30 de diciembre. [Ref. BOE-A-1997-28053](https://www.boe.es/buscar/doc.php?id=BOE-A-1997-28053)</small>

<small>Se modifica el apartado 5.4º por el art. 10.9 de la Ley 13/1996, de 30 de diciembre. [Ref. BOE-A-1996-29117](https://www.boe.es/buscar/doc.php?id=BOE-A-1996-29117)</small>

Los apartados dos a cinco no se modelan: la estimación indirecta es materia de la LGT, la omisión o
falseamiento de índices es una infracción con su sanción, el desarrollo reglamentario es una habilitación
y la consideración de sector diferenciado del apartado cinco es un hecho que el llamador aporta con las
magnitudes ya separadas por sector. La liquidación de las importaciones de la letra D) se rige por las
normas generales y entra por `input_vat_on_current_operations` cuando proceda.

## Real Decreto 1624/1992 (RIVA), artículos 38, 39 y 42

###### Artículo 38. Contenido del régimen simplificado.

1\. La determinación de las cuotas a ingresar a que se refiere el artículo 123.uno.A) de la Ley del Impuesto se efectuará por el propio sujeto pasivo, calculando el importe total de las cuotas devengadas mediante la imputación a su actividad económica de los índices y módulos que, con referencia concreta a cada actividad y por el período de tiempo anual correspondiente, haya fijado el Ministro de Hacienda, y podrá deducir de dicho importe las cuotas soportadas o satisfechas por la adquisición o importación de bienes y servicios referidos en el artículo 123.uno.A), párrafo segundo.

El Ministro de Hacienda podrá establecer, en el procedimiento que desarrolle el cálculo de lo previsto en el párrafo anterior, un importe mínimo de las cuotas a ingresar para cada actividad a la que se aplique este régimen especial.

2\. A efectos de lo previsto en el apartado uno.C) del artículo 123 de la Ley del Impuesto, la deducción de las cuotas soportadas o satisfechas por la adquisición de activos fijos, considerándose como tales los elementos del inmovilizado, se practicará conforme al capítulo I del título VIII de dicha Ley. No obstante, cuando el sujeto pasivo liquide en la declaración-liquidación del último periodo del ejercicio las cuotas correspondientes a adquisiciones intracomunitarias de activos fijos, o a adquisiciones de tales activos con inversión del sujeto pasivo, la deducción de dichas cuotas no podrá efectuarse en una declaración-liquidación anterior a aquella en que se liquiden tales cuotas.

3\. Cuando el desarrollo de actividades a las que resulte de aplicación el régimen simplificado se viese afectado por incendios, inundaciones u otras circunstancias excepcionales que afectasen a un sector o zona determinada, el Ministro de Hacienda podrá autorizar, con carácter excepcional, la reducción de los índices o módulos.

4\. Cuando el desarrollo de actividades a las que resulte de aplicación el régimen simplificado se viese afectado por incendios, inundaciones, hundimientos o grandes averías en el equipo industrial que supongan alteraciones graves en el desarrollo de la actividad, los interesados podrán solicitar la reducción de los índices o módulos en la Administración o Delegación de la Agencia Estatal de Administración Tributaria correspondiente a su domicilio fiscal en el plazo de 30 días a contar desde la fecha en que se produzcan dichas circunstancias, y aportarán las pruebas que consideren oportunas. Acreditada la efectividad de dichas alteraciones ante la Administración tributaria, se acordará la reducción de los índices o módulos que proceda.

Asimismo, conforme al mismo procedimiento indicado en el párrafo anterior, se podrá solicitar la reducción de los índices o módulos en los casos en que el titular de la actividad se encuentre en situación de incapacidad temporal y no tenga otro personal empleado.

<small>Se modifica el apartado 2 por el art. 1.4 del Real Decreto 1466/2007, de 2 de noviembre. [Ref. BOE-A-2007-19883](https://www.boe.es/buscar/doc.php?id=BOE-A-2007-19883)</small>

<small>Se modifica por el art. 2.7 del Real Decreto 1496/2003, de 28 de noviembre. [Ref. BOE-A-2003-21845](https://www.boe.es/buscar/doc.php?id=BOE-A-2003-21845)</small>

<small>Se modifica el apartado 2 por el art. 1.7 del Real Decreto 3422/2000, de 15 de diciembre. [Ref. BOE-A-2000-22718](https://www.boe.es/buscar/doc.php?id=BOE-A-2000-22718)</small>

<small>Se modifican los apartados 1 y 2 por el art. 1.7 del Real Decreto 296/1998, de 27 de febrero. [Ref. BOE-A-1998-4774](https://www.boe.es/buscar/doc.php?id=BOE-A-1998-4774)</small>

<small>Se modifica por el art. 2.1 del Real Decreto 37/1998, de 16 de enero. [Ref. BOE-A-1998-1000](https://www.boe.es/buscar/doc.php?id=BOE-A-1998-1000)</small>

<small>Esta modificación surte efectos desde el 1 de enero de 1998, según establece la disposición final única.</small>

<small>Se modifican los apartados 3 y 4 por el art. 1.4 del Real Decreto 267/1995, de 24 de febrero. [Ref. BOE-A-1995-5277](https://www.boe.es/buscar/doc.php?id=BOE-A-1995-5277)</small>

La RIVA 38.1 confirma dos magnitudes del llamador: la cuota devengada que resulta de imputar los índices y
módulos de la Orden y el importe mínimo de las cuotas a ingresar, que el Ministro «podrá establecer». La
RIVA 38.2 remite la deducción de los activos fijos al capítulo I del título VIII LIVA y prohíbe adelantarla
a una declaración anterior a aquella en que se liquidan las adquisiciones intracomunitarias de activos
fijos o las de inversión del sujeto pasivo: esa restricción de período es un hecho del llamador. Las RIVA
38.3 y 38.4 reducen índices o módulos por incendios, inundaciones o grandes averías, decisión
administrativa que el llamador incorpora al módulo ya minorado.

###### Artículo 39. Periodificación de los ingresos.

El resultado de aplicar lo dispuesto en el artículo anterior se determinará por el sujeto pasivo al término de cada año natural, realizándose, sin embargo, en las declaraciones-liquidaciones correspondientes a los tres primeros trimestres del mismo el ingreso a cuenta de una parte de dicho resultado, calculado conforme al procedimiento que establezca el Ministro de Hacienda.

La liquidación de las operaciones a que se refiere el artículo 123.uno.B) de la Ley del Impuesto se efectuará en la declaración-liquidación correspondiente al período de liquidación en que se devengue el impuesto. No obstante, el sujeto pasivo podrá liquidar las operaciones comprendidas en este párrafo en la declaración-liquidación correspondiente al último período del año natural.

<small>Se modifica por el art. 2.8 del Real Decreto 1496/2003, de 28 de noviembre. [Ref. BOE-A-2003-21845](https://www.boe.es/buscar/doc.php?id=BOE-A-2003-21845)</small>

<small>Se modifica por el art. 2.1 del Real Decreto 37/1998, de 16 de enero. [Ref. BOE-A-1998-1000](https://www.boe.es/buscar/doc.php?id=BOE-A-1998-1000)</small>

<small>Esta modificación surte efectos desde el 1 de enero de 1998, según establece la disposición final única.</small>

<small>Redactado conforme a la corrección de errores publicada en BOE núm. 33, de 8 de febrero de 1993. [Ref. BOE-A-1993-3300](https://www.boe.es/buscar/doc.php?id=BOE-A-1993-3300)</small>

El párrafo primero es el que modela `IvaSimplifiedInstalmentPayments`: el resultado se determina al término
del año natural y en las tres primeras declaraciones-liquidaciones se ingresa a cuenta una parte de él,
calculada conforme al procedimiento del Ministro. El párrafo segundo sitúa la liquidación de las
operaciones de la letra B) del art. 123 en el período en que se devengan o, a opción del sujeto pasivo, en
la declaración del último período del año: es la regla de imputación temporal que el llamador aplica al
repartir las magnitudes por período.

###### Artículo 42. Aprobación de índices o módulos.

1\. El Ministro de Economía y Hacienda aprobará los índices, módulos y demás parámetros a efectos de lo dispuesto en el artículo 123, apartado uno de la Ley del Impuesto.

2\. La Orden ministerial podrá referirse a un período de tiempo superior al año, en cuyo caso se determinará por separado el método de cálculo correspondiente a cada uno de los años comprendidos.

3\. La Orden ministerial deberá publicarse en el "Boletín Oficial del Estado" antes del día 1 del mes de diciembre anterior al inicio del período anual de aplicación correspondiente.

<small>Se modifica por el art. 2.1 del Real Decreto 37/1998, de 16 de enero. [Ref. BOE-A-1998-1000](https://www.boe.es/buscar/doc.php?id=BOE-A-1998-1000)</small>

<small>Esta modificación surte efectos desde el 1 de enero de 1998, según establece la disposición final única.</small>

La Orden ministerial de la RIVA 42 no está en `sources/`: el módulo recibe sus cuantías ya calculadas.

```catala-metadata
declaration scope IvaSimplifiedAnnualSettlement:
  # Art. 123.uno y RIVA 38: cuota anual del régimen simplificado por índices y módulos.
  # Art. 123.uno.A) c): el prorrateo alcanza solo a las adquisiciones comunes
  # (`input_vat_on_common_acquisitions`); `input_vat_on_current_operations` son las
  # operaciones corrientes no comunes, afectadas solo a esta actividad. Letra C): el sumando
  # de activos fijos es una deducción en cuota y lleva su propio suelo `$0` (ADR 027 §4).
  input accrued_vat_and_retail_surcharge_from_modules content money
  input input_vat_on_current_operations content money
  input input_vat_on_common_acquisitions content money
  input input_vat_on_travel_hospitality_and_restaurants content money
  input activity_is_carried_out_in_determined_premises content boolean
  input input_vat_on_agricultural_compensations_paid content money
  input effective_use_share_of_common_acquisitions content decimal
  input vat_on_intra_community_acquisitions content money
  input vat_on_reverse_charge_operations content money
  input vat_on_fixed_asset_disposals content money
  input input_vat_on_fixed_assets content money
  input minimum_amount_fixed_by_the_minister content money
  internal hard_to_justify_input_vat content money
  internal deductible_input_vat_on_current_operations content money
  internal accrued_vat_from_article_123_operations content money
  internal settlement_result_before_the_minimum content money
  output deductible_input_vat content money
  output settlement_result content money
  output amount_to_be_paid content money

declaration scope IvaSimplifiedInstalmentPayments:
  # Art. 39 RIVA: ingreso a cuenta en las tres primeras declaraciones-liquidaciones.
  input annual_settlement_result content money
  input ministerial_instalment_share content decimal
  input instalments_already_made content integer
  output instalment_amount content money
  output final_declaration_amount content money
```

```catala
scope IvaSimplifiedAnnualSettlement:
  # Contrato de las entradas del llamador (art. 123.uno LIVA, RIVA 38 y ADR 015 §4):
  # -- accrued_vat_and_retail_surcharge_from_modules: importe de las cuotas devengadas de IVA y
  #    del recargo de equivalencia por los índices, módulos y demás parámetros de la Orden del
  #    ejercicio (art. 123.uno.A), párrafo primero, y RIVA 38.1 y 42), ya calculado por el
  #    llamador y redondeado al céntimo.
  # -- input_vat_on_current_operations: cuotas soportadas o satisfechas por operaciones
  #    corrientes afectadas a esta actividad y no utilizadas en común en otras actividades del
  #    régimen (párrafo segundo), con las cuotas de la letra a) incluidas cuando las haya. No
  #    trae el prorrateo de la letra c): ese lo calcula el módulo sobre la otra bolsa (ADR 027
  #    §4.2).
  # -- input_vat_on_common_acquisitions: cuotas soportadas o satisfechas por las adquisiciones o
  #    importaciones de bienes y servicios utilizadas en común en varias actividades por las que
  #    el sujeto está acogido al régimen (letra c)); es la magnitud que la letra c) prorratea y
  #    es disjunta de `input_vat_on_current_operations`, así que una cuota no va en las dos
  #    bolsas. El llamador no incluye aquí las cuotas de la letra a) (ADR 027 §4.2).
  # -- input_vat_on_travel_hospitality_and_restaurants: parte de `input_vat_on_current_operations`
  #    que son cuotas por servicios de desplazamiento o viajes, hostelería y restauración (letra
  #    a)); $0 si no las hay o la actividad no se desarrolla en local determinado.
  # -- activity_is_carried_out_in_determined_premises: el supuesto de hecho de la letra a), que
  #    la actividad se desarrolle en local determinado.
  # -- input_vat_on_agricultural_compensations_paid: compensaciones agrícolas del art. 130
  #    satisfechas a empresarios acogidos al régimen especial de la agricultura, ganadería y
  #    pesca (letra d)).
  # -- effective_use_share_of_common_acquisitions: proporción de utilización efectiva de las
  #    adquisiciones comunes a varias actividades del régimen (letra c)); 1.0 si no hay
  #    adquisiciones comunes o el prorrateo no procede.
  # -- vat_on_intra_community_acquisitions: cuotas devengadas por adquisiciones intracomunitarias
  #    de bienes (letra B) 1.º).
  # -- vat_on_reverse_charge_operations: cuotas devengadas por las operaciones del art. 84.uno.2.º
  #    (letra B) 2.º).
  # -- vat_on_fixed_asset_disposals: cuotas devengadas por entregas de activos fijos materiales y
  #    transmisiones de activos fijos inmateriales (letra B) 3.º).
  # -- input_vat_on_fixed_assets: cuotas soportadas o satisfechas por adquisición o importación
  #    de activos fijos deducibles en el año (letra C) y RIVA 38.2). Es una deducción en cuota:
  #    su sumando se acota en $0 y un importe negativo no puede aumentar la cuota a ingresar
  #    (ADR 003 §4.1, ADR 023 §2 y ADR 027 §4.2).
  # -- minimum_amount_fixed_by_the_minister: importe mínimo de las cuotas a ingresar de la
  #    actividad (RIVA 38.1, párrafo segundo); $0 si la Orden del ejercicio no fija mínimo.

  # Art. 123.uno.A), letra e): «Adicionalmente, los empresarios o profesionales tendrán
  # derecho [...] a deducir el 1 por ciento del importe de la cuota devengada a que se
  # refiere el párrafo primero de este apartado, en concepto de cuotas soportadas de
  # difícil justificación». Un solo producto de un importe legal por una fracción, con un
  # único redondeo al céntimo (ADR 003 §3.c.1 y §3.d.1), y suelo de $0 (ADR 003 §4.1).
  definition hard_to_justify_input_vat equals
    Money.max of $0, (accrued_vat_and_retail_surcharge_from_modules * 1%)

  # Art. 123.uno.A), párrafo segundo, con las reglas c), d) y e): del importe de las
  # cuotas devengadas «podrá deducirse el importe de las cuotas soportadas o
  # satisfechas por operaciones corrientes relativas a bienes o servicios afectados a
  # la actividad». La letra c) prorratea las adquisiciones comunes por la utilización
  # efectiva —la fracción se acota en [0, 1] antes de multiplicar, ADR 003 §3.e.2—, la
  # letra d) añade las compensaciones agrícolas satisfechas y la letra e) el 1 por
  # ciento de difícil justificación. Cada sumando y el total llevan su suelo de $0
  # (ADR 003 §4.1); el prorrateo es un solo producto `money * decimal` y alcanza solo a
  # `input_vat_on_common_acquisitions`, no al total de las cuotas corrientes (ADR 027
  # §4.2).
  label deductible_input_vat_on_current_operations_rule_art_123_1_a
  definition deductible_input_vat_on_current_operations equals
    let effective_use_share equals
      Decimal.max of 0.0, (Decimal.min of effective_use_share_of_common_acquisitions, 1.0) in
    let non_common_input_vat equals
      Money.max of $0, input_vat_on_current_operations in
    let prorated_common_input_vat equals
      Money.max of $0, (input_vat_on_common_acquisitions * effective_use_share) in
    let agricultural_compensations_input_vat equals
      Money.max of $0, input_vat_on_agricultural_compensations_paid in
    Money.max of $0,
      (non_common_input_vat
        + prorated_common_input_vat
        + agricultural_compensations_input_vat
        + hard_to_justify_input_vat)

  # Art. 123.uno.A), letra a): «No serán deducibles las cuotas soportadas por los
  # servicios de desplazamiento o viajes, hostelería y restauración en el supuesto de
  # empresarios o profesionales que desarrollen su actividad en local determinado». El
  # supuesto de hecho es que la actividad se desarrolle en local determinado —cualquier
  # edificación, excluidos almacenes, aparcamientos o depósitos cerrados al público—, y
  # entonces esas cuotas salen de la deducción; las demás reglas de la letra A) siguen
  # aplicándose igual, y el prorrateo de la letra c) sigue alcanzando solo a las
  # adquisiciones comunes, en las que el llamador no incluye esas cuotas (ADR 027 §4.2).
  # Es una excepción legal con `label` y `exception`, sin condiciones negativas en la
  # regla general (AGENTS.md §1.2).
  label travel_and_hospitality_input_vat_not_deductible_art_123_1_a
  exception deductible_input_vat_on_current_operations_rule_art_123_1_a
  definition deductible_input_vat_on_current_operations
  under condition activity_is_carried_out_in_determined_premises
  consequence equals
    let effective_use_share equals
      Decimal.max of 0.0, (Decimal.min of effective_use_share_of_common_acquisitions, 1.0) in
    let non_common_input_vat equals
      Money.max of $0,
        (input_vat_on_current_operations
          - input_vat_on_travel_hospitality_and_restaurants) in
    let prorated_common_input_vat equals
      Money.max of $0, (input_vat_on_common_acquisitions * effective_use_share) in
    let agricultural_compensations_input_vat equals
      Money.max of $0, input_vat_on_agricultural_compensations_paid in
    Money.max of $0,
      (non_common_input_vat
        + prorated_common_input_vat
        + agricultural_compensations_input_vat
        + hard_to_justify_input_vat)

  # Art. 123.uno.B): «Al importe resultante de lo dispuesto en la letra anterior se
  # añadirán las cuotas devengadas por las siguientes operaciones: 1.º Las adquisiciones
  # intracomunitarias de bienes. 2.º Las operaciones a que se refiere el artículo 84,
  # apartado uno, número 2.º de esta Ley. 3.º Las entregas de activos fijos materiales y
  # las transmisiones de activos fijos inmateriales». Se suman al resultado de la letra
  # A), no a la cuota devengada por módulos.
  definition accrued_vat_from_article_123_operations equals
    (accrued_vat_and_retail_surcharge_from_modules
      - deductible_input_vat_on_current_operations)
      + vat_on_intra_community_acquisitions
      + vat_on_reverse_charge_operations
      + vat_on_fixed_asset_disposals

  # Art. 123.uno.C): «Del resultado de las dos letras anteriores se deducirá el importe
  # de las cuotas soportadas o satisfechas por la adquisición o importación de activos
  # fijos». Opera sobre el resultado ya formado de las letras A) y B). El sumando de la
  # letra C) es una deducción en cuota y lleva su propio suelo de $0, de modo que unas
  # cuotas de activos fijos negativas no aumentan la cuota a ingresar (ADR 003 §4.1,
  # ADR 023 §2 y ADR 027 §4.2). El resultado no se acota: puede ser negativo y el signo
  # es información de la liquidación (ADR 003 §4.1); el suelo llega en la cuota a
  # ingresar.
  definition settlement_result_before_the_minimum equals
    accrued_vat_from_article_123_operations - Money.max of $0, input_vat_on_fixed_assets

  # Art. 123.uno.A) a C): cuotas soportadas deducibles del año, corrientes y de activos
  # fijos. Es un dato de la liquidación para el llamador: no entra en la cascada, que
  # deduce los activos fijos en la letra C) y ya los ha restado en
  # `settlement_result_before_the_minimum`. El sumando de activos fijos se acota en $0
  # igual que en la letra C) (ADR 027 §4.2), así que las dos publicaciones del mismo
  # sumando coinciden.
  definition deductible_input_vat equals
    deductible_input_vat_on_current_operations + Money.max of $0, input_vat_on_fixed_assets

  # RIVA 38.1, párrafo segundo: el Ministro «podrá establecer [...] un importe mínimo de
  # las cuotas a ingresar para cada actividad». Es el suelo del importe mínimo que la
  # ADR 015 §4 nombra, aplicado con `Money.max` sobre dos importes legales; con la Orden
  # sin mínimo el llamador pasa $0 y el suelo no altera el resultado.
  definition settlement_result equals
    Money.max of minimum_amount_fixed_by_the_minister, (settlement_result_before_the_minimum)

  # Art. 123.uno.A) a C): la cuota a ingresar no puede ser negativa. Cuando no hay
  # mínimo y el resultado de la liquidación es negativo, la cuota a ingresar es nula;
  # el resultado negativo sigue visible en `settlement_result_before_the_minimum`.
  definition amount_to_be_paid equals
    Money.max of $0, (settlement_result)
```

```catala
scope IvaSimplifiedInstalmentPayments:
  # Contrato de las entradas del llamador (art. 39, párrafo primero, RIVA y ADR 015 §4):
  # -- annual_settlement_result: resultado de aplicar el art. 38 RIVA al término del año natural.
  # -- ministerial_instalment_share: parte de ese resultado que se ingresa a cuenta en cada una de
  #    las tres primeras declaraciones-liquidaciones del año, «calculado conforme al procedimiento
  #    que establezca el Ministro de Hacienda»; la Orden no está en `sources/`.
  # -- instalments_already_made: declaraciones-liquidaciones del año en que ya se practicó el
  #    ingreso a cuenta, de 0 a 3 (precondición del llamador: no se acota aquí).

  # Art. 39, párrafo primero, RIVA: «El resultado de aplicar lo dispuesto en el artículo
  # anterior se determinará por el sujeto pasivo al término de cada año natural,
  # realizándose, sin embargo, en las declaraciones-liquidaciones correspondientes a los
  # tres primeros trimestres del mismo el ingreso a cuenta de una parte de dicho
  # resultado, calculado conforme al procedimiento que establezca el Ministro de
  # Hacienda». La parte es una fracción `decimal` del llamador, acotada en [0, 1]
  # (ADR 003 §3.e.2), y el producto tiene un único redondeo (ADR 003 §3.d.1). El signo
  # se conserva: la ley no acota el ingreso a cuenta a cero (ADR 003 §4.1).
  definition instalment_amount equals
    let instalment_share equals
      Decimal.max of 0.0, (Decimal.min of ministerial_instalment_share, 1.0) in
    annual_settlement_result * instalment_share

  # Art. 39, párrafo primero, RIVA: la declaración del último período del año liquida el
  # resultado anual menos los ingresos a cuenta ya realizados en los tres trimestres
  # anteriores. La diferencia se compone en `decimal` —el resultado menos la parte ya
  # ingresada tantas veces como declaraciones se han presentado— y se convierte a `money`
  # una sola vez, para no encadenar el redondeo del ingreso a cuenta con el de otro
  # producto (ADR 003 §3.c.1 y §3.d.1). El resultado conserva su signo: uno negativo es
  # un saldo a devolver o compensar por las reglas generales, no un importe a ingresar
  # (ADR 003 §4.1).
  definition final_declaration_amount equals
    $1.00 *
      ((decimal of annual_settlement_result)
        - ((decimal of instalment_amount) * (decimal of instalments_already_made)))
```
