> Module Madrid_ip_minimum

# Mínimo autonómico de Madrid

## CCAA_MADRID (BOCM-m-2010-90068)

###### Artículo 19. Mínimo exento.

De acuerdo con lo dispuesto en el artículo 28 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, el mínimo exento en el Impuesto sobre el Patrimonio se fija en 700.000 euros.

## Alcance técnico

Importe autonómico fijo en euros del artículo completo. Sin entradas. La liquidación estatal se realiza en otro módulo. Para money usa la sintaxis Catala $1,234.00.

```catala-metadata
declaration scope MadridIpMinimum:
  output regional_minimum_amount content money
```

```catala
scope MadridIpMinimum:
  definition regional_minimum_amount equals $700,000.00
```
