> Using Iva_deduction_exercise

# Tests (Oracle) — W4-IVA-08 Ejercicio del derecho a la deducción: plazo de cuatro años, caducidad y compensación del exceso de cuotas

Escenarios independientes de los arts. 99 (apartados uno a cinco) y 100 LIVA, con los valores esperados
calculados a mano desde el texto fijado y desde la `catala-metadata` congelada por el Planner (huella
`349d5294689dabdb2764abba36b73ed91a8a8023f498999e5b1dc632fe24ca08`, la de
`docs/wave4_backlog/iva_nucleo.json`). No se ha leído el módulo del Coder ni su test (`AGENTS.md` §2 y
§5.2): si un caso falla, el hallazgo es del módulo o de la spec congelada y se escala con
`docs/ticket_reports/W4-IVA-08__oracle.json`, sin tocar el caso ni el módulo.

Todos los datos son sintéticos: no hay ningún importe, fecha ni sujeto tomado de un contribuyente real.
Las cuotas y los excesos son cifras redondas elegidas para que la frontera caiga en el céntimo, no
resultados de ninguna liquidación. Los tipos del 21, 10 y 4 por ciento (arts. 90 y 91) no intervienen en
este ticket: aquí solo hay cuotas soportadas, devengadas y excesos.

Texto fijado (el único admisible):

- `sources/liva_37_1992/2026/BOE-A-1992-28740.md` (BOE-A-1992-28740, `LIVA_37_1992` en
  `sources/MANIFEST.json`) — art. 98 en las líneas 4241-4258 (se cita su apartado cuatro), art. 99 en
  las líneas 4259-4300 y art. 100 en las líneas 4301-4308.

Decisiones ya cerradas que se respetan: ADR 014 §7 (el reparto del art. 99.uno es del ticket
`W4-IVA-14`; aquí solo el plazo, la caducidad, el momento de tener por soportadas las cuotas, la
rectificación por cambio de destino y la compensación del exceso), ADR 022 §5 (el plazo del art. 100 se
cita allí y se calcula aquí) y ADR 003 §2.1 y §2.2 (día final incluido y `Date.add_round_down` para los
plazos de meses y años).

Interfaz que se prueba: los cuatro *scopes* congelados, `IvaSupportedQuotaTiming` (salida
`quota_supported_date`), `IvaDestinationRectification` (salida `rectification_required`),
`IvaDeductionExerciseDeadline` (salidas `deduction_exercise_deadline`,
`deduction_period_rectification_available` y `deduction_right_has_lapsed`) e `IvaExcessCompensation`
(salidas `compensation_deadline`, `compensation_available`, `compensation_applies` y
`pending_excess_after_compensation`). Los `internal` de los dos últimos (`four_year_period_end`,
`insolvency_four_year_period_end`) no se fijan ni se aseveran: no son accesibles desde un test.

## 0. Texto fijado (cita literal de los pasajes que resuelven los casos)

### Artículo 98.cuatro, al que remite el art. 99.cuatro, párrafo tercero — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:4251-4253`

```text
Cuatro. El derecho a la deducción de las cuotas soportadas o satisfechas con ocasión de la adquisición o importación de los objetos de arte, antigüedades y objetos de colección a que se refiere el artículo 135, apartado dos, de esta Ley, nace en el momento en que se devengue el impuesto correspondiente a las entregas de dichos bienes.
```

### Artículo 99 — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:4259-4300`

```text
###### Artículo 99. Ejercicio del derecho a la deducción.

Uno. En las declaraciones-liquidaciones correspondientes a cada uno de los períodos de liquidación, los sujetos pasivos podrán deducir globalmente el montante total de las cuotas deducibles soportadas en dicho período del importe total de las cuotas del Impuesto sobre el Valor Añadido devengadas durante el mismo período de liquidación en el territorio de aplicación del Impuesto como consecuencia de las entregas de bienes, adquisiciones intracomunitarias de bienes o prestaciones de servicios por ellos realizadas.

Dos. Las deducciones deberán efectuarse en función del destino previsible de los bienes y servicios adquiridos, sin perjuicio de su rectificación posterior si aquél fuese alterado.

No obstante, en los supuestos de destrucción o pérdida de los bienes adquiridos o importados, por causa no imputable al sujeto pasivo debidamente justificada, no será exigible la referida rectificación.

Tres. El derecho a la deducción solo podrá ejercitarse en la declaración-liquidación relativa al periodo de liquidación en que su titular haya soportado las cuotas deducibles o en las de los sucesivos, siempre que no hubiera transcurrido el plazo de cuatro años, contados a partir del nacimiento del mencionado derecho.

Sin embargo, en caso de declaración de concurso, el derecho a la deducción de las cuotas soportadas con anterioridad a la misma, que estuvieran pendientes de deducir, deberá ejercitarse en la declaración-liquidación correspondiente al periodo de liquidación en el que se hubieran soportado.

Cuando no se hubieran incluido las cuotas soportadas deducibles a que se refiere el párrafo anterior en dichas declaraciones-liquidaciones, y siempre que no hubiera transcurrido el plazo de cuatro años, contados a partir del nacimiento del derecho a la deducción de tales cuotas, el concursado o, en los casos previstos por el artículo 86.3 de la Ley Concursal, la administración concursal, podrá deducirlas mediante la rectificación de la declaración-liquidación relativa al periodo en que fueron soportadas.

Cuando hubiese mediado requerimiento de la Administración o actuación inspectora, serán deducibles, en las liquidaciones que procedan, las cuotas soportadas que estuviesen debidamente contabilizadas en los libros registros establecidos reglamentariamente para este Impuesto, mientras que las cuotas no contabilizadas serán deducibles en la declaración-liquidación del periodo correspondiente a su contabilización o en las de los siguientes. En todo caso, unas y otras cuotas solo podrán deducirse cuando no haya transcurrido el plazo a que se refiere el primer párrafo.

En el supuesto de las ventas ocasionales a que se refiere el artículo 5, apartado uno, letra e), de esta Ley, el derecho a la deducción solo podrá ejercitarse en la declaración relativa al periodo en que se realice la entrega de los correspondientes medios de transporte nuevos.

Cuatro. Se entenderán soportadas las cuotas deducibles en el momento en que el empresario o profesional que las soportó reciba la correspondiente factura o demás documentos justificativos del derecho a la deducción.

Si el devengo del Impuesto se produjese en un momento posterior al de la recepción de la factura, dichas cuotas se entenderán soportadas cuando se devenguen.

En el caso al que se refiere el artículo 98, apartado cuatro de esta Ley, las cuotas deducibles se entenderán soportadas en el momento en que nazca el derecho a la deducción.

Cinco. Cuando la cuantía de las deducciones procedentes supere el importe de las cuotas devengadas en el mismo periodo de liquidación, el exceso podrá ser compensado en las declaraciones-liquidaciones posteriores, siempre que no hubiesen transcurrido cuatro años contados a partir de la presentación de la declaración-liquidación en que se origine dicho exceso.

No obstante, el sujeto pasivo podrá optar por la devolución del saldo existente a su favor cuando resulte procedente en virtud de lo dispuesto en el Capítulo II de este Título, sin que en tal caso pueda efectuar su compensación en declaraciones-liquidaciones posteriores, cualquiera que sea el periodo de tiempo transcurrido hasta que dicha devolución se haga efectiva.

En la declaración-liquidación, prevista reglamentariamente, referida a los hechos imponibles anteriores a la declaración de concurso se deberá aplicar la totalidad de los saldos acumulados a compensar de periodos de liquidación anteriores a dicha declaración.

<small>Se modifiican los apartados 3 y 5 por el art. 5.6 de la Ley 7/2012, de 29 de octubre. [Ref. BOE-A-2012-13416](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-13416).</small>

<small>Se modifica el apartado 4 por el art. 79.10 de la Ley 39/2010, de 22 de diciembre. [Ref. BOE-A-2010-19703](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-19703).</small>

<small>Se modifica el apartado 4 por el art. 5.8 de la Ley 4/2008, de 23 de diciembre. [Ref. BOE-A-2008-20802](https://www.boe.es/buscar/doc.php?id=BOE-A-2008-20802).</small>

<small>Se modifica el apartado 4 por el art. 4.15 de la Ley 53/2002, de 30 de diciembre.[Ref. BOE-A-2002-25412](https://www.boe.es/buscar/doc.php?id=BOE-A-2002-25412).</small>

<small>Se modifican los apartados 3 y 5 por el art. 6.6 de la Ley 55/1999, de 29 de diciembre. [Ref. BOE-A-1999-24786](https://www.boe.es/buscar/doc.php?id=BOE-A-1999-24786).</small>

<small>Se modifican los apartados 3 y 4 por el art. 15.2 de la Ley 42/1994, de 30 de diciembre. [Ref. BOE-A-1994-28968](https://www.boe.es/buscar/doc.php?id=BOE-A-1994-28968).</small>
```

Las seis notas de consolidación se copian sin el `>` inicial porque en un `.catala_en.md` un `>`
inicial es directiva de módulo y rompe el `typecheck` global.

### Artículo 100 — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:4301-4308`

```text
###### Artículo 100. Caducidad del derecho a la deducción.

El derecho a la deducción caduca cuando el titular no lo hubiera ejercitado en los plazos y cuantías señalados en el artículo 99 de esta Ley.

No obstante, en los casos en que la procedencia del derecho a deducir o la cuantía de la deducción esté pendiente de la resolución de una controversia en vía administrativa o jurisdiccional, el derecho a la deducción caducará cuando hubiesen transcurrido cuatro años desde la fecha en que la resolución o sentencia sean firmes.

<small>Se modifica el párrafo 2 por el art. 6.6 de la Ley 55/1999, de 29 de diciembre. [Ref. BOE-A-1999-24786](https://www.boe.es/buscar/doc.php?id=BOE-A-1999-24786).</small>
```

## 1. Cómo se deducen los valores esperados

1. **Cuándo se entienden soportadas las cuotas (art. 99.cuatro).** El párrafo primero fija la regla: en
   el momento en que se **recibe la factura**. El párrafo segundo la desplaza solo cuando «el devengo del
   Impuesto se produjese en un momento **posterior** al de la recepción de la factura»: entonces la cuota
   se entiende soportada «cuando se devenguen». Un devengo **anterior** a la factura, o del **mismo día**,
   no es posterior y deja la fecha de la factura; en el caso del mismo día las dos lecturas coinciden, así
   que ese caso no discrimina y se incluye como frontera de la desigualdad «posterior». El párrafo
   tercero es la regla especial y última del apartado: si concurre el supuesto del art. 98.cuatro, la
   cuota se entiende soportada «en el momento en que nazca el derecho a la deducción», con independencia
   de la factura y del devengo; por eso los casos de esa rama fijan las tres fechas distintas.
2. **Rectificación por cambio de destino (art. 99.dos).** La deducción se practica por el destino
   previsible «sin perjuicio de su rectificación posterior si aquél fuese alterado»: sin alteración no hay
   nada que rectificar, y con alteración hay que rectificar. El párrafo segundo es una excepción a la
   rectificación —«en los supuestos de destrucción o pérdida de los bienes adquiridos o importados, por
   causa no imputable al sujeto pasivo debidamente justificada, no será exigible la referida
   rectificación»—, que solo puede operar cuando hay algo que rectificar. Los cuatro casos cubren las
   cuatro combinaciones de las dos entradas.
3. **Plazo de cuatro años del derecho a deducir (art. 99.tres, párrafo primero).** El plazo se cuenta
   «a partir del nacimiento del mencionado derecho» y el precepto solo permite ejercitar «siempre que no
   hubiera transcurrido»: el día del vencimiento todavía está dentro y el plazo se agota cuando la fecha
   de ejercicio es **posterior** al vencimiento (ADR 003 §2.1, día final incluido). El vencimiento se
   calcula con `Date.add_round_down` a cuatro años, que recorta al último día del mes cuando el día no
   existe (ADR 003 §2.2 y art. 5.1 CC). Cada base probada lleva sus tres puntos: víspera del vencimiento,
   día del vencimiento y día siguiente.
4. **Concurso (art. 99.tres, párrafos segundo y tercero).** En concurso la deducción de las cuotas
   soportadas con anterioridad «deberá ejercitarse en la declaración-liquidación correspondiente al
   periodo de liquidación en el que se hubieran soportado» y, si no se incluyeron, «podrá deducirlas
   mediante la **rectificación** de la declaración-liquidación relativa al periodo en que fueron
   soportadas», con la única condición de que «no hubiera transcurrido el plazo de cuatro años, contados
   a partir del nacimiento del derecho a la deducción de tales cuotas». Es decir: el plazo es el mismo
   del párrafo primero (lo confirma la nota del ticket, «siempre dentro del mismo plazo») y lo que cambia
   es la vía, de modo que `deduction_period_rectification_available` es verdadero solo en concurso y solo
   mientras el plazo no se haya agotado. Fuera del concurso esa rectificación de un periodo pasado no
   está en el texto y vale falso. Los casos de concurso fijan `insolvency_period_end_date` en la misma
   fecha en que las cuotas se entienden soportadas (una cuota soportada el último día de su periodo de
   liquidación), de manera que el vencimiento que se asevera es el mismo tanto si se cuenta desde el
   nacimiento del derecho como desde el fin de ese periodo; el caso con las dos fechas distintas asevera
   solo lo que no depende de esa elección.
5. **Controversia pendiente (art. 100, párrafo segundo).** Cuando la procedencia o la cuantía estén
   pendientes de una controversia, «el derecho a la deducción caducará cuando hubiesen transcurrido
   cuatro años desde la fecha en que la resolución o sentencia sean firmes»: la entrada opcional
   `dispute_final_resolution_date` es esa fecha y el vencimiento se cuenta desde ella con
   `Date.add_round_down`. En los casos elegidos la fecha firme es posterior al nacimiento del derecho, así
   que el vencimiento coincide tanto si se lee el párrafo segundo como sustitución del plazo como si se
   lee como prórroga del ya iniciado. Con la entrada `Absent` no hay controversia y el vencimiento es el
   del art. 99.tres.
6. **Compensación del exceso (art. 99.cinco, párrafo primero).** El exceso «podrá ser compensado en las
   declaraciones-liquidaciones posteriores, siempre que no hubiesen transcurrido cuatro años contados a
   partir de la presentación de la declaración-liquidación en que se origine dicho exceso». El plazo se
   ancla en la **presentación** de la declaración de origen (no en el devengo ni en el fin del periodo) y,
   por la misma regla del día final incluido, la compensación está disponible el día del vencimiento y ya
   no lo está el día siguiente. Cada base probada lleva sus tres puntos.
7. **Opción por la devolución (art. 99.cinco, párrafo segundo).** Quien opta por la devolución ha de
   hacerlo «sin que en tal caso pueda efectuar su compensación en declaraciones-liquidaciones
   posteriores, cualquiera que sea el periodo de tiempo transcurrido hasta que dicha devolución se haga
   efectiva»: las dos ramas son excluyentes, y la opción no consume el exceso por la vía de la
   compensación. El importe pendiente sigue siendo el exceso entero porque no se ha compensado nada: la
   devolución no es una compensación del art. 99.cinco.
8. **El exceso pendiente no puede quedar negativo.** Lo que el precepto permite compensar es «el exceso»
   y nada más; un importe compensado superior al exceso deja pendiente `$0.00`, no un saldo a ingresar
   nacido de una compensación. Por eso la frontera del umbral es `compensated_amount` en el exceso menos
   un céntimo, el exceso y el exceso más un céntimo.
9. **Un exceso negativo no es un supuesto del precepto.** El párrafo primero habla de «cuando la cuantía
   de las deducciones procedentes **supere** el importe de las cuotas devengadas», es decir, de un saldo a
   favor del sujeto pasivo; un exceso negativo es un saldo a ingresar, no hay nada que compensar y el
   precepto no lo contempla. El oráculo no inventa una regla para ese dato: solo asevera que el importe
   pendiente es el exceso que entró, con su signo, porque las convenciones del backlog conservan el signo
   del exceso de cuotas y no lo acotan en `$0` (ADR 003 §4.1). No se asevera `compensation_available` ni
   `compensation_applies` con exceso nulo o negativo, porque el texto no dice si «podrá ser compensado»
   exige que haya algo que compensar.

Cuando un caso no asevera todas las salidas del *scope* es porque alguna de ellas admitiría dos lecturas
igualmente literales y el oráculo no convierte una duda en una aserción; cada omisión está comentada en
el caso.

## 2. Scope `IvaSupportedQuotaTiming` — art. 99.cuatro

### 2.1 Factura recibida con el devengo ya producido: manda la factura

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c4_Invoice_Received_After_Accrual:
  output result scope Iva_deduction_exercise.IvaSupportedQuotaTiming

scope Test_Oracle_IVA_W4IVA08_99c4_Invoice_Received_After_Accrual:
  # 99.cuatro, párrafo primero: la cuota se entiende soportada al recibir la factura. El devengo
  # (15 de febrero) es anterior a la recepción (29 de febrero, año bisiesto), no posterior, así que el
  # párrafo segundo no desplaza la fecha.
  definition result.invoice_receipt_date equals |2024-02-29|
  definition result.operation_accrual_date equals |2024-02-15|
  definition result.accrual_rule_under_article_98_four equals false
  definition result.deduction_right_accrual_date equals |2024-02-15|
  assertion result.quota_supported_date = |2024-02-29|
```

### 2.2 Factura y devengo el mismo día: frontera de «posterior»

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c4_Invoice_And_Accrual_Same_Day:
  output result scope Iva_deduction_exercise.IvaSupportedQuotaTiming

scope Test_Oracle_IVA_W4IVA08_99c4_Invoice_And_Accrual_Same_Day:
  # 99.cuatro, párrafos primero y segundo: el devengo no es «posterior» a la recepción de la factura
  # cuando cae el mismo día (fin de mes de junio), de modo que la cuota se entiende soportada ese día.
  definition result.invoice_receipt_date equals |2026-06-30|
  definition result.operation_accrual_date equals |2026-06-30|
  definition result.accrual_rule_under_article_98_four equals false
  definition result.deduction_right_accrual_date equals |2026-06-30|
  assertion result.quota_supported_date = |2026-06-30|
```

### 2.3 Devengo el día siguiente a la factura: manda el devengo

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c4_Accrual_Day_After_Invoice:
  output result scope Iva_deduction_exercise.IvaSupportedQuotaTiming

scope Test_Oracle_IVA_W4IVA08_99c4_Accrual_Day_After_Invoice:
  # 99.cuatro, párrafo segundo, primer día en que el devengo es posterior a la recepción de la factura
  # (30 de junio → 1 de julio): las cuotas se entienden soportadas cuando se devengan.
  definition result.invoice_receipt_date equals |2026-06-30|
  definition result.operation_accrual_date equals |2026-07-01|
  definition result.accrual_rule_under_article_98_four equals false
  definition result.deduction_right_accrual_date equals |2026-07-01|
  assertion result.quota_supported_date = |2026-07-01|
```

### 2.4 Factura a mitad de trimestre y devengo al fin del trimestre

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c4_Accrual_At_Quarter_End:
  output result scope Iva_deduction_exercise.IvaSupportedQuotaTiming

scope Test_Oracle_IVA_W4IVA08_99c4_Accrual_At_Quarter_End:
  # 99.cuatro, párrafo segundo: factura del 15 de enero y devengo del 31 de marzo; la fecha que el
  # precepto manda leer es la del devengo, aunque la factura sea muy anterior.
  definition result.invoice_receipt_date equals |2026-01-15|
  definition result.operation_accrual_date equals |2026-03-31|
  definition result.accrual_rule_under_article_98_four equals false
  definition result.deduction_right_accrual_date equals |2026-03-31|
  assertion result.quota_supported_date = |2026-03-31|
```

### 2.5 Factura en un mes de 31 días

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c4_Invoice_At_End_Of_31_Day_Month:
  output result scope Iva_deduction_exercise.IvaSupportedQuotaTiming

scope Test_Oracle_IVA_W4IVA08_99c4_Invoice_At_End_Of_31_Day_Month:
  # 99.cuatro, párrafo primero, con la recepción el último día de un mes de 31 días y el devengo el
  # último de un mes de 28: la fecha soportada es la de la factura y no se recorta ni se desplaza.
  definition result.invoice_receipt_date equals |2026-03-31|
  definition result.operation_accrual_date equals |2026-02-28|
  definition result.accrual_rule_under_article_98_four equals false
  definition result.deduction_right_accrual_date equals |2026-02-28|
  assertion result.quota_supported_date = |2026-03-31|
```

### 2.6 Art. 98.cuatro: manda el nacimiento del derecho a deducir (posterior a todo)

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c4_Article_98_4_Right_Accrual_Later:
  output result scope Iva_deduction_exercise.IvaSupportedQuotaTiming

scope Test_Oracle_IVA_W4IVA08_99c4_Article_98_4_Right_Accrual_Later:
  # 99.cuatro, párrafo tercero, con el supuesto del 98.cuatro (objetos de arte, antigüedades y objetos
  # de colección del 135.dos): las cuotas se entienden soportadas cuando nace el derecho a la deducción,
  # que aquí es posterior tanto a la factura (28 de febrero) como al devengo de la adquisición
  # (31 de enero). Las tres fechas son distintas para que la salida identifique la que el texto manda.
  definition result.invoice_receipt_date equals |2026-02-28|
  definition result.operation_accrual_date equals |2026-01-31|
  definition result.accrual_rule_under_article_98_four equals true
  definition result.deduction_right_accrual_date equals |2026-08-31|
  assertion result.quota_supported_date = |2026-08-31|
```

### 2.7 Art. 98.cuatro: manda el nacimiento del derecho a deducir (anterior a todo)

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c4_Article_98_4_Right_Accrual_Earlier:
  output result scope Iva_deduction_exercise.IvaSupportedQuotaTiming

scope Test_Oracle_IVA_W4IVA08_99c4_Article_98_4_Right_Accrual_Earlier:
  # 99.cuatro, párrafo tercero: la regla especial no depende del orden de las fechas. Con el derecho
  # nacido el 30 de abril, la factura del 31 de mayo y el devengo del 10 de mayo, la cuota se entiende
  # soportada el 30 de abril y ni el párrafo primero ni el segundo la desplazan.
  definition result.invoice_receipt_date equals |2026-05-31|
  definition result.operation_accrual_date equals |2026-05-10|
  definition result.accrual_rule_under_article_98_four equals true
  definition result.deduction_right_accrual_date equals |2026-04-30|
  assertion result.quota_supported_date = |2026-04-30|
```

### 2.8 Art. 98.cuatro con factura en 29 de febrero

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c4_Article_98_4_Leap_Day_Invoice:
  output result scope Iva_deduction_exercise.IvaSupportedQuotaTiming

scope Test_Oracle_IVA_W4IVA08_99c4_Article_98_4_Leap_Day_Invoice:
  # 99.cuatro, párrafo tercero, con la factura el 29 de febrero de un año bisiesto y el nacimiento del
  # derecho al fin del trimestre siguiente: la rama del 98.cuatro manda sobre cualquier otra fecha.
  definition result.invoice_receipt_date equals |2024-02-29|
  definition result.operation_accrual_date equals |2024-03-01|
  definition result.accrual_rule_under_article_98_four equals true
  definition result.deduction_right_accrual_date equals |2024-06-30|
  assertion result.quota_supported_date = |2024-06-30|
```

## 3. Scope `IvaDestinationRectification` — art. 99.dos

### 3.1 Destino alterado sin destrucción ni pérdida: hay que rectificar

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c2_Destination_Changed_No_Destruction:
  output result scope Iva_deduction_exercise.IvaDestinationRectification

scope Test_Oracle_IVA_W4IVA08_99c2_Destination_Changed_No_Destruction:
  # 99.dos, párrafo primero: la deducción se practicó por el destino previsible y el destino se alteró,
  # así que procede la rectificación posterior. No concurre la excepción del párrafo segundo.
  definition result.intended_destination_changed equals true
  definition result.destruction_or_loss_not_attributable_to_taxpayer equals false
  assertion result.rectification_required = true
```

### 3.2 Destino alterado con destrucción no imputable: la excepción del párrafo segundo

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c2_Destination_Changed_With_Non_Attributable_Destruction:
  output result scope Iva_deduction_exercise.IvaDestinationRectification

scope Test_Oracle_IVA_W4IVA08_99c2_Destination_Changed_With_Non_Attributable_Destruction:
  # 99.dos, párrafo segundo: «en los supuestos de destrucción o pérdida de los bienes adquiridos o
  # importados, por causa no imputable al sujeto pasivo debidamente justificada, no será exigible la
  # referida rectificación». El destino cambió, pero la rectificación no se exige.
  definition result.intended_destination_changed equals true
  definition result.destruction_or_loss_not_attributable_to_taxpayer equals true
  assertion result.rectification_required = false
```

### 3.3 Destino no alterado y sin destrucción: no hay nada que rectificar

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c2_Destination_Unchanged_No_Destruction:
  output result scope Iva_deduction_exercise.IvaDestinationRectification

scope Test_Oracle_IVA_W4IVA08_99c2_Destination_Unchanged_No_Destruction:
  # 99.dos, párrafo primero: la rectificación solo procede «si aquél fuese alterado». Sin alteración del
  # destino previsible no hay rectificación que hacer.
  definition result.intended_destination_changed equals false
  definition result.destruction_or_loss_not_attributable_to_taxpayer equals false
  assertion result.rectification_required = false
```

### 3.4 Destino no alterado con destrucción no imputable

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c2_Destination_Unchanged_With_Destruction:
  output result scope Iva_deduction_exercise.IvaDestinationRectification

scope Test_Oracle_IVA_W4IVA08_99c2_Destination_Unchanged_With_Destruction:
  # 99.dos, párrafos primero y segundo, cuarta combinación: la excepción no puede exigir nada cuando el
  # destino no se alteró; el resultado es el mismo que en el caso 3.3.
  definition result.intended_destination_changed equals false
  definition result.destruction_or_loss_not_attributable_to_taxpayer equals true
  assertion result.rectification_required = false
```

## 4. Scope `IvaDeductionExerciseDeadline` — art. 99.tres y art. 100

### 4.1 Plazo de cuatro años desde el nacimiento del derecho (art. 99.tres, párrafo primero)

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c3_General_Day_Before_Deadline:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_99c3_General_Day_Before_Deadline:
  # Derecho nacido el 30 de junio de 2026: cuatro años después, 30 de junio de 2030 (sin recorte, el día
  # existe). Sin concurso ni controversia (la fecha de resolución firme entra como Absent), el ejercicio
  # el 29 de junio de 2030 está dentro del plazo y no hay rectificación posible de un periodo pasado.
  definition result.deduction_right_accrual_date equals |2026-06-30|
  definition result.deduction_exercise_date equals |2030-06-29|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2026-06-30|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2030-06-30|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c3_General_Exact_Deadline_Day:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_99c3_General_Exact_Deadline_Day:
  # 99.tres, párrafo primero: «siempre que no hubiera transcurrido el plazo de cuatro años». El día del
  # vencimiento (30 de junio de 2030) el plazo todavía no ha transcurrido (ADR 003 §2.1, día final
  # incluido): el derecho se puede ejercitar y no ha caducado.
  definition result.deduction_right_accrual_date equals |2026-06-30|
  definition result.deduction_exercise_date equals |2030-06-30|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2026-06-30|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2030-06-30|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c3_General_Day_After_Deadline:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_99c3_General_Day_After_Deadline:
  # 99.tres, párrafo primero, con el art. 100, párrafo primero: el día siguiente al vencimiento el plazo
  # ha transcurrido y el derecho a la deducción ha caducado.
  definition result.deduction_right_accrual_date equals |2026-06-30|
  definition result.deduction_exercise_date equals |2030-07-01|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2026-06-30|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2030-06-30|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = true
```

### 4.2 Vencimiento en fin de mes (28 de febrero)

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c3_February_28_Day_Before:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_99c3_February_28_Day_Before:
  # Derecho nacido el 28 de febrero de 2022: `Date.add_round_down` a cuatro años da el 28 de febrero de
  # 2026 (el día 28 existe en todos los febreros, así que el recorte del ADR 003 §2.2 no llega a operar y
  # la fecha es la misma que la del cómputo «de fecha a fecha»). Víspera del vencimiento: no ha caducado.
  definition result.deduction_right_accrual_date equals |2022-02-28|
  definition result.deduction_exercise_date equals |2026-02-27|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2022-02-28|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2026-02-28|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c3_February_28_Exact_Deadline_Day:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_99c3_February_28_Exact_Deadline_Day:
  # Vencimiento del 28 de febrero de 2026: el último día del plazo sigue abierto (99.tres, párrafo
  # primero, «siempre que no hubiera transcurrido»).
  definition result.deduction_right_accrual_date equals |2022-02-28|
  definition result.deduction_exercise_date equals |2026-02-28|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2022-02-28|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2026-02-28|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c3_March_1_After_February_Deadline:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_99c3_March_1_After_February_Deadline:
  # Día siguiente al vencimiento del 28 de febrero de 2026: el plazo ha transcurrido y la caducidad del
  # art. 100, párrafo primero, es la consecuencia.
  definition result.deduction_right_accrual_date equals |2022-02-28|
  definition result.deduction_exercise_date equals |2026-03-01|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2022-02-28|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2026-02-28|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = true
```

### 4.3 Derecho nacido en 29 de febrero de un año bisiesto

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c3_Leap_Day_Day_Before:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_99c3_Leap_Day_Day_Before:
  # Derecho nacido el 29 de febrero de 2024: cuatro años después el 29 de febrero existe (2028 también es
  # bisiesto), de modo que el vencimiento es el 29 de febrero de 2028. Víspera: no ha caducado.
  definition result.deduction_right_accrual_date equals |2024-02-29|
  definition result.deduction_exercise_date equals |2028-02-28|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2024-02-29|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2028-02-29|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c3_Leap_Day_Exact_Deadline_Day:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_99c3_Leap_Day_Exact_Deadline_Day:
  # El 29 de febrero de 2028 es el último día del plazo del 99.tres, párrafo primero: sigue abierto.
  definition result.deduction_right_accrual_date equals |2024-02-29|
  definition result.deduction_exercise_date equals |2028-02-29|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2024-02-29|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2028-02-29|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c3_Leap_Day_Day_After:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_99c3_Leap_Day_Day_After:
  # 1 de marzo de 2028, día siguiente al vencimiento del 29 de febrero: plazo transcurrido y derecho
  # caducado (arts. 99.tres y 100, párrafo primero).
  definition result.deduction_right_accrual_date equals |2024-02-29|
  definition result.deduction_exercise_date equals |2028-03-01|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2024-02-29|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2028-02-29|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = true
```

### 4.4 Día inexistente en el mes de vencimiento: recorte al último día del mes

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c3_Non_Existent_Day_Recut_To_Month_End:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_99c3_Non_Existent_Day_Recut_To_Month_End:
  # ADR 003 §2.2 con el art. 5.1 CC: cuando en el mes del vencimiento no hay día equivalente al inicial
  # del cómputo, el plazo expira el último día del mes. Aquí el derecho nace el 29 de febrero de 2096 y
  # cuatro años después toca 2100, que no es bisiesto (es divisible por 100 y no por 400): el vencimiento
  # que devuelve el cómputo recortado es el 28 de febrero de 2100. Es el único siglo en que un plazo de
  # cuatro años desde un 29 de febrero cae en un febrero sin día 29, de modo que es el único caso en que
  # el recorte del ADR 003 §2.2 puede observarse en este precepto.
  definition result.deduction_right_accrual_date equals |2096-02-29|
  definition result.deduction_exercise_date equals |2100-02-28|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2096-02-29|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2100-02-28|
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c3_Non_Existent_Day_Day_After:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_99c3_Non_Existent_Day_Day_After:
  # Mismo cómputo recortado al 28 de febrero de 2100: el 1 de marzo de 2100 el plazo ha transcurrido.
  definition result.deduction_right_accrual_date equals |2096-02-29|
  definition result.deduction_exercise_date equals |2100-03-01|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2096-02-29|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2100-02-28|
  assertion result.deduction_right_has_lapsed = true
```

### 4.5 Concurso: mismo plazo, vía de la rectificación (art. 99.tres, párrafos segundo y tercero)

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c3_Insolvency_Within_Period:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_99c3_Insolvency_Within_Period:
  # 99.tres, párrafos segundo y tercero: declarado el concurso, las cuotas soportadas antes y pendientes
  # de deducir se deducen en la declaración del periodo en que se soportaron y, si no se hizo, por
  # rectificación de esa declaración, con la condición de que no hayan pasado cuatro años desde el
  # nacimiento del derecho. La cuota se entiende soportada el 30 de junio de 2026, que es también el fin
  # de su periodo de liquidación, así que el vencimiento no depende de cuál de las dos fechas se tome.
  definition result.deduction_right_accrual_date equals |2026-06-30|
  definition result.deduction_exercise_date equals |2026-07-15|
  definition result.insolvency_declared equals true
  definition result.insolvency_period_end_date equals |2026-06-30|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2030-06-30|
  assertion result.deduction_period_rectification_available = true
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c3_Insolvency_Exact_Deadline_Day:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_99c3_Insolvency_Exact_Deadline_Day:
  # 99.tres, párrafo tercero: la rectificación de la declaración del periodo en que se soportaron las
  # cuotas cabe «siempre que no hubiera transcurrido el plazo de cuatro años». El día del vencimiento
  # (30 de junio de 2030) la vía sigue abierta.
  definition result.deduction_right_accrual_date equals |2026-06-30|
  definition result.deduction_exercise_date equals |2030-06-30|
  definition result.insolvency_declared equals true
  definition result.insolvency_period_end_date equals |2026-06-30|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2030-06-30|
  assertion result.deduction_period_rectification_available = true
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c3_Insolvency_Day_After_Deadline:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_99c3_Insolvency_Day_After_Deadline:
  # 99.tres, párrafo tercero, con el art. 100: transcurridos los cuatro años, ni el concurso abre la
  # rectificación ni el derecho se puede ya ejercitar.
  definition result.deduction_right_accrual_date equals |2026-06-30|
  definition result.deduction_exercise_date equals |2030-07-01|
  definition result.insolvency_declared equals true
  definition result.insolvency_period_end_date equals |2026-06-30|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2030-06-30|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c3_No_Insolvency_Same_Dates:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_99c3_No_Insolvency_Same_Dates:
  # Contraste del caso 4.5 con las mismas fechas y sin concurso: el art. 99.tres, párrafos primero y
  # cuarto, permite deducir en el periodo en que se soportaron o en los sucesivos dentro del plazo, pero
  # no rectificar una declaración ya presentada; la vía de la rectificación que abre el párrafo tercero
  # solo existe «en caso de declaración de concurso».
  definition result.deduction_right_accrual_date equals |2026-06-30|
  definition result.deduction_exercise_date equals |2026-07-15|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2026-06-30|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_exercise_deadline = |2030-06-30|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c3_Insolvency_Period_End_Distinct:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_99c3_Insolvency_Period_End_Distinct:
  # Concurso con el fin del periodo de liquidación en que se soportaron las cuotas (30 de junio de 2026)
  # distinto de la fecha en que se entienden soportadas (15 de mayo de 2026). El caso asevera solo lo que
  # el texto resuelve sin ambigüedad: la rectificación está disponible y, ejercitada el 20 de julio de
  # 2026, el derecho no ha caducado bajo ninguna de las dos lecturas del vencimiento (15 de mayo de 2030
  # o 30 de junio de 2030). No se asevera la fecha del vencimiento porque con estas dos fechas distintas
  # el precepto no dice desde cuál se cuenta (duda anotada en §7.1).
  definition result.deduction_right_accrual_date equals |2026-05-15|
  definition result.deduction_exercise_date equals |2026-07-20|
  definition result.insolvency_declared equals true
  definition result.insolvency_period_end_date equals |2026-06-30|
  definition result.dispute_final_resolution_date equals Absent
  assertion result.deduction_period_rectification_available = true
  assertion result.deduction_right_has_lapsed = false
```

### 4.6 Controversia pendiente: cuatro años desde la firmeza (art. 100, párrafo segundo)

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_100_Dispute_Day_Before_Firm_Resolution_Deadline:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_100_Dispute_Day_Before_Firm_Resolution_Deadline:
  # Art. 100, párrafo segundo: la procedencia del derecho estuvo pendiente de una controversia que quedó
  # firme el 31 de marzo de 2022. El plazo del art. 99.tres ya había vencido (30 de abril de 2022), pero
  # la caducidad se cuenta desde la firmeza: vencimiento el 31 de marzo de 2026. Ejercitado el 30 de
  # marzo de 2026, el derecho vive.
  definition result.deduction_right_accrual_date equals |2018-04-30|
  definition result.deduction_exercise_date equals |2026-03-30|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2018-06-30|
  definition result.dispute_final_resolution_date equals Present content |2022-03-31|
  assertion result.deduction_exercise_deadline = |2026-03-31|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_100_Dispute_Exact_Firm_Resolution_Deadline:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_100_Dispute_Exact_Firm_Resolution_Deadline:
  # Art. 100, párrafo segundo: «caducará cuando hubiesen transcurrido cuatro años desde la fecha en que
  # la resolución o sentencia sean firmes». El 31 de marzo de 2026 esos cuatro años aún no han
  # transcurrido (día final incluido, ADR 003 §2.1).
  definition result.deduction_right_accrual_date equals |2018-04-30|
  definition result.deduction_exercise_date equals |2026-03-31|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2018-06-30|
  definition result.dispute_final_resolution_date equals Present content |2022-03-31|
  assertion result.deduction_exercise_deadline = |2026-03-31|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_100_Dispute_Day_After_Firm_Resolution_Deadline:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_100_Dispute_Day_After_Firm_Resolution_Deadline:
  # Art. 100, párrafo segundo: el 1 de abril de 2026 han transcurrido los cuatro años desde la firmeza y
  # el derecho ha caducado, aunque el concreto periodo de liquidación ya estuviera cerrado.
  definition result.deduction_right_accrual_date equals |2018-04-30|
  definition result.deduction_exercise_date equals |2026-04-01|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2018-06-30|
  definition result.dispute_final_resolution_date equals Present content |2022-03-31|
  assertion result.deduction_exercise_deadline = |2026-03-31|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_100_Dispute_Firm_Resolution_Leap_Day:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_100_Dispute_Firm_Resolution_Leap_Day:
  # Art. 100, párrafo segundo, con la firmeza el 29 de febrero de 2024: el vencimiento es el 29 de
  # febrero de 2028, que existe. En este caso la firmeza (2024) es posterior al nacimiento del derecho
  # (2020), así que el vencimiento es el mismo si el párrafo segundo se lee como plazo nuevo o como
  # prórroga del del art. 99.tres.
  definition result.deduction_right_accrual_date equals |2020-01-31|
  definition result.deduction_exercise_date equals |2028-02-29|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2020-01-31|
  definition result.dispute_final_resolution_date equals Present content |2024-02-29|
  assertion result.deduction_exercise_deadline = |2028-02-29|
  assertion result.deduction_period_rectification_available = false
  assertion result.deduction_right_has_lapsed = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_100_Dispute_Firm_Resolution_Leap_Day_After:
  output result scope Iva_deduction_exercise.IvaDeductionExerciseDeadline

scope Test_Oracle_IVA_W4IVA08_100_Dispute_Firm_Resolution_Leap_Day_After:
  # Mismo caso con la fecha de ejercicio el 1 de marzo de 2028: transcurridos los cuatro años desde la
  # firmeza, el derecho ha caducado (art. 100, párrafo segundo).
  definition result.deduction_right_accrual_date equals |2020-01-31|
  definition result.deduction_exercise_date equals |2028-03-01|
  definition result.insolvency_declared equals false
  definition result.insolvency_period_end_date equals |2020-01-31|
  definition result.dispute_final_resolution_date equals Present content |2024-02-29|
  assertion result.deduction_exercise_deadline = |2028-02-29|
  assertion result.deduction_right_has_lapsed = true
```

## 5. Scope `IvaExcessCompensation` — art. 99.cinco

### 5.1 Plazo de cuatro años desde la presentación de la declaración en que se origina el exceso

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c5_Deadline_Day_Before:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Oracle_IVA_W4IVA08_99c5_Deadline_Day_Before:
  # 99.cinco, párrafo primero: el plazo se cuenta «a partir de la presentación de la
  # declaración-liquidación en que se origine dicho exceso» (20 de abril de 2026), así que vence el
  # 20 de abril de 2030. Exceso sintético de $1,000.00 compensado en $400.00, sin opción por la
  # devolución: compensación disponible, aplicada, y pendiente $600.00.
  definition result.excess_amount equals $1,000.00
  definition result.origin_period_filing_date equals |2026-04-20|
  definition result.compensation_claim_date equals |2030-04-19|
  definition result.compensated_amount equals $400.00
  definition result.taxpayer_opts_for_refund equals false
  assertion result.compensation_deadline = |2030-04-20|
  assertion result.compensation_available = true
  assertion result.compensation_applies = true
  assertion result.pending_excess_after_compensation = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c5_Deadline_Exact_Day:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Oracle_IVA_W4IVA08_99c5_Deadline_Exact_Day:
  # 99.cinco, párrafo primero: «siempre que no hubiesen transcurrido cuatro años». El día del
  # vencimiento (20 de abril de 2030) el plazo no ha transcurrido todavía y la compensación sigue
  # disponible.
  definition result.excess_amount equals $1,000.00
  definition result.origin_period_filing_date equals |2026-04-20|
  definition result.compensation_claim_date equals |2030-04-20|
  definition result.compensated_amount equals $400.00
  definition result.taxpayer_opts_for_refund equals false
  assertion result.compensation_deadline = |2030-04-20|
  assertion result.compensation_available = true
  assertion result.compensation_applies = true
  assertion result.pending_excess_after_compensation = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c5_Deadline_Day_After:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Oracle_IVA_W4IVA08_99c5_Deadline_Day_After:
  # Día siguiente al vencimiento: transcurridos los cuatro años del 99.cinco, el exceso ya no se puede
  # compensar en ninguna declaración posterior y el importe pendiente sigue siendo el exceso entero,
  # porque no se ha compensado nada.
  definition result.excess_amount equals $1,000.00
  definition result.origin_period_filing_date equals |2026-04-20|
  definition result.compensation_claim_date equals |2030-04-21|
  definition result.compensated_amount equals $400.00
  definition result.taxpayer_opts_for_refund equals false
  assertion result.compensation_deadline = |2030-04-20|
  assertion result.compensation_available = false
  assertion result.compensation_applies = false
  assertion result.pending_excess_after_compensation = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c5_Leap_Day_Origin_Exact_Day:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Oracle_IVA_W4IVA08_99c5_Leap_Day_Origin_Exact_Day:
  # Declaración de origen presentada el 29 de febrero de 2024: cuatro años después el 29 de febrero de
  # 2028 existe, de modo que el vencimiento es ese día y la compensación de todo el exceso de $500.00
  # todavía cabe (99.cinco, párrafo primero).
  definition result.excess_amount equals $500.00
  definition result.origin_period_filing_date equals |2024-02-29|
  definition result.compensation_claim_date equals |2028-02-29|
  definition result.compensated_amount equals $500.00
  definition result.taxpayer_opts_for_refund equals false
  assertion result.compensation_deadline = |2028-02-29|
  assertion result.compensation_available = true
  assertion result.compensation_applies = true
  assertion result.pending_excess_after_compensation = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c5_Leap_Day_Origin_Day_After:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Oracle_IVA_W4IVA08_99c5_Leap_Day_Origin_Day_After:
  # 1 de marzo de 2028, día siguiente al vencimiento del exceso originado el 29 de febrero de 2024: la
  # compensación ya no está disponible y el exceso queda entero.
  definition result.excess_amount equals $500.00
  definition result.origin_period_filing_date equals |2024-02-29|
  definition result.compensation_claim_date equals |2028-03-01|
  definition result.compensated_amount equals $500.00
  definition result.taxpayer_opts_for_refund equals false
  assertion result.compensation_deadline = |2028-02-29|
  assertion result.compensation_available = false
  assertion result.compensation_applies = false
  assertion result.pending_excess_after_compensation = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c5_Quarter_End_Origin_Day_After:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Oracle_IVA_W4IVA08_99c5_Quarter_End_Origin_Day_After:
  # Declaración de origen presentada el último día de un trimestre (30 de junio de 2026): vence el
  # 30 de junio de 2030 y el 1 de julio de 2030 ya no se puede compensar. El exceso no se compensa
  # porque el plazo se agotó antes de la solicitud.
  definition result.excess_amount equals $2,500.50
  definition result.origin_period_filing_date equals |2026-06-30|
  definition result.compensation_claim_date equals |2030-07-01|
  definition result.compensated_amount equals $0.00
  definition result.taxpayer_opts_for_refund equals false
  assertion result.compensation_deadline = |2030-06-30|
  assertion result.compensation_available = false
  assertion result.compensation_applies = false
  assertion result.pending_excess_after_compensation = $2,500.50
```

### 5.2 Frontera del importe: exceso de $1,000.00 en el céntimo

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c5_Compensated_One_Cent_Below_Excess:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Oracle_IVA_W4IVA08_99c5_Compensated_One_Cent_Below_Excess:
  # Frontera u - 0.01 sobre el exceso: $1,000.00 - $999.99 = $0.01 pendiente.
  definition result.excess_amount equals $1,000.00
  definition result.origin_period_filing_date equals |2026-04-20|
  definition result.compensation_claim_date equals |2030-04-19|
  definition result.compensated_amount equals $999.99
  definition result.taxpayer_opts_for_refund equals false
  assertion result.compensation_available = true
  assertion result.compensation_applies = true
  assertion result.pending_excess_after_compensation = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c5_Compensated_Equals_Excess:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Oracle_IVA_W4IVA08_99c5_Compensated_Equals_Excess:
  # Punto u del umbral: se compensa exactamente el exceso y no queda nada pendiente.
  definition result.excess_amount equals $1,000.00
  definition result.origin_period_filing_date equals |2026-04-20|
  definition result.compensation_claim_date equals |2030-04-19|
  definition result.compensated_amount equals $1,000.00
  definition result.taxpayer_opts_for_refund equals false
  assertion result.compensation_available = true
  assertion result.compensation_applies = true
  assertion result.pending_excess_after_compensation = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c5_Compensated_One_Cent_Above_Excess:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Oracle_IVA_W4IVA08_99c5_Compensated_One_Cent_Above_Excess:
  # Frontera u + 0.01: el 99.cinco permite compensar «el exceso» y nada más, de modo que compensar
  # $1,000.01 sobre un exceso de $1,000.00 deja pendiente $0.00 y no un saldo negativo. No se asevera
  # si la compensación «se aplica» en este punto, porque el precepto no dice qué pasa si el llamador
  # pide compensar más de lo que hay.
  definition result.excess_amount equals $1,000.00
  definition result.origin_period_filing_date equals |2026-04-20|
  definition result.compensation_claim_date equals |2030-04-19|
  definition result.compensated_amount equals $1,000.01
  definition result.taxpayer_opts_for_refund equals false
  assertion result.compensation_deadline = |2030-04-20|
  assertion result.pending_excess_after_compensation = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c5_Zero_Excess:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Oracle_IVA_W4IVA08_99c5_Zero_Excess:
  # Punto 0 del umbral de dinero: sin exceso (las deducciones no superan las cuotas devengadas) no hay
  # nada que compensar y el importe pendiente es $0.00. No se asevera `compensation_available` ni
  # `compensation_applies`: el 99.cinco habla de «cuando la cuantía de las deducciones procedentes
  # supere el importe de las cuotas devengadas», y con exceso nulo ese supuesto no se da, pero el
  # precepto no dice si la compensación está «disponible» cuando no hay nada que compensar (§7.2).
  definition result.excess_amount equals $0.00
  definition result.origin_period_filing_date equals |2026-04-20|
  definition result.compensation_claim_date equals |2030-04-19|
  definition result.compensated_amount equals $0.00
  definition result.taxpayer_opts_for_refund equals false
  assertion result.pending_excess_after_compensation = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c5_First_Cent_Excess_Not_Compensated:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Oracle_IVA_W4IVA08_99c5_First_Cent_Excess_Not_Compensated:
  # Primer céntimo del umbral: exceso de $0.01 y nada compensado deja el céntimo pendiente.
  definition result.excess_amount equals $0.01
  definition result.origin_period_filing_date equals |2026-04-20|
  definition result.compensation_claim_date equals |2030-04-19|
  definition result.compensated_amount equals $0.00
  definition result.taxpayer_opts_for_refund equals false
  assertion result.pending_excess_after_compensation = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c5_First_Cent_Excess_Fully_Compensated:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Oracle_IVA_W4IVA08_99c5_First_Cent_Excess_Fully_Compensated:
  # Primer céntimo del umbral, compensado entero: no queda exceso pendiente.
  definition result.excess_amount equals $0.01
  definition result.origin_period_filing_date equals |2026-04-20|
  definition result.compensation_claim_date equals |2030-04-19|
  definition result.compensated_amount equals $0.01
  definition result.taxpayer_opts_for_refund equals false
  assertion result.pending_excess_after_compensation = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c5_Negative_Excess_Not_Compensated:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Oracle_IVA_W4IVA08_99c5_Negative_Excess_Not_Compensated:
  # Clase de entrada `negative_money`. Un exceso de -$500.00 no es el supuesto del 99.cinco: el
  # precepto exige que las deducciones procedentes «superen» las cuotas devengadas, y un importe
  # negativo es un saldo a ingresar, no un saldo a favor que se pueda compensar. El oráculo no inventa
  # una regla para un dato fuera de dominio: solo asevera que el importe pendiente es el que entró, con
  # su signo, porque las convenciones del backlog conservan el signo del exceso de cuotas y no lo acotan
  # en $0 (ADR 003 §4.1). No se asevera `compensation_available` ni `compensation_applies`.
  definition result.excess_amount equals -$500.00
  definition result.origin_period_filing_date equals |2026-04-20|
  definition result.compensation_claim_date equals |2030-04-19|
  definition result.compensated_amount equals $0.00
  definition result.taxpayer_opts_for_refund equals false
  assertion result.pending_excess_after_compensation = -$500.00
```

### 5.3 Opción por la devolución (art. 99.cinco, párrafo segundo)

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c5_Refund_Option_Partial_Compensation:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Oracle_IVA_W4IVA08_99c5_Refund_Option_Partial_Compensation:
  # 99.cinco, párrafo segundo: quien opta por la devolución «sin que en tal caso pueda efectuar su
  # compensación en declaraciones-liquidaciones posteriores, cualquiera que sea el periodo de tiempo
  # transcurrido hasta que dicha devolución se haga efectiva». La rama de la compensación no se aplica
  # y el exceso pendiente queda entero: la devolución no es una compensación del 99.cinco. No se
  # asevera `compensation_available`, porque el precepto no dice si el plazo de compensación sigue
  # «disponible» cuando el sujeto pasivo ya ha elegido la otra rama (§7.3).
  definition result.excess_amount equals $1,000.00
  definition result.origin_period_filing_date equals |2026-04-20|
  definition result.compensation_claim_date equals |2030-04-19|
  definition result.compensated_amount equals $400.00
  definition result.taxpayer_opts_for_refund equals true
  assertion result.compensation_applies = false
  assertion result.pending_excess_after_compensation = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c5_Refund_Option_Total_Compensation:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Oracle_IVA_W4IVA08_99c5_Refund_Option_Total_Compensation:
  # Mismo precepto con el importe a compensar igual al exceso: la opción por la devolución excluye la
  # compensación igualmente y el exceso pendiente sigue siendo el exceso.
  definition result.excess_amount equals $1,000.00
  definition result.origin_period_filing_date equals |2026-04-20|
  definition result.compensation_claim_date equals |2030-04-19|
  definition result.compensated_amount equals $1,000.00
  definition result.taxpayer_opts_for_refund equals true
  assertion result.compensation_applies = false
  assertion result.pending_excess_after_compensation = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA08_99c5_Refund_Option_After_Deadline:
  output result scope Iva_deduction_exercise.IvaExcessCompensation

scope Test_Oracle_IVA_W4IVA08_99c5_Refund_Option_After_Deadline:
  # Opción por la devolución con la solicitud presentada después del vencimiento del plazo del 99.cinco:
  # no hay compensación posible ni por plazo ni por opción, y el exceso pendiente es el entero.
  definition result.excess_amount equals $1,000.00
  definition result.origin_period_filing_date equals |2026-04-20|
  definition result.compensation_claim_date equals |2030-04-21|
  definition result.compensated_amount equals $400.00
  definition result.taxpayer_opts_for_refund equals true
  assertion result.compensation_deadline = |2030-04-20|
  assertion result.compensation_available = false
  assertion result.compensation_applies = false
  assertion result.pending_excess_after_compensation = $1,000.00
```

## 6. Tabla de fronteras cubiertas

Umbral de dinero del ticket: el exceso a compensar, con `u = $1,000.00` en la batería principal.

| Punto | `excess_amount` | `compensated_amount` | `pending_excess_after_compensation` esperado | Caso |
| :--- | :--- | :--- | :--- | :--- |
| `0` | $0.00 | $0.00 | $0.00 | `99c5_Zero_Excess` |
| primer céntimo | $0.01 | $0.00 | $0.01 | `99c5_First_Cent_Excess_Not_Compensated` |
| primer céntimo, todo compensado | $0.01 | $0.01 | $0.00 | `99c5_First_Cent_Excess_Fully_Compensated` |
| `u - 0.01` | $1,000.00 | $999.99 | $0.01 | `99c5_Compensated_One_Cent_Below_Excess` |
| `u` | $1,000.00 | $1,000.00 | $0.00 | `99c5_Compensated_Equals_Excess` |
| `u + 0.01` | $1,000.00 | $1,000.01 | $0.00 | `99c5_Compensated_One_Cent_Above_Excess` |
| `negative_money` | -$500.00 | $0.00 | -$500.00 | `99c5_Negative_Excess_Not_Compensated` |

Plazo de cuatro años del ticket (`boundary_dates`): en cada base, víspera, día del vencimiento y día
siguiente.

| Base del cómputo | Vencimiento | Víspera | Día exacto | Día siguiente | Casos |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nacimiento del derecho, 30-06-2026 | 2030-06-30 | no caduca | no caduca | caduca | `99c3_General_*` |
| Nacimiento del derecho, 28-02-2022 | 2026-02-28 | no caduca | no caduca | caduca | `99c3_February_28_*`, `99c3_March_1_*` |
| Nacimiento del derecho, 29-02-2024 | 2028-02-29 | no caduca | no caduca | caduca | `99c3_Leap_Day_*` |
| Nacimiento del derecho, 29-02-2096 | 2100-02-28 (recorte) | — | no caduca | caduca | `99c3_Non_Existent_Day_*` |
| Concurso, nacimiento 30-06-2026 | 2030-06-30 | — | rectifica y no caduca | ni rectifica ni ejerce | `99c3_Insolvency_*` |
| Firmeza de la resolución, 31-03-2022 | 2026-03-31 | no caduca | no caduca | caduca | `100_Dispute_*` |
| Firmeza de la resolución, 29-02-2024 | 2028-02-29 | — | no caduca | caduca | `100_Dispute_Firm_Resolution_Leap_Day*` |
| Presentación de la declaración, 20-04-2026 | 2030-04-20 | disponible | disponible | no disponible | `99c5_Deadline_*` |
| Presentación de la declaración, 29-02-2024 | 2028-02-29 | — | disponible | no disponible | `99c5_Leap_Day_Origin_*` |
| Presentación de la declaración, 30-06-2026 | 2030-06-30 | — | — | no disponible | `99c5_Quarter_End_Origin_Day_After` |

## 7. Clases de entrada del ticket y dudas anotadas

Clases de entrada de la spec (`edge_classes_strict: true`), cubiertas:

- `boundary_dates`: fin de mes y de trimestre (30-06-2026, 31-03-2026, 30-06-2030, 31-03-2022,
  20-04-2026 y 30-06-2026 en la declaración de origen), 29 de febrero de año bisiesto (2024-02-29 y
  2096-02-29) y el día inexistente del vencimiento (febrero de 2100), siempre con víspera, día exacto y
  día siguiente.
- `negative_money`: exceso de -$500.00 en `IvaExcessCompensation`, con la razón por la que no es un
  supuesto del precepto (§1.9). Las entradas de dinero de los demás *scopes* no existen (son fechas o
  booleanos), así que no hay más clase negativa que cubrir.

Dudas que el oráculo deja abiertas, sin convertirlas en aserciones:

1. **`insolvency_period_end_date` cuando no coincide con la fecha en que las cuotas se entienden
   soportadas.** El art. 99.tres, párrafo tercero, cuenta el plazo «a partir del nacimiento del derecho a
   la deducción de tales cuotas», y el párrafo segundo manda deducir en la declaración «correspondiente
   al periodo de liquidación en el que se hubieran soportado». Con las dos fechas separadas, el precepto
   no dice cuál se toma para el vencimiento del párrafo tercero; el caso
   `99c3_Insolvency_Period_End_Distinct` solo asevera lo que no depende de esa elección. Si el módulo
   publica un vencimiento distinto del que resulta del nacimiento del derecho en ese escenario, es una
   decisión de spec que el Planner debe fijar.
2. **Compensación con exceso nulo.** El 99.cinco, párrafo primero, presupone que las deducciones
   «superen» las cuotas devengadas; con exceso de $0.00 no hay nada que compensar y el texto no dice si
   la compensación está «disponible». El caso `99c5_Zero_Excess` solo asevera el importe pendiente.
3. **`compensation_available` con la opción por la devolución ejercitada.** El párrafo segundo excluye la
   compensación, pero no dice si el plazo sigue «disponible» en abstracto; los casos
   `99c5_Refund_Option_*` aseveran `compensation_applies` y el importe pendiente, no la disponibilidad.
4. **El importe pendiente cuando el sujeto pasivo opta por la devolución.** Se ha tomado la lectura
   literal del nombre del campo: si no se compensa nada, el exceso pendiente es el exceso entero, porque
   la devolución no es una compensación del 99.cinco. Si el módulo entendiera que la devolución consume
   el exceso a efectos de este campo, el caso fallaría y la discrepancia es de spec, no del caso.
