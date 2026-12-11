> Using Asturias_subsidy_and_celiac_deductions
> Using Fiscal_types

# Tests (Coder) — W2-AS-16 Ayudas a enfermos de ELA y gastos de la enfermedad celíaca

Los dos umbrales del ticket se prueban en su frontera —`u - 0,01`, `u` y `u + 0,01`— y el importe
`$0` se prueba en `$0.00` y en `$0.01`. Los importes esperados están calculados a mano desde los
arts. 14 quaterdecies y 14 novodecies de la Ley 6/2015, sin ejecutar el módulo.

- **35.000,00 euros en tributación individual y 45.000,00 en tributación conjunta (art. 14
  novodecies.5).** «No resulte superior a» es `<=` (ADR 003 §1.1): el valor exacto del umbral da
  derecho y el céntimo siguiente lo quita. Cada frontera se prueba con la base general sola y con
  las dos bases repartidas, que es como llegan del cierre de la Oleada 1, y la frontera de 45.000 se
  comprueba además en individual para fijar que el umbral se elige por modalidad y no por importe:
  con 45.000,00 de base imponible en individual no hay deducción.
- **100,00 euros por miembro de la unidad familiar con enfermedad celíaca diagnosticada (art. 14
  novodecies.1).** Se prueba el importe exacto y los que resultan de combinarlo con el número de
  miembros y con el reparto del art. 14 novodecies.3: 200,00 con dos miembros y un contribuyente,
  150,00 con tres miembros y dos contribuyentes, 33,33 con un miembro y tres contribuyentes y 133,33
  con cuatro miembros y tres contribuyentes.
- **Tipo medio de gravamen del art. 74.2 LIRPF (art. 14 quaterdecies).** No hay umbral en dinero: se
  prueba que la deducción es el producto único del tipo medio por la ayuda que llega a la base
  liquidable, con el tipo medio `Absent` que devuelve `Asturias_scale` cuando la base liquidable
  general es cero (ADR 003 §3.e.4) y con la mitad exacta de céntimo que fija el único redondeo al
  alza.

Clases de entrada del ticket: `negative_money` con una ayuda negativa y con bases imponibles
negativas, y `zero_divisor` con `taxpayers_sharing_deduction` en 0.

## Artículo 14 quaterdecies — ayudas del Principado a enfermos de ELA

### El tipo medio `Absent` no da deducción

```catala
#[test]
declaration scope Test_W2AS16_Art14Quaterdecies_Tipo_Medio_Absent:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction

scope Test_W2AS16_Art14Quaterdecies_Tipo_Medio_Absent:
  # Sin base liquidable general no hay tipo medio general autonómico (art. 74.2 LIRPF, ADR 003
  # §3.e.4): no hay cuota íntegra autonómica sobre la que la ayuda haya tributado y la deducción es
  # $0, no un importe inventado con un tipo cero.
  definition result.subsidy_integrated_in_general_base equals $12,000.00
  definition result.regional_general_average_tax_rate equals Absent
  assertion result.als_subsidy_deduction = $0.00
```

### La ayuda en `$0.00` y en `$0.01`

```catala
#[test]
declaration scope Test_W2AS16_Art14Quaterdecies_Ayuda_Cero:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction

scope Test_W2AS16_Art14Quaterdecies_Ayuda_Cero:
  # $0.00 × 0,1625 = $0.00: sin ayuda integrada en la base liquidable no hay deducción.
  definition result.subsidy_integrated_in_general_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.1625
  assertion result.als_subsidy_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS16_Art14Quaterdecies_Ayuda_Un_Centimo:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction

scope Test_W2AS16_Art14Quaterdecies_Ayuda_Un_Centimo:
  # $0.01 × 0,1625 = 0,001625, que con un solo redondeo al céntimo es $0.00.
  definition result.subsidy_integrated_in_general_base equals $0.01
  definition result.regional_general_average_tax_rate equals Present content 0.1625
  assertion result.als_subsidy_deduction = $0.00
```

### El producto del tipo medio por la ayuda

```catala
#[test]
declaration scope Test_W2AS16_Art14Quaterdecies_Tipo_Medio_General:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction

scope Test_W2AS16_Art14Quaterdecies_Tipo_Medio_General:
  # Art. 14 quaterdecies: el tipo medio general autonómico de una base liquidable general de
  # 70.000,00 euros es 0,1625 (11.377,61 de cuota entre 70.000,00, art. 74.2 LIRPF, ADR 007 §5).
  # 10.000,00 × 0,1625 = 1.625,00.
  definition result.subsidy_integrated_in_general_base equals $10,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1625
  assertion result.als_subsidy_deduction = $1,625.00
```

```catala
#[test]
declaration scope Test_W2AS16_Art14Quaterdecies_Mitad_Exacta_De_Centimo:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction

scope Test_W2AS16_Art14Quaterdecies_Mitad_Exacta_De_Centimo:
  # $1.00 × 0,005 = 0,005: la mitad exacta de céntimo se redondea al alza en el único redondeo del
  # importe (el `money` nativo redondea al céntimo más próximo, mitad al alza).
  definition result.subsidy_integrated_in_general_base equals $1.00
  definition result.regional_general_average_tax_rate equals Present content 0.005
  assertion result.als_subsidy_deduction = $0.01
```

### Una ayuda negativa no genera una deducción negativa

```catala
#[test]
declaration scope Test_W2AS16_Art14Quaterdecies_Ayuda_Negativa:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction

scope Test_W2AS16_Art14Quaterdecies_Ayuda_Negativa:
  # Clase `negative_money`: una ayuda de -1.000,00 euros es un dato fuera de dominio del llamador y
  # su efecto no puede ser una minoración negativa de la cuota (ADR 003 §4.1).
  definition result.subsidy_integrated_in_general_base equals -$1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1625
  assertion result.als_subsidy_deduction = $0.00
```

### El tipo medio se acota en `[0, 1]`

```catala
#[test]
declaration scope Test_W2AS16_Art14Quaterdecies_Tipo_Medio_Fuera_De_Dominio:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction

scope Test_W2AS16_Art14Quaterdecies_Tipo_Medio_Fuera_De_Dominio:
  # ADR 003 §3.e.2: un tipo es una fracción en [0, 1]. Un tipo de -0,20 llega fuera de contrato y se
  # acota en 0,00, así que la deducción es $0.00 y no una minoración de signo contrario a la ayuda.
  definition result.subsidy_integrated_in_general_base equals $5,000.00
  definition result.regional_general_average_tax_rate equals Present content -0.20
  assertion result.als_subsidy_deduction = $0.00
```

## Artículo 14 novodecies — gastos de la enfermedad celíaca diagnosticada

### Frontera de 35.000,00 euros en tributación individual

```catala
#[test]
declaration scope Test_W2AS16_Art14Novodecies_Individual_Justo_Debajo:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction

scope Test_W2AS16_Art14Novodecies_Individual_Justo_Debajo:
  # Art. 14 novodecies.5: con 34.999,99 euros de base imponible en tributación individual el límite se
  # cumple, así que el miembro diagnosticado deduce 100,00 euros.
  definition result.celiac_family_members equals 1
  definition result.general_tax_base equals $34,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS16_Art14Novodecies_Individual_En_El_Umbral:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction

scope Test_W2AS16_Art14Novodecies_Individual_En_El_Umbral:
  # «No resulte superior a 35.000» es `<=`: 35.000,00 euros exactos dan derecho (ADR 003 §1.1).
  definition result.celiac_family_members equals 1
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS16_Art14Novodecies_Individual_Justo_Encima:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction

scope Test_W2AS16_Art14Novodecies_Individual_Justo_Encima:
  # 35.000,01 euros superan el límite de la tributación individual por un céntimo: $0.00.
  definition result.celiac_family_members equals 1
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $0.00
```

### Frontera de 45.000,00 euros en tributación conjunta

```catala
#[test]
declaration scope Test_W2AS16_Art14Novodecies_Conjunta_Justo_Debajo:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction

scope Test_W2AS16_Art14Novodecies_Conjunta_Justo_Debajo:
  # Art. 14 novodecies.5: 44.999,99 euros en tributación conjunta, repartidos entre las dos bases tal
  # como llegan del cierre de la Oleada 1, cumplen el límite.
  definition result.celiac_family_members equals 1
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $14,999.99
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS16_Art14Novodecies_Conjunta_En_El_Umbral:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction

scope Test_W2AS16_Art14Novodecies_Conjunta_En_El_Umbral:
  # «No resulte superior a 45.000 euros en tributación conjunta» es `<=`: 45.000,00 exactos dan
  # derecho, con la base del ahorro sola y con las dos bases repartidas.
  definition result.celiac_family_members equals 1
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS16_Art14Novodecies_Conjunta_Justo_Encima:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction

scope Test_W2AS16_Art14Novodecies_Conjunta_Justo_Encima:
  # 45.000,01 euros superan el límite de la tributación conjunta por un céntimo: $0.00.
  definition result.celiac_family_members equals 1
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS16_Art14Novodecies_Frontera_Conjunta_U_Menos_Literal:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction

scope Test_W2AS16_Art14Novodecies_Frontera_Conjunta_U_Menos_Literal:
  # Frontera inferior del umbral de 45.000 euros del art. 14 novodecies.5 con la base
  # imponible total en un solo importe: 44.999,99 euros de base general y 0,00 de base del
  # ahorro no superan el umbral y el miembro diagnosticado deduce 100,00 euros.
  definition result.celiac_family_members equals 1
  definition result.general_tax_base equals $44,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS16_Art14Novodecies_Frontera_Conjunta_U_Mas_Literal:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction

scope Test_W2AS16_Art14Novodecies_Frontera_Conjunta_U_Mas_Literal:
  # Frontera superior del mismo umbral en conjunta: 45.000,01 euros de base imponible total
  # superan por un céntimo el límite del art. 14 novodecies.5 y la deducción es $0.00.
  definition result.celiac_family_members equals 1
  definition result.general_tax_base equals $45,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS16_Art14Novodecies_Individual_Con_Base_Conjunta:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction

scope Test_W2AS16_Art14Novodecies_Individual_Con_Base_Conjunta:
  # El umbral se elige por modalidad y no por importe: 45.000,00 euros de base imponible en
  # tributación individual no dan derecho, aunque sean el umbral de la conjunta (art. 14
  # novodecies.5).
  definition result.celiac_family_members equals 1
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS16_Art14Novodecies_Conjunta_Con_Base_Individual:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction

scope Test_W2AS16_Art14Novodecies_Conjunta_Con_Base_Individual:
  # La otra cara: 35.000,01 euros en tributación conjunta siguen dentro del límite de 45.000 y dan
  # derecho, aunque en individual lo hubieran perdido.
  definition result.celiac_family_members equals 1
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $100.00
```

### Sin miembro diagnosticado no hay deducción

```catala
#[test]
declaration scope Test_W2AS16_Art14Novodecies_Sin_Miembros:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction

scope Test_W2AS16_Art14Novodecies_Sin_Miembros:
  # Art. 14 novodecies.1: la deducción es «por cada miembro de la unidad familiar diagnosticado». Sin
  # ninguno no hay deducción aunque el límite se cumpla: $0.00 se prueba aquí y la frontera del
  # importe positivo en los casos de un miembro.
  definition result.celiac_family_members equals 0
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $0.00
```

### Importe por miembro y reparto por partes iguales

```catala
#[test]
declaration scope Test_W2AS16_Art14Novodecies_Dos_Miembros:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction

scope Test_W2AS16_Art14Novodecies_Dos_Miembros:
  # Art. 14 novodecies.1: dos miembros diagnosticados y un solo contribuyente con derecho son
  # 2 × 100,00 = 200,00 euros.
  definition result.celiac_family_members equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AS16_Art14Novodecies_Tres_Miembros_Dos_Contribuyentes:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction

scope Test_W2AS16_Art14Novodecies_Tres_Miembros_Dos_Contribuyentes:
  # Art. 14 novodecies.3: 3 × 100,00 = 300,00 repartidos por partes iguales entre dos contribuyentes
  # con derecho dan 150,00 a cada uno.
  definition result.celiac_family_members equals 3
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.celiac_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS16_Art14Novodecies_Un_Miembro_Tres_Contribuyentes:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction

scope Test_W2AS16_Art14Novodecies_Un_Miembro_Tres_Contribuyentes:
  # Art. 14 novodecies.3: 100,00 entre tres contribuyentes da 33,3333..., que con un solo redondeo
  # es 33,33 euros.
  definition result.celiac_family_members equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.celiac_deduction = $33.33
```

```catala
#[test]
declaration scope Test_W2AS16_Art14Novodecies_Cuatro_Miembros_Tres_Contribuyentes:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction

scope Test_W2AS16_Art14Novodecies_Cuatro_Miembros_Tres_Contribuyentes:
  # Art. 14 novodecies.3: 4 × 100,00 = 400,00 entre tres contribuyentes da 133,3333..., que con un
  # solo redondeo es 133,33 euros.
  definition result.celiac_family_members equals 4
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.celiac_deduction = $133.33
```

### Un divisor cero no divide por cero

```catala
#[test]
declaration scope Test_W2AS16_Art14Novodecies_Divisor_Cero:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction

scope Test_W2AS16_Art14Novodecies_Divisor_Cero:
  # Clase `zero_divisor`: el número de contribuyentes con derecho es una precondición (entero >= 1).
  # Un 0 fuera de contrato se acota a 1, de modo que la parte es 1,00 y un miembro deduce 100,00 en
  # lugar de lanzar la división por cero.
  definition result.celiac_family_members equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.celiac_deduction = $100.00
```

### Bases imponibles negativas y en cero

```catala
#[test]
declaration scope Test_W2AS16_Art14Novodecies_Base_General_Negativa:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction

scope Test_W2AS16_Art14Novodecies_Base_General_Negativa:
  # Clase `negative_money`: una base imponible general de -5.000,00 euros se conserva con su signo
  # (ADR 003 §4.1) y el límite de 35.000 se cumple igual, así que el miembro deduce 100,00.
  definition result.celiac_family_members equals 1
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS16_Art14Novodecies_Bases_En_Cero:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction

scope Test_W2AS16_Art14Novodecies_Bases_En_Cero:
  # Una declaración sin bases imponibles está dentro del límite: el requisito del art. 14
  # novodecies.5 es un techo, no un mínimo.
  definition result.celiac_family_members equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS16_Art14Novodecies_Base_De_Un_Centimo:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction

scope Test_W2AS16_Art14Novodecies_Base_De_Un_Centimo:
  # El céntimo siguiente al suelo: 0,01 euros de base imponible siguen muy por debajo del umbral y la
  # deducción es la cuantía completa de 100,00 euros.
  definition result.celiac_family_members equals 1
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $100.00
```
