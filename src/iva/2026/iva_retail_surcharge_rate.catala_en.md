> Module Iva_retail_surcharge_rate

###### Artículo 161. Tipos.

Los tipos del recargo de equivalencia serán los siguientes:

1.º Con carácter general, el 5,2 por ciento.

2.º Para las entregas de bienes a las que resulte aplicable el tipo impositivo establecido en el artículo 91, apartado uno de esta Ley, el 1,4 por ciento.

3.º Para las entregas de bienes a las que sea aplicable el tipo impositivo previsto en el artículo 91, apartado dos de esta Ley, el 0,50 por ciento.

4.º Para las entregas de bienes objeto del Impuesto Especial sobre las Labores del Tabaco, el 1,75 por ciento.

    > Téngase en cuenta que esta última actualización del artículo surte efectos desde el 1 de septiembre de 2012.

    > <small>Se modifica, con efectos desde el 1 de septiembre de 2012, por el art. 23.5 del Real Decreto-ley 20/2012, de 13 de julio. [Ref. BOE-A-2012-9364](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-9364).</small>

    > <small>Se modifica por el art. 10.15 de la Ley 13/1996, de 30 de diciembre. [Ref. BOE-A-1996-29117](https://www.boe.es/buscar/doc.php?id=BOE-A-1996-29117)</small>

###### Artículo 162. Liquidación e ingreso.

La liquidación y el ingreso del recargo de equivalencia se efectuarán conjuntamente con el Impuesto sobre el Valor Añadido y ajustándose a la mismas normas establecidas para la exacción de dicho impuesto.

###### Artículo 90. Tipo impositivo general.

Uno. El Impuesto se exigirá al tipo del 21 por ciento, salvo lo dispuesto en el artículo siguiente.

    > **Atención:** esta última actualización del apartado 1 surte efectos desde el 1 de septiembre de 2012.

    > <small>Se modifica el apartado 1, con efectos desde el 1 de enero de 1995, por el art. 78.1 de la Ley 41/1994, de 30 de diciembre. [Ref. BOE-A-1994-28967](https://www.boe.es/buscar/doc.php?id=BOE-A-1994-28967)</small>

###### Artículo 91. Tipos impositivos reducidos.

```catala-metadata
declaration enumeration IvaRetailSurchargeRateClass:
  # Art. 161: tipos del recargo de equivalencia.
  -- General
  -- GoodsUnderTheArticle91OneRate
  -- GoodsUnderTheArticle91TwoRate
  -- ManufacturedTobacco

declaration scope IvaRetailSurchargeRate:
  # Art. 161: tipo del recargo aplicable a la operación.
  input rate_class content IvaRetailSurchargeRateClass
  output surcharge_rate content decimal

declaration scope IvaRetailSurchargeAmount:
  # Arts. 161 y 162: cuota del recargo repercutida y liquidada con el Impuesto.
  input rate_class content IvaRetailSurchargeRateClass
  input vat_taxable_base_of_the_operation content money
  internal applicable_surcharge_rate content decimal
  output surcharge_amount content money
```

```catala
scope IvaRetailSurchargeRate:
  definition surcharge_rate equals
    match rate_class with pattern
    -- General: 0.0520
    -- GoodsUnderTheArticle91OneRate: 0.0140
    -- GoodsUnderTheArticle91TwoRate: 0.0050
    -- ManufacturedTobacco: 0.0175

scope IvaRetailSurchargeAmount:
  definition applicable_surcharge_rate equals
    match rate_class with pattern
    -- General: 0.0520
    -- GoodsUnderTheArticle91OneRate: 0.0140
    -- GoodsUnderTheArticle91TwoRate: 0.0050
    -- ManufacturedTobacco: 0.0175
  definition surcharge_amount equals
    vat_taxable_base_of_the_operation * applicable_surcharge_rate
```
