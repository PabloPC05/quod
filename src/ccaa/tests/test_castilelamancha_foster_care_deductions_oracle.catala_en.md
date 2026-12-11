> Using CastileLaMancha_foster_care_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CM-05 Deducciones por acogimiento familiar no remunerado de menores y de mayores de 65 años o discapacitados (arts. 7 y 8)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado
de Castilla-La Mancha (`sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md`, norma
`BOE-A-2014-1368`, commit `48d5294f256160c6c3bca73b014a17696f623da0`), artículos 7 y 8 (líneas
255–274 y 277–288), y desde la `catala-metadata` congelada del ticket (huella
`0efbadf32535f725c63d7a269cfb94d767d5d46bc4d7d8478f94a3940786fc39`). No se ha leído ni ejecutado
el módulo del Coder ni sus tests: si algún caso falla, el hallazgo es que la implementación (o la
spec congelada) no reproduce el BOE, y se escala con el cierre JSON.

## Texto de partida (cita literal de los apartados que fijan las cuentas)

- Art. 7.1: «Los contribuyentes podrán deducirse, por cada menor en régimen de acogimiento familiar
  no remunerado temporal, permanente o por delegación de guarda para la convivencia preadoptiva, por
  acuerdo administrativo o judicial, siempre que convivan con el menor durante más de ciento ochenta
  y tres días del período impositivo, las siguientes cantidades: a) 500 euros si se trata del primer
  menor en régimen de acogimiento familiar no remunerado o por delegación de guarda para la
  convivencia preadoptiva. b) 600 euros si se trata del segundo menor o sucesivo en régimen de
  acogimiento familiar no remunerado o por delegación de guarda para la convivencia preadoptiva.»
- Art. 7.2: «A efectos de determinación del número de orden del menor acogido solamente se computarán
  aquellos menores que hayan permanecido en dicho régimen durante más de ciento ochenta y tres días
  del período impositivo. En ningún caso, se computarán los menores que hayan sido adoptados durante
  dicho período impositivo por el contribuyente.»
- Art. 7.3: «No dará lugar a esta deducción el supuesto de acogimiento familiar temporal o por
  delegación de guarda para la convivencia preadoptiva, cuando se produjera la adopción del menor
  durante el período impositivo, sin perjuicio de la aplicación de la deducción establecida en el
  artículo 1 de esta ley.»
- Art. 7.4: «En el supuesto de acogimiento de menores por matrimonios o uniones de hecho, el importe
  de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos si optaran
  por tributación individual.»
- Art. 7.5.a): «Que la suma de la base imponible general y la del ahorro del contribuyente no sea
  superior a 12.500 euros en tributación individual o a 25.000 euros en tributación conjunta.»
- Art. 8.1: «Los contribuyentes podrán deducirse 600 euros por cada persona mayor de 65 años o con un
  grado de discapacidad acreditado igual o superior al 33 por ciento, que conviva con el contribuyente
  durante más de ciento ochenta y tres días al año en régimen de acogimiento sin contraprestación,
  cuando por ello no hayan obtenido ayudas o subvenciones de la Comunidad Autónoma de Castilla-La
  Mancha.»
- Art. 8.2: «No se podrá practicar la presente deducción, en el supuesto de acogimiento de mayores de
  65 años, cuando el acogido esté ligado al contribuyente por un vínculo de parentesco de
  consanguinidad o de afinidad hasta el cuarto grado incluido.»
- Art. 8.3: «Cuando la persona acogida genere el derecho a la deducción para más de un contribuyente
  simultáneamente, el importe de la misma se prorrateará por partes iguales en la declaración de cada
  uno de ellos si optaran por tributación individual.»
- Art. 8.4.a): «Que la suma de la base imponible general y la del ahorro del contribuyente no sea
  superior a 12.500 euros en tributación individual o a 25.000 euros en tributación conjunta.»

## Reglas de traducción aplicadas (ADR 003)

| Fórmula del BOE | Operador en el modelo | Fuente |
| :--- | :--- | :--- |
| «no sea superior a 12.500 euros» (arts. 7.5.a y 8.4.a) | `(general + savings) <= $12,500.00` en individual | ADR 003 §1.1, fila «no superior a U»: el valor exacto queda **dentro** |
| «no sea superior a 25.000 euros» (arts. 7.5.a y 8.4.a) | `(general + savings) <= $25,000.00` en conjunta | ADR 003 §1.1, ídem |
| «500 euros si se trata del primer menor» (art. 7.1.a) | ordinal 1.º → 500 | lectura literal |
| «600 euros si se trata del segundo menor o sucesivo» (art. 7.1.b) | ordinales 2.º y siguientes → 600 cada uno | lectura literal |
| «600 euros por cada persona» (art. 8.1) | 600 × número de personas computadas | lectura literal |
| «prorrateará por partes iguales» (arts. 7.4 y 8.3) | una sola conversión a `money` al final, en `decimal` | ADR 003 §3.c.1 y §3.d.1 |
| «más de ciento ochenta y tres días» (arts. 7.1, 7.2 y 8.1) | ya contado por el llamador: solo entran los menores o personas con **más de 183 días** | ADR 003 §2.3 y notas del ticket |
| «mayor de 65 años» / «igual o superior al 33 por ciento» (art. 8.1) | hecho acreditado del llamador: `fostered_persons_over_65_or_disabled` cuenta solo los que cumplen | notas del ticket |
| «parentesco … hasta el cuarto grado incluido» (art. 8.2) y «adoptados durante dicho período» (arts. 7.2 y 7.3) | hechos del llamador: no se computan los acogimientos excluidos | notas del ticket |

Consecuencias que se usan en las cuentas:

1. **«No sea superior a» es inclusivo**: 12.500,00 y 25.000,00 exactos **sí** dan derecho; 12.500,01 y
   25.000,01 **no**.
2. **El modo de tributación cambia el umbral**, no la cuantía: la misma base de 20.000,00 no da
   derecho en individual (supera 12.500,00) y sí en conjunta (no supera 25.000,00).
3. **Los umbrales de 183 días, 65 años y 33 % no llegan al módulo como entradas**: la
   `catala-metadata` congelada recibe los contadores ya filtrados (`fostered_minors`,
   `fostered_persons_over_65_or_disabled`). Este Oracle no puede probarlos como fecha ni como edad;
   se prueban en el único punto que el modelo expone: el contador en 0 (no hay hecho) frente a 1 (hay
   un hecho), y quedan documentados aquí como fronteras del llamador.
4. **Un solo redondeo por resultado**: cada cuantía unitaria se compone en `decimal`, se divide por
   `taxpayers_sharing_deduction` y el total se convierte a `money` una única vez (ADR 003 §3.c.1 y
   §3.d.1). Redondear cuota a cuota y sumar céntimos es la alternativa prohibida, y hay casos que la
   discriminan (3 menores entre 7: 242,86 frente a 242,85; 4 menores entre 7: 328,57 frente a 328,56;
   2 personas entre 7: 171,43 frente a 171,42; 5 personas entre 7: 428,57 frente a 428,55).
5. **Suelo `$0`**: con cero menores, cero personas o límite de base superado, la deducción es `$0`
   (ADR 003 §4.1); el suelo también alcanza a cada sumando por separado, de modo que un primer menor
   inexistente no resta nada.
6. **Escala autonómica: no aplica.** Este ticket no modela tipo de gravamen ni tramo alguno (los
   arts. 7 y 8 son deducciones de cuota con importe fijo), así que no hay columna «cuota íntegra» que
   comprobar. El papel de «tramos» lo hacen los puestos del art. 7.1 (500,00 el primero / 600,00 los
   sucesivos) y se prueban en sus tres primeras posiciones y en el escalón 1 → 2.
7. **Cadena de excepciones**: la `catala-metadata` congelada no declara ningún `label` ni
   `exception` en estos dos `scope`; las exclusiones del art. 7.2/7.3 (menor adoptado en el período)
   y del art. 8.2 (parentesco hasta el cuarto grado) entran resueltas como contadores del llamador.
   Lo que sí prevalece sobre todo lo demás es el requisito de base imponible: con el límite superado
   la deducción es `$0` aunque haya muchos menores o personas computadas, y así se prueba.
8. **Prorrateo y tributación conjunta**: los arts. 7.4 y 8.3 prorratean «si optaran por tributación
   individual». Todos los casos en `Joint` de este fichero llevan `taxpayers_sharing_deduction = 1`
   (en conjunta hay una sola declaración y el reparto no tiene objeto), de modo que la aserción no
   depende de cómo interprete el módulo esa combinación; la duda queda abierta en el cierre JSON.

## Puntos de frontera y clases de entrada cubiertas

| Frontera del ticket | `u-0.01` | `u` | `u+0.01` |
| :--- | :--- | :--- | :--- |
| $12.500,00 (arts. 7.5.a y 8.4.a, individual) | 12.499,99 → deducción íntegra | 12.500,00 → deducción íntegra | 12.500,01 → `$0` |
| $25.000,00 (arts. 7.5.a y 8.4.a, conjunta) | 24.999,99 → deducción íntegra | 25.000,00 → deducción íntegra | 25.000,01 → `$0` |
| $0 (suelo, ADR 003 §4.1) | — | base 0,00 con un menor → 500,00 | base 0,01 → 500,00 |

| Frontera del llamador | `u-1` | `u` | `u+1` |
| :--- | :--- | :--- | :--- |
| 183 días (arts. 7.1, 7.2 y 8.1) | 182 días: no computa (llamador) | 183 días: **no** computa («más de») | 184 días: computa (llamador) |
| 65 años (art. 8.1) | 64 años sin discapacidad: no computa | 65 años exactos: computa | 66 años: computa |
| 33 % de discapacidad (art. 8.1) | 32 %: no computa | 33 % exactos: computa | 34 %: computa |

Esos tres umbrales no son entradas del `scope` (ver consecuencia 3); se prueban a través del
contador: `0` cuando ningún menor o persona cumple, `1` cuando cumple el primero.

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` | `general_tax_base = -$1,000.00` (art. 7) y `general_tax_base = -$2,000.00` con `savings_tax_base = -$1,000.00` (art. 8): la suma queda por debajo del umbral y la deducción es la íntegra |
| `zero_divisor` | `taxpayers_sharing_deduction = 0` en ambos `scope`: la spec protege el divisor con `Integer.max of 1` (ADR 003 §4.4), así que el importe es el íntegro |
| `empty_and_singleton_list` | no aplica: la metadata congelada no declara ninguna `list`, solo contadores `integer`; el recorrido se prueba en el contador `0` (vacío funcional) y `1` (singleton) |
| `boundary_dates` | no aplica: el `scope` no recibe fechas, recibe contadores ya contados por el llamador (ADR 003 §2.3) |

## Cuentas a mano — Art. 7 (CastileLaManchaFosterCareDeduction)

### Cuantía por puesto (art. 7.1), sin prorrateo

| Menores que computan | Cadena exacta en `decimal` | `money` |
| ---: | :--- | ---: |
| 0 | 0 | $0 |
| 1 | 500,00 | $500.00 |
| 2 | 500,00 + 600,00 = 1.100,00 | $1,100.00 |
| 3 | 1.100,00 + 600,00 = 1.700,00 | $1,700.00 |
| 4 | 1.700,00 + 600,00 = 2.300,00 | $2,300.00 |
| 10 | 500,00 + 9 × 600,00 = 5.900,00 | $5,900.00 |

### Prorrateo por contribuyentes (art. 7.4)

| Menores | `n` | Cadena exacta | Un solo redondeo (correcto) | Redondeo por cuota (prohibido) |
| ---: | ---: | :--- | ---: | ---: |
| 1 | 2 | 500,00 ÷ 2 = 250,00 | $250.00 | $250.00 |
| 1 | 3 | 500,00 ÷ 3 = 166,6666… | $166.67 | $166.67 |
| 1 | 6 | 500,00 ÷ 6 = 83,3333… | $83.33 | $83.33 |
| 1 | 7 | 500,00 ÷ 7 = 71,42857… | $71.43 | $71.43 |
| 2 | 3 | 1.100,00 ÷ 3 = 366,6666… | $366.67 | $366.67 |
| 2 | 7 | 1.100,00 ÷ 7 = 157,14285… | $157.14 | $157.14 |
| 2 | 8 | 1.100,00 ÷ 8 = 137,50 | $137.50 | $137.50 |
| 3 | 2 | 1.700,00 ÷ 2 = 850,00 | $850.00 | $850.00 |
| 3 | 3 | 1.700,00 ÷ 3 = 566,6666… | $566.67 | $566.67 |
| **3** | **7** | **1.700,00 ÷ 7 = 242,857142…** | **$242.86** | **$242.85** |
| **4** | **7** | **2.300,00 ÷ 7 = 328,571428…** | **$328.57** | **$328.56** |

La fila 3/7 discrimina: 500,00 ÷ 7 = 71,43 y 600,00 ÷ 7 = 85,71, luego 71,43 + 85,71 + 85,71 =
242,85 frente a 242,86 del cociente exacto. La fila 4/7 confirma: 71,43 + 3 × 85,71 = 328,56 frente a
328,57.

### Fronteras de base imponible (art. 7.5.a)

| Modo | `general_tax_base` | `savings_tax_base` | Suma | ¿Dentro? | 2 menores → |
| :--- | ---: | ---: | ---: | :--- | ---: |
| Individual | 12.499,99 | 0,00 | 12.499,99 | sí | $1,100.00 |
| Individual | 12.500,00 | 0,00 | 12.500,00 | sí (inclusivo) | $1,100.00 |
| Individual | 12.500,01 | 0,00 | 12.500,01 | no | $0 |
| Individual | 9.000,00 | 3.500,00 | 12.500,00 | sí | $1,100.00 |
| Individual | 9.000,00 | 3.500,01 | 12.500,01 | no | $0 |
| Conjunta | 24.999,99 | 0,00 | 24.999,99 | sí | $1,100.00 |
| Conjunta | 25.000,00 | 0,00 | 25.000,00 | sí (inclusivo) | $1,100.00 |
| Conjunta | 25.000,01 | 0,00 | 25.000,01 | no | $0 |
| Individual | 20.000,00 | 0,00 | 20.000,00 | no (supera 12.500) | $0 |
| Conjunta | 20.000,00 | 0,00 | 20.000,00 | sí (no supera 25.000) | $1,100.00 |

## Cuentas a mano — Art. 8 (CastileLaManchaElderlyFosterCareDeduction)

### Cuantía por persona (art. 8.1), sin prorrateo

| Personas que computan | Cadena exacta | `money` |
| ---: | :--- | ---: |
| 0 | 0 | $0 |
| 1 | 600,00 | $600.00 |
| 2 | 600,00 × 2 = 1.200,00 | $1,200.00 |
| 3 | 600,00 × 3 = 1.800,00 | $1,800.00 |
| 4 | 600,00 × 4 = 2.400,00 | $2,400.00 |
| 5 | 600,00 × 5 = 3.000,00 | $3,000.00 |

### Prorrateo por contribuyentes (art. 8.3)

| Personas | `n` | Cadena exacta | Un solo redondeo (correcto) | Redondeo por persona (prohibido) |
| ---: | ---: | :--- | ---: | ---: |
| 1 | 2 | 600,00 ÷ 2 = 300,00 | $300.00 | $300.00 |
| 1 | 3 | 600,00 ÷ 3 = 200,00 | $200.00 | $200.00 |
| 1 | 7 | 600,00 ÷ 7 = 85,714285… | $85.71 | $85.71 |
| 1 | 9 | 600,00 ÷ 9 = 66,6666… | $66.67 | $66.67 |
| 2 | 7 | 1.200,00 ÷ 7 = 171,428571… | **$171.43** | **$171.42** |
| 3 | 4 | 1.800,00 ÷ 4 = 450,00 | $450.00 | $450.00 |
| 4 | 3 | 2.400,00 ÷ 3 = 800,00 | $800.00 | $800.00 |
| 5 | 7 | 3.000,00 ÷ 7 = 428,571428… | **$428.57** | **$428.55** |

### Fronteras de base imponible (art. 8.4.a)

Mismas cuentas que el art. 7.5.a: umbral 12.500,00 en individual y 25.000,00 en conjunta, ambos
inclusivos; una persona computada lleva 600,00 y ninguna lleva 0.

## Casos — Art. 7 (CastileLaManchaFosterCareDeduction)

```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Zero:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Zero:
  # Art. 7.1, «por cada menor»: sin menores computados no hay deducción. Contador 0 (vacío funcional).
  definition result.fostered_minors equals 0
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_One_Base_Zero:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_One_Base_Zero:
  # Frontera $0 del suelo (ADR 003 §4.1): un menor con base 0,00 → art. 7.1.a), 500,00.
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_One_Base_One_Cent:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_One_Base_One_Cent:
  # Frontera $0.01 del suelo: 0,01 de base sigue muy por debajo de 12.500 → 500,00.
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Two:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Two:
  # Art. 7.1.a) y b): 500,00 + 600,00 = 1.100,00.
  definition result.fostered_minors equals 2
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $1,100.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Three:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Three:
  # Escalón 1 → 2 cerrado: 500,00 + 600,00 + 600,00 = 1.700,00.
  definition result.fostered_minors equals 3
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $1,700.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Four:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Four:
  # «segundo menor o sucesivo»: el cuarto va al tipo de 600,00. 1.700,00 + 600,00 = 2.300,00.
  definition result.fostered_minors equals 4
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $2,300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Ten:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Ten:
  # Diez menores: 500,00 + 9 × 600,00 = 5.900,00.
  definition result.fostered_minors equals 10
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $5,900.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Individual_Limit_Minus_One_Cent:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Individual_Limit_Minus_One_Cent:
  # u-0.01 del umbral de 12.500,00 (art. 7.5.a, individual): 12.499,99 no es superior → 1.100,00.
  definition result.fostered_minors equals 2
  definition result.general_tax_base equals $12,499.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $1,100.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Individual_Limit_Exact:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Individual_Limit_Exact:
  # u del umbral: 12.500,00 exactos quedan dentro («no sea superior a», ADR 003 §1.1) → 1.100,00.
  definition result.fostered_minors equals 2
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $1,100.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Individual_Limit_Plus_One_Cent:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Individual_Limit_Plus_One_Cent:
  # u+0.01 del umbral: 12.500,01 sí es superior → sin deducción, aunque computen 2 menores.
  definition result.fostered_minors equals 2
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Individual_Sum_Of_Bases_Exact:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Individual_Sum_Of_Bases_Exact:
  # El art. 7.5.a) manda sumar las dos bases: 9.000,00 + 3.500,00 = 12.500,00 → dentro, 1.100,00.
  definition result.fostered_minors equals 2
  definition result.general_tax_base equals $9,000.00
  definition result.savings_tax_base equals $3,500.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $1,100.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Individual_Sum_Of_Bases_Plus_One_Cent:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Individual_Sum_Of_Bases_Plus_One_Cent:
  # 9.000,00 + 3.500,01 = 12.500,01 → fuera del umbral. La suma manda, no cada base.
  definition result.fostered_minors equals 2
  definition result.general_tax_base equals $9,000.00
  definition result.savings_tax_base equals $3,500.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Joint_Limit_Minus_One_Cent:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Joint_Limit_Minus_One_Cent:
  # u-0.01 del umbral de 25.000,00 (art. 7.5.a, conjunta): 24.999,99 → dentro, 1.100,00.
  definition result.fostered_minors equals 2
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $1,100.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Joint_Limit_Exact:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Joint_Limit_Exact:
  # u del umbral: 25.000,00 exactos quedan dentro del límite de la tributación conjunta.
  definition result.fostered_minors equals 2
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $1,100.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Joint_Limit_Plus_One_Cent:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Joint_Limit_Plus_One_Cent:
  # u+0.01 del umbral: 25.000,01 → fuera, $0.
  definition result.fostered_minors equals 2
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Twenty_Thousand_Individual:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Twenty_Thousand_Individual:
  # El modo elige el umbral: 20.000,00 supera 12.500,00 en individual → $0.
  definition result.fostered_minors equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Twenty_Thousand_Joint:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Twenty_Thousand_Joint:
  # Misma base en conjunta: 20.000,00 no supera 25.000,00 → 1.100,00.
  definition result.fostered_minors equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $1,100.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Limit_Prevails_Over_Five_Minors:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Limit_Prevails_Over_Five_Minors:
  # El requisito del art. 7.5.a) prevalece sobre la cuantía: cinco menores (3.500,00) y
  # 12.500,01 de base → $0.
  definition result.fostered_minors equals 5
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Prorate_Two_One_Minor:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Prorate_Two_One_Minor:
  # Art. 7.4: 500,00 ÷ 2 = 250,00.
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.foster_care_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Prorate_Three_One_Minor:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Prorate_Three_One_Minor:
  # 500,00 ÷ 3 = 166,6666… → 166,67.
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.foster_care_deduction = $166.67
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Prorate_Six_One_Minor:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Prorate_Six_One_Minor:
  # 500,00 ÷ 6 = 83,3333… → 83,33.
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 6
  assertion result.foster_care_deduction = $83.33
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Prorate_Seven_One_Minor:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Prorate_Seven_One_Minor:
  # 500,00 ÷ 7 = 71,42857… → 71,43.
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.foster_care_deduction = $71.43
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Prorate_Three_Two_Minors:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Prorate_Three_Two_Minors:
  # 1.100,00 ÷ 3 = 366,6666… → 366,67.
  definition result.fostered_minors equals 2
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.foster_care_deduction = $366.67
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Prorate_Seven_Two_Minors:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Prorate_Seven_Two_Minors:
  # 1.100,00 ÷ 7 = 157,14285… → 157,14.
  definition result.fostered_minors equals 2
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.foster_care_deduction = $157.14
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Prorate_Eight_Two_Minors:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Prorate_Eight_Two_Minors:
  # 1.100,00 ÷ 8 = 137,50: el cociente es exacto y no hay redondeo que decidir.
  definition result.fostered_minors equals 2
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 8
  assertion result.foster_care_deduction = $137.50
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Prorate_Two_Three_Minors:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Prorate_Two_Three_Minors:
  # 1.700,00 ÷ 2 = 850,00.
  definition result.fostered_minors equals 3
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.foster_care_deduction = $850.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Prorate_Three_Three_Minors:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Prorate_Three_Three_Minors:
  # 1.700,00 ÷ 3 = 566,6666… → 566,67.
  definition result.fostered_minors equals 3
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.foster_care_deduction = $566.67
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Prorate_Seven_Three_Minors:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Prorate_Seven_Three_Minors:
  # El caso que discrimina el redondeo único (ADR 003 §3.c.1 y §3.d.1): tres menores entre siete.
  # 1.700,00 ÷ 7 = 242,857142… → 242,86. Redondear cuota a cuota daría 71,43 + 85,71 + 85,71 = 242,85.
  definition result.fostered_minors equals 3
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.foster_care_deduction = $242.86
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Prorate_Seven_Four_Minors:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Prorate_Seven_Four_Minors:
  # Segundo discriminante del redondeo único: cuatro menores entre siete.
  # 2.300,00 ÷ 7 = 328,571428… → 328,57. Cuota a cuota: 71,43 + 3 × 85,71 = 328,56.
  definition result.fostered_minors equals 4
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.foster_care_deduction = $328.57
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Zero_Divisor:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Zero_Divisor:
  # zero_divisor: divisor literal a 0. La spec congelada lo protege con Integer.max of 1, así que el
  # importe es el íntegro de los tres menores: 1.700,00. Lo que se prueba es que no hay división por
  # cero y que el suelo del divisor no anula la deducción.
  definition result.fostered_minors equals 3
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.foster_care_deduction = $1,700.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Minors_Negative_General_Base:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_Oracle_W2CM05_Minors_Negative_General_Base:
  # negative_money: base general negativa literal (-1.000,00). La suma con la del ahorro (0,00) queda
  # muy por debajo de 12.500,00 y el art. 7.1.a) da 500,00.
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $500.00
```

## Casos — Art. 8 (CastileLaManchaElderlyFosterCareDeduction)

```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Zero:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Zero:
  # Art. 8.1, «por cada persona»: sin personas computadas no hay deducción. Contador 0 (vacío funcional).
  definition result.fostered_persons_over_65_or_disabled equals 0
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.elderly_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_One:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_One:
  # Contador 1 (singleton funcional) con base 0,00 → 600,00.
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.elderly_foster_care_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_One_Base_One_Cent:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_One_Base_One_Cent:
  # Frontera $0.01 del suelo: 0,01 de base no supera 12.500,00 → 600,00.
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.elderly_foster_care_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Two:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Two:
  # 600,00 × 2 = 1.200,00.
  definition result.fostered_persons_over_65_or_disabled equals 2
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.elderly_foster_care_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Three:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Three:
  # 600,00 × 3 = 1.800,00.
  definition result.fostered_persons_over_65_or_disabled equals 3
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.elderly_foster_care_deduction = $1,800.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Four:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Four:
  # 600,00 × 4 = 2.400,00.
  definition result.fostered_persons_over_65_or_disabled equals 4
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.elderly_foster_care_deduction = $2,400.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Five:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Five:
  # 600,00 × 5 = 3.000,00.
  definition result.fostered_persons_over_65_or_disabled equals 5
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.elderly_foster_care_deduction = $3,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Individual_Limit_Minus_One_Cent:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Individual_Limit_Minus_One_Cent:
  # u-0.01 del umbral de 12.500,00 (art. 8.4.a, individual): 12.499,99 → 600,00.
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $12,499.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.elderly_foster_care_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Individual_Limit_Exact:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Individual_Limit_Exact:
  # u del umbral: 12.500,00 exactos quedan dentro («no sea superior a») → 600,00.
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.elderly_foster_care_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Individual_Limit_Plus_One_Cent:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Individual_Limit_Plus_One_Cent:
  # u+0.01 del umbral: 12.500,01 → fuera del art. 8.4.a), $0.
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.elderly_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Individual_Sum_Of_Bases_Exact:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Individual_Sum_Of_Bases_Exact:
  # 9.000,00 + 3.500,00 = 12.500,00 → dentro, 600,00.
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $9,000.00
  definition result.savings_tax_base equals $3,500.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.elderly_foster_care_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Individual_Sum_Of_Bases_Plus_One_Cent:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Individual_Sum_Of_Bases_Plus_One_Cent:
  # 9.000,00 + 3.500,01 = 12.500,01 → fuera del umbral, $0.
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $9,000.00
  definition result.savings_tax_base equals $3,500.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.elderly_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Joint_Limit_Minus_One_Cent:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Joint_Limit_Minus_One_Cent:
  # u-0.01 del umbral de 25.000,00 (art. 8.4.a, conjunta): 24.999,99 → 600,00.
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.elderly_foster_care_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Joint_Limit_Exact:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Joint_Limit_Exact:
  # u del umbral: 25.000,00 exactos quedan dentro → 600,00.
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.elderly_foster_care_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Joint_Limit_Plus_One_Cent:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Joint_Limit_Plus_One_Cent:
  # u+0.01 del umbral: 25.000,01 → fuera, $0.
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.elderly_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Twenty_Thousand_Individual:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Twenty_Thousand_Individual:
  # 20.000,00 supera 12.500,00 en individual → $0, aunque compute una persona.
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.elderly_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Twenty_Thousand_Joint:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Twenty_Thousand_Joint:
  # La misma base en conjunta no supera 25.000,00 → 600,00.
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.elderly_foster_care_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Limit_Prevails_Over_Five_Persons:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Limit_Prevails_Over_Five_Persons:
  # El requisito del art. 8.4.a) prevalece: cinco personas (3.000,00) y 12.500,01 de base → $0.
  definition result.fostered_persons_over_65_or_disabled equals 5
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.elderly_foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Prorate_Two_One_Person:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Prorate_Two_One_Person:
  # Art. 8.3: 600,00 ÷ 2 = 300,00.
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.elderly_foster_care_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Prorate_Three_One_Person:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Prorate_Three_One_Person:
  # 600,00 ÷ 3 = 200,00.
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.elderly_foster_care_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Prorate_Seven_One_Person:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Prorate_Seven_One_Person:
  # 600,00 ÷ 7 = 85,714285… → 85,71.
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.elderly_foster_care_deduction = $85.71
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Prorate_Nine_One_Person:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Prorate_Nine_One_Person:
  # 600,00 ÷ 9 = 66,6666… → 66,67.
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 9
  assertion result.elderly_foster_care_deduction = $66.67
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Prorate_Seven_Two_Persons:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Prorate_Seven_Two_Persons:
  # Discriminante del redondeo único: dos personas entre siete.
  # 1.200,00 ÷ 7 = 171,428571… → 171,43. Persona a persona: 85,71 + 85,71 = 171,42.
  definition result.fostered_persons_over_65_or_disabled equals 2
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.elderly_foster_care_deduction = $171.43
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Prorate_Four_Three_Persons:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Prorate_Four_Three_Persons:
  # 1.800,00 ÷ 4 = 450,00.
  definition result.fostered_persons_over_65_or_disabled equals 3
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.elderly_foster_care_deduction = $450.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Prorate_Three_Four_Persons:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Prorate_Three_Four_Persons:
  # 2.400,00 ÷ 3 = 800,00.
  definition result.fostered_persons_over_65_or_disabled equals 4
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.elderly_foster_care_deduction = $800.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Prorate_Seven_Five_Persons:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Prorate_Seven_Five_Persons:
  # Segundo discriminante: cinco personas entre siete.
  # 3.000,00 ÷ 7 = 428,571428… → 428,57. Persona a persona: 5 × 85,71 = 428,55.
  definition result.fostered_persons_over_65_or_disabled equals 5
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.elderly_foster_care_deduction = $428.57
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Zero_Divisor:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Zero_Divisor:
  # zero_divisor: divisor literal a 0 protegido con Integer.max of 1 → importe íntegro de dos
  # personas: 1.200,00.
  definition result.fostered_persons_over_65_or_disabled equals 2
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.elderly_foster_care_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_W2CM05_Elderly_Negative_Bases:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_Oracle_W2CM05_Elderly_Negative_Bases:
  # negative_money: base general -2.000,00 y del ahorro -1.000,00. La suma (-3.000,00) no supera
  # 12.500,00 → 600,00 por la persona computada.
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals -$2,000.00
  definition result.savings_tax_base equals -$1,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.elderly_foster_care_deduction = $600.00
```

## Resumen de casos

| Grupo | `scope` | Casos |
| :--- | :--- | :--- |
| Cuantía por puesto (art. 7.1) | `CastileLaManchaFosterCareDeduction` | contador 0, 1, 2, 3, 4 y 10; fronteras $0 y $0.01 de base |
| Fronteras de base (art. 7.5.a) | `CastileLaManchaFosterCareDeduction` | 12.499,99 / 12.500,00 / 12.500,01; 24.999,99 / 25.000,00 / 25.000,01; suma de bases en el límite y a un céntimo; 20.000,00 en individual y en conjunta |
| Prorrateo (art. 7.4) | `CastileLaManchaFosterCareDeduction` | 1/2, 1/3, 1/6, 1/7, 2/3, 2/7, 2/8, 3/2, 3/3, 3/7, 4/7 |
| Clases de entrada | `CastileLaManchaFosterCareDeduction` | `zero_divisor` (n = 0), `negative_money` (base general -1.000,00) |
| Cuantía por persona (art. 8.1) | `CastileLaManchaElderlyFosterCareDeduction` | contador 0, 1, 2, 3, 4 y 5; fronteras $0.01 de base |
| Fronteras de base (art. 8.4.a) | `CastileLaManchaElderlyFosterCareDeduction` | 12.499,99 / 12.500,00 / 12.500,01; 24.999,99 / 25.000,00 / 25.000,01; suma de bases; 20.000,00 en individual y en conjunta |
| Prorrateo (art. 8.3) | `CastileLaManchaElderlyFosterCareDeduction` | 1/2, 1/3, 1/7, 1/9, 2/7, 3/4, 4/3, 5/7 |
| Clases de entrada | `CastileLaManchaElderlyFosterCareDeduction` | `zero_divisor` (n = 0), `negative_money` (bases negativas) |
| Requisito prevalente (arts. 7.5.a y 8.4.a) | ambos | límite superado con cinco menores / cinco personas → `$0` |

Total: 31 casos del art. 7 y 28 del art. 8 (59 escenarios `#[test]`).
