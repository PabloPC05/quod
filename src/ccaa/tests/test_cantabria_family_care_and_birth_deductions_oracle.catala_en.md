> Using Cantabria_family_care_and_birth_deductions

# Tests (Oracle) — W2-CB-04 Deducción por cuidado de familiares y deducción por nacimiento o adopción de hijos (arts. 2.2 y 2.10)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §2 y §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el
hallazgo es que la implementación o la especificación congelada no reproducen el BOE, y se escala con
el cierre JSON del ticket, no se ajusta el caso.

Texto fijado: `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (BOCT-c-2008-90028, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), art. 2.2 (líneas 136-145) y art. 2.10 (líneas 250-257).
La interfaz que se prueba es la `catala-metadata` congelada por el Planner (huella
`de433e601c860976dfb1f04f50f1cebe21113beef67fc2a580528a50a2d98994`):

- `CantabriaFamilyCareDeduction`: `descendants_under_three content integer`,
  `ascendants_over_seventy content integer`,
  `relatives_with_disability_at_least_65 content integer`,
  `internal family_members_count content integer`, `output family_care_deduction content money`.
- `CantabriaBirthOrAdoption` (estructura): `child_with_disability_at_least_33 content boolean`.
- `CantabriaBirthOrAdoptionDeduction`: `children content list of CantabriaBirthOrAdoption`,
  `prorated_share content decimal`, `internal deduction_amount content decimal`,
  `output birth_or_adoption_deduction content money`.

## 0. Texto de los dos preceptos (cita literal)

**Art. 2.2, párrafos primero a quinto:**

```text
2\. Por cuidado de familiares.

El contribuyente podrá deducir 100 euros por cada descendiente menor de tres años, por cada ascendiente mayor de setenta, y por cada ascendiente, descendiente, cónyuge o hermano con discapacidad física, psíquica o sensorial que tenga un grado de discapacidad igual o superior al 65 por ciento de acuerdo con el baremo a que se refiere el artículo 367 del texto refundido de la Ley General de la Seguridad Social, aprobado por Real Decreto Legislativo 8/2015, de 30 de octubre. Se tendrá derecho a la deducción, aunque el parentesco lo sea por afinidad. Para dar lugar a la deducción, el descendiente, ascendiente o familiar con discapacidad deberá, además, reunir los siguientes requisitos:

a) Convivir más de ciento ochenta y tres días del año natural con el contribuyente. Se exceptúa del cumplimiento de este requisito a los menores de tres años.

b) No tener rentas brutas anuales superiores a 6.000 euros. En los supuestos de discapacidad el límite será de 1,5 veces el IPREM.

Esta deducción será incompatible con la de los hijos a los que sea aplicable la deducción por nacimiento o adopción de hijo, prevista en el apartado 10. En ningún caso existirá esta incompatibilidad para los ascendientes mayores de setenta años o para ascendientes, descendientes, cónyuge o hermanos con el grado de discapacidad regulado en el primer párrafo de este apartado.
```

**Art. 2.10, párrafos primero a tercero:**

```text
10\. Deducción por nacimiento o adopción de hijos.

El contribuyente se podrá deducir 1.400 euros por nacimiento o adopción de hijos, en el ejercicio en que se produzca y los dos siguientes, prorrateándose por mitad a cada progenitor o adoptante en caso de declaración individual. Esta deducción será aplicable a los nacimientos y adopciones que se produzcan desde el 1 de enero de 2024.

La deducción se incrementará hasta 1.600 euros en el caso del nacimiento o la adopción de un hijo con un grado de discapacidad igual o superior al 33 %.

Esta deducción será compatible con la regulada por el Estado.
```

## 1. Reglas de traducción aplicadas

| Fórmula del BOE | Operador / cálculo | Fuente |
| :--- | :--- | :--- |
| «100 euros por cada descendiente menor de tres años, por cada ascendiente mayor de setenta, y por cada … con discapacidad … igual o superior al 65 por ciento» (art. 2.2) | `100 × (menores_de_tres + mayores_de_setenta + con_discapacidad_65)` — tres sumandos de 100 euros cada uno | lectura literal de la enumeración acumulativa («por cada …, por cada …, y por cada …») |
| «Se tendrá derecho a la deducción, aunque el parentesco lo sea por afinidad» (art. 2.2) | no introduce condición adicional: el parentesco por afinidad computa igual | lectura literal |
| «menor de tres años» (art. 2.2) | umbral de edad `< 3` años cumplidos | ADR 003 §1.1, fila «menor de N años»; la frontera del contador es `1` frente a `0` |
| «mayor de setenta» (art. 2.2) | umbral de edad `> 70`, esto es `>= 71` años cumplidos | ADR 003 §1.1, fila «mayor de N años» (`completed_age >= N`), y ADR 002 para el cómputo por años cumplidos |
| «igual o superior al 65 por ciento» y «igual o superior al 33 %» | el grado exacto entra; el contador ya viene resuelto y el 33 % llega como `boolean` | ADR 003 §1.1, fila «igual o superior a U» |
| «Convivir más de ciento ochenta y tres días» y «no … superiores a 6.000 euros … 1,5 veces el IPREM» (art. 2.2.a y b) | requisitos del supuesto: el contador llega **neto** de quien no los cumple (precondición del llamador) | ADR 003 §4.2 y §4.4; `docs/wave2_backlog/cantabria.json`, `notes` |
| «1.400 euros por nacimiento o adopción de hijos» (art. 2.10) | `1.400,00` por cada hijo de la lista | lectura literal |
| «se incrementará hasta 1.600 euros» (art. 2.10) | el importe por hijo **pasa a** `1.600,00`; no se suma a los 1.400 | lectura literal de «hasta» como techo de la cuantía |
| «prorrateándose por mitad … en caso de declaración individual» (art. 2.10) | `importe × prorated_share`, con la fracción acotada en `[0, 1]` | ADR 003 §3.e.2 y §4.1 |
| Redondeo | la suma por hijo se arrastra en `decimal`, se multiplica por la fracción y se convierte a `money` **una sola vez**, al céntimo más próximo y mitad al alza | ADR 003 §3.c.1 y §3.d.1 |
| Suelo de la deducción | toda deducción en cuota se acota en `$0`, y el suelo se aplica a **cada sumando** por separado | ADR 003 §4.1 (regla de las deducciones de la Oleada 2) |

### 1.1 Lo que este ticket no tiene

1. **No hay escala.** Ni el art. 2.2 ni el art. 2.10 traen tramos, tipos ni columna «cuota íntegra»:
   son cuantías fijas de 100, 1.400 y 1.600 euros. La comprobación de la columna «cuota íntegra» del
   cuadro del BOE (ADR 003 §1.2) **no se aplica** aquí, y en su lugar se comprueban las fronteras de
   los contadores y de la fracción de reparto y el cierre exacto de cada cuantía.
2. **No hay `label` ni `exception`.** La `catala-metadata` congelada no publica ninguno: la
   incompatibilidad del párrafo cuarto del art. 2.2 con la deducción del apartado 10 la resuelve el
   llamador antes de contar (§5), de modo que no hay cadena de excepciones que probar dentro del
   scope.
3. **No hay fechas ni importes comparados con umbral.** Ninguna entrada es `date` ni un importe que
   se compare con un umbral: los requisitos de 183 días, 6.000 euros, 1,5 veces el IPREM, tres años,
   setenta años y 65 % llegan ya resueltos (contadores y `boolean`). Las fronteras que el scope sí
   puede probar son las de los **contadores** (`0`, `1`, `2`, `5`) y las de la **fracción de reparto**
   (`-0,5`, `0`, `0,5`, `1`, `1,5`). Lo que queda fuera del alcance del scope se registra como duda
   en `docs/ticket_reports/W2-CB-04__oracle.json`, no se inventa como aserción.

## 2. Aritmética a mano

### 2.1 Art. 2.2 — la suma de tres contadores a 100 euros

| Caso | Menores de tres | Mayores de setenta | Discapacidad ≥ 65 % | Cálculo | Deducción |
| :--- | ---: | ---: | ---: | :--- | ---: |
| §3.1 | 0 | 0 | 0 | `100 × 0` | `0,00` |
| §3.2 | 1 | 0 | 0 | `100 × 1` | `100,00` |
| §3.3 | 2 | 0 | 0 | `100 × 2` | `200,00` |
| §3.4 | 0 | 1 | 0 | `100 × 1` | `100,00` |
| §3.5 | 0 | 0 | 1 | `100 × 1` | `100,00` |
| §3.6 | 2 | 1 | 1 | `100 × (2 + 1 + 1) = 100 × 4` | `400,00` |
| §3.7 | 1 | 0 | 1 | `100 × (1 + 0 + 1) = 100 × 2` | `200,00` |
| §3.8 | 5 | 3 | 2 | `100 × (5 + 3 + 2) = 100 × 10` | `1.000,00` |
| §4.1 | −1 | 0 | 0 | `100 × (−1)` acotado en `$0` | `0,00` |
| §4.2 | −1 | 2 | 0 | sumandos `−100` → `$0`; `+200` → `200,00` | `200,00` |

El caso §3.7 es el del Manual de Renta 2025 que recoge la propia spec: un descendiente menor de tres
años con grado ≥ 65 % genera «100 euros por descendiente y otros 100 euros por discapacidad», es
decir, computa en los dos contadores y produce `200,00`, no `100,00`.

### 2.2 Art. 2.10 — cuantía por hijo, fracción una sola vez y redondeo final

| Caso | Hijos (discapacidad ≥ 33 %) | Suma exacta | `prorated_share` | Producto exacto | Redondeo final |
| :--- | :--- | ---: | ---: | ---: | ---: |
| §5.1 | lista vacía | `0` | `1` | `0` | `0,00` |
| §5.2 | `[no]` | `1.400` | `1` | `1.400` | `1.400,00` |
| §5.3 | `[sí]` | `1.600` | `1` | `1.600` | `1.600,00` |
| §5.4 | `[no, sí]` | `1.400 + 1.600 = 3.000` | `1` | `3.000` | `3.000,00` |
| §5.5 | `[no, no, no]` | `1.400 × 3 = 4.200` | `1` | `4.200` | `4.200,00` |
| §5.6 | `[no, no, sí]` | `1.400 × 2 + 1.600 = 4.400` | `1` | `4.400` | `4.400,00` |
| §6.1 | `[no]` | `1.400` | `0,5` | `700` | `700,00` |
| §6.2 | `[no, sí]` | `3.000` | `0,5` | `1.500` | `1.500,00` |
| §7.1 | `[no]` | `1.400` | `0` | `0` | `0,00` |
| §7.2 | `[no]` | `1.400` | `−0,5` → acotada a `0` | `0` | `0,00` |
| §7.3 | `[no]` | `1.400` | `1,5` → acotada a `1` | `1.400` | `1.400,00` |
| §8.1 | `[no, no]` | `2.800` | `0,333333` | `933,3324` | `933,33` |
| §8.2 | `[no, sí]` | `3.000` | `0,333335` | `1.000,005` | `1.000,01` |

Los tres casos que discriminan el cálculo son §5.3, §8.1 y §8.2:

- **§5.3** fija que «se incrementará hasta 1.600 euros» es una sustitución de la cuantía: `1.600,00`.
  Un modelo que sumara el incremento daría `3.000,00`, y uno que ignorara el incremento, `1.400,00`.
- **§8.1** fija el **redondeo único** en la lista, no por hijo: `2.800 × 0,333333 = 933,3324 → 933,33`.
  Redondeando hijo a hijo saldría `466,67 + 466,67 = 933,34`, que es el resultado que el ADR 003
  §3.c.1 prohíbe.
- **§8.2** fija el lado del empate al medio céntimo: `3.000 × 0,333335 = 1.000,005 → 1.000,01` (mitad
  al alza, ADR 003 §3.d). Truncar daría `1.000,00`.

## 3. Art. 2.2 — contadores y suma de las tres cuantías

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Care_No_Family_Members:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_Oracle_Cantabria_W2CB04_Care_No_Family_Members:
  # Art. 2.2: sin ningún familiar que cumpla los supuestos no hay «por cada» que retribuir.
  # Cálculo: 100 × (0 + 0 + 0) = 0,00.
  definition result.descendants_under_three equals 0
  definition result.ascendants_over_seventy equals 0
  definition result.relatives_with_disability_at_least_65 equals 0
  assertion result.family_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Care_One_Descendant_Under_Three:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_Oracle_Cantabria_W2CB04_Care_One_Descendant_Under_Three:
  # Art. 2.2: «100 euros por cada descendiente menor de tres años». Frontera del contador en 1
  # (u del «menor de tres»: un descendiente que ya ha cumplido tres años no computa).
  # Cálculo: 100 × 1 = 100,00.
  definition result.descendants_under_three equals 1
  definition result.ascendants_over_seventy equals 0
  definition result.relatives_with_disability_at_least_65 equals 0
  assertion result.family_care_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Care_Two_Descendants_Under_Three:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_Oracle_Cantabria_W2CB04_Care_Two_Descendants_Under_Three:
  # Art. 2.2: la cuantía es por cada descendiente, y tampoco se exceptúa a ninguno de los dos
  # (la letra a) exime de los 183 días a los menores de tres años, no de la deducción).
  # Cálculo: 100 × 2 = 200,00.
  definition result.descendants_under_three equals 2
  definition result.ascendants_over_seventy equals 0
  definition result.relatives_with_disability_at_least_65 equals 0
  assertion result.family_care_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Care_One_Ascendant_Over_Seventy:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_Oracle_Cantabria_W2CB04_Care_One_Ascendant_Over_Seventy:
  # Art. 2.2: «por cada ascendiente mayor de setenta». ADR 003 §1.1 («mayor de N años» =
  # `completed_age >= N`): el ascendiente de exactamente setenta años no entra, el de setenta y
  # uno sí; el contador llega ya resuelto por el llamador con 1.
  # Cálculo: 100 × 1 = 100,00.
  definition result.descendants_under_three equals 0
  definition result.ascendants_over_seventy equals 1
  definition result.relatives_with_disability_at_least_65 equals 0
  assertion result.family_care_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Care_One_Relative_With_Disability_At_Least_65:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_Oracle_Cantabria_W2CB04_Care_One_Relative_With_Disability_At_Least_65:
  # Art. 2.2: «por cada … con discapacidad física, psíquica o sensorial que tenga un grado de
  # discapacidad igual o superior al 65 por ciento» (el 65 % exacto entra, ADR 003 §1.1) y «Se
  # tendrá derecho a la deducción, aunque el parentesco lo sea por afinidad».
  # Cálculo: 100 × 1 = 100,00.
  definition result.descendants_under_three equals 0
  definition result.ascendants_over_seventy equals 0
  definition result.relatives_with_disability_at_least_65 equals 1
  assertion result.family_care_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Care_Three_Counters_Summed:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_Oracle_Cantabria_W2CB04_Care_Three_Counters_Summed:
  # Art. 2.2: la enumeración es acumulativa («por cada …, por cada …, y por cada …»), de modo que
  # los tres contadores se suman y cada uno vale 100 euros.
  # Cálculo: 100 × (2 + 1 + 1) = 400,00.
  definition result.descendants_under_three equals 2
  definition result.ascendants_over_seventy equals 1
  definition result.relatives_with_disability_at_least_65 equals 1
  assertion result.family_care_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Care_Under_Three_With_Disability_Counts_Twice:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_Oracle_Cantabria_W2CB04_Care_Under_Three_With_Disability_Counts_Twice:
  # Art. 2.2 con el Manual de Renta 2025 que cita la spec congelada: un descendiente menor de tres
  # años con grado ≥ 65 % «procederá aplicar una deducción de 100 euros por descendiente y otros
  # 100 euros por discapacidad», porque la exclusión del párrafo cuarto no alcanza a «ascendientes,
  # descendientes, cónyuge o hermanos con el grado de discapacidad regulado en el primer párrafo».
  # Cálculo: 100 × (1 + 0 + 1) = 200,00 (no 100,00).
  definition result.descendants_under_three equals 1
  definition result.ascendants_over_seventy equals 0
  definition result.relatives_with_disability_at_least_65 equals 1
  assertion result.family_care_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Care_Five_Minors_Three_Ascendants_Two_Disabled:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_Oracle_Cantabria_W2CB04_Care_Five_Minors_Three_Ascendants_Two_Disabled:
  # Art. 2.2 con los contadores en valores altos: la cuantía es lineal en el número de familiares.
  # Cálculo: 100 × (5 + 3 + 2) = 1.000,00.
  definition result.descendants_under_three equals 5
  definition result.ascendants_over_seventy equals 3
  definition result.relatives_with_disability_at_least_65 equals 2
  assertion result.family_care_deduction = $1,000.00
```

## 4. Art. 2.2 — clase `negative_money`

El art. 2.2 no admite un número negativo de familiares: es una entrada fuera de dominio que el
llamador no debe entregar. La regla de las deducciones de la Oleada 2 (ADR 003 §4.1) manda acotar la
salida en `$0` y aplicar el suelo **a cada sumando por separado**, de modo que un contador negativo no
puede restar de los otros dos.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Care_Negative_Descendants_Floor:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_Oracle_Cantabria_W2CB04_Care_Negative_Descendants_Floor:
  # Clase de entrada «negative_money» con el único contador. Un descendiente negativo daría
  # 100 × (−1) = −100,00, que una deducción en cuota no puede ser: se acota en $0 (ADR 003 §4.1).
  definition result.descendants_under_three equals -1
  definition result.ascendants_over_seventy equals 0
  definition result.relatives_with_disability_at_least_65 equals 0
  assertion result.family_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Care_Negative_Count_Does_Not_Reduce_Other_Terms:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_Oracle_Cantabria_W2CB04_Care_Negative_Count_Does_Not_Reduce_Other_Terms:
  # Clase «negative_money» con signos mezclados: el suelo se aplica a cada sumando por separado
  # (ADR 003 §4.1), así que el sumando de −100,00 se queda en 0,00 y el de +200,00 se conserva.
  # Cálculo: max(0, 100 × −1) + max(0, 100 × 2) + max(0, 100 × 0) = 0 + 200 + 0 = 200,00.
  # Si el módulo sumara primero los contadores y acotara después, daría 100,00: el caso fija cuál
  # de las dos lecturas manda.
  definition result.descendants_under_three equals -1
  definition result.ascendants_over_seventy equals 2
  definition result.relatives_with_disability_at_least_65 equals 0
  assertion result.family_care_deduction = $200.00
```

## 5. Art. 2.10 — la lista de hijos y la cuantía de 1.400 / 1.600 euros

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Birth_Empty_List:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_Oracle_Cantabria_W2CB04_Birth_Empty_List:
  # Clase de entrada «empty_and_singleton_list», extremo inferior: sin nacimiento ni adopción en el
  # período no hay «por nacimiento o adopción de hijos» que deducir, ni siquiera con fracción llena.
  # Cálculo: 0 × 1 = 0,00.
  definition result.children equals
      []
  definition result.prorated_share equals 1.0
  assertion result.birth_or_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Birth_Singleton_Without_Disability:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_Oracle_Cantabria_W2CB04_Birth_Singleton_Without_Disability:
  # Clase «empty_and_singleton_list», extremo superior: un solo hijo sin discapacidad y
  # declaración conjunta (fracción 1).
  # Art. 2.10: «se podrá deducir 1.400 euros por nacimiento o adopción de hijos».
  # Cálculo: 1.400 × 1 = 1.400,00.
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false }]
  definition result.prorated_share equals 1.0
  assertion result.birth_or_adoption_deduction = $1,400.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Birth_Singleton_With_Disability_At_Least_33:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_Oracle_Cantabria_W2CB04_Birth_Singleton_With_Disability_At_Least_33:
  # Art. 2.10, párrafo segundo: «La deducción se incrementará hasta 1.600 euros en el caso del
  # nacimiento o la adopción de un hijo con un grado de discapacidad igual o superior al 33 %».
  # El 33 % exacto entra (ADR 003 §1.1, «igual o superior a U»). «Hasta» es el techo de la cuantía,
  # no un importe que se suma: 1.600,00 y no 1.400,00 ni 3.000,00.
  # Cálculo: 1.600 × 1 = 1.600,00.
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: true }]
  definition result.prorated_share equals 1.0
  assertion result.birth_or_adoption_deduction = $1,600.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Birth_Two_Children_One_With_Disability:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_Oracle_Cantabria_W2CB04_Birth_Two_Children_One_With_Disability:
  # Art. 2.10: la cuantía es por cada hijo y el incremento se aplica solo al hijo con discapacidad.
  # Cálculo: 1.400 + 1.600 = 3.000,00, con la fracción 1.
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false };
       Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: true }]
  definition result.prorated_share equals 1.0
  assertion result.birth_or_adoption_deduction = $3,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Birth_Three_Children_Without_Disability:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_Oracle_Cantabria_W2CB04_Birth_Three_Children_Without_Disability:
  # Art. 2.10: 1.400 euros por cada hijo, sin tope por número de hijos (el precepto no lo fija).
  # Cálculo: 1.400 × 3 = 4.200,00.
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false };
       Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false };
       Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false }]
  definition result.prorated_share equals 1.0
  assertion result.birth_or_adoption_deduction = $4,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Birth_Three_Children_Two_Normal_One_Disabled:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_Oracle_Cantabria_W2CB04_Birth_Three_Children_Two_Normal_One_Disabled:
  # Art. 2.10: el incremento es por hijo con discapacidad, así que convive con cuantías distintas
  # en la misma lista.
  # Cálculo: 1.400 + 1.400 + 1.600 = 4.400,00.
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false };
       Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false };
       Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: true }]
  definition result.prorated_share equals 1.0
  assertion result.birth_or_adoption_deduction = $4,400.00
```

## 6. Art. 2.10 — el prorrateo por mitad de la declaración individual

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Birth_Individual_Filing_Half_Singleton:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_Oracle_Cantabria_W2CB04_Birth_Individual_Filing_Half_Singleton:
  # Art. 2.10: «prorrateándose por mitad a cada progenitor o adoptante en caso de declaración
  # individual», y el Manual 2025 precisa que la mitad se aplica «aunque el otro progenitor no
  # tenga derecho a la deducción».
  # Cálculo: 1.400 × 0,5 = 700,00.
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false }]
  definition result.prorated_share equals 0.5
  assertion result.birth_or_adoption_deduction = $700.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Birth_Individual_Filing_Half_Two_Children:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_Oracle_Cantabria_W2CB04_Birth_Individual_Filing_Half_Two_Children:
  # Art. 2.10: la mitad se aplica a la suma de las cuantías por hijo, no a cada cuantía por
  # separado con dos redondeos.
  # Cálculo: (1.400 + 1.600) × 0,5 = 3.000 × 0,5 = 1.500,00.
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false };
       Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: true }]
  definition result.prorated_share equals 0.5
  assertion result.birth_or_adoption_deduction = $1,500.00
```

## 7. Art. 2.10 — el acotado de la fracción en `[0, 1]` (clase `negative_money`)

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Birth_Share_Zero:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_Oracle_Cantabria_W2CB04_Birth_Share_Zero:
  # Frontera inferior de la fracción en su dominio legal: una fracción nula no da derecho a nada.
  # Cálculo: 1.400 × 0 = 0,00.
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false }]
  definition result.prorated_share equals 0.0
  assertion result.birth_or_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Birth_Share_Negative_Clamped_To_Zero:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_Oracle_Cantabria_W2CB04_Birth_Share_Negative_Clamped_To_Zero:
  # Clase «negative_money» sobre la fracción de reparto: la spec la acota en [0, 1] (ADR 003 §3.e.2
  # y §4.1). Una fracción de −0,5 se acota a 0 y la deducción queda en $0, nunca en 700,00 negativos.
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false }]
  definition result.prorated_share equals -0.5
  assertion result.birth_or_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Birth_Share_Above_One_Clamped_To_One:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_Oracle_Cantabria_W2CB04_Birth_Share_Above_One_Clamped_To_One:
  # Frontera superior de la fracción: 1 es el valor de la declaración conjunta (la deducción no se
  # reparte) y cualquier valor mayor se acota en 1 (ADR 003 §3.e.2), de modo que no se puede deducir
  # más que la cuantía íntegra del BOE.
  # Cálculo: 1.400 × min(1,5; 1) = 1.400 × 1 = 1.400,00 (no 2.100,00).
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false }]
  definition result.prorated_share equals 1.5
  assertion result.birth_or_adoption_deduction = $1,400.00
```

## 8. Art. 2.10 — redondeo único de la cadena

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Birth_Single_Rounding_Over_The_List:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_Oracle_Cantabria_W2CB04_Birth_Single_Rounding_Over_The_List:
  # ADR 003 §3.c.1 y §3.d.1: la cadena se arrastra en decimal y se convierte a money una sola vez,
  # así que el redondeo es de la suma, no de cada hijo.
  # Cálculo: (1.400 + 1.400) × 0,333333 = 2.800 × 0,333333 = 933,3324 → 933,33.
  # Redondeando hijo a hijo daría 466,67 + 466,67 = 933,34, que es el resultado prohibido.
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false };
       Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false }]
  definition result.prorated_share equals 0.333333
  assertion result.birth_or_adoption_deduction = $933.33
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB04_Birth_Half_Cent_Rounds_Half_Up:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_Oracle_Cantabria_W2CB04_Birth_Half_Cent_Rounds_Half_Up:
  # ADR 003 §3.d: el redondeo final es al céntimo más próximo y mitad al alza; no se trunca.
  # Cálculo: (1.400 + 1.600) × 0,333335 = 3.000 × 0,333335 = 1.000,005 → 1.000,01.
  # Un truncamiento daría 1.000,00.
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false };
       Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: true }]
  definition result.prorated_share equals 0.333335
  assertion result.birth_or_adoption_deduction = $1,000.01
```

## 9. Cierre de las cuantías del BOE

| Cuantía del texto | Caso que la fija | Importe |
| :--- | :--- | ---: |
| «100 euros por cada descendiente menor de tres años» | `Test_Oracle_Cantabria_W2CB04_Care_One_Descendant_Under_Three` | `100,00` |
| «100 euros por cada ascendiente mayor de setenta» | `Test_Oracle_Cantabria_W2CB04_Care_One_Ascendant_Over_Seventy` | `100,00` |
| «100 euros por cada … con discapacidad … ≥ 65 por ciento» | `Test_Oracle_Cantabria_W2CB04_Care_One_Relative_With_Disability_At_Least_65` | `100,00` |
| «1.400 euros por nacimiento o adopción de hijos» | `Test_Oracle_Cantabria_W2CB04_Birth_Singleton_Without_Disability` | `1.400,00` |
| «se incrementará hasta 1.600 euros» | `Test_Oracle_Cantabria_W2CB04_Birth_Singleton_With_Disability_At_Least_33` | `1.600,00` |
| «prorrateándose por mitad» | `Test_Oracle_Cantabria_W2CB04_Birth_Individual_Filing_Half_Singleton` | `700,00` |
