> Using Galicia_school_materials_deduction

# Tests (Oracle) — W2-GA-14 Deducción por adquisición de libros de texto y material escolar

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (BOE-A-2011-18161, commit
`0cf377100bb14930bea220ecc7128940ffb15f5a`), artículo 5, apartado **Veinticinco** (líneas 683-699).
La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/galicia.json`, con huella
`886e3ab5940b233ce8b59e3a24e2e3d7a67d7798e032afe8a89002f18cac750c`.

## 0. Texto del apartado (cita literal)

**Veinticinco. Deducción por la adquisición de libros de texto y material escolar.**

1\. Los contribuyentes podrán deducir de la cuota íntegra autonómica el 15 % de las cantidades
satisfechas en el periodo impositivo para la adquisición de libros de texto editados para educación
primaria y educación secundaria obligatoria y educación especial, así como del material escolar para
dichos niveles educativos, para sus descendientes matriculados en centros docentes sostenidos con
fondos públicos. La deducción tendrá como límite 105 euros por descendiente matriculado.

2\. Para la aplicación de esta deducción solo se tendrán en cuenta aquellos descendientes que den
derecho a la aplicación del mínimo por descendientes establecido por la normativa reguladora del
impuesto, salvo que el pago de las facturas justificativas lo realice la persona progenitora que no
tenga derecho a aplicar ese mínimo.

3\. En caso de que más de un contribuyente tenga derecho a la aplicación de la deducción, se
aplicarán las reglas de prorrateo, convivencia y demás límites previstos en la normativa estatal del
impuesto sobre la renta de las personas físicas.

4\. Para la aplicación de esta deducción se exigirá que la renta per cápita de la unidad familiar sea
igual o inferior a 30.000 euros. Se entenderá por renta per cápita de la unidad familiar el resultado
de dividir la renta de la unidad familiar del ejercicio fiscal inmediatamente anterior entre el número
de miembros computables, teniendo en cuenta que computarán por dos los miembros que acrediten una
discapacidad igual o superior al 33 % o la percepción de una pensión de la Seguridad Social por
incapacidad permanente en los grados de total, absoluta o gran invalidez, o la equivalente de clases
pasivas.

5\. Esta deducción será incompatible con cualquier beca o ayuda pública percibida en el periodo
impositivo del que se trate que cubra la adquisición de libros de texto y material escolar señalados
en el número 1 y que se refieran al mismo curso escolar.

En particular, las personas beneficiarias de la participación en el fondo solidario de libros de
texto y de la percepción de ayudas para la adquisición de libros de texto y material escolar de la
consejería competente en materia de educación no podrán aplicar esta deducción con respecto a los
gastos correspondientes al mismo curso escolar.

6\. La acreditación del gasto por la adquisición de los libros de texto y del material escolar se
realizará mediante la factura detallada de los bienes adquiridos y los justificantes del pago
efectuado mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo, ingreso en
cuenta en entidades de crédito o a través de plataformas de servicios de pagos electrónicos
instantáneos autorizadas en España. En ningún caso darán derecho a practicar esta deducción las
cantidades satisfechas mediante entregas de dinero de curso legal.

## 1. Convenciones con las que se fijan los valores esperados

1. **Fórmula de la deducción.** `min(15 % × base, 105 × descendientes matriculados)`, con dos
   exclusiones que llevan el importe a `$0.00`: la renta per cápita del apartado 4 por encima de
   30.000 euros y la beca o ayuda del apartado 5 del mismo curso. El tope es **de la deducción**, no
   de la base: el apartado 1 dice «La deducción tendrá como límite 105 euros por descendiente
   matriculado», y el Manual práctico de Renta 2025 lo confirma («límite máximo de la deducción de 105
   euros por cada descendiente matriculado»). La base del 15 % no tiene tope en el texto fijado.
2. **«igual o inferior a 30.000 euros»** → `<= 30,000` (ADR 003 §1.1, fila «igual o inferior»):
   30.000,00 € de renta per cápita **cumple** y 30.000,01 € no. Un solo miembro computable basta para
   dejar el cociente en la renta de la unidad familiar, y así se prueba el céntimo exacto.
3. **«igual o superior al 33 %»** es la frontera de la discapacidad que **duplica** el miembro, pero
   no es una entrada de este `scope`: la `catala-metadata` congelada recibe
   `computable_family_members` ya contado por el llamador («los que acrediten discapacidad igual o
   superior al 33 % computan por dos», ADR 003 §4.2). Se prueba por el efecto: la misma renta de
   120.000,00 € no da deducción con 3 miembros computables (40.000,00 € por miembro) y sí la da con 4
   (30.000,00 € exactos), que es el mismo hogar con un miembro que computa por dos.
4. **Un solo redondeo, al céntimo más próximo y mitad al alza** (ADR 003 §3.c.1 y §3.d.1, confirmado
   con las cifras oficiales del Manual en §3.d): el 15 % y la comparación con el tope se arrastran en
   `decimal` y el importe se convierte a `money` una sola vez. **Prohibido truncar** y **prohibido
   redondear en cada paso**: los casos de §3 están elegidos para que un solo paso extra de redondeo o
   un truncamiento cambien el céntimo.
5. **La renta per cápita se compara en `decimal`**, no en `money` (§3.a de ADR 003 y comentario de la
   `catala-metadata` congelada). El cociente no se redondea a céntimos antes de compararlo: los casos
   `Per_Capita_Cent_*` de §6 discriminan exactamente ese céntimo.
6. **Los tres `internal` no se pueden aseverar.** Un test de Catala solo fija las entradas del
   subscope y asevera sus **salidas declaradas**: al intentar definir o aseverar un `internal` el
   `clerk typecheck` rechaza la asignación («Invalid assignment to a subscope variable that is not
   tagged as input or context», el mismo límite que documenta
   `test_madrid_deferred_housing_deductions_oracle.catala_en.md`). Por eso `coefficient` (0,15),
   `maximum_deduction` (105 × descendientes) y `per_capita_family_income` se prueban **por la salida**:
   todos los importes de este fichero son el 15 % de la base con el tope aplicado, y un módulo que se
   saltara el coeficiente, el tope o la comparación fallaría en decenas de casos a la vez.
7. **Suelo en `$0`** (ADR 003 §4.1, regla de las deducciones de la Oleada 2): el importe de una
   deducción en cuota es una minoración y nunca es negativo. Una base negativa del llamador devuelve
   `$0.00`, no un importe que reste de la cuota (§7).
8. **Sin escala autonómica en este ticket.** El apartado 5.Veinticinco es «porcentaje × base con
   tope»; no hay tramos que probar ni columna «Cuota íntegra» que contrastar. La escala del art. 4 y
   su cuadro son del ticket `W2-GA-01` (`test_galicia_scale_oracle.catala_en.md`) y aquí no se
   duplican ni se inventan.

## 2. Aritmética a mano

En todos los casos `family_income` y `computable_family_members` se eligen para que la renta per
cápita quede holgadamente por debajo de 30.000 euros (20.000,00 € con un miembro computable) salvo en
los casos de §6, que es donde se prueba el umbral. Ningún caso lleva beca salvo los de §7.

### 2.1 El 15 % y el redondeo de un solo paso (un descendiente, tope 105,00 €)

| Base | 15 % exacto | Redondeo | Importe |
| ---: | ---: | :--- | ---: |
| `$0.00` | 0,00 | exacto | `$0.00` |
| `$0.01` | 0,0015 | por debajo del céntimo | `$0.00` |
| `$0.04` | 0,006 | sube al primer céntimo | `$0.01` |
| `$0.10` | 0,015 | mitad al alza | `$0.02` |
| `$0.30` | 0,045 | mitad al alza (mitad al par daría 0,04; truncar, 0,04) | `$0.05` |
| `$1.10` | 0,165 | mitad al alza (truncar daría 0,16) | `$0.17` |
| `$4.30` | 0,645 | mitad al alza (mitad al par daría 0,64) | `$0.65` |
| `$33.33` | 4,9995 | acarrea un euro entero | `$5.00` |
| `$100.00` | 15,00 | exacto | `$15.00` |

### 2.2 El límite de 105,00 € por descendiente matriculado

Con un descendiente el tope se agota en una base de `105 ÷ 0,15 = 700,00` euros exactos:

| Punto | Base | 15 % exacto | Tope | Importe |
| :--- | ---: | ---: | ---: | ---: |
| u − 0,01 de la deducción | `$699.90` | 104,985 | 105,00 | `$104.99` |
| u | `$700.00` | 105,00 | 105,00 | `$105.00` |
| u + 0,01 (inalcanzable) | `$700.01` | 105,0015 | 105,00 → muerde | `$105.00` |
| tope mordiendo | `$700.05` | 105,0075 | 105,00 → muerde | `$105.00` |

`$105.01` **es inalcanzable con una base en céntimos**: la primera base que pasa de 105,00 € de
producto es `$700.01` y su producto ya queda recortado por el tope, así que el punto `u + 0,01` se
prueba con la base que lo produce y su resultado es el tope. Lo mismo con dos descendientes (tope
210,00 €: base 1.400,00 €) y con tres (tope 315,00 €: base 2.100,00 €):

| Descendientes | Tope | u − 0,01 de la deducción | u | u + 0,01 de la deducción (inalcanzable) | Tope mordiendo |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `$105.00` | base 699,90 → `$104.99` | base 700,00 → `$105.00` | base 700,01 → `$105.00` | base 700,05 → `$105.00` |
| 2 | `$210.00` | base 1.399,90 → `$209.99` | base 1.400,00 → `$210.00` | base 1.400,10 → `$210.00` | base 1.400,05 → `$210.00` |
| 3 | `$315.00` | base 2.099,90 → `$314.99` | base 2.100,00 → `$315.00` | base 2.100,10 → `$315.00` | base 2.200,00 → `$315.00` |
| 5 | `$525.00` | — | — | — | base 3.000,00 → `$450.00` (no muerde) |

El tope es `105 × descendientes`: con cero descendientes matriculados no hay límite que aplicar y el
importe no puede ser positivo (§5).

**El tope es agregado, no por descendiente.** Con una sola base y `n` descendientes el contrato solo
permite `min(15 % × base, 105 × n)`. Esa lectura coincide con el reparto por descendiente cuando
ningún descendiente agota su propio tope, pero puede dar más cuando uno lo agota y otro no: con dos
descendientes y una base de `$1,100.00` el agregado da 165,00 €, mientras que un reparto 1.000,00 € /
100,00 € daría `min(150,00; 105,00) + 15,00 = 120,00`. El caso `Cap_Aggregate_Two` fija la lectura
del contrato congelado y la duda se escala en el cierre (§11).

### 2.3 Renta per cápita: umbral de 30.000,00 €

| Hogar | Renta | Miembros | Cociente exacto | ¿≤ 30.000? |
| :--- | ---: | ---: | ---: | :--- |
| 1 miembro | `$29,999.99` | 1 | 29.999,99 | sí (u − 0,01) |
| 1 miembro | `$30,000.00` | 1 | 30.000,00 | sí (u) |
| 1 miembro | `$30,000.01` | 1 | 30.000,01 | no (u + 0,01) |
| 3 miembros | `$90,000.00` | 3 | 30.000,00 | sí |
| 3 miembros | `$90,000.03` | 3 | 30.000,01 | no |
| 3 miembros | `$90,000.01` | 3 | 30.000,003333… | **no** (el redondeo a `money` diría que sí) |
| 4 miembros | `$120,000.00` | 4 | 30.000,00 | sí |
| 4 miembros | `$120,000.04` | 4 | 30.000,01 | no |
| 3 miembros | `$120,000.00` | 3 | 40.000,00 | no |
| 7 miembros | `$210,000.00` | 7 | 30.000,00 | sí |

El caso de `$90,000.01` con 3 miembros es el discriminador del apartado 5 de §1: 90.000,01 ÷ 3 =
30.000,0033… supera los 30.000 euros por 3,3 milésimas, de modo que **no hay deducción**, mientras
que un módulo que redondeara el cociente a céntimos (30.000,00) sí la concedería. La fila de 7
miembros es el hogar numeroso: 6 miembros con uno que acredita discapacidad ≥ 33 % computan por dos.

### 2.4 El 33 % como frontera del llamador

El umbral del 33 % del apartado 4 no entra en el contrato congelado: lo aplica quien cuenta los
miembros. Se prueba por el efecto con el mismo hogar y la misma renta:

| Miembros computables | Renta | Cociente | Importe |
| ---: | ---: | ---: | ---: |
| 4 (3 personas, una con discapacidad ≥ 33 %) | `$120,000.00` | 30.000,00 | `$105.00` |
| 3 (las mismas 3 personas, sin computar por dos) | `$120,000.00` | 40.000,00 | `$0.00` |

El extremo exacto del 33 % (32,99 % → no computa; 33 % → computa) es del mínimo por descendientes y
no de este `scope`; queda anotado como duda en el cierre (§11).

## 3. El 15 % y el redondeo de un solo paso

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Zero_Base:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Zero_Base:
  # Base cero: 15 % de 0,00 = 0,00, muy por debajo del tope de 105,00. Es a la vez la
  # evidencia de `zero_divisor` sobre un campo `…base` (§8).
  definition result.school_materials_deduction_base equals $0.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Coefficient_Fifteen_Percent:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Coefficient_Fifteen_Percent:
  # Caso centinela del porcentaje: 100,00 × 15 % = 15,00, con el tope de 105,00 muy lejos.
  definition result.school_materials_deduction_base equals $100.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $15.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Round_Below_One_Cent:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Round_Below_One_Cent:
  # 0,01 × 15 % = 0,0015: por debajo del céntimo, el importe legal es 0,00.
  definition result.school_materials_deduction_base equals $0.01
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Round_First_Cent:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Round_First_Cent:
  # 0,04 × 15 % = 0,006: sube al primer céntimo, 0,01. Un truncamiento daría 0,00.
  definition result.school_materials_deduction_base equals $0.04
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0.01

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Round_Half_Cent_Up:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Round_Half_Cent_Up:
  # 0,10 × 15 % = 0,015: medio céntimo exacto, mitad al alza → 0,02 (ADR 003 §3.d).
  definition result.school_materials_deduction_base equals $0.10
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0.02

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Round_Half_Cent_Even_Down:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Round_Half_Cent_Even_Down:
  # 0,30 × 15 % = 0,045: medio céntimo exacto. La mitad al alza da 0,05; el redondeo al
  # par (0,04) y el truncamiento (0,04) quedan descartados por este caso.
  definition result.school_materials_deduction_base equals $0.30
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0.05

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Round_Half_Cent_Above_Unit:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Round_Half_Cent_Above_Unit:
  # 1,10 × 15 % = 0,165: mitad al alza → 0,17 (truncar daría 0,16).
  definition result.school_materials_deduction_base equals $1.10
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0.17

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Round_Half_Cent_Ten_Cents:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Round_Half_Cent_Ten_Cents:
  # 4,30 × 15 % = 0,645: mitad al alza → 0,65 (al par daría 0,64).
  definition result.school_materials_deduction_base equals $4.30
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0.65

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Round_Carries_Whole_Euro:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Round_Carries_Whole_Euro:
  # 33,33 × 15 % = 4,9995: el redondeo acarrea el euro entero, 5,00 (truncar daría 4,99).
  definition result.school_materials_deduction_base equals $33.33
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $5.00
```

## 4. El límite de `$105.00` por descendiente matriculado

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Cap_One_Under:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Cap_One_Under:
  # u − 0,01 de la deducción con un descendiente: 699,90 × 15 % = 104,985 → 104,99.
  # El tope de 105,00 no llega a morder.
  definition result.school_materials_deduction_base equals $699.90
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $104.99

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Cap_One_At:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Cap_One_At:
  # u exacta: 700,00 × 15 % = 105,00, justo el tope. «tendrá como límite 105 euros»
  # incluye el valor exacto, así que el importe es también 105,00.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $105.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Cap_One_Above:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Cap_One_Above:
  # u + 0,01 es inalcanzable con una base en céntimos: 700,01 × 15 % = 105,0015 y el
  # tope recorta a 105,00.
  definition result.school_materials_deduction_base equals $700.01
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $105.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Cap_One_Bites:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Cap_One_Bites:
  # 700,05 × 15 % = 105,0075: el tope recorta y el redondeo previo no puede colarse
  # (un producto redondeado a 105,01 queda igualmente en 105,00).
  definition result.school_materials_deduction_base equals $700.05
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $105.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Cap_Two_Under:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Cap_Two_Under:
  # Dos descendientes, tope 210,00. u − 0,01: 1.399,90 × 15 % = 209,985 → 209,99.
  definition result.school_materials_deduction_base equals $1,399.90
  definition result.qualifying_descendants_count equals 2
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $209.99

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Cap_Two_At:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Cap_Two_At:
  # u del tope con dos descendientes: 1.400,00 × 15 % = 210,00.
  definition result.school_materials_deduction_base equals $1,400.00
  definition result.qualifying_descendants_count equals 2
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $210.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Cap_Two_Above:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Cap_Two_Above:
  # 1.400,05 × 15 % = 210,0075 → el tope de 210,00 recorta. Con un descendiente la misma
  # base daría 105,00: es el caso que prueba que el tope se multiplica por los matriculados.
  definition result.school_materials_deduction_base equals $1,400.05
  definition result.qualifying_descendants_count equals 2
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $210.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Cap_Three_At:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Cap_Three_At:
  # Tres descendientes, tope 315,00: 2.100,00 × 15 % = 315,00 exactos.
  definition result.school_materials_deduction_base equals $2,100.00
  definition result.qualifying_descendants_count equals 3
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $315.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Cap_Three_Under:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Cap_Three_Under:
  # 2.000,00 × 15 % = 300,00 con tope de 315,00: no muerde y el importe es el producto.
  definition result.school_materials_deduction_base equals $2,000.00
  definition result.qualifying_descendants_count equals 3
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $300.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Cap_Five_Under:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Cap_Five_Under:
  # Cinco descendientes, tope 525,00: 3.000,00 × 15 % = 450,00.
  definition result.school_materials_deduction_base equals $3,000.00
  definition result.qualifying_descendants_count equals 5
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $450.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Cap_Aggregate_Two:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Cap_Aggregate_Two:
  # Lectura del contrato congelado, con tope AGREGADO de 105 × 2 = 210,00:
  # 1.100,00 × 15 % = 165,00. Un reparto por descendiente (1.000,00 y 100,00) daría
  # min(150,00; 105,00) + 15,00 = 120,00: la diferencia se escala en el cierre (§11).
  definition result.school_materials_deduction_base equals $1,100.00
  definition result.qualifying_descendants_count equals 2
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $165.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_No_Descendants:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_No_Descendants:
  # Cero descendientes matriculados: el tope es 105 × 0 = 0,00 y la base es cero. El
  # resultado es 0,00 por las dos vías.
  definition result.school_materials_deduction_base equals $0.00
  definition result.qualifying_descendants_count equals 0
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_No_Descendants_Positive_Base:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_No_Descendants_Positive_Base:
  # Base positiva sin descendientes matriculados es un dato contradictorio del llamador:
  # el tope por descendiente es 105 × 0 = 0,00 y un módulo que aplicara solo el 15 %
  # devolvería 105,00. Aquí el resultado legal es 0,00.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 0
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0.00
```

## 5. Renta per cápita: el umbral de `$30,000.00` (art. 5.Veinticinco.4)

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Per_Capita_Under:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Per_Capita_Under:
  # u − 0,01 con un miembro computable: 29.999,99 ≤ 30.000 y aplica el tope 105,00.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $29,999.99
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $105.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Per_Capita_At:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Per_Capita_At:
  # u: «igual o inferior a 30.000 euros» es <= (ADR 003 §1.1), así que 30.000,00 cumple.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $30,000.00
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $105.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Per_Capita_Above:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Per_Capita_Above:
  # u + 0,01: 30.000,01 supera el umbral y el apartado 4 no se cumple, aunque la base
  # y los descendientes den derecho al tope entero.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $30,000.01
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Per_Capita_Three_Members_Under:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Per_Capita_Three_Members_Under:
  # Cociente exacto en el umbral: 90.000,00 ÷ 3 = 30.000,00, que cumple.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $90,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $105.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Per_Capita_Three_Members_Above:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Per_Capita_Three_Members_Above:
  # 90.000,03 ÷ 3 = 30.000,01: u + 0,01 del cociente con tres miembros computables.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $90,000.03
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Per_Capita_Cent_Below_Threshold:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Per_Capita_Cent_Below_Threshold:
  # El céntimo que discrimina la comparación en `decimal`: 90.000,01 ÷ 3 =
  # 30.000,003333…, que supera los 30.000 euros por 3,3 milésimas. Redondear el
  # cociente a `money` (30.000,00) concedería la deducción; el texto y §1.5 la niegan.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $90,000.01
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Per_Capita_Zero_Income:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Per_Capita_Zero_Income:
  # Extremo inferior del umbral: renta cero entre cuatro miembros computables da 0,00,
  # que no supera nada. Importe: 100,00 × 15 % = 15,00.
  definition result.school_materials_deduction_base equals $100.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 4.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $15.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Per_Capita_Disabled_Member_Doubles:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Per_Capita_Disabled_Member_Doubles:
  # «computarán por dos los miembros que acrediten una discapacidad igual o superior
  # al 33 %»: tres personas con una discapacitada son 4 miembros computables, y
  # 120.000,00 ÷ 4 = 30.000,00 cumple el umbral.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $120,000.00
  definition result.computable_family_members equals 4.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $105.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Per_Capita_Disabled_Member_Above:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Per_Capita_Disabled_Member_Above:
  # La misma estructura con 0,04 € más de renta: 120.000,04 ÷ 4 = 30.000,01, fuera.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $120,000.04
  definition result.computable_family_members equals 4.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Per_Capita_Disabled_Member_Not_Counted:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Per_Capita_Disabled_Member_Not_Counted:
  # La misma renta y el mismo hogar sin la duplicación: 120.000,00 ÷ 3 = 40.000,00,
  # por encima del umbral. Es el contraste del 33 % de §2.4 (aquí el llamador no
  # duplica al miembro, así que la deducción no aplica).
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $120,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Per_Capita_Large_Family:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Per_Capita_Large_Family:
  # Seis personas con una discapacitada son 7 miembros computables: 210.000,00 ÷ 7 =
  # 30.000,00 exactos. Importe: 1.400,00 × 15 % = 210,00, que es el tope de dos
  # descendientes.
  definition result.school_materials_deduction_base equals $1,400.00
  definition result.qualifying_descendants_count equals 2
  definition result.family_income equals $210,000.00
  definition result.computable_family_members equals 7.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $210.00
```

## 6. Incompatibilidad con becas o ayudas públicas (art. 5.Veinticinco.5)

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Scholarship_Excludes:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Scholarship_Excludes:
  # Beca del mismo curso con todos los demás requisitos cumplidos: la deducción es
  # incompatible y el importe baja a 0,00 pese a que el cálculo daría 105,00.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals true
  assertion result.school_materials_deduction = $0.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Scholarship_Excludes_Three_Descendants:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Scholarship_Excludes_Three_Descendants:
  # La exclusión del apartado 5 no depende del importe: el cálculo daría 300,00
  # (2.000,00 × 15 %, tope 315,00) y el resultado es 0,00.
  definition result.school_materials_deduction_base equals $2,000.00
  definition result.qualifying_descendants_count equals 3
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals true
  assertion result.school_materials_deduction = $0.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_No_Scholarship_Applies:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_No_Scholarship_Applies:
  # Control del booleano: el mismo caso con `false` devuelve el tope de 105,00.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $105.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Scholarship_And_Income_Both_Fail:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Scholarship_And_Income_Both_Fail:
  # Las dos exclusiones concurren (beca del apartado 5 y renta per cápita del
  # apartado 4): el texto no establece prelación entre ellas porque las dos llevan al
  # mismo importe, así que el resultado es 0,00. Un modelo con dos `exception`
  # hermanas del mismo `label` saltaría `Conflict` aquí (ADR 003 §4.3).
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $30,000.01
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals true
  assertion result.school_materials_deduction = $0.00
```

## 7. Suelo en `$0`: la base negativa (ADR 003 §4.1)

Un importe satisfecho negativo no es un supuesto que la ley regule: el apartado 1 habla de «las
cantidades satisfechas» y el apartado 6 exige factura y justificante de pago. Un dato negativo es un
error del llamador (ADR 003 §4.4), y el importe de una deducción en cuota no puede ser negativo
(ADR 003 §4.1), así que el suelo es `$0.00`:

- Base `-$1,000.00`: 15 % = `-150,00`; el mínimo con el tope de 105,00 es `-150,00` y el suelo lo
  devuelve a `$0.00`.
- Base `-$1,000.00` con dos descendientes: el mínimo con 210,00 sigue siendo `-150,00` → `$0.00`.
- Base `-$0.30`: 15 % = `-0,045`, por debajo del céntimo; sin el suelo el importe sería `-0,04` o
  `-0,05` y aquí es `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Negative_Base:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Negative_Base:
  definition result.school_materials_deduction_base equals -$1,000.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Negative_Base_Two_Descendants:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Negative_Base_Two_Descendants:
  definition result.school_materials_deduction_base equals -$1,000.00
  definition result.qualifying_descendants_count equals 2
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Negative_Base_Below_Cent:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Negative_Base_Below_Cent:
  definition result.school_materials_deduction_base equals -$0.30
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0.00
```

## 8. Clase de entrada `zero_divisor`

El único divisor del contrato congelado es `computable_family_members`, que la `catala-metadata`
declara con la precondición «número de miembros computables >= 1». La clase se cubre por los dos
lados:

- **El divisor del cociente a `0`.** Sin miembros computables no existe renta per cápita, de modo que
  la condición del apartado 4 («se exigirá que la renta per cápita … sea igual o inferior a 30.000
  euros») no puede cumplirse y la deducción es `$0.00`. Es la misma lectura con que ADR 003 §3.e.4
  resuelve el cociente de denominador cero —`Absent` en lugar de un tipo inventado, y `$0` cuando el
  tipo obliga a un importe— y con la que el suelo de ADR 003 §4.1 descarta un importe negativo. Un
  cociente por cero sin blindar es un error de modelado, no un supuesto del texto.
- **Una base a `$0.00`.** Es el otro campo `…base` del contrato y el producto del 15 % sobre cero es
  `$0.00` (§3, caso `Zero_Base`).

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Zero_Computable_Members:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Zero_Computable_Members:
  # zero_divisor: 0 miembros computables. El cociente 20.000,00 ÷ 0 no existe, así que
  # la renta per cápita no puede ser «igual o inferior a 30.000 euros» y no hay
  # deducción. El módulo no debe inventar un cociente ni devolver el 15 % de la base.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 0.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0.00
```

## 9. Clases de entrada que no aplican

- **`negative_money`**: el ticket no la declara y las tres entradas de importe son cantidades
  satisfechas y la renta de la unidad familiar. La base negativa se prueba en §7 solo para fijar el
  suelo en `$0.00` que exige ADR 003 §4.1; no es un supuesto legal.
- **`empty_and_singleton_list`**: el contrato congelado no tiene listas. Su equivalente numérico
  —cero descendientes y un descendiente— se prueba en §4 (`No_Descendants`,
  `No_Descendants_Positive_Base`, `Cap_One_At`).
- **`boundary_dates`**: el contrato congelado no tiene fechas. El curso escolar y el ejercicio de la
  renta de la unidad familiar («del ejercicio fiscal inmediatamente anterior») los aporta el llamador
  ya resueltos (ADR 003 §2.3 y §4.2); no se inventan fechas ni se modelan plazos.

## 10. Escala autonómica, cadena de excepciones y escala del 15 %

- **Escala autonómica:** el apartado 5.Veinticinco no la contiene. Los tramos del art. 4 y la
  coherencia de la columna «Cuota íntegra» del cuadro del BOE son del ticket `W2-GA-01`
  (`test_galicia_scale_oracle.catala_en.md`) y aquí no se duplican.
- **Cadena de excepciones:** el texto solo declara dos exclusiones —la renta per cápita del apartado 4
  y la beca del apartado 5— y las dos llevan al mismo importe (cero). No hay ningún supuesto que
  prevalezca sobre otro con consecuencia distinta, así que no hay `label` que ordenar; lo que sí exige
  el modelo es que las dos se encadenen y no se hermanen (ADR 003 §4.3), y eso es lo que prueba
  `Scholarship_And_Income_Both_Fail`. La salvedad del apartado 2 («salvo que el pago de las facturas
  justificativas lo realice la persona progenitora que no tenga derecho a aplicar ese mínimo») y el
  prorrateo del apartado 3 son decisiones sobre **qué descendientes y qué contribuyentes** cuentan:
  entran por `qualifying_descendants_count` y no generan casos aquí (ADR 003 §4.2).
- **El 15 % no es un umbral con frontera:** es un tipo único. Se fija con el caso centinela
  `Coefficient_Fifteen_Percent` y con todos los importes del fichero, que son el 15 % de su base.

## 11. Qué queda fuera de este fichero y por qué

1. **El tope por descendiente con bases repartidas.** El contrato congelado recibe una sola base y un
   solo contador de descendientes, así que el tope es agregado (`105 × n`). El texto dice «105 euros
   por descendiente matriculado» y el Manual añade que «para cada descendiente consignará el importe
   satisfecho con derecho a deducción y el número de personas con derecho a aplicarla». La diferencia
   se ve en `Cap_Aggregate_Two` (165,00 € frente a los 120,00 € de un reparto 1.000,00 / 100,00) y se
   escala en el cierre para que el Planner decida si el llamador reparte o si hace falta la lista.
2. **El 33 % del apartado 4.** No es una entrada del `scope`: el número de miembros computables llega
   ya contado. El extremo exacto (32,99 % frente a 33 %) es del mínimo por descendientes.
3. **Los topes de gasto del material escolar.** La Orden de la Consellería de Hacienda de 26 de marzo
   de 2026 (DOG de 27-03-2026) fija el gasto máximo deducible en material escolar en 300 euros por
   período impositivo y en 150 euros para la categoría de material deportivo, y el Manual práctico de
   Renta 2025 los reproduce. No están en el texto fijado del art. 5 ni en la `catala-metadata`
   congelada: son un tope de la **base**, que aporta el llamador (ADR 003 §4.2), y no del cálculo de
   este `scope`.
4. **La beca por descendiente.** El texto fijado dice «Esta deducción será incompatible con cualquier
   beca o ayuda pública percibida en el periodo impositivo del que se trate», sin limitarla a un
   descendiente concreto; el Manual práctico de Renta 2025 lee «incompatible, para el mismo
   descendiente». El contrato congelado tiene un solo booleano, que es la lectura literal del BOE. La
   divergencia se documenta en el cierre.
5. **El prorrateo entre contribuyentes (apartado 3)** y **la exigencia de factura y medio de pago
   (apartado 6)**: son requisitos del llamador y no tienen entrada en el contrato congelado.
6. **La disposición adicional quinta de la Ley 5/2025** (aplicación del apartado 25 a la declaración de
   2025, con la ventana de facturas del 1 de julio al 31 de diciembre y la admisión excepcional de los
   pagos en efectivo) no está fijada en `sources/` y no rige para el ejercicio 2026: no se modela.
