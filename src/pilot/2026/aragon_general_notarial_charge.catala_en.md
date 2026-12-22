> Module Aragon_general_notarial_charge

# AragonGeneralNotarialCharge

## CCAA_ARAGON (BOA-d-2005-90006)

###### Artículo 122-1. Tipo impositivo general aplicable a los documentos notariales.

1\. La cuota tributaria se obtendrá aplicando sobre la base liquidable el tipo general del 1,5 por 100 en las primeras copias de escrituras y actas notariales sujetas como “Documentos notariales”.

2\. Lo dispuesto en el apartado anterior se entenderá sin perjuicio de los tipos impositivos que para determinadas operaciones puedan existir en el ordenamiento aragonés.

## Alcance técnico

deed escritura, notarial_record acta, subject_to_ajd sujeción como documento notarial y special_rate prioridad de otro tipo aplicable. Calcular la cuota del artículo sobre la base indicada. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope AragonGeneralNotarialCharge:
  input first_copy content boolean
  input deed content boolean
  input notarial_record content boolean
  input subject_to_ajd content boolean
  input special_rate content boolean
  input liquidable_base content money
  output applicable content boolean
  output tax_charge content money
```

```catala
scope AragonGeneralNotarialCharge:
  definition applicable equals
    first_copy and (deed or notarial_record) and subject_to_ajd and not special_rate

  definition tax_charge equals
    if applicable then liquidable_base * 0.015 else $0.00
```
