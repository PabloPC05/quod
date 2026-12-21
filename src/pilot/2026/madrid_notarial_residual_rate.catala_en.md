> Module Madrid_notarial_residual_rate

# Tipo residual de documentos notariales

## CCAA_MADRID (BOCM-m-2010-90068)

###### Artículo 36. Tipo de gravamen aplicable a otros documentos notariales.

Se aplicará el tipo del 0,75 por 100 en las primeras copias de escrituras y actas notariales que documenten actos o contratos distintos de los recogidos en los artículos anteriores de esta Subsección.

## Alcance técnico

Determinar aplicabilidad y tipo en tanto por uno. deed y notarial_record identifican escrituras y actas. covered_by_previous_article es la clasificación externa según los artículos anteriores de la subsección. Usar optional of decimal (Present content con decimal o Absent si no aplica). No calcular cuota.

```catala-metadata
declaration scope MadridNotarialResidualRate:
  input first_copy content boolean
  input deed content boolean
  input notarial_record content boolean
  input covered_by_previous_article content boolean
  output applicable content boolean
  output rate content optional of decimal
```

```catala
scope MadridNotarialResidualRate:
  definition applicable equals
    first_copy and (deed or notarial_record) and not covered_by_previous_article

  definition rate equals
    if applicable then Present content 0.0075 else Absent
```
