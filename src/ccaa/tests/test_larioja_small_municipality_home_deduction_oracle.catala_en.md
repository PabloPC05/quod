> Using LaRioja_small_municipality_home_deduction

# Tests (Oracle) — W2-LR-05 Deducción por adquisición, construcción o rehabilitación de vivienda habitual en pequeños municipios (art. 32.2)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket
(`docs/ticket_reports/W2-LR-05__oracle.json`).

Texto fijado: `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (BOE-A-2017-13750, commit
`6342b51e829deabc0e0147bf848b84ec08e7c152`), artículo **32.2**, líneas 463-474. La interfaz que se
prueba es la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/la_rioja.json`, con
huella `e7798ab82d35250896233a2b05154256c5eed8a6c96090ce088af016197ddeaf`: un solo *scope*
(`LaRiojaSmallMunicipalityHomeDeduction`) con un único `input` (`amounts_satisfied`, `money`), dos
internos (`maximum_base`, `deduction_base`) y un `output` (`small_municipality_home_deduction`,
`money`).

## 0. Texto literal del artículo (cita del BOE, sin resumir)

### Art. 32.2 — líneas 463-474

```text
2\. Deducción por la adquisición, construcción o rehabilitación de vivienda habitual en pequeños municipios dentro del periodo impositivo.

Los contribuyentes con residencia habitual, a efectos fiscales, en la Comunidad Autónoma de La Rioja que hubieran adquirido, rehabilitado o iniciado la construcción de su vivienda habitual a partir del 1 de enero de 2017 en los pequeños municipios que se detallan en el anexo I de esta ley podrán deducir el 5 % de las cantidades satisfechas para ello en el presente ejercicio, con el límite máximo de 452 euros por declaración. La base máxima de esta deducción será de 9.040 euros.

Para que dicha vivienda tenga el carácter de habitual deberán cumplirse los requisitos establecidos en el artículo 68.1.3.º de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta, en su redacción vigente a 31 de diciembre de 2012; y en el artículo 54 del Real Decreto 439/2007, de 30 de marzo, por el que se aprueba el Reglamento del Impuesto sobre la Renta de las Personas Físicas y se modifica el Reglamento de Planes y Fondos de Pensiones, aprobado por Real Decreto 304/2004, de 20 de febrero, en su redacción vigente a 31 de diciembre de 2012, y en particular, en lo referente al concepto de vivienda habitual, plazo de ocupación y requisitos de permanencia en la misma, entre otros.

Los conceptos de adquisición, construcción y rehabilitación de vivienda habitual serán los definidos en el artículo 55 del Real Decreto 439/2007, de 30 de marzo, por el que se aprueba el Reglamento del Impuesto sobre la Renta de las Personas Físicas, en su redacción vigente a 31 de diciembre de 2012.

La aplicación de la deducción por inversión en vivienda, cualquiera que sea el contribuyente beneficiario de la medida, requerirá que el importe comprobado del patrimonio del contribuyente al finalizar el periodo de la imposición exceda del valor que arrojase su comprobación al comienzo del mismo al menos en la cuantía de las inversiones realizadas, sin computar los intereses y demás gastos de financiación.

A estos efectos, no se computarán los incrementos o disminuciones de valor experimentados durante el periodo impositivo por los elementos patrimoniales que al final del mismo sigan formando parte del patrimonio del contribuyente ni tampoco el incremento patrimonial obtenido por hechos imponibles sujetos al impuesto de sucesiones y donaciones.

```

## 1. Regla que este fichero deduce a mano del texto del BOE

### 1.1 La fórmula

El texto fija tres magnitudes y una operación, en este orden: un tipo del **5 %**, un **límite máximo
de 452 euros por declaración** sobre el resultado y una **base máxima de 9.040 euros** sobre la que se
aplica el tipo. «Cantidades satisfechas para ello en el presente ejercicio» es el único dato de
entrada: el importe ya atribuido al contribuyente y no subvencionado, tal como lo entrega el llamador.

```
maximum_base  = $9,040.00
deduction_base = min(amounts_satisfied, maximum_base)
small_municipality_home_deduction = max($0.00, min($452.00, 5 % × deduction_base))
```

con el suelo `$0` de ADR 003 §4.1 y **una sola** conversión a `money`, al final (ADR 003 §3.d.1:
mitad al alza, alejándose de cero). El porcentaje se arrastra en `decimal` y el producto se redondea
una sola vez al céntimo.

### 1.2 Las dos cotas legales son la misma cota al céntimo

5 % × $9.040,00 = **$452,00** exactos. Es decir: la base máxima y el límite máximo de la deducción
están calibrados por el legislador para que coincidan, de modo que el `min` con $452,00 nunca recorta
nada que la base máxima no haya recortado antes, y **ningún caso de este fichero puede distinguir las
dos cotas**: por encima de $9.040,00 de cantidades satisfechas la salida es $452.00 con las dos cotas,
con una sola de ellas y con las dos ausentes a la vez en el tramo bajo. Por eso §5 y §6 fijan la
frontera de $9.040,00 en las dos direcciones y §7 la del tope de $452,00 como valor de salida, y por
eso también el cierre JSON deja constancia de la redundancia: no es una duda, es una propiedad del
texto, y el módulo debe reproducirla sin añadir ninguna cota propia.

### 1.3 El redondeo es único y hacia el céntimo

El producto `5 % × deduction_base` tiene, como mucho, tres decimales de céntimo (`deduction_base`
llega ya en céntimos y el 5 % lo divide por veinte). Los casos de §2 y §3 fijan los tres regímenes:
por debajo de medio céntimo se pierde, justo en medio céntimo se sube (ADR 003 §3.d.4) y por encima
se sube. Un módulo que redondeara por operación intermedia, o que truncara a la baja, falla en §3.

### 1.4 Los umbrales que este fichero no puede probar por no ser entradas del *scope*

- **«a partir del 1 de enero de 2017»** (línea 465) es una condición de la fecha de adquisición,
  rehabilitación o inicio de la construcción. La `catala-metadata` congelada no recibe ninguna fecha:
  la resuelve el llamador y aquí no hay entrada que la represente. La frontera 31-12-2016 / 01-01-2017
  se cubre en el cierre JSON como umbral representado por un hecho del llamador, no con un caso.
- **Residencia fiscal en La Rioja, municipio del anexo I, concepto de vivienda habitual (art. 68.1.3.º
  LIRPF y arts. 54 y 55 RIRPF a 31-12-2012) y aumento del patrimonio comprobado** (tercer y cuarto
  párrafos, líneas 467-473) son todos hechos del llamador según la spec congelada. El *scope* recibe
  solo la cantidad ya depurada; ningún caso de aquí puede probar esos requisitos y ninguno los simula.
- **No hay escala autonómica ni columna «cuota íntegra»**: este ticket es una deducción, no un tramo
  de escala; la escala de La Rioja es el ticket `LaRioja_scale` (ADR 003 §1.2 no tiene aquí nada que
  comprobar).
- **No hay `label` ni `exception`**: el art. 32.2 no encadena excepciones ni hace prevalecer un
  supuesto sobre otro —el único requisito patrimonial es una condición de hecho, no una excepción
  sobre otra regla—, y la `catala-metadata` congelada no declara ninguna excepción. No hay cadena de
  excepciones que probar; lo único comprobable es que cada entrada produce su propia salida.
- **No hay listas, ni divisores, ni fechas en la interfaz**: `amounts_satisfied` es un `money` suelto.
  Por eso las clases `empty_and_singleton_list`, `zero_divisor` y `boundary_dates` no son aplicables y
  el ticket solo declara `negative_money`, cuya evidencia está en §4 (importes negativos literales).

### 1.5 Compatibilidad con el art. 32.11 (ADR 006 §12)

Este *scope* devuelve **solo** su propia deducción: no resta ni reparte nada con la deducción del
15 % del art. 32.11, que es otro *scope*. ADR 006 §12 confirma que las dos son compatibles y se suman.
Los dos casos de control de ese apartado caen dentro de este fichero y fijan la mitad que corresponde
al art. 32.2: $7.000,00 satisfechos → 5 % × 7.000,00 = **350,00** (§2, caso
`..._Control_ADR006_Section12_Seven_Thousand`) y $10.000,00 satisfechos → base acotada en 9.040,00 → 5 %
× 9.040,00 = **452,00** (§6, caso `..._Control_ADR006_Section12_Ten_Thousand`). El total de 1.400,00 y
el de 1.802,00 de aquel ADR no se aseveran aquí porque incluyen el otro *scope*.

## 2. El céntimo y el tipo del 5 %

Un céntimo de base produce medio milésimo de euro, y ahí se ven las tres ramas del redondeo. En todos
los casos `amounts_satisfied` está muy por debajo de la base máxima, así que ninguna cota interviene.

| Cantidades satisfechas | 5 % exacto | Redondeo al céntimo | Esperado |
| ---: | ---: | :--- | ---: |
| 0,00 | 0,0000 | cero | $0.00 |
| 0,01 | 0,0005 | por debajo de medio céntimo | $0.00 |
| 0,09 | 0,0045 | por debajo de medio céntimo | $0.00 |
| 0,10 | 0,0050 | mitad exacta, al alza | $0.01 |
| 0,30 | 0,0150 | mitad exacta, al alza | $0.02 |
| 0,50 | 0,0250 | mitad exacta, al alza | $0.03 |
| 7.000,00 | 350,0000 | exacto | $350.00 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Zero_Amounts:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Zero_Amounts:
  # Punto $0 del umbral: 5 % × 0,00 = 0,00 y el suelo de ADR 003 §4.1 lo deja en $0.00.
  definition result.amounts_satisfied equals $0.00
  assertion result.small_municipality_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_One_Cent_Amounts:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_One_Cent_Amounts:
  # $0,01 es el punto $0.01: 5 % × 0,01 = 0,0005, que no llega a medio céntimo → $0.00 (no $0.01).
  definition result.amounts_satisfied equals $0.01
  assertion result.small_municipality_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Nine_Cents_Below_Half_Cent:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Nine_Cents_Below_Half_Cent:
  # 5 % × 0,09 = 0,0045, por debajo de medio céntimo → $0.00.
  definition result.amounts_satisfied equals $0.09
  assertion result.small_municipality_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Ten_Cents_Half_Cent_Up:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Ten_Cents_Half_Cent_Up:
  # 5 % × 0,10 = 0,0050 exactos: la mitad se va al alza → $0.01 (ADR 003 §3.d.4).
  definition result.amounts_satisfied equals $0.10
  assertion result.small_municipality_home_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Thirty_Cents_Half_Cent_Up:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Thirty_Cents_Half_Cent_Up:
  # 5 % × 0,30 = 0,0150 exactos → $0.02 y no $0.01.
  definition result.amounts_satisfied equals $0.30
  assertion result.small_municipality_home_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Fifty_Cents_Half_Cent_Up:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Fifty_Cents_Half_Cent_Up:
  # 5 % × 0,50 = 0,0250 exactos → $0.03 (truncar daría $0.02).
  definition result.amounts_satisfied equals $0.50
  assertion result.small_municipality_home_deduction = $0.03
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Control_ADR006_Section12_Seven_Thousand:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Control_ADR006_Section12_Seven_Thousand:
  # Caso de control de ADR 006 §12, mitad del art. 32.2: 5 % × 7.000,00 = 350,00 ≤ 452,00 y base
  # 7.000,00 ≤ 9.040,00 → $350.00.
  definition result.amounts_satisfied equals $7,000.00
  assertion result.small_municipality_home_deduction = $350.00
```

## 3. El redondeo con importes reales

| Cantidades satisfechas | 5 % exacto | Redondeo al céntimo | Esperado |
| ---: | ---: | :--- | ---: |
| 1.234,48 | 61,7240 | por debajo de medio céntimo | $61.72 |
| 1.234,54 | 61,7270 | por encima de medio céntimo | $61.73 |
| 1.234,55 | 61,7275 | por encima de medio céntimo | $61.73 |
| 452,00 | 22,6000 | exacto: 452,00 es aquí un **gasto**, no el tope | $22.60 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Rounds_Down_1234_48:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Rounds_Down_1234_48:
  # 5 % × 1.234,48 = 61,7240 → $61.72 y no $61.73.
  definition result.amounts_satisfied equals $1,234.48
  assertion result.small_municipality_home_deduction = $61.72
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Rounds_Up_1234_54:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Rounds_Up_1234_54:
  # 5 % × 1.234,54 = 61,7270 → $61.73.
  definition result.amounts_satisfied equals $1,234.54
  assertion result.small_municipality_home_deduction = $61.73
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Rounds_Up_1234_55:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Rounds_Up_1234_55:
  # 5 % × 1.234,55 = 61,7275 → $61.73 (un solo redondeo al final, ADR 003 §3.d.1).
  definition result.amounts_satisfied equals $1,234.55
  assertion result.small_municipality_home_deduction = $61.73
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Spend_Equals_Cap_Amount:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Spend_Equals_Cap_Amount:
  # Guarda contra confundir el tope con la base: 452,00 son aquí cantidades satisfechas, no el límite.
  # 5 % × 452,00 = 22,60 → $22.60 (devolver $452.00 sería copiar el tope en la base).
  definition result.amounts_satisfied equals $452.00
  assertion result.small_municipality_home_deduction = $22.60
```

## 4. Importes negativos: el suelo `$0` (clase `negative_money`)

`amounts_satisfied` es un `money` que llega del llamador y puede llegar negativo —correcciones,
atribuciones rectificadas—; ADR 003 §4.1 exige el suelo `$0` en toda deducción. Un módulo sin suelo
devolvería la deducción en negativo.

| Cantidades satisfechas | 5 % exacto | Regla | Esperado |
| ---: | ---: | :--- | ---: |
| −0,01 | −0,0005 | suelo | $0.00 |
| −1.234,56 | −61,728 | suelo | $0.00 |
| −20.000,00 | −1.000,00 (la base máxima no acota por abajo) | suelo | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Negative_One_Cent:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Negative_One_Cent:
  # Importe negativo literal mínimo: 5 % × (−0,01) = −0,0005 → el suelo de ADR 003 §4.1 da $0.00.
  definition result.amounts_satisfied equals -$0.01
  assertion result.small_municipality_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Negative_Regular_Amount:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Negative_Regular_Amount:
  # Importe negativo literal: 5 % × (−1.234,56) = −61,728 → $0.00, no −$61.73.
  definition result.amounts_satisfied equals -$1,234.56
  assertion result.small_municipality_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Negative_Beyond_Base_Max:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Negative_Beyond_Base_Max:
  # La base máxima no acota por abajo: min(−20.000,00, 9.040,00) = −20.000,00, su 5 % es −1.000,00 y
  # el suelo lo lleva a $0.00.
  definition result.amounts_satisfied equals -$20,000.00
  assertion result.small_municipality_home_deduction = $0.00
```

## 5. Frontera de la base máxima: `u = $9,040.00`

Tres puntos, `u−0,01`, `u` y `u+0,01`. Como 5 % × 9.040,00 = 452,00 exactos (§1.2), los tres caen en
el mismo valor de salida; para que la frontera se vea **por dentro** se añade el punto 9.039,80, cuyo
5 % es 451,99, el último céntimo de deducción estrictamente por debajo del tope.

| Cantidades satisfechas | Base acotada | 5 % exacto | Esperado |
| ---: | ---: | ---: | ---: |
| 9.039,80 | 9.039,80 | 451,9900 | $451.99 |
| 9.039,99 (`u−0,01`) | 9.039,99 | 451,9995 → 452,00 | $452.00 |
| 9.040,00 (`u`) | 9.040,00 | 452,0000 | $452.00 |
| 9.040,01 (`u+0,01`) | 9.040,00 | 452,0000 | $452.00 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Base_Max_Minus_Twenty_Cents:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Base_Max_Minus_Twenty_Cents:
  # 5 % × 9.039,80 = 451,99: el último céntimo de deducción por debajo del tope → $451.99.
  definition result.amounts_satisfied equals $9,039.80
  assertion result.small_municipality_home_deduction = $451.99
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Base_Max_Minus_One_Cent:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Base_Max_Minus_One_Cent:
  # u − 0,01 de la base máxima: 5 % × 9.039,99 = 451,9995 → $452.00.
  definition result.amounts_satisfied equals $9,039.99
  assertion result.small_municipality_home_deduction = $452.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Base_Max_Exact:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Base_Max_Exact:
  # u de la base máxima: «La base máxima de esta deducción será de 9.040 euros».
  # 5 % × 9.040,00 = 452,00 → $452.00, que es a la vez el límite de 452 euros del texto.
  definition result.amounts_satisfied equals $9,040.00
  assertion result.small_municipality_home_deduction = $452.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Base_Max_Plus_One_Cent:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Base_Max_Plus_One_Cent:
  # u + 0,01: la base se acota en 9.040,00 (5 % del exceso sería 452,0005) → $452.00.
  definition result.amounts_satisfied equals $9,040.01
  assertion result.small_municipality_home_deduction = $452.00
```

## 6. Por encima de la base máxima

| Cantidades satisfechas | Base acotada | 5 % de la base acotada (sin tope) | Esperado |
| ---: | ---: | ---: | ---: |
| 9.040,20 | 9.040,00 | 452,0000 | $452.00 |
| 10.000,00 | 9.040,00 | 452,0000 | $452.00 |
| 18.080,00 | 9.040,00 | 452,0000 | $452.00 |
| 1.000.000,00 | 9.040,00 | 452,0000 | $452.00 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Cap_Plus_One_Cent:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Cap_Plus_One_Cent:
  # Tope + 0,01 antes de acotar (5 % × 9.040,20 = 452,0010): el tope recorta el céntimo → $452.00.
  definition result.amounts_satisfied equals $9,040.20
  assertion result.small_municipality_home_deduction = $452.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Control_ADR006_Section12_Ten_Thousand:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Control_ADR006_Section12_Ten_Thousand:
  # Frontera de las bases del caso de control de ADR 006 §12: con 10.000,00 satisfechos,
  # 5 % × 9.040,00 = 452,00, el tope exacto → $452.00.
  definition result.amounts_satisfied equals $10,000.00
  assertion result.small_municipality_home_deduction = $452.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Twice_Base_Max:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Twice_Base_Max:
  # 18.080,00 es justo el doble de la base máxima: 5 % sin acotar daría 904,00; acotado, $452.00.
  definition result.amounts_satisfied equals $18,080.00
  assertion result.small_municipality_home_deduction = $452.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Very_Large_Amount:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Very_Large_Amount:
  # Un millón de euros satisfechos: sin acotar el 5 % serían 50.000,00 → $452.00.
  definition result.amounts_satisfied equals $1,000,000.00
  assertion result.small_municipality_home_deduction = $452.00
```

## 7. Frontera del tope de $452.00 como valor de salida

El tope de «452 euros por declaración» no es un umbral de entrada, así que se observa en la salida: la
deducción alcanza 451,99, 452,00 y el recorte de un céntimo por encima.

| Cantidades satisfechas | Deducción sin tope | Regla | Esperado |
| ---: | ---: | :--- | ---: |
| 9.039,79 | 451,9895 → 451,99 | `u−0,01` del tope, alcanzado por abajo | $451.99 |
| 9.039,80 | 451,9900 | `u−0,01` del tope, exacto | $451.99 |
| 9.040,00 | 452,0000 | `u` del tope, exacto | $452.00 |
| 9.040,20 | 452,0010 | `u+0,01` del tope, recortado | $452.00 |

El punto `u+0,01` del tope es 452,01 y no se puede observar como salida: la base máxima ya lo ha
recortado a 452,00 antes de que el límite actúe (§1.2). Por eso la fila de 9.040,20 se asevera en
$452.00 y no en $452.01.

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Cap_Minus_One_Cent_From_Below:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Cap_Minus_One_Cent_From_Below:
  # u − 0,01 del tope por abajo: 5 % × 9.039,79 = 451,9895 → $451.99 (y no 452,00).
  definition result.amounts_satisfied equals $9,039.79
  assertion result.small_municipality_home_deduction = $451.99
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR05_Cap_At_452_Before_Rounding_Edge:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction
scope Test_Oracle_LaRioja_LR05_Cap_At_452_Before_Rounding_Edge:
  # Justo por debajo de la base máxima, ya con la deducción al céntimo del tope:
  # 5 % × 9.039,98 = 451,9990 → $452.00 (el redondeo, no el tope, lleva al límite).
  definition result.amounts_satisfied equals $9,039.98
  assertion result.small_municipality_home_deduction = $452.00
```

## 8. Tabla de cobertura de umbrales

| Umbral del BOE | Valor | `u−0,01` | `u` | `u+0,01` | Sección |
| :--- | ---: | :--- | :--- | :--- | :--- |
| Base máxima de la deducción | $9,040.00 | `..._Base_Max_Minus_One_Cent` | `..._Base_Max_Exact` | `..._Base_Max_Plus_One_Cent` | §5 |
| Límite máximo por declaración | $452.00 | `..._Cap_Minus_One_Cent_From_Below` | `..._Base_Max_Exact` | `..._Cap_Plus_One_Cent` | §5, §7 |
| Suelo de la deducción | $0.00 | `..._Negative_One_Cent` | `..._Zero_Amounts` | `..._One_Cent_Amounts` | §2, §4 |
| Tipo de la deducción | 5 % | `..._Nine_Cents_Below_Half_Cent` (redondeo a la baja) | `..._Control_ADR006_Section12_Seven_Thousand` | `..._Ten_Cents_Half_Cent_Up` | §2, §3 |
| Fecha de adquisición | 1 de enero de 2017 | — | — | — | hecho del llamador, §1.4 |

Clase de entrada declarada por el ticket: `negative_money`, evidencia en §4 (tres importes negativos
literales: `-$0.01`, `-$1,234.56` y `-$20,000.00`). Las clases `zero_divisor`, `empty_and_singleton_list`
y `boundary_dates` no aplican: la interfaz no recibe divisores, ni listas, ni fechas (§1.4).
