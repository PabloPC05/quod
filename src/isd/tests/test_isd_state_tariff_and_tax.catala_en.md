> Using Isd_state_tariff_and_tax
> Using Fiscal_math

# Tests de frontera — `Isd_state_tariff_and_tax` (W5-ISD-05, arts. 21 y 22 ISD)

Cubre la escala estatal de la tarifa de la donación (art. 21.2), los supuestos en que esa tarifa
rige aunque la Comunidad Autónoma haya aprobado la suya (art. 21.3), el coeficiente multiplicador
del patrimonio preexistente (art. 22.2), la regla de reducción del exceso del párrafo final del
art. 22.2 y la cuota tributaria del art. 22.1.

Umbrales: los límites de tramo del texto fijado en `sources/isd_29_1987/2026/BOE-A-1987-28141.md`
(art. 21.2: `$0`, `$7,993.46`, `$15,980.91`, `$23,968.36`, `$31,955.81`, `$39,943.26`, `$47,930.72`,
`$55,918.17`, `$63,905.62`, `$71,893.07`, `$79,880.52`, `$119,757.67`, `$159,634.83`, `$239,389.13`,
`$398,777.54` y `$797,555.08`; art. 22.2: `$402,678.11`, `$2,007,380.43` y `$4,020,770.98`).
Coinciden con los umbrales del backlog. Cada umbral `u` se prueba en `u - $0.01`, `u` y `u + $0.01`,
más la base `$0` y la base `$0.01`; en `u = $0` no se evalúa `u - $0.01` porque la base liquidable no
puede ser negativa (art. 20 ISD, que la calcula en `IsdDonationTaxableBaseReductions`).

En cada límite de la escala el importe esperado es la columna «Cuota íntegra» del BOE, y en
`u ± $0.01` el mismo importe: el incremento por debajo del céntimo desaparece con el redondeo por
tramo de `money` (`src/core/fiscal_math.catala_en.md` §4). Que la cuota calculada coincida con la
columna publicada en los dieciséis límites es la prueba aritmética de que el límite pertenece al
tramo inferior (`ADR 003` §1.2).

## 1. Art. 21.2 — la escala estatal sobre la base liquidable

Sin escala autonómica aprobada y sin normativa autonómica aplicable, rige la escala del art. 21.2.

```catala
# Base $0: ningún tramo aporta nada.
#[test]
declaration scope Test_State_Scale_Base_0_00:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_0_00:
  definition result.taxable_base equals $0.00
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $0.00
```

```catala
# Base $0.01: el 7,65 % de un céntimo redondea a $0.00.
#[test]
declaration scope Test_State_Scale_Base_0_01:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_0_01:
  definition result.taxable_base equals $0.01
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $0.00
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_7993_45_minus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_7993_45_minus_001:
  definition result.taxable_base equals $7,993.45
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $611.50
```

```catala
# Límite del tramo: cuota acumulada del BOE.
#[test]
declaration scope Test_State_Scale_Base_7993_46:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_7993_46:
  definition result.taxable_base equals $7,993.46
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $611.50
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_7993_47_plus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_7993_47_plus_001:
  definition result.taxable_base equals $7,993.47
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $611.50
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_15980_90_minus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_15980_90_minus_001:
  definition result.taxable_base equals $15,980.90
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $1,290.43
```

```catala
# Límite del tramo: cuota acumulada del BOE.
#[test]
declaration scope Test_State_Scale_Base_15980_91:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_15980_91:
  definition result.taxable_base equals $15,980.91
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $1,290.43
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_15980_92_plus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_15980_92_plus_001:
  definition result.taxable_base equals $15,980.92
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $1,290.43
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_23968_35_minus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_23968_35_minus_001:
  definition result.taxable_base equals $23,968.35
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $2,037.26
```

```catala
# Límite del tramo: cuota acumulada del BOE.
#[test]
declaration scope Test_State_Scale_Base_23968_36:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_23968_36:
  definition result.taxable_base equals $23,968.36
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $2,037.26
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_23968_37_plus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_23968_37_plus_001:
  definition result.taxable_base equals $23,968.37
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $2,037.26
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_31955_80_minus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_31955_80_minus_001:
  definition result.taxable_base equals $31,955.80
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $2,851.98
```

```catala
# Límite del tramo: cuota acumulada del BOE.
#[test]
declaration scope Test_State_Scale_Base_31955_81:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_31955_81:
  definition result.taxable_base equals $31,955.81
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $2,851.98
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_31955_82_plus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_31955_82_plus_001:
  definition result.taxable_base equals $31,955.82
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $2,851.98
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_39943_25_minus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_39943_25_minus_001:
  definition result.taxable_base equals $39,943.25
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $3,734.59
```

```catala
# Límite del tramo: cuota acumulada del BOE.
#[test]
declaration scope Test_State_Scale_Base_39943_26:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_39943_26:
  definition result.taxable_base equals $39,943.26
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $3,734.59
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_39943_27_plus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_39943_27_plus_001:
  definition result.taxable_base equals $39,943.27
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $3,734.59
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_47930_71_minus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_47930_71_minus_001:
  definition result.taxable_base equals $47,930.71
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $4,685.10
```

```catala
# Límite del tramo: cuota acumulada del BOE.
#[test]
declaration scope Test_State_Scale_Base_47930_72:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_47930_72:
  definition result.taxable_base equals $47,930.72
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $4,685.10
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_47930_73_plus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_47930_73_plus_001:
  definition result.taxable_base equals $47,930.73
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $4,685.10
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_55918_16_minus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_55918_16_minus_001:
  definition result.taxable_base equals $55,918.16
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $5,703.50
```

```catala
# Límite del tramo: cuota acumulada del BOE.
#[test]
declaration scope Test_State_Scale_Base_55918_17:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_55918_17:
  definition result.taxable_base equals $55,918.17
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $5,703.50
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_55918_18_plus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_55918_18_plus_001:
  definition result.taxable_base equals $55,918.18
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $5,703.50
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_63905_61_minus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_63905_61_minus_001:
  definition result.taxable_base equals $63,905.61
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $6,789.79
```

```catala
# Límite del tramo: cuota acumulada del BOE.
#[test]
declaration scope Test_State_Scale_Base_63905_62:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_63905_62:
  definition result.taxable_base equals $63,905.62
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $6,789.79
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_63905_63_plus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_63905_63_plus_001:
  definition result.taxable_base equals $63,905.63
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $6,789.79
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_71893_06_minus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_71893_06_minus_001:
  definition result.taxable_base equals $71,893.06
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $7,943.98
```

```catala
# Límite del tramo: cuota acumulada del BOE.
#[test]
declaration scope Test_State_Scale_Base_71893_07:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_71893_07:
  definition result.taxable_base equals $71,893.07
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $7,943.98
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_71893_08_plus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_71893_08_plus_001:
  definition result.taxable_base equals $71,893.08
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $7,943.98
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_79880_51_minus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_79880_51_minus_001:
  definition result.taxable_base equals $79,880.51
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $9,166.06
```

```catala
# Límite del tramo: cuota acumulada del BOE.
#[test]
declaration scope Test_State_Scale_Base_79880_52:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_79880_52:
  definition result.taxable_base equals $79,880.52
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $9,166.06
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_79880_53_plus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_79880_53_plus_001:
  definition result.taxable_base equals $79,880.53
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $9,166.06
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_119757_66_minus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_119757_66_minus_001:
  definition result.taxable_base equals $119,757.66
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $15,606.22
```

```catala
# Límite del tramo: cuota acumulada del BOE.
#[test]
declaration scope Test_State_Scale_Base_119757_67:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_119757_67:
  definition result.taxable_base equals $119,757.67
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $15,606.22
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_119757_68_plus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_119757_68_plus_001:
  definition result.taxable_base equals $119,757.68
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $15,606.22
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_159634_82_minus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_159634_82_minus_001:
  definition result.taxable_base equals $159,634.82
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $23,063.25
```

```catala
# Límite del tramo: cuota acumulada del BOE.
#[test]
declaration scope Test_State_Scale_Base_159634_83:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_159634_83:
  definition result.taxable_base equals $159,634.83
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $23,063.25
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_159634_84_plus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_159634_84_plus_001:
  definition result.taxable_base equals $159,634.84
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $23,063.25
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_239389_12_minus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_239389_12_minus_001:
  definition result.taxable_base equals $239,389.12
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $40,011.04
```

```catala
# Límite del tramo: cuota acumulada del BOE.
#[test]
declaration scope Test_State_Scale_Base_239389_13:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_239389_13:
  definition result.taxable_base equals $239,389.13
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $40,011.04
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_239389_14_plus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_239389_14_plus_001:
  definition result.taxable_base equals $239,389.14
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $40,011.04
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_398777_53_minus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_398777_53_minus_001:
  definition result.taxable_base equals $398,777.53
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $80,655.08
```

```catala
# Límite del tramo: cuota acumulada del BOE.
#[test]
declaration scope Test_State_Scale_Base_398777_54:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_398777_54:
  definition result.taxable_base equals $398,777.54
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $80,655.08
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_398777_55_plus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_398777_55_plus_001:
  definition result.taxable_base equals $398,777.55
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $80,655.08
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_797555_07_minus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_797555_07_minus_001:
  definition result.taxable_base equals $797,555.07
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $199,291.40
```

```catala
# Límite del tramo: cuota acumulada del BOE.
#[test]
declaration scope Test_State_Scale_Base_797555_08:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_797555_08:
  definition result.taxable_base equals $797,555.08
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $199,291.40
```

```catala
# Alrededor del límite: la cuota no se mueve por debajo del céntimo.
#[test]
declaration scope Test_State_Scale_Base_797555_09_plus_001:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_797555_09_plus_001:
  definition result.taxable_base equals $797,555.09
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $199,291.40
```

```catala
# Último tramo «en adelante» (34 %): sin techo, se grava todo el exceso.
#[test]
declaration scope Test_State_Scale_Base_1000000_00:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Scale_Base_1000000_00:
  definition result.taxable_base equals $1,000,000.00
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $268,122.67
```

## 2. Art. 21.2 y 21.3 — cuándo rige la tarifa estatal

Con la escala autonómica aprobada y su normativa aplicable, la cuota íntegra es la de la escala
autonómica del art. 21.1, que este módulo no calcula: publica `$0.00`. Los tres supuestos del
art. 21.3 devuelven la tarifa estatal aunque la escala autonómica exista.

```catala
# Escala autonómica aprobada y aplicable, sin ningún supuesto del art. 21.3: no hay cuota estatal.
#[test]
declaration scope Test_State_Tariff_Regional_Scale_Applies:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Tariff_Regional_Scale_Applies:
  definition result.taxable_base equals $50,000.00
  definition result.regional_scale_approved equals true
  definition result.regional_regulation_applicable equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $0.00
```

```catala
# Art. 21.2: la Comunidad Autónoma no ha aprobado la escala.
#[test]
declaration scope Test_State_Tariff_Regional_Not_Approved:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Tariff_Regional_Not_Approved:
  definition result.taxable_base equals $50,000.00
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $4,948.93
```

```catala
# Art. 21.2: la normativa propia de la Comunidad no resulta aplicable.
#[test]
declaration scope Test_State_Tariff_Regional_Not_Applicable:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Tariff_Regional_Not_Applicable:
  definition result.taxable_base equals $50,000.00
  definition result.regional_scale_approved equals true
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $4,948.93
```

```catala
# Art. 21.3: obligación real de contribuir.
#[test]
declaration scope Test_State_Tariff_Real_Obligation:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Tariff_Real_Obligation:
  definition result.taxable_base equals $50,000.00
  definition result.regional_scale_approved equals true
  definition result.regional_regulation_applicable equals true
  definition result.real_obligation_to_contribute equals true
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $4,948.93
```

```catala
# Art. 21.3: donación de bienes inmuebles situados en el extranjero.
#[test]
declaration scope Test_State_Tariff_Real_Estate_Abroad:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Tariff_Real_Estate_Abroad:
  definition result.taxable_base equals $50,000.00
  definition result.regional_scale_approved equals true
  definition result.regional_regulation_applicable equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals true
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $4,948.93
```

```catala
# Art. 21.3: sujeto pasivo o causante no residentes en territorio español.
#[test]
declaration scope Test_State_Tariff_Not_Resident:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Tariff_Not_Resident:
  definition result.taxable_base equals $50,000.00
  definition result.regional_scale_approved equals true
  definition result.regional_regulation_applicable equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals true
  assertion result.gross_tax = $4,948.93
```

```catala
# Los tres supuestos del art. 21.3 a la vez: una sola definición, sin conflicto.
#[test]
declaration scope Test_State_Tariff_All_Art_21_3_Suppositions:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_State_Tariff_All_Art_21_3_Suppositions:
  definition result.taxable_base equals $50,000.00
  definition result.regional_scale_approved equals true
  definition result.regional_regulation_applicable equals true
  definition result.real_obligation_to_contribute equals true
  definition result.real_estate_located_abroad equals true
  definition result.taxpayer_or_donor_not_resident equals true
  assertion result.gross_tax = $4,948.93
```

## 3. Art. 22.2 — coeficiente multiplicador por grupo y tramo de patrimonio preexistente

Los grupos I y II comparten columna; el grupo III y el grupo IV tienen la suya. Se prueban los
cuatro tramos con cada uno de los cuatro grupos, empezando por el importe exactamente igual al
límite, que pertenece al tramo inferior.

```catala
# Grupo i, patrimonio preexistente de $0.00, cuota íntegra de $1,000.00.
#[test]
declaration scope Test_Coef_Group_I_Wealth_0_00:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Group_I_Wealth_0_00:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,000.00
```

```catala
# Grupo i, patrimonio preexistente de $402,678.11, cuota íntegra de $1,000.00.
#[test]
declaration scope Test_Coef_Group_I_Wealth_402678_11:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Group_I_Wealth_402678_11:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $402,678.11
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,000.00
```

```catala
# Grupo i, patrimonio preexistente de $2,007,380.43, cuota íntegra de $1,000.00.
#[test]
declaration scope Test_Coef_Group_I_Wealth_2007380_43:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Group_I_Wealth_2007380_43:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,007,380.43
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $1,050.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,050.00
```

```catala
# Grupo i, patrimonio preexistente de $4,020,770.98, cuota íntegra de $1,000.00.
#[test]
declaration scope Test_Coef_Group_I_Wealth_4020770_98:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Group_I_Wealth_4020770_98:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,770.98
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $1,100.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,100.00
```

```catala
# Grupo i, patrimonio preexistente de $4,020,770.99, cuota íntegra de $1,000.00.
#[test]
declaration scope Test_Coef_Group_I_Wealth_4020770_99:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Group_I_Wealth_4020770_99:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,770.99
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.2
  assertion result.tax_with_multiplier = $1,200.00
  assertion result.excess_reduction = $99.99
  assertion result.tax_liability = $1,100.01
```

```catala
# Grupo ii, patrimonio preexistente de $0.00, cuota íntegra de $1,000.00.
#[test]
declaration scope Test_Coef_Group_II_Wealth_0_00:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Group_II_Wealth_0_00:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,000.00
```

```catala
# Grupo ii, patrimonio preexistente de $402,678.11, cuota íntegra de $1,000.00.
#[test]
declaration scope Test_Coef_Group_II_Wealth_402678_11:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Group_II_Wealth_402678_11:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $402,678.11
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,000.00
```

```catala
# Grupo ii, patrimonio preexistente de $2,007,380.43, cuota íntegra de $1,000.00.
#[test]
declaration scope Test_Coef_Group_II_Wealth_2007380_43:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Group_II_Wealth_2007380_43:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $2,007,380.43
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $1,050.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,050.00
```

```catala
# Grupo ii, patrimonio preexistente de $4,020,770.98, cuota íntegra de $1,000.00.
#[test]
declaration scope Test_Coef_Group_II_Wealth_4020770_98:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Group_II_Wealth_4020770_98:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $4,020,770.98
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $1,100.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,100.00
```

```catala
# Grupo ii, patrimonio preexistente de $4,020,770.99, cuota íntegra de $1,000.00.
#[test]
declaration scope Test_Coef_Group_II_Wealth_4020770_99:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Group_II_Wealth_4020770_99:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $4,020,770.99
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.2
  assertion result.tax_with_multiplier = $1,200.00
  assertion result.excess_reduction = $99.99
  assertion result.tax_liability = $1,100.01
```

```catala
# Grupo iii, patrimonio preexistente de $0.00, cuota íntegra de $1,000.00.
#[test]
declaration scope Test_Coef_Group_III_Wealth_0_00:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Group_III_Wealth_0_00:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $1,588.20
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,588.20
```

```catala
# Grupo iii, patrimonio preexistente de $402,678.11, cuota íntegra de $1,000.00.
#[test]
declaration scope Test_Coef_Group_III_Wealth_402678_11:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Group_III_Wealth_402678_11:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,678.11
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $1,588.20
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,588.20
```

```catala
# Grupo iii, patrimonio preexistente de $2,007,380.43, cuota íntegra de $1,000.00.
#[test]
declaration scope Test_Coef_Group_III_Wealth_2007380_43:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Group_III_Wealth_2007380_43:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,007,380.43
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $1,667.60
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,667.60
```

```catala
# Grupo iii, patrimonio preexistente de $4,020,770.98, cuota íntegra de $1,000.00.
#[test]
declaration scope Test_Coef_Group_III_Wealth_4020770_98:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Group_III_Wealth_4020770_98:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,020,770.98
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_with_multiplier = $1,747.10
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,747.10
```

```catala
# Grupo iii, patrimonio preexistente de $4,020,770.99, cuota íntegra de $1,000.00.
#[test]
declaration scope Test_Coef_Group_III_Wealth_4020770_99:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Group_III_Wealth_4020770_99:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,020,770.99
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.9059
  assertion result.tax_with_multiplier = $1,905.90
  assertion result.excess_reduction = $158.79
  assertion result.tax_liability = $1,747.11
```

```catala
# Grupo iv, patrimonio preexistente de $0.00, cuota íntegra de $1,000.00.
#[test]
declaration scope Test_Coef_Group_IV_Wealth_0_00:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Group_IV_Wealth_0_00:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_with_multiplier = $2,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,000.00
```

```catala
# Grupo iv, patrimonio preexistente de $402,678.11, cuota íntegra de $1,000.00.
#[test]
declaration scope Test_Coef_Group_IV_Wealth_402678_11:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Group_IV_Wealth_402678_11:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $402,678.11
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_with_multiplier = $2,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,000.00
```

```catala
# Grupo iv, patrimonio preexistente de $2,007,380.43, cuota íntegra de $1,000.00.
#[test]
declaration scope Test_Coef_Group_IV_Wealth_2007380_43:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Group_IV_Wealth_2007380_43:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,007,380.43
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.1
  assertion result.tax_with_multiplier = $2,100.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,100.00
```

```catala
# Grupo iv, patrimonio preexistente de $4,020,770.98, cuota íntegra de $1,000.00.
#[test]
declaration scope Test_Coef_Group_IV_Wealth_4020770_98:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Group_IV_Wealth_4020770_98:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,020,770.98
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.2
  assertion result.tax_with_multiplier = $2,200.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,200.00
```

```catala
# Grupo iv, patrimonio preexistente de $4,020,770.99, cuota íntegra de $1,000.00.
#[test]
declaration scope Test_Coef_Group_IV_Wealth_4020770_99:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Group_IV_Wealth_4020770_99:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,020,770.99
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.4
  assertion result.tax_with_multiplier = $2,400.00
  assertion result.excess_reduction = $199.99
  assertion result.tax_liability = $2,200.01
```

## 4. Art. 22.2 — fronteras de los tramos de patrimonio preexistente

Cada tramo se cierra por arriba con el importe exactamente igual al límite («De 0 a 402.678,11»,
«De más de 402.678,11 a 2.007.380,43»): el límite pertenece al tramo inferior. Pasado el límite por
un céntimo, el coeficiente superior entra y la reducción del exceso del párrafo final devuelve la
cuota al importe de un céntimo por encima del tramo anterior, sin el salto que produciría la tabla
sin esa regla.

```catala
# Frontera GroupIII con patrimonio $402,678.10 y cuota íntegra de $50,000.00.
#[test]
declaration scope Test_Coef_Tier_Group_III_Wealth_402678_10_Gross_50000_00:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Tier_Group_III_Wealth_402678_10_Gross_50000_00:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,678.10
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $50,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $79,410.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $79,410.00
```

```catala
# Frontera GroupIII con patrimonio $402,678.11 y cuota íntegra de $50,000.00.
#[test]
declaration scope Test_Coef_Tier_Group_III_Wealth_402678_11_Gross_50000_00:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Tier_Group_III_Wealth_402678_11_Gross_50000_00:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,678.11
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $50,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $79,410.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $79,410.00
```

```catala
# Frontera GroupIII con patrimonio $402,678.12 y cuota íntegra de $50,000.00.
#[test]
declaration scope Test_Coef_Tier_Group_III_Wealth_402678_12_Gross_50000_00:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Tier_Group_III_Wealth_402678_12_Gross_50000_00:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,678.12
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $50,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $83,380.00
  assertion result.excess_reduction = $3,969.99
  assertion result.tax_liability = $79,410.01
```

```catala
# Frontera GroupIV con patrimonio $2,007,380.42 y cuota íntegra de $50,000.00.
#[test]
declaration scope Test_Coef_Tier_Group_IV_Wealth_2007380_42_Gross_50000_00:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Tier_Group_IV_Wealth_2007380_42_Gross_50000_00:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,007,380.42
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $50,000.00
  assertion result.multiplier_coefficient = 2.1000
  assertion result.tax_with_multiplier = $105,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $105,000.00
```

```catala
# Frontera GroupIV con patrimonio $2,007,380.43 y cuota íntegra de $50,000.00.
#[test]
declaration scope Test_Coef_Tier_Group_IV_Wealth_2007380_43_Gross_50000_00:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Tier_Group_IV_Wealth_2007380_43_Gross_50000_00:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,007,380.43
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $50,000.00
  assertion result.multiplier_coefficient = 2.1000
  assertion result.tax_with_multiplier = $105,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $105,000.00
```

```catala
# Frontera GroupIV con patrimonio $2,007,380.44 y cuota íntegra de $50,000.00.
#[test]
declaration scope Test_Coef_Tier_Group_IV_Wealth_2007380_44_Gross_50000_00:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Tier_Group_IV_Wealth_2007380_44_Gross_50000_00:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,007,380.44
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $50,000.00
  assertion result.multiplier_coefficient = 2.2000
  assertion result.tax_with_multiplier = $110,000.00
  assertion result.excess_reduction = $4,999.99
  assertion result.tax_liability = $105,000.01
```

```catala
# Frontera GroupI con patrimonio $4,020,770.97 y cuota íntegra de $100,000.00.
#[test]
declaration scope Test_Coef_Tier_Group_I_Wealth_4020770_97_Gross_100000_00:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Tier_Group_I_Wealth_4020770_97_Gross_100000_00:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,770.97
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $100,000.00
  assertion result.multiplier_coefficient = 1.1000
  assertion result.tax_with_multiplier = $110,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $110,000.00
```

```catala
# Frontera GroupI con patrimonio $4,020,770.98 y cuota íntegra de $100,000.00.
#[test]
declaration scope Test_Coef_Tier_Group_I_Wealth_4020770_98_Gross_100000_00:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Tier_Group_I_Wealth_4020770_98_Gross_100000_00:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,770.98
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $100,000.00
  assertion result.multiplier_coefficient = 1.1000
  assertion result.tax_with_multiplier = $110,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $110,000.00
```

```catala
# Frontera GroupI con patrimonio $4,020,770.99 y cuota íntegra de $100,000.00.
#[test]
declaration scope Test_Coef_Tier_Group_I_Wealth_4020770_99_Gross_100000_00:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Coef_Tier_Group_I_Wealth_4020770_99_Gross_100000_00:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,770.99
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $100,000.00
  assertion result.multiplier_coefficient = 1.2000
  assertion result.tax_with_multiplier = $120,000.00
  assertion result.excess_reduction = $9,999.99
  assertion result.tax_liability = $110,000.01
```

## 5. Art. 22.2, párrafo final — la reducción del exceso

```catala
# Primer tramo: no hay coeficiente inmediato inferior y la reducción es $0.00.
#[test]
declaration scope Test_Excess_First_Tier_No_Previous_Coefficient:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Excess_First_Tier_No_Previous_Coefficient:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,678.11
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $50,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $79,410.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $79,410.00
```

```catala
# Segundo tramo con un céntimo más de patrimonio: el exceso de $3,969.99 se reduce.
#[test]
declaration scope Test_Excess_Applies_Second_Tier:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Excess_Applies_Second_Tier:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,678.12
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $50,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $83,380.00
  assertion result.excess_reduction = $3,969.99
  assertion result.tax_liability = $79,410.01
```

```catala
# La diferencia de patrimonio supera la de cuotas: no hay exceso que reducir.
#[test]
declaration scope Test_Excess_Not_Applicable_When_Wealth_Difference_Exceeds:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Excess_Not_Applicable_When_Wealth_Difference_Exceeds:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,007,380.43
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $50,000.00
  assertion result.multiplier_coefficient = 2.1000
  assertion result.tax_with_multiplier = $105,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $105,000.00
```

```catala
# Cuota íntegra $0.00: ambas diferencias valen $0.00 y la reducción también.
#[test]
declaration scope Test_Excess_Floor_At_Zero_When_Gross_Tax_Is_Zero:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Excess_Floor_At_Zero_When_Gross_Tax_Is_Zero:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $100,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $0.00
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_with_multiplier = $0.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.00
```

```catala
# Coeficientes autonómicos aprobados y aplicables: la regla del exceso no opera y la cuota no se reduce.
#[test]
declaration scope Test_Excess_With_Regional_Coefficients_Is_Zero:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Excess_With_Regional_Coefficients_Is_Zero:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,678.12
  definition result.regional_coefficients_approved equals true
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $50,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $83,380.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $83,380.00
```

```catala
# Art. 22.2: la Comunidad Autónoma no ha aprobado el coeficiente y rige la tabla estatal.
#[test]
declaration scope Test_Excess_Regional_Coefficients_Not_Approved:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Excess_Regional_Coefficients_Not_Approved:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,678.12
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals true
  definition result.gross_tax equals $50,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $83,380.00
  assertion result.excess_reduction = $3,969.99
  assertion result.tax_liability = $79,410.01
```

## 6. Clases de entrada obligatorias

`negative_money`: un patrimonio preexistente negativo cae en el primer tramo —el importe es menor
que el límite superior del tramo— y la diferencia de patrimonio se acota en `$0`, de modo que no se
inventa un exceso; una cuota íntegra negativa (entrada fuera de dominio de la que este módulo no es
responsable) deja la cuota tributaria en el suelo de `$0` de toda minoración.

```catala
# Patrimonio preexistente negativo: primer tramo y reducción nula.
#[test]
declaration scope Test_Negative_Money_Preexisting_Wealth:
  output result scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient

scope Test_Negative_Money_Preexisting_Wealth:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals -$1,000.00
  definition result.regional_coefficients_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,000.00
```

```catala
# Una base liquidable negativa no es un supuesto legal (el art. 20 la acota en el módulo que la
# calcula), pero el contrato de la escala no la convierte en un importe a gravar: cada tramo
# recorta su exceso en $0 y la cuota es $0.00.
#[test]
declaration scope Test_Negative_Money_Taxable_Base:
  output result scope Isd_state_tariff_and_tax.IsdStateTariff

scope Test_Negative_Money_Taxable_Base:
  definition result.taxable_base equals -$1,000.00
  definition result.regional_scale_approved equals false
  definition result.regional_regulation_applicable equals false
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  assertion result.gross_tax = $0.00
```

`empty_and_singleton_list`: la tabla del art. 21.2 es una lista fija de dieciséis tramos, así que
los dos extremos del recorrido de una lista se prueban sobre el sub-scope que la consume,
`Fiscal_math.ProgressiveScale`: una tabla vacía no grava nada y una tabla de un solo tramo se
comporta como un tipo único, que es exactamente el contrato que `IsdStateTariff.scale_scope` recibe.

```catala
# Lista vacía: ningún tramo, ninguna cuota.
#[test]
declaration scope Test_Empty_Scale_Table:
  output result scope Fiscal_math.ProgressiveScale

scope Test_Empty_Scale_Table:
  definition result.scale_brackets equals []
  definition result.base_amount equals $1,000.00
  assertion result.scale_gross_tax = $0.00
```

```catala
# Lista de un solo tramo, con «en adelante»: la cuota es el tipo por la base ($1,000.00 × 7,65 %).
#[test]
declaration scope Test_Singleton_Scale_Table:
  output result scope Fiscal_math.ProgressiveScale

scope Test_Singleton_Scale_Table:
  definition result.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 7.65% }
  ]
  definition result.base_amount equals $1,000.00
  assertion result.scale_gross_tax = $76.50
```
