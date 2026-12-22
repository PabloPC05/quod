> Module Madrid_notarial_vat_waiver

# Transmisiones con renuncia a la exención

## CCAA_MADRID (BOCM-m-2010-90068)

###### Artículo 35. Tipo de gravamen aplicable a los documentos notariales que formalicen transmisiones de inmuebles con renuncia a la exención del Impuesto sobre el Valor Añadido.

En las primeras copias de escrituras y actas notariales que documenten transmisiones de bienes inmuebles respecto de las cuales se haya renunciado a la exención contenida en el artículo 20.Dos de la Ley 37/1992, de 28 de diciembre, del Impuesto sobre el Valor Añadido, se aplicará el tipo de gravamen del 1,5 por 100.

## Alcance técnico

Entradas clasificadas externamente. first_copy indica primera copia, deed escritura, notarial_record acta notarial, real_estate_transfer transmisión de inmueble, vat_article_20_two_waived renuncia conforme al artículo mencionado. Devolver aplicabilidad y tipo en tanto por uno como optional of decimal (Present content con decimal o Absent si no aplica). No calcular cuota.

```catala-metadata
declaration scope MadridNotarialVatWaiver:
  input first_copy content boolean
  input deed content boolean
  input notarial_record content boolean
  input real_estate_transfer content boolean
  input vat_article_20_two_waived content boolean
  output applicable content boolean
  output rate content optional of decimal
```

```catala
scope MadridNotarialVatWaiver:
  definition applicable equals first_copy and (deed or notarial_record) and real_estate_transfer and vat_article_20_two_waived
  definition rate equals if applicable then Present content 0.015 else Absent
```
