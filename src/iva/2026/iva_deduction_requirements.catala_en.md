> Module Iva_deduction_requirements
> Using Fiscal_types

# W4-IVA-07 — Requisitos formales de la deducción y nacimiento del derecho

Texto literal copiado sin modificar de `sources/liva_37_1992/2026/BOE-A-1992-28740.md` (norma
`LIVA_37_1992` del `sources/MANIFEST.json`: `BOE-A-1992-28740`, commit
`0867881142a53c353d9a33b19995bfa3eec1d349`, líneas 4207 a 4240 para el art. 97, 4241 a 4258 para el
art. 98 y 4301 a 4308 para el art. 100). No se transcribe ninguna línea del RIVA
(`sources/liva_37_1992/2026/BOE-A-1992-28925.md`, `BOE-A-1992-28925`, norma `RIVA_1624_1992`): el
art. 97.uno remite al desarrollo reglamentario de la factura, que no está fijado en `sources/`, así
que el cumplimiento de esos requisitos entra como un booleano del llamador y no se cita texto del
Reglamento.

El módulo publica dos magnitudes de los arts. 97 y 98: si el derecho a deducir se ejerce
(`deduction_exercisable`) y la cuantía con la que se ejerce como máximo (`deductible_amount`), y la
fecha en que el derecho nace (`deduction_right_accrual_date`). El art. 100 se transcribe porque el
art. 97.dos remite a su plazo, pero su cómputo es del ticket `W4-IVA-08`.

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **El derecho del art. 97.dos es una disyunción, no un condicional doble** (ADR 026 §4.1 y
   ADR 022 §3.3). `deduction_exercisable` es el documento que cumple todos los requisitos **o** el
   documento defectuoso que se rectifica con el período abierto. El plazo del segundo inciso solo
   alcanza a las cuotas cuyo ejercicio se justifique mediante un documento rectificativo, así que un
   documento conforme deduce aunque el llamador afirme además que es rectificativo y el período esté
   cerrado. La composición `(conforme or rectificado) and (si rectificado entonces período abierto
   sino cierto)` hace depender del plazo a un documento que no lo necesita y es un hallazgo del
   Auditor.
2. **El techo del art. 97.tres no se condiciona al derecho** (ADR 026 §4.2). `deductible_amount` es
   el mínimo entre lo reclamado y el límite del 97.cuatro, con suelo `$0`, y se publica aunque el
   derecho no se ejerza: el 97.tres limita la cuantía y el 97.uno y el 97.dos gobiernan el ejercicio.
   Quien compone las dos salidas no deduce nada cuando el derecho no se ejerce, y por eso el módulo
   no duplica esa condición.
3. **La porción del art. 97.cuatro se aplica sobre la cuota repercutida, no sobre el importe
   reclamado** (ADR 022 §3.1). Lo que la factura consigna en forma distinta y separada es la porción
   de base imponible y de cuota repercutida a cada destinatario, así que `limit_of_the_deductible_quota`
   es la cuota consignada multiplicada por esa porción cuando la adquisición es en común, y la cuota
   consignada cuando no lo es.
4. **Un solo redondeo** (ADR 003 §3.c.1 y §3.d): el producto se compone en `decimal` sobre la cuota
   convertida con `decimal of` y se convierte a `money` una sola vez. El techo y lo reclamado son
   importes legales y se comparan ya en `money`, sin ninguna operación intermedia sobre `money`.
5. **La porción se acota en `[0, 1]`** (ADR 003 §3.e.2). Es una fracción que prorratea la cuota
   repercutida entre varios adquirentes y una porción fuera de ese intervalo no es un dato del
   precepto.
6. **Suelo `$0` en la deducción en cuota y signo conservado en el límite** (ADR 003 §4.1, ADR 023 §2
   y ADR 026 Parte 7). `deductible_amount` es una deducción en cuota y una minoración no puede
   aumentar la cuota a ingresar: un importe reclamado negativo da `$0.00`. El límite del 97.cuatro no
   es el importe de una deducción sino una cuota consignada, y una cuota negativa es un dato fuera del
   dominio del llamador que el módulo no corrige: el suelo del resultado absorbe el efecto.
7. **Los cinco documentos del art. 97.uno entran como enumeración.** Poseer el documento justificativo
   es la condición del párrafo primero del 97.uno, y el llamador la acredita al declarar la clase. El
   desarrollo reglamentario de la factura, el art. 226 de la Directiva 2006/112/CE del número 4.º y la
   constancia en la declaración-liquidación del art. 164.uno.6.º que exigen los números 2.º y 4.º no
   están fijados en `sources/`, así que su cumplimiento entra en el booleano
   `document_meets_legal_and_regulatory_requirements` (ADR 022 §3.4 y ADR 014 §11).
8. **El art. 98 solo elige una fecha y el módulo no reconstruye ninguna** (ADR 022 §3.2). Las cuatro
   fechas son datos del llamador: el devengo general del 98.uno, la entrega ocasional de medios de
   transporte nuevos del 98.tres, el devengo del impuesto correspondiente a las entregas de los objetos
   de arte, antigüedades y objetos de colección del 98.cuatro —un devengo de otra operación, posterior
   al de la adquisición— y el devengo de la operación de la agencia de viajes del 98.cinco. El apartado
   dos está derogado y no se modela.
9. **El art. 100 se cita y no se calcula.** La caducidad del derecho es el objeto del ticket
   `W4-IVA-08`; aquí el plazo llega ya resuelto en `deduction_period_is_open`, que el art. 97.dos
   necesita para la cuota justificada con documento rectificativo.

Esta es la `catala-metadata` congelada por el Planner (`docs/wave4_backlog/iva_nucleo.json`, ticket
`W4-IVA-07`, huella `de497a6203dce4d4bba7081d7afbd0f3241497890eca0dfa30cb2bc324e4fa98`, la de la
recongelación del ADR 026 §8.2). Se pega completa y sin cambios:

```catala-metadata
declaration enumeration IvaDeductionSupportingDocumentClass:
  # Art. 97.uno, números 1.º a 5.º
  -- OriginalInvoice
  -- InvoiceOfIntraCommunityAcquisitionRecordedInTheReturn
  -- ImportationSettlementOrSelfAssessmentDocument
  -- OriginalInvoiceOrAccountingReceiptUnderArticle84
  -- OriginalReceiptOfAgriculturalForestryLivestockOrFishingExploitation

declaration scope IvaDeductionFormalRequirements:
  # Art. 97.uno a 97.cuatro: requisitos formales de la deducción.
  # Art. 97.cuatro: la porción que consigna la factura es la de la base imponible
  # y la cuota repercutida a cada destinatario, así que se aplica sobre
  # `quota_expressly_and_separately_stated` y no sobre el importe reclamado;
  # `limit_of_the_deductible_quota` es esa parte y `deductible_amount` su
  # `Money.min` con `requested_deduction_amount` (ADR 022 §3).
  input supporting_document_class content IvaDeductionSupportingDocumentClass
  # Cubre los requisitos legales y reglamentarios de los números 1.º a 5.º del
  # 97.uno —Reglamento de facturación y art. 226 de la Directiva 2006/112/CE en
  # el número 4.º— y también la constancia de la operación en la
  # declaración-liquidación del art. 164.uno.6.º que exigen los números 2.º y 4.º
  # (ADR 022 §3).
  input document_meets_legal_and_regulatory_requirements content boolean
  input document_is_rectified content boolean
  input quota_expressly_and_separately_stated content money
  input requested_deduction_amount content money
  input goods_acquired_in_common_by_several_persons content boolean
  input share_of_base_and_quota_stated_in_invoice content decimal
  # `deduction_period_is_open` solo se lee cuando `document_is_rectified`: el
  # plazo del 97.dos se predica de la cuota justificada con documento
  # rectificativo, y la caducidad del art. 100 en los demás supuestos es del
  # ticket W4-IVA-08 (ADR 022 §3).
  input deduction_period_is_open content boolean
  # Art. 97.dos: el derecho se ejerce si el documento cumple «todos y cada uno de los
  # requisitos establecidos legal y reglamentariamente» o si, siendo defectuoso, se rectifica
  # y el período está abierto:
  #   deduction_exercisable = document_meets_legal_and_regulatory_requirements
  #                           or (document_is_rectified and deduction_period_is_open)
  # El plazo del segundo inciso solo alcanza a la cuota «cuyo ejercicio se justifique
  # mediante un documento rectificativo»: un documento conforme no necesita rectificación y
  # deduce sin leer `deduction_period_is_open` (ADR 022 §3.3 y ADR 026 §4.1).
  # `deductible_amount` es el techo del art. 97.tres sobre lo reclamado y no se condiciona al
  # derecho: el precepto limita la cuantía, y el llamador que compone las dos salidas no
  # deduce nada cuando el derecho no se ejerce (ADR 022 §3.1 y ADR 026 §4.2).
  internal limit_of_the_deductible_quota content money
  output deduction_exercisable content boolean
  output deductible_amount content money

declaration enumeration IvaDeductionAccrualRule:
  # Art. 98, apartados uno y tres a cinco
  -- GeneralRule
  -- OccasionalDeliveryOfNewTransportMeans
  -- ArtObjectsAntiquesAndCollectibles
  -- TravelAgencyServicesNotUnderTheSpecialRegime

declaration scope IvaDeductionAccrual:
  # Art. 98.uno y 98.tres a 98.cinco: fecha de nacimiento del derecho a deducir.
  input accrual_rule content IvaDeductionAccrualRule
  input operation_accrual_date content date
  input delivery_date content date
  # Art. 98.cuatro: devengo del impuesto correspondiente a las entregas de los
  # objetos de arte, antigüedades y objetos de colección adquiridos, que es un
  # devengo de operación distinto del general del 98.uno (ADR 022 §3).
  input art_objects_delivery_accrual_date content date
  input travel_agency_operation_accrual_date content date
  output deduction_right_accrual_date content date
```

## Artículo 97. Requisitos formales de la deducción.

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

- <small>Se modidfica el apartado 1.4º por el art. 79.9 de la Ley 39/2010, de 22 de diciembre. [Ref. BOE-A-2010-19703](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-19703).</small>

- <small>Se modifica el apartado 1.3º por el art. 5.7 de la Ley 4/2008, de 23 de diciembre. [Ref. BOE-A-2008-20802](https://www.boe.es/buscar/doc.php?id=BOE-A-2008-20802).</small>

- <small>Se modifica el apartado 1 por el art. 7.1.5 de la Ley 62/2003, de 30 de diciembre. [Ref. BOE-A-2003-23936](https://www.boe.es/buscar/doc.php?id=BOE-A-2003-23936).</small>

- <small>Se modifica por el art. 4.14 de la Ley 53/2002, de 30 de diciembre. [Ref. BOE-A-2002-25412](https://www.boe.es/buscar/doc.php?id=BOE-A-2002-25412).</small>

- <small>Redactado el apartado 4 conforme a la correción de errores publicada en BOE núm. 33, de 8 de febrero de 1993. [Ref. BOE-A-1993-3297](https://www.boe.es/buscar/doc.php?id=BOE-A-1993-3297)</small>

El precepto tiene cuatro apartados con tres efectos distintos. El apartado uno enumera los documentos
que justifican el derecho y poseerlos es la condición para ejercitarlo; el apartado dos resuelve qué
ocurre cuando el documento no cumple todos los requisitos y cuándo puede ejercerse la cuota de un
documento rectificativo; el apartado tres pone un techo a la cuantía y el apartado cuatro reparte ese
techo entre varios adquirentes en común. Por eso el `scope` publica dos salidas separadas —el derecho
y su techo— y no una sola (notas 1 y 2).

```catala
scope IvaDeductionFormalRequirements:
  # Contrato del llamador (art. 97.uno, párrafo primero): «Sólo podrán ejercitar el derecho a la
  # deducción los empresarios o profesionales que estén en posesión del documento justificativo de
  # su derecho». La posesión se acredita declarando la clase, que es siempre una de las cinco.
  # -- supporting_document_class: documento justificativo del derecho de los números 1.º a 5.º.
  # Contrato del llamador (art. 97.dos, primer inciso): «Los documentos anteriores que no cumplan
  # todos y cada uno de los requisitos establecidos legal y reglamentariamente».
  # -- document_meets_legal_and_regulatory_requirements: el documento cumple todos los requisitos
  #    legales y reglamentarios, los de la factura y los de la declaración-liquidación del
  #    art. 164.uno.6.º que exigen los números 2.º y 4.º del apartado uno (nota 7).
  # Contrato del llamador (art. 97.dos, primer inciso): «salvo que se produzca la correspondiente
  # rectificación de los mismos».
  # -- document_is_rectified: se ha producido la rectificación del documento defectuoso.
  # Contrato del llamador (art. 97.tres): «la cuota tributaria expresa y separadamente consignada
  # que haya sido repercutida o, en su caso, satisfecha según el documento justificativo».
  # -- quota_expressly_and_separately_stated: cuota consignada en el documento.
  # Contrato del llamador (art. 97.tres): la cuantía que el sujeto pasivo pretende deducir.
  # -- requested_deduction_amount: importe reclamado.
  # Contrato del llamador (art. 97.cuatro): «Tratándose de bienes o servicios adquiridos en común
  # por varias personas».
  # -- goods_acquired_in_common_by_several_persons: la adquisición es en común.
  # Contrato del llamador (art. 97.cuatro): «la porción de base imponible y cuota repercutida a
  # cada uno de los destinatarios», como fracción en [0, 1].
  # -- share_of_base_and_quota_stated_in_invoice: porción consignada en la factura.
  # Contrato del llamador (art. 97.dos, segundo inciso, con el art. 100): «siempre que no haya
  # transcurrido el plazo al que hace referencia el artículo 100 de esta Ley».
  # -- deduction_period_is_open: el período en que se recibe el documento rectificativo o los
  #    siguientes está abierto.

  # Art. 97.dos: «no justificarán el derecho a la deducción, salvo que se produzca la
  # correspondiente rectificación de los mismos», y el plazo solo alcanza a «las cuotas cuyo
  # ejercicio se justifique mediante un documento rectificativo». La disyunción deja el plazo
  # fuera del documento conforme (nota 1): el segundo término es el único que lee
  # `deduction_period_is_open`.
  definition deduction_exercisable equals
    document_meets_legal_and_regulatory_requirements
      or (document_is_rectified and deduction_period_is_open)

  # Art. 97.cuatro: «cada uno de los adquirentes podrá efectuar la deducción, en su caso, de la
  # parte proporcional correspondiente», que es la porción de cuota repercutida consignada en la
  # factura. El producto se compone en `decimal`, con la porción acotada en [0, 1], y se convierte
  # a `money` una sola vez (notas 3, 4 y 5). Sin adquisición en común manda la cuota consignada del
  # art. 97.tres (nota 6).
  definition limit_of_the_deductible_quota equals
    if goods_acquired_in_common_by_several_persons then
      $1.00
        * ((decimal of quota_expressly_and_separately_stated)
            * (Decimal.max of
                (0.0,
                  Decimal.min of (1.0, share_of_base_and_quota_stated_in_invoice))))
    else quota_expressly_and_separately_stated

  # Art. 97.tres: «En ningún caso será admisible el derecho a deducir en cuantía superior a la
  # cuota tributaria expresa y separadamente consignada». El mínimo se compara en `money`, sin
  # operación intermedia, y la deducción en cuota se acota en `$0` (notas 4 y 6). El techo no se
  # condiciona al derecho (nota 2).
  definition deductible_amount equals
    Money.max of $0,
      (Money.min of (requested_deduction_amount, limit_of_the_deductible_quota))
```

## Artículo 98. Nacimiento del derecho a deducir.

###### Artículo 98. Nacimiento del derecho a deducir.

Uno. El derecho a la deducción nace en el momento en que se devengan las cuotas deducibles, salvo en los casos previstos en los apartados siguientes.

Dos. **(Derogado)**

Tres. En las entregas de medios de transporte nuevos, realizadas ocasionalmente por las personas a que se refiere el artículo 5, apartado uno, letra e) de esta Ley, el derecho a la deducción nace en el momento de efectuar la correspondiente entrega.

Cuatro. El derecho a la deducción de las cuotas soportadas o satisfechas con ocasión de la adquisición o importación de los objetos de arte, antigüedades y objetos de colección a que se refiere el artículo 135, apartado dos, de esta Ley, nace en el momento en que se devengue el impuesto correspondiente a las entregas de dichos bienes.

Cinco. El derecho a la deducción de las cuotas soportadas o satisfechas con ocasión de la adquisición o importación de los bienes y servicios que, efectuadas para la realización del viaje, redunden directamente en beneficio del viajero que se citan en el artículo 146 de esta Ley y se destinen a la realización de una operación respecto de la que no resulte aplicable el régimen especial de las agencias de viajes, en virtud de lo previsto en el artículo 147 de la misma, nacerá en el momento en el que se devengue el Impuesto correspondiente a dicha operación.

- <small>Se añade el apartado 5 por el art. 1.24 de la Ley 28/2014, de 27 de noviembre. [Ref. BOE-A-2014-12329](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12329).</small>

- <small>Se deroga el apartado 2 por la disposición final 7.2 de la Ley 51/2007, de 26 de diciembre. [Ref. BOE-A-2007-22295](https://www.boe.es/buscar/doc.php?id=BOE-A-2007-22295).</small>

- <small>Se modifica el apartado 2 y se añade el apartado 4 por el art. 15.1 de la Ley 42/1994, de 30 de diciembre. [Ref. BOE-A-1994-28968](https://www.boe.es/buscar/doc.php?id=BOE-A-1994-28968).</small>

El precepto no calcula ninguna fecha: nombra el hecho cuyo devengo la determina. El apartado uno fija
la regla general —el devengo de las cuotas deducibles— y los apartados tres a cinco la desplazan en
tres supuestos, cada uno con su propia fecha. El apartado dos está derogado y no se modela (nota 8).

```catala
scope IvaDeductionAccrual:
  # Contrato del llamador (art. 98.uno y 98.tres a 98.cinco): la regla de devengo que el supuesto
  # activa, que la declara quien conoce la operación.
  # -- accrual_rule: regla de nacimiento aplicable.
  # Contrato del llamador (art. 98.uno): «el momento en que se devengan las cuotas deducibles».
  # -- operation_accrual_date: fecha de devengo de la operación.
  # Contrato del llamador (art. 98.tres): «el momento de efectuar la correspondiente entrega».
  # -- delivery_date: fecha de la entrega ocasional de medios de transporte nuevos.
  # Contrato del llamador (art. 98.cuatro): «el momento en que se devengue el impuesto
  # correspondiente a las entregas de dichos bienes».
  # -- art_objects_delivery_accrual_date: devengo de las entregas de los objetos de arte,
  #    antigüedades y objetos de colección adquiridos.
  # Contrato del llamador (art. 98.cinco): «el momento en el que se devengue el Impuesto
  # correspondiente a dicha operación».
  # -- travel_agency_operation_accrual_date: devengo de la operación de la agencia de viajes.

  # Art. 98.uno y 98.tres a 98.cinco: la fecha del nacimiento es la del devengo que cada supuesto
  # nombra, y el módulo solo elige cuál (nota 8).
  definition deduction_right_accrual_date equals
    match accrual_rule with pattern
    -- GeneralRule: operation_accrual_date
    -- OccasionalDeliveryOfNewTransportMeans: delivery_date
    -- ArtObjectsAntiquesAndCollectibles: art_objects_delivery_accrual_date
    -- TravelAgencyServicesNotUnderTheSpecialRegime:
         travel_agency_operation_accrual_date
```

## Artículo 100. Caducidad del derecho a la deducción.

###### Artículo 100. Caducidad del derecho a la deducción.

El derecho a la deducción caduca cuando el titular no lo hubiera ejercitado en los plazos y cuantías señalados en el artículo 99 de esta Ley.

No obstante, en los casos en que la procedencia del derecho a deducir o la cuantía de la deducción esté pendiente de la resolución de una controversia en vía administrativa o jurisdiccional, el derecho a la deducción caducará cuando hubiesen transcurrido cuatro años desde la fecha en que la resolución o sentencia sean firmes.

- <small>Se modifica el párrafo 2 por el art. 6.6 de la Ley 55/1999, de 29 de diciembre. [Ref. BOE-A-1999-24786](https://www.boe.es/buscar/doc.php?id=BOE-A-1999-24786).</small>

El art. 97.dos remite al plazo de este artículo, pero su cómputo —los plazos y cuantías del art. 99 y
los cuatro años desde la firmeza de la resolución— es el objeto del ticket `W4-IVA-08` (nota 9). Este
módulo recibe el plazo ya resuelto en `deduction_period_is_open` y no lo recalcula: el art. 100 no
contiene ninguna magnitud propia de los arts. 97 y 98 que publicar aquí.
