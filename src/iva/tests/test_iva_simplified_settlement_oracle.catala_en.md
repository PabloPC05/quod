> Using Iva_simplified_settlement

# Tests (Oracle) — W4-IVR-02 Régimen simplificado: cuota devengada por módulos, cuotas soportadas deducibles, cuota mínima y periodificación (art. 123 LIVA; arts. 38, 39 y 42 RIVA)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado y
de la `catala-metadata` congelada por el Planner, con la aritmética escrita al lado de cada caso. No
procede de ninguna ejecución y no se ha leído el módulo del Coder ni sus tests (`AGENTS.md` §2 y
§5.2): si un caso falla, el hallazgo es que el módulo o la spec congelada están mal, y se escala con
el cierre JSON del ticket sin ajustar el caso.

Texto fijado (el único admisible):

- `sources/liva_37_1992/2026/BOE-A-1992-28740.md` (BOE-A-1992-28740, commit
  `0867881142a53c353d9a33b19995bfa3eec1d349`) — art. 123 en las líneas 4923-4935 (uno.A), 4937-4943
  (uno.B), 4945-4947 (uno.C), 4949 (uno.D) y 4951-4965 (dos a cinco).
- `sources/liva_37_1992/2026/BOE-A-1992-28925.md` (BOE-A-1992-28925, commit
  `4e90a689cede4a4fd9acced448678cc731698503`) — RIVA 1624/1992, arts. 38 (1866-1892), 39 (1894-1906)
  y 42 (1936-1946).

Interfaz que se prueba: la `catala-metadata` congelada en `docs/wave4_backlog/iva_regimenes.json`,
huella `b203d4523ac2786b64365f33784582a6ac3f056c8e3c60ebdd595e010902370e` —la que el ADR 027 §4.2
recongeló para este ticket, con las dos bolsas de cuotas corrientes—, con los dos *scopes* del
ticket, `IvaSimplifiedAnnualSettlement` (doce entradas, cuatro internas y tres salidas) e
`IvaSimplifiedInstalmentPayments` (tres entradas y dos salidas). Todos los escenarios de este fichero
se declaran con el prefijo `Test_Oracle_Iva_Simplified_Settlement_`, que es el de este ticket y de
ningún otro.

Esta entrega parte de la recongelación del ADR 027 §4.4: el prorrateo de la letra c) multiplica solo
`input_vat_on_common_acquisitions`, las dos bolsas son disjuntas y el sumando de la letra C) lleva su
propio suelo `$0`. Los casos que no tienen adquisiciones comunes declaran la entrada nueva en `$0.00`
y conservan intactas sus cifras esperadas, sea cual sea la fracción.

## 0. Texto fijado

### Artículo 123.uno.A) — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:4923-4935`

```text
Uno. A) Los empresarios o profesionales acogidos al régimen simplificado determinarán, para cada actividad a que resulte aplicable este régimen especial, el importe de las cuotas devengadas en concepto de Impuesto sobre el Valor Añadido y del recargo de equivalencia, en virtud de los índices, módulos y demás parámetros, así como del procedimiento que establezca el Ministro de Economía y Hacienda.

Del importe de las cuotas devengadas indicado en el párrafo anterior, podrá deducirse el importe de las cuotas soportadas o satisfechas por operaciones corrientes relativas a bienes o servicios afectados a la actividad por la que el empresario o profesional esté acogido a este régimen especial, de conformidad con lo previsto en el Capítulo I del Título VIII de esta Ley. No obstante, la deducción de las mismas se ajustará a las siguientes reglas:

a) No serán deducibles las cuotas soportadas por los servicios de desplazamiento o viajes, hostelería y restauración en el supuesto de empresarios o profesionales que desarrollen su actividad en local determinado. A estos efectos, se considerará local determinado cualquier edificación, excluyendo los almacenes, aparcamientos o depósitos cerrados al público.

b) Las cuotas soportadas o satisfechas sólo serán deducibles en la declaración-liquidación correspondiente al último período impositivo del año en el que deban entenderse soportadas o satisfechas, por lo que, con independencia del régimen de tributación aplicable en años sucesivos, no procederá su deducción en un período impositivo posterior.

c) Cuando se realicen adquisiciones o importaciones de bienes y servicios para su utilización en común en varias actividades por las que el empresario o profesional esté acogido a este régimen especial, la cuota a deducir en cada una de ellas será la que resulte del prorrateo en función de su utilización efectiva. Si no fuese posible aplicar dicho procedimiento, se imputarán por partes iguales a cada una de las actividades.

d) Podrán deducirse las compensaciones agrícolas a que se refiere el artículo 130 de esta Ley, satisfechas por los empresarios o profesionales por la adquisición de bienes o servicios a empresarios acogidos al régimen especial de la agricultura, ganadería y pesca.

e) Adicionalmente, los empresarios o profesionales tendrán derecho, en relación con las actividades por las que estén acogidos a este régimen especial, a deducir el 1 por ciento del importe de la cuota devengada a que se refiere el párrafo primero de este apartado, en concepto de cuotas soportadas de difícil justificación.
```

### Artículo 123.uno.B) — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:4937-4943`

```text
B) Al importe resultante de lo dispuesto en la letra anterior se añadirán las cuotas devengadas por las siguientes operaciones:

1.º Las adquisiciones intracomunitarias de bienes.

2.º Las operaciones a que se refiere el artículo 84, apartado uno, número 2.º de esta Ley.

3.º Las entregas de activos fijos materiales y las transmisiones de activos fijos inmateriales.
```

### Artículo 123.uno.C) — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:4945-4947`

```text
C) Del resultado de las dos letras anteriores se deducirá el importe de las cuotas soportadas o satisfechas por la adquisición o importación de activos fijos, considerándose como tales los elementos del inmovilizado y, en particular, aquéllos de los que se disponga en virtud de contratos de arrendamiento financiero con opción de compra, tanto si dicha opción es vinculante, como si no lo es.

El ejercicio de este derecho a la deducción se efectuará en los términos que reglamentariamente se establezcan.
```

### Artículo 123.uno.D) — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:4949`

```text
D) La liquidación del impuesto correspondiente a las importaciones de bienes destinados a ser utilizados en actividades por las que el empresario o profesional esté acogido a este régimen especial, se efectuará con arreglo a las normas generales establecidas para la liquidación de las importaciones de bienes.
```

### Artículo 123.dos a cinco y notas de consolidación — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:4951-4965`

```text
Dos. En la estimación indirecta del Impuesto sobre el Valor Añadido se tendrán en cuenta preferentemente los índices, módulos y demás parámetros establecidos para el régimen simplificado, cuando se trate de sujetos pasivos que hayan renunciado a este último régimen.

Tres. Los sujetos pasivos que hubiesen incurrido en omisión o falseamiento de los índices, módulos a que se refiere el apartado uno anterior, estarán obligados al pago de las cuotas tributarias totales que resulten de la aplicación del régimen simplificado, con las sanciones e intereses de demora que proceda.

Cuatro. Reglamentariamente se regulará este régimen simplificado y se determinarán las obligaciones formales y registrales que deberán cumplir los sujetos pasivos acogidos al mismo.

Cinco. En el supuesto de que el sujeto pasivo acogido al régimen especial simplificado realice otras actividades empresariales o profesionales sujetas al Impuesto sobre el Valor Añadido, las sometidas al referido régimen especial tendrán en todo caso la consideración de sector diferenciado de la actividad económica.

Nota de consolidación del BOE, copiada sin el carácter de cita inicial porque en un .catala_en.md ese carácter abre una directiva de módulo: Se modifica el apartado 1.A) y C) por el art. único.6 y 7 de la Ley 3/2006, de 29 de marzo. [Ref. BOE-A-2006-5691](https://www.boe.es/buscar/doc.php?id=BOE-A-2006-5691).

Nota de consolidación del BOE: Se modifica el apartado 1 por el art. 4.20 de la Ley 53/2002, de 30 de diciembre. [Ref. BOE-A-2002-25412](https://www.boe.es/buscar/doc.php?id=BOE-A-2002-25412).

Nota de consolidación del BOE: Se modifica por el art. 6.22 de la Ley 66/1997, de 30 de diciembre. [Ref. BOE-A-1997-28053](https://www.boe.es/buscar/doc.php?id=BOE-A-1997-28053)

Nota de consolidación del BOE: Se modifica el apartado 5.4º por el art. 10.9 de la Ley 13/1996, de 30 de diciembre. [Ref. BOE-A-1996-29117](https://www.boe.es/buscar/doc.php?id=BOE-A-1996-29117)
```

### Artículo 38 RIVA — `sources/liva_37_1992/2026/BOE-A-1992-28925.md:1866-1892`

```text
###### Artículo 38. Contenido del régimen simplificado.

1\. La determinación de las cuotas a ingresar a que se refiere el artículo 123.uno.A) de la Ley del Impuesto se efectuará por el propio sujeto pasivo, calculando el importe total de las cuotas devengadas mediante la imputación a su actividad económica de los índices y módulos que, con referencia concreta a cada actividad y por el período de tiempo anual correspondiente, haya fijado el Ministro de Hacienda, y podrá deducir de dicho importe las cuotas soportadas o satisfechas por la adquisición o importación de bienes y servicios referidos en el artículo 123.uno.A), párrafo segundo.

El Ministro de Hacienda podrá establecer, en el procedimiento que desarrolle el cálculo de lo previsto en el párrafo anterior, un importe mínimo de las cuotas a ingresar para cada actividad a la que se aplique este régimen especial.

2\. A efectos de lo previsto en el apartado uno.C) del artículo 123 de la Ley del Impuesto, la deducción de las cuotas soportadas o satisfechas por la adquisición de activos fijos, considerándose como tales los elementos del inmovilizado, se practicará conforme al capítulo I del título VIII de dicha Ley. No obstante, cuando el sujeto pasivo liquide en la declaración-liquidación del último periodo del ejercicio las cuotas correspondientes a adquisiciones intracomunitarias de activos fijos, o a adquisiciones de tales activos con inversión del sujeto pasivo, la deducción de dichas cuotas no podrá efectuarse en una declaración-liquidación anterior a aquella en que se liquiden tales cuotas.

3\. Cuando el desarrollo de actividades a las que resulte de aplicación el régimen simplificado se viese afectado por incendios, inundaciones u otras circunstancias excepcionales que afectasen a un sector o zona determinada, el Ministro de Hacienda podrá autorizar, con carácter excepcional, la reducción de los índices o módulos.

4\. Cuando el desarrollo de actividades a las que resulte de aplicación el régimen simplificado se viese afectado por incendios, inundaciones, hundimientos o grandes averías en el equipo industrial que supongan alteraciones graves en el desarrollo de la actividad, los interesados podrán solicitar la reducción de los índices o módulos en la Administración o Delegación de la Agencia Estatal de Administración Tributaria correspondiente a su domicilio fiscal en el plazo de 30 días a contar desde la fecha en que se produzcan dichas circunstancias, y aportarán las pruebas que consideren oportunas. Acreditada la efectividad de dichas alteraciones ante la Administración tributaria, se acordará la reducción de los índices o módulos que proceda.

Asimismo, conforme al mismo procedimiento indicado en el párrafo anterior, se podrá solicitar la reducción de los índices o módulos en los casos en que el titular de la actividad se encuentre en situación de incapacidad temporal y no tenga otro personal empleado.

Nota de consolidación del BOE: Se modifica el apartado 2 por el art. 1.4 del Real Decreto 1466/2007, de 2 de noviembre. [Ref. BOE-A-2007-19883](https://www.boe.es/buscar/doc.php?id=BOE-A-2007-19883)

Nota de consolidación del BOE: Se modifica por el art. 2.7 del Real Decreto 1496/2003, de 28 de noviembre. [Ref. BOE-A-2003-21845](https://www.boe.es/buscar/doc.php?id=BOE-A-2003-21845)

Nota de consolidación del BOE: Se modifica el apartado 2 por el art. 1.7 del Real Decreto 3422/2000, de 15 de diciembre. [Ref. BOE-A-2000-22718](https://www.boe.es/buscar/doc.php?id=BOE-A-2000-22718)

Nota de consolidación del BOE: Se modifican los apartados 1 y 2 por el art. 1.7 del Real Decreto 296/1998, de 27 de febrero. [Ref. BOE-A-1998-4774](https://www.boe.es/buscar/doc.php?id=BOE-A-1998-4774)

Nota de consolidación del BOE: Se modifica por el art. 2.1 del Real Decreto 37/1998, de 16 de enero. [Ref. BOE-A-1998-1000](https://www.boe.es/buscar/doc.php?id=BOE-A-1998-1000)

Nota de consolidación del BOE: Esta modificación surte efectos desde el 1 de enero de 1998, según establece la disposición final única.

Nota de consolidación del BOE: Se modifican los apartados 3 y 4 por el art. 1.4 del Real Decreto 267/1995, de 24 de febrero. [Ref. BOE-A-1995-5277](https://www.boe.es/buscar/doc.php?id=BOE-A-1995-5277)
```

### Artículo 39 RIVA — `sources/liva_37_1992/2026/BOE-A-1992-28925.md:1894-1906`

```text
###### Artículo 39. Periodificación de los ingresos.

El resultado de aplicar lo dispuesto en el artículo anterior se determinará por el sujeto pasivo al término de cada año natural, realizándose, sin embargo, en las declaraciones-liquidaciones correspondientes a los tres primeros trimestres del mismo el ingreso a cuenta de una parte de dicho resultado, calculado conforme al procedimiento que establezca el Ministro de Hacienda.

La liquidación de las operaciones a que se refiere el artículo 123.uno.B) de la Ley del Impuesto se efectuará en la declaración-liquidación correspondiente al período de liquidación en que se devengue el impuesto. No obstante, el sujeto pasivo podrá liquidar las operaciones comprendidas en este párrafo en la declaración-liquidación correspondiente al último período del año natural.

Nota de consolidación del BOE: Se modifica por el art. 2.8 del Real Decreto 1496/2003, de 28 de noviembre. [Ref. BOE-A-2003-21845](https://www.boe.es/buscar/doc.php?id=BOE-A-2003-21845)

Nota de consolidación del BOE: Se modifica por el art. 2.1 del Real Decreto 37/1998, de 16 de enero. [Ref. BOE-A-1998-1000](https://www.boe.es/buscar/doc.php?id=BOE-A-1998-1000)

Nota de consolidación del BOE: Esta modificación surte efectos desde el 1 de enero de 1998, según establece la disposición final única.

Nota de consolidación del BOE: Redactado conforme a la corrección de errores publicada en BOE núm. 33, de 8 de febrero de 1993. [Ref. BOE-A-1993-3300](https://www.boe.es/buscar/doc.php?id=BOE-A-1993-3300)
```

### Artículo 42 RIVA — `sources/liva_37_1992/2026/BOE-A-1992-28925.md:1936-1946`

```text
###### Artículo 42. Aprobación de índices o módulos.

1\. El Ministro de Economía y Hacienda aprobará los índices, módulos y demás parámetros a efectos de lo dispuesto en el artículo 123, apartado uno de la Ley del Impuesto.

2\. La Orden ministerial podrá referirse a un período de tiempo superior al año, en cuyo caso se determinará por separado el método de cálculo correspondiente a cada uno de los años comprendidos.

3\. La Orden ministerial deberá publicarse en el "Boletín Oficial del Estado" antes del día 1 del mes de diciembre anterior al inicio del período anual de aplicación correspondiente.

Nota de consolidación del BOE: Se modifica por el art. 2.1 del Real Decreto 37/1998, de 16 de enero. [Ref. BOE-A-1998-1000](https://www.boe.es/buscar/doc.php?id=BOE-A-1998-1000)

Nota de consolidación del BOE: Esta modificación surte efectos desde el 1 de enero de 1998, según establece la disposición final única.
```

## 0.1 Contrato de lectura: la cadena que impone el art. 123.uno, letra a letra

El art. 123.uno no describe una suma conmutativa sino una cascada de tres letras, y el RIVA 38.1 y
38.2 confirman el orden. Sea

- `M` = `accrued_vat_and_retail_surcharge_from_modules`: «el importe de las cuotas devengadas en
  concepto de Impuesto sobre el Valor Añadido y del recargo de equivalencia … en virtud de los
  índices, módulos y demás parámetros» (art. 123.uno.A), párrafo primero). Es un importe legal que
  llega del llamador (ADR 015 §4): la Orden ministerial del art. 42 RIVA no está en `sources/`.
- `CUR` = `input_vat_on_current_operations`, las cuotas soportadas por operaciones corrientes
  afectadas **solo a esta actividad**; `CMN` = `input_vat_on_common_acquisitions`, las utilizadas
  **en común** en varias actividades del régimen; `TRV` =
  `input_vat_on_travel_hospitality_and_restaurants`; `PRE` =
  `activity_is_carried_out_in_determined_premises`; `CMP` =
  `input_vat_on_agricultural_compensations_paid`; `SHA` =
  `effective_use_share_of_common_acquisitions`; `IC` = `vat_on_intra_community_acquisitions`; `RC` =
  `vat_on_reverse_charge_operations`; `FAD` = `vat_on_fixed_asset_disposals`; `FAI` =
  `input_vat_on_fixed_assets`; `MIN` = `minimum_amount_fixed_by_the_minister`.

`CUR` y `CMN` son **bolsas disjuntas** (ADR 027 §4.2.2): la primera es lo afectado solo a esta
actividad y la segunda lo común, que el módulo prorratea. El llamador reparte, y no incluye en `CMN`
las cuotas de la letra a) (ADR 027 §4.2.3), de modo que hay **un solo** campo de viajes.

La lectura que este fichero aplica, y que deduzco del texto:

1. **Letra A), regla a).** «No serán deducibles las cuotas soportadas por los servicios de
   desplazamiento o viajes, hostelería y restauración en el supuesto de … local determinado». La
   exclusión se activa con el hecho `PRE` y el precepto no distingue entre bolsas —dice «las cuotas
   soportadas por los servicios …», sin más—, pero su único importe declarado es `TRV`, que el
   llamador entrega ya separado de `CMN`:
   `base_corriente = Money.max of $0.00, (CUR - (if PRE then TRV else $0.00))`.
2. **Letra A), regla c).** «Cuando se realicen adquisiciones o importaciones de bienes y servicios
   para su utilización **en común** en varias actividades …, la cuota a deducir en cada una de ellas
   será la que resulte del prorrateo en función de su utilización efectiva». El objeto del prorrateo
   es la adquisición común y el sujeto del cálculo es la actividad: el producto se aplica **solo** a
   `CMN`, con la fracción acotada en `[0, 1]` (ADR 003 §3.e.2) y un solo `money * decimal` (ADR 003
   §3.d): `comun_imputada = Money.max of $0.00, (CMN * acotar(SHA, 0, 1))`. `CUR` **no** se
   multiplica por la fracción: no hay nada que repartir en lo que está afecto solo a esta actividad.
3. **Letra A), regla d).** Las compensaciones agrícolas del art. 130 «podrán deducirse»: `CMP`, con
   suelo `$0`.
4. **Letra A), regla e).** El 1 por ciento se calcula **sobre `M`**, no sobre la cuota ya minorada:
   `dificil_justificacion = M * 0.01`, un solo producto `money * decimal` y un solo redondeo al
   céntimo, alejándose de cero (ADR 003 §3.c.1 y §3.d).
5. **Letra B).** «Al importe resultante de lo dispuesto en la letra anterior se añadirán» las cuotas
   de las adquisiciones intracomunitarias, de las operaciones del art. 84.uno.2.º y de las entregas
   de activos fijos: `+ (IC + RC + FAD)`.
6. **Letra C).** «Del resultado de las dos letras anteriores se deducirá» el IVA soportado por
   activos fijos: `- Money.max of $0.00, FAI`. Es una deducción **en cuota**, no un sumando de una
   base, y lleva su propio suelo `$0` (ADR 003 §4.1 y ADR 027 §4.2.5): un `FAI` negativo no puede
   devolver una deducción negativa ni *aumentar* la cuota a ingresar.
7. **RIVA 38.1, párrafo segundo.** «un importe mínimo de las cuotas a ingresar para cada actividad»:
   `amount_to_be_paid = Money.max of MIN, (settlement_result)`.

De ahí:

- `deductible_input_vat_on_current_operations` (la interna que declara la spec) = la deducción de la
  letra A) y del párrafo segundo, con el suelo `$0` en **cada sumando por separado** y en el total
  (ADR 003 §4.1; ADR 027 §4.3.2): `Money.max of $0.00, (base_corriente + comun_imputada +
  Money.max of $0.00, CMP) + dificil_justificacion`.
- `deductible_input_vat` = total de cuotas soportadas deducibles del precepto, es decir
  `deducible_corriente + Money.max of $0.00, FAI`; es el nombre genérico de la salida, frente a la
  interna, que la spec reserva para la sola letra A) y el párrafo segundo.
- `settlement_result_before_the_minimum` (la interna que declara la spec) =
  `M - deducible_corriente + (IC + RC + FAD) - Money.max of $0.00, FAI`. Es el saldo de la
  cascada A → B → C y **puede ser negativo**: el umbral `$0` del backlog lo dice expresamente («el
  resultado puede ser negativo **antes del importe mínimo** de RIVA 38.1, párrafo segundo»). Es una
  magnitud interna y un test no la puede contrastar; lo que sí fija el fichero es su valor a mano en
  la prosa de cada caso.
- `settlement_result` = `amount_to_be_paid` = `Money.max of MIN,
  (settlement_result_before_the_minimum)`. Las dos salidas son la misma magnitud porque el precepto
  define **una sola**: «un importe mínimo de las **cuotas a ingresar**» (RIVA 38.1, párrafo segundo),
  y la spec no declara ninguna tercera cantidad de la que se distingan. El sufijo `_before_the_minimum`
  de la interna existe justamente para nombrar el saldo previo, de modo que la salida que se llama
  `settlement_result` es el saldo ya acotado: así lo lee también el ADR 015 §4 («si la Orden del
  ejercicio no fija mínimo, el llamador pasa `$0` y `Money.max` no altera **el resultado**», es decir,
  el `Money.max` opera sobre el resultado y no sobre una copia suya) y la nota del backlog del umbral
  `$0`, que reserva el signo negativo para el momento **anterior** al mínimo y atribuye a la **cuota a
  ingresar** el valor nulo. Con `MIN` a `$0.00` el suelo deja en `$0.00` un saldo negativo —el mínimo
  no devuelve el céntimo— y con `MIN` por encima del saldo la cuota es el mínimo. Las §§1.5 y 1.6 fijan
  el suelo sobre `-$10.00` y sobre `-$0.01`, y la §2.3 lo fija en el umbral del propio mínimo.

Ninguno de los productos encadena dos redondeos: `CUR - TRV` es una resta de importes legales,
`CMN * SHA` es un solo producto `money * decimal`, `M * 0.01` es otro producto aislado y las sumas y
restas de la cascada son `money` con `money` (ADR 003 §3.c.2: un `money` intermedio solo es legítimo
cuando el importe intermedio es él mismo un importe legal, y aquí lo son la cuota devengada, las
cuotas soportadas y el mínimo de la Orden). Como `SHA` llega del llamador y el redondeo de `money`
ocurre al céntimo, la fracción es un dato de precisión libre y no un importe.

## 0.2 Situación base

Salvo que el escenario diga otra cosa, todos los casos parten de esta situación: una sola actividad,
sin adquisiciones comunes, sin operaciones de la letra B), sin activos fijos y con una Orden
ministerial que no fija mínimo.

| Entrada | Valor base | Precepto |
| :--- | :--- | :--- |
| `accrued_vat_and_retail_surcharge_from_modules` | `$10,000.00` | art. 123.uno.A), párrafo primero; RIVA 38.1; RIVA 42 |
| `input_vat_on_current_operations` | `$1,000.00` | art. 123.uno.A), párrafo segundo |
| `input_vat_on_common_acquisitions` | `$0.00` | art. 123.uno.A) c) |
| `input_vat_on_travel_hospitality_and_restaurants` | `$0.00` | art. 123.uno.A) a) |
| `activity_is_carried_out_in_determined_premises` | `true` | art. 123.uno.A) a) |
| `input_vat_on_agricultural_compensations_paid` | `$0.00` | art. 123.uno.A) d); art. 130 |
| `effective_use_share_of_common_acquisitions` | `1.0` | art. 123.uno.A) c) |
| `vat_on_intra_community_acquisitions` | `$0.00` | art. 123.uno.B).1.º |
| `vat_on_reverse_charge_operations` | `$0.00` | art. 123.uno.B).2.º |
| `vat_on_fixed_asset_disposals` | `$0.00` | art. 123.uno.B).3.º |
| `input_vat_on_fixed_assets` | `$0.00` | art. 123.uno.C); RIVA 38.2 |
| `minimum_amount_fixed_by_the_minister` | `$0.00` | RIVA 38.1, párrafo segundo |

Con la situación base: `deducible_corriente = $1,000.00` (la bolsa común está a `$0.00`, así que su
prorrateo es `$0.00`); `dificil_justificacion = $10,000.00 × 0.01
= $100.00`; `deductible_input_vat = $1,100.00`; `settlement_result = $10,000.00 - $1,100.00 =
$8,900.00`; `amount_to_be_paid = Money.max of $0.00, ($8,900.00) = $8,900.00`.

**El valor base de `SHA` es `1.0` a propósito.** Con utilización efectiva plena el prorrateo es
neutro, y como la bolsa común base es `$0.00` la fracción no tiene nada que multiplicar: los casos de
las §§1, 2, 3, 5 y 6 aíslan las letras A), B), C), d) y e) sin que la regla c) pueda contaminarlos, y
el prorrateo se prueba aparte en la §4, que es la única sección con `CMN` distinto de cero.

## 0.3 Lo que la spec congelada deja abierto, y dónde puede doler

Este fichero es ciego y no puede leer el módulo; lo que sí puede es dejar escrito qué lectura adopta
para que un fallo sea atribuible. La recongelación del ADR 027 §4 cierra la duda que la entrega
anterior escalaba —el prorrateo se aplicaba al importe íntegro de `CUR` porque no había base que
repartir—, y con ella:

- las dos bolsas son **disjuntas** y la fracción multiplica **solo** `CMN` (ADR 027 §4.2.2). Los
  casos de la §4 lo fijan en los dos extremos del recorrido de la fracción y en el valor intermedio
  prescrito por el ADR 027 §4.4.3 (`current = $800.00`, `common = $200.00`, fracción `0.5`), y la §4.4
  lo fija en el caso que más duele: con `CUR = $500.00`, `CMN = $0.00` y `SHA = 0.0` la deducción es
  `$500.00`, no `$0.00`.
- la regla a) resta `TRV` de la bolsa no común y no toca la común, porque el llamador no incluye esas
  cuotas en `CMN` (ADR 027 §4.2.3 y §4.4.5). La §3.5 pone las dos bolsas a la vez con local
  determinado y comprueba que el prorrateo de `CMN` sobrevive a la exclusión.
- el sumando de la letra C) lleva su propio suelo `$0` (ADR 027 §4.2.5), que la §1.7 prueba con
  `FAI = -$400.00`.
- la salida `deductible_input_vat` se contrasta en todos los casos con la lectura «total de cuotas
  soportadas deducibles de las letras A) y C)». Un módulo que la publique como la sola letra A)
  fallará por una sola salida, con `settlement_result` y `amount_to_be_paid` correctos, y el hallazgo
  será de interfaz, no de aritmética.
- la metadata congelada declara a la vez la interna `settlement_result_before_the_minimum` y la salida
  `settlement_result`. Este fichero lee que el saldo negativo de la cascada vive en **la interna** y
  que la salida es ese saldo **ya acotado** con el mínimo del RIVA 38.1, párrafo segundo, igual que
  `amount_to_be_paid` (§0.1). La lectura contraria —que la salida publique el saldo previo— haría de
  la interna un duplicado exacto de una salida, que es lo que un sufijo `_before_the_minimum` no
  sugiere, y dejaría sin sitio el importe mínimo, que el texto aplica sobre «las cuotas a ingresar».

Las que siguen abiertas quedan en el cierre JSON del ticket (`open_doubts`); no se resuelven aquí.

## 0.4 Los umbrales del ticket

| Umbral | Precepto | Frontera que se prueba |
| :--- | :--- | :--- |
| `$0` | art. 123.uno.A) a C); RIVA 38.1, párrafo segundo | `amount_to_be_paid` en `$0.00` y en `$0.01`, el suelo del importe mínimo sobre un saldo negativo antes del mínimo (§§1.5, 1.6 y 2) y el suelo del sumando de la letra C) (§1.7) |
| `1 %` | art. 123.uno.A) e) | el 1 por ciento exacto sobre `M`, con el céntimo de la regla e) a los dos lados del medio céntimo (§6) |
| `0` y `1` de la fracción de prorrateo | art. 123.uno.A) c); ADR 003 §3.e.2 | `effective_use_share_of_common_acquisitions` en `0.0` (§4.3), en `1.0` (§4.2) y fuera de su recorrido en `1.01` (§4.6) y `-0.5` (§4.7), con la bolsa común comprobada aparte (§4.4) |

El porcentaje del art. 123.uno.A) e) no es un umbral abierto: el precepto fija un único tipo, el 1
por ciento, y no existe un «0,99 por ciento» ni un «1,01 por ciento» legales. Su frontera real es el
redondeo al céntimo del producto, que la §6 prueba en `$0.005` (medio céntimo, empate), por debajo
(`$0.0049`) y por encima (`$0.0099`). No hay escala de impuesto en este ticket, así que no hay
columna «cuota íntegra» que cerrar contra un cuadro del BOE (ADR 003 §1.2 no se activa).

## 1. La cascada A → B → C

### 1.1 Situación base: letra A), letra e) y suelo del mínimo a `$0`

`M - (CUR + 1 % de M) = $10,000.00 - ($1,000.00 + $100.00) = $8,900.00`; el mínimo de la Orden es
`$0.00`, así que `amount_to_be_paid = $8,900.00`. `deductible_input_vat = $1,000.00 + $100.00 =
$1,100.00`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_base_chain_letter_a:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_base_chain_letter_a:
  # Art. 123.uno.A), párrafo primero y segundo, y letra e): cuota devengada por módulos menos las
  # cuotas soportadas corrientes y el 1 por ciento de difícil justificación.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $10,000.00
  definition result.input_vat_on_current_operations equals $1,000.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $1,100.00
  assertion result.settlement_result = $8,900.00
  assertion result.amount_to_be_paid = $8,900.00
```

### 1.2 Letra B): las tres operaciones que se añaden

Con `IC = $500.00`, `RC = $300.00` y `FAD = $200.00`, la letra B) añade `$1,000.00` al importe
resultante de la letra A): `$8,900.00 + $1,000.00 = $9,900.00`. Las deducciones no cambian
(`$1,100.00`) y el mínimo sigue a `$0.00`. Las tres operaciones del precepto —adquisiciones
intracomunitarias, operaciones del art. 84.uno.2.º y entregas de activos fijos— se suman con el mismo
signo, y el caso las pone a la vez para que ninguna se pierda.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_letter_b_operations:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_letter_b_operations:
  # Art. 123.uno.B).1.º, 2.º y 3.º: 500,00 + 300,00 + 200,00 se añaden al resultado de la letra A).
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $10,000.00
  definition result.input_vat_on_current_operations equals $1,000.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $500.00
  definition result.vat_on_reverse_charge_operations equals $300.00
  definition result.vat_on_fixed_asset_disposals equals $200.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $1,100.00
  assertion result.settlement_result = $9,900.00
  assertion result.amount_to_be_paid = $9,900.00
```

### 1.3 Letra C): el IVA soportado por activos fijos se resta después

Con `FAI = $2,000.00`: `$8,900.00 - $2,000.00 = $6,900.00`, y el total de cuotas soportadas
deducibles pasa a `$1,100.00 + $2,000.00 = $3,100.00`, porque el art. 123.uno.C) es una deducción de
cuotas soportadas y no un menor devengo. El RIVA 38.2 añade que se practica «conforme al capítulo I
del título VIII» y que no puede adelantarse a la declaración en que se liquidan las adquisiciones
intracomunitarias de activos fijos ni las de inversión del sujeto pasivo: esa restricción temporal es
un hecho del llamador y este caso no la reconstruye.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_letter_c_fixed_assets:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_letter_c_fixed_assets:
  # Art. 123.uno.C) y RIVA 38.2: 8.900,00 - 2.000,00 de cuotas soportadas por activos fijos.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $10,000.00
  definition result.input_vat_on_current_operations equals $1,000.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $2,000.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $3,100.00
  assertion result.settlement_result = $6,900.00
  assertion result.amount_to_be_paid = $6,900.00
```

### 1.4 Letras B) y C) juntas: el valor de la cascada completa

`$10,000.00 - $1,100.00 = $8,900.00`; `+ ($500.00 + $300.00 + $200.00) = $9,900.00`;
`- $2,000.00 = $7,900.00`. El importe es el mismo si el módulo sumara B) después de C) —la suma y la
resta son conmutativas—, así que lo que este caso fija es el **valor** de la cascada completa; el
orden solo se vuelve observable en la restricción temporal del RIVA 38.2, que es un hecho del
llamador.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_letters_b_and_c_together:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_letters_b_and_c_together:
  # Art. 123.uno.B) y C): 8.900,00 + 1.000,00 - 2.000,00 = 7.900,00.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $10,000.00
  definition result.input_vat_on_current_operations equals $1,000.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $500.00
  definition result.vat_on_reverse_charge_operations equals $300.00
  definition result.vat_on_fixed_asset_disposals equals $200.00
  definition result.input_vat_on_fixed_assets equals $2,000.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $3,100.00
  assertion result.settlement_result = $7,900.00
  assertion result.amount_to_be_paid = $7,900.00
```

### 1.5 Saldo negativo antes del mínimo: el suelo del importe mínimo en `$0`

Con `M = $1,000.00`, `CUR = $1,000.00` y el 1 por ciento (`$10.00`), el saldo de la cascada es
`$1,000.00 - ($1,000.00 + $10.00) = -$10.00`. El art. 123.uno.A) e) se calcula sobre la cuota
devengada del párrafo primero y no sobre lo que queda después de las demás deducciones, así que el
signo negativo es real; lo que ocurre es que ese saldo es la magnitud **interna**
`settlement_result_before_the_minimum` (§0.1) y las dos salidas del `scope` son el saldo ya acotado
por el mínimo del RIVA 38.1, párrafo segundo: `Money.max of $0.00, (-$10.00) = $0.00`. Es el caso que
el umbral `$0` del backlog nombra —«la cuota a ingresar puede resultar nula y el resultado puede ser
negativo antes del importe mínimo»—, con el mínimo de la Orden aquí a `$0.00`.
`deductible_input_vat = $1,000.00 + $10.00 = $1,010.00`. El mínimo **no devuelve el céntimo**: el
suelo es un importe a ingresar, no un saldo a compensar.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_negative_result_zero_minimum:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_negative_result_zero_minimum:
  # Art. 123.uno.A) e) sobre el párrafo primero: 1.000,00 - (1.000,00 + 10,00) = -10,00 de saldo;
  # RIVA 38.1, párrafo segundo: el mínimo de 0,00 lleva ese saldo a una cuota de 0,00.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $1,000.00
  definition result.input_vat_on_current_operations equals $1,000.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $1,010.00
  assertion result.settlement_result = $0.00
  assertion result.amount_to_be_paid = $0.00
```

### 1.6 El lado inferior exacto de la frontera `$0`: un saldo de `-$0.01`

`M = $1.00` y `CUR = $1.00`: el 1 por ciento de la cuota devengada es `$0.01`, la deducción total es
`$1.00 + $0.01 = $1.01` y el saldo de la cascada `$1.00 - $1.01 = -$0.01`, que es exactamente el punto
inferior de la frontera del umbral (`$0.00 - 0.01`) y el segundo importe negativo literal de la clase
`negative_money` en este fichero. Con el mínimo de la Orden a `$0.00`, `Money.max of $0.00, (-$0.01)`
deja la cuota a ingresar en `$0.00` y no en `-$0.01`: el mínimo no devuelve el céntimo al sujeto
pasivo. Emparejado con la §2.1 (`amount_to_be_paid = $0.00`) y la §2.2 (`$0.01`), cierra la frontera
del umbral en los dos literales que el precepto permite observar.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_result_one_cent_below_zero:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_result_one_cent_below_zero:
  # Art. 123.uno.A) e) y RIVA 38.1, párrafo segundo: 1,00 - (1,00 + 0,01) = -0,01 de saldo; el
  # mínimo de 0,00 lleva las dos salidas a 0,00.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $1.00
  definition result.input_vat_on_current_operations equals $1.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $1.01
  assertion result.settlement_result = $0.00
  assertion result.amount_to_be_paid = $0.00
```

### 1.7 El sumando de la letra C) tiene su propio suelo `$0`

Con `FAI = -$400.00` y todo lo demás a cero (`M = $0.00`), la letra C) restaría `-$400.00`, es decir
**sumaría** cuatrocientos euros a la cuota: `$0.00 - (-$400.00) = $400.00` antes del mínimo. Eso es
imposible, porque la letra C) es una deducción **en cuota** —«se deducirá el importe de las cuotas
soportadas» (`:4945`)— y el suelo `$0` alcanza a cada sumando por separado (ADR 003 §4.1 y ADR 023
§2, que reserva la conservación del signo para los sumandos de una **base**). Con el suelo:
`deducible_corriente = $0.00`, `applied = Money.max of $0.00, (-$400.00) = $0.00`,
`deductible_input_vat = $0.00`, saldo antes del mínimo `$0.00` y `amount_to_be_paid = $0.00`. Es el
caso que el ADR 027 §4.4.6 manda tener, y el importe negativo literal de la letra C) del fichero.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_fixed_assets_negative_floor:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_fixed_assets_negative_floor:
  # Art. 123.uno.C) y ADR 003 §4.1: max(0,00, -400,00) = 0,00 de deducción y 0,00 de cuota.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $0.00
  definition result.input_vat_on_current_operations equals $0.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals -$400.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $0.00
  assertion result.settlement_result = $0.00
  assertion result.amount_to_be_paid = $0.00
```

## 2. La frontera del umbral `$0`

El umbral `$0` del backlog se prueba en `$0.00` y en `$0.01` sobre la magnitud que el precepto
permite que sea nula: la cuota a ingresar (`amount_to_be_paid`). El lado inferior de la frontera es un
saldo negativo antes del mínimo, que las §§1.5 y 1.6 fijan y que el mínimo lleva a `$0.00`.

### 2.1 Cuota a ingresar exactamente `$0.00`

`M = $0.00` y `CUR = $0.00`: el 1 por ciento de `$0.00` es `$0.00`, no hay deducciones y el resultado
es `$0.00`. Es también el punto en el que todas las lecturas de `deductible_input_vat` coinciden,
porque el 1 por ciento y las compensaciones son cero.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_amount_boundary_zero:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_amount_boundary_zero:
  # Art. 123.uno.A) e): el 1 por ciento de 0,00 es 0,00; cuota a ingresar 0,00.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $0.00
  definition result.input_vat_on_current_operations equals $0.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $0.00
  assertion result.settlement_result = $0.00
  assertion result.amount_to_be_paid = $0.00
```

### 2.2 Cuota a ingresar de `$0.01`

Con `M = $2.00` y `CUR = $1.97`: el 1 por ciento de `$2.00` es `$0.02` exacto y el resultado es
`$2.00 - ($1.97 + $0.02) = $0.01`. Un céntimo es la cuota más pequeña que no es cero y el mínimo a
`$0.00` no la altera, así que la frontera queda fijada en los dos lados.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_amount_boundary_one_cent:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_amount_boundary_one_cent:
  # Art. 123.uno.A): 2,00 - (1,97 + 0,02) = 0,01.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $2.00
  definition result.input_vat_on_current_operations equals $1.97
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $1.99
  assertion result.settlement_result = $0.01
  assertion result.amount_to_be_paid = $0.01
```

### 2.3 El importe mínimo de la Orden prevalece sobre el saldo calculado

El RIVA 38.1, párrafo segundo, permite al Ministro fijar «un importe mínimo de las cuotas a ingresar
para cada actividad». Es una excepción que prevalece sobre el saldo de la cascada y se prueba con el
mínimo en su propio umbral: por debajo, igual y por encima de `$8,900.00`, que es el saldo de la
situación base. Cuatro casos, con el mismo cálculo base en todos (`$10,000.00 - $1,100.00`): el saldo
antes del mínimo es siempre `$8,900.00` y las dos salidas son `Money.max of MIN, ($8,900.00)`.

| `minimum_amount_fixed_by_the_minister` | saldo antes del mínimo | `settlement_result` | `amount_to_be_paid` | Quién prevalece |
| ---: | ---: | ---: | ---: | :--- |
| `$9,000.00` | `$8,900.00` | `$9,000.00` | `$9,000.00` | el mínimo |
| `$8,900.00` | `$8,900.00` | `$8,900.00` | `$8,900.00` | empate |
| `$8,899.99` | `$8,900.00` | `$8,900.00` | `$8,900.00` | el saldo, por un céntimo |
| `$8,900.01` | `$8,900.00` | `$8,900.01` | `$8,900.01` | el mínimo, por un céntimo |

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_minimum_prevails:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_minimum_prevails:
  # RIVA 38.1, párrafo segundo: el mínimo de 9.000,00 prevalece sobre un saldo de 8.900,00.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $10,000.00
  definition result.input_vat_on_current_operations equals $1,000.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $9,000.00
  assertion result.deductible_input_vat = $1,100.00
  assertion result.settlement_result = $9,000.00
  assertion result.amount_to_be_paid = $9,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_minimum_equals_result:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_minimum_equals_result:
  # RIVA 38.1, párrafo segundo: mínimo igual al saldo, 8.900,00; el suelo no cambia nada.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $10,000.00
  definition result.input_vat_on_current_operations equals $1,000.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $8,900.00
  assertion result.deductible_input_vat = $1,100.00
  assertion result.settlement_result = $8,900.00
  assertion result.amount_to_be_paid = $8,900.00
```

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_minimum_one_cent_below_result:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_minimum_one_cent_below_result:
  # RIVA 38.1, párrafo segundo: el mínimo queda un céntimo por debajo y prevalece el saldo.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $10,000.00
  definition result.input_vat_on_current_operations equals $1,000.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $8,899.99
  assertion result.deductible_input_vat = $1,100.00
  assertion result.settlement_result = $8,900.00
  assertion result.amount_to_be_paid = $8,900.00
```

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_minimum_one_cent_above_result:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_minimum_one_cent_above_result:
  # RIVA 38.1, párrafo segundo: el mínimo supera el saldo en un céntimo y prevalece el mínimo.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $10,000.00
  definition result.input_vat_on_current_operations equals $1,000.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $8,900.01
  assertion result.deductible_input_vat = $1,100.00
  assertion result.settlement_result = $8,900.01
  assertion result.amount_to_be_paid = $8,900.01
```

## 3. Regla a): desplazamiento, viajes, hostelería y restauración

La regla a) es la primera excepción que el texto hace prevalecer sobre la regla general de deducción
del párrafo segundo: «No serán deducibles las cuotas soportadas por los servicios de desplazamiento o
viajes, hostelería y restauración **en el supuesto de** empresarios o profesionales que desarrollen su
actividad en local determinado». La excepción tiene dos requisitos y los casos siguientes los separan:
el hecho `PRE` (local determinado) y la existencia de cuotas de esas clases (`TRV`). El precepto
define además el local determinado —«cualquier edificación, excluyendo los almacenes, aparcamientos o
depósitos cerrados al público»—, pero esa calificación es un hecho del llamador que la entrada
booleana ya trae resuelta.

### 3.1 En local determinado las cuotas de viajes y hostelería no se deducen

`CUR = $1,000.00` con `TRV = $200.00` y `PRE = true`: la base deducible es
`$1,000.00 - $200.00 = $800.00`; el 1 por ciento sigue siendo `$100.00` (se calcula sobre `M`, no
sobre la base depurada) y el resultado es `$10,000.00 - ($800.00 + $100.00) = $9,100.00`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_travel_excluded_in_determined_premises:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_travel_excluded_in_determined_premises:
  # Art. 123.uno.A) a): 10.000,00 - ((1.000,00 - 200,00) + 100,00) = 9.100,00.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $10,000.00
  definition result.input_vat_on_current_operations equals $1,000.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $200.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $900.00
  assertion result.settlement_result = $9,100.00
  assertion result.amount_to_be_paid = $9,100.00
```

### 3.2 Fuera de local determinado la misma cuota sí se deduce

Con `TRV = $200.00` pero `PRE = false`, el supuesto de hecho de la regla a) no se realiza y la cuota
es deducible como cualquier otra de operaciones corrientes: base `$1,000.00`, más el 1 por ciento
`$100.00`, resultado `$8,900.00`. La única diferencia con el caso anterior es el hecho del local, y la
diferencia de resultado entre los dos casos (`$9,100.00` frente a `$8,900.00`) es exactamente `TRV`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_travel_deductible_without_determined_premises:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_travel_deductible_without_determined_premises:
  # Art. 123.uno.A) a): la exclusión exige local determinado; sin él, TRV es deducible.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $10,000.00
  definition result.input_vat_on_current_operations equals $1,000.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $200.00
  definition result.activity_is_carried_out_in_determined_premises equals false
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $1,100.00
  assertion result.settlement_result = $8,900.00
  assertion result.amount_to_be_paid = $8,900.00
```

### 3.3 La exclusión consume toda la base corriente

Si `TRV` iguala a `CUR` (`$1,000.00` con `PRE = true`), la base deducible es `$0.00` y solo queda el
1 por ciento: `$10,000.00 - ($0.00 + $100.00) = $9,900.00`. `deductible_input_vat = $100.00`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_travel_equals_all_current_operations:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_travel_equals_all_current_operations:
  # Art. 123.uno.A) a): 10.000,00 - ((1.000,00 - 1.000,00) + 100,00) = 9.900,00.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $10,000.00
  definition result.input_vat_on_current_operations equals $1,000.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $1,000.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $100.00
  assertion result.settlement_result = $9,900.00
  assertion result.amount_to_be_paid = $9,900.00
```

### 3.4 Suelo `$0` de la deducción: la exclusión no puede restar de más

Con `TRV = $1,000.01` sobre `CUR = $1,000.00` la base depurada sería `-$0.01`; la deducción se acota
en `$0` (ADR 003 §4.1: suelo `$0` en toda deducción en cuota) y el resultado es el mismo que en §3.3.
El caso es defensivo —el llamador no debería entregar cuotas de viajes por encima de las soportadas
corrientes— pero es la única forma de fijar el suelo de la resta.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_travel_exceeds_current_operations_floor:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_travel_exceeds_current_operations_floor:
  # ADR 003 §4.1: la deducción corriente no puede ser negativa; 10.000,00 - (0,00 + 100,00).
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $10,000.00
  definition result.input_vat_on_current_operations equals $1,000.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $1,000.01
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $100.00
  assertion result.settlement_result = $9,900.00
  assertion result.amount_to_be_paid = $9,900.00
```

### 3.5 La regla a) y el prorrateo de la letra c) a la vez, con las dos bolsas

Es el caso que separa las dos excepciones del párrafo segundo: `CUR = $1,000.00` con `TRV = $200.00`
y `PRE = true` (regla a)), y `CMN = $400.00` con `SHA = 0.5` (regla c)). La exclusión consume `TRV`
de la bolsa no común y el prorrateo deja en `$400.00 × 0.5 = $200.00` la parte imputable de la común,
de modo que la deducción de operaciones corrientes es `($1,000.00 - $200.00) + $200.00 = $1,000.00`;
con el 1 por ciento `$100.00` el total deducible es `$1,100.00` y la cuota `$10,000.00 - $1,100.00 =
$8,900.00`. Que el resultado coincida con el de la situación base no es casual: `TRV` y la mitad
excluida de `CMN` valen lo mismo, y el caso fija que la regla a) no alcanza a la bolsa común más de
lo que el llamador ya excluyó al entregarla (ADR 027 §4.2.3 y §4.4.5).

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_travel_and_common_bag_together:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_travel_and_common_bag_together:
  # Art. 123.uno.A) a) y c): (1.000,00 - 200,00) + 400,00 x 0,5 = 1.000,00 de deducción corriente;
  # 10.000,00 - (1.000,00 + 100,00) = 8.900,00.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $10,000.00
  definition result.input_vat_on_current_operations equals $1,000.00
  definition result.input_vat_on_common_acquisitions equals $400.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $200.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 0.5
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $1,100.00
  assertion result.settlement_result = $8,900.00
  assertion result.amount_to_be_paid = $8,900.00
```

## 4. Regla c): el prorrateo por utilización efectiva

«Cuando se realicen adquisiciones o importaciones de bienes y servicios para su utilización **en
común** en varias actividades por las que el empresario o profesional esté acogido a este régimen
especial, la cuota a deducir en cada una de ellas será la que resulte del prorrateo en función de su
utilización efectiva. Si no fuese posible aplicar dicho procedimiento, se imputarán por partes
iguales a cada una de las actividades» (`:4931`).

El objeto del prorrateo es la adquisición **común** —`CMN`—, no el importe íntegro de las operaciones
corrientes: `CUR` son las cuotas afectadas solo a esta actividad y no se reparten porque no hay nada
que repartir en ellas (ADR 027 §4.2.2). La fracción de utilización efectiva es un `decimal` acotado
en `[0, 1]` (ADR 003 §3.e.2) y el producto es un solo `money * decimal` con un único redondeo al
céntimo (ADR 003 §3.d). Todos los casos de la sección tienen `TRV = $0.00`, `PRE = true`,
`CMP = $0.00`, `FAI = $0.00` y `MIN = $0.00`, de modo que el 1 por ciento de la letra e) es el único
otro sumando.

| Caso | `M` | `CUR` | `CMN` | `SHA` | `CMN × SHA` | ded. corriente | `deductible_input_vat` | saldo antes del mínimo | `amount_to_be_paid` |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| §4.1 ADR 027 §4.4.3 | `$0.00` | `$800.00` | `$200.00` | `0.5` | `$100.00` | `$900.00` | `$900.00` | `-$900.00` | `$0.00` |
| §4.2 límite superior | `$2,000.00` | `$800.00` | `$200.00` | `1.0` | `$200.00` | `$1,000.00` | `$1,020.00` | `$980.00` | `$980.00` |
| §4.3 fracción nula | `$2,000.00` | `$800.00` | `$200.00` | `0.0` | `$0.00` | `$800.00` | `$820.00` | `$1,180.00` | `$1,180.00` |
| §4.4 la fracción no alcanza a `CUR` | `$1,000.00` | `$500.00` | `$0.00` | `0.0` | `$0.00` | `$500.00` | `$510.00` | `$490.00` | `$490.00` |
| §4.5 partes iguales | `$10,000.00` | `$0.00` | `$1,000.00` | `0.25` | `$250.00` | `$250.00` | `$350.00` | `$9,650.00` | `$9,650.00` |
| §4.6 `1.01` acotado a `1.0` | `$2,000.00` | `$800.00` | `$200.00` | `1.01` | `$200.00` | `$1,000.00` | `$1,020.00` | `$980.00` | `$980.00` |
| §4.7 `-0.5` acotado a `0.0` | `$2,000.00` | `$800.00` | `$200.00` | `-0.5` | `$0.00` | `$800.00` | `$820.00` | `$1,180.00` | `$1,180.00` |

### 4.1 El caso que el texto resuelve: `$800.00` no comunes y `$200.00` comunes al 50 por ciento

`$800.00 + $200.00 × 0.5 = $900.00` de deducción por operaciones corrientes. Con la cuota por
módulos en `$0.00` el 1 por ciento es `$0.00`, el saldo de la cascada es `$0.00 - $900.00 = -$900.00`
y el suelo del importe mínimo del RIVA 38.1, párrafo segundo, deja la cuota a ingresar en `$0.00`.
`deductible_input_vat = $900.00`. Es el valor que el ADR 027 §4.4.3 fija, y la comprobación de que el
prorrateo **no** se aplica al importe íntegro: si la fracción multiplicara `($800.00 + $200.00)` la
deducción sería `$500.00` y el saldo quedaría en `-$500.00`, cuatrocientos euros de menos.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_common_bag_half:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_common_bag_half:
  # Art. 123.uno.A) c) y ADR 027 §4.4.3: 800,00 + 200,00 x 0,5 = 900,00; la cuota cae al suelo 0,00.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $0.00
  definition result.input_vat_on_current_operations equals $800.00
  definition result.input_vat_on_common_acquisitions equals $200.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 0.5
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $900.00
  assertion result.settlement_result = $0.00
  assertion result.amount_to_be_paid = $0.00
```

### 4.2 Límite superior del recorrido de la fracción: `1.0`

Con la misma bolsa común de `$200.00` y la fracción en `1.0`, la parte imputable es la bolsa entera:
`$800.00 + $200.00 × 1.0 = $1,000.00`. El 1 por ciento de `M = $2,000.00` es `$20.00`, el total
deducible `$1,020.00` y la cuota `$2,000.00 - $1,020.00 = $980.00`. Es el extremo superior del
recorrido que el ADR 003 §3.e.2 acota en `[0, 1]` (ADR 027 §4.4.4).

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_effective_use_share_one:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_effective_use_share_one:
  # Art. 123.uno.A) c): 800,00 + 200,00 x 1,0 = 1.000,00; 2.000,00 - (1.000,00 + 20,00) = 980,00.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $2,000.00
  definition result.input_vat_on_current_operations equals $800.00
  definition result.input_vat_on_common_acquisitions equals $200.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $1,020.00
  assertion result.settlement_result = $980.00
  assertion result.amount_to_be_paid = $980.00
```

### 4.3 Límite inferior del recorrido: fracción nula

Con `SHA = 0.0` la bolsa común no se imputa a esta actividad: `$800.00 + $200.00 × 0.0 = $800.00`;
con el 1 por ciento `$20.00` el total deducible es `$820.00` y la cuota `$1,180.00`. La fracción es
la proporción de utilización efectiva **en esta actividad**, así que su extremo inferior deja la
cuota común íntegra en las demás actividades del régimen (ADR 027 §4.4.4).

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_effective_use_share_zero:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_effective_use_share_zero:
  # Art. 123.uno.A) c): 800,00 + 200,00 x 0,0 = 800,00; 2.000,00 - (800,00 + 20,00) = 1.180,00.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $2,000.00
  definition result.input_vat_on_current_operations equals $800.00
  definition result.input_vat_on_common_acquisitions equals $200.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 0.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $820.00
  assertion result.settlement_result = $1,180.00
  assertion result.amount_to_be_paid = $1,180.00
```

### 4.4 La fracción no alcanza nunca a `CUR`

Es el caso defensivo del contrato y el que más discrimina: con `CMN = $0.00` —no hay adquisiciones
comunes— y `SHA = 0.0`, un módulo que aplicara la fracción al importe íntegro de las operaciones
corrientes deduciría `$0.00`; el texto manda deducir los `$500.00` que están afectos solo a esta
actividad, más el 1 por ciento `$10.00`, y dejar la cuota en `$490.00` (ADR 027 §4.4.4: «La fracción
no alcanza nunca a `current`»).

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_share_does_not_reach_current:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_share_does_not_reach_current:
  # Art. 123.uno.A) c) y ADR 027 §4.4.4: sin bolsa común, 500,00 x 0,0 no toca los 500,00 de CUR.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $1,000.00
  definition result.input_vat_on_current_operations equals $500.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 0.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $510.00
  assertion result.settlement_result = $490.00
  assertion result.amount_to_be_paid = $490.00
```

### 4.5 Imputación por partes iguales entre cuatro actividades

`$1,000.00` de bolsa común y `0.25` —la segunda frase de la regla c), «se imputarán por partes
iguales»—: `$1,000.00 × 0.25 = $250.00`, más el 1 por ciento `$100.00` de `M = $10,000.00`, total
`$350.00` y cuota `$9,650.00`. La fracción tiene representación decimal exacta. Un reparto entre tres
actividades daría `1/3 = 0,333…`, que no es un `decimal` exacto: la precisión la decide el llamador y
el módulo multiplica lo que recibe, de modo que este fichero no lo prueba (queda anotado en el cierre
JSON).

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_equal_shares_quarter:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_equal_shares_quarter:
  # Art. 123.uno.A) c), segunda frase: 1.000,00 x 0,25 = 250,00; 10.000,00 - 350,00 = 9.650,00.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $10,000.00
  definition result.input_vat_on_current_operations equals $0.00
  definition result.input_vat_on_common_acquisitions equals $1,000.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 0.25
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $350.00
  assertion result.settlement_result = $9,650.00
  assertion result.amount_to_be_paid = $9,650.00
```

### 4.6 Fracción por encima del límite: `1.01` se acota en `1.0`

La fracción es una proporción y su recorrido legal es `[0, 1]` (ADR 003 §3.e.2: las fracciones que
prorratean se acotan antes de multiplicar). Con `SHA = 1.01` la acotación deja el valor en `1.0`, de
modo que el caso espera exactamente lo mismo que la §4.2: `$1,000.00` de deducción corriente,
`$1,020.00` de total y `$980.00` de cuota. Sin acotación el producto daría `$202.00` y la cuota
`$978.00`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_effective_use_share_clamped_above:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_effective_use_share_clamped_above:
  # ADR 003 §3.e.2: 1,01 se acota a 1,0; 800,00 + 200,00 = 1.000,00 y la cuota queda en 980,00.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $2,000.00
  definition result.input_vat_on_current_operations equals $800.00
  definition result.input_vat_on_common_acquisitions equals $200.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.01
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $1,020.00
  assertion result.settlement_result = $980.00
  assertion result.amount_to_be_paid = $980.00
```

### 4.7 Fracción por debajo del límite: `-0.5` se acota en `0.0`

El otro extremo de la acotación. Con `SHA = -0.5` la fracción vale `0.0`, la parte imputable de la
bolsa común es `$0.00` y el caso coincide con la §4.3: deducción `$820.00` y cuota `$1,180.00`. Sin
acotación el producto restaría cien euros de la deducción.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_effective_use_share_clamped_below:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_effective_use_share_clamped_below:
  # ADR 003 §3.e.2: -0,5 se acota a 0,0; 800,00 + 0,00 = 800,00 y la cuota queda en 1.180,00.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $2,000.00
  definition result.input_vat_on_current_operations equals $800.00
  definition result.input_vat_on_common_acquisitions equals $200.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals -0.5
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $820.00
  assertion result.settlement_result = $1,180.00
  assertion result.amount_to_be_paid = $1,180.00
```

## 5. Regla d): compensaciones agrícolas del art. 130

«Podrán deducirse las compensaciones agrícolas a que se refiere el artículo 130 de esta Ley,
satisfechas por los empresarios o profesionales por la adquisición de bienes o servicios a
empresarios acogidos al régimen especial de la agricultura, ganadería y pesca». Es una deducción
adicional, que se acumula a la de operaciones corrientes y al 1 por ciento.

### 5.1 Con compensaciones de `$100.00`

`$1,000.00` de cuotas corrientes `+ $100.00` de compensaciones `+ $100.00` del 1 por ciento =
`$1,200.00`; resultado `$10,000.00 - $1,200.00 = $8,800.00`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_agricultural_compensations_deducted:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_agricultural_compensations_deducted:
  # Art. 123.uno.A) d) y art. 130: 10.000,00 - (1.000,00 + 100,00 + 100,00) = 8.800,00.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $10,000.00
  definition result.input_vat_on_current_operations equals $1,000.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $100.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $1,200.00
  assertion result.settlement_result = $8,800.00
  assertion result.amount_to_be_paid = $8,800.00
```

### 5.2 Con compensaciones de un céntimo

`$1,000.00 + $0.01 + $100.00 = $1,100.01`; resultado `$8,899.99`. Una compensación de un céntimo es la
deducción más pequeña que no es cero: se suma en el céntimo exacto y no se mezcla con el redondeo del
1 por ciento, que es un producto aparte.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_agricultural_compensation_one_cent:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_agricultural_compensation_one_cent:
  # Art. 123.uno.A) d): 10.000,00 - (1.000,00 + 0,01 + 100,00) = 8.899,99.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $10,000.00
  definition result.input_vat_on_current_operations equals $1,000.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.01
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $1,100.01
  assertion result.settlement_result = $8,899.99
  assertion result.amount_to_be_paid = $8,899.99
```

### 5.3 El suelo es de cada sumando, no solo del total

Con `M = $1,000.00` y todos los sumandos a cero salvo unas compensaciones de `-$50.00`, el suelo
`$0` de **cada sumando por separado** (ADR 003 §4.1; ADR 027 §4.3.2, que escribe un `Money.max` por
sumando) deja la compensación en `$0.00` y el 1 por ciento en `$10.00`: la deducción corriente es
`$10.00` y la cuota `$990.00`. Un suelo solo sobre el total daría `max($0.00, $0.00 + $0.00 -
$50.00 + $10.00) = $0.00` de deducción y `$1,000.00` de cuota; la diferencia de diez euros es la que
fija que el suelo se aplica sumando a sumando. Es un caso defensivo: un llamador no debería entregar
compensaciones negativas (ADR 003 §4.4, las precondiciones son suyas).

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_negative_summand_floor_per_summand:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_negative_summand_floor_per_summand:
  # ADR 003 §4.1 y ADR 027 §4.3.2: max(0,00, -50,00) no resta; la deducción es solo el 1 por ciento.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $1,000.00
  definition result.input_vat_on_current_operations equals $0.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals -$50.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $10.00
  assertion result.settlement_result = $990.00
  assertion result.amount_to_be_paid = $990.00
```

## 6. Regla e): el 1 por ciento de cuotas de difícil justificación

«tendrán derecho … a deducir el 1 por ciento del importe de la cuota devengada a que se refiere el
párrafo primero de este apartado». Tres precisiones del texto gobiernan los casos: el porcentaje es
**uno** (no hay escala), la base es la **cuota devengada del párrafo primero** —IVA y recargo de
equivalencia por módulos, `M`, no la cuota ya minorada— y el producto es un solo `money * decimal` con
un único redondeo al céntimo, alejándose de cero (ADR 003 §3.c.1 y §3.d).

### 6.1 El 1 por ciento exacto de una cuota redonda

`$100.00 × 0.01 = $1.00`; sin otras deducciones el resultado es `$100.00 - $1.00 = $99.00`. Es el
ancla de la regla: el 1 por ciento de una cuota de cien euros es un euro.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_hard_to_justify_one_percent_clean:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_hard_to_justify_one_percent_clean:
  # Art. 123.uno.A) e): 100,00 x 0,01 = 1,00; 100,00 - 1,00 = 99,00.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $100.00
  definition result.input_vat_on_current_operations equals $0.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $1.00
  assertion result.settlement_result = $99.00
  assertion result.amount_to_be_paid = $99.00
```

### 6.2 Fracción de céntimo que redondea hacia arriba

`$1,234.56 × 0.01 = $12.3456`, que redondeado al céntimo alejándose de cero es `$12.35`. Resultado:
`$1,234.56 - $12.35 = $1,222.21`. Con un truncamiento en unidades (el error que el ADR 003 §3.e
prohíbe) saldría `$12.00`; el valor de este caso fija el producto único.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_hard_to_justify_fraction_of_cent:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_hard_to_justify_fraction_of_cent:
  # Art. 123.uno.A) e) y ADR 003 §3.d: 1.234,56 x 0,01 = 12,3456, que redondea a 12,35.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $1,234.56
  definition result.input_vat_on_current_operations equals $0.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $12.35
  assertion result.settlement_result = $1,222.21
  assertion result.amount_to_be_paid = $1,222.21
```

### 6.3 Medio céntimo exacto: el empate del redondeo

`$0.50 × 0.01 = $0.005`, exactamente medio céntimo. La convención del ADR 003 (§3, punto de partida
comprobado) es que cada operación de `money` redondea a céntimos **alejándose de cero**, así que el
valor es `$0.01` y el resultado `$0.50 - $0.01 = $0.49`. Es el único caso del fichero cuyo valor
depende de la dirección del empate; con redondeo al par sería `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_hard_to_justify_half_cent_tie:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_hard_to_justify_half_cent_tie:
  # Art. 123.uno.A) e) y ADR 003 §3: 0,50 x 0,01 = 0,005, que redondea a 0,01 alejándose de cero.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $0.50
  definition result.input_vat_on_current_operations equals $0.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $0.01
  assertion result.settlement_result = $0.49
  assertion result.amount_to_be_paid = $0.49
```

### 6.4 Por debajo del medio céntimo

`$0.49 × 0.01 = $0.0049`, que redondea a `$0.00`: la deducción es nula y el resultado es
`$0.49 - $0.00 = $0.49`. Emparejado con §6.3, fija la frontera del redondeo del producto a los dos
lados del medio céntimo.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_hard_to_justify_below_half_cent:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_hard_to_justify_below_half_cent:
  # Art. 123.uno.A) e): 0,49 x 0,01 = 0,0049, que redondea a 0,00.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $0.49
  definition result.input_vat_on_current_operations equals $0.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $0.00
  assertion result.settlement_result = $0.49
  assertion result.amount_to_be_paid = $0.49
```

### 6.5 Por encima del medio céntimo

`$0.99 × 0.01 = $0.0099`, que redondea a `$0.01`: el 1 por ciento de una cuota inferior al euro ya
vale un céntimo. Resultado `$0.99 - $0.01 = $0.98`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_hard_to_justify_above_half_cent:
  output result scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

scope Test_Oracle_Iva_Simplified_Settlement_hard_to_justify_above_half_cent:
  # Art. 123.uno.A) e): 0,99 x 0,01 = 0,0099, que redondea a 0,01.
  definition result.accrued_vat_and_retail_surcharge_from_modules equals $0.99
  definition result.input_vat_on_current_operations equals $0.00
  definition result.input_vat_on_common_acquisitions equals $0.00
  definition result.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition result.activity_is_carried_out_in_determined_premises equals true
  definition result.input_vat_on_agricultural_compensations_paid equals $0.00
  definition result.effective_use_share_of_common_acquisitions equals 1.0
  definition result.vat_on_intra_community_acquisitions equals $0.00
  definition result.vat_on_reverse_charge_operations equals $0.00
  definition result.vat_on_fixed_asset_disposals equals $0.00
  definition result.input_vat_on_fixed_assets equals $0.00
  definition result.minimum_amount_fixed_by_the_minister equals $0.00
  assertion result.deductible_input_vat = $0.01
  assertion result.settlement_result = $0.98
  assertion result.amount_to_be_paid = $0.98
```

## 7. `IvaSimplifiedInstalmentPayments` — art. 39 RIVA

El art. 39 RIVA: «se determinará por el sujeto pasivo al término de cada año natural, realizándose,
sin embargo, en las declaraciones-liquidaciones correspondientes a los tres primeros trimestres del
mismo el ingreso a cuenta de una parte de dicho resultado, calculado conforme al procedimiento que
establezca el Ministro de Hacienda». De ahí:

- `instalment_amount = annual_settlement_result × ministerial_instalment_share`, un solo producto
  `money * decimal` con un solo redondeo al céntimo. La fracción es el «procedimiento que establezca
  el Ministro» y entra como dato del llamador (ADR 015 §4): no está en `sources/`.
- `final_declaration_amount = annual_settlement_result - instalments_already_made × instalment_amount`:
  la declaración del último período ingresa el resultado anual una vez descontados los ingresos a
  cuenta ya efectuados. El número de ingresos a cuenta legal es como máximo tres («los tres primeros
  trimestres»), de modo que el recorrido del contador es `0` a `3`; un cuarto plazo no existe en el
  precepto y este fichero no inventa su efecto.

### 7.1 Tres ingresos a cuenta ya efectuados

`$10,000.00 × 0.20 = $2,000.00` por trimestre; `3 × $2,000.00 = $6,000.00`; la declaración final
ingresa `$10,000.00 - $6,000.00 = $4,000.00`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_instalments_three:
  output result scope Iva_simplified_settlement.IvaSimplifiedInstalmentPayments

scope Test_Oracle_Iva_Simplified_Settlement_instalments_three:
  # Art. 39, párrafo primero, RIVA: 10.000,00 x 0,20 = 2.000,00; 10.000,00 - 3 x 2.000,00 = 4.000,00.
  definition result.annual_settlement_result equals $10,000.00
  definition result.ministerial_instalment_share equals 0.20
  definition result.instalments_already_made equals 3
  assertion result.instalment_amount = $2,000.00
  assertion result.final_declaration_amount = $4,000.00
```

### 7.2 Ningún ingreso a cuenta hecho todavía

Con `instalments_already_made = 0` el importe del ingreso a cuenta sigue siendo `$2,000.00` (es el
del procedimiento ministerial) pero la declaración final ingresa el resultado íntegro:
`$10,000.00 - 0 × $2,000.00 = $10,000.00`. Es el extremo inferior del recorrido del contador.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_instalments_none:
  output result scope Iva_simplified_settlement.IvaSimplifiedInstalmentPayments

scope Test_Oracle_Iva_Simplified_Settlement_instalments_none:
  # Art. 39 RIVA: sin ingresos a cuenta previos la declaración final ingresa todo el resultado.
  definition result.annual_settlement_result equals $10,000.00
  definition result.ministerial_instalment_share equals 0.20
  definition result.instalments_already_made equals 0
  assertion result.instalment_amount = $2,000.00
  assertion result.final_declaration_amount = $10,000.00
```

### 7.3 Un ingreso a cuenta

`$10,000.00 - 1 × $2,000.00 = $8,000.00`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_instalments_one:
  output result scope Iva_simplified_settlement.IvaSimplifiedInstalmentPayments

scope Test_Oracle_Iva_Simplified_Settlement_instalments_one:
  # Art. 39 RIVA: 10.000,00 - 1 x 2.000,00 = 8.000,00.
  definition result.annual_settlement_result equals $10,000.00
  definition result.ministerial_instalment_share equals 0.20
  definition result.instalments_already_made equals 1
  assertion result.instalment_amount = $2,000.00
  assertion result.final_declaration_amount = $8,000.00
```

### 7.4 Dos ingresos a cuenta

`$10,000.00 - 2 × $2,000.00 = $6,000.00`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_instalments_two:
  output result scope Iva_simplified_settlement.IvaSimplifiedInstalmentPayments

scope Test_Oracle_Iva_Simplified_Settlement_instalments_two:
  # Art. 39 RIVA: 10.000,00 - 2 x 2.000,00 = 6.000,00.
  definition result.annual_settlement_result equals $10,000.00
  definition result.ministerial_instalment_share equals 0.20
  definition result.instalments_already_made equals 2
  assertion result.instalment_amount = $2,000.00
  assertion result.final_declaration_amount = $6,000.00
```

### 7.5 Una fracción del 25 por ciento

`$10,000.00 × 0.25 = $2,500.00`; `3 × $2,500.00 = $7,500.00`; la declaración final ingresa
`$2,500.00`. El caso separa la fracción del procedimiento ministerial del número de plazos.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_instalments_share_quarter:
  output result scope Iva_simplified_settlement.IvaSimplifiedInstalmentPayments

scope Test_Oracle_Iva_Simplified_Settlement_instalments_share_quarter:
  # Art. 39 RIVA: 10.000,00 x 0,25 = 2.500,00; 10.000,00 - 3 x 2.500,00 = 2.500,00.
  definition result.annual_settlement_result equals $10,000.00
  definition result.ministerial_instalment_share equals 0.25
  definition result.instalments_already_made equals 3
  assertion result.instalment_amount = $2,500.00
  assertion result.final_declaration_amount = $2,500.00
```

### 7.6 Resultado anual nulo

`$0.00 × 0.20 = $0.00` y `$0.00 - 3 × $0.00 = $0.00`: la frontera `$0` del umbral en la
periodificación.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_instalments_zero_result:
  output result scope Iva_simplified_settlement.IvaSimplifiedInstalmentPayments

scope Test_Oracle_Iva_Simplified_Settlement_instalments_zero_result:
  # Art. 39 RIVA: el 20 por ciento de 0,00 es 0,00 y la declaración final también.
  definition result.annual_settlement_result equals $0.00
  definition result.ministerial_instalment_share equals 0.20
  definition result.instalments_already_made equals 3
  assertion result.instalment_amount = $0.00
  assertion result.final_declaration_amount = $0.00
```

### 7.7 Un céntimo de resultado: el ingreso a cuenta redondea a cero

`$0.01 × 0.20 = $0.002`, que redondea a `$0.00`; la declaración final ingresa el céntimo íntegro
(`$0.01 - $0.00 = $0.01`). Es la frontera `$0.01` del umbral y, a la vez, el caso que impide que un
ingreso a cuenta de fracción de céntimo se coma el resultado.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_instalments_one_cent_result:
  output result scope Iva_simplified_settlement.IvaSimplifiedInstalmentPayments

scope Test_Oracle_Iva_Simplified_Settlement_instalments_one_cent_result:
  # Art. 39 RIVA y ADR 003 §3.d: 0,01 x 0,20 = 0,002, que redondea a 0,00.
  definition result.annual_settlement_result equals $0.01
  definition result.ministerial_instalment_share equals 0.20
  definition result.instalments_already_made equals 1
  assertion result.instalment_amount = $0.00
  assertion result.final_declaration_amount = $0.01
```

### 7.8 Tres céntimos al 25 por ciento: el ingreso a cuenta redondea hacia arriba

`$0.03 × 0.25 = $0.0075`, que redondea a `$0.01` alejándose de cero; la declaración final ingresa
`$0.03 - $0.01 = $0.02`. Con §7.7, fija el redondeo del ingreso a cuenta a los dos lados.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_instalments_three_cents_rounds_up:
  output result scope Iva_simplified_settlement.IvaSimplifiedInstalmentPayments

scope Test_Oracle_Iva_Simplified_Settlement_instalments_three_cents_rounds_up:
  # Art. 39 RIVA y ADR 003 §3.d: 0,03 x 0,25 = 0,0075, que redondea a 0,01.
  definition result.annual_settlement_result equals $0.03
  definition result.ministerial_instalment_share equals 0.25
  definition result.instalments_already_made equals 1
  assertion result.instalment_amount = $0.01
  assertion result.final_declaration_amount = $0.02
```

### 7.9 Resultado anual negativo sin ingresos a cuenta

El art. 39 RIVA no acota nada: «el ingreso a cuenta de una parte de dicho resultado» se calcula con el
signo que traiga el resultado, y el ADR 003 §4.1 sólo admite recortes a `$0` donde la ley los manda.
Con `-$1,000.00` y ningún ingreso a cuenta, la declaración final arroja `-$1,000.00` y el importe del
ingreso a cuenta es `-$1,000.00 × 0.20 = -$200.00`. Es el importe negativo literal de la clase
`negative_money` en este `scope`.

La magnitud no puede proceder de `IvaSimplifiedAnnualSettlement` —su salida ya lleva el suelo del
mínimo del RIVA 38.1, párrafo segundo, y por tanto no es negativa—, así que el caso fija el contrato
del multiplicador y de la resta con un resultado anual negativo que el llamador entrega por su cuenta
y razón (un ejercicio con mínimo a `$0.00` cuyo saldo de la cascada sea negativo no lo produce, pero
el `scope` de la periodificación es independiente y no puede inventar un suelo que el art. 39 no
contiene). Queda anotado en el cierre JSON.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_instalments_negative_result_none:
  output result scope Iva_simplified_settlement.IvaSimplifiedInstalmentPayments

scope Test_Oracle_Iva_Simplified_Settlement_instalments_negative_result_none:
  # Art. 39 RIVA: una parte de un resultado de -1.000,00 es -200,00; sin plazos previos, -1.000,00.
  definition result.annual_settlement_result equals -$1,000.00
  definition result.ministerial_instalment_share equals 0.20
  definition result.instalments_already_made equals 0
  assertion result.instalment_amount = -$200.00
  assertion result.final_declaration_amount = -$1,000.00
```

### 7.10 Resultado anual negativo con los tres ingresos a cuenta

`3 × (-$200.00) = -$600.00`; la declaración final arroja `-$1,000.00 - (-$600.00) = -$400.00`: los
ingresos a cuenta negativos ya «devueltos» se restan con su signo y el saldo final es menos negativo
que el resultado anual. Es la comprobación de que la resta de la declaración final no toma valor
absoluto ni acota el resultado en `$0`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Simplified_Settlement_instalments_negative_result_three:
  output result scope Iva_simplified_settlement.IvaSimplifiedInstalmentPayments

scope Test_Oracle_Iva_Simplified_Settlement_instalments_negative_result_three:
  # Art. 39 RIVA: -1.000,00 - 3 x (-200,00) = -400,00.
  definition result.annual_settlement_result equals -$1,000.00
  definition result.ministerial_instalment_share equals 0.20
  definition result.instalments_already_made equals 3
  assertion result.instalment_amount = -$200.00
  assertion result.final_declaration_amount = -$400.00
```

## 8. Qué queda fuera de estos tests y por qué

- **Las cuantías de la Orden ministerial** (índices, módulos y parámetros del art. 123.uno.A), párrafo
  primero, y del art. 42 RIVA): no están en `sources/`. El módulo recibe la cuota devengada ya
  calculada (`M`) y este fichero no la reconstruye (ADR 015 §4).
- **El porcentaje del ingreso a cuenta**: «el procedimiento que establezca el Ministro de Hacienda»
  (art. 39 RIVA) entra como fracción del llamador; los casos de la §7 usan `0.20` y `0.25` como
  ejemplos de contrato, no como tipos legales.
- **El plazo de 30 días del RIVA 38.4** y la reducción de módulos por incendios, inundaciones,
  hundimientos o grandes averías (RIVA 38.3 y 38.4): son decisiones administrativas que llegan al
  módulo ya incorporadas a `M`. El módulo no declara ninguna fecha, así que la clase `boundary_dates`
  no aplica a este ticket.
- **El art. 123.dos, tres y cuatro**: la estimación indirecta (materia de la LGT), la omisión o
  falseamiento de índices (sanción) y la habilitación reglamentaria no producen ninguna magnitud del
  régimen.
- **El art. 123.cinco**: las actividades del régimen son sector diferenciado; el llamador entrega las
  magnitudes ya separadas por sector, y este fichero no prueba ningún reparto de bases entre sectores.
- **El art. 123.uno.D)**: la liquidación de las importaciones se rige por las normas generales y llega
  al llamador dentro de `CUR` cuando proceda.
- **La regla b)**: «sólo serán deducibles en la declaración-liquidación correspondiente al último
  período impositivo del año». Es una regla de imputación temporal y el `scope` calcula la cuota
  anual, de modo que la regla b) es un hecho del llamador (el backlog lo dice en sus notas). Ningún
  escenario la reconstruye.
