> Using Ss_reta_contribution

> Using Ss_contribution_quota

# Tests (Coder) — W4-SS-04 RETA: tramo de la tabla, base de cotización elegida y cuota mensual

Fronteras de los tres *scopes* del módulo, con los cuatro puntos de `AGENTS.md` §3 en cada umbral
(`0` y su primer céntimo, `u - 0.01`, `u` y `u + 0.01`) y con las clases de entrada del ticket
(`negative_money` y `empty_and_singleton_list`, `edge_classes_strict: true`):

1. `SsRetaContributionBracket` (art. 308.1, párrafos tercero y cuarto, y regla 2.ª): la frontera de la
   tabla reducida —`u` es la base mínima de cotización del Régimen General, que es también el límite
   inferior de rendimientos del tramo 1 de la tabla general— en `$999.99` / `$1,000.00` / `$1,000.01`;
   el `$0.00` y el promedio negativo, que caen en el tramo 1 de la tabla reducida (ADR 028 §3.2); y
   los suelos y techos de los tramos intermedios en `u - 0.01`, `u` y `u + 0.01`, con el último tramo
   sin techo (`Absent`).
2. `SsRetaContributionBase` (reglas 1.ª a 5.ª): los dos topes del tramo en `u - 0.01`, `u` y
   `u + 0.01` —también con la base elegida en `$0.00`, en `$0.01` y negativa—, el umbral de los
   noventa días de la regla 4.ª en `89` / `90` / `91` y con la base mínima del grupo 7 por encima y
   por debajo de la del tramo, y la regla 5.ª del alta de oficio con base expresa superior, inferior
   e inexistente.
3. `SsRetaMonthlyQuota` (art. 308.1.b): la base en `$0.00`, `$0.01`, `$0.02` y negativa, con una y con
   dos contingencias y con la lista de tipos vacía.

**Todos los datos son sintéticos y declarados.** Las tablas de tramos y los tipos de cotización los
fija cada año la Ley de Presupuestos Generales del Estado, que no está en `sources/` (ADR 016 §1):
las tres tablas y los dos tipos de este fichero son un juego de prueba, no la tabla ni los tipos de
2026. Los nombres de contingencia son los del módulo `Ss_contribution_quota` y no llevan ningún
importe asociado.

Tabla general de prueba (tres tramos consecutivos, el último abierto por arriba):

| Tramo | Suelo | Techo | Base mínima | Base máxima |
| :--- | ---: | ---: | ---: | ---: |
| 1 | 1.000,00 | 1.300,00 | 1.000,00 | 1.300,00 |
| 2 | 1.300,00 | 1.700,00 | 1.200,00 | 1.700,00 |
| 3 | 1.700,00 | — | 1.500,00 | 2.000,00 |

Tabla reducida de prueba (un solo tramo, `empty_and_singleton_list`): suelo 500,00, techo 1.000,00,
base mínima 500,00 y base máxima 1.000,00. Base mínima de cotización del Régimen General de prueba
—y límite inferior de rendimientos del tramo 1 de la tabla general—: 1.000,00.

## 1. Tramo de la tabla y frontera de la tabla reducida (art. 308.1 y regla 2.ª)

```catala
#[test]
declaration scope Test_Bracket_Just_Below_General_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Bracket_Just_Below_General_Minimum:
  # Art. 308.1, párrafo cuarto, y regla 2.ª: un promedio de 999,99 queda «por debajo del importe de
  # aquellos que determinen la base mínima del tramo 1 de la tabla general» (1.000,00), así que rige
  # la tabla reducida y el tramo es el único de esa tabla. Frontera `u - 0.01`.
  definition result.monthly_average_net_income equals $999.99
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,000.00
      -- bracket_ceiling: Present content $1,300.00
      -- minimum_contribution_base: $1,000.00
      -- maximum_contribution_base: $1,300.00
    };
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,300.00
      -- bracket_ceiling: Present content $1,700.00
      -- minimum_contribution_base: $1,200.00
      -- maximum_contribution_base: $1,700.00
    };
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,700.00
      -- bracket_ceiling: Absent
      -- minimum_contribution_base: $1,500.00
      -- maximum_contribution_base: $2,000.00
    }]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $500.00
      -- bracket_ceiling: Present content $1,000.00
      -- minimum_contribution_base: $500.00
      -- maximum_contribution_base: $1,000.00
    }]
  assertion result.reduced_table_applies = true
  assertion result.applicable_bracket = Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $500.00
    -- bracket_ceiling: Present content $1,000.00
    -- minimum_contribution_base: $500.00
    -- maximum_contribution_base: $1,000.00
  }
```

```catala
#[test]
declaration scope Test_Bracket_At_General_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Bracket_At_General_Minimum:
  # Art. 308.1, párrafo cuarto: en el importe exacto (1.000,00) el promedio está en el límite
  # inferior del tramo 1 de la tabla general y no «por debajo» de él, así que no rige la tabla
  # reducida. Frontera `u`: la comparación es estricta.
  definition result.monthly_average_net_income equals $1,000.00
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,000.00
      -- bracket_ceiling: Present content $1,300.00
      -- minimum_contribution_base: $1,000.00
      -- maximum_contribution_base: $1,300.00
    };
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,300.00
      -- bracket_ceiling: Present content $1,700.00
      -- minimum_contribution_base: $1,200.00
      -- maximum_contribution_base: $1,700.00
    };
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,700.00
      -- bracket_ceiling: Absent
      -- minimum_contribution_base: $1,500.00
      -- maximum_contribution_base: $2,000.00
    }]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $500.00
      -- bracket_ceiling: Present content $1,000.00
      -- minimum_contribution_base: $500.00
      -- maximum_contribution_base: $1,000.00
    }]
  assertion result.reduced_table_applies = false
  assertion result.applicable_bracket = Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $1,000.00
    -- bracket_ceiling: Present content $1,300.00
    -- minimum_contribution_base: $1,000.00
    -- maximum_contribution_base: $1,300.00
  }
```

```catala
#[test]
declaration scope Test_Bracket_Just_Above_General_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Bracket_Just_Above_General_Minimum:
  # Frontera `u + 0.01` de la tabla reducida: 1.000,01 ya está dentro del tramo 1 de la tabla
  # general y por encima de su suelo.
  definition result.monthly_average_net_income equals $1,000.01
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,000.00
      -- bracket_ceiling: Present content $1,300.00
      -- minimum_contribution_base: $1,000.00
      -- maximum_contribution_base: $1,300.00
    };
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,300.00
      -- bracket_ceiling: Present content $1,700.00
      -- minimum_contribution_base: $1,200.00
      -- maximum_contribution_base: $1,700.00
    };
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,700.00
      -- bracket_ceiling: Absent
      -- minimum_contribution_base: $1,500.00
      -- maximum_contribution_base: $2,000.00
    }]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $500.00
      -- bracket_ceiling: Present content $1,000.00
      -- minimum_contribution_base: $500.00
      -- maximum_contribution_base: $1,000.00
    }]
  assertion result.reduced_table_applies = false
  assertion result.applicable_bracket.bracket_floor = $1,000.00
  assertion result.applicable_bracket.minimum_contribution_base = $1,000.00
```

```catala
#[test]
declaration scope Test_Bracket_Zero_Income:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Bracket_Zero_Income:
  # Art. 308.1.a) regla 2.ª con el ADR 028 §3.2: un promedio de 0,00 no supera ningún suelo, así
  # que cae en el tramo 1 de la tabla reducida y no queda sin tramo.
  definition result.monthly_average_net_income equals $0.00
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,000.00
      -- bracket_ceiling: Present content $1,300.00
      -- minimum_contribution_base: $1,000.00
      -- maximum_contribution_base: $1,300.00
    };
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,300.00
      -- bracket_ceiling: Present content $1,700.00
      -- minimum_contribution_base: $1,200.00
      -- maximum_contribution_base: $1,700.00
    };
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,700.00
      -- bracket_ceiling: Absent
      -- minimum_contribution_base: $1,500.00
      -- maximum_contribution_base: $2,000.00
    }]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $500.00
      -- bracket_ceiling: Present content $1,000.00
      -- minimum_contribution_base: $500.00
      -- maximum_contribution_base: $1,000.00
    }]
  assertion result.reduced_table_applies = true
  assertion result.applicable_bracket = Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $500.00
    -- bracket_ceiling: Present content $1,000.00
    -- minimum_contribution_base: $500.00
    -- maximum_contribution_base: $1,000.00
  }
```

```catala
#[test]
declaration scope Test_Bracket_Negative_Income:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Bracket_Negative_Income:
  # Clase `negative_money`: un rendimiento neto negativo sigue siendo un rendimiento computable
  # (art. 308.1.c) regla 2.ª) y cae en el tramo 1 de la tabla reducida, no en un tramo inexistente.
  definition result.monthly_average_net_income equals -$250.00
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,000.00
      -- bracket_ceiling: Absent
      -- minimum_contribution_base: $1,000.00
      -- maximum_contribution_base: $2,000.00
    }]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $500.00
      -- bracket_ceiling: Present content $1,000.00
      -- minimum_contribution_base: $500.00
      -- maximum_contribution_base: $1,000.00
    }]
  assertion result.reduced_table_applies = true
  assertion result.applicable_bracket.bracket_floor = $500.00
  assertion result.applicable_bracket.maximum_contribution_base = $1,000.00
```

```catala
#[test]
declaration scope Test_Bracket_At_First_Ceiling_Stays_In_Lower_Tramo:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Bracket_At_First_Ceiling_Stays_In_Lower_Tramo:
  # Art. 308.1, párrafo tercero, con ADR 003 §1.2 y ADR 028 §3.2: en una tabla de tramos
  # consecutivos el importe exacto del límite pertenece al tramo inferior, así que 1.300,00 —techo
  # del tramo 1 y suelo del tramo 2— rige el tramo 1. Frontera `u` del techo.
  definition result.monthly_average_net_income equals $1,300.00
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,000.00
      -- bracket_ceiling: Present content $1,300.00
      -- minimum_contribution_base: $1,000.00
      -- maximum_contribution_base: $1,300.00
    };
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,300.00
      -- bracket_ceiling: Present content $1,700.00
      -- minimum_contribution_base: $1,200.00
      -- maximum_contribution_base: $1,700.00
    };
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,700.00
      -- bracket_ceiling: Absent
      -- minimum_contribution_base: $1,500.00
      -- maximum_contribution_base: $2,000.00
    }]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $500.00
      -- bracket_ceiling: Present content $1,000.00
      -- minimum_contribution_base: $500.00
      -- maximum_contribution_base: $1,000.00
    }]
  assertion result.applicable_bracket = Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $1,000.00
    -- bracket_ceiling: Present content $1,300.00
    -- minimum_contribution_base: $1,000.00
    -- maximum_contribution_base: $1,300.00
  }
```

```catala
#[test]
declaration scope Test_Bracket_Just_Below_First_Ceiling:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Bracket_Just_Below_First_Ceiling:
  # Frontera `u - 0.01` del techo del tramo 1: 1.299,99 sigue en el tramo 1.
  definition result.monthly_average_net_income equals $1,299.99
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,000.00
      -- bracket_ceiling: Present content $1,300.00
      -- minimum_contribution_base: $1,000.00
      -- maximum_contribution_base: $1,300.00
    };
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,300.00
      -- bracket_ceiling: Present content $1,700.00
      -- minimum_contribution_base: $1,200.00
      -- maximum_contribution_base: $1,700.00
    };
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,700.00
      -- bracket_ceiling: Absent
      -- minimum_contribution_base: $1,500.00
      -- maximum_contribution_base: $2,000.00
    }]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $500.00
      -- bracket_ceiling: Present content $1,000.00
      -- minimum_contribution_base: $500.00
      -- maximum_contribution_base: $1,000.00
    }]
  assertion result.applicable_bracket.bracket_floor = $1,000.00
  assertion result.applicable_bracket.maximum_contribution_base = $1,300.00
```

```catala
#[test]
declaration scope Test_Bracket_Just_Above_First_Ceiling:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Bracket_Just_Above_First_Ceiling:
  # Frontera `u + 0.01` del techo del tramo 1: 1.300,01 ya está en el tramo 2.
  definition result.monthly_average_net_income equals $1,300.01
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,000.00
      -- bracket_ceiling: Present content $1,300.00
      -- minimum_contribution_base: $1,000.00
      -- maximum_contribution_base: $1,300.00
    };
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,300.00
      -- bracket_ceiling: Present content $1,700.00
      -- minimum_contribution_base: $1,200.00
      -- maximum_contribution_base: $1,700.00
    };
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,700.00
      -- bracket_ceiling: Absent
      -- minimum_contribution_base: $1,500.00
      -- maximum_contribution_base: $2,000.00
    }]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $500.00
      -- bracket_ceiling: Present content $1,000.00
      -- minimum_contribution_base: $500.00
      -- maximum_contribution_base: $1,000.00
    }]
  assertion result.applicable_bracket.bracket_floor = $1,300.00
  assertion result.applicable_bracket.minimum_contribution_base = $1,200.00
```

```catala
#[test]
declaration scope Test_Bracket_Open_Top_Tramo:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Bracket_Open_Top_Tramo:
  # Art. 308.1, párrafo tercero: el último tramo de la tabla no tiene techo. En 1.700,00 (suelo) y
  # en 5.000,00 (muy por encima) rige el tramo 3, que se publica con `bracket_ceiling` = Absent.
  definition result.monthly_average_net_income equals $5,000.00
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,000.00
      -- bracket_ceiling: Present content $1,300.00
      -- minimum_contribution_base: $1,000.00
      -- maximum_contribution_base: $1,300.00
    };
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,300.00
      -- bracket_ceiling: Present content $1,700.00
      -- minimum_contribution_base: $1,200.00
      -- maximum_contribution_base: $1,700.00
    };
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $1,700.00
      -- bracket_ceiling: Absent
      -- minimum_contribution_base: $1,500.00
      -- maximum_contribution_base: $2,000.00
    }]
  definition result.reduced_table_brackets equals [
    Ss_reta_contribution.SsRetaBracket {
      -- bracket_floor: $500.00
      -- bracket_ceiling: Present content $1,000.00
      -- minimum_contribution_base: $500.00
      -- maximum_contribution_base: $1,000.00
    }]
  assertion result.applicable_bracket = Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $1,700.00
    -- bracket_ceiling: Absent
    -- minimum_contribution_base: $1,500.00
    -- maximum_contribution_base: $2,000.00
  }
```

```catala
#[test]
declaration scope Test_Bracket_Empty_Table:
  output result scope Ss_reta_contribution.SsRetaContributionBracket

scope Test_Bracket_Empty_Table:
  # Clase `empty_and_singleton_list` y nota 8 del módulo: la Ley de Presupuestos Generales del Estado
  # no está en `sources/` (ADR 016 §1) y una tabla vacía no es un supuesto del art. 308.1. El
  # contrato congelado no tiene salida opcional, así que el `scope` publica el tramo neutro —suelo,
  # base mínima y base máxima en $0.00 y sin techo— en lugar de inventar un tramo; el llamador
  # distingue el caso mirando su propia tabla, no el resultado.
  definition result.monthly_average_net_income equals $0.00
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  definition result.general_table_brackets equals []
  definition result.reduced_table_brackets equals []
  assertion result.reduced_table_applies = true
  assertion result.applicable_bracket = Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $0.00
    -- bracket_ceiling: Absent
    -- minimum_contribution_base: $0.00
    -- maximum_contribution_base: $0.00
  }
```

## 2. Base de cotización elegida (reglas 1.ª a 5.ª)

El tramo aplicable de esta sección es el tramo 2 de la tabla de prueba (mínima 1.200,00, máxima
1.700,00), salvo donde se diga otra cosa.

```catala
#[test]
declaration scope Test_Base_Zero_Chosen:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Base_Zero_Chosen:
  # Reglas 1.ª a 3.ª: una base elegida de 0,00 no es una base del tramo; el mínimo del tramo la
  # eleva. El `$0` de la base elegida no deja la cotización en cero.
  definition result.chosen_contribution_base equals $0.00
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $1,300.00
    -- bracket_ceiling: Present content $1,700.00
    -- minimum_contribution_base: $1,200.00
    -- maximum_contribution_base: $1,700.00
  }
  definition result.general_regime_group_7_minimum_base equals $1,400.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,200.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Reta_Base_First_Cent:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Reta_Base_First_Cent:
  # Primer céntimo de la base elegida: sigue por debajo del mínimo del tramo.
  definition result.chosen_contribution_base equals $0.01
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $1,300.00
    -- bracket_ceiling: Present content $1,700.00
    -- minimum_contribution_base: $1,200.00
    -- maximum_contribution_base: $1,700.00
  }
  definition result.general_regime_group_7_minimum_base equals $1,400.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,200.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Base_Just_Below_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Base_Just_Below_Minimum:
  # Frontera inferior del tramo: 1.199,99 se eleva a la mínima del tramo.
  definition result.chosen_contribution_base equals $1,199.99
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $1,300.00
    -- bracket_ceiling: Present content $1,700.00
    -- minimum_contribution_base: $1,200.00
    -- maximum_contribution_base: $1,700.00
  }
  definition result.general_regime_group_7_minimum_base equals $1,400.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,200.00
```

```catala
#[test]
declaration scope Test_Base_At_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Base_At_Minimum:
  # Frontera `u` del mínimo del tramo: la base elegida es exactamente la mínima.
  definition result.chosen_contribution_base equals $1,200.00
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $1,300.00
    -- bracket_ceiling: Present content $1,700.00
    -- minimum_contribution_base: $1,200.00
    -- maximum_contribution_base: $1,700.00
  }
  definition result.general_regime_group_7_minimum_base equals $1,400.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,200.00
```

```catala
#[test]
declaration scope Test_Base_Just_Above_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Base_Just_Above_Minimum:
  # Frontera `u + 0.01` del mínimo del tramo: 1.200,01 ya es la base elegida, sin acotar.
  definition result.chosen_contribution_base equals $1,200.01
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $1,300.00
    -- bracket_ceiling: Present content $1,700.00
    -- minimum_contribution_base: $1,200.00
    -- maximum_contribution_base: $1,700.00
  }
  definition result.general_regime_group_7_minimum_base equals $1,400.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,200.01
```

```catala
#[test]
declaration scope Test_Base_Just_Below_Maximum:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Base_Just_Below_Maximum:
  # Frontera `u - 0.01` del tope máximo del tramo.
  definition result.chosen_contribution_base equals $1,699.99
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $1,300.00
    -- bracket_ceiling: Present content $1,700.00
    -- minimum_contribution_base: $1,200.00
    -- maximum_contribution_base: $1,700.00
  }
  definition result.general_regime_group_7_minimum_base equals $1,400.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,699.99
```

```catala
#[test]
declaration scope Test_Base_At_Maximum:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Base_At_Maximum:
  # Frontera `u` del tope máximo del tramo.
  definition result.chosen_contribution_base equals $1,700.00
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $1,300.00
    -- bracket_ceiling: Present content $1,700.00
    -- minimum_contribution_base: $1,200.00
    -- maximum_contribution_base: $1,700.00
  }
  definition result.general_regime_group_7_minimum_base equals $1,400.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,700.00
```

```catala
#[test]
declaration scope Test_Base_Just_Above_Maximum:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Base_Just_Above_Maximum:
  # Frontera `u + 0.01` del tope máximo del tramo: la base se acota en la máxima.
  definition result.chosen_contribution_base equals $1,700.01
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $1,300.00
    -- bracket_ceiling: Present content $1,700.00
    -- minimum_contribution_base: $1,200.00
    -- maximum_contribution_base: $1,700.00
  }
  definition result.general_regime_group_7_minimum_base equals $1,400.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,700.00
```

```catala
#[test]
declaration scope Test_Base_Negative_Chosen:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Base_Negative_Chosen:
  # Clase `negative_money`: una base elegida negativa es un dato fuera de dominio del llamador y el
  # mínimo del tramo la acota; el `scope` no la convierte en una cotización negativa.
  definition result.chosen_contribution_base equals -$10.00
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $1,300.00
    -- bracket_ceiling: Present content $1,700.00
    -- minimum_contribution_base: $1,200.00
    -- maximum_contribution_base: $1,700.00
  }
  definition result.general_regime_group_7_minimum_base equals $1,400.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,200.00
```

```catala
#[test]
declaration scope Test_Group7_At_Eighty_Nine_Days:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Group7_At_Eighty_Nine_Days:
  # Art. 308.1.a) regla 4.ª, párrafo segundo: «bastará con haber figurado noventa días en alta»;
  # con 89 días no se aplica la base mínima del grupo 7 y rige la del tramo.
  definition result.chosen_contribution_base equals $1,300.00
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $1,300.00
    -- bracket_ceiling: Present content $1,700.00
    -- minimum_contribution_base: $1,200.00
    -- maximum_contribution_base: $1,700.00
  }
  definition result.general_regime_group_7_minimum_base equals $1,400.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals true
  definition result.days_registered_in_special_regime equals 89
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,300.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Group7_At_Ninety_Days:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Group7_At_Ninety_Days:
  # Frontera `u` de los noventa días: con 90 días la base mínima del grupo 7 (1.400,00) se impone a
  # la base elegida (1.300,00), que es superior a la mínima del tramo (1.200,00).
  definition result.chosen_contribution_base equals $1,300.00
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $1,300.00
    -- bracket_ceiling: Present content $1,700.00
    -- minimum_contribution_base: $1,200.00
    -- maximum_contribution_base: $1,700.00
  }
  definition result.general_regime_group_7_minimum_base equals $1,400.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals true
  definition result.days_registered_in_special_regime equals 90
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,400.00
  assertion result.minimum_base_raised_to_group_7 = true
```

```catala
#[test]
declaration scope Test_Group7_At_Ninety_One_Days:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Group7_At_Ninety_One_Days:
  # Frontera `u + 1` de los noventa días: con 91 días la regla 4.ª sigue aplicándose.
  definition result.chosen_contribution_base equals $1,300.01
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $1,300.00
    -- bracket_ceiling: Present content $1,700.00
    -- minimum_contribution_base: $1,200.00
    -- maximum_contribution_base: $1,700.00
  }
  definition result.general_regime_group_7_minimum_base equals $1,400.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals true
  definition result.days_registered_in_special_regime equals 91
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,400.00
  assertion result.minimum_base_raised_to_group_7 = true
```

```catala
#[test]
declaration scope Test_Group7_Below_Bracket_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Group7_Below_Bracket_Minimum:
  # Regla 4.ª con ADR 028 §3.4: la base mínima del grupo 7 (1.100,00) no rebaja la mínima del tramo
  # (1.200,00), así que el mínimo del grupo 7 no es el que ha operado y la elevación efectiva es
  # falsa, aunque concurran el colectivo y los 120 días en alta.
  definition result.chosen_contribution_base equals $1,150.00
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $1,300.00
    -- bracket_ceiling: Present content $1,700.00
    -- minimum_contribution_base: $1,200.00
    -- maximum_contribution_base: $1,700.00
  }
  definition result.general_regime_group_7_minimum_base equals $1,100.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals true
  definition result.days_registered_in_special_regime equals 120
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,200.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Group7_Not_In_Collective:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Group7_Not_In_Collective:
  # Regla 4.ª: fuera de las letras b), e) y k) del art. 305.2 la base mínima del grupo 7 no se
  # aplica, aunque el trabajador lleve más de noventa días en alta.
  definition result.chosen_contribution_base equals $1,300.00
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $1,300.00
    -- bracket_ceiling: Present content $1,700.00
    -- minimum_contribution_base: $1,200.00
    -- maximum_contribution_base: $1,700.00
  }
  definition result.general_regime_group_7_minimum_base equals $1,400.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 200
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $1,300.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Ex_Officio_Without_Express_Base:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ex_Officio_Without_Express_Base:
  # Art. 308.1.a) regla 5.ª: en el alta de oficio, sin base fijada por la Inspección, la base es la
  # mínima del tramo 1 de la tabla general (1.000,00) y no la elegida (0,00).
  definition result.chosen_contribution_base equals $0.00
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $1,700.00
    -- bracket_ceiling: Absent
    -- minimum_contribution_base: $1,500.00
    -- maximum_contribution_base: $2,000.00
  }
  definition result.general_regime_group_7_minimum_base equals $1,400.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals true
  assertion result.contribution_base = $1,000.00
```

```catala
#[test]
declaration scope Test_Ex_Officio_With_Express_Base_Above:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ex_Officio_With_Express_Base_Above:
  # Regla 5.ª: «salvo que … la Inspección … hubiese fijado expresamente otra base de cotización
  # mensual superior». Con una base expresa de 1.050,00 se aplica esa y no la mínima del tramo 1.
  definition result.chosen_contribution_base equals $1,050.00
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $1,700.00
    -- bracket_ceiling: Absent
    -- minimum_contribution_base: $1,500.00
    -- maximum_contribution_base: $2,000.00
  }
  definition result.general_regime_group_7_minimum_base equals $1,400.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals true
  assertion result.contribution_base = $1,050.00
```

```catala
#[test]
declaration scope Test_Ex_Officio_With_Express_Base_Below:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ex_Officio_With_Express_Base_Below:
  # Regla 5.ª: una base expresa que no supera la mínima del tramo 1 no puede rebajarla; sigue
  # rigiendo la mínima del tramo 1 (1.000,00). El «superior» del precepto se aplica con `Money.max`.
  definition result.chosen_contribution_base equals $999.99
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $1,700.00
    -- bracket_ceiling: Absent
    -- minimum_contribution_base: $1,500.00
    -- maximum_contribution_base: $2,000.00
  }
  definition result.general_regime_group_7_minimum_base equals $1,400.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals true
  assertion result.contribution_base = $1,000.00
```

```catala
#[test]
declaration scope Test_Ex_Officio_Prevails_Over_Group7:
  output result scope Ss_reta_contribution.SsRetaContributionBase

scope Test_Ex_Officio_Prevails_Over_Group7:
  # Reglas 3.ª y 5.ª: en el período de alta de oficio la base no se elige, así que no opera el
  # mínimo de la regla 4.ª; la base aplicable es la mínima del tramo 1 (1.000,00) o la expresa
  # superior (1.100,00), no la mínima del grupo 7.
  definition result.chosen_contribution_base equals $1,100.00
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket {
    -- bracket_floor: $1,700.00
    -- bracket_ceiling: Absent
    -- minimum_contribution_base: $1,500.00
    -- maximum_contribution_base: $2,000.00
  }
  definition result.general_regime_group_7_minimum_base equals $1,400.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals true
  definition result.days_registered_in_special_regime equals 120
  definition result.ex_officio_registration equals true
  assertion result.contribution_base = $1,100.00
```

## 3. Cuota mensual (art. 308.1.b))

Tipos sintéticos declarados, no los de 2026: contingencia común con tipo total del 25 por ciento
(20 + 5) y contingencia profesional con tipo total del 2 por ciento (2 + 0).

```catala
#[test]
declaration scope Test_Quota_Zero_Base:
  output result scope Ss_reta_contribution.SsRetaMonthlyQuota

scope Test_Quota_Zero_Base:
  # Art. 308.1.b): sin base no hay cuota. El `$0` de la base da `$0.00` en cada contingencia.
  definition result.contribution_base equals $0.00
  definition result.contingency_rates equals [
    Ss_contribution_quota.SsContingencyRate {
      -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies
      -- employer_rate: 0.20
      -- employee_rate: 0.05
      -- applies_to_overtime_remuneration: false
    };
    Ss_contribution_quota.SsContingencyRate {
      -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.ProfessionalContingencies
      -- employer_rate: 0.02
      -- employee_rate: 0.00
      -- applies_to_overtime_remuneration: false
    }]
  assertion result.monthly_quota_by_contingency = [$0.00; $0.00]
  assertion result.monthly_quota = $0.00
```

```catala
#[test]
declaration scope Test_Quota_First_Cent_Base:
  output result scope Ss_reta_contribution.SsRetaMonthlyQuota

scope Test_Quota_First_Cent_Base:
  # Primer céntimo de base: 0,01 × 0,25 = 0,0025 y 0,01 × 0,02 = 0,0002, que redondean a $0.00
  # con el redondeo a dos decimales de cada producto (ADR 003 §3.c.2).
  definition result.contribution_base equals $0.01
  definition result.contingency_rates equals [
    Ss_contribution_quota.SsContingencyRate {
      -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies
      -- employer_rate: 0.20
      -- employee_rate: 0.05
      -- applies_to_overtime_remuneration: false
    };
    Ss_contribution_quota.SsContingencyRate {
      -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.ProfessionalContingencies
      -- employer_rate: 0.02
      -- employee_rate: 0.00
      -- applies_to_overtime_remuneration: false
    }]
  assertion result.monthly_quota_by_contingency = [$0.00; $0.00]
  assertion result.monthly_quota = $0.00
```

```catala
#[test]
declaration scope Test_Quota_Two_Cents_Base:
  output result scope Ss_reta_contribution.SsRetaMonthlyQuota

scope Test_Quota_Two_Cents_Base:
  # Frontera de redondeo del producto: 0,02 × 0,25 = 0,005, que redondea hacia fuera de cero a
  # $0.01 (ADR 003 §3.a y §3.c.2), y 0,02 × 0,02 = 0,0004, que redondea a $0.00.
  definition result.contribution_base equals $0.02
  definition result.contingency_rates equals [
    Ss_contribution_quota.SsContingencyRate {
      -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies
      -- employer_rate: 0.20
      -- employee_rate: 0.05
      -- applies_to_overtime_remuneration: false
    };
    Ss_contribution_quota.SsContingencyRate {
      -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.ProfessionalContingencies
      -- employer_rate: 0.02
      -- employee_rate: 0.00
      -- applies_to_overtime_remuneration: false
    }]
  assertion result.monthly_quota_by_contingency = [$0.01; $0.00]
  assertion result.monthly_quota = $0.01
```

```catala
#[test]
declaration scope Test_Quota_Ordinary_Base:
  output result scope Ss_reta_contribution.SsRetaMonthlyQuota

scope Test_Quota_Ordinary_Base:
  # Art. 308.1.b): 1.000,00 × 25 % = 250,00 y 1.000,00 × 2 % = 20,00; la cuota mensual es la suma
  # de las dos, sin un segundo redondeo.
  definition result.contribution_base equals $1,000.00
  definition result.contingency_rates equals [
    Ss_contribution_quota.SsContingencyRate {
      -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies
      -- employer_rate: 0.20
      -- employee_rate: 0.05
      -- applies_to_overtime_remuneration: false
    };
    Ss_contribution_quota.SsContingencyRate {
      -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.ProfessionalContingencies
      -- employer_rate: 0.02
      -- employee_rate: 0.00
      -- applies_to_overtime_remuneration: false
    }]
  assertion result.monthly_quota_by_contingency = [$250.00; $20.00]
  assertion result.monthly_quota = $270.00
```

```catala
#[test]
declaration scope Test_Quota_Negative_Base:
  output result scope Ss_reta_contribution.SsRetaMonthlyQuota

scope Test_Quota_Negative_Base:
  # Clase `negative_money` y ADR 028 §0.2: el art. 308.1.b) no tiene cláusula de no negatividad, así
  # que la cuota conserva el signo del producto y no se acota en `$0`.
  definition result.contribution_base equals -$100.00
  definition result.contingency_rates equals [
    Ss_contribution_quota.SsContingencyRate {
      -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies
      -- employer_rate: 0.20
      -- employee_rate: 0.05
      -- applies_to_overtime_remuneration: false
    };
    Ss_contribution_quota.SsContingencyRate {
      -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.ProfessionalContingencies
      -- employer_rate: 0.02
      -- employee_rate: 0.00
      -- applies_to_overtime_remuneration: false
    }]
  assertion result.monthly_quota_by_contingency = [-$25.00; -$2.00]
  assertion result.monthly_quota = -$27.00
```

```catala
#[test]
declaration scope Test_Quota_Empty_Rates:
  output result scope Ss_reta_contribution.SsRetaMonthlyQuota

scope Test_Quota_Empty_Rates:
  # Clase `empty_and_singleton_list`: sin tipos no hay cuota que aplicar y la lista de cuotas por
  # contingencia es vacía; `Money.sum` de la lista vacía es `$0.00`. Un llamador sin la tabla de
  # tipos de 2026 no obtiene una estimación: obtiene cero contingencias.
  definition result.contribution_base equals $1,000.00
  definition result.contingency_rates equals []
  assertion number of result.monthly_quota_by_contingency = 0
  assertion result.monthly_quota = $0.00
```

```catala
#[test]
declaration scope Test_Quota_Single_Rate:
  output result scope Ss_reta_contribution.SsRetaMonthlyQuota

scope Test_Quota_Single_Rate:
  # Clase `empty_and_singleton_list`: una sola contingencia; la cuota total es la de esa
  # contingencia y la lista tiene un elemento.
  definition result.contribution_base equals $1,000.00
  definition result.contingency_rates equals [
    Ss_contribution_quota.SsContingencyRate {
      -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies
      -- employer_rate: 0.20
      -- employee_rate: 0.05
      -- applies_to_overtime_remuneration: false
    }]
  assertion number of result.monthly_quota_by_contingency = 1
  assertion result.monthly_quota_by_contingency = [$250.00]
  assertion result.monthly_quota = $250.00
```
