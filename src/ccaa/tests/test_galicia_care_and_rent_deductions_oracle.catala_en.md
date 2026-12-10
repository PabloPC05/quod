> Using Galicia_care_and_rent_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-GA-05 Deducción por cuidado de hijos menores (art. 5.Cinco) y por alquiler de vivienda habitual (art. 5.Siete)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (BOE-A-2011-18161, commit
`0cf377100bb14930bea220ecc7128940ffb15f5a`), artículo 5, apartados **Cinco** (líneas 337-349) y
**Siete** (líneas 361-377). La interfaz que se prueba es la `catala-metadata` congelada por el
Planner en `docs/wave2_backlog/galicia.json`, con huella
`da98485406d42a30059639f00a588ab3b0ec02b596f84f5a7bfc22318637fedf`.

## 0. Texto de los dos apartados (cita literal)

**Cinco. Deducción por cuidado de hijos menores.**

Los contribuyentes que por motivos de trabajo, por cuenta propia o ajena, tengan que dejar a sus
hijos menores al cuidado de una persona empleada del hogar o en escuelas infantiles de 0-3 años
podrán deducir de la cuota íntegra autonómica el 30 % de las cantidades satisfechas en el período,
con el límite máximo de 400 euros, y 600 euros si tienen dos o más hijos, siempre que concurran
los siguientes requisitos:

a) Que en la fecha de devengo del impuesto los hijos tengan tres o menos años de edad.

b) Que ambos padres realicen una actividad por cuenta propia o ajena por la que estén dados de
alta en el régimen correspondiente de la Seguridad Social o mutualidad.

c) Que, en el caso de que la deducción sea aplicable por gastos de una persona empleada del hogar,
esta esté dada de alta en el régimen correspondiente de la Seguridad Social.

d) Que la base imponible total menos los mínimos personal y familiar para efectos del IRPF no
exceda 22.000 euros en tributación individual o 31.000 euros en tributación conjunta.

Cuando más de un contribuyente tenga derecho a la aplicación de esa deducción con respecto a los
mismos descendientes, su importe será prorrateado entre ellos.

**Siete. Deducción por alquiler de vivienda habitual.**

El contribuyente podrá deducir de la cuota íntegra autonómica el 10 %, con un límite de 300 euros
por contrato de arrendamiento, que será del 20 % con un límite de 600 euros si tiene dos o más
hijos menores de edad, de las cantidades que hubiese satisfecho durante el período impositivo en
concepto de alquiler de su vivienda habitual, con la condición de que concurran los siguientes
requisitos:

a) Que su edad, en la fecha de devengo del impuesto, sea igual o inferior a 35 años.

b) Que la fecha del contrato de arrendamiento sea posterior al 1 de enero de 2003.

c) Que hubiese constituido el depósito de la fianza a que se refiere el artículo 36.1 de la Ley
29/1994, de arrendamientos urbanos, en el Instituto Gallego de la Vivienda y Suelo, o bien se posea
copia compulsada de la denuncia presentada ante dicho organismo por no entregarle dicho
justificante la persona arrendadora.

d) Que la base imponible del período, antes de la aplicación de las reducciones por mínimo personal
o familiar, no sea superior a 22.000 euros.

Las cuantías fijadas por esta deducción se duplicarán en el caso de que el arrendatario tenga
reconocido un grado de discapacidad igual o superior al 33 %.

Cuando, cumpliendo estos requisitos, dos contribuyentes tengan derecho a la aplicación de esta
deducción, el importe total de esta, sin exceder el límite establecido por contrato de
arrendamiento, se prorrateará por partes iguales en la declaración de cada uno de ellos.

En caso de tributación conjunta, el requisito de la edad deberá de cumplirlo, por lo menos, uno de
los cónyuges o, en su caso, el padre o la madre.

## 1. Convenciones con las que se fijan los valores esperados

1. **Un solo producto sobre la base y un solo redondeo** (ADR 003 §3.c.1 y §3.d.1, y
   `rounding_notes` del ticket): el porcentaje (30 %, 10 % o 20 %), la duplicación por discapacidad
   y el prorrateo entre cotitulares se componen como un coeficiente `decimal` y se aplican con un
   único producto sobre la base; el tope se aplica después. Los casos están elegidos para que todas
   las operaciones intermedias sean exactas al céntimo salvo los que se marcan como prueba de
   redondeo (§1.6).
2. **«no exceda 22.000 euros» / «no sea superior a 22.000 euros»** → `<= $22,000.00`
   (ADR 003 §1.1, fila «no supere / no exceda»): **22.000,00 € cumple** y 22.000,01 € no.
3. **«posterior al 1 de enero de 2003»** → `> |2003-01-01|` (ADR 003 §1.1): el **1 de enero de 2003
   no cumple**, el 2 de enero de 2003 sí.
4. **«igual o inferior a 35 años»** → `completed_age <= 35` (ADR 003 §1.1 y ADR 002), con
   `Fiscal_types.CompletedAge` a la fecha de devengo: quien cumple 35 años ese mismo día sí tiene
   derecho, y quien tiene 36 no. El aniversario del 29 de febrero se recorta al 28 de febrero en
   años no bisiestos (`src/core/fiscal_types.catala_en.md` §2).
5. **Discapacidad**: `Fiscal_types.DisabilityLevel` (`None` / `Between33And65` / `AtLeast65`). El
   texto exige «igual o superior al 33 %», así que la frontera del 33 % se cruza entre `None` y
   `Between33And65`, y los dos constructores con grado duplican la cuantía.
6. **Redondeo de `money`**: al céntimo más próximo, mitad alejándose de cero
   (`src/core/fiscal_types.catala_en.md` §4): `$1,333.33 × 30 % = 399,999` → `$400.00`;
   `$1,999.97 × 30 % = 599,991` → `$599.99`; `399,99 ÷ 2 = 199,995` → `$200.00`.
7. **Prorrateo**: `taxpayers_sharing_deduction` es el denominador. El reparto se arrastra en
   `decimal` y se convierte a `money` una sola vez. Con `0` cotitulares no hay reparto que hacer y
   el importe legal no se reduce: es la convención ya fijada en
   `src/ccaa/tests/test_galicia_minimum_oracle.catala_en.md` (art. 61.1.ª) y la que se aplica aquí.
8. **Sin escala autonómica en este ticket.** Los dos apartados son «porcentaje × importe con tope»;
   no hay tramos que probar ni columna «Cuota íntegra» que contrastar. La comprobación de los tramos
   del art. 4 y de la coherencia de su columna de cuota es del ticket `W2-GA-01`
   (`test_galicia_scale_oracle.catala_en.md`).
9. **`negative_money` solo en la base de la deducción (§17).** El ticket no declara esa clase de
   entrada y los importes de entrada son cantidades satisfechas y una base imponible ya practicada: un
   importe negativo en ellos es un dato fuera de dominio (ADR 003 §4.4), no un supuesto regulado. La
   §17 fija el resultado del modelo para esas dos bases negativas —`$0.00`, nunca un importe que reste
   de la cuota— porque el importe de una deducción en cuota no puede ser negativo (ADR 003 §4.1). Las
   bases imponibles del art. 5.Cinco.d) y del art. 5.Siete.d) se siguen probando solo en positivo.
10. **Cadena de excepciones: no hay ninguna.** Los dos apartados no tienen excepciones internas
    (ningún supuesto prevalece sobre otro): los requisitos son **copulativos**, de modo que el
    apartado se aplica solo si concurren todos y, si falla uno, el importe es `$0.00`. La prueba de
    que el modelo no se inventa una prelación es el conjunto de los casos de requisito fallido de
    §8 y §14: cada uno falla en solitario, con el resto cumplido, y el resultado baja a `$0.00`.

## 2. División del prorrateo: evidencia `zero_divisor`

Los dos *scopes* reciben `taxpayers_sharing_deduction`, que es el divisor del prorrateo de cada
apartado («su importe será prorrateado entre ellos», art. 5.Cinco, párrafo final; «se prorrateará
por partes iguales», art. 5.Siete, párrafo sexto). Se declara una sola vez, para que el cero sea el
mismo dato en los casos de los dos apartados y se vea el valor exacto que recibe el módulo:

```catala
declaration scope Shared_By_Zero_Taxpayers:
  output taxpayers_sharing_deduction content integer
```
```catala
scope Shared_By_Zero_Taxpayers:
  # Art. 5.Cinco y art. 5.Siete: el prorrateo es «entre ellos», entre los
  # contribuyentes con derecho. Con cero contribuyentes no hay reparto posible
  # y el importe legal no se reduce.
  definition taxpayers_sharing_deduction equals 0
```

La misma clase de entrada se prueba además con un importe cero sobre un campo de base
(`childcare_deduction_base` y `rent_deduction_base` a `$0.00`), que es el otro divisor del que
depende el importe: 30 % de 0 y 10 % de 0 son `$0.00` y así se afirma en §9 y §16.

## 3. Aritmética a mano de los dos apartados

En las dos deducciones la base de cálculo es un importe en `money`; el porcentaje se aplica una vez
y el tope se aplica después:

| Apartado | Fórmula | Tope |
| :--- | :--- | ---: |
| 5.Cinco | `min(30 % × base, tope) ÷ cotitulares` | `$400.00`; `$600.00` con dos o más hijos |
| 5.Siete | `min(% × base, tope) ÷ cotitulares` | `$300.00` al 10 %; `$600.00` al 20 % con dos o más hijos menores; **todo duplicado** con grado ≥ 33 % |

### 3.1 Tope de `$400.00` (art. 5.Cinco, un solo hijo)

La base que agota el tope es `400 ÷ 0,30 = 1.333,3333…` €, que no es un importe en céntimos.

| Punto | Base | Producto | Importe |
| :--- | ---: | ---: | ---: |
| u − 0,01 | `$1,333.30` | 1.333,30 × 30 % = 399,99 | `$399.99` |
| u (más próximo) | `$1,333.33` | 1.333,33 × 30 % = 399,999 → redondeo | `$400.00` |
| u + 0,01 (inalcanzable) | — | 400,01 exigiría 1.333,3667 € | — |
| tope mordiendo | `$1,340.00` | 1.340,00 × 30 % = 402,00 | `$400.00` |

`$400.01` es inalcanzable con una base en céntimos, y por eso la prueba de que el tope recorta es la
base `$1,340.00`, cuyo producto (402,00) se queda en `$400.00`. La prueba de que el tope que se
aplica es el de 400 y no el de 600 es la base `$2,000.00` con **un solo** hijo: 600,00 → `$400.00`.

### 3.2 Tope de `$600.00` (art. 5.Cinco, dos o más hijos)

| Punto | Base | Producto | Importe |
| :--- | ---: | ---: | ---: |
| u − 0,01 | `$1,999.97` | 1.999,97 × 30 % = 599,991 → redondeo | `$599.99` |
| u | `$2,000.00` | 2.000,00 × 30 % = 600,00 | `$600.00` |
| u + 0,01 | `$2,000.01` | 2.000,01 × 30 % = 600,003 → el tope no deja pasar | `$600.00` |
| tope mordiendo | `$2,500.00` | 2.500,00 × 30 % = 750,00 | `$600.00` |

### 3.3 Tope de `$300.00` (art. 5.Siete, 10 %)

| Punto | Base | Producto | Importe |
| :--- | ---: | ---: | ---: |
| u − 0,01 | `$2,999.90` | 2.999,90 × 10 % = 299,99 | `$299.99` |
| u | `$3,000.00` | 3.000,00 × 10 % = 300,00 | `$300.00` |
| u + 0,01 | `$3,000.10` | 3.000,10 × 10 % = 300,01 → tope | `$300.00` |

### 3.4 Tope de `$600.00` (art. 5.Siete, 20 % con dos o más hijos menores de edad)

| Punto | Base | Producto | Importe |
| :--- | ---: | ---: | ---: |
| u − 0,01 | `$2,999.95` | 2.999,95 × 20 % = 599,99 | `$599.99` |
| u | `$3,000.00` | 3.000,00 × 20 % = 600,00 | `$600.00` |
| u + 0,01 | `$3,000.05` | 3.000,05 × 20 % = 600,01 → tope | `$600.00` |

La misma base `$3,000.00` da `$300.00` con un hijo menor (10 % y tope 300) y `$600.00` con dos
(20 % y tope 600): eso es lo que discrimina el cambio de rama, y por eso los dos casos existen.

### 3.5 Duplicación por discapacidad (art. 5.Siete, párrafo quinto)

Duplicar la cuantía y duplicar porcentaje y tope dan el mismo importe (`rounding_notes` del ticket),
así que se aplica el coeficiente 2 sobre los dos: 10 % → 20 % con tope `$600.00`, y 20 % → 40 % con
tope `$1,200.00`.

| Caso | Base | Producto | Tope | Importe |
| :--- | ---: | ---: | ---: | ---: |
| 1 hijo, grado ≥ 33 % | `$1,500.00` | 1.500,00 × 20 % = 300,00 | `$600.00` | `$300.00` |
| 1 hijo, sin grado | `$1,500.00` | 1.500,00 × 10 % = 150,00 | `$300.00` | `$150.00` |
| 1 hijo, grado ≥ 33 % | `$3,500.00` | 3.500,00 × 20 % = 700,00 | `$600.00` | `$600.00` |
| 2 hijos, grado ≥ 33 % | `$3,000.00` | 3.000,00 × 40 % = 1.200,00 | `$1,200.00` | `$1,200.00` |
| 2 hijos, grado ≥ 33 % | `$6,000.00` | 6.000,00 × 40 % = 2.400,00 | `$1,200.00` | `$1,200.00` |

### 3.6 Umbrales de renta

| Umbral | Artículo | u − 0,01 | u | u + 0,01 |
| :--- | :--- | ---: | ---: | ---: |
| `$22,000.00` individual | 5.Cinco.d) y 5.Siete.d) | 21.999,99 → aplica | 22.000,00 → aplica | 22.000,01 → no aplica |
| `$31,000.00` conjunta | 5.Cinco.d) | 30.999,99 → aplica | 31.000,00 → aplica | 31.000,01 → no aplica |

El art. 5.Siete.d) **no** tiene umbral de tributación conjunta: 25.000,00 € en conjunta no da derecho
a nada (§14.5). Y el art. 5.Cinco.d) **no** extiende a 31.000 en individual: 31.000,00 € en
individual da `$0.00` (§4.4).

### 3.7 Edad del art. 5.Siete.a) y fecha del contrato del art. 5.Siete.b)

Con devengo el 31 de diciembre de 2026:

| Nacimiento | Edad cumplida | ¿≤ 35? |
| :--- | ---: | :--- |
| `\|1992-01-01\|` | 34 | sí (u − 1) |
| `\|1991-01-01\|` | 35 | sí (u) |
| `\|1991-12-31\|` | 35 el mismo día del aniversario | sí |
| `\|1991-12-31\|` con devengo `\|2026-12-30\|` | 34 (el aniversario aún no llegó) | sí |
| `\|1990-01-01\|` | 36 | no (u + 1) |
| `\|1992-02-29\|` con devengo `\|2026-02-28\|` | 34 (aniversario recortado al 28 de febrero) | sí |

| Contrato | ¿Posterior al 1 de enero de 2003? |
| :--- | :--- |
| `\|2002-12-31\|` | no |
| `\|2003-01-01\|` | no (el texto dice «posterior») |
| `\|2003-01-02\|` | sí |
| `\|2004-02-29\|` | sí (29 de febrero bisiesto) |

## 4. Art. 5.Cinco.d) — umbral de `$22,000.00` en tributación individual

```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Individual_Limit_Under:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Individual_Limit_Under:
  # u - 0,01 del umbral de 22.000 (individual): 21.999,99 no excede, así que
  # aplica el 30 % de 1.000,00 = 300,00, por debajo del tope de 400.
  definition result.childcare_deduction_base equals $1,000.00
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $21,999.99
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Individual_Limit_At:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Individual_Limit_At:
  # u del umbral de 22.000: «no exceda» es <= (ADR 003 §1.1). 22.000,00 cumple.
  definition result.childcare_deduction_base equals $1,000.00
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Individual_Limit_Over:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Individual_Limit_Over:
  # u + 0,01 del umbral de 22.000: 22.000,01 excede y el requisito d) no se
  # cumple, así que no hay deducción aunque la base sea la misma.
  definition result.childcare_deduction_base equals $1,000.00
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Individual_No_Joint_Extension:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Individual_No_Joint_Extension:
  # 31.000,00 € en tributación individual: el umbral de la conjunta NO se
  # extiende a la individual, así que no hay deducción.
  definition result.childcare_deduction_base equals $1,000.00
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

## 5. Art. 5.Cinco.d) — umbral de `$31,000.00` en tributación conjunta

```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Joint_Limit_Above_Individual:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Joint_Limit_Above_Individual:
  # 22.000,01 en conjunta: por encima del umbral individual y por debajo del
  # de la conjunta, así que sí aplica. Es el caso que prueba que la rama usa
  # el umbral de 31.000 cuando `filing_mode` es Joint.
  definition result.childcare_deduction_base equals $1,000.00
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.01
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Joint_Limit_Under:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Joint_Limit_Under:
  # u - 0,01 del umbral de 31.000: 30.999,99 no excede. 30 % de 1.000,00 = 300,00.
  definition result.childcare_deduction_base equals $1,000.00
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $30,999.99
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Joint_Limit_At:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Joint_Limit_At:
  # u del umbral de 31.000: 31.000,00 cumple el «no exceda».
  definition result.childcare_deduction_base equals $1,000.00
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Joint_Limit_Over:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Joint_Limit_Over:
  # u + 0,01 del umbral de 31.000: 31.000,01 excede y no hay deducción.
  definition result.childcare_deduction_base equals $1,000.00
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.01
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

## 6. Art. 5.Cinco — tope de `$400.00` en el 30 %

```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Limit_400_Under:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Limit_400_Under:
  # u - 0,01 del tope con un solo hijo: 1.333,30 × 30 % = 399,99.
  definition result.childcare_deduction_base equals $1,333.30
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $399.99
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Limit_400_Rounding:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Limit_400_Rounding:
  # El tope exacto exigiría una base de 1.333,3333… €, imposible en céntimos.
  # El punto más próximo es 1.333,33 × 30 % = 399,999, que redondea a 400,00
  # (céntimo más próximo): el importe coincide con el tope sin que el tope
  # llegue a recortar nada.
  definition result.childcare_deduction_base equals $1,333.33
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Limit_400_Bites:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Limit_400_Bites:
  # Por encima del tope: 1.340,00 × 30 % = 402,00, que el tope deja en 400,00.
  definition result.childcare_deduction_base equals $1,340.00
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Limit_400_Not_600:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Limit_400_Not_600:
  # Con un solo hijo el tope es 400 y no 600: 2.000,00 × 30 % = 600,00 → 400,00.
  definition result.childcare_deduction_base equals $2,000.00
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $400.00
```

## 7. Art. 5.Cinco — tope de `$600.00` con dos o más hijos

```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Limit_600_Under:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Limit_600_Under:
  # u - 0,01 del tope con dos hijos: 1.999,97 × 30 % = 599,991 → 599,99.
  definition result.childcare_deduction_base equals $1,999.97
  definition result.children_aged_three_or_less equals 2
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $599.99
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Limit_600_At:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Limit_600_At:
  # u del tope: 2.000,00 × 30 % = 600,00 exacto. Dos hijos → tope de 600.
  definition result.childcare_deduction_base equals $2,000.00
  definition result.children_aged_three_or_less equals 2
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Limit_600_Over:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Limit_600_Over:
  # u + 0,01: 2.000,01 × 30 % = 600,003. El redondeo devuelve 600,00 y el tope
  # no deja pasar el céntimo de más.
  definition result.childcare_deduction_base equals $2,000.01
  definition result.children_aged_three_or_less equals 2
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Limit_600_Bites:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Limit_600_Bites:
  # Tope mordiendo con dos hijos: 2.500,00 × 30 % = 750,00 → 600,00.
  definition result.childcare_deduction_base equals $2,500.00
  definition result.children_aged_three_or_less equals 2
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Three_Children:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Three_Children:
  # «dos o más hijos»: con tres hijos el tope sigue siendo 600, no crece.
  # 1.000,00 × 30 % = 300,00, por debajo del tope.
  definition result.childcare_deduction_base equals $1,000.00
  definition result.children_aged_three_or_less equals 3
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $300.00
```

## 8. Art. 5.Cinco — requisitos a), b) y c)

El requisito a) llega al módulo como el número de hijos que en la fecha de devengo tienen tres años
o menos: con `0` no hay ningún hijo en esa edad y la deducción no procede.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Requirement_A_No_Child_Under_Three:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Requirement_A_No_Child_Under_Three:
  # a) «los hijos tengan tres o menos años de edad»: cero hijos en esa edad.
  # La base (2.000,00) daría 400,00 si el requisito no se comprobara.
  definition result.childcare_deduction_base equals $2,000.00
  definition result.children_aged_three_or_less equals 0
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Requirement_B_Fails:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Requirement_B_Fails:
  # b) «que ambos padres realicen una actividad … dados de alta»: uno de los
  # dos no está de alta. Falla en solitario, con el resto cumplido: 0,00.
  definition result.childcare_deduction_base equals $1,000.00
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals false
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Requirement_C_Fails:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Requirement_C_Fails:
  # c) la persona empleada del hogar no está de alta en la Seguridad Social.
  # Falla en solitario; el importe baja a 0,00.
  definition result.childcare_deduction_base equals $1,000.00
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals false
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

## 9. Art. 5.Cinco — prorrateo entre los contribuyentes con derecho

```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Sharing_Two:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Sharing_Two:
  # «su importe será prorrateado entre ellos» (párrafo final): 300,00 ÷ 2 = 150,00.
  definition result.childcare_deduction_base equals $1,000.00
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.childcare_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Sharing_Three:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Sharing_Three:
  # 300,00 ÷ 3 = 100,00 exacto.
  definition result.childcare_deduction_base equals $1,000.00
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.childcare_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Sharing_Three_No_Rounding:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Sharing_Three_No_Rounding:
  # 1.333,30 × 30 % = 399,99; 399,99 ÷ 3 = 133,33 exacto.
  definition result.childcare_deduction_base equals $1,333.30
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.childcare_deduction = $133.33
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Sharing_Two_Half_Cent:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Sharing_Two_Half_Cent:
  # Prueba del redondeo único: 1.333,30 × 30 % = 399,99 y 399,99 ÷ 2 = 199,995,
  # que redondea a 200,00 (mitad alejándose de cero, un solo redondeo final).
  definition result.childcare_deduction_base equals $1,333.30
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.childcare_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Sharing_After_Limit:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Sharing_After_Limit:
  # El prorrateo se hace sobre el importe ya topado: 2.000,00 × 30 % = 600,00
  # (tope de 600 con dos hijos) y 600,00 ÷ 2 = 300,00.
  definition result.childcare_deduction_base equals $2,000.00
  definition result.children_aged_three_or_less equals 2
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.childcare_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Zero_Divisor:
  output divisor scope Shared_By_Zero_Taxpayers
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Zero_Divisor:
  # zero_divisor: cero contribuyentes que compartan la deducción. No hay
  # reparto que hacer y el importe del art. 5.Cinco no se reduce: 300,00.
  definition result.childcare_deduction_base equals $1,000.00
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals divisor.taxpayers_sharing_deduction
  assertion result.childcare_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Zero_Base:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Zero_Base:
  # Base cero: 30 % de 0,00 = 0,00, y el tope no puede elevarlo.
  definition result.childcare_deduction_base equals $0.00
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

## 10. Art. 5.Siete — tope de `$300.00` en el 10 %

El escenario base de este apartado: devengo el 31 de diciembre de 2026, nacimiento el 1 de enero de
1995 (31 años cumplidos), contrato de arrendamiento del 1 de enero de 2010 (posterior al 1 de enero
de 2003), fianza acreditada, base imponible previa de 20.000,00 € y ningún grado de discapacidad.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Base_Case:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Base_Case:
  # Escenario base sin discapacidad y con un hijo menor: 10 % de 2.000,00 = 200,00.
  definition result.rent_deduction_base equals $2,000.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Limit_300_Under:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Limit_300_Under:
  # u - 0,01 del tope por contrato: 2.999,90 × 10 % = 299,99.
  definition result.rent_deduction_base equals $2,999.90
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $299.99
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Limit_300_At:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Limit_300_At:
  # u del tope: 3.000,00 × 10 % = 300,00 exacto.
  definition result.rent_deduction_base equals $3,000.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Limit_300_Over:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Limit_300_Over:
  # u + 0,01: 3.000,10 × 10 % = 300,01, que el tope deja en 300,00.
  definition result.rent_deduction_base equals $3,000.10
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $300.00
```

## 11. Art. 5.Siete — 20 % y tope de `$600.00` con dos o más hijos menores de edad

```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Minors_One_Branch_10:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Minors_One_Branch_10:
  # Un hijo menor: rama del 10 % con tope de 300. Misma base de 3.000,00 que el
  # caso de dos hijos, para que el cambio de rama se vea en el importe.
  definition result.rent_deduction_base equals $3,000.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Minors_Zero_Branch_10:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Minors_Zero_Branch_10:
  # Cero hijos menores: rama del 10 %, 3.000,00 × 10 % = 300,00.
  definition result.rent_deduction_base equals $3,000.00
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Minors_Two_Branch_20:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Minors_Two_Branch_20:
  # Dos hijos menores: 20 % con tope de 600. 3.000,00 × 20 % = 600,00.
  definition result.rent_deduction_base equals $3,000.00
  definition result.minor_children_count equals 2
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Minors_Two_Limit_Under:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Minors_Two_Limit_Under:
  # u - 0,01 del tope de 600 con dos hijos: 2.999,95 × 20 % = 599,99.
  definition result.rent_deduction_base equals $2,999.95
  definition result.minor_children_count equals 2
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $599.99
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Minors_Two_Limit_Over:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Minors_Two_Limit_Over:
  # u + 0,01 del tope de 600: 3.000,05 × 20 % = 600,01, que el tope recorta.
  definition result.rent_deduction_base equals $3,000.05
  definition result.minor_children_count equals 2
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Minors_Two_Limit_Bites:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Minors_Two_Limit_Bites:
  # Tope mordiendo: 3.300,00 × 20 % = 660,00 → 600,00.
  definition result.rent_deduction_base equals $3,300.00
  definition result.minor_children_count equals 2
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Minors_Three_Branch_20:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Minors_Three_Branch_20:
  # «dos o más hijos menores de edad»: con tres hijos el porcentaje y el tope
  # no crecen más. 3.000,00 × 20 % = 600,00.
  definition result.rent_deduction_base equals $3,000.00
  definition result.minor_children_count equals 3
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```

## 12. Art. 5.Siete.a) — umbral de 35 años

```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Age_34:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Age_34:
  # u - 1 del umbral: 2026 - 1992 = 34 años cumplidos, aniversario ya pasado.
  # 10 % de 2.000,00 = 200,00.
  definition result.rent_deduction_base equals $2,000.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Age_35:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Age_35:
  # u del umbral: «igual o inferior a 35 años» (ADR 003 §1.1). 2026 - 1991 = 35
  # años cumplidos: sí tiene derecho.
  definition result.rent_deduction_base equals $2,000.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Age_36:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Age_36:
  # u + 1 del umbral: 2026 - 1990 = 36 años. No cumple el requisito a) y no hay
  # deducción aunque el resto de requisitos se cumpla.
  definition result.rent_deduction_base equals $2,000.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1990-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Age_35_On_Birthday:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Age_35_On_Birthday:
  # boundary_dates: fin de mes. Nacido el 31 de diciembre de 1991, el devengo es
  # el mismo día del aniversario: 2026 - 1991 = 35 años cumplidos ese día (el
  # aniversario se alcanza el día en que se cumple, ADR 002).
  definition result.rent_deduction_base equals $2,000.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1991-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Age_Day_Before_Birthday:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Age_Day_Before_Birthday:
  # El día anterior al aniversario la edad es 34: 2026 - 1991 = 35 menos uno,
  # porque el aniversario del 31 de diciembre aún no ha llegado el 30.
  definition result.rent_deduction_base equals $2,000.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1991-12-31|
  definition result.accrual_date equals |2026-12-30|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Leap_Day_Birthday:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Leap_Day_Birthday:
  # boundary_dates: 29 de febrero bisiesto. Nacido el 29-02-1992, el aniversario
  # de 2026 se recorta al 28 de febrero (art. 5.1 CC y Fiscal_types.CompletedAge),
  # de modo que el 28-02-2026 tiene 34 años cumplidos: 2026 - 1992 = 34.
  definition result.rent_deduction_base equals $2,000.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2026-02-28|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Age_Joint_Filing:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Age_Joint_Filing:
  # Último párrafo del art. 5.Siete: «en caso de tributación conjunta, el
  # requisito de la edad deberá de cumplirlo, por lo menos, uno de los cónyuges».
  # El llamador pasa la fecha de nacimiento del cónyuge que lo cumple, así que
  # la conjunta no cambia el importe: 35 años → 200,00.
  definition result.rent_deduction_base equals $2,000.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```

## 13. Art. 5.Siete.b) — «posterior al 1 de enero de 2003»

```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Lease_2002:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Lease_2002:
  # Contrato anterior al umbral: 31 de diciembre de 2002. No hay deducción.
  definition result.rent_deduction_base equals $2,000.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2002-12-31|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Lease_2003_01_01:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Lease_2003_01_01:
  # u del umbral de fecha: el 1 de enero de 2003 NO es «posterior al 1 de enero
  # de 2003» (ADR 003 §1.1). No hay deducción.
  definition result.rent_deduction_base equals $2,000.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2003-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Lease_2003_01_02:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Lease_2003_01_02:
  # Un día después del umbral: sí es posterior. 10 % de 2.000,00 = 200,00.
  definition result.rent_deduction_base equals $2,000.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2003-01-02|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Lease_Leap_Day:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Lease_Leap_Day:
  # boundary_dates: contrato del 29 de febrero de 2004 (bisiesto). Posterior al
  # 1 de enero de 2003, así que cumple b): 200,00.
  definition result.rent_deduction_base equals $2,000.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2004-02-29|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```

## 14. Art. 5.Siete.c) y d) — fianza acreditada y base imponible previa

```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Requirement_C_Fails:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Requirement_C_Fails:
  # c) ni depósito de la fianza en el Instituto Gallego de la Vivienda y Suelo
  # ni copia compulsada de la denuncia: 0,00.
  definition result.rent_deduction_base equals $2,000.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals false
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Limit_22000_Under:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Limit_22000_Under:
  # u - 0,01 del umbral de la base imponible previa: 21.999,99 no es superior a
  # 22.000, así que cumple d): 200,00.
  definition result.rent_deduction_base equals $2,000.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $21,999.99
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Limit_22000_At:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Limit_22000_At:
  # u del umbral: «no sea superior a 22.000 euros» → 22.000,00 cumple.
  definition result.rent_deduction_base equals $2,000.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $22,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Limit_22000_Over:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Limit_22000_Over:
  # u + 0,01 del umbral: 22.000,01 es superior a 22.000 y no hay deducción.
  definition result.rent_deduction_base equals $2,000.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $22,000.01
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Joint_No_Extension:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Joint_No_Extension:
  # El art. 5.Siete.d) NO tiene umbral de tributación conjunta (a diferencia del
  # art. 5.Cinco.d): 25.000,00 € en conjunta no da derecho a nada.
  definition result.rent_deduction_base equals $2,000.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $25,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

## 15. Art. 5.Siete, párrafo quinto — duplicación por discapacidad del 33 %

La frontera del 33 % se cruza entre `None` y `Between33And65`; los dos constructores con grado
(`Between33And65` y `AtLeast65`) duplican la cuantía, y el caso con `$1,500.00` de base enfrenta los
tres para que el importe diga cuál se aplicó.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Disability_None:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Disability_None:
  # Sin grado reconocido: 1.500,00 × 10 % = 150,00 con tope de 300.
  definition result.rent_deduction_base equals $1,500.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Disability_33:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Disability_33:
  # u del umbral del 33 %: grado entre el 33 % y el 65 %. «Las cuantías se
  # duplicarán»: 1.500,00 × 20 % = 300,00 con tope de 600.
  definition result.rent_deduction_base equals $1,500.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals Between33And65
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Disability_65:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Disability_65:
  # Grado igual o superior al 65 %: también «igual o superior al 33 %», así que
  # duplica igual. 1.500,00 × 20 % = 300,00.
  definition result.rent_deduction_base equals $1,500.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals AtLeast65
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Disability_Doubled_Limit:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Disability_Doubled_Limit:
  # El tope también se duplica: 3.500,00 × 20 % = 700,00 y el tope de 600 (300
  # duplicado) lo recorta a 600,00. Con el tope sin duplicar daría 300,00.
  definition result.rent_deduction_base equals $3,500.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals Between33And65
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Disability_And_Two_Minors:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Disability_And_Two_Minors:
  # Dos hijos menores y discapacidad: 40 % con tope de 1.200 (600 duplicado).
  # 3.000,00 × 40 % = 1.200,00, justo el tope duplicado.
  definition result.rent_deduction_base equals $3,000.00
  definition result.minor_children_count equals 2
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals Between33And65
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Disability_Two_Minors_Limit_Bites:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Disability_Two_Minors_Limit_Bites:
  # 6.000,00 × 40 % = 2.400,00 → el tope duplicado de 1.200 lo recorta.
  # Duplicar el resultado (1.200 × 2 = 2.400) y duplicar porcentaje y tope dan
  # el mismo importe (rounding_notes del ticket).
  definition result.rent_deduction_base equals $6,000.00
  definition result.minor_children_count equals 2
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals Between33And65
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $1,200.00
```

## 16. Art. 5.Siete, párrafo sexto — prorrateo y `zero_divisor`

```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Sharing_Two:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Sharing_Two:
  # «se prorrateará por partes iguales»: 200,00 ÷ 2 = 100,00.
  definition result.rent_deduction_base equals $2,000.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.primary_residence_rent_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Sharing_After_Limit:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Sharing_After_Limit:
  # «el importe total de esta, sin exceder el límite establecido por contrato de
  # arrendamiento, se prorrateará»: primero el tope (300,00 sobre 300,01) y
  # después el reparto: 300,00 ÷ 2 = 150,00.
  definition result.rent_deduction_base equals $3,000.10
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.primary_residence_rent_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Sharing_Two_Minors:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Sharing_Two_Minors:
  # Dos hijos menores y dos cotitulares: 3.000,00 × 20 % = 600,00 (tope) y
  # 600,00 ÷ 2 = 300,00 por declaración.
  definition result.rent_deduction_base equals $3,000.00
  definition result.minor_children_count equals 2
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Sharing_With_Disability:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Sharing_With_Disability:
  # Discapacidad y dos cotitulares: 1.500,00 × 20 % = 300,00 y 300,00 ÷ 2 = 150,00.
  definition result.rent_deduction_base equals $1,500.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals Between33And65
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.primary_residence_rent_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Zero_Divisor:
  output divisor scope Shared_By_Zero_Taxpayers
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Zero_Divisor:
  # zero_divisor: cero cotitulares. No hay reparto posible y el importe del
  # art. 5.Siete no se reduce: 200,00.
  definition result.rent_deduction_base equals $2,000.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals divisor.taxpayers_sharing_deduction
  assertion result.primary_residence_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Zero_Base:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Zero_Base:
  # Base cero: 10 % de 0,00 = 0,00.
  definition result.rent_deduction_base equals $0.00
  definition result.minor_children_count equals 1
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2010-01-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

## 17. Saneamiento de la tanda 2B — la base negativa y el tope positivo

Los dos apartados aplican «un porcentaje de las cantidades satisfechas» con un tope en euros. Un
importe satisfecho negativo no es un supuesto que la ley regule: los arts. 5.Cinco y 5.Siete cuentan
un gasto, de modo que el dato negativo es la clase de entrada `negative_money` fuera de dominio
(ADR 003 §4.4). Lo que el modelo no puede hacer es devolver una deducción negativa: restaría euros de
la cuota íntegra autonómica en lugar de minorarla, y además una base negativa vencería al tope
positivo del artículo si el recorte solo tuviera cota superior.

Aritmética a mano, sin ejecutar el módulo:

- Art. 5.Cinco, 30 % de `-$1,500.00` = `-450,00`; con un hijo de tres años o menos el tope es
  `$400.00` y el mínimo de los dos importes es `-450,00`, que el suelo en `0` devuelve a `$0.00`.
- Art. 5.Cinco con dos hijos: el tope es `$600.00` y el 30 % de `-$1,500.00` sigue siendo `-450,00`;
  el resultado es `$0.00` y no `-$450.00`.
- Art. 5.Siete, 10 % de `-$2,000.00` = `-200,00` con el tope de `$300.00`; resultado `$0.00`.
- Art. 5.Siete con dos hijos menores: 20 % de `-$2,000.00` = `-400,00` con el tope de `$600.00`;
  resultado `$0.00`.
- Prorrateo del párrafo sexto del art. 5.Siete entre tres contribuyentes: la parte del tope es
  `300,00 ÷ 3 = 100,00` y el producto de la base `-200,00 ÷ 3 = -66,666…`; el mínimo es `-66,66…` y el
  suelo lo devuelve a `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Negative_Base_One_Child:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Negative_Base_One_Child:
  definition result.childcare_deduction_base equals -$1,500.00
  definition result.children_aged_three_or_less equals 1
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00

#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Negative_Base_Two_Children:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Negative_Base_Two_Children:
  definition result.childcare_deduction_base equals -$1,500.00
  definition result.children_aged_three_or_less equals 2
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00

#[test]
declaration scope Test_Oracle_Galicia_Art5Cinco_Negative_Base_Zero_Children:
  output result scope Galicia_care_and_rent_deductions.GaliciaChildcareDeduction
scope Test_Oracle_Galicia_Art5Cinco_Negative_Base_Zero_Children:
  # Sin hijos de tres años o menos no concurre el requisito de la letra a) y la regla
  # general del art. 5.Cinco ya da $0.00: la base negativa no cambia nada.
  definition result.childcare_deduction_base equals -$1,500.00
  definition result.children_aged_three_or_less equals 0
  definition result.both_parents_registered_in_social_security equals true
  definition result.household_employee_registered_in_social_security equals true
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00

#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Negative_Base:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Negative_Base:
  definition result.rent_deduction_base equals -$2,000.00
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2015-03-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00

#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Negative_Base_Two_Children:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Negative_Base_Two_Children:
  definition result.rent_deduction_base equals -$2,000.00
  definition result.minor_children_count equals 2
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2015-03-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00

#[test]
declaration scope Test_Oracle_Galicia_Art5Siete_Negative_Base_Shared_Three:
  output result scope Galicia_care_and_rent_deductions.GaliciaPrimaryResidenceRentDeduction
scope Test_Oracle_Galicia_Art5Siete_Negative_Base_Shared_Three:
  definition result.rent_deduction_base equals -$2,000.00
  definition result.minor_children_count equals 0
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.lease_contract_date equals |2015-03-01|
  definition result.deposit_or_denunciation_evidence equals true
  definition result.tax_base_before_minimum_reductions equals $20,000.00
  definition result.tenant_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.primary_residence_rent_deduction = $0.00
```

## 18. Qué queda fuera de este fichero y por qué

1. **El cumplimiento de los requisitos de hecho** (que el gasto sea de escuela infantil o de una
   empleada del hogar, que los padres trabajen, que la fianza esté depositada) no se prueba: llega
   al módulo como hecho acreditado en un `boolean` o en el número de hijos, y el módulo no puede
   comprobarlo (ADR 003 §4.2).
2. **El devengo**, igual que los plazos: la fecha de devengo es un `input` y el módulo no la
   recalcula (ADR 003 §2.4). Los casos la dejan en el 31 de diciembre, que es lo que fija el art.
   12.2 LIRPF, salvo los casos de frontera de fecha que necesitan otro día.
3. **`negative_money` en las bases de la deducción**: se prueba en §17 solo para fijar que una base
   negativa del llamador devuelve `$0.00` y no un importe negativo; no es un supuesto legal (§1.9).
4. **La escala autonómica** y la coherencia de la columna «Cuota íntegra» del art. 4: son del ticket
   `W2-GA-01` (§1.8).
