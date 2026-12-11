> Using CastileAndLeon_multiple_birth_and_adoption_expenses_deductions

# Tests (Oracle) — W2-CL-05 Deducciones por partos o adopciones múltiples y por gastos de adopción (Castilla y León, arts. 4.4 y 4.5)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con la
aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md` §5.2). No
se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo o la
`catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md` (BOCL-h-2013-90254, commit
`fc8b325b6bc25f43f1be19f97fd7af0dec512274`), artículo 4.4 (líneas 244-252), artículo 4.5 (líneas
254-260) y artículo 10.3.a) (línea 500). Precepto al que remiten las cuantías que entran al art. 4.4:
el propio art. 4.1 a 4.3 de la misma norma (líneas 222-242), que el llamador entrega ya calculado por
`CastileAndLeonBirthOrAdoptionDeduction` (W2-CL-04). La interfaz que se prueba es la `catala-metadata`
congelada por el Planner en `docs/wave2_backlog/castilla_y_leon.json`, con huella
`f6023176b596e93e4fb8c4a73d078d02fa615a26e60e7c81e16261909a18a569`, la del recongelado del **ADR 007
§18**: `CastileAndLeonMultipleBirthDeduction` recibe desde ese ADR `input taxpayers_sharing_deduction
content integer` e `internal sharing_share content decimal`, y `multiple_birth_amount` y
`additional_multiple_birth_amount` pasan a `decimal`.

## 0. Texto de los artículos (cita literal)

**Artículo 4.4. Partos o adopciones múltiples.**

4\. Partos o adopciones múltiples:

Los contribuyentes podrán deducirse, en el caso de partos múltiples o adopciones, simultáneos o independientes producidos en un periodo de doce meses, de dos o más hijos que generen el derecho a la aplicación del mínimo por descendiente, las siguientes cantidades:

a) Un 50% de la cantidad que corresponda por aplicación de alguno de los apartados anteriores, si los partos o adopciones son de dos hijos.

b) Un 100% de la cantidad que corresponda por aplicación de alguno de los apartados anteriores, si los partos o adopciones son de tres o más hijos.

c) 901 euros durante los dos años siguientes al nacimiento o adopción.

**Artículo 4.5. Gastos de adopción.**

5\. Gastos de adopción:

Los contribuyentes podrán deducirse, en el período impositivo en que se produzca la inscripción en el Registro Civil de una adopción de hijos que generen el derecho a la aplicación del mínimo por descendiente, las siguientes cantidades:

a) 784 euros con carácter general.

b) La deducción de la letra anterior será de 3.625 euros en el supuesto de adopción internacional, realizada según la legislación vigente y de acuerdo con los tratados y convenios suscritos por España.

**Artículo 10.3.a) — el prorrateo.**

a) Cuando exista más de un contribuyente con derecho a practicar las deducciones establecidas en los artículos 3 a 5, ambos incluidos, el importe de las mismas se prorrateará en la declaración de cada uno de ellos.

**Artículo 4.1 a 4.3 — las cuantías que entran al art. 4.4 (salida de W2-CL-04, líneas 222-242).**

Los contribuyentes podrán deducirse por cada hijo nacido o adoptado durante el periodo impositivo que genere el derecho a la aplicación del mínimo por descendiente las siguientes cantidades, con carácter general:

– 1.010 euros si se trata del primer hijo.

– 1.475 euros si se trata del segundo hijo.

– 2.351 euros si se trata del tercer hijo o sucesivos.

En el medio rural (municipios o entidades locales menores cuya población no exceda de 5.000 habitantes) las cuantías son 1.420, 2.070 y 3.300 euros según el orden del hijo, y «las cantidades que resulten de los apartados anteriores se duplicarán en caso de que el nacido o adoptado tenga reconocido un grado de discapacidad igual o superior al 33 %» (art. 4.3).

## 1. Reglas de traducción aplicadas (ADR 003, ADR 006 §9, ADR 007 §18 y convenciones del fragmento)

| Fórmula del BOE | Operador / composición | Fuente |
| :--- | :--- | :--- |
| «en el caso de partos múltiples o adopciones […] de dos o más hijos» (art. 4.4, primer párrafo) | puerta del derecho: hacen falta **dos o más** importes en la lista; con 0 o 1 no nace la deducción | literal del encabezado del apartado, que condiciona las tres letras |
| «Un 50% de la cantidad que corresponda por aplicación de alguno de los apartados anteriores, si los partos o adopciones son de dos hijos» (art. 4.4.a) | `50%` de la **suma** de los importes de la lista, en `decimal`, un solo redondeo | ADR 006 §9: la «cantidad que corresponda» es la de los dos hijos, y la lista lleva un importe por hijo |
| «Un 100%» para «tres o más hijos» (art. 4.4.b) | `100%` de la misma suma; **sustituye** al 50 % | literal: las letras a) y b) son excluyentes por el número de hijos |
| «901 euros durante los dos años siguientes al nacimiento o adopción» (art. 4.4.c) | `$901.00` si `1 <= tax_year − last_multiple_birth_or_adoption_year <= 2`; nada en el ejercicio del nacimiento | literal «los dos años siguientes»; Manual de Renta 2025 y duda D-5 del backlog, que el Planner congeló así |
| «784 euros con carácter general» (art. 4.5.a) | `$784.00` | literal |
| «La deducción de la letra anterior será de 3.625 euros en el supuesto de adopción internacional» (art. 4.5.b) | `$3,625.00`, **en lugar de** 784,00 (no 4.409,00) | literal: «la deducción de la letra anterior **será de**», sustitución |
| «en el período impositivo en que se produzca la inscripción en el Registro Civil» (art. 4.5) | `$0.00` si `adoption_registered_in_tax_period = false` | literal: el devengo del derecho es la inscripción |
| «el importe de las mismas se prorrateará en la declaración de cada uno de ellos» (art. 10.3.a) | el importe legal compuesto se multiplica por `sharing_share = 1 ÷ max(taxpayers_sharing_deduction, 1)` en `decimal` y se convierte a `money` una sola vez | literal + ADR 003 §3.d.1 y ADR 007 §18 |
| «artículos 3 a 5, ambos incluidos» (art. 10.3.a) | el prorrateo alcanza a los **dos** apartados probados aquí: art. 4.4 y art. 4.5 | literal + ADR 007 §18, que recongela `W2-CL-05` para dárselo también al art. 4.4 |
| toda deducción en cuota | se acota en `$0` | ADR 003 §4.1 |
| `taxpayers_sharing_deduction = 0` (fuera de dominio) | divisor protegido a `1` | convención del fragmento y ADR 003 §4.4; `zero_divisor` es clase declarada del ticket aunque `zero_divisor_fields` esté vacío |
| redondeo | al céntimo más próximo, mitad al alza, una sola vez | ADR 003 §3.d.1 y §3.e.1 |

### 1.1 Cómo se compone cada deducción

**Art. 4.4.** El importe se compone en dos sumandos que la ley nunca solapa, y el total se prorratea:

```
sumandos = Σ importes de `birth_or_adoption_deduction_amounts` (en decimal)
porcentaje = 0%    si la lista tiene menos de dos importes
           = 50%   si tiene exactamente dos
           = 100%  si tiene tres o más
art_4_4_a_b = porcentaje × sumandos                   (decimal, sin redondear)
art_4_4_c   = $901.00 si 1 <= tax_year − last_multiple_birth_or_adoption_year <= 2
            = $0.00  en otro caso
composición = art_4_4_a_b + art_4_4_c                 (decimal, sin redondear)
deducción   = max(composición × sharing_share, $0.00)  (una sola conversión a `money`)
```

Dos consecuencias que fijan los casos:

1. **El porcentaje se aplica a la suma, no a uno de los hijos** (ADR 006 §9). El caso de control del
   ADR (gemelos en régimen general) da 50 % × (1.010,00 + 1.475,00) = **1.242,50**; la lectura que
   tomara la cuantía de un solo hijo daría 505,00 (el primero) o 737,50 (el segundo). Los tres valores
   son distintos, así que el caso discrimina.
2. **Los dos sumandos no pueden ser positivos a la vez.** El art. 4.1 limita su deducción a «cada hijo
   nacido o adoptado **durante el periodo impositivo**»: en los dos años siguientes al nacimiento, la
   lista que el llamador entrega lleva un importe de `$0.00` por cada hijo del parto múltiple, y es esa
   lista (con dos o tres elementos) la que conserva el número de hijos que exige el art. 4.4. Por eso
   los casos de la letra c) se prueban con importes a cero y los de las letras a) y b) en el ejercicio
   del nacimiento, con `tax_year = last_multiple_birth_or_adoption_year`.

**El prorrateo del art. 10.3.a) (ADR 007 §18).** El divisor multiplica la composición **antes** de
convertir a `money`: `multiple_birth_amount` y `additional_multiple_birth_amount` son `decimal` en la
spec recongelada, así que 0,50 × 2.485,01 = 1.242,505 no se redondea a 1.242,51 antes de repartir. Con
dos contribuyentes ese caso da 1.242,505 ÷ 2 = 621,2525 → **621,25**, no 621,26: encadenar dos
redondeos daría un céntimo de más y lo prohíbe el ADR 003 §3.d.

**Art. 4.5.**

```
base = $0.00    si no hay inscripción en el período
     = $3,625.00 si la adopción es internacional
     = $784.00  en otro caso
deducción = max(base ÷ max(taxpayers_sharing_deduction, 1), $0.00)
```

El reparto es una sola división sobre el importe legal: no hay cadena que redondear dos veces, y por
eso la única frontera de redondeo vive en el cociente (784 ÷ 6 = 130,666… → 130,67).

## 2. Cuentas a mano — Art. 4.4.a) y b): el porcentaje sobre la suma

Todos los casos de esta tabla y de la §3 llevan `taxpayers_sharing_deduction = 1`, de modo que el
prorrateo del art. 10.3.a) no altera el importe: dividir entre uno es el supuesto de un solo
contribuyente con derecho. Los casos con más de un contribuyente están en la §2.1.

| # | Parto / adopción | Importes del art. 4.1 a 4.3 (uno por hijo) | Suma exacta | % | Cálculo | Esperado |
| :--- | :--- | :--- | ---: | ---: | :--- | ---: |
| 1 | dos hijos, régimen general | 1.010,00 + 1.475,00 | 2.485,00 | 50 % | 0,50 × 2.485,00 | $1,242.50 |
| 2 | dos hijos, medio rural | 1.420,00 + 2.070,00 | 3.490,00 | 50 % | 0,50 × 3.490,00 | $1,745.00 |
| 3 | dos hijos, el segundo con discapacidad ≥ 33 % (art. 4.3 duplica 1.475,00) | 1.010,00 + 2.950,00 | 3.960,00 | 50 % | 0,50 × 3.960,00 | $1,980.00 |
| 4 | dos hijos, los dos con discapacidad | 2.020,00 + 2.950,00 | 4.970,00 | 50 % | 0,50 × 4.970,00 | $2,485.00 |
| 5 | tres hijos, régimen general | 1.010,00 + 1.475,00 + 2.351,00 | 4.836,00 | 100 % | 1,00 × 4.836,00 | $4,836.00 |
| 6 | tres hijos, medio rural (caso de control del ADR 006 §9) | 1.420,00 + 2.070,00 + 3.300,00 | 6.790,00 | 100 % | 1,00 × 6.790,00 | $6,790.00 |
| 7 | cuatro hijos, régimen general | 1.010,00 + 1.475,00 + 2.351,00 + 2.351,00 | 7.187,00 | 100 % | 1,00 × 7.187,00 | $7,187.00 |
| 8 | cinco hijos, medio rural | 1.420,00 + 2.070,00 + 3.300,00 × 3 | 13.390,00 | 100 % | 1,00 × 13.390,00 | $13,390.00 |
| 9 | un solo hijo (no es parto múltiple) | 1.010,00 | 1.010,00 | 0 % | el encabezado del art. 4.4 exige «dos o más hijos» | $0.00 |
| 10 | lista vacía | — | 0,00 | 0 % | sin hijos no hay parto múltiple | $0.00 |
| 11 | dos hijos con importe cero | 0,00 + 0,00 | 0,00 | 50 % | 0,50 × 0,00 | $0.00 |
| 12 | dos hijos con fracción de céntimo | 1.010,01 + 1.475,00 | 2.485,01 | 50 % | 0,50 × 2.485,01 = 1.242,505 → mitad al alza | $1,242.51 |
| 13 | dos hijos con importes negativos (fuera de dominio) | −1.010,00 + (−1.475,00) | −2.485,00 | 50 % | −1.242,50 → suelo en $0 | $0.00 |
| 14 | dos hijos, un céntimo por debajo del caso de control | 1.010,00 + 1.474,98 | 2.484,98 | 50 % | 0,50 × 2.484,98 = 1.242,49 exacto | $1,242.49 |

Las filas 1 y 5 son las que discriminan la lectura del ADR 006 §9 frente a la de un solo hijo: en la
fila 5, aplicada a un solo hijo, el 100 % daría 1.010,00, 1.475,00 o 2.351,00 según cuál se eligiera, y
la ley no dice cuál. Las filas 3 y 4 fijan que el art. 4.3 se incorpora ya duplicado en el importe que
llega (el art. 4.4 se aplica sobre «la cantidad que corresponda por aplicación de alguno de los
apartados anteriores»).

La fila 13 se incluye porque el ticket declara la clase `empty_and_singleton_list` y las convenciones
exigen también una evidencia de importe negativo literal: con la lista entera en negativo las dos
lecturas posibles del suelo (`$0` por sumando o `$0` en el resultado) coinciden en `$0.00`, así que el
caso no depende de ninguna elección no escrita. Una lista con un importe negativo y otro positivo no se
prueba: no hay ninguna lectura legal que la resuelva, porque el art. 4.1 nunca concede un importe
negativo y el tramo es inalcanzable para el llamador.

Las filas 14, 1 y 12 son los tres puntos de la frontera de céntimo del importe de control: `$1,242.49`
(`u − 0,01`), `$1,242.50` (`u`) y `$1,242.51` (`u + 0,01`).

### 2.1 El prorrateo del art. 10.3.a) sobre el art. 4.4 (ADR 007 §18)

El texto prorratea «las deducciones establecidas en los artículos 3 a 5, ambos incluidos», y el art. 4.4
está dentro del art. 4. Los cuatro primeros casos de la tabla son los casos de control del ADR 007 §18;
el resto fija el reparto en los dos bordes de redondeo y en el umbral de los 901 euros.

| # | Importes de la lista | Año del parto | `tax_year` | Composición exacta (decimal) | k | Cálculo del reparto | Esperado |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- | ---: |
| 15 | 1.010,00 + 1.475,00 | 2026 | 2026 | 1.242,50 | 1 | 1.242,50 × 1 | $1,242.50 |
| 16 | 1.010,00 + 1.475,00 | 2026 | 2026 | 1.242,50 | 2 | 1.242,50 ÷ 2 = 621,25 | $621.25 |
| 17 | lista vacía (parto múltiple de 2026) | 2026 | 2027 | 0,00 + 901,00 = 901,00 | 2 | 901,00 ÷ 2 = 450,50 | $450.50 |
| 18 | lista vacía (parto múltiple de 2026) | 2026 | 2027 | 901,00 | 3 | 901,00 ÷ 3 = 300,333… → mitad al alza | $300.33 |
| 19 | 1.010,00 + 1.475,00 | 2026 | 2026 | 1.242,50 | 0 | divisor blindado a 1: 1.242,50 ÷ 1 | $1,242.50 |
| 20 | 1.010,00 + 1.474,96 | 2026 | 2026 | 0,50 × 2.484,96 = 1.242,48 | 2 | 1.242,48 ÷ 2 = 621,24 | $621.24 |
| 21 | 1.010,00 + 1.475,04 | 2026 | 2026 | 0,50 × 2.485,04 = 1.242,52 | 2 | 1.242,52 ÷ 2 = 621,26 | $621.26 |
| 22 | 1.010,00 + 1.475,02 | 2026 | 2026 | 0,50 × 2.485,02 = 1.242,51 | 2 | 1.242,51 ÷ 2 = 621,255 → mitad al alza | $621.26 |
| 23 | 1.010,01 + 1.475,00 | 2026 | 2026 | 0,50 × 2.485,01 = 1.242,505 | 2 | 1.242,505 ÷ 2 = 621,2525 → mitad al alza | $621.25 |
| 24 | 1.010,00 + 1.475,00 | 2026 | 2026 | 1.242,50 | 3 | 1.242,50 ÷ 3 = 414,166… → mitad al alza | $414.17 |
| 25 | lista vacía (parto múltiple de 2026) | 2026 | 2027 | 901,00 | 4 | 901,00 ÷ 4 = 225,25 | $225.25 |

La fila 23 es la que separa el redondeo único del encadenado: si el módulo redondeara la composición a
`money` antes de repartir, 1.242,505 → 1.242,51 y 1.242,51 ÷ 2 = 621,255 → **621,26**, un céntimo por
encima del valor que mandan el ADR 003 §3.d.1 (una sola conversión, en el último paso) y el ADR 007 §18.
Las filas 20, 16 y 21 son la frontera de céntimo del importe prorrateado: `$621.24` (`u − 0,01`),
`$621.25` (`u`) y `$621.26` (`u + 0,01`). Las filas 22 y 24 discriminan redondeo frente a truncamiento
(621,255 truncado daría 621,25 y 414,166… truncado, 414,16).

La fila 19 es la clase `zero_divisor` aplicada al art. 4.4: `taxpayers_sharing_deduction = 0` está fuera
de la precondición «entero ≥ 1» (no hay ningún contribuyente con derecho que reparta) y el divisor se
blinda a 1, así que el importe es el íntegro. La ley no contempla el reparto entre cero contribuyentes.

## 3. Cuentas a mano — Art. 4.4.c): los 901 euros de los dos años siguientes

`n = tax_year − last_multiple_birth_or_adoption_year`. El precepto concede 901 euros «durante los dos
años siguientes al nacimiento o adopción», así que el ejercicio del nacimiento (`n = 0`) queda fuera y
el tercer año también. Todos estos casos llevan `taxpayers_sharing_deduction = 1`; los que reparten los
901 euros entre dos, tres y cuatro contribuyentes están en la §2.1 (filas 17, 18 y 25).

| # | `tax_year` | `last_…_year` | n | ¿Dentro de «los dos años siguientes»? | Importes de la lista | Cálculo | Esperado |
| :--- | ---: | ---: | ---: | :--- | :--- | :--- | ---: |
| 26 | 2027 | 2026 | 1 | sí (primer año siguiente) | 0,00 + 0,00 | 50 % × 0,00 + 901,00 | $901.00 |
| 27 | 2028 | 2026 | 2 | sí (u del plazo: segundo año siguiente) | 0,00 + 0,00 | 50 % × 0,00 + 901,00 | $901.00 |
| 28 | 2029 | 2026 | 3 | no (u + 1: tercer año) | 0,00 + 0,00 | 50 % × 0,00 + 0,00 | $0.00 |
| 29 | 2026 | 2026 | 0 | no (año del nacimiento) | 1.010,00 + 1.475,00 | 50 % × 2.485,00 + 0,00 | $1,242.50 |
| 30 | 2027 | 2026 | 1 | sí, parto de tres | 0,00 + 0,00 + 0,00 | 100 % × 0,00 + 901,00 (una sola vez, no por hijo) | $901.00 |
| 31 | 2026 | 2027 | −1 | no (año posterior al de la declaración) | 0,00 + 0,00 | 50 % × 0,00 + 0,00 | $0.00 |

La fila 29 es el caso de control del ADR 006 §9 y a la vez la frontera `n = 0`: el Manual de Renta 2025
acota la deducción adicional al parto de los dos años anteriores, y el texto lo dice con «los dos años
**siguientes** al nacimiento o adopción». La fila 27 fija el umbral exacto de los dos años (cumple) y la
28 el año siguiente (no cumple). La fila 30 fija que los 901 euros son **un solo importe por parto
múltiple**: 901,00 y no 2.703,00. La fila 30, con la lista de tres ceros, y las filas 17, 18 y 25, con
la lista vacía, fijan además que la letra c) no depende del tamaño de la lista: el 901 se devenga por el
plazo, aunque ningún hijo del parto haya nacido en el período (duda D-2, resuelta por la spec).

## 4. Cuentas a mano — Art. 4.5: 784 / 3.625 y el prorrateo del art. 10.3.a)

| # | Inscrita en el período | Internacional | Base | k | Cálculo exacto | Esperado |
| :--- | :--- | :--- | ---: | ---: | :--- | ---: |
| 32 | no | no | — | 1 | sin inscripción no nace el derecho | $0.00 |
| 33 | no | sí | — | 1 | sin inscripción no nace el derecho, ni siquiera internacional | $0.00 |
| 34 | sí | no | 784,00 | 1 | 784,00 ÷ 1 | $784.00 |
| 35 | sí | sí | 3.625,00 | 1 | 3.625,00 (sustituye a 784,00, no 4.409,00) | $3,625.00 |
| 36 | sí | no | 784,00 | 2 | 784,00 ÷ 2 = 392,00 | $392.00 |
| 37 | sí | no | 784,00 | 3 | 784,00 ÷ 3 = 261,333… | $261.33 |
| 38 | sí | no | 784,00 | 4 | 784,00 ÷ 4 = 196,00 | $196.00 |
| 39 | sí | no | 784,00 | 6 | 784,00 ÷ 6 = 130,666… | $130.67 |
| 40 | sí | no | 784,00 | 7 | 784,00 ÷ 7 = 112,00 | $112.00 |
| 41 | sí | no | 784,00 | 0 | divisor blindado a 1: 784,00 ÷ 1 | $784.00 |
| 42 | sí | sí | 3.625,00 | 2 | 3.625,00 ÷ 2 = 1.812,50 | $1,812.50 |
| 43 | sí | sí | 3.625,00 | 3 | 3.625,00 ÷ 3 = 1.208,333… | $1,208.33 |
| 44 | sí | sí | 3.625,00 | 4 | 3.625,00 ÷ 4 = 906,25 | $906.25 |
| 45 | sí | sí | 3.625,00 | 6 | 3.625,00 ÷ 6 = 604,166… | $604.17 |
| 46 | sí | sí | 3.625,00 | 7 | 3.625,00 ÷ 7 = 517,857… | $517.86 |
| 47 | sí | sí | 3.625,00 | 0 | divisor blindado a 1: 3.625,00 ÷ 1 | $3,625.00 |

Las filas 39 y 45 discriminan redondeo frente a truncamiento del cociente: 130,666… y 604,166…
truncados darían 130,66 y 604,16, y la AEAT redondea al céntimo más próximo con la mitad al alza (ADR
003 §3.d.1 y §3.e.1). La fila 35 fija que la letra b) **sustituye** a la letra a): si el módulo sumara
las dos, daría 4.409,00. Las filas 41 y 47 son la clase `zero_divisor` de este scope: con `k = 0` el
divisor se blinda a 1 y el importe es el íntegro, que es la convención del fragmento (el valor 0 está
fuera de dominio y la ley no lo contempla).

## 5. Prelación que el texto impone (y por qué no hay `label`/`exception` que probar)

Este módulo no tiene ningún `Conflict` que encadenar: no hay dos reglas que puedan devolver importes
distintos para el mismo supuesto. La prelación que sí fija el texto es esta:

1. **Art. 4.4, primer párrafo, prevalece sobre las tres letras.** «de dos o más hijos» es la puerta:
   con un solo importe (fila 9) o con la lista vacía (fila 10) no hay deducción de las letras a) y b)
   aunque la lista tenga contenido. Los dos casos de la §2 se prueban con `n = 0` en la lista y en el
   año, de modo que ninguna lectura alternativa de la letra c) puede cambiar el resultado; los de la
   §2.1 con lista vacía (filas 17, 18 y 25) son justo el caso contrario y aíslan la letra c).
2. **Art. 4.4.a) y b) son excluyentes entre sí** por el número de hijos: 50 % con dos exactos y 100 %
   con tres o más. La frontera se prueba en los dos lados (filas 1 y 5): no hay acumulación ni
   porcentajes intermedios.
3. **Art. 4.4.c) se suma a las letras a) y b), pero nunca en el mismo ejercicio** (art. 4.1 limita su
   deducción a los hijos nacidos en el período). Las filas 26 a 31 fijan el plazo por los dos extremos.
4. **Art. 4.5.b) prevalece sobre el art. 4.5.a)** como cuantía: la adopción internacional son 3.625,00
   y no 784,00 + 3.625,00 (fila 35 frente a la 34).
5. **La inscripción del art. 4.5 prevalece sobre la naturaleza internacional**: sin inscripción en el
   período no hay derecho aunque la adopción sea internacional (fila 33).
6. **Art. 10.3.a) prevalece sobre la cuantía íntegra de los dos apartados** cuando hay más de un
   contribuyente con derecho: 1.242,50 ÷ 2 = 621,25 (fila 16) y 784,00 ÷ 2 = 392,00 (fila 36). Desde el
   ADR 007 §18 el reparto alcanza también al art. 4.4, y por eso el divisor entra en los dos scopes.
7. **Art. 4.6 declara compatibles entre sí todas las deducciones del art. 4**, así que los dos *scopes*
   de este ticket publican su importe íntegro y se suman sin conflicto. Por eso el fichero no prueba
   ninguna incompatibilidad: la del art. 10.3.c) con el Bono Nacimiento la resuelve el llamador
   (ADR 004 §2) y no puede modelarse con una condición negativa (`AGENTS.md` §1.2).
8. **El ámbito temporal del art. 4.4 — «simultáneos o independientes producidos en un periodo de doce
   meses» — no se calcula en este *scope*.** La `catala-metadata` no recibe fechas: el período de doce
   meses se acredita en la composición de la lista que entrega el llamador (solo los hijos del parto o
   de la adopción múltiple). Por eso este fichero no tiene casos `boundary_dates`: no hay ninguna fecha
   en la interfaz y un 29 de febrero o un fin de mes no pueden cambiar ninguna salida.

## 6. Fronteras y clases de entrada cubiertas

| Frontera del ticket | Valor exacto | `u − 1` / `u − 0,01` | `u` | `u + 1` / `u + 0,01` | Casos |
| :--- | :--- | :--- | :--- | :--- | :--- |
| dos hijos (art. 4.4.a) | 2 hijos | 1 hijo → 50 % no aplica ($0.00) | 2 hijos → 50 % | 3 hijos → 100 % | 9, 1, 5 |
| tres hijos (art. 4.4.b) | 3 hijos | 2 hijos → 50 % ($1,242.50) | 3 hijos → 100 % ($4,836.00) | 4 hijos → 100 % ($7,187.00) | 1, 5, 7 |
| doce meses (art. 4.4) | 12 meses | no calculable en el *scope*: hecho del llamador (§5.8) | — | — | — |
| dos años (art. 4.4.c) | `n = 2` | `n = 1` → $901.00 | `n = 2` → $901.00 | `n = 3` → $0.00 | 26, 27, 28 |
| 50 % (art. 4.4.a) | 0,50 | — | 0,50 × 2.485,00 = $1,242.50 | — | 1 |
| 100 % (art. 4.4.b) | 1,00 | — | 1,00 × 4.836,00 = $4,836.00 | — | 5 |
| importe de control del art. 4.4 con dos hijos | $1,242.50 | $1,242.49 (0,50 × 2.484,98) | $1,242.50 (0,50 × 2.485,00) | $1,242.51 (0,50 × 2.485,02 y 0,50 × 2.485,01) | 14, 1, 12 |
| importe prorrateado entre dos contribuyentes | $621.25 | $621.24 (1.242,48 ÷ 2) | $621.25 (1.242,50 ÷ 2) | $621.26 (1.242,52 ÷ 2 y 1.242,51 ÷ 2) | 20, 16, 21 |
| contribuyentes con derecho (art. 10.3.a sobre el 4.4) | `k = 1` | `k = 0` → divisor blindado a 1 → $1,242.50 | `k = 1` → $1,242.50 | `k = 2` → $621.25 y `k = 3` → $414.17 | 19, 15, 16, 24 |
| 784 euros (art. 4.5.a) | $784.00 | importe legal fijo: se prueba en `k = 1, 2, 3, 4, 6, 7` y `0` (filas 34, 36-41) | — | — | 34-41 |
| 3.625 euros (art. 4.5.b) | $3,625.00 | importe legal fijo: se prueba en `k = 1, 2, 3, 4, 6, 7` y `0` (filas 35, 42-47) | — | — | 35-47 |
| 901 euros (art. 4.4.c) | $901.00 | importe legal fijo: se prueba en el año siguiente y en el segundo (filas 26 y 27) y repartido entre 2, 3 y 4 | — | — | 26, 27, 30, 17, 18, 25 |

Los tres importes legales fijos son cantidades que la ley concede cerradas, no umbrales de una variable:
su importe solo se mueve por el número de contribuyentes que reparten (art. 10.3.a), y por eso
`$900.99`, `$901.01`, `$783.99`, `$784.01`, `$3,624.99` y `$3,625.01` no existen en la interfaz: ningún
campo de los dos *scopes* acepta un `money`, solo los importes que el llamador ya calculó. El `$0.00` se
prueba en el `$0.00` de la lista (fila 11) y, como valor de deducción, en las filas 9, 10, 13, 28, 31,
32 y 33.

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `empty_and_singleton_list` (declarada por el ticket) | lista vacía `[]` en las filas 10, 17, 18 y 25 y lista de un solo elemento `[ $1,010.00 ]` en la fila 9, las dos con resultado `$0.00` en la §2 |
| `zero_divisor` (declarada por el ticket) | `taxpayers_sharing_deduction = 0` en los dos scopes: el art. 4.4 devuelve `$1,242.50` (fila 19) y el art. 4.5 devuelve `$784.00` (fila 41) y `$3,625.00` (fila 47), siempre con el divisor blindado a 1 |
| `negative_money` (no declarada) | `-$1,010.00` y `-$1,475.00` en la lista del art. 4.4 (fila 13): la suma es −2.485,00, el 50 % es −1.242,50 y el suelo en `$0` da `$0.00` |
| `boundary_dates` (no declarada) | no aplica: ningún campo de los dos *scopes* es una fecha o un `duration` (el período de doce meses llega resuelto en la lista y el año, como entero) |

## 7. Casos

### 7.1 Art. 4.4.a) y b) — el porcentaje sobre la suma de los importes de todos los hijos

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Two_Children_General_1242_50:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Two_Children_General_1242_50:
  # Casos de control del ADR 006 §9 y del ADR 007 §18. Dos hijos, régimen general: el art. 4.1 da
  # 1.010,00 por el primero y 1.475,00 por el segundo; el art. 4.4.a) aplica el 50 % a la suma de
  # los dos: 0,50 × (1.010,00 + 1.475,00) = 0,50 × 2.485,00 = 1.242,50. Leído sobre un solo hijo
  # daría 505,00 o 737,50. Parto del propio ejercicio: sin 901 euros (art. 4.4.c). Un solo
  # contribuyente con derecho: el prorrateo del art. 10.3.a) divide entre 1.
  definition result.birth_or_adoption_deduction_amounts equals [ $1,010.00; $1,475.00 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $1,242.50
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Two_Children_Rural_1745_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Two_Children_Rural_1745_00:
  # Dos hijos en el medio rural (art. 4.2): 1.420,00 + 2.070,00 = 3.490,00; art. 4.4.a):
  # 0,50 × 3.490,00 = 1.745,00.
  definition result.birth_or_adoption_deduction_amounts equals [ $1,420.00; $2,070.00 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $1,745.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Two_Children_One_Disabled_1980_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Two_Children_One_Disabled_1980_00:
  # Art. 4.3: el segundo hijo con discapacidad >= 33 % duplica su cuantía (1.475,00 → 2.950,00).
  # Suma 1.010,00 + 2.950,00 = 3.960,00; art. 4.4.a): 0,50 × 3.960,00 = 1.980,00.
  definition result.birth_or_adoption_deduction_amounts equals [ $1,010.00; $2,950.00 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $1,980.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Two_Children_Both_Disabled_2485_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Two_Children_Both_Disabled_2485_00:
  # Los dos hijos con discapacidad: 2.020,00 + 2.950,00 = 4.970,00; 0,50 × 4.970,00 = 2.485,00.
  # Cifra idéntica a la suma de las cuantías del art. 4.1 sin duplicar: el caso comprueba que el
  # art. 4.4 se aplica sobre lo que entrega el llamador y no sobre una cuantía reconstruida aquí.
  definition result.birth_or_adoption_deduction_amounts equals [ $2,020.00; $2,950.00 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $2,485.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Three_Children_General_4836_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Three_Children_General_4836_00:
  # Frontera u del art. 4.4.b) (tres hijos). Art. 4.1: 1.010,00 + 1.475,00 + 2.351,00 = 4.836,00;
  # el 100 % lo deja en 4.836,00. Aplicado a un solo hijo daría 1.010,00, 1.475,00 o 2.351,00.
  definition result.birth_or_adoption_deduction_amounts equals [ $1,010.00; $1,475.00; $2,351.00 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $4,836.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Three_Children_Rural_6790_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Three_Children_Rural_6790_00:
  # Segundo caso de control del ADR 006 §9. Medio rural: 1.420,00 + 2.070,00 + 3.300,00 = 6.790,00;
  # art. 4.4.b): 1,00 × 6.790,00 = 6.790,00.
  definition result.birth_or_adoption_deduction_amounts equals [ $1,420.00; $2,070.00; $3,300.00 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $6,790.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Four_Children_General_7187_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Four_Children_General_7187_00:
  # Frontera u + 1 de los tres hijos: a partir del tercero el art. 4.1 repite 2.351,00.
  # 1.010,00 + 1.475,00 + 2.351,00 + 2.351,00 = 7.187,00; el 100 % lo deja igual.
  definition result.birth_or_adoption_deduction_amounts equals [ $1,010.00; $1,475.00; $2,351.00; $2,351.00 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $7,187.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Five_Children_Rural_13390_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Five_Children_Rural_13390_00:
  # Cinco hijos en el medio rural: 1.420,00 + 2.070,00 + 3.300,00 × 3 = 13.390,00; 100 % →
  # 13.390,00. Con cinco hijos el porcentaje sigue siendo el 100 %: el art. 4.4.b) no gradúa.
  definition result.birth_or_adoption_deduction_amounts equals [ $1,420.00; $2,070.00; $3,300.00; $3,300.00; $3,300.00 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $13,390.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Single_Child_Not_Multiple_0_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Single_Child_Not_Multiple_0_00:
  # Frontera u - 1 de «dos hijos» (lista de un solo elemento: la clase empty_and_singleton_list).
  # El encabezado del art. 4.4 exige «dos o más hijos», así que un solo hijo no da derecho a nada:
  # ni el 50 % ni el 100 %. Sin 901 euros porque el año del nacimiento es el de la declaración.
  definition result.birth_or_adoption_deduction_amounts equals [ $1,010.00 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Empty_List_0_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Empty_List_0_00:
  # Lista vacía: ni parto múltiple ni hijo alguno. El art. 4.4 no concede nada y el art. 4.4.c)
  # tampoco, porque el año del parto es el de la declaración.
  definition result.birth_or_adoption_deduction_amounts equals []
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Two_Children_Zero_Amounts_0_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Two_Children_Zero_Amounts_0_00:
  # Dos hijos con importe nulo: el 50 % de 0,00 es 0,00. Fija el suelo $0 de la lista y que el
  # 50 % del art. 4.4.a) no puede inventar un importe mínimo.
  definition result.birth_or_adoption_deduction_amounts equals [ $0.00; $0.00 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Two_Children_Half_Cent_1242_51:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Two_Children_Half_Cent_1242_51:
  # Frontera u + 0,01 del importe de control y, a la vez, redondeo único mitad al alza (ADR 003
  # §3.d.1 y §3.e.1): 0,50 × (1.010,01 + 1.475,00) = 0,50 × 2.485,01 = 1.242,505 exacto → 1.242,51.
  # Truncar daría 1.242,50 (no coincide).
  definition result.birth_or_adoption_deduction_amounts equals [ $1,010.01; $1,475.00 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $1,242.51
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Two_Children_Minus_One_Cent_1242_49:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Two_Children_Minus_One_Cent_1242_49:
  # Frontera u - 0,01 del importe de control: 0,50 × (1.010,00 + 1.474,98) = 0,50 × 2.484,98 =
  # 1.242,49 exacto, un céntimo por debajo de los 1.242,50 de los gemelos en régimen general. Con
  # las filas 1 y 12 cierra los tres puntos de la frontera del importe.
  definition result.birth_or_adoption_deduction_amounts equals [ $1,010.00; $1,474.98 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $1,242.49
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Negative_Amounts_Floor_0_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Negative_Amounts_Floor_0_00:
  # Evidencia de importe negativo literal (clase negative_money, no declarada por el ticket).
  # 0,50 × (−1.010,00 − 1.475,00) = 0,50 × (−2.485,00) = −1.242,50 → suelo en $0 (ADR 003 §4.1).
  # El llamador nunca entrega importes negativos (el art. 4.1 no los concede); el caso fija que la
  # deducción no puede publicarse en negativo.
  definition result.birth_or_adoption_deduction_amounts equals [ -$1,010.00; -$1,475.00 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```

### 7.2 El prorrateo del art. 10.3.a) sobre el art. 4.4 (ADR 007 §18)

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Two_Taxpayers_621_25:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Two_Taxpayers_621_25:
  # Segundo caso de control del ADR 007 §18. Parto doble del propio ejercicio (1.010,00 + 1.475,00,
  # sin 901 euros) con dos contribuyentes con derecho: el art. 10.3.a) prorratea el importe del
  # art. 4.4 —está entre los artículos 3 a 5— en la declaración de cada uno:
  # 0,50 × 2.485,00 = 1.242,50 y 1.242,50 ÷ 2 = 621,25. Sin el recongelado, cada declaración
  # publicaría los 1.242,50 enteros.
  definition result.birth_or_adoption_deduction_amounts equals [ $1,010.00; $1,475.00 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.multiple_birth_deduction = $621.25
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_List_Empty_Two_Taxpayers_450_50:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_List_Empty_Two_Taxpayers_450_50:
  # Tercer caso de control del ADR 007 §18. Parto múltiple de 2026 declarado en 2027: el art. 4.1
  # no concede nada por el hijo nacido en un período anterior, así que la lista llega vacía y las
  # letras a) y b) aportan 0,00. El art. 4.4.c) sí: 901,00, y el art. 10.3.a) lo reparte entre dos
  # contribuyentes: 901,00 ÷ 2 = 450,50. Los 901 euros son un importe por parto múltiple, no por
  # hijo, y se prorratean igual que las letras a) y b).
  definition result.birth_or_adoption_deduction_amounts equals []
  definition result.tax_year equals 2027
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.multiple_birth_deduction = $450.50
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_List_Empty_Three_Taxpayers_300_33:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_List_Empty_Three_Taxpayers_300_33:
  # Cuarto caso de control del ADR 007 §18. Mismo supuesto que el anterior con tres contribuyentes
  # con derecho: 901,00 ÷ 3 = 300,3333… → 300,33 al céntimo más próximo, mitad al alza (ADR 003
  # §3.d.1). El caso fija que los 901 euros de la letra c) también se prorratean.
  definition result.birth_or_adoption_deduction_amounts equals []
  definition result.tax_year equals 2027
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.multiple_birth_deduction = $300.33
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Zero_Divisor_1242_50:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Zero_Divisor_1242_50:
  # Clase zero_divisor sobre el art. 4.4: `taxpayers_sharing_deduction = 0` está fuera de la
  # precondición «entero >= 1» del art. 10.3.a) —no hay ningún contribuyente con derecho que
  # reparta— y el divisor se blinda a 1, así que el importe es el íntegro: 1.242,50 ÷ 1 = 1.242,50.
  # La ley no contempla el reparto entre cero contribuyentes.
  definition result.birth_or_adoption_deduction_amounts equals [ $1,010.00; $1,475.00 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.multiple_birth_deduction = $1,242.50
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Two_Taxpayers_Minus_One_Cent_621_24:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Two_Taxpayers_Minus_One_Cent_621_24:
  # Frontera u - 0,01 del importe prorrateado: composición 0,50 × (1.010,00 + 1.474,96) =
  # 0,50 × 2.484,96 = 1.242,48; reparto entre dos contribuyentes: 1.242,48 ÷ 2 = 621,24 exacto.
  definition result.birth_or_adoption_deduction_amounts equals [ $1,010.00; $1,474.96 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.multiple_birth_deduction = $621.24
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Two_Taxpayers_Plus_One_Cent_621_26:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Two_Taxpayers_Plus_One_Cent_621_26:
  # Frontera u + 0,01 del importe prorrateado: composición 0,50 × (1.010,00 + 1.475,04) =
  # 0,50 × 2.485,04 = 1.242,52; reparto entre dos contribuyentes: 1.242,52 ÷ 2 = 621,26 exacto.
  definition result.birth_or_adoption_deduction_amounts equals [ $1,010.00; $1,475.04 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.multiple_birth_deduction = $621.26
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Two_Taxpayers_Half_Cent_621_26:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Two_Taxpayers_Half_Cent_621_26:
  # Redondeo mitad al alza del cociente: composición 0,50 × (1.010,00 + 1.475,02) = 0,50 ×
  # 2.485,02 = 1.242,51; reparto 1.242,51 ÷ 2 = 621,255 exacto → 621,26. Truncar daría 621,25
  # (ADR 003 §3.d.1 y §3.e.1).
  definition result.birth_or_adoption_deduction_amounts equals [ $1,010.00; $1,475.02 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.multiple_birth_deduction = $621.26
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Two_Taxpayers_Single_Rounding_621_25:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Two_Taxpayers_Single_Rounding_621_25:
  # Fija el redondeo ÚNICO que ordena el ADR 007 §18 con el ADR 003 §3.d. La composición exacta es
  # 0,50 × (1.010,01 + 1.475,00) = 0,50 × 2.485,01 = 1.242,505 y el reparto entre dos:
  # 1.242,505 ÷ 2 = 621,2525 → 621,25. Si el módulo redondeara la composición a money antes de
  # repartir (1.242,505 → 1.242,51), saldría 1.242,51 ÷ 2 = 621,255 → 621,26: un céntimo de más.
  definition result.birth_or_adoption_deduction_amounts equals [ $1,010.01; $1,475.00 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.multiple_birth_deduction = $621.25
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Three_Taxpayers_414_17:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Three_Taxpayers_414_17:
  # Tres contribuyentes con derecho al importe del parto doble: 0,50 × 2.485,00 = 1.242,50;
  # 1.242,50 ÷ 3 = 414,1666… → 414,17 (truncar daría 414,16). Los hijos de la lista y los
  # contribuyentes que reparten son magnitudes distintas: aquí el parto es de dos hijos.
  definition result.birth_or_adoption_deduction_amounts equals [ $1,010.00; $1,475.00 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.multiple_birth_deduction = $414.17
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_List_Empty_Four_Taxpayers_225_25:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_List_Empty_Four_Taxpayers_225_25:
  # El art. 4.4.c) con cuatro contribuyentes con derecho: 901,00 ÷ 4 = 225,25 exacto. La lista va
  # vacía porque el parto es de 2026 y la declaración de 2027, y aun así el 901 euros se devenga:
  # es un importe por parto múltiple, no un importe por hijo de la lista.
  definition result.birth_or_adoption_deduction_amounts equals []
  definition result.tax_year equals 2027
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.multiple_birth_deduction = $225.25
```

### 7.3 Art. 4.4.c) — 901 euros durante los dos años siguientes

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Second_Year_901_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Second_Year_901_00:
  # Frontera u - 1 del plazo de dos años: parto de gemelos de 2026 y declaración de 2027.
  # El art. 4.1 no concede nada por el hijo nacido en un período anterior, así que la lista lleva
  # 0,00 por cada hijo del parto y el 50 % no aporta: 0,50 × 0,00 = 0,00. El art. 4.4.c) sí:
  # 0,00 + 901,00 = 901,00.
  definition result.birth_or_adoption_deduction_amounts equals [ $0.00; $0.00 ]
  definition result.tax_year equals 2027
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $901.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Third_Year_901_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Third_Year_901_00:
  # Frontera u del plazo: segundo año siguiente al parto de 2026, declaración de 2028.
  # 0,50 × 0,00 + 901,00 = 901,00. «Durante los dos años siguientes» incluye el segundo.
  definition result.birth_or_adoption_deduction_amounts equals [ $0.00; $0.00 ]
  definition result.tax_year equals 2028
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $901.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Fourth_Year_0_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Fourth_Year_0_00:
  # Frontera u + 1 del plazo: tercer año siguiente al parto de 2026, declaración de 2029.
  # El art. 4.4.c) se agota: 0,50 × 0,00 + 0,00 = 0,00.
  definition result.birth_or_adoption_deduction_amounts equals [ $0.00; $0.00 ]
  definition result.tax_year equals 2029
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Birth_Year_No_901_1242_50:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Birth_Year_No_901_1242_50:
  # Frontera n = 0 del art. 4.4.c): el año del parto (2026 = 2026) queda fuera de «los dos años
  # siguientes al nacimiento o adopción». La deducción es solo la de la letra a):
  # 0,50 × (1.010,00 + 1.475,00) = 1.242,50, sin los 901,00.
  definition result.birth_or_adoption_deduction_amounts equals [ $1,010.00; $1,475.00 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $1,242.50
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Three_Children_Second_Year_901_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Three_Children_Second_Year_901_00:
  # Los 901 euros son un solo importe por parto múltiple, no por hijo: tres hijos nacidos en 2026,
  # declaración de 2027 → 1,00 × (0,00 + 0,00 + 0,00) + 901,00 = 901,00 (no 2.703,00).
  definition result.birth_or_adoption_deduction_amounts equals [ $0.00; $0.00; $0.00 ]
  definition result.tax_year equals 2027
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $901.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Future_Birth_Year_0_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Future_Birth_Year_0_00:
  # Coherencia del intervalo de los dos años: con el parto fechado en un ejercicio posterior al de
  # la declaración (2027 sobre 2026) no se ha cumplido todavía ningún año siguiente; el plazo no
  # puede empezar antes del nacimiento. 0,50 × 0,00 + 0,00 = 0,00.
  definition result.birth_or_adoption_deduction_amounts equals [ $0.00; $0.00 ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2027
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```

### 7.4 Art. 4.5 — 784 euros, 3.625 euros internacionales y el prorrateo del art. 10.3.a)

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_Not_Registered_0_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_Not_Registered_0_00:
  # El derecho nace «en el período impositivo en que se produzca la inscripción en el Registro
  # Civil»: sin inscripción en el período no hay deducción, ni siquiera la general de 784,00.
  definition result.adoption_registered_in_tax_period equals false
  definition result.international_adoption equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.adoption_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_Not_Registered_International_0_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_Not_Registered_International_0_00:
  # La inscripción prevalece sobre la naturaleza internacional: sin inscripción en el período,
  # los 3.625,00 del art. 4.5.b) tampoco se aplican.
  definition result.adoption_registered_in_tax_period equals false
  definition result.international_adoption equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.adoption_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_General_784_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_General_784_00:
  # Art. 4.5.a): adopción no internacional inscrita en el período, un solo contribuyente con
  # derecho: 784,00 ÷ 1 = 784,00.
  definition result.adoption_registered_in_tax_period equals true
  definition result.international_adoption equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.adoption_expenses_deduction = $784.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_International_3625_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_International_3625_00:
  # Art. 4.5.b): «La deducción de la letra anterior será de 3.625 euros» — sustituye a los 784,00,
  # no se acumula: 3.625,00 y no 4.409,00.
  definition result.adoption_registered_in_tax_period equals true
  definition result.international_adoption equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.adoption_expenses_deduction = $3,625.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_General_Two_Taxpayers_392_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_General_Two_Taxpayers_392_00:
  # Art. 10.3.a): dos contribuyentes con derecho. 784,00 ÷ 2 = 392,00 exacto.
  definition result.adoption_registered_in_tax_period equals true
  definition result.international_adoption equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.adoption_expenses_deduction = $392.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_General_Three_Taxpayers_261_33:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_General_Three_Taxpayers_261_33:
  # 784,00 ÷ 3 = 261,3333… → 261,33 al céntimo más próximo.
  definition result.adoption_registered_in_tax_period equals true
  definition result.international_adoption equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.adoption_expenses_deduction = $261.33
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_General_Four_Taxpayers_196_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_General_Four_Taxpayers_196_00:
  # 784,00 ÷ 4 = 196,00 exacto.
  definition result.adoption_registered_in_tax_period equals true
  definition result.international_adoption equals false
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.adoption_expenses_deduction = $196.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_General_Six_Taxpayers_130_67:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_General_Six_Taxpayers_130_67:
  # 784,00 ÷ 6 = 130,6666… → 130,67 (mitad al alza; truncar daría 130,66).
  definition result.adoption_registered_in_tax_period equals true
  definition result.international_adoption equals false
  definition result.taxpayers_sharing_deduction equals 6
  assertion result.adoption_expenses_deduction = $130.67
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_General_Seven_Taxpayers_112_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_General_Seven_Taxpayers_112_00:
  # 784,00 ÷ 7 = 112,00 exacto (784 = 7 × 112).
  definition result.adoption_registered_in_tax_period equals true
  definition result.international_adoption equals false
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.adoption_expenses_deduction = $112.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_General_Zero_Divisor_784_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_General_Zero_Divisor_784_00:
  # Clase zero_divisor: `taxpayers_sharing_deduction = 0` está fuera de dominio (no hay ningún
  # contribuyente con derecho) y el divisor se blinda a 1, así que el importe es el íntegro:
  # 784,00 ÷ 1 = 784,00. La ley no contempla el reparto entre cero contribuyentes.
  definition result.adoption_registered_in_tax_period equals true
  definition result.international_adoption equals false
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.adoption_expenses_deduction = $784.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_International_Two_Taxpayers_1812_50:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_International_Two_Taxpayers_1812_50:
  # 3.625,00 ÷ 2 = 1.812,50 exacto.
  definition result.adoption_registered_in_tax_period equals true
  definition result.international_adoption equals true
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.adoption_expenses_deduction = $1,812.50
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_International_Three_Taxpayers_1208_33:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_International_Three_Taxpayers_1208_33:
  # 3.625,00 ÷ 3 = 1.208,3333… → 1.208,33.
  definition result.adoption_registered_in_tax_period equals true
  definition result.international_adoption equals true
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.adoption_expenses_deduction = $1,208.33
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_International_Four_Taxpayers_906_25:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_International_Four_Taxpayers_906_25:
  # 3.625,00 ÷ 4 = 906,25 exacto.
  definition result.adoption_registered_in_tax_period equals true
  definition result.international_adoption equals true
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.adoption_expenses_deduction = $906.25
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_International_Six_Taxpayers_604_17:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_International_Six_Taxpayers_604_17:
  # 3.625,00 ÷ 6 = 604,1666… → 604,17 (mitad al alza; truncar daría 604,16).
  definition result.adoption_registered_in_tax_period equals true
  definition result.international_adoption equals true
  definition result.taxpayers_sharing_deduction equals 6
  assertion result.adoption_expenses_deduction = $604.17
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_International_Seven_Taxpayers_517_86:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_International_Seven_Taxpayers_517_86:
  # 3.625,00 ÷ 7 = 517,8571… → 517,86 (truncar daría 517,85).
  definition result.adoption_registered_in_tax_period equals true
  definition result.international_adoption equals true
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.adoption_expenses_deduction = $517.86
```
```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_International_Zero_Divisor_3625_00:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction
scope Test_Oracle_CastileAndLeon_W2CL05_Adoption_International_Zero_Divisor_3625_00:
  # Clase zero_divisor con la cuantía internacional: el divisor se blinda a 1 y el importe es
  # 3.625,00 ÷ 1 = 3.625,00, sin que el reparto pueda rebajar ni duplicar la cuantía legal.
  definition result.adoption_registered_in_tax_period equals true
  definition result.international_adoption equals true
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.adoption_expenses_deduction = $3,625.00
```

## 8. Dudas que este fichero deja abiertas (van al cierre JSON)

**D-1 (severidad baja, `needs_adr: false`). El prorrateo del art. 10.3.a) alcanza al art. 4.4 —
resuelta por el ADR 007 §18 (recongelado).** El art. 10.3.a) prorratea «las deducciones establecidas
en los artículos 3 a 5, ambos incluidos» y el art. 4.4 está dentro del art. 4. La `catala-metadata`
anterior (huella `506d95bf…`) daba el divisor solo al art. 4.5; la recongelada lo añade a
`CastileAndLeonMultipleBirthDeduction` (`input taxpayers_sharing_deduction content integer` e
`internal sharing_share content decimal`, con `multiple_birth_amount` y
`additional_multiple_birth_amount` en `decimal`). Los casos de la §7.2 prueban el reparto con `k = 0, 1,
2, 3, 4` y los cuatro importes de control del ADR: 1.242,50 con un contribuyente, 621,25 con dos,
450,50 con dos y lista vacía, y 300,33 con tres y lista vacía. El caso
`Two_Taxpayers_Single_Rounding_621_25` fija además el redondeo único
(`1.242,505 ÷ 2 = 621,2525 → 621,25`), que es lo que el ADR 007 §18 ordena con el ADR 003 §3.d.

**D-2 (severidad baja, `needs_adr: false`). El contrato del llamador para el año siguiente al parto —
resuelta por la `catala-metadata` congelada.** El art. 4.4.c) concede 901 euros «durante los dos años
siguientes», y en esos ejercicios el art. 4.1 no concede nada por el hijo nacido en un período anterior.
La spec recongelada define `additional_deduction_applies` solo con `tax_year` y
`last_multiple_birth_or_adoption_year`, así que los 901 euros no dependen del tamaño de la lista y el
llamador puede entregar la lista vacía: los casos `List_Empty_Two_Taxpayers_450_50`,
`List_Empty_Three_Taxpayers_300_33` y `List_Empty_Four_Taxpayers_225_25` lo prueban con `[]` y 901,00 de
composición. Lo que queda es documental: el comentario del campo en la spec no dice todavía qué lista
debe entregar el llamador en los dos ejercicios siguientes, y la composición con `$0.00` por hijo da el
mismo importe, así que las dos lecturas coinciden.

**D-3 (severidad baja, `needs_adr: false`). El art. 4.5 dice «por cada adopción» y la interfaz solo
admite una — resuelta por el contrato `produces`/`consumes`.** El precepto cuantifica 784 euros «por
cada adopción» inscrita en el período y la `catala-metadata` recibe un solo
`adoption_registered_in_tax_period` booleano, así que dos adopciones inscritas en el mismo período no
pueden dar 1.568,00 en una sola invocación. La invocación repetida del scope por cada adopción inscrita,
con cada importe como un elemento de la `list of money` que suma `CastileAndLeonTaxLiability` (W2-CL-15),
es la lectura del contrato `consumes`/`produces` del fragmento; falta que el Planner lo diga en el
comentario del campo, sin recongelado.

**D-4 (severidad baja, `needs_adr: false`). El art. 10.3.a) no dice «por partes iguales» — resuelta por
la `catala-metadata` congelada.** El texto fijado solo dice que el importe «se prorrateará en la
declaración de cada uno de ellos». La igualdad de partes es la lectura congelada: el comentario de
`taxpayers_sharing_deduction` en los dos scopes lo dice («el importe se prorratea por partes iguales en
la declaración de cada uno de ellos») y `sharing_share` es `decimal`, de modo que el reparto se hace
sobre el importe íntegro. Los casos con divisor de este fichero asumen partes iguales.

**D-5 (severidad baja, `needs_adr: false`). La frontera de los doce meses no es calculable aquí.** El
art. 4.4 condiciona el derecho a que los nacimientos o adopciones, «simultáneos o independientes», se
produzcan «en un periodo de doce meses». La `catala-metadata` no recibe fechas ni duraciones, así que el
cumplimiento lo acredita el llamador al componer la lista. El test que fijaría la frontera (once meses
frente a doce frente a trece) exigiría un campo de fecha que hoy no existe; se deja constancia para que
el Planner decida si quiere modelarlo.
