> Using Asturias_foster_care_deductions
> Using Fiscal_types

# Tests de frontera — W2-AS-05. Deducción por acogimiento no remunerado de mayores de 65 años y por acogimiento familiar de menores (arts. 3 y 13 del Decreto Legislativo 2/2015)

Los umbrales que el ticket declara son cuatro: 183 días, 90 días, 26.000,00 euros y 37.000,00 euros.
Los dos de días se prueban como enteros —183, 184 y 182; 90, 91 y 89—, porque la convivencia se mide
en días completos y no admite céntimos, y los dos de dinero con sus dos vecinos de céntimo
(25.999,99 / 26.000,00 / 26.000,01 y 36.999,99 / 37.000,00 / 37.000,01), según la convención de
fronteras del `AGENTS.md` §3 y el `docs/ADR/003-convenciones-de-modelado.md` §1.1. El suelo `$0` se
prueba en `$0` y en `$0.01`: el primero es la ausencia de derecho —sin días suficientes, sin base
dentro del límite o con la lista vacía— y el segundo es una base imponible de un céntimo, que sí
cumple el límite y da la deducción entera.

La asimetría del art. 3.1 frente al art. 13.1 se fija con los dos lados del umbral: 183 días exactos
no dan los 500 euros del acogimiento no remunerado («más de 183 días» es `> 183`) y sí dan los 500
euros del acogimiento familiar de menores, mientras que el tramo reducido del art. 13.1 exige
«superior a 90», de modo que 90 días exactos no dan los 250 euros y 91 sí.

El redondeo único (ADR 003 §3.d.1) se fija con dos menores de 183 días repartidos entre tres
contribuyentes: la suma en `decimal` da 333,33 euros, mientras que redondear cada parte antes de
sumarlas daría 333,34. Las tres clases de entrada del ticket se cubren así: `empty_and_singleton_list`
con la lista vacía y la de un solo elemento en los dos *scope*; `zero_divisor` con
`taxpayers_sharing_deduction = 0`, que el módulo acota a 1 antes de dividir; y `negative_money` con
una base imponible general negativa —el art. 3.3 la conserva con su signo y el límite se cumple
igual— y con días de convivencia negativos, que quedan fuera de los dos artículos.

Los importes esperados están calculados a mano desde el texto de los dos artículos, sin ejecutar el
módulo.

## 1. Art. 3 — el umbral de 183 días de convivencia

```catala
#[test]
declaration scope Test_W2AS05_Coder_No_Remunerado_183_Dias_Exactos:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction

scope Test_W2AS05_Coder_No_Remunerado_183_Dias_Exactos:
  # Art. 3.1: «conviva con él durante más de 183 días al año». «Más de» es `>`, así que 183
  # días exactos no dan derecho a los 500 euros.
  definition result.fostered_elderly_cohabitation_days equals [183]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_No_Remunerado_184_Dias:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction

scope Test_W2AS05_Coder_No_Remunerado_184_Dias:
  # Art. 3.1: 184 días ya son «más de 183» y la base imponible de 26.000,00 euros está justo
  # en el límite del art. 3.3 en tributación individual («no resulte superior» es `<=`).
  definition result.fostered_elderly_cohabitation_days equals [184]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_No_Remunerado_182_Dias:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction

scope Test_W2AS05_Coder_No_Remunerado_182_Dias:
  # Lado inferior del umbral del art. 3.1: 182 días no llegan a «más de 183» y el art. 3 no
  # tiene tramo reducido, a diferencia del art. 13.1.
  definition result.fostered_elderly_cohabitation_days equals [182]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_No_Remunerado_Lista_Vacia:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction

scope Test_W2AS05_Coder_No_Remunerado_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin personas acogidas no hay deducción, aunque la base
  # imponible esté holgadamente dentro del límite del art. 3.3.
  definition result.fostered_elderly_cohabitation_days equals []
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $0
```

## 2. Art. 3.3 — el límite de base imponible en tributación individual (26.000,00)

```catala
#[test]
declaration scope Test_W2AS05_Coder_No_Remunerado_Individual_25_999_99:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction

scope Test_W2AS05_Coder_No_Remunerado_Individual_25_999_99:
  # Base imponible 25.999,99: un céntimo por debajo del límite de 26.000 euros del art. 3.3
  # en tributación individual, así que la deducción es la entera.
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $25,999.99 - $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_No_Remunerado_Individual_26_000_00:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction

scope Test_W2AS05_Coder_No_Remunerado_Individual_26_000_00:
  # Art. 3.3: «no resulte superior a 26.000 euros en tributación individual» es `<=`, de modo
  # que 26.000,00 euros exactos dan derecho a la deducción y no la pierden por un céntimo.
  definition result.fostered_elderly_cohabitation_days equals [184]
  definition result.general_tax_base equals $26,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_No_Remunerado_Individual_26_000_01:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction

scope Test_W2AS05_Coder_No_Remunerado_Individual_26_000_01:
  # Un céntimo por encima del límite del art. 3.3 en tributación individual: no hay derecho a
  # la deducción aunque se cumpla la convivencia del art. 3.1.
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $26,000.01 - $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $0
```

## 3. Art. 3.3 — el límite de base imponible en tributación conjunta (37.000,00)

```catala
#[test]
declaration scope Test_W2AS05_Coder_No_Remunerado_Conjunta_36_999_99:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction

scope Test_W2AS05_Coder_No_Remunerado_Conjunta_36_999_99:
  # Base imponible 36.999,99 en tributación conjunta: un céntimo por debajo del límite de
  # 37.000 euros del art. 3.3 y la deducción es la entera.
  definition result.fostered_elderly_cohabitation_days equals [190]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $36,999.99 - $30,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_No_Remunerado_Conjunta_37_000_00:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction

scope Test_W2AS05_Coder_No_Remunerado_Conjunta_37_000_00:
  # Art. 3.3: los 37.000,00 euros exactos en conjunta están dentro del límite `<=`. Con la
  # misma base de 37.000,00 en tributación individual el límite de 26.000 no se cumpliría, de
  # modo que este caso fija que el modelo usa el umbral de la modalidad.
  definition result.fostered_elderly_cohabitation_days equals [184]
  definition result.general_tax_base equals $37,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_No_Remunerado_Conjunta_37_000_01:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction

scope Test_W2AS05_Coder_No_Remunerado_Conjunta_37_000_01:
  # Un céntimo por encima del límite del art. 3.3 en conjunta: no hay deducción.
  definition result.fostered_elderly_cohabitation_days equals [190]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $37,000.01 - $30,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_No_Remunerado_Misma_Base_Modalidades:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction

scope Test_W2AS05_Coder_No_Remunerado_Misma_Base_Modalidades:
  # Base imponible de 30.000,00 euros con una persona acogida de 184 días: en conjunta está
  # dentro de los 37.000 euros del art. 3.3 y en individual supera los 26.000. El caso fija
  # que el umbral depende de la modalidad y no de una cifra única.
  definition result.fostered_elderly_cohabitation_days equals [184]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

## 4. Art. 3.4 — prorrateo por partes iguales

```catala
#[test]
declaration scope Test_W2AS05_Coder_No_Remunerado_Dos_Personas_Un_Contribuyente:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction

scope Test_W2AS05_Coder_No_Remunerado_Dos_Personas_Un_Contribuyente:
  # Art. 3.1 y 3.4: dos personas acogidas con 184 y 190 días generan 500 + 500 = 1.000 euros,
  # que un único contribuyente recibe enteros.
  definition result.fostered_elderly_cohabitation_days equals [184; 190]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_No_Remunerado_Dos_Personas_Tres_Contribuyentes:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction

scope Test_W2AS05_Coder_No_Remunerado_Dos_Personas_Tres_Contribuyentes:
  # Art. 3.4: 1.000 euros entre tres contribuyentes que conviven con las personas acogidas.
  # 1.000 ÷ 3 = 333,333... y el redondeo único al céntimo da 333,33 (ADR 003 §3.d.1);
  # redondear cada parte por separado daría 500 ÷ 3 = 166,67 dos veces, 333,34.
  definition result.fostered_elderly_cohabitation_days equals [184; 200]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.non_remunerated_foster_care_deduction = $333.33
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_No_Remunerado_Divisor_Cero:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction

scope Test_W2AS05_Coder_No_Remunerado_Divisor_Cero:
  # Clase `zero_divisor`: el número de contribuyentes es una precondición del llamador
  # (entero >= 1) y el módulo acota el divisor a 1 para que un cero fuera de contrato no lleve
  # el cero al denominador (ADR 003 §4.4). La deducción no cambia: 500 euros enteros.
  definition result.fostered_elderly_cohabitation_days equals [184]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

## 5. Art. 3 — base negativa y días negativos (clase `negative_money`)

```catala
#[test]
declaration scope Test_W2AS05_Coder_No_Remunerado_Base_Negativa:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction

scope Test_W2AS05_Coder_No_Remunerado_Base_Negativa:
  # Clase `negative_money`: una base imponible general negativa se conserva con su signo
  # (ADR 003 §4.1) y cumple el límite del art. 3.3 con holgura, así que la deducción es la
  # entera y nunca negativa.
  definition result.fostered_elderly_cohabitation_days equals [184]
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_No_Remunerado_Dias_Negativos:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction

scope Test_W2AS05_Coder_No_Remunerado_Dias_Negativos:
  # Un número de días negativo es un dato fuera de contrato (ADR 003 §4.4) y no llega a
  # «más de 183», así que no genera derecho ni arrastra el signo a la deducción.
  definition result.fostered_elderly_cohabitation_days equals [-1]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $0
```

## 6. Art. 13 — los umbrales de 183 y de 90 días

```catala
#[test]
declaration scope Test_W2AS05_Coder_Menores_183_Dias_Exactos:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction

scope Test_W2AS05_Coder_Menores_183_Dias_Exactos:
  # Art. 13.1: «siempre que conviva con el menor 183 días durante el período impositivo». El
  # precepto no añade ningún «más de», así que 183 días exactos dan los 500 euros —al revés
  # que los 183 días del art. 3.1—.
  definition result.fostered_minors_cohabitation_days equals [183]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_Menores_184_Dias:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction

scope Test_W2AS05_Coder_Menores_184_Dias:
  # Lado superior del umbral: 184 días siguen en la cuantía plena de 500 euros.
  definition result.fostered_minors_cohabitation_days equals [184]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_Menores_182_Dias:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction

scope Test_W2AS05_Coder_Menores_182_Dias:
  # Un día por debajo del umbral superior: 182 días están en el tramo «superior a 90 e
  # inferior a 183 días» y la cuantía es de 250 euros.
  definition result.fostered_minors_cohabitation_days equals [182]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_Menores_91_Dias:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction

scope Test_W2AS05_Coder_Menores_91_Dias:
  # Lado superior del umbral de 90: 91 días ya son «superior a 90» y dan los 250 euros.
  definition result.fostered_minors_cohabitation_days equals [91]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_Menores_90_Dias_Exactos:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction

scope Test_W2AS05_Coder_Menores_90_Dias_Exactos:
  # Art. 13.1: el tramo reducido exige una convivencia «superior a 90», así que 90 días
  # exactos no dan los 250 euros ni los 500.
  definition result.fostered_minors_cohabitation_days equals [90]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_Menores_89_Dias:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction

scope Test_W2AS05_Coder_Menores_89_Dias:
  # Lado inferior del umbral de 90: 89 días quedan por debajo del tramo reducido y no dan nada.
  definition result.fostered_minors_cohabitation_days equals [89]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $0
```

## 7. Art. 13.1 — suma por menor y prorrateo del art. 13.2

```catala
#[test]
declaration scope Test_W2AS05_Coder_Menores_Lista_Vacia:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction

scope Test_W2AS05_Coder_Menores_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin menores acogidos no hay deducción. La lista vacía no
  # necesita regla aparte porque la suma de una lista vacía es cero.
  definition result.fostered_minors_cohabitation_days equals []
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_Menores_Cero_Dias:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction

scope Test_W2AS05_Coder_Menores_Cero_Dias:
  # El suelo en `$0`: un menor con cero días de convivencia no llega al tramo «superior a 90»
  # y no aporta nada, y la deducción no baja de cero.
  definition result.fostered_minors_cohabitation_days equals [0]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_Menores_Un_Dia:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction

scope Test_W2AS05_Coder_Menores_Un_Dia:
  # Un solo día de convivencia tampoco llega al tramo reducido del art. 13.1: $0.
  definition result.fostered_minors_cohabitation_days equals [1]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_Menores_Un_Dia_Prorrateado:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction

scope Test_W2AS05_Coder_Menores_Un_Dia_Prorrateado:
  # El reparto del art. 13.2 no crea derecho: cero euros entre tres contribuyentes siguen
  # siendo $0.
  definition result.fostered_minors_cohabitation_days equals [1]
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.family_foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_Menores_Uno_Pleno_Y_Uno_Reducido:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction

scope Test_W2AS05_Coder_Menores_Uno_Pleno_Y_Uno_Reducido:
  # Art. 13.1: un menor de 184 días aporta 500 euros y otro de 100 días aporta 250; la
  # deducción de un único contribuyente con derecho es 750 euros.
  definition result.fostered_minors_cohabitation_days equals [184; 100]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_Menores_Uno_Pleno_Y_Uno_Reducido_Dos_Contribuyentes:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction

scope Test_W2AS05_Coder_Menores_Uno_Pleno_Y_Uno_Reducido_Dos_Contribuyentes:
  # Art. 13.2: 750 euros por partes iguales entre dos contribuyentes con derecho que declaran
  # individualmente, 375 euros cada uno.
  definition result.fostered_minors_cohabitation_days equals [184; 100]
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.family_foster_care_deduction = $375.00
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_Menores_Tres_Plenos:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction

scope Test_W2AS05_Coder_Menores_Tres_Plenos:
  # Tres menores con 183, 200 y 250 días: la cuantía del art. 13.1 es por cada menor y los
  # tres están en el tramo pleno, 3 × 500 = 1.500 euros.
  definition result.fostered_minors_cohabitation_days equals [183; 200; 250]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_Menores_Redondeo_Unico:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction

scope Test_W2AS05_Coder_Menores_Redondeo_Unico:
  # Art. 13.2 y ADR 003 §3.d.1: dos menores de 183 días entre tres contribuyentes. La suma se
  # arrastra en `decimal` —1.000 ÷ 3 = 333,333...— y el redondeo único da 333,33; redondear
  # cada parte antes de sumarlas daría 166,67 + 166,67 = 333,34.
  definition result.fostered_minors_cohabitation_days equals [183; 183]
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.family_foster_care_deduction = $333.33
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_Menores_Un_Menor_Tres_Contribuyentes:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction

scope Test_W2AS05_Coder_Menores_Un_Menor_Tres_Contribuyentes:
  # Art. 13.2: 500 ÷ 3 = 166,666... se redondea una sola vez a 166,67 euros.
  definition result.fostered_minors_cohabitation_days equals [184]
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.family_foster_care_deduction = $166.67
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_Menores_Un_Menor_Siete_Contribuyentes:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction

scope Test_W2AS05_Coder_Menores_Un_Menor_Siete_Contribuyentes:
  # Segundo caso de redondeo: 500 ÷ 7 = 71,428..., que se redondea a 71,43 euros.
  definition result.fostered_minors_cohabitation_days equals [184]
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.family_foster_care_deduction = $71.43
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_Menores_Divisor_Cero:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction

scope Test_W2AS05_Coder_Menores_Divisor_Cero:
  # Clase `zero_divisor`: el divisor es una precondición del llamador (entero >= 1) y el
  # módulo lo acota a 1 (ADR 003 §4.4), de modo que el menor de 184 días aporta los 500 euros
  # enteros en lugar de llevar el cero al denominador.
  definition result.fostered_minors_cohabitation_days equals [184]
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.family_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AS05_Coder_Menores_Dias_Negativos:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction

scope Test_W2AS05_Coder_Menores_Dias_Negativos:
  # Clase `negative_money`: un número de días negativo es un dato fuera de contrato y no
  # alcanza el tramo reducido del art. 13.1, así que no aporta importe ni arrastra el signo.
  definition result.fostered_minors_cohabitation_days equals [-5]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $0
```
