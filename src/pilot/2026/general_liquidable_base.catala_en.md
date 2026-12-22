> Module General_liquidable_base

# GeneralLiquidableBase

## LGT_58_2003 (BOE-A-2003-23186)

###### Artículo 54. Base liquidable.

La base liquidable es la magnitud resultante de practicar, en su caso, en la base imponible las reducciones establecidas en la ley.

## Alcance técnico

Para magnitudes monetarias. reductions es el total de reducciones legalmente practicables ya limitado según el tributo, cero si no hay. No aplicar topes adicionales. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno.

```catala-metadata
declaration scope GeneralLiquidableBase:
  input taxable_base content money
  input reductions content money
  output liquidable_base content money
```

```catala
scope GeneralLiquidableBase:
  definition liquidable_base equals taxable_base - reductions
```
