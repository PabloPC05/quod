> Using BalearicIslands_care_deductions
> Using Fiscal_types

# Tests de frontera (Coder) — W2-IB-11. Deducción por conciliación de menores de seis años (art. 6
# bis) y deducción por gastos de mayores de 65 años o personas con discapacidad (art. 6 quinquies)

Umbrales del ticket, cada uno en `u - 0,01`, `u` y `u + 0,01`:

- **660,00 euros**, el tope del art. 6 quinquies.1 y del art. 6 bis.1. No se compara con ninguna
  base: recorta el resultado de aplicar el 40 %, así que la frontera se mide en la deducción
  —659,99, 660,00 y 660,01 euros— y se alcanza con 1.649,97 (40 % = 659,988), 1.650,00 (660,00) y
  1.650,03 euros de gasto (660,012, que el tope deja en 660,00). El céntimo `$660.01` de gasto fija
  además el otro lado del umbral, el de un gasto que no llega al tope.
- **900,00 euros**, el tope del art. 6 bis.6, con el mismo criterio sobre el 50 %: 1.799,98 de gasto
  da 899,99, 1.800,00 da 900,00 y 1.800,02 da 900,01, que el tope recorta.
- **33.000,00 y 52.800,00 euros** de los arts. 6 bis.2.b) y 6 quinquies.2.a), medidos sobre la suma
  de las bases imponible general y del ahorro, en tributación individual y conjunta.
- **39.600,00 y 63.360,00 euros**, los dos límites anteriores incrementados un 20 % para las
  familias numerosas y monoparentales del art. 6 bis.6, párrafo segundo, en individual y en conjunta.
- **42.900,00 y 68.640,00 euros**, los mismos límites incrementados un 30 % para las familias
  numerosas de categoría especial.
- **36 años**: 35 años cumplidos entran en el tramo del 50 % y 36 no (`completed_age < 36`, ADR 002 y
  ADR 003 §1.3), con el año justo del devengo como caso límite.
- **6 años**: es el contador `days_under_six` que entrega el llamador, ya depurado con
  `completed_age < 6` a cada fecha (ADR 003 §1.3); su efecto en el módulo se prueba por el extremo
  del prorrateo, 0 días y el año entero.
- **365 días** del art. 6 bis.5: 364, 365 y 366 días de un año natural de 365, y el año bisiesto de
  366 con 365 días contados.
- **183 días** del art. 6 bis.6: 182, 183 y 184 días de alta como autónomo.

El 40 % y el 50 % se prueban en su valor exacto y en la combinación que los hace cambiar de lado
(por debajo y por encima del tope, con y sin las circunstancias del apartado 6). Los `$0` aparecen en
`$0.00` y `$0.01` en cada magnitud de dinero que el módulo recibe: gasto, bases imponibles y gasto
del propio contribuyente.

Las tres clases de entrada del ticket se cubren así: `negative_money`, con una base imponible
general negativa —que se conserva con su signo y cumple el límite (ADR 003 §4.1)— y con gastos
negativos, que la deducción acota en `$0`; `zero_divisor`, con `taxpayers_sharing_deduction` a 0 en
los dos artículos y con `period_days` a 0 en el prorrateo del art. 6 bis.5 —precondiciones que el
módulo blinda con `Integer.max of (…, 1)`—; `empty_and_singleton_list`, con la lista de personas a
cargo vacía y con un solo elemento; `boundary_dates`, con la fecha de devengo del 31 de diciembre y
con un aniversario del 29 de febrero en año no bisiesto.

Los importes esperados están calculados a mano desde los arts. 6 bis y 6 quinquies del Decreto
Legislativo 1/2014, sin ejecutar el módulo.

## Artículo 6 quinquies — 40 % con un límite de 660 euros por persona de la lista

```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Sin_Personas_Sin_Gasto:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Sin_Personas_Sin_Gasto:
  # Art. 6 quinquies.1: una lista vacía de personas a cargo y un gasto propio de $0 dejan la
  # deducción en $0, que es el suelo de toda deducción en cuota (ADR 003 §4.1). Es el extremo
  # vacío de la clase `empty_and_singleton_list`.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Sin_Personas_Gasto_Propio:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Sin_Personas_Gasto_Propio:
  # Art. 6 quinquies.1: los servicios pueden prestarse «al contribuyente o a cada uno de los
  # ascendientes», de modo que el gasto del propio declarante da derecho con su tope de 660 euros y
  # sin reparto: 40 % x 1.000,00 = 400,00.
  definition result.care_expenses equals $1,000.00
  definition result.care_recipients equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Una_Persona_Dos_Contribuyentes:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Una_Persona_Dos_Contribuyentes:
  # Caso de control de ADR 006 §18: una persona con 1.000,00 de gasto y dos contribuyentes da
  # min(400,00; 660,00) / 2 = 200,00 (no 330,00, que sería prorratear el tope).
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals [
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: $1,000.00
      -- taxpayers_sharing_deduction: 2
    }
  ]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Una_Persona_Tope_Alcanzado:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Una_Persona_Tope_Alcanzado:
  # Caso de control de ADR 006 §18: 40 % x 2.000,00 = 800,00 supera el tope, que se acota antes
  # de repartir: 660,00 / 2 = 330,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals [
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: $2,000.00
      -- taxpayers_sharing_deduction: 2
    }
  ]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $330.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Gasto_Cero:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Gasto_Cero:
  # El $0 de la magnitud: sin gasto no hay deducción aunque se cumpla el límite de renta.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals [
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: $0.00
      -- taxpayers_sharing_deduction: 1
    }
  ]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Gasto_Un_Centimo:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Gasto_Un_Centimo:
  # El $0,01 de la magnitud: el 40 % de un céntimo son 0,004 euros, que no llegan a un céntimo
  # de deducción (ADR 003 §3.d.1).
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals [
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: $0.01
      -- taxpayers_sharing_deduction: 1
    }
  ]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Gasto_Negativo:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Gasto_Negativo:
  # Clase `negative_money`: un gasto negativo está fuera del dominio del llamador; la deducción
  # es una minoración de cuota y cada sumando lleva su suelo en 0 (ADR 003 §4.1).
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals [
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: -$1,000.00
      -- taxpayers_sharing_deduction: 1
    }
  ]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Divisor_Cero:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Divisor_Cero:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction` a 0 incumple la precondición entero >= 1
  # del contrato y el divisor se blinda con `Integer.max of (…, 1)` (ADR 003 §4.4), de modo que la
  # persona aporta el 40 % íntegro: 400,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals [
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: $1,000.00
      -- taxpayers_sharing_deduction: 0
    }
  ]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Tope_660_Frontera_Baja:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Tope_660_Frontera_Baja:
  # Frontera del tope de 660 euros por debajo: 40 % x 1.649,97 = 659,988, que redondea a
  # 659,99 y no llega al límite.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals [
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: $1,649.97
      -- taxpayers_sharing_deduction: 1
    }
  ]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $659.99
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Tope_660_Frontera:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Tope_660_Frontera:
  # Frontera del tope de 660 euros en el valor exacto: 40 % x 1.650,00 = 660,00, que el límite
  # admite entero.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals [
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: $1,650.00
      -- taxpayers_sharing_deduction: 1
    }
  ]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $660.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Tope_660_Frontera_Alta:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Tope_660_Frontera_Alta:
  # Frontera del tope de 660 euros por arriba: 40 % x 1.650,03 = 660,012, que el límite recorta
  # en 660,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals [
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: $1,650.03
      -- taxpayers_sharing_deduction: 1
    }
  ]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $660.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Gasto_660_01:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Gasto_660_01:
  # El céntimo siguiente al tope como gasto: 40 % x 660,01 = 264,004, que redondea a 264,00 y
  # queda muy por debajo de los 660,00 de límite.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals [
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: $660.01
      -- taxpayers_sharing_deduction: 1
    }
  ]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $264.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Base_Individual_32999_99:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Base_Individual_32999_99:
  # Art. 6 quinquies.2.a): base imponible total de 32.999,99 euros, un céntimo por debajo del
  # límite individual de 33.000,00, que se cumple.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals [
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: $1,000.00
      -- taxpayers_sharing_deduction: 1
    }
  ]
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Base_Individual_33000:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Base_Individual_33000:
  # Art. 6 quinquies.2.a): «no puede superar» es `<=` (ADR 003 §1.1), de modo que 33.000,00
  # euros exactos en tributación individual sí dan derecho.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals [
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: $1,000.00
      -- taxpayers_sharing_deduction: 1
    }
  ]
  definition result.general_tax_base equals $33,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Base_Individual_33000_01:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Base_Individual_33000_01:
  # Art. 6 quinquies.2.a): 33.000,01 euros superan el límite individual y la deducción es $0.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals [
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: $1,000.00
      -- taxpayers_sharing_deduction: 1
    }
  ]
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Base_Repartida_En_Las_Dos:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Base_Repartida_En_Las_Dos:
  # Art. 6 quinquies.2.a): la base imponible total es la suma de la general y la del ahorro y se
  # compara en `decimal` (ADR 003 §3.a): 20.000,01 + 12.999,99 = 33.000,00, justo el límite.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals [
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: $1,000.00
      -- taxpayers_sharing_deduction: 1
    }
  ]
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $12,999.99
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Base_Conjunta_52799_99:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Base_Conjunta_52799_99:
  # Art. 6 quinquies.2.a): 52.799,99 euros en tributación conjunta quedan por debajo del límite
  # de 52.800,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals [
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: $1,000.00
      -- taxpayers_sharing_deduction: 1
    }
  ]
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.elderly_or_disabled_care_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Base_Conjunta_52800:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Base_Conjunta_52800:
  # Art. 6 quinquies.2.a): 52.800,00 euros exactos en tributación conjunta cumplen el límite.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals [
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: $1,000.00
      -- taxpayers_sharing_deduction: 1
    }
  ]
  definition result.general_tax_base equals $52,800.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.elderly_or_disabled_care_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Base_Conjunta_52800_01:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Base_Conjunta_52800_01:
  # Art. 6 quinquies.2.a): 52.800,01 euros en tributación conjunta superan el límite y la
  # deducción es $0.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals [
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: $1,000.00
      -- taxpayers_sharing_deduction: 1
    }
  ]
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.elderly_or_disabled_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Base_Negativa:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Base_Negativa:
  # Clase `negative_money`: una base imponible general negativa se conserva con su signo (art.
  # 48.a LIRPF y ADR 003 §4.1) y deja la suma muy por debajo del límite.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals [
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: $1,000.00
      -- taxpayers_sharing_deduction: 1
    }
  ]
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Bases_Cero_Y_Un_Centimo:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Bases_Cero_Y_Un_Centimo:
  # Las dos bases imponibles en `$0` (ahorro) y `$0.01` (general, parcial): el límite se cumple
  # con holgura y la deducción no cambia.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals [
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: $1,000.00
      -- taxpayers_sharing_deduction: 1
    }
  ]
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Dos_Personas:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Dos_Personas:
  # Art. 6 quinquies.1 y .5: el tope es por persona, así que la lista suma sumandos ya acotados:
  # min(400,00; 660,00) / 2 + min(800,00; 660,00) / 1 = 200,00 + 660,00 = 860,00.
  definition result.care_expenses equals $0.00
  definition result.care_recipients equals [
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: $1,000.00
      -- taxpayers_sharing_deduction: 2
    };
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: $2,000.00
      -- taxpayers_sharing_deduction: 1
    }
  ]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $860.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Quinquies_Gasto_Propio_Y_Una_Persona:
  output result scope BalearicIslands_care_deductions.BalearicIslandsElderlyOrDisabledCareDeduction
scope Test_W2IB11_Art6Quinquies_Gasto_Propio_Y_Una_Persona:
  # Art. 6 quinquies.1: el gasto del propio contribuyente y el de una persona a su cargo se suman,
  # cada uno con su tope: 400,00 + 400,00 = 800,00.
  definition result.care_expenses equals $1,000.00
  definition result.care_recipients equals [
    BalearicIslands_care_deductions.BalearicIslandsCareRecipient {
      -- care_expenses: $1,000.00
      -- taxpayers_sharing_deduction: 1
    }
  ]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.elderly_or_disabled_care_deduction = $800.00
```

## Artículo 6 bis — 40 % o 50 % con un límite de 660 o 900 euros prorrateado por días


```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Base_40_Por_Ciento:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Base_40_Por_Ciento:
  # Art. 6 bis.1: 40 % x 1.000,00 = 400,00, con los 365 días del año, un solo contribuyente y
  # todas las bases por debajo del límite.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Edad_35:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Edad_35:
  # Art. 6 bis.6: «Cuando el contribuyente sea menor de 36 años» abre el 50 % con un máximo de
  # 900 euros. Nacido el 15 de junio de 1991, el 31 de diciembre de 2026 tiene 35 años cumplidos:
  # 50 % x 1.000,00 = 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Edad_36:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Edad_36:
  # Art. 6 bis.6: la frontera de los 36 años por arriba. Nacido el 15 de junio de 1990, el 31 de
  # diciembre de 2026 tiene 36 años cumplidos, no es «menor de 36 años» y se queda en el 40 %:
  # 400,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Edad_37:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Edad_37:
  # Art. 6 bis.6: 37 años cumplidos al devengo, fuera del tramo reforzado: 400,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1989-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Edad_Cumplida_El_Dia_Del_Devengo:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Edad_Cumplida_El_Dia_Del_Devengo:
  # Art. 6 bis.6 y ADR 003 §1.3: quien cumple los 36 años exactamente el 31 de diciembre del
  # devengo ya no es menor de 36 (`completed_age < 36` es falso en el aniversario) y se queda en el
  # 40 %: 400,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Edad_Un_Dia_Antes_Del_Devengo:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Edad_Un_Dia_Antes_Del_Devengo:
  # Art. 6 bis.6 y ADR 003 §1.3: nacido el 1 de enero de 1991, el 31 de diciembre de 2026 tiene
  # 35 años cumplidos (el aniversario de 2026 ya pasó) y entra en el tramo del 50 %: 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Nacido_29_Febrero:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Nacido_29_Febrero:
  # ADR 003 §2.2 y clase `boundary_dates`: el aniversario del 29 de febrero se recorta al 28 de
  # febrero en los años no bisiestos, así que el 28 de febrero de 2026 el contribuyente nacido el 29
  # de febrero de 1988 tiene 38 años cumplidos y no entra en el tramo reforzado: 400,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2026-02-28|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Discapacidad_Entre_33_Y_65:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Discapacidad_Entre_33_Y_65:
  # Art. 6 bis.6: «tenga reconocido un grado de discapacidad igual o superior al 33 %» es un
  # `DisabilityLevel` distinto de `None` (art. 60.3 LIRPF): 50 % x 1.000,00 = 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals Between33And65
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Discapacidad_Al_Menos_65:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Discapacidad_Al_Menos_65:
  # Art. 6 bis.6: el grado del 65 % o más también abre el tramo reforzado: 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals AtLeast65
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Minimo_Por_Discapacidad:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Minimo_Por_Discapacidad:
  # Art. 6 bis.6: «tenga derecho al mínimo por discapacidad de ascendientes o descendientes»,
  # hecho ya calificado por el llamador, abre el tramo reforzado: 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Familia_Numerosa_General:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Familia_Numerosa_General:
  # Art. 6 bis.6: integrar una familia numerosa del art. 6 de la Ley 8/2018 o una monoparental
  # del art. 7.7 abre el tramo del 50 %: 500,00, con el límite de renta incrementado un 20 %.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Familia_Numerosa_Especial:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Familia_Numerosa_Especial:
  # Art. 6 bis.6, párrafo segundo: la categoría especial abre el tramo del 50 % (500,00) y
  # además incrementa el límite de renta un 30 %.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Autonomo_182_Dias:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Autonomo_182_Dias:
  # Art. 6 bis.6: 182 días de alta como autónomo, uno por debajo del mínimo legal, no abren el
  # tramo reforzado: 40 % x 1.000,00 = 400,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 182
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Autonomo_183_Dias:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Autonomo_183_Dias:
  # Art. 6 bis.6: «un mínimo de 183 días» es `>= 183`: con 183 días de alta el contribuyente
  # entra en el tramo del 50 %: 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 183
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Autonomo_184_Dias:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Autonomo_184_Dias:
  # Art. 6 bis.6: 184 días de alta, por encima del mínimo, siguen dando el tramo del 50 %: 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 184
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Dias_Cero:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Dias_Cero:
  # Art. 6 bis.5: si ningún descendiente fue menor de seis años durante el año natural el
  # contador llega a 0, el tope se anula y la deducción es $0, con independencia del gasto.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 0
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Dias_364:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Dias_364:
  # Art. 6 bis.5: 364 días de 365 prorratean el tope a 660 x 364 / 365 = 658,1917…, que acota
  # el 40 % del gasto de 2.000,00 (800,00) en 658,19.
  definition result.childcare_expenses equals $2,000.00
  definition result.days_under_six equals 364
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $658.19
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Dias_365:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Dias_365:
  # Art. 6 bis.5: los 365 días de un año natural de 365 dejan el tope entero, 660,00, que acota
  # el 40 % de 2.000,00 (800,00).
  definition result.childcare_expenses equals $2,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $660.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Periodo_366_Dias_365:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Periodo_366_Dias_365:
  # Art. 6 bis.5 y año bisiesto: 365 días contados sobre un período de 366 prorratean el tope a
  # 660 x 365 / 366 = 658,1967…, que acota el 40 % de 2.000,00 en 658,20.
  definition result.childcare_expenses equals $2,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 366
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $658.20
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Periodo_366_Completo:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Periodo_366_Completo:
  # Art. 6 bis.5: el año bisiesto entero, 366 días de 366, deja el tope en 660,00.
  definition result.childcare_expenses equals $2,000.00
  definition result.days_under_six equals 366
  definition result.period_days equals 366
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $660.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Periodo_Cero_Dias_Cero:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Periodo_Cero_Dias_Cero:
  # Clase `zero_divisor`: `period_days` a 0 incumple la precondición positiva y el divisor se
  # blinda con `Integer.max of (…, 1)`; con 0 días contados la deducción es $0 y el cociente no
  # llega a evaluarse con denominador cero (ADR 003 §4.4).
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 0
  definition result.period_days equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Periodo_Cero_Dias_De_Mas:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Periodo_Cero_Dias_De_Mas:
  # Clase `zero_divisor`: el período 0 se sustituye por 1 para evitar división por cero
  # (ADR 003 §4.4). La suma de 400 días se conserva: 40 % x 2.000,00 = 800,00.
  definition result.childcare_expenses equals $2,000.00
  definition result.days_under_six equals 400
  definition result.period_days equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $800.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Contribuyentes_Cero:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Contribuyentes_Cero:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction` a 0 incumple la precondición entero >= 1
  # del art. 6 bis.4 y el divisor se blinda (ADR 003 §4.4): la deducción no se multiplica, queda en
  # 400,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 0
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Dos_Contribuyentes:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Dos_Contribuyentes:
  # Caso de control de ADR 006 §18: contribuyente de 40 años, 1.000,00 de gasto, 365 días de
  # 365 y dos contribuyentes: min(400,00; 660,00) / 2 = 200,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 2
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Tope_660_Frontera_Baja:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Tope_660_Frontera_Baja:
  # Frontera del tope de 660 euros por debajo: 40 % x 1.649,97 = 659,988, que redondea a
  # 659,99 sin alcanzar el límite.
  definition result.childcare_expenses equals $1,649.97
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $659.99
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Tope_660_Frontera:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Tope_660_Frontera:
  # Frontera del tope de 660 euros en el valor exacto: 40 % x 1.650,00 = 660,00.
  definition result.childcare_expenses equals $1,650.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $660.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Tope_660_Frontera_Alta:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Tope_660_Frontera_Alta:
  # Frontera del tope de 660 euros por arriba: 40 % x 1.650,03 = 660,012, que el límite recorta
  # en 660,00.
  definition result.childcare_expenses equals $1,650.03
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $660.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Gasto_660_01:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Gasto_660_01:
  # El céntimo siguiente al tope como gasto: 40 % x 660,01 = 264,004, que redondea a 264,00.
  definition result.childcare_expenses equals $660.01
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $264.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Tope_900_Frontera_Baja:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Tope_900_Frontera_Baja:
  # Frontera del tope de 900 euros del art. 6 bis.6 por debajo: con el tramo del 50 %, 50 % x
  # 1.799,98 = 899,99.
  definition result.childcare_expenses equals $1,799.98
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $899.99
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Tope_900_Frontera:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Tope_900_Frontera:
  # Frontera del tope de 900 euros en el valor exacto: 50 % x 1.800,00 = 900,00.
  definition result.childcare_expenses equals $1,800.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Tope_900_Frontera_Alta:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Tope_900_Frontera_Alta:
  # Frontera del tope de 900 euros por arriba: 50 % x 1.800,02 = 900,01, que el límite recorta
  # en 900,00.
  definition result.childcare_expenses equals $1,800.02
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $900.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Gasto_900_01:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Gasto_900_01:
  # El céntimo siguiente al tope de 900 como gasto, en el tramo del 50 %: 50 % x 900,01 =
  # 450,005, que redondea al alza a 450,01 (ADR 003 §3.d.4).
  definition result.childcare_expenses equals $900.01
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $450.01
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Base_Individual_32999_99:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Base_Individual_32999_99:
  # Art. 6 bis.2.b): 32.999,99 euros de base imponible total, un céntimo por debajo del límite
  # individual de 33.000,00, que se cumple con el tramo general del 40 %: 400,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Base_Individual_33000:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Base_Individual_33000:
  # Art. 6 bis.2.b): «no supere» es `<=` (ADR 003 §1.1): 33.000,00 euros exactos dan derecho.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $33,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Base_Individual_33000_01:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Base_Individual_33000_01:
  # Art. 6 bis.2.b): 33.000,01 euros superan el límite individual y la deducción es $0 aunque el
  # gasto sea de 1.000,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Base_General_39599_99:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Base_General_39599_99:
  # Art. 6 bis.6, párrafo segundo: con familia numerosa o monoparental el límite individual pasa
  # a 33.000 x 1,2 = 39.600,00; 39.599,99 euros quedan por debajo y la deducción es el 50 % del gasto:
  # 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $39,599.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Base_General_39600:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Base_General_39600:
  # Art. 6 bis.6, párrafo segundo: 39.600,00 euros exactos son el límite incrementado un 20 % y se
  # cumplen.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $39,600.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Base_General_39600_01:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Base_General_39600_01:
  # Art. 6 bis.6, párrafo segundo: 39.600,01 euros superan el límite del 20 % y la deducción es
  # $0.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $39,600.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Base_Especial_42899_99:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Base_Especial_42899_99:
  # Art. 6 bis.6, párrafo segundo: en la categoría especial el límite individual es
  # 33.000 x 1,3 = 42.900,00; 42.899,99 euros quedan por debajo y la deducción es 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $42,899.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Base_Especial_42900:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Base_Especial_42900:
  # Art. 6 bis.6, párrafo segundo: 42.900,00 euros exactos son el límite incrementado un 30 % y se
  # cumplen.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $42,900.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Base_Especial_42900_01:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Base_Especial_42900_01:
  # Art. 6 bis.6, párrafo segundo: 42.900,01 euros superan el límite del 30 % y la deducción es
  # $0.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $42,900.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Base_Conjunta_52799_99:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Base_Conjunta_52799_99:
  # Art. 6 bis.2.b): 52.799,99 euros en tributación conjunta quedan por debajo del límite de
  # 52.800,00 y la deducción es el 40 % del gasto: 400,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Base_Conjunta_52800:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Base_Conjunta_52800:
  # Art. 6 bis.2.b): 52.800,00 euros exactos en tributación conjunta cumplen el límite.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $52,800.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Base_Conjunta_52800_01:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Base_Conjunta_52800_01:
  # Art. 6 bis.2.b): 52.800,01 euros en tributación conjunta superan el límite y la deducción es
  # $0.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Base_Conjunta_General_63359_99:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Base_Conjunta_General_63359_99:
  # Art. 6 bis.6, párrafo segundo: en conjunta el límite de las familias numerosas o
  # monoparentales es 52.800 x 1,2 = 63.360,00; 63.359,99 euros quedan por debajo y la deducción es
  # 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $63,359.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Base_Conjunta_General_63360:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Base_Conjunta_General_63360:
  # Art. 6 bis.6, párrafo segundo: 63.360,00 euros exactos en conjunta son el límite incrementado
  # un 20 % y se cumplen.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $63,360.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Base_Conjunta_General_63360_01:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Base_Conjunta_General_63360_01:
  # Art. 6 bis.6, párrafo segundo: 63.360,01 euros en conjunta superan el límite del 20 % y la
  # deducción es $0.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $63,360.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Base_Conjunta_Especial_68639_99:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Base_Conjunta_Especial_68639_99:
  # Art. 6 bis.6, párrafo segundo: en conjunta y categoría especial el límite es
  # 52.800 x 1,3 = 68.640,00; 68.639,99 euros quedan por debajo y la deducción es 500,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $68,639.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Base_Conjunta_Especial_68640:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Base_Conjunta_Especial_68640:
  # Art. 6 bis.6, párrafo segundo: 68.640,00 euros exactos en conjunta son el límite incrementado
  # un 30 % y se cumplen.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $68,640.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Base_Conjunta_Especial_68640_01:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Base_Conjunta_Especial_68640_01:
  # Art. 6 bis.6, párrafo segundo: 68.640,01 euros en conjunta superan el límite del 30 % y la
  # deducción es $0.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $68,640.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Sin_Rendimientos_Del_Trabajo:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Sin_Rendimientos_Del_Trabajo:
  # Art. 6 bis.2.a): sin actividades por cuenta ajena o propia generadoras de rendimientos del
  # trabajo o de actividades económicas no hay deducción, aunque el gasto y el límite de renta
  # acompañen.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals false
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Pago_En_Efectivo:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Pago_En_Efectivo:
  # Art. 6 bis.2.c): el pago en efectivo no da derecho a la deducción; los medios admitidos son
  # tarjeta, transferencia, cheque nominativo o ingreso en cuenta.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals false
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Sin_Alta_De_La_Empleada:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Sin_Alta_De_La_Empleada:
  # Art. 6 bis.3: si la persona contratada para cuidar del menor no está dada de alta en el
  # régimen especial para empleados del hogar de la Seguridad Social, no hay deducción.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Gasto_Cero:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Gasto_Cero:
  # El $0 de la magnitud: sin gasto de conciliación no hay deducción aunque se cumplan todos los
  # requisitos.
  definition result.childcare_expenses equals $0.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Gasto_Un_Centimo:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Gasto_Un_Centimo:
  # El $0,01 de la magnitud: el 40 % de un céntimo son 0,004 euros, que no llegan a un céntimo
  # de deducción (ADR 003 §3.d.1).
  definition result.childcare_expenses equals $0.01
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Gasto_Negativo:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Gasto_Negativo:
  # Clase `negative_money`: un gasto negativo está fuera del dominio del llamador y la deducción
  # se acota en $0 (ADR 003 §4.1).
  definition result.childcare_expenses equals -$1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Base_Negativa:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Base_Negativa:
  # Clase `negative_money`: una base imponible general negativa se conserva con su signo (art.
  # 48.a LIRPF y ADR 003 §4.1), cumple el límite y no altera la deducción: 400,00.
  definition result.childcare_expenses equals $1,000.00
  definition result.days_under_six equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Dos_Menores_730_Dias:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Dos_Menores_730_Dias:
  # Art. 6 bis.5 y ADR 006 §18: dos menores durante los 365 días suman 730 días; el tope es
  # 660,00 x 730 / 365 = 1.320,00. El porcentaje del gasto supera ese tope.
  definition result.childcare_expenses equals $4,000.00
  definition result.days_under_six equals 730
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $1,320.00
```

```catala
#[test]
declaration scope Test_W2IB11_Art6Bis_Dos_Menores_732_Dias_Bisiesto:
  output result scope BalearicIslands_care_deductions.BalearicIslandsChildcareDeduction
scope Test_W2IB11_Art6Bis_Dos_Menores_732_Dias_Bisiesto:
  # Art. 6 bis.5 y ADR 006 §18: dos menores durante los 366 días del año bisiesto suman 732;
  # 660,00 x 732 / 366 = 1.320,00, sin recortar la proporción a 1.
  definition result.childcare_expenses equals $4,000.00
  definition result.days_under_six equals 732
  definition result.period_days equals 366
  definition result.taxpayers_sharing_deduction equals 1
  definition result.taxpayer_birth_date equals |1980-01-01|
  definition result.accrual_date equals |2024-12-31|
  definition result.disability_level equals None
  definition result.entitled_to_disability_allowance equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.self_employment_days_in_period equals 0
  definition result.taxpayer_works_for_third_parties_or_self_employed equals true
  definition result.paid_by_means_other_than_cash equals true
  definition result.care_employee_registered_with_social_security equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $1,320.00
```
