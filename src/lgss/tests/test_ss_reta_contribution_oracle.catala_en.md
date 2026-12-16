> Using Ss_reta_contribution

> Using Ss_contribution_quota

# Tests (Oracle) — W4-SS-04 RETA: tramo de la tabla, base de cotización elegida y cuota mensual

Oracle ciego del ticket `W4-SS-04`: art. 308.1, párrafos tercero y cuarto, y art. 308.1.a) reglas 1.ª
a 5.ª y art. 308.1.b) de la LGSS 8/2015. Cada valor esperado está deducido a mano del texto fijado en
`sources/lgss_8_2015/2026/BOE-A-2015-11724.md:5615-5660` (`BOE-A-2015-11724`, norma `LGSS_8_2015` de
`sources/MANIFEST.json`), sin leer la implementación ni los tests del Coder y sin ajustar ningún caso
a lo que devuelva la ejecución.

**Todos los datos de este fichero son sintéticos y declarados como tales.** El precepto no trae
ninguna cifra: el párrafo tercero remite ambas tablas de tramos a la Ley de Presupuestos Generales
del Estado de cada ejercicio y el art. 308.1.b) hace lo mismo con los tipos de cotización, de modo
que en `sources/` no hay ninguna tabla de 2026 ni ningún tipo de 2026 (ADR 016 §1). Por eso las dos
tablas y los tipos entran aquí como parámetros del llamador con importes inventados —`$1,000.00`,
`$1,500.00`, `$2,000.00`, `10%`, `20%`— que **no** reproducen ninguna tabla ni ningún tipo
publicados: solo sitúan las fronteras del cálculo.

## Tabla de umbrales y de sus cuatro puntos

Cada umbral `u` se prueba en `u - 0.01`, `u` y `u + 0.01`, y el umbral `$0` en `$0.00` y en su primer
céntimo `$0.01` (`AGENTS.md` §3 y §5.15). Los umbrales que la Ley de Presupuestos aporta son
parámetros del llamador (ADR 016 §1): el test elige su `u` y lo declara en cada caso.

| Umbral `u` | Precepto | `u - 0.01` | `u` | `u + 0.01` | Scope |
| :--- | :--- | ---: | ---: | ---: | :--- |
| `$0` | Reglas 1.ª, 2.ª y 4.ª (promedio nulo o negativo y base elegida) | `$0.00` | `$0.01` | — | 1, 2 y 3 |
| Base mínima del Régimen General `$1,000.00` | §4 y regla 2.ª | `$999.99` | `$1,000.00` | `$1,000.01` | 1 |
| Techo del tramo 1 `$1,500.00` (suelo del tramo 2) | §3, reglas 1.ª y 2.ª | `$1,499.99` | `$1,500.00` | `$1,500.01` | 1 |
| Techo del tramo 2 `$2,000.00` (suelo del tramo 3) | §3, reglas 1.ª y 2.ª | `$1,999.99` | `$2,000.00` | `$2,000.01` | 1 |
| Base mínima del tramo `$1,000.00` | reglas 1.ª a 3.ª | `$999.99` | `$1,000.00` | `$1,000.01` | 2 |
| Base máxima del tramo `$1,500.00` | reglas 1.ª a 3.ª | `$1,499.99` | `$1,500.00` | `$1,500.01` | 2 |
| Base mínima del grupo 7 `$1,000.00` | regla 4.ª | `$999.99` | `$1,000.00` | `$1,000.01` | 2 |
| Base mínima del tramo 1 `$1,000.00` | regla 5.ª | `$999.99` | `$1,000.00` | `$1,000.01` | 2 |
| `90` días en alta | regla 4.ª, párrafo segundo | `89` | `90` | `91` | 2 |

Clases de entrada del ticket (`edge_classes_strict`):

1. `negative_money`: promedio mensual negativo `-$1,000.00` (ADR 028 §3.2) y su primer céntimo
   negativo `-$0.01`.
2. `empty_and_singleton_list`: una lista de un solo elemento (§1.1 del scope 1 y §3 del scope 3) y la
   lista vacía de tipos del scope 3.

## 1. Tramo de la tabla (art. 308.1, párrafos tercero y cuarto, y 308.1.a) reglas 1.ª y 2.ª)

Tabla general y tabla reducida sintéticas del llamador (`$1,000.00` como base mínima de cotización del
Régimen General, que es el límite inferior del tramo 1 de la tabla general por el párrafo cuarto):

| Tabla | Tramo | Suelo | Techo | Base mínima | Base máxima |
| :--- | :--- | ---: | ---: | ---: | ---: |
| General | 1 | `$1,000.00` | `$1,500.00` | `$1,000.00` | `$1,500.00` |
| General | 2 | `$1,500.00` | `$2,000.00` | `$1,500.00` | `$2,000.00` |
| General | 3 | `$2,000.00` | `Absent` | `$2,000.00` | `$2,500.00` |
| Reducida | 1 | `$0.00` | `$500.00` | `$300.00` | `$500.00` |
| Reducida | 2 | `$500.00` | `$999.99` | `$500.00` | `$900.00` |

El tramo se asigna por el techo (`rendimiento <= bracket_ceiling`), de modo que el límite pertenece
al tramo inferior y los tramos son consecutivos (ADR 003 §1.2); `Absent` es el tramo abierto por
arriba. Un promedio por debajo del primer suelo cae en el primer tramo y no en un limbo (ADR 028
§3.2), y `reduced_table_applies` es la condición de la regla 2.ª: el promedio «pueda quedar por
debajo» de la base mínima del tramo 1 de la tabla general, estrictamente por debajo.

```catala
#[test]
declaration scope Test_Ss_Reta_Bracket_Reduced_One_Cent_Below_General_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Ss_Reta_Bracket_Reduced_One_Cent_Below_General_Minimum:
  # Art. 308.1, párrafo cuarto, y 308.1.a) regla 2.ª: el promedio $999.99 queda por debajo de la
  # base mínima del Régimen General ($1,000.00), que es el límite inferior del tramo 1 de la tabla
  # general; opera la tabla reducida y, dentro de ella, el tramo 2 ($999.99 <= $999.99).
  definition result.monthly_average_net_income equals $999.99
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,500.00 -- bracket_ceiling: Present content $2,000.00 -- minimum_contribution_base: $1,500.00 -- maximum_contribution_base: $2,000.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $2,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $2,000.00 -- maximum_contribution_base: $2,500.00 }
  ]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $500.00 -- minimum_contribution_base: $300.00 -- maximum_contribution_base: $500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $500.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $500.00 -- maximum_contribution_base: $900.00 }
  ]
  assertion result.reduced_table_applies = true
  assertion result.applicable_bracket.bracket_floor = $500.00
  assertion result.applicable_bracket.bracket_ceiling = Present content $999.99
  assertion result.applicable_bracket.minimum_contribution_base = $500.00
  assertion result.applicable_bracket.maximum_contribution_base = $900.00
```

```catala
#[test]
declaration scope Test_Ss_Reta_Bracket_General_Minimum_Exactly_Uses_General_Table:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Ss_Reta_Bracket_General_Minimum_Exactly_Uses_General_Table:
  # Art. 308.1, párrafo cuarto, y 308.1.a) regla 2.ª: un promedio exactamente igual a la base mínima
  # del Régimen General no queda «por debajo» de ella; opera la tabla general y su tramo 1.
  definition result.monthly_average_net_income equals $1,000.00
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,500.00 -- bracket_ceiling: Present content $2,000.00 -- minimum_contribution_base: $1,500.00 -- maximum_contribution_base: $2,000.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $2,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $2,000.00 -- maximum_contribution_base: $2,500.00 }
  ]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $500.00 -- minimum_contribution_base: $300.00 -- maximum_contribution_base: $500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $500.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $500.00 -- maximum_contribution_base: $900.00 }
  ]
  assertion result.reduced_table_applies = false
  assertion result.applicable_bracket.bracket_floor = $1,000.00
  assertion result.applicable_bracket.bracket_ceiling = Present content $1,500.00
  assertion result.applicable_bracket.minimum_contribution_base = $1,000.00
  assertion result.applicable_bracket.maximum_contribution_base = $1,500.00
```

```catala
#[test]
declaration scope Test_Ss_Reta_Bracket_One_Cent_Above_General_Minimum_Uses_General_Table:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Ss_Reta_Bracket_One_Cent_Above_General_Minimum_Uses_General_Table:
  # Art. 308.1.a) regla 2.ª: un céntimo por encima de la base mínima del Régimen General ya no queda
  # «por debajo» de ella; sigue la tabla general, en su tramo 1.
  definition result.monthly_average_net_income equals $1,000.01
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,500.00 -- bracket_ceiling: Present content $2,000.00 -- minimum_contribution_base: $1,500.00 -- maximum_contribution_base: $2,000.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $2,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $2,000.00 -- maximum_contribution_base: $2,500.00 }
  ]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $500.00 -- minimum_contribution_base: $300.00 -- maximum_contribution_base: $500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $500.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $500.00 -- maximum_contribution_base: $900.00 }
  ]
  assertion result.reduced_table_applies = false
  assertion result.applicable_bracket.bracket_floor = $1,000.00
  assertion result.applicable_bracket.bracket_ceiling = Present content $1,500.00
  assertion result.applicable_bracket.minimum_contribution_base = $1,000.00
  assertion result.applicable_bracket.maximum_contribution_base = $1,500.00
```

```catala
#[test]
declaration scope Test_Ss_Reta_Bracket_Zero_Average_Income_Falls_In_First_Reduced_Bracket:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Ss_Reta_Bracket_Zero_Average_Income_Falls_In_First_Reduced_Bracket:
  # Art. 308.1.a) reglas 1.ª y 2.ª: un promedio mensual de $0.00 queda por debajo de la base mínima
  # del tramo 1 de la tabla general y cae en el tramo 1 de la tabla reducida ($0.00 <= $500.00).
  definition result.monthly_average_net_income equals $0.00
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,500.00 -- bracket_ceiling: Present content $2,000.00 -- minimum_contribution_base: $1,500.00 -- maximum_contribution_base: $2,000.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $2,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $2,000.00 -- maximum_contribution_base: $2,500.00 }
  ]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $500.00 -- minimum_contribution_base: $300.00 -- maximum_contribution_base: $500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $500.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $500.00 -- maximum_contribution_base: $900.00 }
  ]
  assertion result.reduced_table_applies = true
  assertion result.applicable_bracket.bracket_floor = $0.00
  assertion result.applicable_bracket.bracket_ceiling = Present content $500.00
  assertion result.applicable_bracket.minimum_contribution_base = $300.00
  assertion result.applicable_bracket.maximum_contribution_base = $500.00
```

```catala
#[test]
declaration scope Test_Ss_Reta_Bracket_First_Cent_Of_Average_Income_Stays_In_First_Reduced_Bracket:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Ss_Reta_Bracket_First_Cent_Of_Average_Income_Stays_In_First_Reduced_Bracket:
  # Art. 308.1.a) regla 2.ª, frontera superior del $0: un céntimo de promedio mensual sigue por debajo
  # de la base mínima del tramo 1 de la tabla general y cae en el tramo 1 de la reducida.
  definition result.monthly_average_net_income equals $0.01
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,500.00 -- bracket_ceiling: Present content $2,000.00 -- minimum_contribution_base: $1,500.00 -- maximum_contribution_base: $2,000.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $2,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $2,000.00 -- maximum_contribution_base: $2,500.00 }
  ]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $500.00 -- minimum_contribution_base: $300.00 -- maximum_contribution_base: $500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $500.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $500.00 -- maximum_contribution_base: $900.00 }
  ]
  assertion result.reduced_table_applies = true
  assertion result.applicable_bracket.bracket_floor = $0.00
  assertion result.applicable_bracket.bracket_ceiling = Present content $500.00
  assertion result.applicable_bracket.minimum_contribution_base = $300.00
  assertion result.applicable_bracket.maximum_contribution_base = $500.00
```

```catala
#[test]
declaration scope Test_Ss_Reta_Bracket_Negative_Average_Income_Falls_In_First_Reduced_Bracket:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Ss_Reta_Bracket_Negative_Average_Income_Falls_In_First_Reduced_Bracket:
  # Art. 308.1.a) reglas 1.ª y 2.ª con ADR 028 §3.2: una pérdida de la actividad es un rendimiento
  # computable y un promedio negativo queda por debajo de la base mínima del tramo 1 de la tabla
  # general; los tramos son consecutivos, así que cae en el tramo 1 de la tabla reducida y no en un
  # limbo. Es la evidencia de la clase de entrada negative_money.
  definition result.monthly_average_net_income equals -$1,000.00
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,500.00 -- bracket_ceiling: Present content $2,000.00 -- minimum_contribution_base: $1,500.00 -- maximum_contribution_base: $2,000.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $2,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $2,000.00 -- maximum_contribution_base: $2,500.00 }
  ]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $500.00 -- minimum_contribution_base: $300.00 -- maximum_contribution_base: $500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $500.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $500.00 -- maximum_contribution_base: $900.00 }
  ]
  assertion result.reduced_table_applies = true
  assertion result.applicable_bracket.bracket_floor = $0.00
  assertion result.applicable_bracket.bracket_ceiling = Present content $500.00
  assertion result.applicable_bracket.minimum_contribution_base = $300.00
  assertion result.applicable_bracket.maximum_contribution_base = $500.00
```

```catala
#[test]
declaration scope Test_Ss_Reta_Bracket_First_Negative_Cent_Falls_In_First_Reduced_Bracket:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Ss_Reta_Bracket_First_Negative_Cent_Falls_In_First_Reduced_Bracket:
  # ADR 028 §3.2 en su punto más fino: -$0.01 ya está por debajo del primer suelo de la tabla
  # reducida ($0.00) y la asignación por el techo lo deja en el tramo 1 (la ley no abre ningún tramo
  # por debajo del primero).
  definition result.monthly_average_net_income equals -$0.01
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,500.00 -- bracket_ceiling: Present content $2,000.00 -- minimum_contribution_base: $1,500.00 -- maximum_contribution_base: $2,000.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $2,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $2,000.00 -- maximum_contribution_base: $2,500.00 }
  ]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $500.00 -- minimum_contribution_base: $300.00 -- maximum_contribution_base: $500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $500.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $500.00 -- maximum_contribution_base: $900.00 }
  ]
  assertion result.reduced_table_applies = true
  assertion result.applicable_bracket.bracket_floor = $0.00
  assertion result.applicable_bracket.bracket_ceiling = Present content $500.00
  assertion result.applicable_bracket.minimum_contribution_base = $300.00
  assertion result.applicable_bracket.maximum_contribution_base = $500.00
```

```catala
#[test]
declaration scope Test_Ss_Reta_Bracket_Reduced_One_Cent_Below_Its_Second_Floor:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Ss_Reta_Bracket_Reduced_One_Cent_Below_Its_Second_Floor:
  # Art. 308.1, párrafo tercero: $499.99 no supera el techo del tramo 1 de la tabla reducida
  # ($500.00) y se queda en él.
  definition result.monthly_average_net_income equals $499.99
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,500.00 -- bracket_ceiling: Present content $2,000.00 -- minimum_contribution_base: $1,500.00 -- maximum_contribution_base: $2,000.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $2,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $2,000.00 -- maximum_contribution_base: $2,500.00 }
  ]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $500.00 -- minimum_contribution_base: $300.00 -- maximum_contribution_base: $500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $500.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $500.00 -- maximum_contribution_base: $900.00 }
  ]
  assertion result.reduced_table_applies = true
  assertion result.applicable_bracket.bracket_floor = $0.00
  assertion result.applicable_bracket.bracket_ceiling = Present content $500.00
  assertion result.applicable_bracket.minimum_contribution_base = $300.00
  assertion result.applicable_bracket.maximum_contribution_base = $500.00
```

```catala
#[test]
declaration scope Test_Ss_Reta_Bracket_Reduced_At_Its_Second_Floor_Belongs_To_Lower_Bracket:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Ss_Reta_Bracket_Reduced_At_Its_Second_Floor_Belongs_To_Lower_Bracket:
  # ADR 003 §1.2: el límite de una tabla de escala pertenece al tramo inferior, así que $500.00 se
  # queda en el tramo 1 de la tabla reducida, cuyo techo es exactamente $500.00.
  definition result.monthly_average_net_income equals $500.00
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,500.00 -- bracket_ceiling: Present content $2,000.00 -- minimum_contribution_base: $1,500.00 -- maximum_contribution_base: $2,000.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $2,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $2,000.00 -- maximum_contribution_base: $2,500.00 }
  ]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $500.00 -- minimum_contribution_base: $300.00 -- maximum_contribution_base: $500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $500.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $500.00 -- maximum_contribution_base: $900.00 }
  ]
  assertion result.reduced_table_applies = true
  assertion result.applicable_bracket.bracket_floor = $0.00
  assertion result.applicable_bracket.bracket_ceiling = Present content $500.00
  assertion result.applicable_bracket.minimum_contribution_base = $300.00
  assertion result.applicable_bracket.maximum_contribution_base = $500.00
```

```catala
#[test]
declaration scope Test_Ss_Reta_Bracket_Reduced_One_Cent_Above_Its_Second_Floor:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Ss_Reta_Bracket_Reduced_One_Cent_Above_Its_Second_Floor:
  # Art. 308.1, párrafo tercero: $500.01 supera el techo del tramo 1 de la tabla reducida y entra en
  # el tramo 2, con base mínima $500.00 y base máxima $900.00.
  definition result.monthly_average_net_income equals $500.01
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,500.00 -- bracket_ceiling: Present content $2,000.00 -- minimum_contribution_base: $1,500.00 -- maximum_contribution_base: $2,000.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $2,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $2,000.00 -- maximum_contribution_base: $2,500.00 }
  ]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $500.00 -- minimum_contribution_base: $300.00 -- maximum_contribution_base: $500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $500.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $500.00 -- maximum_contribution_base: $900.00 }
  ]
  assertion result.reduced_table_applies = true
  assertion result.applicable_bracket.bracket_floor = $500.00
  assertion result.applicable_bracket.bracket_ceiling = Present content $999.99
  assertion result.applicable_bracket.minimum_contribution_base = $500.00
  assertion result.applicable_bracket.maximum_contribution_base = $900.00
```

```catala
#[test]
declaration scope Test_Ss_Reta_Bracket_General_One_Cent_Below_Second_Bracket_Floor:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Ss_Reta_Bracket_General_One_Cent_Below_Second_Bracket_Floor:
  # Art. 308.1.a) regla 1.ª: $1,499.99 no supera el techo del tramo 1 de la tabla general ($1,500.00)
  # y se queda en su base mínima $1,000.00 y máxima $1,500.00.
  definition result.monthly_average_net_income equals $1,499.99
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,500.00 -- bracket_ceiling: Present content $2,000.00 -- minimum_contribution_base: $1,500.00 -- maximum_contribution_base: $2,000.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $2,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $2,000.00 -- maximum_contribution_base: $2,500.00 }
  ]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $500.00 -- minimum_contribution_base: $300.00 -- maximum_contribution_base: $500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $500.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $500.00 -- maximum_contribution_base: $900.00 }
  ]
  assertion result.reduced_table_applies = false
  assertion result.applicable_bracket.bracket_floor = $1,000.00
  assertion result.applicable_bracket.bracket_ceiling = Present content $1,500.00
  assertion result.applicable_bracket.minimum_contribution_base = $1,000.00
  assertion result.applicable_bracket.maximum_contribution_base = $1,500.00
```

```catala
#[test]
declaration scope Test_Ss_Reta_Bracket_General_At_Second_Bracket_Floor_Belongs_To_First_Bracket:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Ss_Reta_Bracket_General_At_Second_Bracket_Floor_Belongs_To_First_Bracket:
  # ADR 003 §1.2: el suelo del tramo 2 coincide con el techo del tramo 1 y el límite pertenece al
  # tramo inferior, así que $1,500.00 cotiza con la base mínima $1,000.00 y máxima $1,500.00 del
  # tramo 1.
  definition result.monthly_average_net_income equals $1,500.00
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,500.00 -- bracket_ceiling: Present content $2,000.00 -- minimum_contribution_base: $1,500.00 -- maximum_contribution_base: $2,000.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $2,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $2,000.00 -- maximum_contribution_base: $2,500.00 }
  ]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $500.00 -- minimum_contribution_base: $300.00 -- maximum_contribution_base: $500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $500.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $500.00 -- maximum_contribution_base: $900.00 }
  ]
  assertion result.reduced_table_applies = false
  assertion result.applicable_bracket.bracket_floor = $1,000.00
  assertion result.applicable_bracket.bracket_ceiling = Present content $1,500.00
  assertion result.applicable_bracket.minimum_contribution_base = $1,000.00
  assertion result.applicable_bracket.maximum_contribution_base = $1,500.00
```

```catala
#[test]
declaration scope Test_Ss_Reta_Bracket_General_One_Cent_Above_Second_Bracket_Floor:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Ss_Reta_Bracket_General_One_Cent_Above_Second_Bracket_Floor:
  # Art. 308.1.a) regla 1.ª: $1,500.01 supera el techo del tramo 1 y entra en el tramo 2 de la tabla
  # general, con base mínima $1,500.00 y máxima $2,000.00.
  definition result.monthly_average_net_income equals $1,500.01
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,500.00 -- bracket_ceiling: Present content $2,000.00 -- minimum_contribution_base: $1,500.00 -- maximum_contribution_base: $2,000.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $2,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $2,000.00 -- maximum_contribution_base: $2,500.00 }
  ]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $500.00 -- minimum_contribution_base: $300.00 -- maximum_contribution_base: $500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $500.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $500.00 -- maximum_contribution_base: $900.00 }
  ]
  assertion result.reduced_table_applies = false
  assertion result.applicable_bracket.bracket_floor = $1,500.00
  assertion result.applicable_bracket.bracket_ceiling = Present content $2,000.00
  assertion result.applicable_bracket.minimum_contribution_base = $1,500.00
  assertion result.applicable_bracket.maximum_contribution_base = $2,000.00
```

```catala
#[test]
declaration scope Test_Ss_Reta_Bracket_General_At_Third_Bracket_Floor_Belongs_To_Second_Bracket:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Ss_Reta_Bracket_General_At_Third_Bracket_Floor_Belongs_To_Second_Bracket:
  # ADR 003 §1.2: $2,000.00 es el techo del tramo 2 y el suelo del tramo 3; el límite pertenece al
  # tramo inferior, así que aplica el tramo 2 (base mínima $1,500.00 y máxima $2,000.00).
  definition result.monthly_average_net_income equals $2,000.00
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,500.00 -- bracket_ceiling: Present content $2,000.00 -- minimum_contribution_base: $1,500.00 -- maximum_contribution_base: $2,000.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $2,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $2,000.00 -- maximum_contribution_base: $2,500.00 }
  ]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $500.00 -- minimum_contribution_base: $300.00 -- maximum_contribution_base: $500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $500.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $500.00 -- maximum_contribution_base: $900.00 }
  ]
  assertion result.reduced_table_applies = false
  assertion result.applicable_bracket.bracket_floor = $1,500.00
  assertion result.applicable_bracket.bracket_ceiling = Present content $2,000.00
  assertion result.applicable_bracket.minimum_contribution_base = $1,500.00
  assertion result.applicable_bracket.maximum_contribution_base = $2,000.00
```

```catala
#[test]
declaration scope Test_Ss_Reta_Bracket_General_One_Cent_Above_Third_Bracket_Floor:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Ss_Reta_Bracket_General_One_Cent_Above_Third_Bracket_Floor:
  # Art. 308.1.a) regla 1.ª: $2,000.01 ya no cabe en el tramo 2 y entra en el tramo 3, cuyo techo es
  # Absent y cuya base máxima es $2,500.00.
  definition result.monthly_average_net_income equals $2,000.01
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,500.00 -- bracket_ceiling: Present content $2,000.00 -- minimum_contribution_base: $1,500.00 -- maximum_contribution_base: $2,000.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $2,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $2,000.00 -- maximum_contribution_base: $2,500.00 }
  ]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $500.00 -- minimum_contribution_base: $300.00 -- maximum_contribution_base: $500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $500.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $500.00 -- maximum_contribution_base: $900.00 }
  ]
  assertion result.reduced_table_applies = false
  assertion result.applicable_bracket.bracket_floor = $2,000.00
  assertion result.applicable_bracket.bracket_ceiling = Absent
  assertion result.applicable_bracket.minimum_contribution_base = $2,000.00
  assertion result.applicable_bracket.maximum_contribution_base = $2,500.00
```

```catala
#[test]
declaration scope Test_Ss_Reta_Bracket_Open_Top_Bracket_Has_No_Ceiling:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Ss_Reta_Bracket_Open_Top_Bracket_Has_No_Ceiling:
  # Art. 308.1, párrafo tercero: los tramos son consecutivos y el último queda abierto por arriba
  # (bracket_ceiling Absent); un promedio de $5,000.00 cae en él y se le asigna su base mínima y su
  # base máxima.
  definition result.monthly_average_net_income equals $5,000.00
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,500.00 -- bracket_ceiling: Present content $2,000.00 -- minimum_contribution_base: $1,500.00 -- maximum_contribution_base: $2,000.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $2,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $2,000.00 -- maximum_contribution_base: $2,500.00 }
  ]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $500.00 -- minimum_contribution_base: $300.00 -- maximum_contribution_base: $500.00 };
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $500.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $500.00 -- maximum_contribution_base: $900.00 }
  ]
  assertion result.reduced_table_applies = false
  assertion result.applicable_bracket.bracket_floor = $2,000.00
  assertion result.applicable_bracket.bracket_ceiling = Absent
  assertion result.applicable_bracket.minimum_contribution_base = $2,000.00
  assertion result.applicable_bracket.maximum_contribution_base = $2,500.00
```

### 1.1. Tablas de un solo tramo (clase `empty_and_singleton_list`)

```catala
#[test]
declaration scope Test_Ss_Reta_Bracket_Single_Bracket_Tables:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Ss_Reta_Bracket_Single_Bracket_Tables:
  # Art. 308.1, párrafo tercero: nada obliga a que la tabla tenga más de un tramo. Con una tabla
  # general de un solo tramo abierto por arriba (suelo $1,000.00, que es la base mínima del Régimen
  # General del párrafo cuarto) y una tabla reducida de un solo tramo, un promedio de $1,200.00 usa
  # la tabla general y su único tramo. Es la evidencia de la lista de un solo elemento.
  definition result.monthly_average_net_income equals $1,200.00
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $2,500.00 }
  ]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $300.00 -- maximum_contribution_base: $900.00 }
  ]
  assertion result.reduced_table_applies = false
  assertion result.applicable_bracket.bracket_floor = $1,000.00
  assertion result.applicable_bracket.bracket_ceiling = Absent
  assertion result.applicable_bracket.minimum_contribution_base = $1,000.00
  assertion result.applicable_bracket.maximum_contribution_base = $2,500.00
```

## 2. Base de cotización (art. 308.1.a) reglas 1.ª a 5.ª)

Tramo de referencia sintético (suelo `$1,000.00`, techo `$1,500.00`, base mínima `$1,000.00`, base
máxima `$1,500.00`). Reglas aplicadas:

1. Reglas 1.ª y 3.ª: la base elegida se acota entre la base mínima y la base máxima del tramo.
2. Regla 4.ª: para los autónomos de las letras b) y e) y los familiares de la letra k) del art. 305.2
   la base no puede bajar de la base mínima de contingencias comunes del grupo 7 del Régimen General,
   y «bastará con haber figurado noventa días en alta»; `minimum_base_raised_to_group_7` vale `true`
   solo cuando la regla ha elevado efectivamente el mínimo aplicable y `false` en el resto, incluido
   el caso en que la base elegida ya superaba la del grupo 7 (ADR 028 §3.4).
3. Regla 5.ª: en el alta de oficio la base «será la base mínima del tramo 1 de la tabla general»,
   salvo que la Inspección haya fijado expresamente otra base **superior** —que entra por
   `chosen_contribution_base`, ADR 028 §3.3—. No es un suelo de la base elegida sino una fijación
   (ADR 028 §3.1).

```catala
#[test]
declaration scope Test_Ss_Reta_Base_Chosen_Zero_Is_Raised_To_Bracket_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_Chosen_Zero_Is_Raised_To_Bracket_Minimum:
  # Art. 308.1.a) reglas 1.ª y 3.ª: una base elegida de $0.00 no llega a la base mínima del tramo
  # ($1,000.00) y se acota a ella. El umbral $0 se prueba aquí y en su primer céntimo.
  definition result.chosen_contribution_base equals $0.00
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $900.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,000.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Ss_Reta_Base_First_Cent_Is_Raised_To_Bracket_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_First_Cent_Is_Raised_To_Bracket_Minimum:
  # Art. 308.1.a) reglas 1.ª y 3.ª: $0.01 sigue por debajo de la base mínima del tramo y se acota a
  # $1,000.00.
  definition result.chosen_contribution_base equals $0.01
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $900.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,000.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Ss_Reta_Base_One_Cent_Below_Bracket_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_One_Cent_Below_Bracket_Minimum:
  # Art. 308.1.a) reglas 1.ª y 3.ª: $999.99 es un céntimo menos que la base mínima del tramo y sube
  # a $1,000.00.
  definition result.chosen_contribution_base equals $999.99
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $900.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,000.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Ss_Reta_Base_Chosen_At_Bracket_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_Chosen_At_Bracket_Minimum:
  # Art. 308.1.a) reglas 1.ª y 3.ª: la base elegida coincide con la base mínima del tramo y no se
  # mueve.
  definition result.chosen_contribution_base equals $1,000.00
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $900.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,000.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Ss_Reta_Base_One_Cent_Above_Bracket_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_One_Cent_Above_Bracket_Minimum:
  # Art. 308.1.a) reglas 1.ª y 3.ª: dentro del tramo la base elegida se respeta, también el primer
  # céntimo por encima de la mínima.
  definition result.chosen_contribution_base equals $1,000.01
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $900.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,000.01
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Ss_Reta_Base_One_Cent_Below_Bracket_Maximum:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_One_Cent_Below_Bracket_Maximum:
  # Art. 308.1.a) reglas 1.ª y 3.ª: $1,499.99 cabe en el tramo y se respeta.
  definition result.chosen_contribution_base equals $1,499.99
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $900.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,499.99
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Ss_Reta_Base_Chosen_At_Bracket_Maximum:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_Chosen_At_Bracket_Maximum:
  # Art. 308.1.a) reglas 1.ª y 3.ª: la base elegida es la base máxima del tramo y no se mueve.
  definition result.chosen_contribution_base equals $1,500.00
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $900.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,500.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Ss_Reta_Base_One_Cent_Above_Bracket_Maximum:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_One_Cent_Above_Bracket_Maximum:
  # Art. 308.1.a) reglas 1.ª y 3.ª: la elección solo alcanza a las bases comprendidas en la tabla,
  # así que $1,500.01 se acota a la base máxima del tramo, $1,500.00.
  definition result.chosen_contribution_base equals $1,500.01
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $900.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,500.00
  assertion result.minimum_base_raised_to_group_7 = false
```

### 2.1. Regla 4.ª: los noventa días en alta y la base mínima del grupo 7

```catala
#[test]
declaration scope Test_Ss_Reta_Base_Group_7_Eighty_Nine_Days_Does_Not_Raise:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_Group_7_Eighty_Nine_Days_Does_Not_Raise:
  # Art. 308.1.a) regla 4.ª, párrafo segundo: «bastará con haber figurado noventa días en alta».
  # Con 89 días la base mínima del grupo 7 ($1,200.00) no se aplica y la base es la mínima del tramo.
  definition result.chosen_contribution_base equals $1,000.00
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $1,200.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals true
  definition result.days_registered_in_special_regime equals 89
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,000.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Ss_Reta_Base_Group_7_Ninety_Days_Raises_To_Group_7_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_Group_7_Ninety_Days_Raises_To_Group_7_Minimum:
  # Art. 308.1.a) regla 4.ª: con 90 días en alta y la base mínima del grupo 7 ($1,200.00) por encima
  # de la mínima del tramo ($1,000.00), la base no puede quedar por debajo de $1,200.00 y la regla
  # ha elevado el mínimo aplicable.
  definition result.chosen_contribution_base equals $1,000.00
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $1,200.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals true
  definition result.days_registered_in_special_regime equals 90
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,200.00
  assertion result.minimum_base_raised_to_group_7 = true
```

```catala
#[test]
declaration scope Test_Ss_Reta_Base_Group_7_Ninety_One_Days_Raises_To_Group_7_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_Group_7_Ninety_One_Days_Raises_To_Group_7_Minimum:
  # Art. 308.1.a) regla 4.ª: con 91 días se supera el umbral de los noventa y la base sube a la
  # mínima del grupo 7.
  definition result.chosen_contribution_base equals $1,000.00
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $1,200.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals true
  definition result.days_registered_in_special_regime equals 91
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,200.00
  assertion result.minimum_base_raised_to_group_7 = true
```

```catala
#[test]
declaration scope Test_Ss_Reta_Base_Group_7_Zero_Days_Does_Not_Raise:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_Group_7_Zero_Days_Does_Not_Raise:
  # Art. 308.1.a) regla 4.ª, párrafo segundo: sin ningún día en alta no se cumple el requisito y la
  # base mínima del grupo 7 no se aplica; la base elegida de $0.00 sube a la mínima del tramo.
  definition result.chosen_contribution_base equals $0.00
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $1,200.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals true
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,000.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Ss_Reta_Base_Group_7_Outside_Article_305_2_Does_Not_Raise:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_Group_7_Outside_Article_305_2_Does_Not_Raise:
  # Art. 308.1.a) regla 4.ª: la base mínima del grupo 7 solo alcanza a los autónomos de las letras
  # b) y e) del art. 305.2 y a los familiares de la letra k); con el booleano en falso y 90 días, el
  # mínimo del tramo sigue siendo $1,000.00.
  definition result.chosen_contribution_base equals $1,000.00
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $1,200.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 90
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,000.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Ss_Reta_Base_Group_7_One_Cent_Below_Bracket_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_Group_7_One_Cent_Below_Bracket_Minimum:
  # Art. 308.1.a) regla 4.ª: una base mínima del grupo 7 de $999.99 no supera la del tramo
  # ($1,000.00), así que no eleva nada; la base elegida se queda en la mínima del tramo.
  definition result.chosen_contribution_base equals $1,000.00
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $999.99
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals true
  definition result.days_registered_in_special_regime equals 90
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,000.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Ss_Reta_Base_Group_7_At_Bracket_Minimum_Does_Not_Raise:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_Group_7_At_Bracket_Minimum_Does_Not_Raise:
  # Art. 308.1.a) regla 4.ª con ADR 028 §3.4: si la base mínima del grupo 7 es igual a la del tramo
  # ($1,000.00), el mínimo aplicable no cambia y el booleano vale falso.
  definition result.chosen_contribution_base equals $1,000.00
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $1,000.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals true
  definition result.days_registered_in_special_regime equals 90
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,000.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Ss_Reta_Base_Group_7_One_Cent_Above_Bracket_Minimum_Raises:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_Group_7_One_Cent_Above_Bracket_Minimum_Raises:
  # Art. 308.1.a) regla 4.ª: un céntimo por encima de la mínima del tramo ya es un mínimo más alto y
  # la base sube a $1,000.01.
  definition result.chosen_contribution_base equals $1,000.00
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $1,000.01
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals true
  definition result.days_registered_in_special_regime equals 90
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,000.01
  assertion result.minimum_base_raised_to_group_7 = true
```

```catala
#[test]
declaration scope Test_Ss_Reta_Base_Group_7_Zero_Minimum_Does_Not_Raise:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_Group_7_Zero_Minimum_Does_Not_Raise:
  # Art. 308.1.a) regla 4.ª: una base mínima del grupo 7 de $0.00 no puede elevar la del tramo; la
  # base elegida de $0.00 sube a $1,000.00 por la base mínima del tramo.
  definition result.chosen_contribution_base equals $0.00
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $0.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals true
  definition result.days_registered_in_special_regime equals 90
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,000.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Ss_Reta_Base_Group_7_Chosen_Above_Group_7_Minimum_Is_Kept:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_Group_7_Chosen_Above_Group_7_Minimum_Is_Kept:
  # Art. 308.1.a) regla 4.ª con ADR 028 §3.4: la regla es un suelo, no una fijación; si la base
  # elegida ($1,300.00) ya superaba la del grupo 7 ($1,200.00), se conserva y el booleano vale falso.
  definition result.chosen_contribution_base equals $1,300.00
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $1,200.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals true
  definition result.days_registered_in_special_regime equals 90
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,300.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Ss_Reta_Base_Group_7_Raises_A_Chosen_Base_Inside_The_Bracket:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_Group_7_Raises_A_Chosen_Base_Inside_The_Bracket:
  # Art. 308.1.a) regla 4.ª: la base elegida ($1,100.00) cabe en el tramo pero queda por debajo de
  # la base mínima del grupo 7, y «no podrán elegir una base de cotización mensual inferior» a ella:
  # la base es $1,200.00 y la regla ha elevado el mínimo aplicable.
  definition result.chosen_contribution_base equals $1,100.00
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $1,200.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals true
  definition result.days_registered_in_special_regime equals 90
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,200.00
  assertion result.minimum_base_raised_to_group_7 = true
```

### 2.2. Regla 5.ª: el alta de oficio fija la base en la mínima del tramo 1 de la tabla general

```catala
#[test]
declaration scope Test_Ss_Reta_Base_Ex_Officio_Without_Inspection_Base_Uses_First_General_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_Ex_Officio_Without_Inspection_Base_Uses_First_General_Minimum:
  # Art. 308.1.a) regla 5.ª y ADR 028 §3.1 y §3.5: en el alta de oficio la base «será la base mínima
  # del tramo 1 de la tabla general»; sin base fijada por la Inspección, la base elegida no opera y
  # el importe es $1,000.00.
  definition result.chosen_contribution_base equals $0.00
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $900.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals true
  assertion result.contribution_base = $1,000.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Ss_Reta_Base_Ex_Officio_One_Cent_Below_First_General_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_Ex_Officio_One_Cent_Below_First_General_Minimum:
  # Art. 308.1.a) regla 5.ª: la salvedad solo admite «otra base de cotización mensual superior», de
  # modo que un importe de $999.99 no puede desplazar la mínima del tramo 1 ($1,000.00) y la base es
  # $1,000.00 tanto si la regla se lee como fijación (ADR 028 §3.1) como si se lee como el máximo de
  # los dos importes.
  definition result.chosen_contribution_base equals $999.99
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $900.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals true
  assertion result.contribution_base = $1,000.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Ss_Reta_Base_Ex_Officio_Inspection_Base_Above_First_General_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_Ex_Officio_Inspection_Base_Above_First_General_Minimum:
  # Art. 308.1.a) regla 5.ª, salvedad: alta de oficio a propuesta de la Inspección con otra base
  # «superior» fijada expresamente (ADR 028 §3.3, que la hace entrar por chosen_contribution_base).
  # $1,700.00 supera la mínima del tramo 1 y también la base máxima del tramo ($1,500.00): durante el
  # período de la regla 5.ª la base es la fijada, porque la regularización del párrafo c) no se aplica
  # y la elección está excluida por la regla 3.ª.
  definition result.chosen_contribution_base equals $1,700.00
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $900.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals true
  assertion result.contribution_base = $1,700.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Ss_Reta_Base_Ex_Officio_First_General_Minimum_One_Cent_Below:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_Ex_Officio_First_General_Minimum_One_Cent_Below:
  # Art. 308.1.a) regla 5.ª: el umbral es la base mínima del tramo 1 de la tabla general que aporta
  # el llamador; con esa mínima en $999.99 y sin base de la Inspección, la base es $999.99.
  definition result.chosen_contribution_base equals $0.00
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $999.99 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $999.99 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $900.00
  definition result.first_general_table_bracket_minimum_base equals $999.99
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals true
  assertion result.contribution_base = $999.99
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Ss_Reta_Base_Ex_Officio_First_General_Minimum_One_Cent_Above:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ss_Reta_Base_Ex_Officio_First_General_Minimum_One_Cent_Above:
  # Art. 308.1.a) regla 5.ª: con la base mínima del tramo 1 en $1,000.01 y sin base de la
  # Inspección, la base es $1,000.01.
  definition result.chosen_contribution_base equals $0.00
  definition result.applicable_bracket equals (Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.01 -- bracket_ceiling: Present content $1,500.00 -- minimum_contribution_base: $1,000.01 -- maximum_contribution_base: $1,500.00 })
  definition result.general_regime_group_7_minimum_base equals $900.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.01
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals true
  assertion result.contribution_base = $1,000.01
  assertion result.minimum_base_raised_to_group_7 = false
```

## 3. Cuota mensual (art. 308.1.b)

Tipos sintéticos del llamador, declarados aquí y en ningún sitio más: `CommonContingencies` con `10%`
y `20%` (aportación empresarial y del trabajador, que en el RETA son la misma persona: el tipo que
opera es su suma, el `30%`) y `CessationOfActivity` con `5%` y `15%` (suma `20%`). **No son los tipos
de 2026**: el art. 308.1.b) los remite a la Ley de Presupuestos Generales del Estado de cada ejercicio
(ADR 016 §1). La cuota de cada contingencia es un producto único base × (tipo empresarial + tipo del
trabajador) y la cuota mensual es la suma de esos céntimos exactos, sin un segundo redondeo (ADR 003
§3.c y §3.e.2); `money * decimal` redondea una vez al céntimo alejándose de cero (ADR 003 §3).

```catala
#[test]
declaration scope Test_Ss_Reta_Quota_Zero_Base_With_One_Rate:
  output result scope Ss_reta_contribution.SsRetaMonthlyQuota

scope Test_Ss_Reta_Quota_Zero_Base_With_One_Rate:
  # Art. 308.1.b): base $0.00; el producto es $0.00 con cualquier tipo. El umbral $0 se prueba aquí.
  definition result.contribution_base equals $0.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 10% -- employee_rate: 20% -- applies_to_overtime_remuneration: false }]
  assertion result.monthly_quota = $0.00
  assertion result.monthly_quota_by_contingency = [$0.00]
```

```catala
#[test]
declaration scope Test_Ss_Reta_Quota_First_Cent_Of_Base_Rounds_To_Zero:
  output result scope Ss_reta_contribution.SsRetaMonthlyQuota

scope Test_Ss_Reta_Quota_First_Cent_Of_Base_Rounds_To_Zero:
  # Art. 308.1.b): $0.01 × 30% = $0.003, que redondeado al céntimo es $0.00 (primer céntimo del
  # umbral $0).
  definition result.contribution_base equals $0.01
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 10% -- employee_rate: 20% -- applies_to_overtime_remuneration: false }]
  assertion result.monthly_quota = $0.00
  assertion result.monthly_quota_by_contingency = [$0.00]
```

```catala
#[test]
declaration scope Test_Ss_Reta_Quota_Exact_Cents_With_One_Rate:
  output result scope Ss_reta_contribution.SsRetaMonthlyQuota

scope Test_Ss_Reta_Quota_Exact_Cents_With_One_Rate:
  # Art. 308.1.b): $1,000.00 × (10% + 20%) = $1,000.00 × 30% = $300.00, céntimos exactos.
  definition result.contribution_base equals $1,000.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 10% -- employee_rate: 20% -- applies_to_overtime_remuneration: false }]
  assertion result.monthly_quota = $300.00
  assertion result.monthly_quota_by_contingency = [$300.00]
```

```catala
#[test]
declaration scope Test_Ss_Reta_Quota_Two_Contingencies_Sum_Of_Exact_Cents:
  output result scope Ss_reta_contribution.SsRetaMonthlyQuota

scope Test_Ss_Reta_Quota_Two_Contingencies_Sum_Of_Exact_Cents:
  # Art. 308.1.b), contingencias comunes y protección por cese de actividad: $1,000.00 × 30% = $300.00
  # y $1,000.00 × 20% = $200.00; la cuota mensual es su suma, $500.00.
  definition result.contribution_base equals $1,000.00
  definition result.contingency_rates equals [
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 10% -- employee_rate: 20% -- applies_to_overtime_remuneration: false };
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CessationOfActivity -- employer_rate: 5% -- employee_rate: 15% -- applies_to_overtime_remuneration: false }
  ]
  assertion result.monthly_quota = $500.00
  assertion result.monthly_quota_by_contingency = [$300.00; $200.00]
```

```catala
#[test]
declaration scope Test_Ss_Reta_Quota_Zero_Base_With_Two_Contingencies:
  output result scope Ss_reta_contribution.SsRetaMonthlyQuota

scope Test_Ss_Reta_Quota_Zero_Base_With_Two_Contingencies:
  # Art. 308.1.b): con base $0.00 ninguna de las dos contingencias genera cuota, pero la lista
  # conserva un elemento por contingencia declarada.
  definition result.contribution_base equals $0.00
  definition result.contingency_rates equals [
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 10% -- employee_rate: 20% -- applies_to_overtime_remuneration: false };
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CessationOfActivity -- employer_rate: 5% -- employee_rate: 15% -- applies_to_overtime_remuneration: false }
  ]
  assertion result.monthly_quota = $0.00
  assertion result.monthly_quota_by_contingency = [$0.00; $0.00]
```

```catala
#[test]
declaration scope Test_Ss_Reta_Quota_Empty_Rate_List:
  output result scope Ss_reta_contribution.SsRetaMonthlyQuota

scope Test_Ss_Reta_Quota_Empty_Rate_List:
  # Art. 308.1.b): sin ningún tipo que aplicar no hay producto que sumar y la cuota es $0.00 con la
  # lista de cuotas vacía. Es la evidencia de la lista vacía de la clase empty_and_singleton_list.
  definition result.contribution_base equals $1,000.00
  definition result.contingency_rates equals []
  assertion result.monthly_quota = $0.00
  assertion result.monthly_quota_by_contingency = []
```

```catala
#[test]
declaration scope Test_Ss_Reta_Quota_Half_Cent_Rounds_Away_From_Zero:
  output result scope Ss_reta_contribution.SsRetaMonthlyQuota

scope Test_Ss_Reta_Quota_Half_Cent_Rounds_Away_From_Zero:
  # Art. 308.1.b) con ADR 003 §3: $1,000.05 × 30% = $300.015, exactamente medio céntimo; el redondeo
  # de `money` aleja de cero, así que la cuota es $300.02 y no $300.01.
  definition result.contribution_base equals $1,000.05
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 10% -- employee_rate: 20% -- applies_to_overtime_remuneration: false }]
  assertion result.monthly_quota = $300.02
  assertion result.monthly_quota_by_contingency = [$300.02]
```

```catala
#[test]
declaration scope Test_Ss_Reta_Quota_Rounds_Each_Contingency_Once:
  output result scope Ss_reta_contribution.SsRetaMonthlyQuota

scope Test_Ss_Reta_Quota_Rounds_Each_Contingency_Once:
  # Art. 308.1.b) con ADR 003 §3.c: $1,234.56 × 30% = $370.368, que redondeado es $370.37, y
  # $1,234.56 × 20% = $246.912, que redondeado es $246.91; la cuota mensual es la suma de esos dos
  # céntimos exactos, $617.28, y no se vuelve a redondear la suma ni se recalcula desde la base.
  definition result.contribution_base equals $1,234.56
  definition result.contingency_rates equals [
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 10% -- employee_rate: 20% -- applies_to_overtime_remuneration: false };
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CessationOfActivity -- employer_rate: 5% -- employee_rate: 15% -- applies_to_overtime_remuneration: false }
  ]
  assertion result.monthly_quota = $617.28
  assertion result.monthly_quota_by_contingency = [$370.37; $246.91]
```

## 4. Lo que este oráculo deja expresamente sin aseverar

1. **La base que la Inspección fija un céntimo por encima de la mínima del tramo 1** (regla 5.ª,
   `chosen_contribution_base` `$1,000.01` con la mínima en `$1,000.00`). ADR 028 §3.1 lee la regla 5.ª
   como una fijación con la salvedad de una base «superior» —daría `$1,000.01`— y ADR 028 §3.5, al
   conservar la frontera anterior, escribe que `$999.99` y `$1,000.01` dan los dos `$1,000.00`. Los
   dos pasajes no coinciden en ese céntimo, así que el caso no se asevera hasta que se arbitre; los
   cuatro casos de la regla 5.ª que sí se aseveran (`$0.00`, `$999.99`, `$1,000.00` y `$1,700.00`) dan
   el mismo resultado en las dos lecturas.
2. **Una base fijada por la Inspección por debajo de la mínima cuando las dos lecturas difieren**: el
   único importe en que la lectura de fijación y la de máximo discreparían hacia abajo sería uno
   inferior a la mínima, y ADR 028 §3.5 lo declara fuera de dominio, porque el precepto solo admite
   «otra base de cotización mensual superior». El caso `$999.99` que sí se asevera da `$1,000.00` en
   todas las lecturas, y por eso se conserva.
3. **Una base mínima del grupo 7 superior a la base máxima del tramo** (regla 4.ª): el precepto no
   prevé que el mínimo del grupo 7 desborde el tramo que aporta el llamador, y el test no inventa un
   resultado para un dato de esa forma.
