> Module Galicia_ip_minimum

# Mínimo autonómico de Galicia

## CCAA_GALICIA (BOE-A-2011-18161)

###### Artículo 13. Mínimo exento.

El mínimo exento en el impuesto sobre el patrimonio se establece en 700.000 euros.

## Alcance técnico

Importe autonómico fijo en euros del artículo completo. Sin entradas. La liquidación estatal se realiza en otro módulo. Para money usa la sintaxis Catala $1,234.00.

```catala-metadata
declaration scope GaliciaIpMinimum:
  output regional_minimum_amount content money
```

```catala
scope GaliciaIpMinimum:
  definition regional_minimum_amount equals $700,000.00
```
