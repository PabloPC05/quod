> Module Lirpf_estimated_income_criterion

# Criterio para rentas estimadas

## LIRPF_35_2006 (BOE-A-2006-20764)

###### Artículo 40. Estimación de rentas.

1\. La valoración de las rentas estimadas a que se refiere el artículo 6.5 de esta Ley se efectuará por el valor normal en el mercado. Se entenderá por éste la contraprestación que se acordaría entre sujetos independientes, salvo prueba en contrario.

2\. Si se trata de préstamos y operaciones de captación o utilización de capitales ajenos en general, se entenderá por valor normal en el mercado el tipo de interés legal del dinero que se halle en vigor el último día del período impositivo.

## Alcance técnico

Solo la selección del criterio del apartado segundo. within_article_6_5 indica inclusión previa según el artículo 6.5. loan, capital_raising y use_of_borrowed_capital son clasificaciones externas de préstamo, captación y utilización de capitales ajenos. Devolver si procede el interés legal al final del período. No valorar la renta ni determinar el interés.

```catala-metadata
declaration scope LirpfEstimatedIncomeCriterion:
  input within_article_6_5 content boolean
  input loan content boolean
  input capital_raising content boolean
  input use_of_borrowed_capital content boolean
  output use_period_end_legal_rate content boolean
```

```catala
scope LirpfEstimatedIncomeCriterion:
  definition use_period_end_legal_rate equals
    within_article_6_5 and (loan or capital_raising or use_of_borrowed_capital)
```
