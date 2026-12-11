> Using Asturias_subsidy_and_celiac_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AS-16 Deducción por ayudas a enfermos de ELA (art. 14 quaterdecies) y por gastos de la enfermedad celíaca (art. 14 novodecies)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el
módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (BOE-A-2015-945, commit
`f5bc52e42410dd553485148208fe2b952c8d15cc`), artículos **14 quaterdecies** (líneas 751-755) y **14
novodecies** (líneas 827-845). La interfaz que se prueba es la `catala-metadata` congelada por el
Planner en `docs/wave2_backlog/asturias.json`, con huella
`e8b08b1a517ae9d024ed006fb8f2cf1f35e2f6f4bf30f70cede192f051e70680`. El tipo medio de gravamen que
consume `AsturiasAlsSubsidyDeduction` lo publica `W2-AS-01` (`Asturias_scale`, art. 2 del Decreto
Legislativo 2/2014 y art. 74.2 LIRPF); §2 deduce de la tabla del BOE los siete tipos que este
fichero usa.

## 0. Texto de los dos artículos (cita literal)

### Artículo 14 quaterdecies

```text
###### Artículo 14 quaterdecies. Deducción por la obtención de ayudas o subvenciones otorgadas por el Principado de Asturias a enfermos de Esclerosis Lateral Amiotrófica.

Cuando el contribuyente hubiese integrado en la base imponible general el importe correspondiente a una subvención o cualquier otra ayuda pública otorgada por el Principado de Asturias a enfermos de Esclerosis Lateral Amiotrófica, podrá aplicar una deducción en la cuota íntegra por el importe que resulte de aplicar los tipos medios de gravamen a la cuantía de la subvención o ayuda que se integre en la base liquidable.

> <small>Se añade por el art. 39.11 de la Ley 4/2023, de 29 de diciembre. [Ref. BOE-A-2024-1776](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1776)</small>
```

### Artículo 14 novodecies

```text
###### Artículo 14 novodecies. Deducción por gastos derivados de la enfermedad celíaca diagnosticada.

1\. Los contribuyentes podrán aplicar una deducción de 100 euros por los gastos en que incurran asociados a la enfermedad celíaca por cada miembro de la unidad familiar diagnosticado con la citada enfermedad.

2\. A los exclusivos efectos de esta deducción, se considerarán personas integrantes de la unidad familiar del contribuyente al propio contribuyente, su cónyuge en los casos de declaración conjunta y aquellas personas que generen el derecho a la aplicación del mínimo por ascendientes o descendientes regulado en la normativa estatal del impuesto sobre la renta de las personas físicas.

3\. Cuando dos o más contribuyentes tengan derecho a la aplicación de esta deducción respecto de los mismos ascendientes o descendientes para un mismo período impositivo, el importe máximo de la deducción se prorrateará entre ellos por partes iguales.

4\. La condición de enfermedad celíaca deberá acreditarse mediante informe médico oficial que recoja el diagnóstico definitivo conforme a los criterios reconocidos por la comunidad científica. Dicho informe deberá ser emitido:

a) Por profesionales en ejercicio en el Servicio de Salud del Principado de Asturias o en otros servicios de salud públicos integrados en el Sistema Nacional de Salud (SNS), debidamente identificados mediante su Código Numérico Personal (CNP) o el homólogo que corresponda en cada Comunidad Autónoma.

b) En el caso de pacientes con aseguramiento sanitario privado, por profesionales adscritos a la entidad aseguradora correspondiente, debidamente identificados mediante su número de colegiado.

5\. Sólo tendrán derecho a esta deducción los contribuyentes cuya base imponible no resulte superior a 35.000 en tributación individual y 45.000 euros en tributación conjunta.

> <small>Se añade por el art. 39.17 de la Ley 5/2025, de 31 de diciembre. [Ref. BOE-A-2026-2888](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-2888)</small>
```

## 1. Convenciones con las que se fijan los valores esperados

1. **Art. 14 quaterdecies: una sola operación, un solo redondeo.** La deducción es «el importe que
   resulte de aplicar los tipos medios de gravamen a la cuantía de la subvención o ayuda que se
   integre en la base liquidable»: `deducción = redondeo_al_céntimo(subvención × tipo medio)`. No
   hay porcentaje propio, ni tope, ni prorrateo. El tipo **no** se reconstruye dentro del módulo:
   llega ya redondeado a cuatro decimales de fracción desde `Asturias_scale` y se aplica tal cual
   (ADR 003 §3.c.1, §3.c.3 y §3.d.1; ADR 005 §9, que fijó esta lectura para el art. 612-13 de
   Cataluña y es la que la spec congelada cita).
2. **El redondeo del producto es al céntimo más próximo, mitad alejándose de cero**, no truncamiento
   (`src/core/fiscal_types.catala_en.md` §4.2). Los cinco casos de §3.3 separan «redondear» de
   «truncar» con productos de fracción de céntimo exacta (2,295000 € son `$2.30`, no `$2.29`;
   3.142,035000 € son `$3,142.04`, no `$3,142.03`).
3. **El tipo es una fracción en `[0, 1]`**, cuatro decimales de fracción = dos decimales del
   porcentaje (ADR 003 §3.e.2, divergencia D-4): `0.1360` es el 13,60 %, no el 136 %. Los siete
   casos de §3.2 fijan que el módulo **no** vuelve a dividir por 100 ni re-redondea el tipo:
   `$1,000.00 × 0.1360` son `$136.00`, no `$1,360.00` ni `$13.60`.
4. **El tipo `Absent` da `$0.00`.** El art. 74.2 LIRPF no fija tipo medio cuando la base liquidable
   general es cero, y `Asturias_scale` devuelve `Absent` en ese único caso en lugar de inventar un
   cero (ADR 003 §3.e.4, divergencia D-5). El BOE no regula qué deducción procede entonces; la
   spec congelada deja `applicable_rate` como `decimal` interno, así que la única rama compatible
   con el suelo de §5 es `$0.00` («no hay cuota que devolver»). Los dos casos de tipo ausente de §3.6
   la fijan, y
   el cierre lo anota como convención de la spec, no del BOE.
5. **Suelo en `$0` de las dos deducciones y de cada sumando** (ADR 003 §4.1, «regla de las
   deducciones» de la Oleada 2): el importe de una deducción en cuota es una minoración y nunca es
   negativo. Ni el art. 14 quaterdecies ni el 14 novodecies llevan cláusula expresa de no
   negatividad, así que el suelo es convención del proyecto y se prueba en §3.7 y §6.6 con la
   aritmética a la vista.
6. **Art. 14 novodecies.1: 100 euros por cada miembro diagnosticado, sin tope.** «Una deducción de
   100 euros … por cada miembro de la unidad familiar diagnosticado» es un importe fijo por persona,
   no por declaración: no hay máximo legal, y los dos últimos casos de §5 (`5` y `8` miembros)
   fallarían contra cualquier tope inventado.
7. **La base imponible del apartado 5 es la suma de las dos bases.** Los dos únicos importes de base
   que recibe el scope son `general_tax_base` y `savings_tax_base`, y «base imponible» en el IRPF es
   la suma de la base imponible general y la del ahorro (arts. 48 y 49 LIRPF; el Manual práctico de
   Renta 2025 lo dice con todas las letras para la deducción vecina de gastos vitales, «la suma de
   las bases imponibles general y del ahorro, casillas [0435] y [0460]», ADR 007 §7). Los casos «solo general», «solo ahorro» y
   «umbral individual u + 0,01» de §4.1 parten la base entre las dos columnas a propósito: un módulo que solo mirase
   `general_tax_base` daría `$100.00` donde el texto da `$0.00`.
8. **«No resulte superior a» es una desigualdad no estricta**: el umbral entra. `35.000,00` de base
   imponible en individual y `45.000,00` en conjunta **sí** dan derecho; el céntimo siguiente no.
   Los tres puntos `u − 0,01`, `u` y `u + 0,01` de los dos umbrales están en §4.1 (individual) y
   §4.3 (conjunta), y el umbral no se compara por separado con cada base sino con su suma.
9. **El prorrateo del apartado 3 se hace sobre el importe, no sobre la cuota unitaria**, y con una
   sola conversión a `money` (ADR 003 §3.d.1): `100 × miembros ÷ contribuyentes` se arrastra en
   `decimal` y se redondea una vez. Los casos «dos de tres» y «tres de siete» de §6 discriminan contra
   el atajo de redondear primero la fracción de reparto a cuatro decimales: `200 ÷ 3 = 66,6666…` → `$66.67` (el atajo da
   `200 × 0,3333 = 66,66` → `$66.66`) y `300 ÷ 7 = 42,8571…` → `$42.86` (el atajo da
   `300 × 0,1429 = 42,87` → `$42.87`).
10. **El límite del apartado 5 prevalece sobre el importe del apartado 1 y sobre el reparto del
    apartado 3.** No es un `label`/`exception` de la `catala-metadata` congelada —no hay ninguno en
    este ticket— sino la precedencia interna del propio artículo: los apartados 1 y 3 dicen *cuánto*
    y el 5 dice *quién*. Los casos §7 lo fijan con las dos ramas: superar el umbral anula la
    deducción aunque haya ocho miembros y un solo contribuyente, y estar justo en el umbral la
    mantiene con el reparto aplicado.
11. **Las `edge_classes` declaradas se cubren con la evidencia que pide `scripts/check_boundaries.py`.**
    El ticket declara `negative_money` y `zero_divisor`, con `zero_divisor_fields` vacío. Los
    divisores del módulo caen en la lista por defecto de nombres: `taxpayers_sharing_deduction`
    contiene `sharing` y `celiac_family_members` contiene `member`, y §8 lleva las dos a `0`. El
    importe negativo literal está en el primer caso de §3.7 (`-$1,000.00`) y en §6.6. No hay listas
    ni fechas en la
    interfaz, así que `empty_and_singleton_list` y `boundary_dates` no aplican y el ticket no las
    declara.
12. **Ningún caso depende de la escala autonómica como *scope*.** Este módulo no tiene tramos ni
    mínimo; la coherencia completa de la tabla del art. 2 y de su columna «Cuota íntegra» es de
    `W2-AS-01` (`test_asturias_scale_oracle.catala_en.md`). Lo que aquí se documenta es de dónde
    salen los siete tipos que §3 usa (§2) y que el módulo los aplica **tal como llegan**.

## 2. Los tipos medios que el art. 2 puede producir

`AsturiasAlsSubsidyDeduction` recibe `regional_general_average_tax_rate` de `Asturias_scale`: el
cociente `(cuota íntegra autonómica de la base general) ÷ (base liquidable general)`, redondeado a
cuatro decimales de fracción (art. 74.2 LIRPF; ADR 003 §3.e.2), `Absent` si la base liquidable
general es cero (ADR 003 §3.e.4). La cuota es `escala(base) − escala(parte de la base que
corresponde al mínimo autonómico)` (art. 74.1 LIRPF), y aquí se calcula con el mínimo del
contribuyente del art. 2 bis, **`6.105,00`** sin descendientes ni ascendientes, cuya cuota en el
primer tramo es `6.105,00 × 9,00 % = 549,45`. La escala se aplica **por tramos redondeados uno a
uno** (ADR 007 §5: `Fiscal_math.ProgressiveScale`, no la columna acumulada del BOE):

| Base liquidable general | Escala por tramos (modelo) | Columna «Cuota íntegra» del BOE | Diferencia | Cuota menos 549,45 | Cociente | Tipo |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `0,00` | `0,00` | `0,00` | 0,00 | — | no existe | **`Absent`** |
| `6.105,00` | `549,45` | — | — | `0,00` | `0,000000` | **`0.0000`** |
| `12.450,00` | `1.120,50` | `1.120,50` | 0,00 | `571,05` | `0,04586746…` | **`0.0459`** |
| `17.707,20` | `1.751,36` | `1.751,36` | 0,00 | `1.201,91` | `0,06787690…` | **`0.0679`** |
| `33.007,20` | `3.893,36` | `3.893,36` | 0,00 | `3.343,91` | `0,10130850…` | **`0.1013`** |
| `53.407,20` | `7.810,16` | `7.810,16` | 0,00 | `7.260,71` | `0,13595002…` | **`0.1360`** |
| `70.000,00` | `11.377,61` | `11.377,62` | −0,01 | `10.828,16` | `0,15468800` | **`0.1547`** |
| `90.000,00` | `15.877,61` | `15.877,62` | −0,01 | `15.328,16` | `0,17031288…` | **`0.1703`** |
| `175.000,00` | `37.127,61` | `37.127,62` | −0,01 | `36.578,16` | `0,20901805…` | **`0.2090`** |

La columna del BOE cierra con la suma de los productos de cada tramo, y el límite de cada tramo
pertenece al tramo inferior (ADR 003 §1.2):

- `12.450,00 × 9,00 % = 1.120,50` (primer tramo entero, sin fracción).
- `+ 5.257,20 × 12,00 % = 630,864` → `630,86`; acumulado exacto `1.751,364` → `1.751,36`.
- `+ 15.300,00 × 14,00 % = 2.142,00`; acumulado exacto `3.893,364` → `3.893,36`.
- `+ 20.400,00 × 19,20 % = 3.916,80`; acumulado exacto `7.810,164` → `7.810,16`.
- `+ 16.592,80 × 21,50 % = 3.567,452` → `3.567,45`; la suma de tramos da `11.377,61` y el
  acumulado exacto `11.377,616` → `11.377,62`: la divergencia de un céntimo que el ADR 007 §5
  resuelve a favor del cálculo por tramos, de modo que el modelo da `11.377,61` desde `70.000,00`
  y el Oracle **no** puede deducir el caso de la columna publicada.
- La divergencia no se limita a los límites: con `20.000,00` de base la suma de tramos da
  `1.120,50 + 630,86 + 2.292,80 × 14,00 % = 1.120,50 + 630,86 + 320,99 = 2.072,35`, mientras el
  acumulado exacto `2.072,356` da `2.072,36`. Es un artefacto de redondeo de la escala genérica
  (ADR 007 §5 y `src/core/fiscal_math.catala_en.md` §4.3), no un error del Coder ni del Oracle.

## 3. Art. 14 quaterdecies — ELA: `redondeo(subvención × tipo medio)`

### 3.1 Frontera inferior: `$0` y un céntimo

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Subvencion_Cero:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Subvencion_Cero:
  # Frontera inferior AGENTS.md §3: importe cero. Cualquier tipo por cero es cero;
  # 0,00 x 0,1360 = 0,000000 -> $0.00. El tipo es el de 53.407,20 de base
  # liquidable general (§2), un caso en el que la columna del BOE sí cierra.
  definition result.subsidy_integrated_in_general_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.1360
  assertion result.als_subsidy_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Subvencion_Un_Centimo:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Subvencion_Un_Centimo:
  # Importe positivo mínimo en `money`: 0,01 x 0,0459 = 0,000459 -> $0.00. Una
  # subvención positiva no basta para que haya deducción: el producto no llega al
  # medio céntimo.
  definition result.subsidy_integrated_in_general_base equals $0.01
  definition result.regional_general_average_tax_rate equals Present content 0.0459
  assertion result.als_subsidy_deduction = $0.00
```

### 3.2 Los siete tramos del art. 2 en sus límites

Un caso por cada límite publicado de la escala: la base liquidable general del caso es exactamente
el límite del tramo y el tipo es el que ese límite produce (§2). La subvención es la misma en todos
(`$1,000.00`) para que lo único que cambie sea el tipo.

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Tramo_1:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Tramo_1:
  # Límite 12.450,00 (primer tramo, 9,00 %): cuota 1.120,50 - 549,45 = 571,05
  # sobre 12.450,00 da 0,0459. 1.000,00 x 0,0459 = 45,900000 -> $45.90.
  definition result.subsidy_integrated_in_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.0459
  assertion result.als_subsidy_deduction = $45.90
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Tramo_2:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Tramo_2:
  # Límite 17.707,20 (12,00 %): cuota 1.751,36 - 549,45 = 1.201,91 sobre
  # 17.707,20 da 0,0679. 1.000,00 x 0,0679 = 67,900000 -> $67.90.
  definition result.subsidy_integrated_in_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.0679
  assertion result.als_subsidy_deduction = $67.90
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Tramo_3:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Tramo_3:
  # Límite 33.007,20 (14,00 %): cuota 3.893,36 - 549,45 = 3.343,91 sobre
  # 33.007,20 da 0,1013. 1.000,00 x 0,1013 = 101,300000 -> $101.30.
  definition result.subsidy_integrated_in_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1013
  assertion result.als_subsidy_deduction = $101.30
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Tramo_4:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Tramo_4:
  # Límite 53.407,20 (19,20 %): cuota 7.810,16 - 549,45 = 7.260,71 sobre
  # 53.407,20 da 0,1360. 1.000,00 x 0,1360 = 136,000000 -> $136.00. Fija además
  # que el tipo es la fracción 0,1360 y no el 13,60 % sin dividir.
  definition result.subsidy_integrated_in_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1360
  assertion result.als_subsidy_deduction = $136.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Tramo_5:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Tramo_5:
  # Límite 70.000,00 (21,50 %): el cálculo por tramos da 11.377,61 (el BOE
  # publica 11.377,62; ADR 007 §5); cuota 10.828,16 sobre 70.000,00 es
  # 0,154688 y el tipo redondeado 0,1547. 1.000,00 x 0,1547 = 154,70 -> $154.70.
  definition result.subsidy_integrated_in_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1547
  assertion result.als_subsidy_deduction = $154.70
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Tramo_6:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Tramo_6:
  # Límite 90.000,00 (22,50 %): cuota 15.877,61 - 549,45 = 15.328,16 sobre
  # 90.000,00 da 0,1703. 1.000,00 x 0,1703 = 170,300000 -> $170.30.
  definition result.subsidy_integrated_in_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1703
  assertion result.als_subsidy_deduction = $170.30
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Tramo_7:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Tramo_7:
  # Límite 175.000,00 (25,00 %): cuota 37.127,61 - 549,45 = 36.578,16 sobre
  # 175.000,00 da 0,2090. 1.000,00 x 0,2090 = 209,000000 -> $209.00.
  definition result.subsidy_integrated_in_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.2090
  assertion result.als_subsidy_deduction = $209.00
```

### 3.3 El medio céntimo exacto: redondear, no truncar (§1.2)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Medio_Centimo_Bajo:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Medio_Centimo_Bajo:
  # u - 0,01 del medio céntimo con tipo 0,0459: u = 50,00 porque
  # 0,005 / 0,0459 = 0,108932... y 50,00 x 0,0459 = 2,295000 es la primera
  # fracción exacta de medio céntimo. 49,99 x 0,0459 = 2,294541 -> $2.29.
  definition result.subsidy_integrated_in_general_base equals $49.99
  definition result.regional_general_average_tax_rate equals Present content 0.0459
  assertion result.als_subsidy_deduction = $2.29
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Medio_Centimo:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Medio_Centimo:
  # Medio céntimo exacto: 50,00 x 0,0459 = 2,295000. `money` redondea la mitad
  # alejándose de cero -> $2.30. Truncar daría $2.29, que es el caso anterior.
  definition result.subsidy_integrated_in_general_base equals $50.00
  definition result.regional_general_average_tax_rate equals Present content 0.0459
  assertion result.als_subsidy_deduction = $2.30
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Medio_Centimo_Alto:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Medio_Centimo_Alto:
  # u + 0,01: 50,01 x 0,0459 = 2,295459 -> $2.30. El céntimo siguiente al medio
  # no cambia el resultado esperado.
  definition result.subsidy_integrated_in_general_base equals $50.01
  definition result.regional_general_average_tax_rate equals Present content 0.0459
  assertion result.als_subsidy_deduction = $2.30
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Medio_Centimo_Tramo_3:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Medio_Centimo_Tramo_3:
  # El mismo medio céntimo con otro tipo de los que produce el art. 2:
  # 50,00 x 0,1013 = 5,065000 -> $5.07. El redondeo no depende del tramo.
  definition result.subsidy_integrated_in_general_base equals $50.00
  definition result.regional_general_average_tax_rate equals Present content 0.1013
  assertion result.als_subsidy_deduction = $5.07
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Medio_Centimo_Grande:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Medio_Centimo_Grande:
  # Medio céntimo exacto con un importe de cinco cifras y el tipo del tramo de
  # 90.000,00: 18.450,00 x 0,1703 = 3.142,035000 -> $3,142.04 (truncar daría
  # $3,142.03).
  definition result.subsidy_integrated_in_general_base equals $18,450.00
  definition result.regional_general_average_tax_rate equals Present content 0.1703
  assertion result.als_subsidy_deduction = $3,142.04
```

### 3.4 Productos con fracción no exacta: un solo redondeo al céntimo

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Fraccion_Baja:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Fraccion_Baja:
  # 999,99 x 0,1360 = 135,998640 -> $136.00: la fracción está por debajo del
  # medio céntimo del céntimo superior y aun así redondea hacia arriba.
  definition result.subsidy_integrated_in_general_base equals $999.99
  definition result.regional_general_average_tax_rate equals Present content 0.1360
  assertion result.als_subsidy_deduction = $136.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Fraccion_Alta:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Fraccion_Alta:
  # 1.000,01 x 0,1360 = 136,001360 -> $136.00: el céntimo de más en la base no
  # mueve la deducción porque su producto no llega a medio céntimo.
  definition result.subsidy_integrated_in_general_base equals $1,000.01
  definition result.regional_general_average_tax_rate equals Present content 0.1360
  assertion result.als_subsidy_deduction = $136.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Fraccion_No_Exacta:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Fraccion_No_Exacta:
  # 2.345,67 x 0,0679 = 159,270993 -> $159.27 (la cuarta cifra decimal es 9, no
  # hay empate). Redondeo al céntimo más próximo de un producto con seis
  # decimales.
  definition result.subsidy_integrated_in_general_base equals $2,345.67
  definition result.regional_general_average_tax_rate equals Present content 0.0679
  assertion result.als_subsidy_deduction = $159.27
```

### 3.5 Sin tope: el artículo no fija importe máximo

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Sin_Tope:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Sin_Tope:
  # El art. 14 quaterdecies no fija máximo, ni porcentaje, ni edad, y el
  # boundary_thresholds del ticket no tiene ningún importe de este artículo:
  # 60.000,00 x 0,1547 = 9.282,000000 -> $9,282.00. Cualquier tope inventado
  # (1.000, 1.500 o el que sea de los que usa el artículo 14 en otros apartados)
  # recortaría este caso.
  definition result.subsidy_integrated_in_general_base equals $60,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1547
  assertion result.als_subsidy_deduction = $9,282.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Sin_Tope_Grande:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Sin_Tope_Grande:
  # Segundo caso sin tope, en el tramo más alto: 75.000,00 x 0,2090 =
  # 15.675,000000 -> $15,675.00.
  definition result.subsidy_integrated_in_general_base equals $75,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.2090
  assertion result.als_subsidy_deduction = $15,675.00
```

### 3.6 Tipo cero y tipo ausente (`zero_divisor` del tipo medio)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Tipo_Cero:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Tipo_Cero:
  # zero_divisor, primera evidencia: el denominador del tipo medio (la base
  # liquidable general del art. 74.2) es todo mínimo autonómico, así que la
  # cuota es 0,00 y el cociente 0,0000 (base 6.105,00 en §2). 1.000,00 x 0,0 =
  # 0,00 -> $0.00, sin división por cero y sin importe inventado.
  definition result.subsidy_integrated_in_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.0000
  assertion result.als_subsidy_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Tipo_Cero_Grande:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Tipo_Cero_Grande:
  # El tipo 0,0000 no recorta a un máximo: anula. Una subvención grande con una
  # base liquidable general enteramente mínima no genera deducción:
  # 50.000,00 x 0,0 = 0,00 -> $0.00.
  definition result.subsidy_integrated_in_general_base equals $50,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.0000
  assertion result.als_subsidy_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Tipo_Absente:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Tipo_Absente:
  # zero_divisor, segunda evidencia: la base liquidable general es cero, el tipo
  # medio no existe y `Asturias_scale` devuelve Absent (ADR 003 §3.e.4). La
  # subvención sí se integró, pero no hay cuota que devolver: $0.00, nunca un
  # error ni un importe negativo (§1.4).
  definition result.subsidy_integrated_in_general_base equals $50,000.00
  definition result.regional_general_average_tax_rate equals Absent
  assertion result.als_subsidy_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Tipo_Absente_Sin_Subvencion:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Tipo_Absente_Sin_Subvencion:
  # Las dos ausencias a la vez: sin importe y sin tipo. Las dos ramas del
  # `match` de `applicable_rate` tienen que dar $0.00, también la de Absent.
  definition result.subsidy_integrated_in_general_base equals $0.00
  definition result.regional_general_average_tax_rate equals Absent
  assertion result.als_subsidy_deduction = $0.00
```

### 3.7 `negative_money`: suelo en `$0.00` (§1.5)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Subvencion_Negativa:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Subvencion_Negativa:
  # negative_money: importe negativo literal, dato fuera de dominio del llamador
  # (ADR 003 §4.4). -1.000,00 x 0,1360 = -136,000000 -> el producto es negativo y
  # la salida se acota en $0.00; sin suelo el módulo devolvería -$136.00.
  definition result.subsidy_integrated_in_general_base equals -$1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1360
  assertion result.als_subsidy_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Ela_Subvencion_Negativa_Un_Centimo:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasAlsSubsidyDeduction
scope Test_Oracle_Asturias_W2AS16_Ela_Subvencion_Negativa_Un_Centimo:
  # El negativo más pequeño en `money`: -0,01 x 0,1013 = -0,001013, que redondea
  # a cero; el suelo lo deja en $0.00 y nunca en -$0.00.
  definition result.subsidy_integrated_in_general_base equals -$0.01
  definition result.regional_general_average_tax_rate equals Present content 0.1013
  assertion result.als_subsidy_deduction = $0.00
```

## 4. Art. 14 novodecies.5 — el umbral de la base imponible

Base imponible = `general_tax_base + savings_tax_base` (§1.7). Umbrales del ticket:
`$35,000.00` en individual y `$45,000.00` en conjunta. Casos comunes: un miembro diagnosticado y un
contribuyente con derecho, para que lo único que decida sea el umbral.

### 4.1 Umbral individual `$35,000.00`: `u − 0,01`, `u`, `u + 0,01`

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Individual_Bajo:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Individual_Bajo:
  # u - 0,01: 20.000,00 + 14.999,99 = 34.999,99, que no es superior a 35.000,00
  # -> derecho y 100,00 x 1 ÷ 1 = $100.00.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $14,999.99
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Individual_Exacto:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Individual_Exacto:
  # u: 20.000,00 + 15.000,00 = 35.000,00. «No resulte superior a» es una
  # desigualdad no estricta: el umbral entra -> $100.00.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Individual_Menos_Un_Centimo:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Individual_Menos_Un_Centimo:
  # u - 0,01 con toda la base en la parte general: 34.999,99 + 0,00 =
  # 34.999,99 -> $100.00. Es el punto de frontera literal del umbral del
  # apartado 5, sin repartir la base entre las dos columnas.
  definition result.general_tax_base equals $34,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Individual_Exacto_General:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Individual_Exacto_General:
  # u con toda la base en la parte general: 35.000,00 + 0,00 = 35.000,00, justo
  # en el umbral, que entra por no ser una desigualdad estricta -> $100.00.
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Individual_Alto:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Individual_Alto:
  # u + 0,01: 20.000,00 + 15.000,01 = 35.000,01, superior al umbral -> $0.00,
  # aunque haya un miembro diagnosticado y un solo contribuyente.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $15,000.01
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Solo_General:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Solo_General:
  # Toda la base en la parte general: 35.000,01 + 0,00 = 35.000,01 -> $0.00. El
  # umbral se mide sobre la suma, también cuando la del ahorro es cero.
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Solo_Ahorro:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Solo_Ahorro:
  # Y toda la base en la parte del ahorro: 0,00 + 35.000,01 = 35.000,01 ->
  # $0.00. Un módulo que solo mirase `general_tax_base` daría $100.00 aquí
  # (0,00 no es superior a 35.000,00).
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $35,000.01
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Base_Cero:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Base_Cero:
  # Frontera inferior de la base (AGENTS.md §3): 0,00 + 0,00 = 0,00 no es
  # superior a 35.000,00, así que hay derecho y la deducción no depende de la
  # base: 100,00 x 1 ÷ 1 = $100.00.
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $100.00
```

### 4.2 El umbral individual no se aplica a la conjunta

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Individual_Sobre_El_Umbral:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Individual_Sobre_El_Umbral:
  # La misma base de 40.000,00 (30.000,00 + 10.000,00) en individual: supera los
  # 35.000,00 -> $0.00. El caso gemelo de §4.3 la da en conjunta y sí deduce: el
  # modo de tributación decide qué umbral se aplica.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $0.00
```

### 4.3 Umbral conjunto `$45,000.00`: `u − 0,01`, `u`, `u + 0,01`

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Conjunta_Menos_Un_Centimo:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Conjunta_Menos_Un_Centimo:
  # u - 0,01 del umbral conjunto con toda la base en la parte general:
  # 44.999,99 + 0,00 = 44.999,99 -> $100.00.
  definition result.general_tax_base equals $44,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Conjunta_Exacto_General:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Conjunta_Exacto_General:
  # u del umbral conjunto con toda la base en la parte general:
  # 45.000,00 + 0,00 = 45.000,00, en el límite -> $100.00.
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Conjunta_Alto_General:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Conjunta_Alto_General:
  # u + 0,01 del umbral conjunto con toda la base en la parte general:
  # 45.000,01 + 0,00 = 45.000,01 -> $0.00. En individual esta misma base
  # también quedaría fuera, pero por el otro umbral (§4.2).
  definition result.general_tax_base equals $45,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Conjunta_Bajo:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Conjunta_Bajo:
  # u - 0,01 en conjunta: 25.000,00 + 19.999,99 = 44.999,99 -> $100.00.
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $19,999.99
  definition result.filing_mode equals Joint
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Conjunta_Exacto:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Conjunta_Exacto:
  # u: 25.000,00 + 20.000,00 = 45.000,00, en el límite -> $100.00.
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Joint
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Conjunta_Alto:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Umbral_Conjunta_Alto:
  # u + 0,01: 25.000,00 + 20.000,01 = 45.000,01 -> $0.00.
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $20,000.01
  definition result.filing_mode equals Joint
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Conjunta_Sobre_El_Individual:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Conjunta_Sobre_El_Individual:
  # 40.000,00 en conjunta: por encima de los 35.000,00 del individual y por
  # debajo de los 45.000,00 del conjunto, así que hay derecho. Con dos miembros
  # diagnosticados: 100,00 x 2 ÷ 1 = $200.00. Es el caso gemelo de §4.2.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.celiac_family_members equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $200.00
```

## 5. Art. 14 novodecies.1 — 100 euros por cada miembro diagnosticado

Base imponible 20.000,00 + 1.000,00 = 21.000,00, dentro del umbral individual en todos los casos.

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Sin_Miembros:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Sin_Miembros:
  # Ningún miembro diagnosticado: 100,00 x 0 ÷ 1 = $0.00. El derecho existe
  # (la base está dentro del umbral) pero no hay importe que deducir.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Un_Miembro:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Un_Miembro:
  # Un miembro: 100,00 x 1 ÷ 1 = $100.00. Fija el importe fijo del apartado 1.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Dos_Miembros:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Dos_Miembros:
  # Dos miembros: 100,00 x 2 ÷ 1 = $200.00. El importe es por persona, no por
  # declaración.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Tres_Miembros:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Tres_Miembros:
  # Tres miembros: 100,00 x 3 ÷ 1 = $300.00.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 3
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Cinco_Miembros:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Cinco_Miembros:
  # Cinco miembros: 100,00 x 5 ÷ 1 = $500.00. No hay máximo legal en el
  # apartado 1: cualquier tope por declaración recortaría este caso.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Ocho_Miembros:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Ocho_Miembros:
  # Ocho miembros: 100,00 x 8 ÷ 1 = $800.00.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 8
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $800.00
```

## 6. Art. 14 novodecies.3 — prorrateo por partes iguales

`100 × miembros ÷ contribuyentes`, arrastrado en `decimal` y convertido a `money` una sola vez
(§1.9). Todos con base imponible 20.000,00 + 1.000,00 = 21.000,00, dentro del umbral.

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Reparto_Dos:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Reparto_Dos:
  # Un miembro y dos contribuyentes con derecho: 100,00 x 1 ÷ 2 = 50,00 -> $50.00.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.celiac_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Reparto_Tres:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Reparto_Tres:
  # Un miembro y tres contribuyentes: 100,00 ÷ 3 = 33,3333… -> $33.33.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.celiac_deduction = $33.33
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Reparto_Dos_De_Tres:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Reparto_Dos_De_Tres:
  # Dos miembros y tres contribuyentes: 200,00 ÷ 3 = 66,6666… -> $66.67. Es el
  # caso que separa el reparto correcto del atajo de redondear primero la cuota
  # unitaria (100,00 ÷ 3 = 33,33 y 33,33 x 2 = 66,66) o la fracción de reparto a
  # cuatro decimales (200,00 x 0,3333 = 66,66): las dos darían $66.66.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 2
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.celiac_deduction = $66.67
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Reparto_Tres_De_Siete:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Reparto_Tres_De_Siete:
  # Tres miembros y siete contribuyentes: 300,00 ÷ 7 = 42,857142… -> $42.86. La
  # fracción de reparto pre-redondeada a 0,1429 daría 300,00 x 0,1429 = 42,87 y
  # la suma de las siete partes superaría el importe máximo del apartado 1.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 3
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.celiac_deduction = $42.86
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Reparto_Cuatro:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Reparto_Cuatro:
  # Dos miembros y cuatro contribuyentes: 200,00 ÷ 4 = 50,00 -> $50.00.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 2
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.celiac_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Reparto_Seis:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Reparto_Seis:
  # Un miembro y seis contribuyentes: 100,00 ÷ 6 = 16,6666… -> $16.67.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 6
  assertion result.celiac_deduction = $16.67
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Reparto_Siete:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Reparto_Siete:
  # Un miembro y siete contribuyentes: 100,00 ÷ 7 = 14,285714… -> $14.29.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.celiac_deduction = $14.29
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Reparto_Ocho:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Reparto_Ocho:
  # Un miembro y ocho contribuyentes: 100,00 ÷ 8 = 12,50 exacto -> $12.50.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 8
  assertion result.celiac_deduction = $12.50
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Reparto_Cinco_De_Seis:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Reparto_Cinco_De_Seis:
  # Cinco miembros y seis contribuyentes: 500,00 ÷ 6 = 83,3333… -> $83.33.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 5
  definition result.taxpayers_sharing_deduction equals 6
  assertion result.celiac_deduction = $83.33
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Reparto_Iguales:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Reparto_Iguales:
  # Cuatro miembros y cuatro contribuyentes: 400,00 ÷ 4 = 100,00 -> $100.00.
  # Con el reparto igualado a la unidad el importe es el del apartado 1 y no
  # aparece ninguna fracción.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 4
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.celiac_deduction = $100.00
```

### 6.5 `zero_divisor`: el divisor de reparto a cero

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Divisor_Cero:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Divisor_Cero:
  # zero_divisor: el divisor de reparto a 0 no puede lanzar una división por cero
  # (ADR 003 §3.e.2 y la chuleta del ticket, `Integer.max of (n, 1)`). Con
  # max(0, 1) = 1: 100,00 x 1 ÷ 1 = $100.00.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.celiac_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Divisor_Cero_Dos_Miembros:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Divisor_Cero_Dos_Miembros:
  # divisor 0 con dos miembros: 100,00 x 2 ÷ max(0, 1) = $200.00. El zero_divisor
  # no puede recortar el importe del apartado 1.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 2
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.celiac_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Divisor_Cero_Sin_Miembros:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Divisor_Cero_Sin_Miembros:
  # Los dos factores a cero: 100,00 x 0 ÷ max(0, 1) = 0,00 -> $0.00. Ni división
  # por cero ni importe inventado.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.celiac_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Divisor_Negativo:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Divisor_Negativo:
  # Un divisor negativo es un dato fuera de dominio (ADR 003 §4.4) y tampoco
  # puede invertir el signo de la deducción: max(-3, 1) = 1, así que
  # 100,00 ÷ 1 = $100.00 y no -$33.33.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals -3
  assertion result.celiac_deduction = $100.00
```

### 6.6 `negative_money`: miembros negativos y base negativa

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Miembros_Negativos:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Miembros_Negativos:
  # negative_money (dato fuera de dominio, ADR 003 §4.4): 100,00 x (−2) ÷ 1 =
  # −200,00 -> suelo de $0.00 (ADR 003 §4.1). Sin suelo el módulo devolvería
  # -$200.00 y la deducción sumaría a la cuota.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals -2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Miembros_Negativos_Reparto:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Miembros_Negativos_Reparto:
  # Miembros negativos con reparto: 100,00 x (−1) ÷ 3 = −33,3333…, que `money`
  # redondea alejándose de cero a −33,33 y el suelo lleva a $0.00.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals -1
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.celiac_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Base_Negativa:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Base_Negativa:
  # negative_money en la base: -1.000,00 + 0,00 = -1.000,00. El apartado 5 solo
  # exige que la base no sea superior a 35.000,00, y -1.000,00 no lo es, así que
  # el llamador tiene derecho a los 100,00 euros del apartado 1 -> $100.00. Es
  # la lectura literal de la única condición del texto: el módulo no puede
  # inventar una segunda condición de no negatividad que el artículo no tiene
  # (AGENTS.md §1.1). Se anota como duda en el cierre: la base imponible no es
  # negativa en la práctica y la spec no fija el dominio de esta entrada.
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $100.00
```

## 7. Precedencia del apartado 5 sobre los apartados 1 y 3 (§1.10)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Limite_Anula_Ocho_Miembros:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Limite_Anula_Ocho_Miembros:
  # Base imponible 40.000,00 en individual: superior a 35.000,00. Ocho miembros
  # diagnosticados y un solo contribuyente no salvan la deducción ->
  # 100,00 x 8 = 800,00, pero «sólo tendrán derecho» -> $0.00.
  definition result.general_tax_base equals $38,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 8
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Limite_Anula_Reparto:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Limite_Anula_Reparto:
  # Tampoco el reparto del apartado 3 crea un derecho que el 5 niega: base
  # imponible 40.000,00 en individual, dos miembros y tres contribuyentes ->
  # $0.00 y no $66.67.
  definition result.general_tax_base equals $38,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 2
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.celiac_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Limite_Cumplido_Con_Reparto:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Limite_Cumplido_Con_Reparto:
  # La otra rama, justo en el umbral: 20.000,00 + 15.000,00 = 35.000,00 y el
  # reparto sí se aplica. 100,00 x 2 ÷ 3 = 66,6666… -> $66.67. El umbral no
  # anula el reparto cuando se cumple.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Individual
  definition result.celiac_family_members equals 2
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.celiac_deduction = $66.67
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS16_Celiac_Limite_Conjunta_Cumplido_Con_Reparto:
  output result scope Asturias_subsidy_and_celiac_deductions.AsturiasCeliacDeduction
scope Test_Oracle_Asturias_W2AS16_Celiac_Limite_Conjunta_Cumplido_Con_Reparto:
  # El 5 y el 3 a la vez en conjunta: base imponible 45.000,00 (el umbral del
  # modo conjunto), tres miembros y dos contribuyentes ->
  # 100,00 x 3 ÷ 2 = 150,00 -> $150.00.
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Joint
  definition result.celiac_family_members equals 3
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.celiac_deduction = $150.00
```

## 8. Resumen de los valores esperados y de su aritmética

| Artículo | Regla | Casos | Valores límite que fija |
| :--- | :--- | :--- | :--- |
| 14 quaterdecies | `max($0, redondeo(subvención × tipo medio))` | §3.1 a §3.7 | `$0,00` → 0; `$0,01` × 0,0459 → 0; `50,00` × 0,0459 → 2,30 (mitad al alza, no 2,29); `18.450,00` × 0,1703 → 3.142,04; `999,99` × 0,1360 → 136,00; tipo `0.0000` → 0; tipo `Absent` → 0; `-$1.000,00` → 0 |
| 14 quaterdecies (tramos) | tipo medio = `(escala(base) − 549,45) ÷ base` | §3.2 | 0,0459 / 0,0679 / 0,1013 / 0,1360 / 0,1547 / 0,1703 / 0,2090 en los siete límites del art. 2; `20.000,00` → `2.072,35` frente a `2.072,36` del acumulado |
| 14 novodecies.5 (individual) | `general + ahorro <= $35,000.00` | §4.1, §4.2, §7 | `34.999,99` → 100,00; `35.000,00` → 100,00; `35.000,01` → 0,00; `40.000,00` en individual → 0,00 |
| 14 novodecies.5 (conjunta) | `general + ahorro <= $45,000.00` | §4.3, §7 | `44.999,99` → 100,00; `45.000,00` → 100,00; `45.000,01` → 0,00; `40.000,00` en conjunta → 200,00 |
| 14 novodecies.1 | `100,00 × miembros ÷ max(contribuyentes, 1)` | §5, §6 | 0 a 8 miembros (100,00 por persona, sin tope); 1 a 8 contribuyentes; divisor `0` y `−3`; miembros `−2` y `−1` |
| 14 novodecies.3 | reparto por partes iguales con una sola conversión a `money` | §6 | `200 ÷ 3` → 66,67 (no 66,66); `300 ÷ 7` → 42,86 (no 42,87) |

Ningún caso depende de la escala autonómica como *scope*: los siete tipos de §3.2 se toman de la
tabla del art. 2 tal como los publica `W2-AS-01`, y la coherencia completa de la escala —con su
divergencia de un céntimo desde `70.000,00` que el ADR 007 §5 resuelve a favor del cálculo por
tramos— se prueba en `test_asturias_scale_oracle.catala_en.md`.
