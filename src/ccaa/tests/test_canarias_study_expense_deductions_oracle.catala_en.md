> Using Canarias_study_expense_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CA-14 Deducciones por gastos de estudios de educación superior (art. 7) y no superiores (art. 7 bis)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo
o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (BOC-j-2009-90008, commit
`7951aeec6dd13c96af46133e271ba20e790e01e2`), artículo 7 en las líneas 227-269 y artículo 7 bis en las
líneas 271-291. La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/canarias.json`, con huella
`a365a524175d0b06157e2a429cd361c0e1541ab283fa8c72b91814714921abc9`.

## 0. Texto de los artículos (cita literal)

**Artículo 7. Deducción por gastos de estudios de educación superior.**

1\. Los contribuyentes podrán deducirse por cada descendiente o adoptado soltero menor de 25 años que dependa económicamente de ellas y que curse los estudios de educación superior previstos en el apartado 5 del artículo 3 de la Ley Orgánica 2/2006, de 3 de mayo, de Educación:

a) 1.800 euros con carácter general cuando cursen los estudios de educación superior fuera de la isla en la que se encuentre la residencia habitual de la contribuyente.

b) 900 euros cuando, cursando estudios de educación superior en la misma isla en la que se encuentre la residencia habitual del contribuyente, los descendientes o adoptados trasladen su domicilio a una vivienda arrendada, colegio mayor o menor o residencia de estudiantes, situado en el municipio donde radique el centro docente de educación superior o municipio limítrofe, pero, en todo caso, distinto al municipio de residencia habitual de contribuyente.

La aplicación de la presente deducción, recogida en la letra b), queda condicionada a la declaración por parte de contribuyente del número de identificación fiscal del arrendador, de la identificación catastral de la vivienda arrendada y del canon arrendaticio anual o, en su caso, del número de identificación fiscal del colegio mayor o menor o de la residencia de estudiantes.

2\. Las deducciones anteriores, que se aplicarán en la declaración correspondiente al periodo impositivo en que se inicie el curso académico, tendrán como límite el 40 % de la cuota íntegra autonómica. Se asimilan a descendientes aquellas personas vinculadas con el contribuyente por razón de tutela o acogimiento no remunerado, en los términos previstos en la legislación vigente.

La cuantía de la deducción prevista en la letra a) será de 1.920 euros para los contribuyentes cuya base liquidable sea inferior a 37.062 euros.

3\. La deducción prevista en la letra a) del apartado uno no se aplicará cuando concurra cualquiera de los siguientes supuestos:

a) Cuando los estudios no abarquen un curso académico completo o un mínimo de 30 créditos;

b) cuando en la isla de residencia del contribuyente exista oferta educativa pública, diferente de la virtual o a distancia, para la realización de los estudios que determinen el traslado a otro lugar para ser cursados;

c) cuando el contribuyente haya obtenido rentas en el periodo impositivo en el que se origina el derecho a la deducción por importe superior a 46.455 euros; en el supuesto de tributación conjunta, cuando la unidad familiar haya obtenido rentas por importe superior a 61.770 euros;

d) cuando la persona descendiente que origina el derecho a la deducción haya obtenido rentas en el periodo impositivo por importe superior a 8.000 euros.

La deducción prevista en la letra b) del apartado 1 anterior no se aplicará cuando concurran los supuestos previstos en las citadas letras c) y d).

4\. Cuando varios contribuyentes tengan distinto grado de parentesco con quien curse los estudios que originan el derecho a la deducción, solamente podrán practicar la deducción los del grado más cercano.

Cuando dos o más contribuyentes tengan derecho a esta deducción y no opten o no puedan optar por la tributación conjunta, la deducción se prorrateará entre ellos.

**Artículo 7 bis. Deducción por gastos de estudios no superiores.**

1\. Los contribuyentes podrán deducirse las cantidades satisfechas en el periodo impositivo por la adquisición de libros de texto y materiales didácticos, cualquiera que sea su soporte, incluido el digital, transporte, uniforme y comedores escolares, hasta un máximo de 133 euros, por su primer descendiente o adoptado y 66 euros adicionales por cada uno de los restantes, que den lugar a la aplicación del mínimo por descendiente y que se encuentre escolarizado, que cursen estudios de primer y segundo grado de educación infantil, educación básica y educación secundaria posobligatoria previstos en los apartados 3 y 4 del artículo 3 de la Ley Orgánica 2/2006, de 3 de mayo, de Educación.

Esta deducción no se aplicará cuando el contribuyente haya obtenido rentas en el periodo impositivo en el que se origina el derecho a la deducción por importe superior a 46.455 euros; en el supuesto de tributación conjunta, cuando la unidad familiar haya obtenido rentas por importe superior a 61.770 euros.

Se asimilan a descendientes aquellas personas vinculadas con el contribuyente por razón de tutela o acogimiento no remunerado, en los términos previstos en la legislación vigente.

El gasto se deberá justificar a través de factura, que debe cumplir todas las condiciones establecidas en el reglamento por el que se regulan las obligaciones de facturación, aprobado por el Real Decreto 1619/2012, de 30 de noviembre. La factura recibida por el contribuyente deberá conservarse durante el plazo de prescripción, admitiéndose copia de esta en el supuesto de que dos o más contribuyentes tengan derecho a la deducción y no opten, o no puedan optar, por la tributación conjunta.

2\. Cuando varios contribuyentes tengan distinto grado de parentesco con quien curse los estudios que originan el derecho a la deducción, solamente podrán practicar la deducción los de grado más cercano.

Cuando dos o más contribuyentes tengan derecho a esta deducción, la deducción se prorrateará entre ellos por partes iguales.

Las notas de consolidación del BOE (`<small>`) no se transcriben: no son texto del precepto y su redacción
vigente en 2026 es la del cuerpo copiado arriba.

## 1. Reglas de traducción aplicadas

| Fórmula del BOE | Operador | Fuente |
| :--- | :--- | :--- |
| «menor de 25 años» (art. 7.1) | `completed_age < 25`, en años cumplidos a la fecha de devengo | ADR 003 §1.1 y ADR 002: el valor exacto queda fuera |
| «sea inferior a 37.062 euros» (art. 7.2) | `taxpayer_taxable_base < $37,062.00` (`<`, no `<=`) | ADR 006 §6 y ADR 003 §1.1 |
| «por importe superior a 46.455 euros» (art. 7.3.c) y «superior a 61.770 euros» (conjunta) | `general + savings > 46,455.00` o `> 61,770.00`: el valor exacto **sí** da derecho | ADR 003 §1.1, fila «superior a» |
| «por importe superior a 8.000 euros» (art. 7.3.d) | `student_income > $8,000.00`: 8.000,00 exactos **sí** dan derecho | ADR 003 §1.1 |
| «tendrán como límite el 40 % de la cuota íntegra autonómica» (art. 7.2) | `quota_limit = 40 % × regional_gross_tax`, redondeado a céntimos una sola vez | lectura literal y ADR 003 §3.d |
| «1.800 euros con carácter general» / «1.920 euros» (art. 7.1.a y 7.2) | importe único de la letra a), **no acumulable**: 1.920 sustituye a 1.800 | lectura literal del art. 7.2 |
| «900 euros» (art. 7.1.b) | importe de la letra b), sin incremento por base liquidable | art. 7.2, que solo incrementa «la prevista en la letra a)» |
| «prorrateará entre ellos» (arts. 7.4 y 7 bis.2) | división en `decimal` y una sola conversión a `money` al final | ADR 003 §3.c.1 y §3.d; `AGENTS.md` §5.4 |
| `taxpayers_sharing_deduction` = 0 (fuera de dominio) | divisor protegido a 1 (`Integer.max of (n, 1)`) | convención del fragmento (`zero_divisor_fields` del ticket) |
| toda deducción en cuota y cada sumando | suelo `$0`, por sumando y en el total | ADR 003 §4.1 |
| «hasta un máximo de 133 euros (…) y 66 euros adicionales por cada uno de los restantes» (art. 7 bis.1) | límite único por declaración `133 + 66 × (n − 1)` | lectura literal: los 66 son «adicionales» sobre el primer descendiente |

### 1.1 Cómo se compone el art. 7

1. **Art. 7.1 — sujeto y requisitos**: descendiente o adoptado «soltero», «menor de 25 años», «que
   dependa económicamente». Sin los tres, no hay deducción aunque el estudio sea fuera de la isla.
2. **Art. 7.1.a) o b) — hecho que fija la cuantía**: estudios fuera de la isla de residencia → letra a)
   (1.800, o 1.920 si la base liquidable es inferior a 37.062); estudios en la misma isla con traslado de
   domicilio → letra b) (900). Son supuestos alternativos: si no concurre ninguno, la cuantía es 0.
3. **Art. 7.3 — exclusiones**: las letras a) y b) del apartado 3 excluyen **solo** la letra a) del
   apartado 1; las letras c) y d) excluyen **las dos**. El párrafo final lo dice expresamente para la
   letra b) («no se aplicará cuando concurran los supuestos previstos en las citadas letras c) y d)»).
4. **Art. 7.2 — límite**: 40 % de la cuota íntegra autonómica sobre la suma de las cuantías de todos los
   descendientes de la declaración.
5. **Art. 7.4 — prorrateo**: entre los contribuyentes con derecho, cuando no declaren conjuntamente.

### 1.2 Cómo se compone el art. 7 bis

1. **Art. 7 bis.1 — cuantía**: la suma de las cantidades satisfechas por los descendientes escolarizados,
   con un **límite único por declaración** de 133 euros por el primer descendiente y 66 más por cada uno de
   los restantes: `133 + 66 × (n − 1)`.
2. **Art. 7 bis.1, párrafo segundo — límite de renta**: por encima de 46.455 euros (61.770 en conjunta) la
   deducción no se aplica; no hay reducción proporcional.
3. **Art. 7 bis.2 — prorrateo por partes iguales** entre los contribuyentes con derecho.

## 2. Cuentas a mano

### 2.1 Art. 7 — cuantía por descendiente antes del tope y del prorrateo

| Supuesto | Requisitos del art. 7.3 | Cadena exacta | Cuantía |
| :--- | :--- | :--- | ---: |
| Letra a), base liquidable ≥ 37.062,00 | 3.a) y 3.b) no concurrentes; 3.c) y 3.d) no concurrentes | art. 7.1.a) | $1,800.00 |
| Letra a), base liquidable < 37.062,00 | ídem | art. 7.2, párrafo segundo, que sustituye 1.800 por 1.920 | $1,920.00 |
| Letra b) | solo 3.c) y 3.d) no concurrentes; 3.a) y 3.b) son indiferentes | art. 7.1.b) | $900.00 |
| Letra a) con 3.a) o 3.b) concurrentes | — | exclusión | $0.00 |
| Letra a) o b) con 3.c) o 3.d) concurrentes | — | exclusión | $0.00 |
| Ni letra a) ni letra b) | — | ningún supuesto del art. 7.1 | $0.00 |

### 2.2 Art. 7.2 — tope del 40 % de la cuota íntegra autonómica

Con un descendiente de letra a) cuya cuantía es 1.920,00 y base liquidable inferior al umbral:

| Cuota íntegra autonómica | 40 % exacto | Tope a céntimos | Salida |
| ---: | ---: | ---: | ---: |
| $0.00 | 0,00 | $0.00 | $0.00 |
| $0.01 | 0,004 | $0.00 | $0.00 |
| $4,499.97 | 1.799,988 | $1,799.99 | $1,799.99 |
| $4,500.00 | 1.800,00 | $1,800.00 | $1,800.00 |
| $4,500.03 | 1.800,012 | $1,800.01 | $1,800.01 |
| $4,800.00 | 1.920,00 | $1,920.00 | $1,920.00 (el tope iguala la cuantía) |
| $4,800.03 | 1.920,012 | $1,920.01 | $1,920.00 (manda la cuantía) |
| $6,000.00 | 2.400,00 | $2,400.00 | $1,920.00 (caso de control del ADR 006 §6) |
| −$1,000.00 | −400,00 | −$400.00 | $0.00 (suelo del ADR 003 §4.1) |

### 2.3 Art. 7 bis.1 — límite por número de descendientes

| Descendientes `n` | Cadena | Límite |
| ---: | :--- | ---: |
| 1 | 133 + 66 × 0 | $133.00 |
| 2 | 133 + 66 × 1 | $199.00 |
| 3 | 133 + 66 × 2 | $265.00 |

### 2.4 Prorrateo con un solo redondeo

| Art. | Cuantía antes de repartir | `n` | Cociente exacto | Esperado | Redondeo por elemento (prohibido) |
| :--- | ---: | ---: | :--- | ---: | ---: |
| 7.1.a | 1.800,00 + 1.800,00 = 3.600,00 | 7 | 514,285714… | $514.29 | 257,14 × 2 = $514.28 |
| 7.1.a | 1.920,00 + 1.920,00 = 3.840,00 | 7 | 548,571428… | $548.57 | 274,29 × 2 = $548.58 |
| 7.1.b | 900,00 | 3 | 300,00 | $300.00 | $300.00 |
| 7 bis.1 | 133,00 (límite) | 3 | 44,333… | $44.33 | $44.33 |
| 7 bis.1 | 265,00 (límite) | 2 | 132,50 | $132.50 | $132.50 |
| 7 bis.1 | 133,00 (límite) | 6 | 22,1666… | $22.17 | $22.17 |
| 7 bis.1 | 199,00 (límite) | 3 | 66,333… | $66.33 | $66.33 |

Las dos primeras filas discriminan el redondeo único del redondeo por descendiente: el cociente exacto
se arrastra en `decimal` y se convierte a `money` una sola vez al final (ADR 003 §3.d).

## 3. Orden de la cadena y excepciones que prevalecen

1. **Art. 7.1 (soltería, edad, dependencia) → art. 7.1.a) y b).** Sin los tres requisitos personales no
   hay cuantía, aunque el traslado concurra (H30 a H34: edad 24, 25 y 26, no soltero, no dependiente
   económicamente).
2. **Art. 7.2, párrafo segundo → art. 7.1.a).** Los 1.920 euros **sustituyen** a los 1.800: no se suman.
   Un caso que devolviera 3.720,00 delataría la lectura acumulativa.
3. **Art. 7.3.a) y 7.3.b) → solo letra a).** Un descendiente de letra b) con el curso incompleto y con
   oferta pública en su isla sigue cobrando 900,00 (caso H11).
4. **Art. 7.3.c) y 7.3.d) → las dos letras.** El límite de renta del contribuyente y el del descendiente
   anulan la letra a) y la letra b) por igual (H19, H20, H23, H27).
5. **Art. 7.2, párrafo primero (40 %) → cuantía ya prorrateada.** El tope es de la cuota del contribuyente
   que declara, así que se aplica **después** del reparto (H51: 1.920 / 2 = 960,00 frente al tope de 800,00
   da 800,00; aplicar el tope antes del reparto daría 400,00).
6. **Art. 7 bis.1, límite → cantidades satisfechas.** El límite es único por declaración y crece con los
   descendientes; no es un tope por descendiente (N27 y N28).
7. **Art. 7 bis.1, párrafo segundo (renta) → todo el art. 7 bis.** Por encima del umbral, 0,00 aunque
   haya facturas por el importe máximo (N17, N19, N21).

## 4. Fronteras y clases de entrada cubiertas

| Frontera del ticket | `u − 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- |
| $37,062.00 (art. 7.2) | 37.061,99 → $1,920.00 (H03) | 37.062,00 → $1,800.00 (H04) | 37.062,01 → $1,800.00 (H05) |
| $8,000.00 (art. 7.3.d) | 7.999,99 → $1,920.00 (H17) | 8.000,00 → $1,920.00 (H18) | 8.000,01 → $0.00 (H19) |
| $46,455.00 (art. 7.3.c, individual) | 46.454,99 → $1,920.00 (H21) | 46.455,00 → $1,920.00 (H22) | 46.455,01 → $0.00 (H23) |
| $61,770.00 (art. 7.3.c, conjunta) | 61.769,99 → $1,920.00 (H25) | 61.770,00 → $1,920.00 (H26) | 61.770,01 → $0.00 (H27) |
| $46,455.00 / $61,770.00 en el art. 7 bis | 46.454,99 no se prueba (misma regla) | 46.455,00 → $100.00 (N16); 61.770,00 → $100.00 (N18) | 46.455,01 → $0.00 (N17); 61.770,01 → $0.00 (N19) |
| $1,800.00 (art. 7.1.a) | cuota 4.499,97 → $1,799.99 (H38) | cuota 4.500,00 → $1,800.00 (H37) | cuota 4.500,03 → $1,800.01 (H39) |
| $1,920.00 (art. 7.2) | cuota 4.799,97 → $1,919.99 (H54) | cuota 4.800,00 → tope igual a la cuantía, $1,920.00 (H40); base 37.061,99 → $1,920.00 (H03) | cuota 4.800,03 → tope $1,920.01 y manda la cuantía, $1,920.00 (H41) |
| $900.00 (art. 7.1.b) | no existe: 900 es una cifra legal fija y no hay término contiguo salvo el prorrateo, 900,00 / 2 = $450.00 y 900,00 / 3 = $300.00 (H48) | 900,00 (H10) | ídem: la letra b) no tiene incremento por base liquidable (H13) ni por las exclusiones 3.a) y 3.b) (H11) |
| $133.00 (art. 7 bis.1) | 132,99 → $132.99 (N03) | 133,00 → $133.00 (N04) | 133,01 → $133.00 (N05) |
| $66.00 (art. 7 bis.1, adicional) | 198,99 con dos descendientes → $198.99 (N07) | 199,00 → $199.00 (N08) | 199,01 → $199.00 (N09) |
| 40 % (art. 7.2) | tope $1,799.99 (H38) y $1,919.99 (H54) | tope $1,800.00 (H37) y $1,920.00 = cuantía con cuota 4.800,00 (H40) | tope $1,800.01 (H39) y $1,920.01, que no recorta (H41) |
| 25 años (art. 7.1) | 24 años → $1,920.00 (H30) | 25 años → $0.00 (H31) | 26 años → $0.00 (H32) |
| $0 (suelo de toda deducción) | — | $0.00 (H01, H35, H42, N01, N13, N14) | $0.01 de cuota → tope $0.00 (H36) |

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `empty_and_singleton_list` | `students` vacía (H01) y con un solo elemento (H02 y siguientes); `school_expenses` vacía (N01) y con un solo elemento (N02 y siguientes) |
| `negative_money` | `taxpayer_taxable_base` −$5,000.00 (H09); `student_income` −$100.00 (H52); `regional_gross_tax` −$1,000.00 (H42); `savings_tax_base` −$10,000.00 (H53); `deductible_expenses` −$50.00 (N14 y N15); bases negativas (N22) |
| `zero_divisor` | `taxpayers_sharing_deduction` = 0 en `CanariasHigherEducationStudent` (H47) y en `CanariasSchoolExpense` (N25) |
| `boundary_dates` (no declarada) | no aplica: la interfaz congelada no tiene ninguna entrada de fecha (la edad llega como `completed_age` entero) |

## 5. Casos

Cada bloque lleva su cálculo a mano. Los importes entre paréntesis son intermedios y no se imprimen.

### 5.1 Art. 7.2 — cuantía de la letra a) y frontera de los 37.062 euros

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H01_Empty_Students:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H01_Empty_Students:
  # Lista vacía de descendientes: no hay hecho que origine la deducción.
  # art. 7.1.a) y b) operan «por cada descendiente». La cuota íntegra es 10.000,00 y su 40 %
  # son 4.000,00, pero sin descendientes no hay cuantía: 0,00.
  definition result.students equals
      []
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H02_LetterA_Base_30000_1920:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H02_LetterA_Base_30000_1920:
  # Art. 7.1.a) con base liquidable 30.000,00 < 37.062,00: la cuantía es la del
  # art. 7.2, párrafo segundo, 1.920,00 (sustituye a 1.800,00, no se suma).
  # Tope: 40 % × 10.000,00 = 4.000,00, no recorta.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H03_Base_37061_99_1920:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H03_Base_37061_99_1920:
  # u − 0,01 del umbral del art. 7.2: 37.061,99 < 37.062,00 → 1.920,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $37,061.99
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H04_Base_37062_00_1800:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H04_Base_37062_00_1800:
  # u del umbral: «sea inferior a 37.062 euros» excluye el valor exacto (ADR 003 §1.1 y
  # ADR 006 §6) → 1.800,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $37,062.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,800.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H05_Base_37062_01_1800:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H05_Base_37062_01_1800:
  # u + 0,01 del umbral: 37.062,01 ya no es inferior → 1.800,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $37,062.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,800.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H06_Adr006_Control_37062_1800:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H06_Adr006_Control_37062_1800:
  # Caso de control del ADR 006 §6, primera mitad: base liquidable general 30.000,00 más
  # del ahorro 7.062,00 = 37.062,00 exactos. El tope es 40 % × 6.000,00 = 2.400,00 y no
  # recorta. Esperado 1.800,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $37,062.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $7,062.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $6,000.00
  assertion result.higher_education_deduction = $1,800.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H07_Adr006_Control_37061_99_1920:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H07_Adr006_Control_37061_99_1920:
  # Caso de control del ADR 006 §6, segunda mitad: 30.000,00 + 7.061,99 = 37.061,99 →
  # 1.920,00. La frontera vale 120,00 euros y se mide en el céntimo.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $37,061.99
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $7,061.99
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $6,000.00
  assertion result.higher_education_deduction = $1,920.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H08_Base_Zero_1920:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H08_Base_Zero_1920:
  # Frontera $0 de la base liquidable: 0,00 < 37.062,00 → 1.920,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H09_Base_Negative_1920:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H09_Base_Negative_1920:
  # Clase negative_money: base liquidable −$5,000.00 (fuera de dominio) sigue siendo
  # inferior a 37.062,00 → 1.920,00. No hay suelo que aplicar a la base, solo a la deducción.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals -$5,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H10_LetterB_900:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H10_LetterB_900:
  # Art. 7.1.b): estudios en la misma isla con traslado de domicilio a vivienda arrendada,
  # colegio mayor o residencia de estudiantes → 900,00, con el resto de requisitos del
  # art. 7.1 y sin exclusión del art. 7.3.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: false -- moved_domicile_within_the_island: true -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H11_LetterB_Ignores_Art_7_3_A_And_B:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H11_LetterB_Ignores_Art_7_3_A_And_B:
  # Párrafo final del art. 7.3: la letra b) del apartado 1 «no se aplicará cuando concurran
  # los supuestos previstos en las citadas letras c) y d)», y solo esas. Con el curso
  # incompleto y con oferta pública en la isla, la letra b) sigue dando 900,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: false -- moved_domicile_within_the_island: true -- full_course_or_minimum_30_credits: false -- public_offering_on_residence_island: true -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H12_LetterB_No_Move_0:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H12_LetterB_No_Move_0:
  # Sin traslado de domicilio no concurre ninguno de los dos supuestos del art. 7.1:
  # ni la letra a) (los estudios son en la misma isla) ni la letra b) → 0,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: false -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H13_LetterB_Base_Zero_No_Uplift:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H13_LetterB_Base_Zero_No_Uplift:
  # El incremento a 1.920 del art. 7.2 alcanza solo a «la deducción prevista en la letra a)»:
  # con base liquidable 0,00 la letra b) sigue en 900,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: false -- moved_domicile_within_the_island: true -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H14_Neither_A_Nor_B_0:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H14_Neither_A_Nor_B_0:
  # Estudios en la isla de residencia sin traslado y sin ser de letra a): ningún supuesto
  # del art. 7.1 concurre → 0,00, aunque todo lo demás esté en orden.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: false -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H15_LetterA_Incomplete_Course_0:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H15_LetterA_Incomplete_Course_0:
  # Art. 7.3.a): «cuando los estudios no abarquen un curso académico completo o un mínimo de
  # 30 créditos» → excluye la letra a): 0,00 y no se reconduce a los 900 de la letra b).
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: false -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H16_LetterA_Public_Offering_0:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H16_LetterA_Public_Offering_0:
  # Art. 7.3.b): existe oferta educativa pública en la isla de residencia para esos estudios
  # → excluye la letra a): 0,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: true -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H17_Student_Income_7999_99_1920:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H17_Student_Income_7999_99_1920:
  # u − 0,01 del umbral del art. 7.3.d: rentas del descendiente 7.999,99, no superiores a
  # 8.000 → 1.920,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $7,999.99 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H18_Student_Income_8000_00_1920:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H18_Student_Income_8000_00_1920:
  # u del umbral del art. 7.3.d: «por importe superior a 8.000 euros»; 8.000,00 exactos no
  # son superiores (ADR 003 §1.1) → 1.920,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $8,000.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H19_Student_Income_8000_01_0:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H19_Student_Income_8000_01_0:
  # u + 0,01 del umbral del art. 7.3.d: 8.000,01 > 8.000 → excluye la letra a): 0,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $8,000.01 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H20_LetterB_Student_Income_8000_01_0:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H20_LetterB_Student_Income_8000_01_0:
  # Art. 7.3.d) aplica también a la letra b) (párrafo final del art. 7.3): rentas del
  # descendiente 8.000,01 > 8.000 → 0,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: false -- moved_domicile_within_the_island: true -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $8,000.01 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H21_Contributor_Income_46454_99_1920:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H21_Contributor_Income_46454_99_1920:
  # u − 0,01 del umbral individual del art. 7.3.c: 30.000,00 + 16.454,99 = 46.454,99,
  # no superior a 46.455 → 1.920,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $16,454.99
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H22_Contributor_Income_46455_00_1920:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H22_Contributor_Income_46455_00_1920:
  # u del umbral individual: 30.000,00 + 16.455,00 = 46.455,00 exactos, y el precepto exige
  # «importe superior a 46.455 euros» → sigue dando derecho: 1.920,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $16,455.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H23_Contributor_Income_46455_01_0:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H23_Contributor_Income_46455_01_0:
  # u + 0,01 del umbral individual: 46.455,01 > 46.455 → excluye la letra a): 0,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $16,455.01
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H24_LetterB_Contributor_Income_46455_00_900:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H24_LetterB_Contributor_Income_46455_00_900:
  # El umbral individual del art. 7.3.c) aplica a la letra b): con 46.455,00 exactos no se
  # supera el límite y la letra b) da 900,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: false -- moved_domicile_within_the_island: true -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $16,455.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H25_Joint_Income_61769_99_1920:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H25_Joint_Income_61769_99_1920:
  # u − 0,01 del umbral de tributación conjunta: 40.000,00 + 21.769,99 = 61.769,99 ≤ 61.770
  # → 1.920,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $21,769.99
  definition result.filing_mode equals Joint
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H26_Joint_Income_61770_00_1920:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H26_Joint_Income_61770_00_1920:
  # u del umbral de conjunta: 61.770,00 exactos no son «importe superior» → 1.920,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $21,770.00
  definition result.filing_mode equals Joint
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H27_Joint_Income_61770_01_0:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H27_Joint_Income_61770_01_0:
  # u + 0,01 del umbral de conjunta: 61.770,01 > 61.770 → 0,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $21,770.01
  definition result.filing_mode equals Joint
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H28_Joint_Uses_61770:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H28_Joint_Uses_61770:
  # La renta de 61.770,00 exactos se mide con el umbral de la conjunta (61.770) y no con el
  # individual (46.455): 0,00 + 0,00 no aplica; el caso da 1.920,00. Si el módulo usara
  # siempre el umbral individual, este caso saldría 0,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.00
  definition result.filing_mode equals Joint
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H29_Individual_Uses_46455_0:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H29_Individual_Uses_46455_0:
  # El mismo 61.770,00 en tributación individual supera los 46.455 euros → 0,00. Emparejado
  # con H28 fija qué umbral rige en cada modalidad de declaración.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H30_Age_24_1920:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H30_Age_24_1920:
  # Art. 7.1: «menor de 25 años». Con 24 años cumplidos al devengo se cumple → 1.920,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 24 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H31_Age_25_0:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H31_Age_25_0:
  # u del umbral de edad: 25 años cumplidos no son «menor de 25 años» (ADR 002 y
  # ADR 003 §1.1) → 0,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 25 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H32_Age_26_0:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H32_Age_26_0:
  # u + 1 del umbral de edad: 26 años → 0,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 26 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H33_Not_Single_0:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H33_Not_Single_0:
  # Art. 7.1 exige «descendiente o adoptado soltero»: si no lo es, no hay deducción.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: false -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H34_Not_Economically_Dependent_0:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H34_Not_Economically_Dependent_0:
  # Art. 7.1 exige que el descendiente «dependa económicamente» del contribuyente: sin
  # dependencia económica, 0,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: false -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H35_Quota_Zero_0:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H35_Quota_Zero_0:
  # Frontera $0 del tope: 40 % × 0,00 = 0,00 y el art. 7.2 lo aplica como límite → 0,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $0.00
  assertion result.higher_education_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H36_Quota_One_Cent_0:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H36_Quota_One_Cent_0:
  # Frontera $0,01 del tope: 40 % × 0,01 = 0,004, que a céntimos es 0,00 → la deducción
  # queda en 0,00. Un módulo que redondease al alza daría 0,01.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $0.01
  assertion result.higher_education_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H37_Quota_4500_1800:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H37_Quota_4500_1800:
  # Tope igual a 1.800,00: 40 % × 4.500,00 = 1.800,00 y recorta la cuantía de 1.920,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $4,500.00
  assertion result.higher_education_deduction = $1,800.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H38_Quota_4499_97_1799_99:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H38_Quota_4499_97_1799_99:
  # u − 0,01 del tope de 1.800,00: 40 % × 4.499,97 = 1.799,988 → 1.799,99 (redondeo único
  # al céntimo, ADR 003 §3.d) → 1.799,99.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $4,499.97
  assertion result.higher_education_deduction = $1,799.99
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H39_Quota_4500_03_1800_01:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H39_Quota_4500_03_1800_01:
  # u + 0,01 del tope de 1.800,00: 40 % × 4.500,03 = 1.800,012 → 1.800,01.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $4,500.03
  assertion result.higher_education_deduction = $1,800.01
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H40_Quota_4800_1920:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H40_Quota_4800_1920:
  # El tope coincide exactamente con la cuantía: 40 % × 4.800,00 = 1.920,00. El límite no
  # recorta cuando iguala, y la cuantía es la del art. 7.2 (base 30.000,00).
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $4,800.00
  assertion result.higher_education_deduction = $1,920.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H41_Quota_4800_03_1920:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H41_Quota_4800_03_1920:
  # Tope 40 % × 4.800,03 = 1.920,012 → $1,920.01, por encima de la cuantía: manda la
  # cuantía, 1.920,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $4,800.03
  assertion result.higher_education_deduction = $1,920.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H54_Quota_4799_97_1919_99:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H54_Quota_4799_97_1919_99:
  # u − 0,01 del tope de 1.920,00: 40 % × 4.799,97 = 1.919,988 → $1,919.99, que queda
  # por debajo de la cuantía de 1.920,00 (base 30.000,00 < 37.062,00) y por tanto recorta.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $4,799.97
  assertion result.higher_education_deduction = $1,919.99
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H42_Quota_Negative_0:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H42_Quota_Negative_0:
  # Clase negative_money en el tope: 40 % × (−1.000,00) = −400,00; el mínimo entre la
  # cuantía y un tope negativo es negativo y el suelo de $0 del ADR 003 §4.1 lo lleva a 0,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals -$1,000.00
  assertion result.higher_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H43_Two_Students_LetterA_3840:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H43_Two_Students_LetterA_3840:
  # Dos descendientes de letra a) con base 30.000,00: 1.920,00 + 1.920,00 = 3.840,00.
  # Tope 40 % × 20.000,00 = 8.000,00, no recorta.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 };
       Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $20,000.00
  assertion result.higher_education_deduction = $3,840.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H44_One_A_One_B_2820:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H44_One_A_One_B_2820:
  # Un descendiente de letra a) (1.920,00, base 30.000,00 < 37.062,00) y otro de letra b)
  # (900,00): 1.920,00 + 900,00 = 2.820,00. Tope 4.000,00, no recorta.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 };
       Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: false -- moved_domicile_within_the_island: true -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $2,820.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H45_Sharing_7_Two_1800_514_29:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H45_Sharing_7_Two_1800_514_29:
  # Prorrateo del art. 7.4 con una sola conversión a `money`. Base 40.000,00 ≥ 37.062,00, así
  # que cada descendiente vale 1.800,00: (1.800,00 + 1.800,00) / 7 = 3.600,00 / 7 =
  # 514,285714… → 514,29. Redondear por descendiente daría 257,14 × 2 = 514,28.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 7 };
       Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 7 }]
  definition result.taxpayer_taxable_base equals $40,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $514.29
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H46_Sharing_7_Two_1920_548_57:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H46_Sharing_7_Two_1920_548_57:
  # El mismo reparto con la cuantía de 1.920,00 (base 30.000,00): (1.920,00 + 1.920,00) / 7
  # = 3.840,00 / 7 = 548,571428… → 548,57. Redondear por descendiente daría
  # 274,29 × 2 = 548,58.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 7 };
       Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 7 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $548.57
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H47_Sharing_Zero_Protected_1920:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H47_Sharing_Zero_Protected_1920:
  # Clase zero_divisor: `taxpayers_sharing_deduction` = 0 está fuera de dominio; el divisor
  # se blinda con `Integer.max of (n, 1)` (ADR 003 §3.e y convención del fragmento) y la
  # deducción es la íntegra, 1.920,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 0 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H48_LetterB_Sharing_3_300:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H48_LetterB_Sharing_3_300:
  # Prorrateo del art. 7.4 sobre la letra b): 900,00 / 3 = 300,00 exactos.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: false -- moved_domicile_within_the_island: true -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 3 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H49_One_Disqualified_Among_Two_1920:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H49_One_Disqualified_Among_Two_1920:
  # Con un descendiente de 25 años (sin derecho) y otro de 20 con todo en orden, solo suma
  # el segundo: 0,00 + 1.920,00 = 1.920,00. Tope 8.000,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 25 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 };
       Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $20,000.00
  assertion result.higher_education_deduction = $1,920.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H50_None_Qualifies_0:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H50_None_Qualifies_0:
  # Ninguno de los dos descendientes cumple: uno por edad (art. 7.1) y otro por el
  # art. 7.3.a). La suma es 0,00 y el tope no inventa importe.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 25 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 };
       Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: false -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H51_Quota_Limit_After_Prorateo_800:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H51_Quota_Limit_After_Prorateo_800:
  # Orden de la cadena: el art. 7.4 reparte primero (1.920,00 / 2 = 960,00) y luego el
  # art. 7.2 limita la deducción del contribuyente al 40 % de SU cuota íntegra autonómica:
  # 40 % × 2.000,00 = 800,00 → 800,00. Aplicar el tope antes del reparto daría 400,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 2 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $2,000.00
  assertion result.higher_education_deduction = $800.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H52_Student_Income_Negative_1920:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H52_Student_Income_Negative_1920:
  # Clase negative_money en las rentas del descendiente: −$100.00 no supera los 8.000 euros
  # del art. 7.3.d) → 1.920,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: true -- moved_domicile_within_the_island: false -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: -$100.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $1,920.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_H53_Income_Limit_Boundary_With_LetterB_And_Negative_Savings:
  output result scope Canarias_study_expense_deductions.CanariasHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_H53_Income_Limit_Boundary_With_LetterB_And_Negative_Savings:
  # Bases negativas en el ahorro: 50.000,00 + (−10.000,00) = 40.000,00 ≤ 46.455 → la letra
  # b) da 900,00. Una implementación que sumara en valor absoluto daría 0,00.
  definition result.students equals
      [Canarias_study_expense_deductions.CanariasHigherEducationStudent { -- studies_outside_residence_island: false -- moved_domicile_within_the_island: true -- full_course_or_minimum_30_credits: true -- public_offering_on_residence_island: false -- student_income: $0.00 -- completed_age: 20 -- single: true -- economically_dependent: true -- taxpayers_sharing_deduction: 1 }]
  definition result.taxpayer_taxable_base equals $30,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals -$10,000.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $10,000.00
  assertion result.higher_education_deduction = $900.00
```

### 5.2 Art. 7 bis — cantidades satisfechas, límite por descendientes y frontera de renta

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N01_Empty_Expenses:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N01_Empty_Expenses:
  # Lista vacía de gastos: no hay cantidades satisfechas ni descendiente que dé derecho al
  # mínimo por descendientes → 0,00. Prueba que el contador interno de descendientes es 0
  # y el límite no se inventa (133 + 66 × (−1) sería un límite negativo).
  definition result.school_expenses equals
      []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N02_Singleton_100:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N02_Singleton_100:
  # Lista de un solo elemento: cantidades satisfechas 100,00, por debajo del límite de un
  # descendiente (133,00) → 100,00.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N03_Singleton_132_99:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N03_Singleton_132_99:
  # u − 0,01 del límite de 133,00: 132,99 < 133,00 → manda el gasto, 132,99.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $132.99 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $132.99
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N04_Singleton_133_00:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N04_Singleton_133_00:
  # u del límite: «hasta un máximo de 133 euros» incluye el valor exacto (ADR 003 §1.1)
  # → 133,00.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $133.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $133.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N05_Singleton_133_01:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N05_Singleton_133_01:
  # u + 0,01 del límite: 133,01 recortado al máximo de 133,00 → 133,00.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $133.01 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $133.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N06_Singleton_200_Capped:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N06_Singleton_200_Capped:
  # Un descendiente con 200,00 de facturas: el límite de 133,00 recorta → 133,00.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $200.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $133.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N07_Two_Expenses_198_99:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N07_Two_Expenses_198_99:
  # Dos descendientes: límite 133 + 66 × 1 = 199,00. Gasto 98,99 + 100,00 = 198,99,
  # por debajo del límite → 198,99. Es el u − 0,01 del límite de dos descendientes.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $98.99 -- taxpayers_sharing_deduction: 1 };
       Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $198.99
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N08_Two_Expenses_199_00:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N08_Two_Expenses_199_00:
  # u del límite de dos descendientes: 99,00 + 100,00 = 199,00 = 133 + 66 → 199,00.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $99.00 -- taxpayers_sharing_deduction: 1 };
       Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $199.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N09_Two_Expenses_199_01:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N09_Two_Expenses_199_01:
  # u + 0,01: 199,01 recortado a 199,00 → 199,00.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $99.01 -- taxpayers_sharing_deduction: 1 };
       Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $199.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N10_Three_Expenses_264_99:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N10_Three_Expenses_264_99:
  # Tres descendientes: límite 133 + 66 × 2 = 265,00. Gasto 64,99 + 100,00 + 100,00 =
  # 264,99 → 264,99.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $64.99 -- taxpayers_sharing_deduction: 1 };
       Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 1 };
       Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $264.99
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N11_Three_Expenses_265_00:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N11_Three_Expenses_265_00:
  # u del límite de tres descendientes: 265,00 = 133 + 66 + 66 → 265,00.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $65.00 -- taxpayers_sharing_deduction: 1 };
       Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 1 };
       Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $265.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N12_Three_Expenses_300_00:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N12_Three_Expenses_300_00:
  # Gasto 300,00 con tres descendientes: 265,00 de límite → 265,00. Un tope por
  # descendiente de 133 daría 399,00 y uno de 133 único daría 133,00.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 1 };
       Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 1 };
       Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $265.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N13_Expense_Zero:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N13_Expense_Zero:
  # Frontera $0 de las cantidades satisfechas: un descendiente sin gasto no consume límite
  # ni genera importe → 0,00.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $0.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N14_Negative_Expense_0:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N14_Negative_Expense_0:
  # Clase negative_money: −$50.00 de gasto es «cantidades satisfechas» imposibles; el suelo
  # de $0 del ADR 003 §4.1 sobre cada sumando deja la deducción en 0,00 y no en −50,00.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: -$50.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N15_Mixed_Expenses_100:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N15_Mixed_Expenses_100:
  # Dos descendientes, uno con −$50.00: el suelo se aplica a cada sumando (ADR 003 §4.1),
  # así que suma 100,00 + 0,00 = 100,00. Acotar solo el total daría 50,00.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 1 };
       Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: -$50.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N16_Income_46455_00_100:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N16_Income_46455_00_100:
  # u del umbral de renta del art. 7 bis.1, párrafo segundo: 30.000,00 + 16.455,00 =
  # 46.455,00 exactos, y el precepto exige «importe superior» → 100,00.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $16,455.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N17_Income_46455_01_0:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N17_Income_46455_01_0:
  # u + 0,01 del umbral individual: 46.455,01 > 46.455 → la deducción no se aplica: 0,00,
  # aunque las facturas existan.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $16,455.01
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N18_Joint_Income_61770_00_100:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N18_Joint_Income_61770_00_100:
  # u del umbral de conjunta: 40.000,00 + 21.770,00 = 61.770,00 exactos → 100,00.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $21,770.00
  definition result.filing_mode equals Joint
  assertion result.non_higher_education_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N19_Joint_Income_61770_01_0:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N19_Joint_Income_61770_01_0:
  # u + 0,01 del umbral de conjunta: 61.770,01 → 0,00.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $21,770.01
  definition result.filing_mode equals Joint
  assertion result.non_higher_education_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N20_Joint_Uses_61770:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N20_Joint_Uses_61770:
  # 61.770,00 en conjunta: el umbral aplicable es el de la unidad familiar (61.770) y no el
  # individual (46.455) → 100,00.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.00
  definition result.filing_mode equals Joint
  assertion result.non_higher_education_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N21_Individual_Uses_46455:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N21_Individual_Uses_46455:
  # El mismo 61.770,00 en individual supera los 46.455 euros → 0,00. Emparejado con N20
  # fija qué umbral rige en cada modalidad.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N22_Negative_Bases_100:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N22_Negative_Bases_100:
  # Clase negative_money en las bases: −1.000,00 + (−500,00) = −1.500,00 está muy por
  # debajo del umbral → 100,00.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals -$500.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N23_Prorateo_200_Over_3_44_33:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N23_Prorateo_200_Over_3_44_33:
  # Un descendiente con 200,00 de gasto: el límite de 133,00 recorta y el art. 7 bis.2
  # reparte por partes iguales entre tres contribuyentes: 133,00 / 3 = 44,333… → 44,33.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $200.00 -- taxpayers_sharing_deduction: 3 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $44.33
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N24_Prorateo_Tres_100_Over_2_132_50:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N24_Prorateo_Tres_100_Over_2_132_50:
  # Tres descendientes con 100,00 cada uno: límite 265,00 y gasto 300,00, así que manda el
  # límite; repartido entre dos: 265,00 / 2 = 132,50.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 2 };
       Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 2 };
       Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 2 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $132.50
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N25_Sharing_Zero_Protected_133:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N25_Sharing_Zero_Protected_133:
  # Clase zero_divisor: `taxpayers_sharing_deduction` = 0 se blinda con
  # `Integer.max of (n, 1)` y la deducción es 133,00 (el límite de un descendiente).
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $200.00 -- taxpayers_sharing_deduction: 0 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $133.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N26_Prorateo_200_Over_6_22_17:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N26_Prorateo_200_Over_6_22_17:
  # Límite 133,00 repartido entre seis contribuyentes: 133,00 / 6 = 22,1666… → 22,17. La
  # cadena va en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.d).
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $200.00 -- taxpayers_sharing_deduction: 6 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $22.17
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N27_Prorateo_Dos_100_Over_3_66_33:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N27_Prorateo_Dos_100_Over_3_66_33:
  # Dos descendientes con 100,00 cada uno: el límite es 199,00 (único por declaración) y el
  # gasto 200,00, así que manda el límite; 199,00 / 3 = 66,333… → 66,33. Un tope de 133,00
  # por descendiente daría 266,00 / 3 = 88,67.
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 3 };
       Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $100.00 -- taxpayers_sharing_deduction: 3 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $66.33
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA14_N28_Two_Expenses_10_And_500_199:
  output result scope Canarias_study_expense_deductions.CanariasNonHigherEducationDeduction

scope Test_Oracle_Canarias_W2CA14_N28_Two_Expenses_10_And_500_199:
  # Dos descendientes con 10,00 y 500,00: la suma 510,00 se recorta al límite de 199,00.
  # Prueba que el límite es uno por declaración y que no se aplica descendiente a
  # descendiente (eso daría 10,00 + 133,00 = 143,00).
  definition result.school_expenses equals
      [Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $10.00 -- taxpayers_sharing_deduction: 1 };
       Canarias_study_expense_deductions.CanariasSchoolExpense { -- deductible_expenses: $500.00 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.non_higher_education_deduction = $199.00
```
