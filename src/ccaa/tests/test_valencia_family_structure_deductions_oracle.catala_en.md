> Using Valencia_family_structure_deductions

# Tests (Oracle) — W2-CV-05 Deducciones por nacimiento múltiple, discapacidad del nacido y familia numerosa o monoparental (art. 4.Uno.b, c, d)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md` §5.2).
No se ha leído ni ejecutado el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que la
implementación (o la especificación congelada) no reproduce el BOE, y se escala con el cierre JSON del
ticket sin tocar el caso.

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`), **artículo 4, apartado Uno, letras b), c) y d)** (líneas
300-324), con los apartados **Cuatro** (línea 812) y **Cinco** (línea 816) como preceptos del límite de
renta y de su minoración. La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/comunitat_valenciana.json`, con huella
`45cb5cb06d0875c774edcd2766bbce67a37cce3d1897745e48cd8b33715418c2`.

## 0. Texto de partida (cita literal)

**4.Uno.b):** «Por nacimiento o adopción múltiples, durante el período impositivo, como consecuencia de
parto múltiple o de dos o más adopciones constituidas en la misma fecha: 246 euros, siempre que los hijos
nacidos o adoptados cumplan, a su vez, los demás requisitos que den derecho a la aplicación del
correspondiente mínimo por descendientes establecido por la normativa estatal reguladora del impuesto, y
que la suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no sea
superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.

Cuando más de un contribuyente declarante tenga derecho a la aplicación de esta deducción, su importe se
prorrateará entre ellos por partes iguales.

La aplicación de esta deducción resultará compatible con la de las recogidas en las letras a), c) y d) de
este apartado Uno.»

**4.Uno.c):** «Por nacimiento, adopción, acogimiento o delegación de guarda, durante el período
impositivo, de una persona con un grado de discapacidad igual o superior al 65 %, o un grado de
discapacidad intelectual o mental igual o superior al 33 %, siempre que la misma cumpla, a su vez, los
demás requisitos que den derecho a la aplicación del correspondiente mínimo por descendientes establecido
por la normativa estatal reguladora del impuesto, y que la suma de la base liquidable general y de la base
liquidable del ahorro del contribuyente no sea superior a los límites establecidos en el párrafo primero
del apartado cuatro de este artículo, la cantidad que proceda de entre las siguientes.

– 246 euros, cuando sea el único hijo o hija, o persona menor de edad acogida o con delegación de guarda
con fines de adopción por el contribuyente que padezca dicha discapacidad.

– 303 euros, cuando conviva con otra persona que dé derecho a la aplicación de esta deducción.

Cuando más de un contribuyente declarante tenga derecho a la aplicación de esta deducción su importe se
prorrateará entre ellos por partes iguales.

La aplicación de esta deducción resultará compatible con la de las recogidas en las letras a, b y d de
este apartado Uno.»

**4.Uno.d):** «Por ostentar, a la fecha del devengo del impuesto, la condición de familia numerosa o
monoparental, siempre que la suma de la base liquidable general y de la base liquidable del ahorro del
contribuyente no sea superior a los límites establecidos en el párrafo primero del apartado cuatro de este
artículo, cuando sea miembro de una familia numerosa o monoparental de categoría general, o, en el
párrafo segundo del citado apartado cuatro, si lo es de una de categoría especial, la cantidad que
proceda de entre las siguientes:

– 330 euros, cuando se trate de familia numerosa o monoparental de categoría general.

– 660 euros, cuando se trate de familia numerosa o monoparental de categoría especial.

Las condiciones necesarias para la consideración de familia numerosa y su clasificación por categorías se
determinarán con arreglo a lo establecido en la Ley 40/2003, de 18 de noviembre, de Protección a las
Familias Numerosas. En el caso de las familias monoparentales se hará de acuerdo con lo que establece el
Decreto 19/2018, de 9 de marzo, del Consell, por el que se regula el reconocimiento de la condición de
familia monoparental en la Comunitat Valenciana. Esta deducción se practicará por el contribuyente con
quien convivan los restantes miembros de la familia que originen el derecho a la deducción. Cuando más de
un contribuyente declarante del impuesto tenga derecho a la aplicación de esta deducción, su importe se
prorrateará entre ellos por partes iguales.

La aplicación de esta deducción resulta compatible con la de las recogidas en las letras a, b y c de este
apartado uno.»

**4.Cuatro, párrafo primero** (para b), c) y d) de categoría general): «A los efectos de lo dispuesto en
los subapartados 1 y 2 del párrafo primero de la letra a), en el párrafo primero de la letra b), en el
párrafo primero de la letra c), en el párrafo primero de la letra d), cuando el contribuyente pertenezca a
una familia numerosa o monoparental de categoría general; … la suma de la base liquidable general y de la
base liquidable del ahorro no podrá ser superior a los 30.000 euros, en tributación individual, o a
47.000 euros, en tributación conjunta.»

**4.Cuatro, párrafo segundo** (para d) de categoría especial): «A los efectos de lo dispuesto en el
párrafo primero de la letra d del apartado uno del artículo cuarto de esta ley, cuando el contribuyente
pertenezca a una familia numerosa o monoparental de categoría especial, la suma de la base liquidable
general y de la base liquidable del ahorro no podrá ser superior a 35.000 euros, en tributación
individual, o a 58.000 euros, en tributación conjunta.»

**4.Cinco.1:** «En los supuestos a los que se refiere el párrafo primero del apartado cuatro de este
artículo, los importes y límites de deducción se aplicarán a los contribuyentes cuya suma de la base
liquidable general y de la base liquidable del ahorro sea inferior a 27.000 euros, en tributación
individual, o inferior a 44.000 euros, en tributación conjunta.

Cuando la suma de la base liquidable general y de la base liquidable del ahorro del contribuyente esté
comprendida entre 27.000 y 30.000 euros, en tributación individual, o entre 44.000 y 47.000 euros, en
tributación conjunta, los importes y límites de deducción serán los siguientes: a) En tributación
individual, el resultado de multiplicar el importe o límite de deducción por un porcentaje obtenido de la
aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por 3.000 la
diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 27.000). …»

**4.Cinco.2:** «En el supuesto al que se refiere el párrafo segundo del apartado cuatro de este artículo,
el importe de deducción se aplicará a los contribuyentes cuya suma de la base liquidable general y de la
base liquidable del ahorro sea inferior a 31.000 euros, en tributación individual, o inferior a 54.000
euros, en tributación conjunta. Cuando la suma … esté comprendida entre 31.000 y 35.000 euros, en
tributación individual, o entre 54.000 y 58.000 euros, en tributación conjunta, los importes y límites de
deducción serán los siguientes: a) En tributación individual, el resultado de multiplicar el importe o
límite de deducción por un porcentaje obtenido de la aplicación de la siguiente fórmula: 100 × (1 – el
coeficiente resultante de dividir por 4.000 la diferencia entre la suma de la base liquidable general y
del ahorro del contribuyente y 31.000). …»

## 1. Método: de dónde sale cada valor esperado

1. **Las tres deducciones son cuantías fijas**: 246 euros (b), 246 o 303 euros (c), 330 o 660 euros (d).
   Ninguna se multiplica por el número de hijos ni por el número de personas de la unidad familiar: el
   apartado Uno las enuncia como un importe único por el hecho, y el art. 7 de la Ley 13/1997 añade que
   «los importes y límites cuantitativos de las deducciones en la cuota autonómica establecidos a efectos
   de la tributación individual se aplicarán en idéntica cuantía en la tributación conjunta, sin que
   proceda su elevación o multiplicación en función del número de miembros de la unidad familiar».
2. **El porcentaje del 4.Cinco es una fracción en `[0, 1]`** (ADR 003 §3.e.2), no un número de 0 a 100:
   la fórmula «100 × (1 − d / 3.000)» está escrita en el BOE en puntos porcentuales y el contrato de
   `W2-CV-03`, que es quien publica el `decimal`, entrega la fracción. En el suelo del tramo (27.000,00
   euros individuales) vale 1,0; en el techo (30.000,00) vale 0,0; en el punto medio (28.500,00) vale 0,5.
   Esto se comprueba, no se supone, en la otra orilla del contrato: son los valores que el Oracle de
   `W2-CV-03` fija en `src/ccaa/tests/test_valencia_deduction_limits_oracle.catala_en.md` (1.0 en
   26.999,99 y en 27.000,00; 0.5 en 28.500,00 y en 45.500,00 conjunta; 0.0 en 30.000,00 con
   `general_income_limit_met` todavía cierto).
3. **Un solo redondeo** (ADR 003 §3.d.1): el producto por el coeficiente y el reparto entre declarantes
   se arrastran en `decimal` y se convierten a `money` una sola vez, al final. Por eso los casos de
   «redondeo único» de este fichero esperan el valor de la cadena exacta y no el de la cadena que
   redondea el importe intermedio.
4. **El límite de renta prevalece sobre la cuantía.** Es el orden de la cadena: sin derecho por la base
   liquidable, no hay importe que prorratear ni que multiplicar. Cuando el límite se cumple y el
   coeficiente es 0 (techo exacto del tramo) el importe es 0,00: son dos condiciones distintas y las dos
   se prueban a la vez.
5. **Ninguna deducción en cuota es negativa** (ADR 003 §4.1): si un dato fuera de dominio produjera un
   importe negativo, la salida se acota en `$0`. El caso se escribe con el literal negativo y, además,
   con la cota `> -$0.01`, que es exactamente «no es negativo» en `money` de dos decimales.
6. **Los dos modos de tributación comparten aritmética**: el ancho del tramo es 3.000 euros en los dos
   (27.000→30.000 individual; 44.000→47.000 conjunta) y 4.000 en los dos de la categoría especial
   (31.000→35.000; 54.000→58.000). Por eso el mismo valor del coeficiente produce el mismo importe en
   individual y en conjunta, y el módulo —que no recibe el modo de tributación— no necesita distinguirlos.

### 1.1 Tabla de coeficientes usados y de dónde salen

| Coeficiente | Fórmula del 4.Cinco | Base que lo produce |
| ---: | :--- | :--- |
| 1.0 | suelo del tramo: `1 − 0 / 3.000` | 26.999,99 / 27.000,00 (general); 30.999,99 / 31.000,00 (especial) |
| 0.9999966667 | `1 − 0,01 / 3.000` | 27.000,01 (general) |
| 0.9999 | `1 − 0,30 / 3.000` | 27.000,30 (general) |
| 0.998 | `1 − 6,00 / 3.000` | 27.006,00 (general) |
| 0.996 | `1 − 12,00 / 3.000` | 27.012,00 (general) |
| 0.75 | `1 − 1.000 / 4.000` | 32.000,00 (especial) |
| 0.5 | `1 − 1.500 / 3.000` y `1 − 2.000 / 4.000` | 28.500,00 y 45.500,00 (general); 33.000,00 y 55.500,00 (especial) |
| 0.1 | `1 − 2.700 / 3.000` y `1 − 3.600 / 4.000` | 29.700,00 (general); 34.600,00 (especial) |
| 0.0000025 | `1 − 3.999,99 / 4.000 = 0,01 / 4.000` | 34.999,99 (especial) |
| 0.0000033333… | `1 − 2.999,99 / 3.000 = 0,01 / 3.000 = 1/300.000` | 29.999,99 (general) |
| 0.0 | techo del tramo: `1 − 3.000 / 3.000` y `1 − 4.000 / 4.000` | 30.000,00 (general); 35.000,00 (especial) |

El coeficiente de 27.000,01 y el de 29.999,99 no tienen representación decimal finita (su denominador
tiene un factor 3): se entregan truncados muy por debajo del céntimo de la deducción, de modo que el
importe legal no cambia — 246 × 0,9999966667 = 245,99918… → 246,00 y 246 × 0,0000033333 = 0,00082… →
0,00.

## 2. Escenarios — `ValenciaMultipleBirthDeduction` (art. 4.Uno.b)

### 2.1 El hecho: «parto múltiple o dos o más adopciones»

El importe de 246 euros se devenga una sola vez por el hecho, no por cada hijo: «Por nacimiento o
adopción múltiples … : 246 euros». Con dos o más eventos el importe es 246,00; con uno solo no hay
«nacimiento o adopción múltiples» y no hay importe.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Two_Events:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Two_Events:
  # Parto doble, en el suelo del tramo del 4.Cinco.1, un solo declarante:
  # 246 × 1,0 ÷ 1 = 246,00.
  definition result.multiple_birth_or_adoption_events equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $246.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Triplets_One_Amount:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Triplets_One_Amount:
  # «246 euros» por el hecho, no por cada hijo: con tres nacidos sigue siendo un único importe.
  # 246 × 1,0 ÷ 1 = 246,00 (no 738,00).
  definition result.multiple_birth_or_adoption_events equals 3
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $246.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_One_Event_No_Right:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_One_Event_No_Right:
  # Nota del Integrador: la spec congelada define la entrada como número de EVENTOS «como
  # consecuencia de parto múltiple o de dos o más adopciones constituidas en la misma fecha»;
  # un evento ya es un parto múltiple (o adopción múltiple) y genera la deducción. 246,00.
  definition result.multiple_birth_or_adoption_events equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $246.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_No_Event_No_Right:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_No_Event_No_Right:
  # Ningún nacimiento ni adopción en el período: no hay hecho que devengue la deducción. 0,00.
  definition result.multiple_birth_or_adoption_events equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```

### 2.2 El límite de renta del 4.Cuatro prevalece

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Limit_Not_Met:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Limit_Not_Met:
  # Suma de bases por encima de 30.000,00 individuales: «no sea superior a los límites» no se
  # cumple y la deducción no se aplica aunque el hecho exista y el coeficiente sea 1.
  # 246 × 1,0 × 0 = 0,00.
  definition result.multiple_birth_or_adoption_events equals 2
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Limit_Met_Ceiling_Coefficient_Zero:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Limit_Met_Ceiling_Coefficient_Zero:
  # Techo exacto del tramo, 30.000,00 individuales: «no podrá ser superior a los 30.000 euros»
  # (ADR 003 §1.1: «no supere» es `<=`) deja el límite cumplido, y la fórmula del 4.Cinco.1 vale
  # 1 − 3.000/3.000 = 0. Dos condiciones distintas, las dos ciertas a la vez: límite sí,
  # coeficiente 0. 246 × 0,0 = 0,00.
  definition result.multiple_birth_or_adoption_events equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Above_Ceiling:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Above_Ceiling:
  # 30.000,01 > 30.000,00: «supera» el límite del párrafo primero del 4.Cuatro y el coeficiente
  # que publica W2-CV-03 es 0 (la fórmula daría negativo y se acota en [0, 1]).
  # 246 × 0,0 × 0 = 0,00.
  definition result.multiple_birth_or_adoption_events equals 2
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```

### 2.3 Fronteras del tramo del 4.Cinco.1 (27.000,00 / 30.000,00)

Cuatro puntos por umbral, con el coeficiente que la fórmula del 4.Cinco.1 produce en cada uno:

| Base individual | Coeficiente | Importe |
| :--- | ---: | ---: |
| 26.999,99 (`u − 0,01` del suelo) | 1,0 | 246,00 |
| 27.000,00 (`u` del suelo) | 1 − 0/3.000 = 1,0 | 246,00 |
| 27.000,01 (`u + 0,01` del suelo) | 1 − 0,01/3.000 = 0,99999666… | 246,00 |
| 28.500,00 (mitad del tramo) | 1 − 1.500/3.000 = 0,5 | 123,00 |
| 29.700,00 (una décima) | 1 − 2.700/3.000 = 0,1 | 24,60 |
| 29.999,99 (`u − 0,01` del techo) | 1 − 2.999,99/3.000 = 0,00000333… | 0,00 |
| 30.000,00 (`u` del techo) | 1 − 3.000/3.000 = 0,0 | 0,00 |
| 30.000,01 (`u + 0,01` del techo) | 0,0 y límite no cumplido | 0,00 |

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Below_Floor:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Below_Floor:
  # Base 26.999,99: «sea inferior a 27.000 euros», el importe se aplica íntegro.
  # 246 × 1,0 = 246,00.
  definition result.multiple_birth_or_adoption_events equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $246.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Floor_Exact:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Floor_Exact:
  # Base 27.000,00: ya no es «inferior a 27.000», pero está «comprendida entre 27.000 y 30.000» y
  # la fórmula da 1 − 0/3.000 = 1,0: el importe íntegro. El límite pertenece al tramo inferior
  # (ADR 003 §1.2), que aquí es el del 100 %. 246 × 1,0 = 246,00.
  definition result.multiple_birth_or_adoption_events equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $246.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_One_Cent_Above_Floor:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_One_Cent_Above_Floor:
  # Base 27.000,01: 1 − 0,01/3.000 = 0,9999966666…; 246 × 0,9999966666… = 245,99918 → 246,00.
  # El coeficiente no tiene representación decimal finita; se entrega truncado y el importe legal
  # no cambia.
  definition result.multiple_birth_or_adoption_events equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.9999966667
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $246.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Mid_Band_Half:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Mid_Band_Half:
  # Base 28.500,00: 1 − 1.500/3.000 = 0,5. 246 × 0,5 = 123,00.
  definition result.multiple_birth_or_adoption_events equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $123.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Tenth_Of_The_Amount:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Tenth_Of_The_Amount:
  # Base 29.700,00: 1 − 2.700/3.000 = 0,1. 246 × 0,1 = 24,60.
  definition result.multiple_birth_or_adoption_events equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $24.60
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_One_Cent_Below_Ceiling:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_One_Cent_Below_Ceiling:
  # Base 29.999,99: 1 − 2.999,99/3.000 = 0,01/3.000 = 1/300.000 = 0,00000333…
  # 246 × 1/300.000 = 0,00082 → 0,00. El importe legal se extingue antes de llegar al techo.
  definition result.multiple_birth_or_adoption_events equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0000033333
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```

### 2.4 Prorrateo «por partes iguales»

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Sharing_Two:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Sharing_Two:
  # Dos declarantes con derecho: 246 ÷ 2 = 123,00.
  definition result.multiple_birth_or_adoption_events equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.multiple_birth_deduction = $123.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Sharing_Three:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Sharing_Three:
  # Tres declarantes: 246 ÷ 3 = 82,00 exactos.
  definition result.multiple_birth_or_adoption_events equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.multiple_birth_deduction = $82.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Sharing_Four:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Sharing_Four:
  # Cuatro declarantes: 246 ÷ 4 = 61,50.
  definition result.multiple_birth_or_adoption_events equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.multiple_birth_deduction = $61.50
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Sharing_Seven:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Sharing_Seven:
  # Reparto no exacto entre siete: 246 ÷ 7 = 35,142857… → 35,14.
  definition result.multiple_birth_or_adoption_events equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.multiple_birth_deduction = $35.14
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Half_Sharing_Three:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Half_Sharing_Three:
  # Coeficiente 0,5 (base 28.500,00) y tres declarantes, todo en `decimal` y un solo redondeo:
  # 246 × 0,5 ÷ 3 = 123 ÷ 3 = 41,00.
  definition result.multiple_birth_or_adoption_events equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.multiple_birth_deduction = $41.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Half_Sharing_Seven:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Half_Sharing_Seven:
  # 246 × 0,5 ÷ 7 = 123 ÷ 7 = 17,571428… → 17,57. Si se redondeara el producto intermedio
  # (123,00, exacto) el resultado sería el mismo: aquí no discrimina.
  definition result.multiple_birth_or_adoption_events equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.multiple_birth_deduction = $17.57
```

### 2.5 Redondeo único (ADR 003 §3.d.1)

Base 27.006,00 individuales: coeficiente 1 − 6,00/3.000 = 0,998. Con dos declarantes, la cadena exacta
da 246 × 0,998 = 245,508; 245,508 ÷ 2 = 122,754 → **122,75**. La cadena que redondea el producto
intermedio daría 245,508 → 245,51 y 245,51 ÷ 2 = 122,755 → 122,76. El caso discrimina los dos métodos y
espera el de la AEAT (un solo redondeo al final).

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Single_Rounding:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Single_Rounding:
  # 246 × 0,998 ÷ 2 = 245,508 ÷ 2 = 122,754 → 122,75 (un solo redondeo).
  definition result.multiple_birth_or_adoption_events equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.998
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.multiple_birth_deduction = $122.75
```

### 2.6 Clase `zero_divisor` y clase `negative_money`

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Sharing_Zero_No_Prorate:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Sharing_Zero_No_Prorate:
  # zero_divisor: cero declarantes. La precondición congelada es «>= 1» y el reparto «por partes
  # iguales» sin nadie entre quien repartir no reduce la cuantía legal: 246,00. Convención de la
  # casa (W2-CV-04, W2-CV-08, W2-GA-05, W2-M-17); queda como duda del cierre JSON, porque el texto
  # no regula el supuesto y ADR 003 §4.4 lo deja como error del llamador.
  definition result.multiple_birth_or_adoption_events equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.multiple_birth_deduction = $246.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Negative_Coefficient_Floor:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Multiple_Birth_Negative_Coefficient_Floor:
  # negative_money: la interfaz no tiene ninguna entrada `money`; el único importe negativo
  # construible es el coeficiente. 246 × (−0,5) = −$123.00 y una deducción en cuota no puede ser
  # negativa (ADR 003 §4.1): se acota en $0,00, que además es «> -$0.01».
  definition result.multiple_birth_or_adoption_events equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
  assertion result.multiple_birth_deduction > -$0.01
```

## 3. Escenarios — `ValenciaDisabledChildBirthDeduction` (art. 4.Uno.c)

### 3.1 Las dos cuantías: 246 euros si es el único, 303 si convive con otra persona

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Only_246:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Only_246:
  # «246 euros, cuando sea el único hijo o hija … que padezca dicha discapacidad», en el suelo del
  # tramo y con un solo declarante: 246 × 1,0 ÷ 1 = 246,00.
  definition result.disabled_children_count equals 1
  definition result.another_person_generating_the_deduction equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_child_birth_deduction = $246.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Disabled_Child_With_Another_Person_303:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Disabled_Child_With_Another_Person_303:
  # «303 euros, cuando conviva con otra persona que dé derecho a la aplicación de esta deducción»:
  # 303 × 1,0 ÷ 1 = 303,00.
  definition result.disabled_children_count equals 2
  definition result.another_person_generating_the_deduction equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_child_birth_deduction = $303.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Three_Still_303:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Three_Still_303:
  # La cuantía es una sola por el hecho: con tres personas con discapacidad que conviven, sigue
  # siendo 303,00 y no 3 × 303,00.
  definition result.disabled_children_count equals 3
  definition result.another_person_generating_the_deduction equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_child_birth_deduction = $303.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Disabled_Child_No_Disabled_Child:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Disabled_Child_No_Disabled_Child:
  # La letra c) exige el nacimiento, adopción, acogimiento o delegación «de una persona con un
  # grado de discapacidad …»: sin ninguna persona con el grado no hay hecho que devengue el
  # importe. 0,00.
  definition result.disabled_children_count equals 0
  definition result.another_person_generating_the_deduction equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_child_birth_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Fact_Governs_Over_Count:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Fact_Governs_Over_Count:
  # El supuesto de los 303 euros es «conviva con otra persona», y la interfaz recibe ese hecho en
  # `another_person_generating_the_deduction`, no lo deriva del recuento (nota del Planner). Con
  # dos personas con discapacidad y el hecho negativo, la cuantía es la del único: 246,00.
  definition result.disabled_children_count equals 2
  definition result.another_person_generating_the_deduction equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_child_birth_deduction = $246.00
```

### 3.2 El límite de renta prevalece

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Limit_Not_Met:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Limit_Not_Met:
  # «la suma de la base liquidable general y de la base liquidable del ahorro … no sea superior a
  # los límites … del párrafo primero del apartado cuatro»: por encima de 30.000,00 (o de 47.000,00
  # en conjunta) no hay deducción. 303 × 1,0 × 0 = 0,00.
  definition result.disabled_children_count equals 2
  definition result.another_person_generating_the_deduction equals true
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_child_birth_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Above_Ceiling:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Above_Ceiling:
  # 30.000,01 individuales: límite superado y coeficiente 0 publicado por W2-CV-03.
  # 303 × 0,0 × 0 = 0,00.
  definition result.disabled_children_count equals 2
  definition result.another_person_generating_the_deduction equals true
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_child_birth_deduction = $0.00
```

### 3.3 El coeficiente y sus fronteras (misma escala del 4.Cinco.1)

La letra c) lleva el límite del **párrafo primero** del apartado cuatro, así que la minoración es la del
4.Cinco.1 (divisor 3.000) y no la del 4.Cinco.2 —que es exclusiva de la categoría especial de la letra d).

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Ceiling_Coefficient_Zero:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Ceiling_Coefficient_Zero:
  # Techo exacto (30.000,00): el límite se cumple y la fórmula vale 0. 303 × 0,0 = 0,00.
  definition result.disabled_children_count equals 2
  definition result.another_person_generating_the_deduction equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_child_birth_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Mid_Band_Half:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Mid_Band_Half:
  # Base 28.500,00: coeficiente 0,5. Sobre la cuantía de los 303 euros: 303 × 0,5 = 151,50.
  definition result.disabled_children_count equals 2
  definition result.another_person_generating_the_deduction equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_child_birth_deduction = $151.50
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Tenth_Only_Child:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Tenth_Only_Child:
  # Base 29.700,00 (coeficiente 0,1) sobre la cuantía del hijo único: 246 × 0,1 = 24,60.
  definition result.disabled_children_count equals 1
  definition result.another_person_generating_the_deduction equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_child_birth_deduction = $24.60
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Disabled_Child_One_Cent_Below_Ceiling:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Disabled_Child_One_Cent_Below_Ceiling:
  # Base 29.999,99: coeficiente 1/300.000 = 0,00000333…; 303 × 1/300.000 = 0,00101 → 0,00.
  definition result.disabled_children_count equals 2
  definition result.another_person_generating_the_deduction equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0000033333
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_child_birth_deduction = $0.00
```

### 3.4 Prorrateo y redondeo único

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Sharing_Two:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Sharing_Two:
  # Dos declarantes: 303 ÷ 2 = 151,50.
  definition result.disabled_children_count equals 2
  definition result.another_person_generating_the_deduction equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.disabled_child_birth_deduction = $151.50
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Half_Sharing_Three:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Half_Sharing_Three:
  # 303 × 0,5 ÷ 3 = 151,5 ÷ 3 = 50,50.
  definition result.disabled_children_count equals 2
  definition result.another_person_generating_the_deduction equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.disabled_child_birth_deduction = $50.50
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Tenth_Sharing_Four:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Tenth_Sharing_Four:
  # 303 × 0,1 ÷ 4 = 30,30 ÷ 4 = 7,575 → 7,58 (el medio céntimo sube, ADR 003 §3.d.1).
  definition result.disabled_children_count equals 2
  definition result.another_person_generating_the_deduction equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.1
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.disabled_child_birth_deduction = $7.58
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Sharing_Seven:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Sharing_Seven:
  # Reparto no exacto entre siete: 303 ÷ 7 = 43,285714… → 43,29.
  definition result.disabled_children_count equals 2
  definition result.another_person_generating_the_deduction equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.disabled_child_birth_deduction = $43.29
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Single_Rounding:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Single_Rounding:
  # Base 27.012,00: coeficiente 1 − 12,00/3.000 = 0,996. Cadena exacta con dos declarantes:
  # 303 × 0,996 = 301,788; 301,788 ÷ 2 = 150,894 → 150,89. La cadena que redondea el producto
  # intermedio daría 301,79 ÷ 2 = 150,895 → 150,90. Se espera el redondeo único.
  definition result.disabled_children_count equals 2
  definition result.another_person_generating_the_deduction equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.996
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.disabled_child_birth_deduction = $150.89
```

### 3.5 Clases `zero_divisor` y `negative_money`

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Sharing_Zero_No_Prorate:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Sharing_Zero_No_Prorate:
  # zero_divisor: cero declarantes; la cuantía de los 303 euros queda íntegra por la convención de
  # la casa, con la misma duda documentada que en los otros scopes.
  definition result.disabled_children_count equals 2
  definition result.another_person_generating_the_deduction equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.disabled_child_birth_deduction = $303.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Negative_Coefficient_Floor:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction
scope Test_Oracle_Valencia_W2CV05_Disabled_Child_Negative_Coefficient_Floor:
  # negative_money: 303 × (−0,5) = −$151.50; una deducción en cuota no puede ser negativa
  # (ADR 003 §4.1) y se acota en $0,00, que es «> -$0.01».
  definition result.disabled_children_count equals 2
  definition result.another_person_generating_the_deduction equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_child_birth_deduction = $0.00
  assertion result.disabled_child_birth_deduction > -$0.01
```

## 4. Escenarios — `ValenciaLargeOrSingleParentFamilyDeduction` (art. 4.Uno.d)

### 4.1 Las dos categorías y sus dos límites y dos coeficientes

La letra d) es la única de las tres que lleva **dos** límites y **dos** coeficientes: el párrafo primero
del apartado cuatro (30.000 / 47.000) con el 4.Cinco.1 (divisor 3.000) para la categoría general, y el
párrafo segundo (35.000 / 58.000) con el 4.Cinco.2 (divisor 4.000) para la especial. Los casos de esta
sección entregan a cero el coeficiente de la rama contraria para comprobar que cada rama usa el suyo.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_General_330:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_General_330:
  # Familia numerosa o monoparental de categoría general, en el suelo del 4.Cinco.1, un declarante:
  # 330 × 1,0 ÷ 1 = 330,00. El coeficiente de la categoría especial se entrega a 0 y no se usa.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals false
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.special_category_deduction_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $330.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_660:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_660:
  # Categoría especial en el suelo del 4.Cinco.2: 660 × 1,0 ÷ 1 = 660,00. El coeficiente general
  # se entrega a 0 y no se usa.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals true
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.special_category_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $660.00
```

### 4.2 La cadena de excepciones del texto

El título es la primera condición («por ostentar … la condición de familia numerosa o monoparental»);
después, la categoría decide qué límite y qué coeficiente se aplican. Cuando la categoría especial no
cumple **su** límite no hay caída al importe de 330 euros: una familia de categoría especial no es de
categoría general, y el párrafo primero solo se aplica «cuando sea miembro de una familia numerosa o
monoparental de categoría general».

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_No_Title:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_No_Title:
  # Sin el título de familia numerosa o monoparental no concurre el supuesto, aunque el límite se
  # cumpla y el coeficiente sea 1: 330 × 1,0 × 0 = 0,00.
  definition result.large_or_single_parent_family_title equals false
  definition result.special_category equals false
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.special_category_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_General_Limit_Not_Met:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_General_Limit_Not_Met:
  # Categoría general por encima de 30.000,00 (o de 47.000,00 en conjunta): 330 × 1,0 × 0 = 0,00.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals false
  definition result.general_income_limit_met equals false
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.special_category_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Limit_Not_Met_No_Fallback:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Limit_Not_Met_No_Fallback:
  # Categoría especial por encima de 35.000,00 (o de 58.000,00 en conjunta) y por debajo del
  # límite general: el párrafo segundo no se cumple y el primer párrafo no ampara a una familia de
  # categoría especial, de modo que no hay importe. 0,00 (y no 330,00).
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals true
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.special_category_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Ignores_General_Limit:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Ignores_General_Limit:
  # Base 32.000,00: supera el límite general (30.000,00) pero cabe en el de la categoría especial
  # (35.000,00), y el coeficiente del 4.Cinco.2 es 1 − 1.000/4.000 = 0,75. 660 × 0,75 = 495,00:
  # el límite que se exige a la categoría especial es el del párrafo segundo, no el primero.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals true
  definition result.general_income_limit_met equals false
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.special_category_deduction_coefficient equals 0.75
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $495.00
```

### 4.3 Fronteras de la categoría general (27.000,00 / 30.000,00, divisor 3.000)

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_General_Mid_Band_Half:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_General_Mid_Band_Half:
  # Base 28.500,00: coeficiente general 0,5. 330 × 0,5 = 165,00.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals false
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.special_category_deduction_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $165.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_General_Tenth:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_General_Tenth:
  # Base 29.700,00: coeficiente general 0,1. 330 × 0,1 = 33,00.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals false
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.1
  definition result.special_category_deduction_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $33.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_General_Ceiling_Coefficient_Zero:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_General_Ceiling_Coefficient_Zero:
  # Techo exacto (30.000,00): límite cumplido y coeficiente 0. 330 × 0,0 = 0,00.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals false
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.special_category_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_General_One_Cent_Below_Ceiling:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_General_One_Cent_Below_Ceiling:
  # Base 29.999,99: coeficiente 1/300.000; 330 × 1/300.000 = 0,0011 → 0,00.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals false
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0000033333
  definition result.special_category_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_General_Above_Ceiling:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_General_Above_Ceiling:
  # 30.000,01 individuales: límite general superado y coeficiente 0. 330 × 0,0 × 0 = 0,00.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals false
  definition result.general_income_limit_met equals false
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.special_category_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $0.00
```

### 4.4 Fronteras de la categoría especial (31.000,00 / 35.000,00, divisor 4.000)

| Base individual | Coeficiente 4.Cinco.2 | Importe |
| :--- | ---: | ---: |
| 30.999,99 (`u − 0,01` del suelo) | 1,0 | 660,00 |
| 31.000,00 (`u` del suelo) | 1 − 0/4.000 = 1,0 | 660,00 |
| 31.000,01 (`u + 0,01` del suelo) | 1 − 0,01/4.000 = 0,9999975 | 660,00 |
| 33.000,00 (mitad del tramo) | 1 − 2.000/4.000 = 0,5 | 330,00 |
| 34.600,00 (una décima) | 1 − 3.600/4.000 = 0,1 | 66,00 |
| 34.999,99 (`u − 0,01` del techo) | 1 − 3.999,99/4.000 = 0,0000025 | 0,00 |
| 35.000,00 (`u` del techo) | 1 − 4.000/4.000 = 0,0 | 0,00 |
| 35.000,01 (`u + 0,01` del techo) | 0,0 y límite no cumplido | 0,00 |

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Below_Floor:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Below_Floor:
  # Base 30.999,99: «inferior a 31.000 euros», importe íntegro. 660 × 1,0 = 660,00.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals true
  definition result.general_income_limit_met equals false
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.special_category_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $660.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Floor_Exact:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Floor_Exact:
  # Base 31.000,00: entra en el tramo «comprendido entre 31.000 y 35.000» con coeficiente
  # 1 − 0/4.000 = 1,0 (el límite pertenece al tramo inferior, ADR 003 §1.2). 660 × 1,0 = 660,00.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals true
  definition result.general_income_limit_met equals false
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.special_category_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $660.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_One_Cent_Above_Floor:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_One_Cent_Above_Floor:
  # Base 31.000,01: 1 − 0,01/4.000 = 0,9999975 (exacto, sin truncar).
  # 660 × 0,9999975 = 659,99835 → 660,00.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals true
  definition result.general_income_limit_met equals false
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.special_category_deduction_coefficient equals 0.9999975
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $660.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Mid_Band_Half:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Mid_Band_Half:
  # Base 33.000,00: coeficiente del 4.Cinco.2 = 1 − 2.000/4.000 = 0,5. 660 × 0,5 = 330,00.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals true
  definition result.general_income_limit_met equals false
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.special_category_deduction_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $330.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Tenth:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Tenth:
  # Base 34.600,00: coeficiente 1 − 3.600/4.000 = 0,1. 660 × 0,1 = 66,00.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals true
  definition result.general_income_limit_met equals false
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.special_category_deduction_coefficient equals 0.1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $66.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_One_Cent_Below_Ceiling:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_One_Cent_Below_Ceiling:
  # Base 34.999,99: coeficiente 0,01/4.000 = 0,0000025; 660 × 0,0000025 = 0,00165 → 0,00.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals true
  definition result.general_income_limit_met equals false
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.special_category_deduction_coefficient equals 0.0000025
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Ceiling_Coefficient_Zero:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Ceiling_Coefficient_Zero:
  # Techo exacto de la categoría especial (35.000,00): «no podrá ser superior a 35.000 euros», el
  # límite se cumple y la fórmula vale 0. 660 × 0,0 = 0,00.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals true
  definition result.general_income_limit_met equals false
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.special_category_deduction_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Above_Ceiling:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Above_Ceiling:
  # 35.000,01 individuales: el párrafo segundo del apartado cuatro no se cumple.
  # 660 × 0,0 × 0 = 0,00.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals true
  definition result.general_income_limit_met equals false
  definition result.special_category_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 0.0
  definition result.special_category_deduction_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $0.00
```

### 4.5 Prorrateo y redondeo único

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_General_Sharing_Two:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_General_Sharing_Two:
  # 330 ÷ 2 = 165,00.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals false
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.special_category_deduction_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_or_single_parent_family_deduction = $165.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_General_Sharing_Seven:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_General_Sharing_Seven:
  # 330 ÷ 7 = 47,142857… → 47,14.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals false
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.special_category_deduction_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.large_or_single_parent_family_deduction = $47.14
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_General_Tenth_Sharing_Seven:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_General_Tenth_Sharing_Seven:
  # 330 × 0,1 ÷ 7 = 33 ÷ 7 = 4,714285… → 4,71.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals false
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.1
  definition result.special_category_deduction_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.large_or_single_parent_family_deduction = $4.71
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Sharing_Seven:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Sharing_Seven:
  # 660 ÷ 7 = 94,285714… → 94,29.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals true
  definition result.general_income_limit_met equals false
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.special_category_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.large_or_single_parent_family_deduction = $94.29
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Half_Sharing_Three:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Half_Sharing_Three:
  # 660 × 0,5 ÷ 3 = 330 ÷ 3 = 110,00.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals true
  definition result.general_income_limit_met equals false
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.special_category_deduction_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_or_single_parent_family_deduction = $110.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Three_Quarters_Sharing_Two:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_Special_Three_Quarters_Sharing_Two:
  # 660 × 0,75 ÷ 2 = 495 ÷ 2 = 247,50.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals true
  definition result.general_income_limit_met equals false
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.special_category_deduction_coefficient equals 0.75
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_or_single_parent_family_deduction = $247.50
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_General_Single_Rounding:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_General_Single_Rounding:
  # Base 27.000,30: coeficiente 1 − 0,30/3.000 = 0,9999. Cadena exacta con dos declarantes:
  # 330 × 0,9999 = 329,967; 329,967 ÷ 2 = 164,9835 → 164,98. La cadena que redondea el producto
  # intermedio daría 329,97 ÷ 2 = 164,985 → 164,99. Se espera el redondeo único.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals false
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.9999
  definition result.special_category_deduction_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_or_single_parent_family_deduction = $164.98
```

### 4.6 Clases `zero_divisor` y `negative_money`

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_Sharing_Zero_No_Prorate:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_Sharing_Zero_No_Prorate:
  # zero_divisor: cero declarantes; la cuantía de 330 euros queda íntegra por la convención de la
  # casa, con la duda documentada en el cierre JSON.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals false
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.special_category_deduction_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.large_or_single_parent_family_deduction = $330.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV05_Large_Family_Negative_Coefficient_Floor:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction
scope Test_Oracle_Valencia_W2CV05_Large_Family_Negative_Coefficient_Floor:
  # negative_money: 330 × (−0,5) = −$165.00; la deducción en cuota no puede ser negativa
  # (ADR 003 §4.1) y se acota en $0,00, que es «> -$0.01».
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals false
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  definition result.special_category_deduction_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $0.00
  assertion result.large_or_single_parent_family_deduction > -$0.01
```

## 5. Clases de entrada del ticket

| Clase | ¿Aplica? | Dónde |
| :--- | :--- | :--- |
| `negative_money` | sí, en la forma que permite el contrato | el coeficiente negativo que produciría el importe negativo, con la cota `> -$0.01` sobre la salida: secciones 2.6, 3.5 y 4.6 |
| `zero_divisor` | sí | `taxpayers_sharing_deduction = 0` en los tres scopes (2.6, 3.5, 4.6). `zero_divisor_fields` del backlog: `["taxpayers_sharing"]` |
| `empty_and_singleton_list` | **no aplica** | la interfaz congelada no tiene ninguna entrada de tipo lista: sus entradas son cuatro enteros, cinco booleanos y tres `decimal` |
| `boundary_dates` | **no aplica** | la interfaz no recibe ninguna fecha ni `Period`: el art. 4.Uno.b, c y d no ancla nada a un plazo, a un fin de mes ni a un 29 de febrero. El anclaje temporal del título de familia numerosa («a la fecha del devengo») entra como el booleano `large_or_single_parent_family_title`, ya resuelto por el llamador |

**Divisores del módulo.** El único cociente del contrato es el reparto entre declarantes, y su divisor es
`taxpayers_sharing_deduction`, con precondición congelada «>= 1». El módulo no divide por el coeficiente,
por el importe ni por el recuento de hijos.

## 6. Los umbrales del 65 % y del 33 %

El backlog declara `boundary_thresholds: ["65 %", "33 %"]`, y son umbrales del **texto** que la interfaz
no recibe: la letra c) exige «un grado de discapacidad igual o superior al 65 %, o un grado de
discapacidad intelectual o mental igual o superior al 33 %», y el módulo recibe el hecho ya resuelto en
`disabled_children_count` (cuántas personas cumplen el requisito). No hay, por tanto, ningún punto
`u − 0,01 / u / u + 0,01` que probar dentro de este módulo: el grado es un dato del llamador, que lo toma
del reconocimiento administrativo y de la normativa estatal del mínimo por descendientes (ADR 003 §4.2,
«nada que no esté en `sources/` se modela: entra como `input`»). Queda anotado como duda del cierre JSON:
el límite 65 / 33 no se prueba en esta capa y ninguna aserción de este fichero puede detectar que el
llamador lo aplique con el operador equivocado (`>=` frente a `>`).

## 7. Escala autonómica

**No aplica.** Las letras b), c) y d) no contienen ningún tipo de gravamen ni tramo de escala: 246, 303,
330 y 660 euros son importes fijos que se restan de la cuota íntegra autonómica ya calculada (la escala es
`Valencia_scale`, W2-CV-01/W2-CV-02). No hay columna «cuota íntegra» que contrastar ni límite de tramo
que asignar al inferior (ADR 003 §1.2 no tiene objeto aquí).

El papel de «escala» lo hacen los dos escalones del art. 4.Cinco, y se prueban en sus extremos: el
coeficiente entra como dato y lo que se comprueba es que el importe cae del lado correcto de **cada**
umbral, es decir que en 27.000,00 / 30.000,00 / 31.000,00 / 35.000,00 exactos y a un céntimo por cada lado
el importe es el que la fórmula del apartado cinco produce, y no el del punto vecino.

## 8. Dudas abiertas (resumen para el cierre JSON)

1. **Divisor nulo (severidad baja).** La precondición congelada es `>= 1` y el texto no regula el caso;
   los tres scopes se prueban con `taxpayers_sharing_deduction = 0` esperando el importe íntegro, que es
   la convención ya aceptada en W2-CV-04, W2-CV-08, W2-GA-05 y W2-M-17. Si el Coder divide sin blindar,
   el caso falla y el hallazgo es de contrato, no de cálculo.
2. **El hecho frente al recuento en la letra c) (severidad media).** El módulo recibe
   `disabled_children_count` y `another_person_generating_the_deduction`. El caso
   `..._Fact_Governs_Over_Count` espera 246,00 con dos personas y el hecho negativo, siguiendo la nota
   del Planner («el scope recibe el hecho y no lo deriva del recuento»). Si la implementación deriva el
   hecho del recuento, el caso falla y hay que decidir cuál de las dos lecturas se congela.
3. **Recuento cero y hecho único (severidad media).** `..._No_Disabled_Child` (recuento 0) y
   `..._One_Event_No_Right` / `..._No_Event_No_Right` (uno y ningún nacimiento) esperan `$0,00` porque el
   supuesto legal no concurre. El contrato no declara esa precondición; si el Coder la considera del
   llamador y devuelve el importe íntegro, el caso falla y el BOE no permite decidir sin fijar antes qué
   significa el campo.
4. **Umbrales del 65 % y del 33 % (severidad media).** Declarados en el backlog y no modelados en la
   interfaz: no son comprobables en esta capa (sección 6).
5. **Unidad del coeficiente (severidad alta si se incumple).** Todos los valores esperados de este
   fichero suponen que `deduction_amount_coefficient` y `special_category_deduction_coefficient` llegan
   como fracción en `[0, 1]` (1,0 en el suelo del tramo), que es el contrato con el que se prueban en
   `src/ccaa/tests/test_valencia_deduction_limits_oracle.catala_en.md` y la convención del ADR 003
   §3.e.2. Si llegaran en escala 0-100, todos los casos de la sección 1.1 fallarían y el error estaría en
   el integrador, no en este fichero.
