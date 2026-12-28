> Module Alava_gross_tax

```catala-metadata
declaration scope AlavaGrossTax:
  # Art. 74. Minoraciones del art. 77 exclusivamente sobre la cuota general.
  input general_gross_tax content money
  input savings_gross_tax content money
  input business_tax_reduction content money
  input listed_securities_special_levy content money
  input habitual_residence_in_rural_area content boolean
  input rural_area_population content integer
  output general_tax_reduction content money
  output rural_tax_reduction content money
  output gross_tax_after_reduction content money
  output gross_tax content money
```

## NF-33-2013 · 2313-2321

Artículo 74. Concepto de cuota íntegra.

Con carácter general, la cuota íntegra será la suma de las siguientes cantidades:

- La resultante de aplicar la escala de gravamen del apartado 1 del artículo siguiente a la base liquidable general. Este importe se reducirá conforme a lo previsto en el artículo 77 de esta Norma Foral y en ningún caso podrá resultar negativo.

- La resultante de aplicar la escala de gravamen a que se refiere el apartado 1 del artículo 76 a la base liquidable del ahorro.

- La resultante, cuando proceda, de aplicar lo dispuesto en la Disposición Adicional Vigésima.

## NF-33-2013 · 2381-2387

Artículo 77. (9) (16) (23) (28) (29) (32) (34) Minoración general de cuota y minoración por residencia en núcleos o zonas en riesgo de despoblación.

1. (24) (28) (29) (34) (37) Las y los contribuyentes aplicarán una minoración de cuota de 1.615,00 euros por cada autoliquidación, conforme a lo previsto en el artículo 74 de esta Norma Foral.

2. (28) (29) (34) Las y los contribuyentes que tengan su residencia habitual en las zonas o núcleos rurales con población igual o menor a 500 habitantes aplicarán, además de la minoración a que se refiere el apartado anterior, otra minoración de la cuota en concepto de residencia en núcleos o zonas en riesgo de despoblación de 200,00 euros por cada autoliquidación.

3. (28) (29) (32) (34)

## W2-VI-09 · Minoraciones y cuota íntegra

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

scope AlavaGrossTax:
  definition general_tax_reduction equals $1,615
  definition rural_tax_reduction equals
    if habitual_residence_in_rural_area and rural_area_population <= 500 then $200 else $0
  definition gross_tax_after_reduction equals
    $1 * (Decimal.max of 0.0, ((decimal of general_gross_tax)
      - (decimal of general_tax_reduction) - (decimal of rural_tax_reduction)))
  definition gross_tax equals
    $1 * (Decimal.max of 0.0, ((decimal of gross_tax_after_reduction)
      + (positive of savings_gross_tax) + (positive of listed_securities_special_levy)
      - (positive of business_tax_reduction)))
```
