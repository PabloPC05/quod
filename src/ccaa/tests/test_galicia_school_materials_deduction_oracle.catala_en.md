> Using Galicia_school_materials_deduction

# Tests (Oracle) — W2-GA-14 Deducción por adquisición de libros de texto y material escolar

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §2.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo
es que la implementación o la especificación congelada no reproducen el BOE, y se escala con el
cierre JSON del ticket, no se ajusta el caso.

Texto fijado: `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (BOE-A-2011-18161, commit
`0cf377100bb14930bea220ecc7128940ffb15f5a`), artículo 5, apartado **Veinticinco** (líneas 683-699).
La interfaz que se prueba es la `catala-metadata` **re-congelada** por el Planner tras el ADR 004
§8 (commit `196576e`), con huella
`3e7e1378b8a3848c55fb11dc311affa60ea29c16612526d87cd26118597d6825`:
`descendants content list of GaliciaSchoolMaterialsExpense` (un elemento por descendiente, con
`deductible_expense` y `public_scholarship_for_same_school_year`),
`family_income content money`, `computable_family_members content decimal` y
`per_capita_family_income content decimal`.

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
de dividir la renta de la unidad familiar del ejercicio fiscal inmediatamente anterior entre el
número de miembros computables, teniendo en cuenta que computarán por dos los miembros que acrediten
una discapacidad igual o superior al 33 % o la percepción de una pensión de la Seguridad Social por
incapacidad permanente en los grados de total, absoluta o gran invalidez, o la equivalente de clases
pasivas.

5\. Esta deducción será incompatible con cualquier beca o ayuda pública percibida en el periodo
impositivo del que se trate que cubra la adquisición de libros de texto y material escolar señalados
en el número 1 y que se refieran al mismo curso escolar. En particular, las personas beneficiarias de
la participación en el fondo solidario de libros de texto y de la percepción de ayudas para la
adquisición de libros de texto y material escolar de la consejería competente en materia de educación
no podrán aplicar esta deducción con respecto a los gastos correspondientes al mismo curso escolar.

## 1. Convenciones con las que se fijan los valores esperados

1. **La fórmula del apartado 1 es una suma de deducciones individuales, no una deducción sobre la
   suma.** «La deducción tendrá como límite 105 euros **por descendiente matriculado**» pone el tope
   en cada descendiente; el porcentaje, en cambio, se aplica «a las cantidades satisfechas … para
   sus descendientes», es decir, a lo satisfecho por cada uno. El resultado es
   `Σ_sobre descendientes sin beca min(15 % × gasto_del_descendiente, $105.00)`, con la suma acotada
   en `$0` (ADR 003 §4.1: toda deducción en cuota es una minoración y nunca es negativa). La lectura
   agregada —`min(15 % × gasto_total, $105.00 × n)`— no es la del texto y este fichero la separa en
   los casos de la sección 4.
2. **Un solo redondeo por descendiente.** Cada sumando es la conversión a `money` del producto
   `0.15 × gasto` —redondeo al céntimo más próximo con la mitad al alza, nunca truncamiento
   (ADR 003 §3.d.1) — y después el tope se aplica en `money` con `Money.min` sobre ese producto ya
   compuesto (`rounding_notes` del ticket; ADR 003 §3.c.1, §3.d.1 y ADR 004 §8). La suma de los
   sumandos y el suelo en `$0` se hacen en `money`. Aplicar el tope antes de redondear y redondear
   antes del tope dan el mismo importe —`105,00` es exacto en céntimos—, así que los casos no
   distinguen el orden del tope y del redondeo, solo el valor.
3. **`$105.00` es el importe del tope, y se alcanza exactamente.** El gasto que lo agota es
   `105,00 ÷ 0,15 = 700,00` euros. Por encima del tope el importe se queda en `$105.00`; el tope no
   se rebasa nunca y por eso el punto `u + 0,01` del tope **no puede ser un importe de salida**: es
   el producto sin tope (`$105.01` en el caso de `$700.05`), que el tope devuelve a `$105.00`.
4. **La beca es por descendiente** (art. 5.Veinticinco.5 y ADR 004 §8). Un descendiente con beca del
   mismo curso escolar aporta `$0.00` y **no arrastra** a los demás: la deducción del resto se
   calcula y se cobra. El booleano de la estructura es la beca *de ese* descendiente.
5. **La renta per cápita se compara en `decimal`, exacta y sin redondear a `money`** (ADR 003 §3.c.2
   y ADR 004 §8). «Igual o inferior a 30.000 euros» es `≤ 30000` sobre el cociente exacto
   `decimal of family_income / computable_family_members`. El punto de comparación es el **cociente**,
   no la renta: el umbral de renta es `30.000 × miembros`, que en céntimos solo existe cuando el
   producto es exacto.
6. **El 33 % y el «computan por dos» no son una comparación del módulo.** El grado de discapacidad y
   la pensión de incapacidad permanente los acredita el llamador y su efecto es el **número de
   miembros computables**, que llega ya duplicado (`computable_family_members content decimal`). Lo
   que se prueba es el efecto aritmético: el mismo tramo de renta concede con 4 miembros y no con 3
   (§8). Un módulo que ignorase la duplicación acertaría solo con los casos que usan el conteo
   efectivo.
7. **La base llega acotada y atribuida por el llamador.** Los topes de gasto de la Orden de la
   Consellería de Hacienda de 26 de marzo de 2026 (300 euros por periodo impositivo y 150 euros en
   material escolar deportivo) y el prorrateo del apartado 3 no se prueban aquí: `deductible_expense`
   es el gasto «ya acotado y atribuido» que declara el comentario congelado (ADR 003 §4.2 y ADR 004
   §8). Los casos usan un único titular salvo donde el texto del caso dice otra cosa.
8. **Escala autonómica y `label`/`exception`: no aplican.** El art. 5.Veinticinco no contiene escala
   ni cuota íntegra —la escala de Galicia es el art. 4 y su ticket es W2-GA-01, con
   `test_galicia_scale_oracle.catala_en.md`, donde se contrasta límite a límite la columna «cuota
   íntegra» del cuadro del BOE—, y la `catala-metadata` congelada **no publica ningún `label` ni
   `exception`**: el scope es una sola definición. Las dos prelaciones que el texto sí tiene (el
   apartado 2 sobre qué descendientes entran y el apartado 5 sobre la beca) se resuelven **antes** de
   llamar al scope, en la lista de entrada, y se prueban por su efecto en los casos de las
   secciones 5 y 9.

## 2. Aritmética a mano

### 2.1 La fórmula

| Paso | Operación | Tipo |
| :--- | :--- | :--- |
| 1 | `per_capita = decimal of family_income / computable_family_members` | `decimal`, exacto |
| 2 | si `per_capita > 30000` → deducción `$0.00` | comparación en `decimal` |
| 3 | por cada descendiente **sin** beca: `sumando = min(redondeo(0.15 × deductible_expense), $105.00)` | `money` |
| 4 | `deducción = max($0.00, Σ sumandos)` | `money` |

### 2.2 Reparto por descendiente frente al cálculo agregado

| Caso | Reparto por descendiente (BOE) | Agregado `min(15 % × total, 105 × n)` |
| :--- | ---: | ---: |
| 1.000,00 + 100,00 | 105,00 + 15,00 = **120,00** | 165,00 |
| 1.000,00 + 1.000,00 | 105,00 + 105,00 = **210,00** | 210,00 (si el tope es 105 × n) / 105,00 (si es único) |
| 1.000,00 + 100,00 + 466,67 | 105,00 + 15,00 + 70,00 = **190,00** | 235,00 |
| 5.000,00 + 5.000,00 + 20,00 | 105,00 + 105,00 + 3,00 = **213,00** | 213,00 (105 × 3) / 105,00 (tope único) |

Los dos primeros casos distinguen las tres lecturas posibles: la del BOE (suma de topes
individuales), la del tope global sobre la suma (1.000 + 100 → 105,00) y la del tope escalado por
número de descendientes sobre la base agregada (1.000,00 + 100,00 → 165,00).

### 2.3 Frontera del tope `$105.00` (por descendiente)

| Punto | Gasto del descendiente | `0,15 × gasto` exacto | Sin tope | Esperado |
| :--- | ---: | ---: | ---: | ---: |
| u − 0,01 del importe | `$699.95` | 104,9925 | `$104.99` | `$104.99` |
| empate de redondeo | `$699.90` | 104,985 | `$104.99` (mitad al alza) | `$104.99` |
| llega por redondeo | `$699.99` | 104,9985 | `$105.00` | `$105.00` |
| u exacto | `$700.00` | 105,0000 | `$105.00` | `$105.00` |
| u + 0,01 del importe | `$700.05` | 105,0075 | `$105.01` | `$105.00` (el tope lo devuelve) |
| muy por encima | `$5,000.00` | 750,0000 | `$750.00` | `$105.00` |

### 2.4 El 15 % y el redondeo al céntimo (ADR 003 §3.d.1: se redondea, no se trunca)

| Gasto | `0,15 × gasto` | Redondeado | Truncado |
| ---: | ---: | ---: | ---: |
| `$1.00` | 0,15 | `$0.15` | `$0.15` |
| `$0.10` | 0,015 | `$0.02` (mitad al alza) | `$0.01` |
| `$0.03` | 0,0045 | `$0.00` | `$0.00` |
| `$100.10` | 15,015 | `$15.02` (mitad al alza) | `$15.01` |

### 2.5 Renta per cápita: el umbral es el cociente

| Miembros | Renta de la unidad familiar | Cociente exacto | ¿≤ 30.000? |
| ---: | ---: | ---: | :--- |
| 1 | `$29,999.99` | 29.999,99 | sí (u − 0,01) |
| 1 | `$30,000.00` | 30.000,00 | sí (u) |
| 1 | `$30,000.01` | 30.000,01 | **no** (u + 0,01) |
| 2 | `$60,000.00` | 30.000,00 | sí |
| 2 | `$60,000.01` | 30.000,005 | **no** |
| 3 | `$89,999.99` | 29.999,996666… | sí |
| 3 | `$90,000.00` | 30.000,00 | sí |
| 3 | `$90,000.01` | 30.000,003333… | **no** (ADR 004 §8) |
| 4 | `$120,000.00` | 30.000,00 | sí (dos miembros computan por dos) |
| 4 | `$120,000.01` | 30.000,0025 | **no** |
| 7 | `$210,000.00` | 30.000,00 | sí |
| 7 | `$210,000.01` | 30.000,0014285… | **no** (redondear el cociente a `money` daría 30.000,00 y concedería) |

## 3. Lista vacía y lista de un descendiente

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Descendants_Empty_List:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Descendants_Empty_List:
  # Lista vacía: no hay descendiente matriculado, así que no hay sumando ni tope
  # que aplicar. La suma sobre la lista vacía es $0.00 y el suelo de ADR 003 §4.1
  # no cambia nada.
  definition result.descendants equals
      []
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Descendants_Singleton_Zero_Expense:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Descendants_Singleton_Zero_Expense:
  # Lista de un solo elemento con gasto $0: 0,15 × 0,00 = 0,00. Prueba que un
  # descendiente sin gasto no consume tope ni inventa importe.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $0 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Descendants_Singleton_Below_Cap:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Descendants_Singleton_Below_Cap:
  # Un descendiente con 400,00 de gasto: 0,15 × 400,00 = 60,00, por debajo del
  # tope. Renta per cápita 0,00 / 1 = 0,00 ≤ 30.000.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $400.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $60.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Descendants_Singleton_At_Cap:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Descendants_Singleton_At_Cap:
  # Un descendiente que agota el tope: 0,15 × 700,00 = 105,00 exacto, y el tope
  # «105 euros por descendiente matriculado» coincide con el producto.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $700.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $90,000.00
  definition result.computable_family_members equals 3.0
  assertion result.school_materials_deduction = $105.00
```

## 4. Reparto por descendiente, no cálculo agregado

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Two_Descendants_One_Thousand_And_One_Hundred:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Two_Descendants_One_Thousand_And_One_Hundred:
  # Caso del ADR 004 §8. 1.000,00 × 15 % = 150,00 → tope 105,00;
  # 100,00 × 15 % = 15,00 → sin tope. Total 105,00 + 15,00 = 120,00.
  # La lectura agregada daría 0,15 × 1.100,00 = 165,00.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false };
       Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $100.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $90,000.00
  definition result.computable_family_members equals 3.0
  assertion result.school_materials_deduction = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Two_Descendants_Both_At_Cap:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Two_Descendants_Both_At_Cap:
  # Dos descendientes que agotan su tope: 105,00 + 105,00 = 210,00. Un tope
  # único sobre la suma daría 105,00; el texto lo fija «por descendiente».
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false };
       Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $90,000.00
  definition result.computable_family_members equals 3.0
  assertion result.school_materials_deduction = $210.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Three_Descendants_Mixed:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Three_Descendants_Mixed:
  # Tres descendientes: 0,15 × 1.000,00 = 150,00 → 105,00;
  # 0,15 × 100,00 = 15,00; 0,15 × 466,67 = 70,0005 → 70,00.
  # Total 105,00 + 15,00 + 70,00 = 190,00. El agregado daría 235,00.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false };
       Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $100.00 -- public_scholarship_for_same_school_year: false };
       Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $466.67 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $90,000.00
  definition result.computable_family_members equals 3.0
  assertion result.school_materials_deduction = $190.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Three_Descendants_Two_Capped:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Three_Descendants_Two_Capped:
  # 0,15 × 5.000,00 = 750,00 → 105,00 (dos veces) y 0,15 × 20,00 = 3,00.
  # Total 105,00 + 105,00 + 3,00 = 213,00. Descarta el tope global (105,00) y el
  # tope escalado aplicado sobre la base agregada.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $5,000.00 -- public_scholarship_for_same_school_year: false };
       Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $5,000.00 -- public_scholarship_for_same_school_year: false };
       Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $20.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $90,000.00
  definition result.computable_family_members equals 3.0
  assertion result.school_materials_deduction = $213.00
```

## 5. Frontera del tope de `$105.00` por descendiente

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Cap_Below_699_95:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Cap_Below_699_95:
  # u − 0,01 del tope: 0,15 × 699,95 = 104,9925 → tercer decimal 2 → 104,99.
  # El tope no muerde: el importe queda un céntimo por debajo.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $699.95 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $90,000.00
  definition result.computable_family_members equals 3.0
  assertion result.school_materials_deduction = $104.99
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Cap_Tie_699_90:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Cap_Tie_699_90:
  # Empate exacto al céntimo: 0,15 × 699,90 = 104,985 → 104,985 × 100 = 10498,5,
  # mitad al alza → 10499 → 104,99. Truncar daría también 104,99: el caso fija el
  # lado del empate sin separar truncamiento.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $699.90 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $90,000.00
  definition result.computable_family_members equals 3.0
  assertion result.school_materials_deduction = $104.99
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Cap_Reached_By_Rounding_699_99:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Cap_Reached_By_Rounding_699_99:
  # El redondeo llega al tope desde abajo: 0,15 × 699,99 = 104,9985 → 105,00.
  # El tope no recorta nada y el importe es el del tope.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $699.99 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $90,000.00
  definition result.computable_family_members equals 3.0
  assertion result.school_materials_deduction = $105.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Cap_At_700_00:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Cap_At_700_00:
  # u del tope: 0,15 × 700,00 = 105,00 exacto. El importe es el del tope y la
  # igualdad no recorta ni pierde céntimos.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $700.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $90,000.00
  definition result.computable_family_members equals 3.0
  assertion result.school_materials_deduction = $105.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Cap_Above_700_05:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Cap_Above_700_05:
  # u + 0,01 del tope: 0,15 × 700,05 = 105,0075 → $105.01 sin tope; el tope de
  # 105 euros por descendiente lo devuelve a 105,00. Es la única forma de que
  # $105.01 aparezca en el cálculo: nunca es un importe de salida.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $700.05 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $90,000.00
  definition result.computable_family_members equals 3.0
  assertion result.school_materials_deduction = $105.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Cap_Far_Above:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Cap_Far_Above:
  # 0,15 × 5.000,00 = 750,00, muy por encima del tope: la deducción se queda en
  # 105,00 y no en un porcentaje del exceso.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $5,000.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $90,000.00
  definition result.computable_family_members equals 3.0
  assertion result.school_materials_deduction = $105.00
```

## 6. El 15 % y el redondeo al céntimo

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Fifteen_Percent_One_Euro:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Fifteen_Percent_One_Euro:
  # «el 15 % de las cantidades satisfechas»: 0,15 × 1,00 = 0,15 exacto. Prueba el
  # porcentaje con un importe cuyo producto no tiene fracción de céntimo.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $0.15
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Fifteen_Percent_Half_Cent_Up:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Fifteen_Percent_Half_Cent_Up:
  # 0,15 × 0,10 = 0,015 → 1,5 céntimos → mitad al alza → 0,02. Truncar daría
  # 0,01 y el resultado sería $0.01.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $0.10 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $0.02
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Fifteen_Percent_Below_Half_Cent:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Fifteen_Percent_Below_Half_Cent:
  # 0,15 × 0,03 = 0,0045 → 0,45 céntimos → baja a 0,00 y el suelo de ADR 003
  # §4.1 no cambia el resultado.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $0.03 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Fifteen_Percent_Tie_100_10:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Fifteen_Percent_Tie_100_10:
  # 0,15 × 100,10 = 15,015 → 1501,5 céntimos → mitad al alza → 15,02. Es el caso
  # que separa redondeo de truncamiento en un importe corriente: truncar daría
  # $15.01.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $100.10 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $15.02
```

## 7. Renta per cápita: frontera de `$30,000.00`

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Per_Capita_Single_Member_Below_By_One_Cent:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Per_Capita_Single_Member_Below_By_One_Cent:
  # u − 0,01 con un miembro computable: 29.999,99 / 1 = 29.999,99 ≤ 30.000.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $29,999.99
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $105.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Per_Capita_Single_Member_At:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Per_Capita_Single_Member_At:
  # u: 30.000,00 / 1 = 30.000,00 exacto. «Igual o inferior» es ≤, así que
  # concede (ADR 003 §1.1 y §1.2, fila «no exceda / no supere»).
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $30,000.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $105.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Per_Capita_Single_Member_Above_By_One_Cent:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Per_Capita_Single_Member_Above_By_One_Cent:
  # u + 0,01: 30.000,01 / 1 = 30.000,01 > 30.000, no concede: $0.00 aunque el
  # descendiente tenga 1.000,00 de gasto.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $30,000.01
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Per_Capita_Two_Members_At:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Per_Capita_Two_Members_At:
  # Con dos miembros computables el umbral de renta es 30.000 × 2 = 60.000,00:
  # 60.000,00 / 2 = 30.000,00 exacto, concede.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $60,000.00
  definition result.computable_family_members equals 2.0
  assertion result.school_materials_deduction = $105.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Per_Capita_Two_Members_Above_By_One_Cent:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Per_Capita_Two_Members_Above_By_One_Cent:
  # 60.000,01 / 2 = 30.000,005 > 30.000: no concede. Con el cociente redondeado
  # a money daría 30.000,01, que también rechaza; el caso vecino de 7 miembros
  # (sección 7, `Per_Capita_Seven_Members_Above_By_One_Cent`) es el que
  # separa el cociente exacto del redondeado.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $60,000.01
  definition result.computable_family_members equals 2.0
  assertion result.school_materials_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Per_Capita_Three_Members_Below_By_One_Cent:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Per_Capita_Three_Members_Below_By_One_Cent:
  # 89.999,99 / 3 = 29.999,996666… ≤ 30.000, concede.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $89,999.99
  definition result.computable_family_members equals 3.0
  assertion result.school_materials_deduction = $105.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Per_Capita_Three_Members_At:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Per_Capita_Three_Members_At:
  # 90.000,00 / 3 = 30.000,00 exacto (u del cociente con tres miembros).
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $90,000.00
  definition result.computable_family_members equals 3.0
  assertion result.school_materials_deduction = $105.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Per_Capita_Three_Members_Above_By_One_Cent:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Per_Capita_Three_Members_Above_By_One_Cent:
  # Caso de la precisión del ADR 004 §8: 90.000,01 / 3 = 30.000,003333… > 30.000,
  # no concede. Un `per_capita_family_income` en money habría redondeado a
  # 30.000,00 y habría concedido 105,00.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $90,000.01
  definition result.computable_family_members equals 3.0
  assertion result.school_materials_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Per_Capita_Seven_Members_At:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Per_Capita_Seven_Members_At:
  # 210.000,00 / 7 = 30.000,00 exacto: concede en el límite del cociente.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $210,000.00
  definition result.computable_family_members equals 7.0
  assertion result.school_materials_deduction = $105.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Per_Capita_Seven_Members_Above_By_One_Cent:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Per_Capita_Seven_Members_Above_By_One_Cent:
  # 210.000,01 / 7 = 30.000,0014285… > 30.000, no concede. Redondear el cociente
  # a money daría 30.000,00 y concedería 105,00: es el caso que separa la
  # comparación exacta en decimal de la redondeada.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $210,000.01
  definition result.computable_family_members equals 7.0
  assertion result.school_materials_deduction = $0.00
```

## 8. «computarán por dos»: el efecto del 33 % en el número de miembros

El grado de discapacidad igual o superior al 33 % y la pensión por incapacidad permanente no son
una entrada del scope: el llamador cuenta a esos miembros dos veces y pasa el total en
`computable_family_members`. Estos tres casos fijan el efecto en el umbral con la misma renta.

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Computable_Members_Doubled_Four_At_Threshold:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Computable_Members_Doubled_Four_At_Threshold:
  # Dos progenitores y dos descendientes, uno de ellos con discapacidad del 33 %:
  # computa 3 + 1 = 4 miembros. 120.000,00 / 4 = 30.000,00 exacto, concede.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $120,000.00
  definition result.computable_family_members equals 4.0
  assertion result.school_materials_deduction = $105.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Computable_Members_Not_Doubled_Three_Over_Threshold:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Computable_Members_Not_Doubled_Three_Over_Threshold:
  # La misma unidad familiar sin la duplicación del miembro con discapacidad:
  # 3 miembros, 120.000,00 / 3 = 40.000,00 > 30.000, no concede. El par de este
  # caso y el anterior es la evidencia del «computan por dos».
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $120,000.00
  definition result.computable_family_members equals 3.0
  assertion result.school_materials_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Computable_Members_Doubled_Four_Above_By_One_Cent:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Computable_Members_Doubled_Four_Above_By_One_Cent:
  # Con 4 miembros, u + 0,01 de renta: 120.000,01 / 4 = 30.000,0025 > 30.000,
  # no concede.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $120,000.01
  definition result.computable_family_members equals 4.0
  assertion result.school_materials_deduction = $0.00
```

## 9. La beca es por descendiente (art. 5.Veinticinco.5)

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Scholarship_Single_Descendant_Cancels:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Scholarship_Single_Descendant_Cancels:
  # «las personas beneficiarias […] no podrán aplicar esta deducción con respecto
  # a los gastos correspondientes al mismo curso escolar»: el único descendiente
  # tiene beca, la deducción es 0,00 aunque haya 1.000,00 de gasto.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: true }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Scholarship_One_Of_Two_Does_Not_Cancel_Other:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Scholarship_One_Of_Two_Does_Not_Cancel_Other:
  # Caso del ADR 004 §8 y del Manual: un descendiente con beca (0,00) y otro sin
  # beca con 1.000,00 de gasto (150,00 → tope 105,00). Total 0,00 + 105,00 = 105,00.
  # Un único booleano de beca para toda la lista daría $0.00.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: true };
       Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $105.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Scholarship_One_Of_Two_Uncapped:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Scholarship_One_Of_Two_Uncapped:
  # Variante sin tope en juego: beca en el primero (0,00) y 100,00 en el segundo
  # (15,00). Total 15,00: la beca de un descendiente no anula ni minora la del otro.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $100.00 -- public_scholarship_for_same_school_year: true };
       Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $100.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $15.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Scholarship_Both_Descendants:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Scholarship_Both_Descendants:
  # Los dos descendientes con beca del mismo curso escolar: 0,00 + 0,00 = 0,00.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: true };
       Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: true }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Scholarship_And_Cap_On_Third:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Scholarship_And_Cap_On_Third:
  # Tres descendientes: el primero con beca (0,00); los otros dos a 700,00 y
  # 100,00 → 105,00 y 15,00. Total 0,00 + 105,00 + 15,00 = 120,00. Los topes son
  # individuales y el descendiente con beca no consume el suyo.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $700.00 -- public_scholarship_for_same_school_year: true };
       Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $700.00 -- public_scholarship_for_same_school_year: false };
       Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $100.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Below_Threshold_Two_Descendants_Both_Capped:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Below_Threshold_Two_Descendants_Both_Capped:
  # El cálculo de la deducción no depende de la renta mientras se cumpla el
  # apartado 4: con 29.999,99 y un miembro, 105,00 + 105,00 = 210,00.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false };
       Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $29,999.99
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $210.00
```

## 10. Lista vacía por encima del umbral de renta

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Above_Threshold_Empty_List:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Above_Threshold_Empty_List:
  # Sin descendientes no hay deducción, se cumpla o no el apartado 4: 0,00. El caso
  # fija que la lista vacía no produce un importe distinto de cero ni depende de la
  # renta (no discrimina la condición, solo el suelo).
  definition result.descendants equals
      []
  definition result.family_income equals $30,000.01
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Above_Threshold_Singleton:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Above_Threshold_Singleton:
  # 30.000,01 / 1 = 30.000,01 > 30.000: la deducción es 0,00 con un descendiente de
  # 1.000,00 de gasto y sin beca.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $30,000.01
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $0.00
```

## 11. Clase de entrada `zero_divisor`

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Zero_Computable_Members:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Zero_Computable_Members:
  # Clase de entrada zero_divisor sobre el único divisor del contrato:
  # `computable_family_members`. La unidad familiar del art. 5.Veinticinco.4 tiene
  # siempre al menos un miembro computable (el Manual enumera a las personas
  # progenitoras como miembros), así que 0 es un dato fuera de dominio y la
  # `catala-metadata` congelada lo declara precondición «miembros >= 1».
  # El caso fija la lectura de blindaje del divisor en 1 —la que el repo usa para
  # los divisores (Madrid W2-M-17, `Integer.max of 1, …`)—: 0,00 / 1 = 0,00 ≤
  # 30.000 y la deducción es 105,00. La lectura estricta de la precondición no
  # tiene importe legal: si el módulo no blinda el divisor, la ejecución de este
  # caso se interrumpe y eso es la firma de la precondición, no un fallo del
  # cálculo (ADR 003 §4.4). La duda queda abierta en el cierre del ticket.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 0.0
  assertion result.school_materials_deduction = $105.00
```

## 12. Importe negativo fuera de dominio: el suelo en `$0`

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA14_Negative_Expense_Floored_At_Zero:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction
scope Test_Oracle_Galicia_W2GA14_Negative_Expense_Floored_At_Zero:
  # «cantidades satisfechas» no admite un gasto negativo: es un dato fuera de
  # dominio (ADR 003 §4.4). Las `rounding_notes` congeladas acotan la suma con
  # `Money.max of $0, (…)`, así que 0,15 × (−100,00) = −15,00 y el resultado es
  # 0,00. El caso no distingue dónde está el suelo (total o sumando) porque las dos
  # lecturas dan 0,00 con un único descendiente; un caso de signos mezclados sí lo
  # distinguiría, pero el ticket no declara `negative_money` y ese supuesto no
  # existe en el texto.
  definition result.descendants equals
      [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense { -- deductible_expense: -$100.00 -- public_scholarship_for_same_school_year: false }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $0.00
```

## 13. Cobertura de umbrales y clases de entrada

| Umbral | Artículo | u − 0,01 | u | u + 0,01 |
| :--- | :--- | :--- | :--- | :--- |
| `$105.00` (tope por descendiente) | 5.Veinticinco.1 | `Cap_Below_699_95` `$104.99` (`$699.95` de gasto) | `Cap_At_700_00` `$105.00` (`$700.00`) | `Cap_Above_700_05` `$105.00` (producto sin tope `$105.01` con `$700.05`) |
| `$30,000.00` (renta per cápita) | 5.Veinticinco.4 | `Per_Capita_Single_Member_Below_By_One_Cent` `$29,999.99` (1 miembro) | `Per_Capita_Single_Member_At` `$30,000.00` (1, 2, 3, 4 y 7 miembros) | `Per_Capita_Single_Member_Above_By_One_Cent` `$30,000.01` (1 miembro) |
| `15 %` (porcentaje) | 5.Veinticinco.1 | `Fifteen_Percent_Half_Cent_Up` `$0.02` (0,015) | `Fifteen_Percent_One_Euro` `$0.15` (0,15 exacto) | `Fifteen_Percent_Tie_100_10` `$15.02` (15,015) |
| `33 %` (miembros que computan por dos) | 5.Veinticinco.4 | `Computable_Members_Not_Doubled_Three_Over_Threshold`: 3 miembros, 40.000,00 de renta per cápita | `Computable_Members_Doubled_Four_At_Threshold`: 4 miembros, 30.000,00 | `Computable_Members_Doubled_Four_Above_By_One_Cent`: 4 miembros con `$120,000.01`, 30.000,0025 |

| Clase de entrada | Declarada | Evidencia |
| :--- | :--- | :--- |
| `zero_divisor` | sí | sección 11, `Zero_Computable_Members` (`computable_family_members equals 0.0`) |
| `empty_and_singleton_list` | no (8 del ticket) | sección 3, `Descendants_Empty_List` (`[]`) y `Descendants_Singleton_At_Cap`; el ticket no la declara, pero la interfaz es una lista y se prueban los dos extremos |
| `boundary_dates` | no | la `catala-metadata` congelada no tiene ninguna entrada de fecha ni de duración |
| `negative_money` | no | sección 12, `Negative_Expense_Floored_At_Zero`, cubre un gasto negativo como dato fuera de dominio; el ticket no lo declara |

## 14. Contraste con el Manual práctico de Renta 2025

Cada decisión de este fichero se contrasta con el Manual de la AEAT, «Por la adquisición de libros
de texto y material escolar», del apartado de Galicia del *Manual práctico de Renta 2025. Parte 2.
Deducciones autonómicas* (página actualizada el 23 de abril de 2026,
<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-galicia/adquisicion-libros-texto-material-escolar.html>):

1. **Cuantía y tope por descendiente** (secciones 1.1, 2.3, 4 y 5). El Manual: «El 15 por 100 de las
   cantidades satisfechas por el contribuyente» y «Se establece un límite máximo de la deducción de
   105 euros por cada descendiente matriculado». Confirma que el tope es individual: el caso
   `Two_Descendants_One_Thousand_And_One_Hundred` (1.000,00 + 100,00 → `$120.00` frente a los 165,00
   del cálculo agregado) reproduce el
   ejemplo del ADR 004 §8.
2. **Beca por descendiente** (sección 9). El Manual remata el apartado 5 con la lectura que la spec nueva
   recoge: «La incompatibilidad es por descendiente. Es decir, si un contribuyente tiene dos hijos y
   sólo uno de ellos tiene derecho al fondo solidario de libros, pero compra los libros del otro
   hijo, podrá aplicar la deducción por el hijo al que sí compra los libros.» Los casos
   `Scholarship_One_Of_Two_Does_Not_Cancel_Other` y `Scholarship_One_Of_Two_Uncapped` son ese supuesto.
3. **Renta per cápita exacta** (sección 7). El Manual: «La renta per cápita de la unidad familiar deberá ser
   igual o inferior a 30.000 euros» y «computarán por dos los miembros que acrediten una
   discapacidad igual o superior al 33 %». El Manual no redondea el cociente ni publica ejemplo
   numérico: la exactitud en `decimal` es la lectura coherente con «igual o inferior» y con el ADR
   004 §8.
4. **Prórroga y prorrateo** (sección 1, punto 7). El Manual precisa que «El prorrateo está referido únicamente al
   límite de 105 euros respecto a un mismo descendiente, toda vez que la deducción se aplicará sobre
   los gastos satisfechos por los contribuyentes». Es la razón por la que la base de cada elemento
   llega ya satisfecha y atribuida, y por la que el tope se aplica por descendiente.
5. **Requisitos del apartado 2** (sección 1, punto 7, y la duda del cierre del ticket). El Manual recoge también la excepción del
   apartado 2: «Solo se tendrán en cuenta aquellos descendientes que den derecho a la aplicación del
   mínimo por descendientes, salvo que el pago de las facturas justificativas lo realice la persona
   progenitora que no tenga derecho a aplicar ese mínimo». La lista de entrada puede contener ese
   descendiente y el módulo lo trata igual que los demás; el caso no lo distingue porque el contrato
   no recibe la condición. Queda anotado en el cierre del ticket.

## 15. Lo que este fichero no prueba, y por qué

- **Los topes de gasto de la Orden de la Consellería de Hacienda de 26 de marzo de 2026** (300 euros
  por periodo impositivo y 150 euros en material escolar deportivo): son límites de la base que
  aplica el llamador (ADR 003 §4.2 y ADR 004 §8). El Manual los reproduce («El límite máximo del
  gasto total en material escolar por período impositivo será de 300 euros. En el caso de la
  categoría de material escolar deportivo, ese límite será de 150 euros») pero el scope no los
  recibe.
- **El prorrateo del apartado 3 entre varios contribuyentes**: entra en `deductible_expense` ya
  atribuido. Se prueba el resultado del reparto por descendiente, no el reparto entre titulares.
- **La regla transitoria de la disposición adicional quinta de la Ley 5/2025** (facturas emitidas
  entre el 1 de julio y el 31 de diciembre y admisión excepcional del pago en efectivo en el ejercicio
  2025): no está fijada en `sources/`, la nota del Planner la excluye y el ejercicio modelado es
  2026. Ninguna entrada del contrato transporta la fecha de la factura ni la forma de pago.
- **La comprobación de la matrícula en centro sostenido con fondos públicos y la del derecho al
  mínimo por descendientes**: son condiciones de la lista de entrada, y el módulo no recibe el dato
  (apartados 1 y 2).
- **La escala autonómica**: no está en el art. 5.Veinticinco; este apartado deduce sobre la cuota
  íntegra autonómica, no la calcula.
