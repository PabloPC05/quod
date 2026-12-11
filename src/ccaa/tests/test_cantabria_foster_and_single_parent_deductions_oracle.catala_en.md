> Using Cantabria_foster_and_single_parent_deductions

# Tests (Oracle) — W2-CB-05 Deducción por acogimiento familiar de menores (art. 2.5) y deducción para familias monoparentales (art. 2.9)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md` §5.2).
No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo o la
`catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (BOCT-c-2008-90028, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), artículo 2.5 (líneas 174-175) y artículo 2.9 (líneas
240-249). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/cantabria.json`, con huella
`87b4e79671b41897d4eb898ce311fd2edac98f3e003a58760dd571eded56daa0`.

## 0. Texto de los artículos (cita literal)

**Artículo 2, apartado 5. Por acogimiento familiar de menores.**

5\. Por acogimiento familiar de menores. Los contribuyentes que reciban a menores en régimen de acogimiento familiar, siempre que hayan sido previamente seleccionados al efecto por una entidad pública de protección de menores y que no tengan relación de parentesco alguna, ni adopten durante el periodo impositivo al menor acogido, podrán deducir: a) 240 euros con carácter general, o b) el resultado de multiplicar 240 euros por el número máximo de menores que haya acogido de forma simultánea en el periodo impositivo. En todo caso, la cuantía de la deducción no podrá superar 1.200 euros. En el supuesto de acogimiento de menores por matrimonios, parejas de hecho o parejas que convivan de forma permanente en análoga relación de afectividad a las anteriores sin haber registrado su unión, el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos si optaran por tributación individual. Esta deducción será igualmente aplicable a las personas exacogedoras con las que conviva una persona mayor de edad que se hubiera tenido acogida hasta la mayoría de edad, siempre que la convivencia no se haya interrumpido y que la convivencia se dé bajo la aprobación y la supervisión de la entidad pública de protección de menores. En este último caso, la deducción está sujeta a los mismos requisitos que permiten la aplicación del mínimo por descendientes por los/las hijos/as mayores de edad que conviven en el domicilio familiar.

**Artículo 2, apartado 9. Deducción para familias monoparentales.**

9\. Deducción para familias monoparentales.

El titular de familia monoparental podrá deducirse 200 euros anuales en su declaración del IRPF, siempre que la base liquidable del periodo impositivo después de las reducciones por mínimo personal y familiar sea inferior a 31.485 euros.

A los efectos de esta Ley, en los casos de separación legal o cuando no existiera vínculo matrimonial, tendrá la consideración de familia monoparental la formada por la madre o el padre y los hijos que convivan con una u otro y que reúnan alguno de los siguientes requisitos:

a) Hijos menores de edad, con excepción de los que, con el consentimiento de los padres, vivan independientes de estos.

b) Hijos mayores de edad incapacitados judicialmente sujetos a patria potestad prorrogada o rehabilitada.

## 1. Reglas de traducción aplicadas (ADR 001, 002, 003 y 006; convenciones del fragmento)

| Fórmula del BOE | Operador / composición | Fuente |
| :--- | :--- | :--- |
| «podrán deducir: a) 240 euros con carácter general, o b) el resultado de multiplicar 240 euros por el número máximo de menores que haya acogido de forma simultánea» | letra a) es el caso `n = 1` de la letra b): `240 × n`, sin rama separada | literal: 240 × 1 = 240 (duda D-1 del backlog, resuelta así) |
| «En todo caso, la cuantía de la deducción no podrá superar 1.200 euros» | `min(240 × n, 1,200)` en `decimal` | ADR 003 §1.1, fila «no podrá superar U»: el valor exacto queda dentro (`<= U`) |
| «el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos» | la deducción ya topada se multiplica por la fracción de reparto | ADR 003 §3.c.1 y §3.d.1: cadena en `decimal`, una sola conversión a `money` |
| fracción de reparto (`prorated_share`) | acotada en `[0, 1]` | ADR 003 §3.e.2 («un tipo es una fracción en `[0, 1]`) y precondición del llamador del backlog |
| toda deducción en cuota | se acota en `$0` | ADR 003 §4.1, regla de las deducciones de la Oleada 2 (2026-12-10) |
| «podrá deducirse 200 euros anuales» (art. 2.9) | `$200.00`, importe fijo; no es un porcentaje | literal |
| «siempre que la base liquidable del periodo impositivo después de las reducciones por mínimo personal y familiar sea inferior a 31.485 euros» | `taxpayer_income_minus_allowance < $31,485.00`, umbral **estricto** | ADR 003 §1.1, fila «inferior a U»: el valor exacto queda fuera |
| límite de renta del art. 2.9 en tributación conjunta | un solo umbral, no se dobla | literal: el precepto no distingue modalidad; nota del backlog (Manual 2025, casillas [0500] + [0510] − [0520]) |
| `maximum_simultaneous_fostered_minors` fuera de dominio (`< 0`) | el suelo de `$0` de la deducción absorbe el producto negativo | ADR 003 §4.1 y §4.4 (la precondición es del llamador; el *scope* no inventa importes) |

No hay escala autonómica en este ticket —los arts. 2.5 y 2.9 son deducciones de cuota con importe
fijo—, así que no se prueban aquí tramos ni la columna «cuota íntegra» del cuadro del BOE: eso es
W2-CB-01 (`Cantabria_scale`). Tampoco hay `label`/`exception` en el texto de estos dos apartados: los
requisitos del supuesto (selección por la entidad pública, ausencia de parentesco, no adopción en el
periodo, convivencia e interrupción en el caso del exacogedor, concepto de familia monoparental) son
hechos del llamador y viajan resueltos en `maximum_simultaneous_fostered_minors`,
`prorated_share` y `single_parent_family_holder`; ninguna de esas condiciones prevalece sobre otra, de
modo que no hay cadena de excepciones que probar.

## 2. Cálculo a mano de los dos importes

### 2.1 Art. 2.5 — acogimiento familiar

```
cuantía_por_menores = min(240 × n, 1,200)      si n >= 0
                    = 0                        si n < 0   (suelo $0 de la deducción)
deducción           = cuantía_por_menores × share   (share acotado en [0, 1], un solo redondeo al céntimo)
```

El tope se aplica **antes** del prorrateo: el texto topa «la cuantía de la deducción» y después manda
prorratear «el importe de la deducción». Con dos declarantes individuales (share = 0,5) y seis menores,
el tope previo da 1.200 × 0,5 = 600 por declaración, y la suma de las dos (1.200) no supera el límite
legal; si se topara después del reparto, cada declaración daría 720 y la suma (1.440) rompería el
«en todo caso … no podrá superar 1.200 euros».

Cálculos usados en los casos:

| n | share | 240 × n | tope | × share | esperado |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1,0 | 0 | 0 | 0 | $0.00 |
| 1 | 1,0 | 240 | 240 | 240 | $240.00 |
| 1 | 0,5 | 240 | 240 | 120 | $120.00 |
| 1 | 0,25 | 240 | 240 | 60 | $60.00 |
| 1 | 0,1 | 240 | 240 | 24 | $24.00 |
| 1 | 0,99999 | 240 | 240 | 239,9976 | $240.00 |
| 1 | 0,123456 | 240 | 240 | 29,62944 | $29.63 |
| 1 | 0,0041875 | 240 | 240 | 1,005 | $1.01 |
| 2 | 1,0 | 480 | 480 | 480 | $480.00 |
| 2 | 0,5 | 480 | 480 | 240 | $240.00 |
| 2 | 0,75 | 480 | 480 | 360 | $360.00 |
| 3 | 1,0 | 720 | 720 | 720 | $720.00 |
| 3 | 0,0 | 720 | 720 | 0 | $0.00 |
| 4 | 1,0 | 960 | 960 | 960 | $960.00 |
| 5 | 1,0 | 1.200 | 1.200 | 1.200 | $1,200.00 |
| 5 | 0,5 | 1.200 | 1.200 | 600 | $600.00 |
| 5 | 0,25 | 1.200 | 1.200 | 300 | $300.00 |
| 5 | 0,99999 | 1.200 | 1.200 | 1.199,988 | $1,199.99 |
| 6 | 1,0 | 1.440 | 1.200 | 1.200 | $1,200.00 |
| 6 | 0,5 | 1.440 | 1.200 | 600 | $600.00 |
| 10 | 1,0 | 2.400 | 1.200 | 1.200 | $1,200.00 |

El redondeo es el del céntimo más próximo con la mitad al alza (ADR 003 §3.d, comportamiento nativo de
`money`): 29,62944 → 29,63; 239,9976 → 240,00; 1.199,988 → 1.199,99; 1,005 → 1,01 (no 1,00: no se
trunca). Los casos 1, 0 y 0,5 del subconjunto `n = 5` y `n = 6` son los que separan el tope previo del
tope posterior al prorrateo.

### 2.2 Art. 2.9 — familia monoparental

```
deducción = $200.00   si single_parent_family_holder y taxpayer_income_minus_allowance < $31,485.00
          = $0.00     en otro caso  (no hay reducción proporcional: por encima del umbral no hay derecho)
```

«Sea inferior a 31.485 euros» es `<` estricto (ADR 003 §1.1): 31.484,99 cumple, 31.485,00 **no**
cumple, 31.485,01 tampoco. La deducción no se minora por la renta: es un importe fijo de 200 euros
anuales, y el umbral solo abre o cierra el derecho. Un resultado negativo de
`taxpayer_income_minus_allowance` (base liquidable general más la del ahorro menos el mínimo personal y
familiar, arts. 50 y 56 LIRPF) es una renta inferior a 31.485 euros y por tanto cumple el límite: la
deducción sigue siendo $200.00, no se acota al importe de la renta.

## 3. Casos

### 3.1 Art. 2.5 — fronteras del tope de 1.200 y del importe de 240

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_Zero_Minors_Zero_Share_Nothing:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_Zero_Minors_Zero_Share_Nothing:
  # Sin menores acogidos no hay base: 240 × 0 = 0 y el suelo de $0 no tiene nada que recortar.
  # Art. 2.5 (la letra a) presupone un menor; con cero no nace el derecho).
  definition result.maximum_simultaneous_fostered_minors equals 0
  definition result.prorated_share equals 0.0
  assertion result.foster_care_deduction = $0.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_Zero_Minors_Full_Share_Nothing:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_Zero_Minors_Full_Share_Nothing:
  # Cero menores con la fracción de reparto íntegra: sigue siendo 0,00. Art. 2.5.
  definition result.maximum_simultaneous_fostered_minors equals 0
  definition result.prorated_share equals 1.0
  assertion result.foster_care_deduction = $0.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_One_Minor_General_Amount_240_00:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_One_Minor_General_Amount_240_00:
  # Letra a) del art. 2.5: «240 euros con carácter general». La letra b) con un menor coincide
  # (240 × 1 = 240), así que el importe es el mismo por las dos vías. Declaración individual de
  # un solo acogedor: fracción 1,0.
  definition result.maximum_simultaneous_fostered_minors equals 1
  definition result.prorated_share equals 1.0
  assertion result.foster_care_deduction = $240.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_One_Minor_Half_Share_120_00:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_One_Minor_Half_Share_120_00:
  # Prorrateo «por partes iguales» entre dos acogedores que tributan individualmente:
  # 240 × 0,5 = 120,00. Art. 2.5, párrafo del prorrateo.
  definition result.maximum_simultaneous_fostered_minors equals 1
  definition result.prorated_share equals 0.5
  assertion result.foster_care_deduction = $120.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_One_Minor_Quarter_Share_60_00:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_One_Minor_Quarter_Share_60_00:
  # Reparto en cuatro partes iguales: 240 × 0,25 = 60,00. Art. 2.5 (prorrateo por partes iguales).
  definition result.maximum_simultaneous_fostered_minors equals 1
  definition result.prorated_share equals 0.25
  assertion result.foster_care_deduction = $60.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_One_Minor_Tenth_Share_24_00:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_One_Minor_Tenth_Share_24_00:
  # Fracción de reparto con dos decimales exactos: 240 × 0,1 = 24,00. Art. 2.5.
  definition result.maximum_simultaneous_fostered_minors equals 1
  definition result.prorated_share equals 0.1
  assertion result.foster_care_deduction = $24.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_Two_Minors_480_00:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_Two_Minors_480_00:
  # Letra b) del art. 2.5: 240 × 2 = 480,00, por debajo del tope de 1.200.
  definition result.maximum_simultaneous_fostered_minors equals 2
  definition result.prorated_share equals 1.0
  assertion result.foster_care_deduction = $480.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_Two_Minors_Half_Share_240_00:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_Two_Minors_Half_Share_240_00:
  # 240 × 2 = 480 antes del reparto; 480 × 0,5 = 240,00 por declaración (la suma de las dos vuelve
  # a 480, el importe legal). Art. 2.5.
  definition result.maximum_simultaneous_fostered_minors equals 2
  definition result.prorated_share equals 0.5
  assertion result.foster_care_deduction = $240.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_Two_Minors_Three_Quarter_Share_360_00:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_Two_Minors_Three_Quarter_Share_360_00:
  # 480 × 0,75 = 360,00. Art. 2.5 (prorrateo).
  definition result.maximum_simultaneous_fostered_minors equals 2
  definition result.prorated_share equals 0.75
  assertion result.foster_care_deduction = $360.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_Three_Minors_720_00:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_Three_Minors_720_00:
  # 240 × 3 = 720,00 < 1.200: el tope no muerde. Art. 2.5 b).
  definition result.maximum_simultaneous_fostered_minors equals 3
  definition result.prorated_share equals 1.0
  assertion result.foster_care_deduction = $720.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_Three_Minors_Zero_Share_Nothing:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_Three_Minors_Zero_Share_Nothing:
  # Extremo inferior de la fracción de reparto: 720 × 0,0 = 0,00. Art. 2.5 (prorrateo).
  definition result.maximum_simultaneous_fostered_minors equals 3
  definition result.prorated_share equals 0.0
  assertion result.foster_care_deduction = $0.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_Four_Minors_960_00:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_Four_Minors_960_00:
  # 240 × 4 = 960,00 = tope − 240,00: último escalón antes del límite. Art. 2.5 b).
  definition result.maximum_simultaneous_fostered_minors equals 4
  definition result.prorated_share equals 1.0
  assertion result.foster_care_deduction = $960.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_Five_Minors_Cap_At_1_200_00:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_Five_Minors_Cap_At_1_200_00:
  # Frontera `u` del tope del art. 2.5: 240 × 5 = 1.200,00, exactamente el límite; «no podrá
  # superar 1.200 euros» es <= y el valor exacto queda dentro.
  definition result.maximum_simultaneous_fostered_minors equals 5
  definition result.prorated_share equals 1.0
  assertion result.foster_care_deduction = $1,200.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_Five_Minors_Cap_Minus_Cent_1_199_99:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_Five_Minors_Cap_Minus_Cent_1_199_99:
  # Frontera `u − 0,01` del tope alcanzada por la fracción de reparto: 1.200 × 0,99999 =
  # 1.199,988 → al céntimo más próximo, $1,199.99 (el cuarto decimal no llega a medio).
  # Art. 2.5 y ADR 003 §3.d.
  definition result.maximum_simultaneous_fostered_minors equals 5
  definition result.prorated_share equals 0.99999
  assertion result.foster_care_deduction = $1,199.99
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_Six_Minors_Capped_1_200_00:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_Six_Minors_Capped_1_200_00:
  # Frontera `u + 0,01` del tope: 240 × 6 = 1.440 supera los 1.200 euros y la deducción queda
  # topada en 1.200,00 (no 1.440,00). Art. 2.5, «En todo caso … no podrá superar 1.200 euros».
  definition result.maximum_simultaneous_fostered_minors equals 6
  definition result.prorated_share equals 1.0
  assertion result.foster_care_deduction = $1,200.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_Ten_Minors_Capped_1_200_00:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_Ten_Minors_Capped_1_200_00:
  # 240 × 10 = 2.400, muy por encima del tope: 1.200,00. Art. 2.5.
  definition result.maximum_simultaneous_fostered_minors equals 10
  definition result.prorated_share equals 1.0
  assertion result.foster_care_deduction = $1,200.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_Cap_Before_Proration_Six_Half_600_00:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_Cap_Before_Proration_Six_Half_600_00:
  # El tope se aplica a la cuantía y después se prorratea: min(240 × 6, 1.200) × 0,5 = 600,00.
  # Si se topara después del reparto saldrían 720,00 y las dos declaraciones sumarían 1.440,00,
  # por encima del límite legal. Art. 2.5, párrafos del tope y del prorrateo.
  definition result.maximum_simultaneous_fostered_minors equals 6
  definition result.prorated_share equals 0.5
  assertion result.foster_care_deduction = $600.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_Five_Minors_Half_Share_600_00:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_Five_Minors_Half_Share_600_00:
  # Coincide con el caso anterior por el otro lado: 1.200 × 0,5 = 600,00. Art. 2.5.
  definition result.maximum_simultaneous_fostered_minors equals 5
  definition result.prorated_share equals 0.5
  assertion result.foster_care_deduction = $600.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_Five_Minors_Quarter_Share_300_00:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_Five_Minors_Quarter_Share_300_00:
  # 1.200 × 0,25 = 300,00. Art. 2.5 (prorrateo de una cuantía ya topada).
  definition result.maximum_simultaneous_fostered_minors equals 5
  definition result.prorated_share equals 0.25
  assertion result.foster_care_deduction = $300.00
```

### 3.2 Art. 2.5 — redondeo único al céntimo y suelo en `$0`

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_Rounding_Half_Up_1_01:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_Rounding_Half_Up_1_01:
  # Mitad al alza: 240 × 0,0041875 = 1,005 exacto → $1.01 (no $1.00: la AEAT redondea, no trunca;
  # ADR 003 §3.d y §3.e.1).
  definition result.maximum_simultaneous_fostered_minors equals 1
  definition result.prorated_share equals 0.0041875
  assertion result.foster_care_deduction = $1.01
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_Rounding_Third_Decimal_29_63:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_Rounding_Third_Decimal_29_63:
  # Un solo redondeo final: 240 × 0,123456 = 29,62944 → $29.63. Art. 2.5 y ADR 003 §3.c.1.
  definition result.maximum_simultaneous_fostered_minors equals 1
  definition result.prorated_share equals 0.123456
  assertion result.foster_care_deduction = $29.63
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_Share_Just_Below_One_240_00:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_Share_Just_Below_One_240_00:
  # 240 × 0,99999 = 239,9976 → $240.00 al céntimo. Art. 2.5 y ADR 003 §3.d.
  definition result.maximum_simultaneous_fostered_minors equals 1
  definition result.prorated_share equals 0.99999
  assertion result.foster_care_deduction = $240.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_One_Cent_Top_0_01:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_One_Cent_Top_0_01:
  # Extremo superior del suelo `$0 → $0.01` de la deducción: 240 × 0,0001 = 0,024 → $0.02.
  # El importe está en dominio positivo y no se recorta. Art. 2.5 y ADR 003 §4.1.
  definition result.maximum_simultaneous_fostered_minors equals 1
  definition result.prorated_share equals 0.0001
  assertion result.foster_care_deduction = $0.02
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_Negative_Minors_Floored_At_Zero:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_Negative_Minors_Floored_At_Zero:
  # Clase `negative_money` sobre el contador: con −1 menor el producto sería −240,00 y la
  # deducción nunca es negativa; se acota en $0.00 (ADR 003 §4.1, regla de las deducciones en
  # cuota; §4.4: el dato fuera de dominio es del llamador, no se inventa un importe).
  definition result.maximum_simultaneous_fostered_minors equals -1
  definition result.prorated_share equals 1.0
  assertion result.foster_care_deduction = $0.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_Share_Above_One_Clamped_240_00:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_Share_Above_One_Clamped_240_00:
  # La fracción de reparto se acota en [0, 1] (ADR 003 §3.e.2): 1,5 se lee como 1,0 y la
  # deducción no puede superar la cuantía legal de un menor, 240,00 (no 360,00). Art. 2.5.
  definition result.maximum_simultaneous_fostered_minors equals 1
  definition result.prorated_share equals 1.5
  assertion result.foster_care_deduction = $240.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_Foster_Negative_Share_Clamped_Zero:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_Oracle_Cantabria_CB05_Foster_Negative_Share_Clamped_Zero:
  # Extremo inferior de la acotación: una fracción negativa se lee como 0,0 y la deducción es
  # $0.00 (ADR 003 §3.e.2 y §4.1). Art. 2.5.
  definition result.maximum_simultaneous_fostered_minors equals 2
  definition result.prorated_share equals -0.5
  assertion result.foster_care_deduction = $0.00
```

### 3.3 Art. 2.9 — fronteras de «inferior a 31.485 euros»

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_SP_Income_Zero_200_00:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaSingleParentFamilyDeduction
scope Test_Oracle_Cantabria_CB05_SP_Income_Zero_200_00:
  # Extremo inferior del umbral: base liquidable tras el mínimo personal y familiar de 0,00, muy
  # por debajo de 31.485 → 200,00. Art. 2.9, párrafo primero.
  definition result.single_parent_family_holder equals true
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.single_parent_family_deduction = $200.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_SP_Income_One_Cent_200_00:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaSingleParentFamilyDeduction
scope Test_Oracle_Cantabria_CB05_SP_Income_One_Cent_200_00:
  # Suelo `$0 → $0.01`: con 0,01 de renta el límite se cumple y la deducción sigue siendo el
  # importe íntegro de 200,00 (no se minora por la renta). Art. 2.9.
  definition result.single_parent_family_holder equals true
  definition result.taxpayer_income_minus_allowance equals $0.01
  assertion result.single_parent_family_deduction = $200.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_SP_Income_31_484_99_200_00:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaSingleParentFamilyDeduction
scope Test_Oracle_Cantabria_CB05_SP_Income_31_484_99_200_00:
  # Frontera `u − 0,01` del art. 2.9: 31.484,99 < 31.485,00 cumple → 200,00.
  definition result.single_parent_family_holder equals true
  definition result.taxpayer_income_minus_allowance equals $31,484.99
  assertion result.single_parent_family_deduction = $200.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_SP_Income_31_485_00_Zero:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaSingleParentFamilyDeduction
scope Test_Oracle_Cantabria_CB05_SP_Income_31_485_00_Zero:
  # Frontera `u` del art. 2.9: «sea inferior a 31.485 euros» es `<` estricto (ADR 003 §1.1), el
  # valor exacto queda fuera del derecho → 0,00 aunque haya familia monoparental.
  definition result.single_parent_family_holder equals true
  definition result.taxpayer_income_minus_allowance equals $31,485.00
  assertion result.single_parent_family_deduction = $0.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_SP_Income_31_485_01_Zero:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaSingleParentFamilyDeduction
scope Test_Oracle_Cantabria_CB05_SP_Income_31_485_01_Zero:
  # Frontera `u + 0,01` del art. 2.9: 31.485,01 supera el umbral → 0,00.
  definition result.single_parent_family_holder equals true
  definition result.taxpayer_income_minus_allowance equals $31,485.01
  assertion result.single_parent_family_deduction = $0.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_SP_Income_50_000_00_Zero:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaSingleParentFamilyDeduction
scope Test_Oracle_Cantabria_CB05_SP_Income_50_000_00_Zero:
  # Muy por encima del umbral: no hay reducción proporcional, la deducción es 0,00 y no 200,00
  # minorada. Art. 2.9.
  definition result.single_parent_family_holder equals true
  definition result.taxpayer_income_minus_allowance equals $50,000.00
  assertion result.single_parent_family_deduction = $0.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_SP_Not_Holder_Zero_Income_Zero:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaSingleParentFamilyDeduction
scope Test_Oracle_Cantabria_CB05_SP_Not_Holder_Zero_Income_Zero:
  # Requisito personal del art. 2.9: sin ser titular de familia monoparental no hay deducción
  # aunque la renta sea nula → 0,00.
  definition result.single_parent_family_holder equals false
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB05_SP_Not_Holder_Under_Limit_Zero:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaSingleParentFamilyDeduction
scope Test_Oracle_Cantabria_CB05_SP_Not_Holder_Under_Limit_Zero:
  # Sin titularidad el límite de renta es irrelevante: 31.484,99 es inferior a 31.485,00 pero no
  # hay derecho → 0,00. Art. 2.9.
  definition result.single_parent_family_holder equals false
  definition result.taxpayer_income_minus_allowance equals $31,484.99
  assertion result.single_parent_family_deduction = $0.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_SP_Negative_Income_200_00:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaSingleParentFamilyDeduction
scope Test_Oracle_Cantabria_CB05_SP_Negative_Income_200_00:
  # Clase `negative_money`: base liquidable general más la del ahorro menos el mínimo personal y
  # familiar negativa (−1.000,00) es una renta inferior a 31.485 euros, así que el límite del
  # art. 2.9 se cumple y la deducción es 200,00; el importe de la deducción no se acota a la renta.
  definition result.single_parent_family_holder equals true
  definition result.taxpayer_income_minus_allowance equals -$1,000.00
  assertion result.single_parent_family_deduction = $200.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB05_SP_Not_Holder_Negative_Income_Zero:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaSingleParentFamilyDeduction
scope Test_Oracle_Cantabria_CB05_SP_Not_Holder_Negative_Income_Zero:
  # La renta negativa no sustituye al requisito personal: sin titularidad, 0,00. Art. 2.9.
  definition result.single_parent_family_holder equals false
  definition result.taxpayer_income_minus_allowance equals -$5,000.00
  assertion result.single_parent_family_deduction = $0.00
```
