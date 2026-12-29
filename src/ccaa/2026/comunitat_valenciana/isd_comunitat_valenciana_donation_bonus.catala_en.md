> Module Isd_comunitat_valenciana_donation_bonus
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W8-CV-10 · ISD 2026 · Comunitat Valenciana · donaciones · beneficio en cuota

```catala-metadata
declaration scope IsdComunitatValencianaDonationBonus:
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input accrual_date content date
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input permanent_mental_disability content boolean
  input second_or_third_degree_blood_collateral content boolean
  input declared_reduced_base content money
  input reduced_taxable_base content money
  input tax_liability content money
  input listed_relative content boolean
  input bonus_document_met content boolean
  input disability_document_met content boolean
  input prior_deductions content money
  output bonus_rate content decimal
  output regional_bonus_amount content money
  output net_tax content money
```

## CCAA_COMUNITAT_VALENCIANA 12 bis · sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:1320-1346

###### Artículo 12 bis. Bonificaciones en la cuota.

1\. Gozarán de una bonificación del 99 por 100 sobre la parte de la cuota tributaria del impuesto sobre sucesiones y donaciones que proporcionalmente corresponda a los bienes y derechos declarados por el sujeto pasivo:

a) Las adquisiciones mortis causa efectuadas por parientes del causante pertenecientes a los grupos I y II del artículo 20.2.a de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones.

b) Las adquisiciones inter vivos efectuadas por el cónyuge, padres, adoptantes, hijos o adoptados del donante. Igual bonificación resultará aplicable a los nietos y a los abuelos.

c) Las adquisiciones mortis causa e inter vivos realizadas por personas con un grado de discapacidad igual o superior al 65 por 100, o un grado de discapacidad intelectual o mental reconocido de manera permanente igual o superior al 33 por 100.

La aplicación de esta bonificación excluirá las de las letras a y b.

2\. Gozarán de una bonificación del 25 por 100 sobre la parte de la cuota tributaria del Impuesto sobre Sucesiones y Donaciones que proporcionalmente corresponda a los bienes y derechos declarados por el sujeto pasivo:

a) Las adquisiciones mortis causa efectuadas por parientes colaterales de segundo o tercer grado por consanguinidad del causante pertenecientes al grupo III del artículo 20.2.a de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones.

b) Las adquisiciones inter vivos efectuadas por los parientes colaterales consanguíneos de segundo y tercer grado del donante pertenecientes al grupo III del artículo 20.2.a de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones.

3\. A los efectos de lo dispuesto en los apartados 1 y 2, se entenderá como bienes y derechos declarados por el sujeto pasivo los que se encuentren incluidos de forma completa en una autoliquidación presentada dentro del plazo voluntario o fuera de este sin que se haya efectuado un requerimiento previo de la administración tributaria en los términos a los que se refiere el apartado 1 del artículo 27 de la Ley 58/2003, de 17 de diciembre, general tributaria.

Para determinar la proporción de la cuota tributaria que corresponde a los bienes declarados por el sujeto pasivo se tendrá en cuenta la relación entre aquella base liquidable que correspondería a los bienes y derechos declarados por el sujeto pasivo y la base liquidable que corresponda a la totalidad de los adquiridos.

4\. En las adquisiciones inter vivos, para la aplicación de las anteriores bonificaciones se exigirá, además, que la adquisición se efectúe en documento público, o que se formalice de este modo dentro del plazo de declaración del impuesto.

No obstante, en las donaciones dinerarias o de medios de transporte inscritos o matriculados en el Registro Nacional de Vehículos de la Dirección General de Tráfico, destinados exclusivamente a uso particular, cuando el valor de lo donado, en la misma o distintas entregas entre el mismo donante y donatario realizadas dentro de los tres años anteriores a la fecha de devengo, no exceda de 4.000 euros o su valor en divisas equivalente, y siempre que la validez o eficacia del negocio jurídico no exija lo contrario, podrá suplirse el instrumento público mediante la aportación de documentos firmados digitalmente a través de un servicio de confianza cualificado de los previstos en el Reglamento (UE) 910/2014, del Parlamento Europeo y del Consejo, de 23 de julio de 2014, relativo a la identificación electrónica y los servicios de confianza para las transacciones electrónicas en el mercado interior.

En todo caso, cuando los bienes donados consistan en metálico o en cualquiera de los contemplados en el artículo 12 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, la bonificación solo resultará aplicable cuando el origen de los fondos esté debidamente justificado, siempre que, además, en el documento en el que se formalice la operación se haya manifestado el origen de dichos fondos y se identifiquen los medios efectivos en virtud de los cuales se produzca la entrega de lo donado.

## Hasta el 10 de agosto de 2026 · ADR 082

sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.pre-2026-08-11.md · 3b8962d8c79947f3962291150da88984d730bbf0

### Líneas 1258–1274

###### Artículo 12 bis. Bonificaciones en la cuota.

1\. Gozarán de una bonificación del 99 por cien sobre la parte de la cuota tributaria del impuesto sobre sucesiones y donaciones que proporcionalmente corresponda a los bienes y derechos declarados por el sujeto pasivo:

a) Las adquisiciones *mortis causa* efectuadas por parientes del causante pertenecientes a los grupos I y II del artículo 20.2.*a* de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones.

b) Las adquisiciones *inter vivos* efectuadas por el cónyuge, padres, adoptantes, hijos o adoptados del donante. Igual bonificación resultará aplicable a los nietos y a los abuelos. Para la aplicación de esta bonificación se exigirá que la adquisición se efectúe en documento público, o que se formalice de este modo dentro del plazo de declaración del impuesto.

Además, cuando los bienes donados consistan en metálico o en cualquiera de los contemplados en el artículo 12 de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio, deberá justificarse la procedencia de los bienes que el donante transmite y los medios efectivos en virtud de los cuales se produzca la entrega de lo donado en el documento público, o mediante la aportación de contratos firmados digitalmente a través de un servicio de confianza cualificado de los previstos en el Reglamento (UE) 910/2014, del Parlamento Europeo y del Consejo, de 23 de julio de 2014, relativo a la identificación electrónica y los servicios de confianza para las transacciones electrónicas en el mercado interior, debiéndose, en este último supuesto, efectuar manifestación del origen de dichos fondos en el documento público en que se formalice la transmisión.

c) Las adquisiciones mortis causa e inter vivos realizadas por personas con un grado de discapacidad igual o superior al 65 %, o un grado de discapacidad intelectual o mental reconocido de manera permanente igual o superior al 33 %.

La aplicación de esta bonificación excluirá las de las letras a y b.

2\. A los efectos de lo dispuesto en los apartados 1 y 2, se entenderá como bienes y derechos declarados por el sujeto pasivo los que se encuentren incluidos de forma completa en una autoliquidación presentada dentro del plazo voluntario o fuera de este sin que se haya efectuado un requerimiento previo de la administración tributaria en los términos a los que se refiere el apartado 1 del artículo 27 de la Ley 58/2003, de 17 de diciembre, general tributaria.

Para determinar la proporción de la cuota tributaria que corresponde a los bienes declarados por el sujeto pasivo, se tendrá en cuenta la relación entre aquella base liquidable que correspondería a los bienes y derechos declarados por el sujeto pasivo y la base liquidable que corresponda a la totalidad de los adquiridos.

### Líneas 1280–1302

```markdown
> 1. Gozarán de una bonificación del 99 por cien sobre la parte de la cuota tributaria del impuesto sobre sucesiones y donaciones que proporcionalmente corresponda a los bienes y derechos declarados por el sujeto pasivo:

> a) Las adquisiciones *mortis causa* efectuadas por parientes del causante pertenecientes a los grupos I y II del artículo 20.2.a de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones.

> b) Las adquisiciones *inter vivos* efectuadas por el cónyuge, padres, adoptantes, hijos o adoptados del donante. Igual bonificación resultará aplicable a los nietos y a los abuelos. Para la aplicación de esta bonificación se exigirá que la adquisición se efectúe en documento público, o que se formalice de este modo dentro del plazo de declaración del impuesto.

> Además, cuando los bienes donados consistan en metálico o en cualquiera de los contemplados en el artículo 12 de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio, deberá justificarse la procedencia de los bienes que el donante transmite y los medios efectivos en virtud de los cuales se produzca la entrega de lo donado en el documento público, o mediante la aportación de contratos firmados digitalmente a través de un servicio de confianza cualificado de los previstos en el Reglamento (UE) 910/2014, del Parlamento Europeo y del Consejo, de 23 de julio de 2014, relativo a la identificación electrónica y los servicios de confianza para las transacciones electrónicas en el mercado interior, debiéndose, en este último supuesto, efectuar manifestación del origen de dichos fondos en el documento público en que se formalice la transmisión.

> c) Las adquisiciones mortis causa e inter vivos realizadas por personas con un grado de discapacidad igual o superior al 65 %, o un grado de discapacidad intelectual o mental reconocido de manera permanente igual o superior al 33 %.

> La aplicación de esta bonificación excluirá las de las letras a y b.

> 2. Gozarán de una bonificación del 25 por ciento sobre la parte de la cuota tributaria del impuesto sobre sucesiones y donaciones que proporcionalmente corresponda a los bienes y derechos declarados por el sujeto pasivo:

> a) Las adquisiciones *mortis causa* efectuadas por parientes colaterales de segundo o tercer grado por consanguinidad del causante pertenecientes al grupo III del artículo 20.2.a de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones.

> b) Las adquisiciones *inter vivos* efectuadas por los parientes colaterales consanguíneos de segundo y tercer grado del donante pertenecientes al grupo III del artículo 20.2.a de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones. Para la aplicación de esta bonificación se exigirá que la adquisición se efectúe en documento público, o que se formalice de este modo dentro del plazo de declaración del impuesto.

> Además, cuando los bienes donados consistan en metálico o en cualquiera de los contemplados en el artículo 12 de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio, deberá justificarse la procedencia de los bienes que el donante transmite y los medios efectivos en virtud de los cuales se produzca la entrega de lo donado en el documento público, o mediante la aportación de contratos firmados digitalmente a través de un servicio de confianza cualificado de los previstos en el Reglamento (UE) 910/2014, del Parlamento Europeo y del Consejo, de 23 de julio de 2014, relativo a la identificación electrónica y los servicios de confianza para las transacciones electrónicas en el mercado interior, debiéndose, en este último supuesto, efectuar manifestación del origen de dichos fondos en el documento público en que se formalice la transmisión.

> 3. A los efectos de lo dispuesto en los apartados 1 y 2, se entenderá como bienes y derechos declarados por el sujeto pasivo los que se encuentren incluidos de forma completa en una autoliquidación presentada dentro del plazo voluntario o fuera de este sin que se haya efectuado un requerimiento previo de la administración tributaria en los términos a los que se refiere el apartado 1 del artículo 27 de la Ley 58/2003, de 17 de diciembre, general tributaria.

> Para determinar la proporción de la cuota tributaria que corresponde a los bienes declarados por el sujeto pasivo se tendrá en cuenta la relación entre aquella base liquidable que correspondería a los bienes y derechos declarados por el sujeto pasivo y la base liquidable que corresponda a la totalidad de los adquiridos.
```

## W8-CV-10 · ADR 082

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

declaration declared_share content decimal
  depends on declared content money, total content money
  equals if total <= $0.00 then 0.0 else (decimal of declared) / (decimal of total)

scope IsdComunitatValencianaDonationBonus:
  assertion accrual_date >= |2026-01-01| and accrual_date <= |2026-12-31|
  assertion declared_reduced_base >= $0.00 and declared_reduced_base <= reduced_taxable_base

  label kinship
  definition bonus_rate equals
    if listed_relative and bonus_document_met then 99%
    else if accrual_date >= |2026-06-01| and relationship_group = GroupIII
      and second_or_third_degree_blood_collateral and bonus_document_met then 25%
    else 0%

  exception kinship
  definition bonus_rate
  under condition (taxpayer_disability_level = AtLeast65 or permanent_mental_disability)
    and disability_document_met
  consequence equals 99%

  definition regional_bonus_amount equals
    let balance equals Decimal.max of 0.0, ((decimal of tax_liability) - (positive of prior_deductions)) in
    $1 * (balance * bonus_rate * (declared_share of declared_reduced_base, reduced_taxable_base))

  definition net_tax equals
    let balance equals Decimal.max of 0.0, ((decimal of tax_liability) - (positive of prior_deductions)) in
    $1 * (balance * (1.0 - bonus_rate * (declared_share of declared_reduced_base, reduced_taxable_base)))
```
