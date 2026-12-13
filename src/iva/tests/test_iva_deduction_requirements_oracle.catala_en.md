> Using Iva_deduction_requirements

# Tests (Oracle) — W4-IVA-07 Requisitos formales de la deducción y nacimiento del derecho

Escenarios independientes de los arts. 97, 98 y 100 LIVA, con los valores esperados calculados a mano
desde el texto fijado y desde la `catala-metadata` congelada por el Planner (huella
`5f64c413b3c898b1d2c1c2a6ebebcad687e0ae7718fd5c2914ca1457eabaad28`, la de
`docs/wave4_backlog/iva_nucleo.json`). No se ha leído el módulo del Coder ni sus tests (`AGENTS.md`
§2 y §5.2): si un caso falla, el hallazgo es del módulo o de la spec congelada y se escala con
`docs/ticket_reports/W4-IVA-07__oracle.json`, sin ajustar el caso.

Texto fijado (el único admisible):

- `sources/liva_37_1992/2026/BOE-A-1992-28740.md` (BOE-A-1992-28740, commit
  `0867881142a53c353d9a33b19995bfa3eec1d349`) — art. 97 en las líneas 4207-4240, art. 98 en las
  líneas 4241-4258 y art. 100 en las líneas 4301-4308.

Interfaz que se prueba: los dos *scopes* congelados, `IvaDeductionFormalRequirements` (entradas
`supporting_document_class`, `document_meets_legal_and_regulatory_requirements`,
`document_is_rectified`, `quota_expressly_and_separately_stated`, `requested_deduction_amount`,
`goods_acquired_in_common_by_several_persons`, `share_of_base_and_quota_stated_in_invoice` y
`deduction_period_is_open`; internos `limit_of_the_deductible_quota`; salidas
`deduction_exercisable` y `deductible_amount`) y `IvaDeductionAccrual` (entradas `accrual_rule`,
`operation_accrual_date`, `delivery_date`, `art_objects_delivery_accrual_date` y
`travel_agency_operation_accrual_date`; salida `deduction_right_accrual_date`).

Clases de entrada del ticket (§7 de la red de seguridad): `negative_money` y `boundary_dates`.
Umbrales del backlog: `$0`.

## 0. Texto fijado (cita literal de los pasajes que resuelven los casos)

### Artículo 97 — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:4207-4240`

```text
###### Artículo 97. Requisitos formales de la deducción.

Uno. Sólo podrán ejercitar el derecho a la deducción los empresarios o profesionales que estén en posesión del documento justificativo de su derecho.

A estos efectos, únicamente se considerarán documentos justificativos del derecho a la deducción:

1.º La factura original expedida por quien realice la entrega o preste el servicio o, en su nombre y por su cuenta, por su cliente o por un tercero, siempre que, para cualquiera de estos casos, se cumplan los requisitos que se establezcan reglamentariamente.

2.º La factura original expedida por quien realice una entrega que dé lugar a una adquisición intracomunitaria de bienes sujeta al impuesto, siempre que dicha adquisición esté debidamente consignada en la declaración-liquidación a que se refiere el número 6.º del apartado uno del artículo 164 de esta ley.

3.º En el caso de las importaciones, el documento en el que conste la liquidación practicada por la Administración o, si se trata de operaciones asimiladas a las importaciones, la autoliquidación en la que se consigne el Impuesto devengado con ocasión de su realización.

4.º La factura original o el justificante contable de la operación expedido por quien realice una entrega de bienes o una prestación de servicios al destinatario, sujeto pasivo del Impuesto, en los supuestos a que se refieren los números 2.º, 3.º y 4.º del apartado uno del artículo 84 y el artículo 140 quinque de esta Ley, siempre que dicha entrega o prestación esté debidamente consignada en la declaración-liquidación a que se refiere el número 6.º del apartado uno del artículo 164 de esta Ley.

Cuando quien realice la entrega de bienes o la prestación de servicios esté establecido en la Comunidad, la factura original a que se refiere el párrafo anterior deberá contener los requisitos recogidos en el artículo 226 de la Directiva 2006/112/CE, del Consejo, de 28 de noviembre de 2006, relativa al sistema común del impuesto sobre el valor añadido.

5.º El recibo original firmado por el titular de la explotación agrícola, forestal, ganadera o pesquera a que se refiere el artículo 134, apartado tres, de esta ley.

Dos. Los documentos anteriores que no cumplan todos y cada uno de los requisitos establecidos legal y reglamentariamente no justificarán el derecho a la deducción, salvo que se produzca la correspondiente rectificación de los mismos. El derecho a la deducción de las cuotas cuyo ejercicio se justifique mediante un documento rectificativo sólo podrá efectuarse en el período impositivo en el que el empresario o profesional reciba dicho documento o en los siguientes, siempre que no haya transcurrido el plazo al que hace referencia el artículo 100 de esta Ley, sin perjuicio de lo dispuesto en el apartado dos del artículo 114 de la misma.

Tres. En ningún caso será admisible el derecho a deducir en cuantía superior a la cuota tributaria expresa y separadamente consignada que haya sido repercutida o, en su caso, satisfecha según el documento justificativo de la deducción.

Cuatro. Tratándose de bienes o servicios adquiridos en común por varias personas, cada uno de los adquirentes podrá efectuar la deducción, en su caso, de la parte proporcional correspondiente, siempre que en el original y en cada uno de los ejemplares duplicados de la factura se consigne, en forma distinta y separada, la porción de base imponible y cuota repercutida a cada uno de los destinatarios.

<small>Se modidfica el apartado 1.4º por el art. 79.9 de la Ley 39/2010, de 22 de diciembre. [Ref. BOE-A-2010-19703](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-19703).</small>

<small>Se modifica el apartado 1.3º por el art. 5.7 de la Ley 4/2008, de 23 de diciembre. [Ref. BOE-A-2008-20802](https://www.boe.es/buscar/doc.php?id=BOE-A-2008-20802).</small>

<small>Se modifica el apartado 1 por el art. 7.1.5 de la Ley 62/2003, de 30 de diciembre. [Ref. BOE-A-2003-23936](https://www.boe.es/buscar/doc.php?id=BOE-A-2003-23936).</small>

<small>Se modifica por el art. 4.14 de la Ley 53/2002, de 30 de diciembre. [Ref. BOE-A-2002-25412](https://www.boe.es/buscar/doc.php?id=BOE-A-2002-25412).</small>

<small>Redactado el apartado 4 conforme a la correción de errores publicada en BOE núm. 33, de 8 de febrero de 1993. [Ref. BOE-A-1993-3297](https://www.boe.es/buscar/doc.php?id=BOE-A-1993-3297)</small>
```

Las cinco notas de consolidación se copian sin el `>` inicial porque en un `.catala_en.md` un `>`
inicial es directiva de módulo y rompe el `typecheck` global.

### Artículo 98 — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:4241-4258`

```text
###### Artículo 98. Nacimiento del derecho a deducir.

Uno. El derecho a la deducción nace en el momento en que se devengan las cuotas deducibles, salvo en los casos previstos en los apartados siguientes.

Dos. **(Derogado)**

Tres. En las entregas de medios de transporte nuevos, realizadas ocasionalmente por las personas a que se refiere el artículo 5, apartado uno, letra e) de esta Ley, el derecho a la deducción nace en el momento de efectuar la correspondiente entrega.

Cuatro. El derecho a la deducción de las cuotas soportadas o satisfechas con ocasión de la adquisición o importación de los objetos de arte, antigüedades y objetos de colección a que se refiere el artículo 135, apartado dos, de esta Ley, nace en el momento en que se devengue el impuesto correspondiente a las entregas de dichos bienes.

Cinco. El derecho a la deducción de las cuotas soportadas o satisfechas con ocasión de la adquisición o importación de los bienes y servicios que, efectuadas para la realización del viaje, redunden directamente en beneficio del viajero que se citan en el artículo 146 de esta Ley y se destinen a la realización de una operación respecto de la que no resulte aplicable el régimen especial de las agencias de viajes, en virtud de lo previsto en el artículo 147 de la misma, nacerá en el momento en el que se devengue el Impuesto correspondiente a dicha operación.

<small>Se añade el apartado 5 por el art. 1.24 de la Ley 28/2014, de 27 de noviembre. [Ref. BOE-A-2014-12329](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12329).</small>

<small>Se deroga el apartado 2 por la disposición final 7.2 de la Ley 51/2007, de 26 de diciembre. [Ref. BOE-A-2007-22295](https://www.boe.es/buscar/doc.php?id=BOE-A-2007-22295).</small>

<small>Se modifica el apartado 2 y se añade el apartado 4 por el art. 15.1 de la Ley 42/1994, de 30 de diciembre. [Ref. BOE-A-1994-28968](https://www.boe.es/buscar/doc.php?id=BOE-A-1994-28968).</small>
```

### Artículo 100 — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:4301-4308`

```text
###### Artículo 100. Caducidad del derecho a la deducción.

El derecho a la deducción caduca cuando el titular no lo hubiera ejercitado en los plazos y cuantías señalados en el artículo 99 de esta Ley.

No obstante, en los casos en que la procedencia del derecho a deducir o la cuantía de la deducción esté pendiente de la resolución de una controversia en vía administrativa o jurisdiccional, el derecho a la deducción caducará cuando hubiesen transcurrido cuatro años desde la fecha en que la resolución o sentencia sean firmes.

<small>Se modifica el párrafo 2 por el art. 6.6 de la Ley 55/1999, de 29 de diciembre. [Ref. BOE-A-1999-24786](https://www.boe.es/buscar/doc.php?id=BOE-A-1999-24786).</small>
```

El art. 100 se cita solo porque el segundo inciso del art. 97.dos remite a él: el cómputo del plazo de
caducidad es del ticket `W4-IVA-08`.

## 1. Cómo se deducen los valores esperados

1. **Qué documentos justifican el derecho (art. 97.uno y 97.dos).** El apartado uno cierra la lista de
   documentos justificativos en cinco números y el apartado dos añade que los que «no cumplan todos y
   cada uno de los requisitos establecidos legal y reglamentariamente no justificarán el derecho a la
   deducción, salvo que se produzca la correspondiente rectificación de los mismos», y que la cuota
   justificada con documento rectificativo «sólo podrá efectuarse en el período impositivo en el que el
   empresario o profesional reciba dicho documento o en los siguientes, siempre que no haya transcurrido
   el plazo al que hace referencia el artículo 100». La consecuencia es que el derecho se ejerce si el
   documento cumple los requisitos, o si se rectifica **y** el período está abierto:

   ```
   deduction_exercisable =
       document_meets_legal_and_regulatory_requirements
       or (document_is_rectified and deduction_period_is_open)
   ```

2. **El techo del art. 97.tres.** «En ningún caso será admisible el derecho a deducir en cuantía
   superior a la cuota tributaria expresa y separadamente consignada que haya sido repercutida»: el
   límite es la cuota consignada, y lo reclamado se recorta contra ella con `Money.min`.
3. **La porción del art. 97.cuatro (ADR 022 §3.1).** Lo que la factura consigna «en forma distinta y
   separada» es «la porción de base imponible y cuota **repercutida** a cada uno de los destinatarios»,
   de modo que la porción se aplica sobre `quota_expressly_and_separately_stated` y no sobre el importe
   reclamado:

   ```
   limit_of_the_deductible_quota =
       goods_acquired_in_common_by_several_persons
           ? quota_expressly_and_separately_stated × clamp01(share_of_base_and_quota_stated_in_invoice)
           : quota_expressly_and_separately_stated

   deductible_amount = Money.min of requested_deduction_amount, limit_of_the_deductible_quota
   ```

   El producto se compone en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.c.1 y §3.d).
   La porción es una fracción que prorratea y se acota en `[0, 1]` (ADR 003 §3.e.2).
4. **Sin derecho no se ejercita la deducción (art. 97.uno y 97.dos).** «Sólo podrán ejercitar el
   derecho a la deducción los empresarios o profesionales que estén en posesión del documento
   justificativo» y los documentos defectuosos «no justificarán el derecho»: `deduction_exercisable` es
   falso. El importe de la deducción es, en cambio, el techo del 97.tres tal como lo fija el ADR 022
   §3.1, `Money.min of requested_deduction_amount, limit_of_the_deductible_quota`, sin condicionarlo al
   derecho: la fórmula mide la cuantía admisible del 97.tres y el derecho se publica aparte. Los casos
   sin derecho (§2.3 y §2.4) aseveran por eso las dos cosas a la vez, derecho falso y techo calculado,
   y el llamador que compone ambos no deduce nada. Queda anotado como duda D-2 de §6.
5. **Suelo `$0` de la deducción (ADR 003 §4.1).** Toda deducción en cuota es una minoración y su importe
   nunca es negativo: un importe reclamado negativo o una cuota consignada negativa devuelven `$0.00`,
   no un importe negativo.
6. **Qué fecha nace el derecho (art. 98).** El apartado uno toma el devengo de las cuotas deducibles;
   el tres, el momento de efectuar la entrega ocasional de medios de transporte nuevos; el cuatro, el
   momento en que se devengue el impuesto de las **entregas** de los objetos de arte, antigüedades y
   objetos de colección adquiridos (que es otro devengo, ADR 022 §3.2); y el cinco, el devengo de la
   operación de la agencia de viajes. El apartado dos está derogado y no genera caso. Los cuatro casos
   del art. 98 se plantean con las cuatro fechas distintas en cada escenario, de modo que la salida
   identifica sin ambigüedad la fecha que el texto manda leer.

## 2. Scope `IvaDeductionFormalRequirements` — art. 97

### 2.1 Documento conforme: deducción por lo reclamado y no más

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Compliant_Invoice_Below_The_Quota:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Compliant_Invoice_Below_The_Quota:
  # Factura original (97.uno.1.º) que cumple los requisitos reglamentarios (97.dos, primer inciso);
  # no hay rectificación ni adquisición en común, así que el techo es la cuota consignada.
  # 97.tres: min($800.00, $1,000.00) = $800.00.
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $1,000.00
  definition result.requested_deduction_amount equals $800.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 1.0
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Requested_Equals_The_Stated_Quota:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Requested_Equals_The_Stated_Quota:
  # 97.tres: min($1,000.00, $1,000.00) = $1,000.00. El techo es un máximo, no una desigualdad
  # estricta («en cuantía superior»), así que lo reclamado igual a la cuota se deduce entero.
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $1,000.00
  definition result.requested_deduction_amount equals $1,000.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 1.0
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Requested_Above_The_Stated_Quota:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Requested_Above_The_Stated_Quota:
  # 97.tres: min($1,500.00, $1,000.00) = $1,000.00; el exceso de $500.00 no es deducible.
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $1,000.00
  definition result.requested_deduction_amount equals $1,500.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 1.0
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $1,000.00
```

### 2.2 Frontera del umbral `$0` (97.tres): `$0`, `$0.01`

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Stated_Quota_Zero_Requested_Five_Hundred:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Stated_Quota_Zero_Requested_Five_Hundred:
  # Frontera del umbral $0 en su punto exacto: la cuota expresa y separadamente consignada es $0.00.
  # 97.tres no admite deducir «en cuantía superior» a esa cuota, luego min($500.00, $0.00) = $0.00.
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $0.00
  definition result.requested_deduction_amount equals $500.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 1.0
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Stated_Quota_Zero_Requested_One_Cent:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Stated_Quota_Zero_Requested_One_Cent:
  # Frontera de $0 por arriba con la reclamación en un céntimo: min($0.01, $0.00) = $0.00. El techo
  # manda sobre lo reclamado incluso cuando la diferencia es un solo céntimo.
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $0.00
  definition result.requested_deduction_amount equals $0.01
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 1.0
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Stated_Quota_One_Cent:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Stated_Quota_One_Cent:
  # Frontera de $0 por arriba: la cuota consignada es $0.01. min($500.00, $0.01) = $0.01: el sujeto
  # pasivo deduce el céntimo repercutido y nada más.
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $0.01
  definition result.requested_deduction_amount equals $500.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 1.0
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $0.01
```

### 2.3 Art. 97.dos: rectificación y plazo

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Defective_Document_Not_Rectified:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Defective_Document_Not_Rectified:
  # 97.dos, primer inciso: el documento defectuoso «no justificará el derecho a la deducción, salvo que
  # se produzca la correspondiente rectificación», de modo que el derecho no se ejercita. La cuantía del
  # 97.tres se publica con la fórmula que fija el ADR 022 §3.1, que no la condiciona al derecho:
  # min($1,000.00, $1,000.00) = $1,000.00. Es el llamador quien no deduce ese importe porque
  # deduction_exercisable es falso (duda D-2 de §6).
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals false
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $1,000.00
  definition result.requested_deduction_amount equals $1,000.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 1.0
  definition result.deduction_period_is_open equals true
  assertion result.deduction_exercisable = false
  assertion result.deductible_amount = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Defective_Document_Rectified_Period_Open:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Defective_Document_Rectified_Period_Open:
  # 97.dos: la rectificación levanta el defecto y el período está abierto, así que el derecho se
  # ejercita: min($1,000.00, $1,000.00) = $1,000.00.
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals false
  definition result.document_is_rectified equals true
  definition result.quota_expressly_and_separately_stated equals $1,000.00
  definition result.requested_deduction_amount equals $1,000.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 1.0
  definition result.deduction_period_is_open equals true
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Defective_Document_Rectified_Period_Closed:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Defective_Document_Rectified_Period_Closed:
  # 97.dos, segundo inciso: la cuota justificada con documento rectificativo «sólo podrá efectuarse
  # en el período impositivo en el que el empresario o profesional reciba dicho documento o en los
  # siguientes, siempre que no haya transcurrido el plazo al que hace referencia el artículo 100».
  # Con el plazo agotado no hay derecho; la cuantía del 97.tres sigue la fórmula incondicionada del
  # ADR 022 §3.1: min($1,000.00, $1,000.00) = $1,000.00.
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals false
  definition result.document_is_rectified equals true
  definition result.quota_expressly_and_separately_stated equals $1,000.00
  definition result.requested_deduction_amount equals $1,000.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 1.0
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = false
  assertion result.deductible_amount = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Compliant_Document_Outside_The_Period:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Compliant_Document_Outside_The_Period:
  # ADR 022 §3.3: el plazo del 97.dos se predica de la cuota justificada con documento
  # rectificativo; un documento que cumple todos los requisitos se deduce sin leer
  # deduction_period_is_open. Caso C4 del ADR: documento conforme y período cerrado → deduce.
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $1,000.00
  definition result.requested_deduction_amount equals $1,000.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 1.0
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Compliant_And_Rectified_Outside_The_Period:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Compliant_And_Rectified_Outside_The_Period:
  # Cruce de los dos incisos del 97.dos: el documento ya cumple todos los requisitos y además es
  # rectificativo, con el período cerrado. El primer inciso deduce porque no hay defecto que rectificar
  # y el segundo solo admite la cuota rectificada dentro del período. Lo resuelve el ADR 022 §3.3: el
  # plazo «condiciona únicamente la cuota cuyo ejercicio se justifica mediante un documento
  # rectificativo», y para un documento que cumple todos los requisitos el derecho «se ejerce sin leer
  # esa entrada», de modo que la entrada se lee en falso y el derecho se ejercita igualmente:
  # min($1,000.00, $1,000.00) = $1,000.00. La lectura estricta —no deducir— se anota en D-1 de §6.
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals true
  definition result.quota_expressly_and_separately_stated equals $1,000.00
  definition result.requested_deduction_amount equals $1,000.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 1.0
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $1,000.00
```

### 2.4 Art. 97.cuatro: la porción de la cuota repercutida a cada adquirente

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Common_Half_Share_Keeps_The_Requested_Amount:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Common_Half_Share_Keeps_The_Requested_Amount:
  # Caso discriminante del ADR 022 §3.1: cuota $2,000.00, porción del 50 por 100 → la factura
  # atribuye al adquirente $2,000.00 × 0.50 = $1,000.00; min($1,000.00, $1,000.00) = $1,000.00.
  # La lectura descartada (aplicar la porción al importe reclamado) daría $1,000.00 × 0.50 = $500.00.
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $2,000.00
  definition result.requested_deduction_amount equals $1,000.00
  definition result.goods_acquired_in_common_by_several_persons equals true
  definition result.share_of_base_and_quota_stated_in_invoice equals 0.50
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Common_Half_Share_With_A_Smaller_Request:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Common_Half_Share_With_A_Smaller_Request:
  # La porción del 97.cuatro es un techo y no una cuota a deducir: con la misma cuota de $2,000.00 y
  # la misma porción del 50 por 100, el techo es $2,000.00 × 0.50 = $1,000.00, pero el sujeto pasivo
  # solo reclama $500.00 y el 97.tres no autoriza a deducir más de lo repercutido y pretendido:
  # min($500.00, $1,000.00) = $500.00. La lectura que tomara la porción como importe deducible daría
  # $1,000.00 y estaría deduciendo una cuota que nadie ha soportado.
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $2,000.00
  definition result.requested_deduction_amount equals $500.00
  definition result.goods_acquired_in_common_by_several_persons equals true
  definition result.share_of_base_and_quota_stated_in_invoice equals 0.50
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Common_Quarter_Share_Caps_The_Request:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Common_Quarter_Share_Caps_The_Request:
  # Cuota $2,000.00 y porción del 25 por 100: el techo del 97.cuatro es $2,000.00 × 0.25 =
  # $500.00, y min($800.00, $500.00) = $500.00. El 97.tres se aplica sobre la porción, no sobre la
  # cuota entera, porque la cuota repercutida al adquirente es la suya.
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $2,000.00
  definition result.requested_deduction_amount equals $800.00
  definition result.goods_acquired_in_common_by_several_persons equals true
  definition result.share_of_base_and_quota_stated_in_invoice equals 0.25
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Common_Share_Zero:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Common_Share_Zero:
  # Frontera inferior de la porción: 0.0 consignado en la factura. $2,000.00 × 0.0 = $0.00 y
  # min($500.00, $0.00) = $0.00: el adquirente no tiene cuota repercutida que deducir (97.cuatro).
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $2,000.00
  definition result.requested_deduction_amount equals $500.00
  definition result.goods_acquired_in_common_by_several_persons equals true
  definition result.share_of_base_and_quota_stated_in_invoice equals 0.0
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Common_Share_One:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Common_Share_One:
  # Frontera superior de la porción: 1.0, es decir, la cuota entera atribuida a un solo adquirente.
  # $2,000.00 × 1.0 = $2,000.00 y min($2,000.00, $2,000.00) = $2,000.00.
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $2,000.00
  definition result.requested_deduction_amount equals $2,000.00
  definition result.goods_acquired_in_common_by_several_persons equals true
  definition result.share_of_base_and_quota_stated_in_invoice equals 1.0
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Common_Share_Above_One_Clamped:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Common_Share_Above_One_Clamped:
  # Una porción de 1.5 sale del dominio de una fracción que prorratea y se acota en 1 (ADR 003
  # §3.e.2). El techo queda en $2,000.00 × 1 = $2,000.00 y min($5,000.00, $2,000.00) = $2,000.00,
  # que es la cuota repercutida: sin la acotación el techo sería $3,000.00, por encima del 97.tres.
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $2,000.00
  definition result.requested_deduction_amount equals $5,000.00
  definition result.goods_acquired_in_common_by_several_persons equals true
  definition result.share_of_base_and_quota_stated_in_invoice equals 1.5
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Common_Share_Negative:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Common_Share_Negative:
  # Porción negativa (-0.5): acotada en 0 por ADR 003 §3.e.2 el techo es $0.00; sin acotar sería
  # −$1,000.00 y el suelo $0 del ADR 003 §4.1 lo devuelve igualmente a $0.00, de modo que el valor
  # esperado no depende de cuál de las dos reglas se aplique. Frontera de $0 del techo por abajo.
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $2,000.00
  definition result.requested_deduction_amount equals $500.00
  definition result.goods_acquired_in_common_by_several_persons equals true
  definition result.share_of_base_and_quota_stated_in_invoice equals -0.5
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Common_With_Defective_Documentation:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Common_With_Defective_Documentation:
  # 97.cuatro exige que la porción se consigne «en forma distinta y separada» en el original y en
  # cada duplicado; el incumplimiento de ese requisito documental llega plegado en
  # document_meets_legal_and_regulatory_requirements (ADR 022 §3.4), de modo que el derecho no se
  # ejercita. La cuantía del techo sigue la fórmula del ADR 022 §3.1, incondicionada:
  # $2,000.00 × 0.50 = $1,000.00 y min($1,000.00, $1,000.00) = $1,000.00.
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals false
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $2,000.00
  definition result.requested_deduction_amount equals $1,000.00
  definition result.goods_acquired_in_common_by_several_persons equals true
  definition result.share_of_base_and_quota_stated_in_invoice equals 0.50
  definition result.deduction_period_is_open equals true
  assertion result.deduction_exercisable = false
  assertion result.deductible_amount = $1,000.00
```

### 2.5 Importes negativos (clase `negative_money`): suelo `$0` del ADR 003 §4.1

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Negative_Requested_Amount:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Negative_Requested_Amount:
  # Importe reclamado negativo literal: min(-$500.00, $1,000.00) = -$500.00. Una deducción en cuota
  # no puede ser negativa (ADR 003 §4.1), así que la salida se acota en $0.00.
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $1,000.00
  definition result.requested_deduction_amount equals -$500.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 1.0
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Negative_Stated_Quota:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Negative_Stated_Quota:
  # Cuota expresa y separadamente consignada negativa: min($500.00, -$1,000.00) = -$1,000.00, que
  # el suelo $0 del ADR 003 §4.1 devuelve a $0.00. El 97.tres no admite deducir por encima de una
  # cuota negativa, y una deducción negativa no tiene encaje legal.
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals -$1,000.00
  definition result.requested_deduction_amount equals $500.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 1.0
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $0.00
```

### 2.6 Los cinco documentos justificativos del art. 97.uno

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Uno_1_Original_Invoice:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Uno_1_Original_Invoice:
  # 97.uno.1.º: la factura original. Con los requisitos cumplidos, min($500.00, $500.00) = $500.00.
  definition result.supporting_document_class equals OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $500.00
  definition result.requested_deduction_amount equals $500.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 1.0
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Uno_2_Intra_Community_Invoice:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Uno_2_Intra_Community_Invoice:
  # 97.uno.2.º: factura de la entrega que da lugar a una adquisición intracomunitaria consignada en
  # la declaración-liquidación del art. 164.uno.6.º (esa constancia llega en el booleano, ADR 022
  # §3.4). Cumplidos los requisitos: min($500.00, $500.00) = $500.00.
  definition result.supporting_document_class equals InvoiceOfIntraCommunityAcquisitionRecordedInTheReturn
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $500.00
  definition result.requested_deduction_amount equals $500.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 1.0
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Uno_3_Importation_Settlement:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Uno_3_Importation_Settlement:
  # 97.uno.3.º: en las importaciones, el documento de la liquidación de la Administración o la
  # autoliquidación de las operaciones asimiladas. Cumplidos los requisitos: $500.00.
  definition result.supporting_document_class equals ImportationSettlementOrSelfAssessmentDocument
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $500.00
  definition result.requested_deduction_amount equals $500.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 1.0
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Uno_4_Invoice_Or_Accounting_Receipt:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Uno_4_Invoice_Or_Accounting_Receipt:
  # 97.uno.4.º: factura original o justificante contable de los supuestos del art. 84.uno 2.º, 3.º y
  # 4.º y del art. 140 quinque, con el art. 226 de la Directiva 2006/112/CE cuando el proveedor está
  # establecido en la Comunidad (esos requisitos van en el booleano). Cumplidos: $500.00.
  definition result.supporting_document_class equals OriginalInvoiceOrAccountingReceiptUnderArticle84
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $500.00
  definition result.requested_deduction_amount equals $500.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 1.0
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_97_Uno_5_Agricultural_Receipt:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_Oracle_IVA_W4IVA07_97_Uno_5_Agricultural_Receipt:
  # 97.uno.5.º: el recibo original firmado por el titular de la explotación agrícola, forestal,
  # ganadera o pesquera del art. 134.tres. Cumplidos los requisitos: $500.00.
  definition result.supporting_document_class equals OriginalReceiptOfAgriculturalForestryLivestockOrFishingExploitation
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $500.00
  definition result.requested_deduction_amount equals $500.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 1.0
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $500.00
```

## 3. Scope `IvaDeductionAccrual` — art. 98

Cada escenario fija las cuatro fechas a valores distintos, de modo que la salida solo puede coincidir
con la que el apartado manda leer. La clase `boundary_dates` se prueba con fines de mes y con el 29 de
febrero de un año bisiesto (ADR 003, divergencia D-2).

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_98_Uno_General_Rule_End_Of_January:
  output result scope Iva_deduction_requirements.IvaDeductionAccrual

scope Test_Oracle_IVA_W4IVA07_98_Uno_General_Rule_End_Of_January:
  # 98.uno: el derecho nace «en el momento en que se devengan las cuotas deducibles», que es el
  # devengo de la operación → |2026-01-31|, fin de mes.
  definition result.accrual_rule equals GeneralRule
  definition result.operation_accrual_date equals |2026-01-31|
  definition result.delivery_date equals |2026-03-15|
  definition result.art_objects_delivery_accrual_date equals |2026-04-30|
  definition result.travel_agency_operation_accrual_date equals |2026-05-31|
  assertion result.deduction_right_accrual_date = |2026-01-31|
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_98_Uno_General_Rule_Leap_Day:
  output result scope Iva_deduction_requirements.IvaDeductionAccrual

scope Test_Oracle_IVA_W4IVA07_98_Uno_General_Rule_Leap_Day:
  # 98.uno con el devengo en el 29 de febrero de un año bisiesto: la fecha legal se devuelve tal
  # cual, sin reconstruirla (28 días en febrero de 2026, 29 en el bisiesto 2024).
  definition result.accrual_rule equals GeneralRule
  definition result.operation_accrual_date equals |2024-02-29|
  definition result.delivery_date equals |2026-02-28|
  definition result.art_objects_delivery_accrual_date equals |2026-04-30|
  definition result.travel_agency_operation_accrual_date equals |2026-05-31|
  assertion result.deduction_right_accrual_date = |2024-02-29|
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_98_Tres_Occasional_Delivery_Of_New_Transport_Means:
  output result scope Iva_deduction_requirements.IvaDeductionAccrual

scope Test_Oracle_IVA_W4IVA07_98_Tres_Occasional_Delivery_Of_New_Transport_Means:
  # 98.tres: en las entregas ocasionales de medios de transporte nuevos del art. 5.uno.e) el
  # derecho nace «en el momento de efectuar la correspondiente entrega» → |2026-02-28|, fin de mes
  # de un año no bisiesto, y no el devengo de la operación.
  definition result.accrual_rule equals OccasionalDeliveryOfNewTransportMeans
  definition result.operation_accrual_date equals |2026-01-31|
  definition result.delivery_date equals |2026-02-28|
  definition result.art_objects_delivery_accrual_date equals |2026-04-30|
  definition result.travel_agency_operation_accrual_date equals |2026-05-31|
  assertion result.deduction_right_accrual_date = |2026-02-28|
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_98_Tres_Occasional_Delivery_On_New_Year_Eve:
  output result scope Iva_deduction_requirements.IvaDeductionAccrual

scope Test_Oracle_IVA_W4IVA07_98_Tres_Occasional_Delivery_On_New_Year_Eve:
  # 98.tres con la entrega en el último día del año → |2026-12-31|; la fecha de la entrega manda
  # sobre el devengo de la operación, que aquí es anterior.
  definition result.accrual_rule equals OccasionalDeliveryOfNewTransportMeans
  definition result.operation_accrual_date equals |2026-01-31|
  definition result.delivery_date equals |2026-12-31|
  definition result.art_objects_delivery_accrual_date equals |2026-04-30|
  definition result.travel_agency_operation_accrual_date equals |2026-05-31|
  assertion result.deduction_right_accrual_date = |2026-12-31|
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_98_Cuatro_Art_Objects_Delivery_Accrual:
  output result scope Iva_deduction_requirements.IvaDeductionAccrual

scope Test_Oracle_IVA_W4IVA07_98_Cuatro_Art_Objects_Delivery_Accrual:
  # 98.cuatro: el derecho nace «en el momento en que se devengue el impuesto correspondiente a las
  # entregas de dichos bienes», que es un devengo distinto del general (ADR 022 §3.2) →
  # |2026-11-30|, fin de mes, y ni el devengo de la adquisición ni la fecha de entrega.
  definition result.accrual_rule equals ArtObjectsAntiquesAndCollectibles
  definition result.operation_accrual_date equals |2026-01-31|
  definition result.delivery_date equals |2026-02-28|
  definition result.art_objects_delivery_accrual_date equals |2026-11-30|
  definition result.travel_agency_operation_accrual_date equals |2026-05-31|
  assertion result.deduction_right_accrual_date = |2026-11-30|
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_98_Cuatro_Art_Objects_On_Leap_Day:
  output result scope Iva_deduction_requirements.IvaDeductionAccrual

scope Test_Oracle_IVA_W4IVA07_98_Cuatro_Art_Objects_On_Leap_Day:
  # 98.cuatro con el devengo de la entrega de los objetos de arte en el 29 de febrero bisiesto: la
  # salida es |2024-02-29|, no la fecha del devengo general (|2024-02-29| sería además el 28 en un
  # año no bisiesto, así que el caso distingue las dos fechas).
  definition result.accrual_rule equals ArtObjectsAntiquesAndCollectibles
  definition result.operation_accrual_date equals |2024-02-28|
  definition result.delivery_date equals |2026-02-28|
  definition result.art_objects_delivery_accrual_date equals |2024-02-29|
  definition result.travel_agency_operation_accrual_date equals |2026-05-31|
  assertion result.deduction_right_accrual_date = |2024-02-29|
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_98_Cinco_Travel_Agency_Operation_Accrual:
  output result scope Iva_deduction_requirements.IvaDeductionAccrual

scope Test_Oracle_IVA_W4IVA07_98_Cinco_Travel_Agency_Operation_Accrual:
  # 98.cinco: en los bienes y servicios del viaje que no caen en el régimen especial de las agencias
  # de viajes (arts. 146 y 147) el derecho «nacerá en el momento en el que se devengue el Impuesto
  # correspondiente a dicha operación» → |2026-06-30|, fin de mes.
  definition result.accrual_rule equals TravelAgencyServicesNotUnderTheSpecialRegime
  definition result.operation_accrual_date equals |2026-01-31|
  definition result.delivery_date equals |2026-02-28|
  definition result.art_objects_delivery_accrual_date equals |2026-11-30|
  definition result.travel_agency_operation_accrual_date equals |2026-06-30|
  assertion result.deduction_right_accrual_date = |2026-06-30|
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA07_98_Cinco_Travel_Agency_On_New_Year_Eve:
  output result scope Iva_deduction_requirements.IvaDeductionAccrual

scope Test_Oracle_IVA_W4IVA07_98_Cinco_Travel_Agency_On_New_Year_Eve:
  # 98.cinco con el devengo de la operación de la agencia en el último día del año → |2026-12-31|.
  definition result.accrual_rule equals TravelAgencyServicesNotUnderTheSpecialRegime
  definition result.operation_accrual_date equals |2026-01-31|
  definition result.delivery_date equals |2026-02-28|
  definition result.art_objects_delivery_accrual_date equals |2026-11-30|
  definition result.travel_agency_operation_accrual_date equals |2026-12-31|
  assertion result.deduction_right_accrual_date = |2026-12-31|
```

## 4. Fronteras y clases de entrada cubiertas

Umbral `$0` (el único declarado por el ticket, `boundary_thresholds`), con los tres literales en el
`deductible_amount`:

| Punto | Caso | Cuota consignada | Reclamado | Esperado |
| :--- | :--- | ---: | ---: | ---: |
| `$0.00` | `Test_Oracle_IVA_W4IVA07_97_Stated_Quota_Zero_Requested_Five_Hundred` | $0.00 | $500.00 | $0.00 |
| `$0.00` con reclamación de un céntimo | `Test_Oracle_IVA_W4IVA07_97_Stated_Quota_Zero_Requested_One_Cent` | $0.00 | $0.01 | $0.00 |
| `$0.01` | `Test_Oracle_IVA_W4IVA07_97_Stated_Quota_One_Cent` | $0.01 | $500.00 | $0.01 |

El punto inferior del umbral (`-$0.01`) no es una cuota tributaria y se sustituye por la evidencia de
`negative_money` de §2.5, que es donde el importe negativo tiene sentido legal: el suelo `$0` del
ADR 003 §4.1.

Clases de entrada del ticket:

- `negative_money`: `Test_Oracle_IVA_W4IVA07_97_Negative_Requested_Amount` (reclamado `-$500.00`) y
  `Test_Oracle_IVA_W4IVA07_97_Negative_Stated_Quota` (cuota `-$1,000.00`); ambas devuelven `$0.00`.
- `boundary_dates`: `|2026-01-31|`, `|2026-02-28|`, `|2026-04-30|`, `|2026-05-31|`, `|2026-06-30|`,
  `|2026-11-30|` y `|2026-12-31|` (fines de mes) y `|2024-02-29|` (29 de febrero de un año bisiesto)
  en los ocho escenarios del §3.

Las clases `zero_divisor` y `empty_and_singleton_list` no se declaran en este ticket porque el contrato
no tiene ningún divisor ni ninguna entrada de tipo lista: el reparto del 97.cuatro entra como una
fracción `decimal` ya calculada (`share_of_base_and_quota_stated_in_invoice`), y `$0` en esa entrada es
la evidencia del divisor cero que aquí existe —el caso `Common_Share_Zero`— sin que el módulo tenga que
dividir por ella.

## 5. Casos con el valor esperado pendiente de decisión

Los treinta y cuatro escenarios aseveran su valor esperado. El único que quedó sin aseverar en la
entrega anterior —§2.3 `Test_Oracle_IVA_W4IVA07_97_Compliant_And_Rectified_Outside_The_Period`— se
resuelve ahora con el ADR 022 §3.3, que es la norma que manda sobre mi lectura (duda D-1 de §6).

## 6. Dudas para el cierre

- **D-1 (art. 97.dos, severidad baja).** El primer inciso hace deducible el documento que cumple los
  requisitos y el segundo limita al período la cuota justificada con documento rectificativo. Para un
  documento que cumple los requisitos **y** es rectificativo con el período cerrado, el BOE no dice si
  prevalece la primera regla o la segunda; el ADR 022 §3.3 lo cierra por la lectura amplia («para un
  documento que cumple todos los requisitos, el derecho se ejerce sin leer esa entrada») y así se
  asevera en §2.3, mientras que el contrato congelado dice que la entrada «solo se lee cuando
  `document_is_rectified`», que sugiere lo contrario. Queda anotado por si el Planner prefiere escribir
  la precedencia en el comentario del `scope`.
- **D-2 (art. 97.uno, 97.dos y 97.tres, severidad baja).** La fórmula del ADR 022 §3.1 fija
  `deductible_amount = Money.min (requested_deduction_amount, limit_of_the_deductible_quota)` sin
  condición, mientras que el art. 97.uno barra el ejercicio a quien no está en posesión del documento
  justificativo y el 97.dos dice que el documento defectuoso no rectificado «no justificará el derecho
  a la deducción». Las dos lecturas se concilian porque `deduction_exercisable` publica el derecho y
  `deductible_amount` publica el techo del 97.tres: los casos sin derecho aseveran derecho falso y
  techo calculado (§2.3 y §2.4), y cualquier llamador que componga los dos no deduce nada. Queda como
  duda de contrato —no de cuantía— por si el ADR 022 prefiere condicionar el importe al derecho y
  devolver `$0.00` en esos tres casos.

