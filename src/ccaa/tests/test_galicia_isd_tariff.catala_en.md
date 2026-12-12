> Using Galicia_isd_tariff
> Using Isd_state_tariff_and_tax
> Using Fiscal_math

# Tests de frontera — `Galicia_isd_tariff` (W5-ISD-GA-05, art. 9 del Decreto Legislativo 1/2011 de Galicia)

Cubre las tres tablas del art. 9 —la letra a) para los grupos I y II sin escritura pública, la letra b)
para los grupos I y II con escritura pública y la letra c) para los grupos III y IV—, la elección entre
ellas a partir de `relationship_group` y `donation_formalized_in_public_deed`, y la cuota íntegra que
resulta de aplicar la tabla elegida a la base liquidable.

Umbrales: los límites de tramo del texto fijado en `sources/ccaa/2026/galicia/BOE-A-2011-18161.md`
(letra a: `$0`, `$50,000.00`, `$125,000.00`, `$300,000.00`, `$800,000.00` y `$1,600,000.00`; letra b:
`$0`, `$200,000.00` y `$600,000.00`; letra c: `$0`, `$7,993.46`, `$15,980.91`, `$23,968.36`,
`$31,955.81`, `$39,943.26`, `$47,930.72`, `$55,918.17`, `$63,905.62`, `$71,893.07`, `$79,880.52`,
`$119,757.67`, `$159,634.83`, `$239,389.13`, `$398,777.54` y `$797,555.08`), que coinciden con los del
backlog del ticket. Cada umbral `u` se prueba en `u - $0.01`, `u` y `u + $0.01`, más la base `$0` y la
base `$0.01`; en `u = $0` no se evalúa `u - $0.01` porque la base liquidable no puede ser negativa
(art. 20 de la Ley 29/1987).

Los importes esperados se calculan desde la tabla del BOE, tramo a tramo, no desde el código del
módulo: en cada límite de la letra c) son la columna «Cuota íntegra» publicada, y en los tres puntos de
una frontera el mismo importe, porque el céntimo que falta o que sobra redondea a cero en su tramo
(`src/core/fiscal_math.catala_en.md` §4). Que las dieciséis cuotas de la letra c) coincidan al céntimo
con esa columna es la prueba aritmética de que el límite pertenece al tramo inferior (`ADR 003` §1.2).

## 1. Las tres tablas del art. 9, transcritas

Cada tabla se contrasta como dato con la que publica el *scope*: una errata en un límite, en una
amplitud o en un tipo rompe el caso.

```catala
#[test]
declaration scope Test_GA_Art_9_A_Table_Transcription:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_Art_9_A_Table_Transcription:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupI
  definition result.donation_formalized_in_public_deed equals false
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $75,000.00 -- applicable_rate: 7% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $125,000.00 -- bracket_width: Present content $175,000.00 -- applicable_rate: 9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Present content $500,000.00 -- applicable_rate: 11% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $800,000.00 -- bracket_width: Present content $800,000.00 -- applicable_rate: 15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $1,600,000.00 -- bracket_width: Absent -- applicable_rate: 18% }
  ]
```

Art. 9.a), seis tramos del 5 % al 18 %. La tabla de la letra b) es la de la donación con escritura
pública, y la de la letra c) la de los grupos III y IV, con la amplitud de `$7,987.46` que el texto
gallego publica en su sexto tramo.

```catala
#[test]
declaration scope Test_GA_Art_9_B_Table_Transcription:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_Art_9_B_Table_Transcription:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals true
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $200,000.00 -- applicable_rate: 5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $200,000.00 -- bracket_width: Present content $400,000.00 -- applicable_rate: 7% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $600,000.00 -- bracket_width: Absent -- applicable_rate: 9% }
  ]
```

```catala
#[test]
declaration scope Test_GA_Art_9_C_Table_Transcription:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_Art_9_C_Table_Transcription:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $7,993.46 -- applicable_rate: 7.65% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $7,993.46 -- bracket_width: Present content $7,987.45 -- applicable_rate: 8.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $15,980.91 -- bracket_width: Present content $7,987.45 -- applicable_rate: 9.35% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $23,968.36 -- bracket_width: Present content $7,987.45 -- applicable_rate: 10.2% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $31,955.81 -- bracket_width: Present content $7,987.45 -- applicable_rate: 11.05% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $39,943.26 -- bracket_width: Present content $7,987.46 -- applicable_rate: 11.9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $47,930.72 -- bracket_width: Present content $7,987.45 -- applicable_rate: 12.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $55,918.17 -- bracket_width: Present content $7,987.45 -- applicable_rate: 13.6% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $63,905.62 -- bracket_width: Present content $7,987.45 -- applicable_rate: 14.45% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $71,893.07 -- bracket_width: Present content $7,987.45 -- applicable_rate: 15.3% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $79,880.52 -- bracket_width: Present content $39,877.15 -- applicable_rate: 16.15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $119,757.67 -- bracket_width: Present content $39,877.16 -- applicable_rate: 18.7% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $159,634.83 -- bracket_width: Present content $79,754.30 -- applicable_rate: 21.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $239,389.13 -- bracket_width: Present content $159,388.41 -- applicable_rate: 25.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $398,777.54 -- bracket_width: Present content $398,777.54 -- applicable_rate: 29.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $797,555.08 -- bracket_width: Absent -- applicable_rate: 34% }
  ]
```

## 2. El orden de aplicación

Las dos tablas de los grupos I y II se separan con la escritura pública, y por la regla final de la
letra b) su ausencia devuelve a la tarifa de la letra a). Los grupos III y IV no dependen de esa
entrada. Con base de `$200,000.00` las tres tablas dan importes distintos —`$14,500.00` la letra a),
`$10,000.00` la letra b) y `$31,640.85` la letra c)—, así que un cruce de tablas no pasa desapercibido.

```catala
#[test]
declaration scope Test_GA_Orden_Grupo_I_Con_Escritura:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_Orden_Grupo_I_Con_Escritura:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupI
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $10,000.00
```

Grupo I con escritura pública: letra b), `$200,000.00 × 5 % = $10,000.00`. Grupo II sin escritura
pública: letra a), `$50,000.00 × 5 % + $75,000.00 × 7 % + $75,000.00 × 9 % = $14,500.00`.

```catala
#[test]
declaration scope Test_GA_Orden_Grupo_II_Sin_Escritura:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_Orden_Grupo_II_Sin_Escritura:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $14,500.00
```

```catala
#[test]
declaration scope Test_GA_Orden_Grupo_III_Con_Escritura:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_Orden_Grupo_III_Con_Escritura:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $31,640.85
```

Grupo IV sin escritura pública: la letra c) es la única tabla de los grupos III y IV, con independencia
de la escritura.

```catala
#[test]
declaration scope Test_GA_Orden_Grupo_IV_Sin_Escritura:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_Orden_Grupo_IV_Sin_Escritura:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupIV
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $31,640.85
```

Con base de `$1,000,000.00` la separación entre la letra b) y la letra c) se mantiene y crece, que es
donde el error de elegir tabla se nota más.

```catala
#[test]
declaration scope Test_GA_Orden_Grupo_II_Con_Escritura_Base_Alta:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_Orden_Grupo_II_Con_Escritura_Base_Alta:
  definition result.taxable_base equals $1,000,000.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $74,000.00
```

```catala
#[test]
declaration scope Test_GA_Orden_Grupo_III_Sin_Escritura_Base_Alta:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_Orden_Grupo_III_Sin_Escritura_Base_Alta:
  definition result.taxable_base equals $1,000,000.00
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $268,122.67
```

## 3. Fronteras de la letra a) (grupos I y II sin escritura pública)

Base `$0` y base `$0.01`: el 5 % de un céntimo redondea a `$0.00`.

```catala
#[test]
declaration scope Test_GA_A_Base_0:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_A_Base_0:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_GA_A_Base_0_01:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_A_Base_0_01:
  definition result.taxable_base equals $0.01
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_GA_A_Limite_50000_menos_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_A_Limite_50000_menos_001:
  definition result.taxable_base equals $49,999.99
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $2,500.00
```

```catala
#[test]
declaration scope Test_GA_A_Limite_50000_exacto:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_A_Limite_50000_exacto:
  definition result.taxable_base equals $50,000.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $2,500.00
```

```catala
#[test]
declaration scope Test_GA_A_Limite_50000_mas_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_A_Limite_50000_mas_001:
  definition result.taxable_base equals $50,000.01
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $2,500.00
```

```catala
#[test]
declaration scope Test_GA_A_Limite_125000_menos_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_A_Limite_125000_menos_001:
  definition result.taxable_base equals $124,999.99
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $7,750.00
```

```catala
#[test]
declaration scope Test_GA_A_Limite_125000_exacto:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_A_Limite_125000_exacto:
  definition result.taxable_base equals $125,000.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $7,750.00
```

```catala
#[test]
declaration scope Test_GA_A_Limite_125000_mas_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_A_Limite_125000_mas_001:
  definition result.taxable_base equals $125,000.01
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $7,750.00
```

```catala
#[test]
declaration scope Test_GA_A_Limite_300000_menos_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_A_Limite_300000_menos_001:
  definition result.taxable_base equals $299,999.99
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $23,500.00
```

```catala
#[test]
declaration scope Test_GA_A_Limite_300000_exacto:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_A_Limite_300000_exacto:
  definition result.taxable_base equals $300,000.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $23,500.00
```

```catala
#[test]
declaration scope Test_GA_A_Limite_300000_mas_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_A_Limite_300000_mas_001:
  definition result.taxable_base equals $300,000.01
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $23,500.00
```

```catala
#[test]
declaration scope Test_GA_A_Limite_800000_menos_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_A_Limite_800000_menos_001:
  definition result.taxable_base equals $799,999.99
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $78,500.00
```

```catala
#[test]
declaration scope Test_GA_A_Limite_800000_exacto:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_A_Limite_800000_exacto:
  definition result.taxable_base equals $800,000.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $78,500.00
```

```catala
#[test]
declaration scope Test_GA_A_Limite_800000_mas_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_A_Limite_800000_mas_001:
  definition result.taxable_base equals $800,000.01
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $78,500.00
```

```catala
#[test]
declaration scope Test_GA_A_Limite_1600000_menos_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_A_Limite_1600000_menos_001:
  definition result.taxable_base equals $1,599,999.99
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $198,500.00
```

```catala
#[test]
declaration scope Test_GA_A_Limite_1600000_exacto:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_A_Limite_1600000_exacto:
  definition result.taxable_base equals $1,600,000.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $198,500.00
```

```catala
#[test]
declaration scope Test_GA_A_Limite_1600000_mas_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_A_Limite_1600000_mas_001:
  definition result.taxable_base equals $1,600,000.01
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $198,500.00
```

## 4. Fronteras de la letra b) (grupos I y II con escritura pública)

Los dos límites de la tabla de la donación: `$200,000.00` cierra el primer tramo (`$10,000.00`) y
`$600,000.00` cierra el segundo (`$38,000.00`).

```catala
#[test]
declaration scope Test_GA_B_Limite_200000_menos_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_B_Limite_200000_menos_001:
  definition result.taxable_base equals $199,999.99
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $10,000.00
```

```catala
#[test]
declaration scope Test_GA_B_Limite_200000_exacto:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_B_Limite_200000_exacto:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $10,000.00
```

```catala
#[test]
declaration scope Test_GA_B_Limite_200000_mas_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_B_Limite_200000_mas_001:
  definition result.taxable_base equals $200,000.01
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $10,000.00
```

```catala
#[test]
declaration scope Test_GA_B_Limite_600000_menos_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_B_Limite_600000_menos_001:
  definition result.taxable_base equals $599,999.99
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $38,000.00
```

```catala
#[test]
declaration scope Test_GA_B_Limite_600000_exacto:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_B_Limite_600000_exacto:
  definition result.taxable_base equals $600,000.00
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $38,000.00
```

```catala
#[test]
declaration scope Test_GA_B_Limite_600000_mas_001:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_B_Limite_600000_mas_001:
  definition result.taxable_base equals $600,000.01
  definition result.relationship_group equals GroupII
  definition result.donation_formalized_in_public_deed equals true
  assertion result.gross_tax = $38,000.00
```

## 5. La letra c) (grupos III y IV) límite a límite

Cada límite con la cuota íntegra que publica el BOE en su fila, salvo la primera, que arranca en
`$0.00`. Los dos umbrales del backlog se amplían además a `u - $0.01` y `u + $0.01`.

```catala
#[test]
declaration scope Test_GA_C_Limite_0:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_C_Limite_0:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_GA_C_Limite_7993_46:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_C_Limite_7993_46:
  definition result.taxable_base equals $7,993.46
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $611.50
```

```catala
#[test]
declaration scope Test_GA_C_Limite_15980_91:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_C_Limite_15980_91:
  definition result.taxable_base equals $15,980.91
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $1,290.43
```

```catala
#[test]
declaration scope Test_GA_C_Limite_23968_36:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_C_Limite_23968_36:
  definition result.taxable_base equals $23,968.36
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $2,037.26
```

```catala
#[test]
declaration scope Test_GA_C_Limite_31955_81:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_C_Limite_31955_81:
  definition result.taxable_base equals $31,955.81
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $2,851.98
```

```catala
#[test]
declaration scope Test_GA_C_Limite_39943_26:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_C_Limite_39943_26:
  definition result.taxable_base equals $39,943.26
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $3,734.59
```

```catala
#[test]
declaration scope Test_GA_C_Limite_47930_72:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_C_Limite_47930_72:
  definition result.taxable_base equals $47,930.72
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $4,685.10
```

```catala
#[test]
declaration scope Test_GA_C_Limite_55918_17:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_C_Limite_55918_17:
  definition result.taxable_base equals $55,918.17
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $5,703.50
```

```catala
#[test]
declaration scope Test_GA_C_Limite_63905_62:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_C_Limite_63905_62:
  definition result.taxable_base equals $63,905.62
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $6,789.79
```

```catala
#[test]
declaration scope Test_GA_C_Limite_71893_07:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_C_Limite_71893_07:
  definition result.taxable_base equals $71,893.07
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $7,943.98
```

```catala
#[test]
declaration scope Test_GA_C_Limite_79880_52:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_C_Limite_79880_52:
  definition result.taxable_base equals $79,880.52
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $9,166.06
```

```catala
#[test]
declaration scope Test_GA_C_Limite_119757_67:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_C_Limite_119757_67:
  definition result.taxable_base equals $119,757.67
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $15,606.22
```

```catala
#[test]
declaration scope Test_GA_C_Limite_159634_83:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_C_Limite_159634_83:
  definition result.taxable_base equals $159,634.83
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $23,063.25
```

```catala
#[test]
declaration scope Test_GA_C_Limite_239389_13:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_C_Limite_239389_13:
  definition result.taxable_base equals $239,389.13
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $40,011.04
```

```catala
#[test]
declaration scope Test_GA_C_Limite_398777_54:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_C_Limite_398777_54:
  definition result.taxable_base equals $398,777.54
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $80,655.08
```

```catala
#[test]
declaration scope Test_GA_C_Limite_797555_08:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_C_Limite_797555_08:
  definition result.taxable_base equals $797,555.08
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $199,291.40
```

```catala
#[test]
declaration scope Test_GA_C_Cerca_7993_46_7993_45:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_C_Cerca_7993_46_7993_45:
  definition result.taxable_base equals $7,993.45
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $611.50
```

```catala
#[test]
declaration scope Test_GA_C_Cerca_7993_46_7993_47:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_C_Cerca_7993_46_7993_47:
  definition result.taxable_base equals $7,993.47
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $611.50
```

```catala
#[test]
declaration scope Test_GA_C_Cerca_398777_54_398777_53:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_C_Cerca_398777_54_398777_53:
  definition result.taxable_base equals $398,777.53
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $80,655.08
```

```catala
#[test]
declaration scope Test_GA_C_Cerca_398777_54_398777_55:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_C_Cerca_398777_54_398777_55:
  definition result.taxable_base equals $398,777.55
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $80,655.08
```

## 6. Clases de entrada obligatorias

`negative_money`: la base liquidable negativa no es un supuesto legal —el art. 20 la acota en el módulo
que la reduce—, pero el contrato de la escala no la convierte en un importe a gravar: cada tramo recorta
su exceso en `$0` y la cuota es `$0.00`, tanto en la letra a) como en la letra c).

```catala
#[test]
declaration scope Test_GA_Negative_Money_Grupo_I:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_Negative_Money_Grupo_I:
  definition result.taxable_base equals -$1,000.00
  definition result.relationship_group equals GroupI
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_GA_Negative_Money_Grupo_III:
  output result scope Galicia_isd_tariff.GaliciaIsdTariff

scope Test_GA_Negative_Money_Grupo_III:
  definition result.taxable_base equals -$1,000.00
  definition result.relationship_group equals GroupIII
  definition result.donation_formalized_in_public_deed equals false
  assertion result.gross_tax = $0.00
```

`empty_and_singleton_list`: las tablas del art. 9 son listas fijas, así que los dos extremos del
recorrido de una lista se prueban sobre el sub-scope que las consume,
`Fiscal_math.ProgressiveScale`: una tabla vacía no grava nada y una tabla de un solo tramo se comporta
como un tipo único.

```catala
#[test]
declaration scope Test_GA_Empty_Scale_Table:
  output result scope Fiscal_math.ProgressiveScale

scope Test_GA_Empty_Scale_Table:
  definition result.scale_brackets equals []
  definition result.base_amount equals $1,000.00
  assertion result.scale_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_GA_Singleton_Scale_Table:
  output result scope Fiscal_math.ProgressiveScale

scope Test_GA_Singleton_Scale_Table:
  definition result.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 7.65% }
  ]
  definition result.base_amount equals $1,000.00
  assertion result.scale_gross_tax = $76.50
```
