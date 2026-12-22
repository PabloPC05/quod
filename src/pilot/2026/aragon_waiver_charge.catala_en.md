> Module Aragon_waiver_charge

# AragonWaiverCharge

## CCAA_ARAGON (BOA-d-2005-90006)

###### Artículo 122-2. Tipo impositivo de determinadas operaciones inmobiliarias en función del cumplimiento de ciertos requisitos.

La cuota tributaria se obtendrá aplicando sobre la base imponible el tipo del 2 por 100 en las primeras copias de escrituras que documenten transmisiones de bienes inmuebles en las que se haya procedido a renunciar a la exención en el Impuesto sobre el Valor Añadido conforme a lo dispuesto en el artículo 20, apartado dos, de la Ley 37/1992, de 28 de diciembre, del Impuesto sobre el Valor Añadido.

## Alcance técnico

deed es escritura y vat_article_20_two_waived la renuncia específica del artículo 20.Dos. Calcular la cuota del artículo sobre la base indicada. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope AragonWaiverCharge:
  input first_copy content boolean
  input deed content boolean
  input real_estate_transfer content boolean
  input vat_article_20_two_waived content boolean
  input taxable_base content money
  output applicable content boolean
  output tax_charge content money
```

```catala
scope AragonWaiverCharge:
  definition applicable equals
    first_copy and deed and real_estate_transfer and vat_article_20_two_waived

  definition tax_charge equals
    if applicable then taxable_base * 0.02 else $0.00
```
