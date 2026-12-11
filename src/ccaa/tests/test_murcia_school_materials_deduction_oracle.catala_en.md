> Using Murcia_school_materials_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-MU-10 Deducción por adquisición de material escolar y libros de texto (Murcia, art. 1.Ocho)

**Oracle ciego.** Cada valor esperado de este fichero está deducido **a mano** del texto legal
fijado, con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del
módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el
hallazgo es que el módulo o la `catala-metadata` congelada no reproducen el BOE, y se escala con
el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (`BOE-A-2011-10542`, commit
`902fb303105ff498f4a69fb57d09f814e1c0e1d5`), **apartado Ocho**, líneas 347-372, con la remisión al
**art. 58 de la Ley 35/2006** del propio apartado 5. La interfaz que se prueba es la
`catala-metadata` congelada por el Planner en `docs/wave2_backlog/murcia.json`, con huella
`d1657f29bc3741390ab47e14dfd59d27b5b1d94ee86c57544bb0666e36bd94fa`.

## 0. Texto del precepto (cita literal)

**Ocho. Deducción por gastos en la adquisición de material escolar y libros de texto.**

1\. Los contribuyentes podrán aplicar una deducción autonómica por la adquisición de material escolar y libros de texto derivados de la escolarización de sus descendientes en el segundo ciclo de educación infantil, educación primaria y educación secundaria obligatoria.

2\. El importe de la deducción será de 120 euros por cada descendiente.

3\. Tendrán derecho a esta deducción quienes cumplan los siguientes requisitos:

a) En el supuesto de contribuyentes que no formen parte de una unidad familiar que tenga la condición legal de familia numerosa:

1.º En caso de declaración individual, aquellos en que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 20.000 euros.

2.º En caso de declaración conjunta, aquellos en que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 40.000 euros.

b) En el supuesto de contribuyentes que formen parte de una unidad familiar que tenga la condición legal de familia numerosa:

1.º En caso de declaración individual, aquellos en que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 33.000 euros.

2.º En caso de declaración conjunta, aquellos en que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 53.000 euros.

4\. La deducción corresponderá al ascendiente que haya satisfecho las cantidades destinadas a la adquisición de los libros de texto y del material escolar. Cuando exista más de un declarante con derecho a la aplicación de la deducción, el importe de la misma se prorrateará por partes iguales en la declaración de cada uno de ellos.

5\. Para la aplicación de la presente deducción, sólo se tendrán en cuenta aquellos descendientes que den derecho a la aplicación del mínimo por descendientes en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

6\. El importe de la deducción deberá minorarse, por cada descendiente, en la cantidad correspondiente a las becas y ayudas obtenidas en el período impositivo procedentes de la Comunidad Autónoma de la Región de Murcia o de cualquier otra Administración Pública, que cubra la totalidad o parte de los gastos por adquisición de material escolar o libros de texto.

## 1. Contrato congelado: qué entrada sostiene cada precepto

| Precepto | Magnitud del texto | Entrada del `scope` | Lectura adoptada |
| :--- | :--- | :--- | :--- |
| Ocho.1 | «escolarización […] en el segundo ciclo de educación infantil, educación primaria y educación secundaria obligatoria» | — (hecho del llamador) | la lista llega ya depurada: solo trae descendientes escolarizados en esas etapas |
| Ocho.2 | «será de 120 euros por cada descendiente» | — (constante) | cuantía fija de `$120.00` **por descendiente**, ni porcentaje ni cuantía única por declaración |
| Ocho.3.a).1.º y .2.º | «no supere los 20.000 euros» / «los 40.000 euros» | `general_tax_base`, `savings_tax_base`, `filing_mode`, `large_family_title` (= false) | `<=` sobre la **suma** de las dos bases imponibles |
| Ocho.3.b).1.º y .2.º | «no supere los 33.000 euros» / «los 53.000 euros» | los mismos campos, con `large_family_title` (= true) | `<=`, y estos dos límites **sustituyen** a los anteriores |
| Ocho.4 | «el importe de la misma se prorrateará por partes iguales en la declaración de cada uno de ellos» | `taxpayers_sharing_deduction` | divide la deducción **ya minorada** por becas; precondición `>= 1`, blindada con `Integer.max of (n, 1)` |
| Ocho.5 | «sólo se tendrán en cuenta aquellos descendientes que den derecho […] al mínimo por descendientes en el artículo 58» | — (hecho del llamador) | la lista solo contiene descendientes con derecho al mínimo del art. 58 LIRPF |
| Ocho.6 | «deberá minorarse, por cada descendiente, en la cantidad correspondiente a las becas y ayudas» | `descendants[].scholarship_amount` | resta **por descendiente** sobre los 120,00, con suelo `$0` en **cada sumando** |

Quedan fuera de la interfaz congelada, y por tanto sin probar aquí (ADR 003 §4.2 y §4.4): la
escolarización en las etapas del Ocho.1, la condición de ascendiente que satisfizo el gasto
(Ocho.4, primer inciso), la depuración de los descendientes con derecho al mínimo del art. 58
LIRPF (Ocho.5) y la procedencia pública de la beca (Ocho.6). Llegan ya resueltos en las entradas.

## 2. Fórmula que se contrasta, con el cálculo a la vista

Escrita como la describe el texto, sin mirar la implementación:

```
# MurciaSchoolMaterialsDeduction (apartado Ocho)

limite(individual, sin familia numerosa)   = 20.000,00        # Ocho.3.a).1.º
limite(conjunta,   sin familia numerosa)   = 40.000,00        # Ocho.3.a).2.º
limite(individual, familia numerosa)       = 33.000,00        # Ocho.3.b).1.º
limite(conjunta,   familia numerosa)       = 53.000,00        # Ocho.3.b).2.º

acceso        = (general_tax_base + savings_tax_base) <= limite(...)   # «no supere»

bruto(k)      = 120,00 − beca(k)                 # Ocho.2 y Ocho.6, por descendiente
bruto(k)      = min( 120,00 ; max( 0,00 ; bruto(k) ) )   # suelo $0 (ADR 003 §4.1) y techo del Ocho.2

resultado     = 0,00                             si no acceso
              = max( 0,00 ; Σ_k bruto(k) ÷ max(taxpayers_sharing_deduction, 1) )   si acceso
                                                 # prorrateo en decimal, un solo redondeo a céntimos
```

Las cinco decisiones que este fichero discrimina y que no son obvias al leer el precepto:

1. **La cuantía es por descendiente, no por declaración** («120 euros por cada descendiente»): dos
   descendientes sin beca dan `$240.00`, no `$120.00` (casos `Two_Descendants_No_Scholarship` y
   `Two_Descendants_Of_Two`).
2. **La minoración por becas es por descendiente y el suelo es por sumando** («deberá minorarse,
   por cada descendiente»): un descendiente con beca de 200,00 aporta `$0.00` y no resta al
   hermano. `Floor_Per_Summand_Not_Global` da `$120.00`; recortar solo el total daría `$40.00`
   (120,00 − 200,00 + 120,00 = 40,00).
3. **El límite de renta es una puerta previa, no un tramo**: si no se cumple, la deducción es
   `$0.00` por muchos descendientes y por muy pequeñas que sean las becas
   (`Joint_NoLarge_Sum_At_40000_01` con tres descendientes → `$0.00`).
4. **La familia numerosa cambia el límite, no la cuantía**: los 120,00 por descendiente son los
   mismos; lo que sube es la puerta de renta (20.000 → 33.000 en individual, 40.000 → 53.000 en
   conjunta). `Ind_Large_At_25000_00_Beats_NoLarge` y
   `Ind_Large_At_40000_00_No_Joint_Relief` aíslan las dos mitades: la primera deduce donde la no
   numerosa no deduciría, y la segunda **no** deduce aunque la suma esté por debajo del límite de
   la declaración conjunta, porque en individual el límite es 33.000.
5. **El prorrateo alcanza al importe ya minorado y se redondea una sola vez** («el importe de la
   misma se prorrateará»): 119,99 ÷ 2 = 59,995 → `$60.00`, mitad hacia arriba en valor absoluto
   (ADR 003 §4.2), y 120,00 ÷ 7 = 17,142857… → `$17.14`.

## 3. Fronteras de los umbrales del ticket

Umbrales declarados en el backlog: **`$20,000.00`**, **`$40,000.00`**, **`$33,000.00`** y
**`$53,000.00`**. Los cuatro usan «no supere», que es `<=` (ADR 003 §1.1: el valor exacto queda
dentro), así que en los cuatro el punto `u` deduce y solo `u + 0,01` deja fuera.

| Umbral | `u − 0.01` | `u` | `u + 0.01` | Precepto |
| :--- | :--- | :--- | :--- | :--- |
| `$20,000.00` individual, sin familia numerosa | 19.999,99 → $120.00 | 20.000,00 → **$120.00** | 20.000,01 → $0.00 | Ocho.3.a).1.º |
| `$40,000.00` conjunta, sin familia numerosa | 39.999,99 → $120.00 | 40.000,00 → **$120.00** | 40.000,01 → $0.00 | Ocho.3.a).2.º |
| `$33,000.00` individual, familia numerosa | 32.999,99 → $120.00 | 33.000,00 → **$120.00** | 33.000,01 → $0.00 | Ocho.3.b).1.º |
| `$53,000.00` conjunta, familia numerosa | 52.999,99 → $120.00 | 53.000,00 → **$120.00** | 53.000,01 → $0.00 | Ocho.3.b).2.º |

La suma se compone de **las dos** bases imponibles («la suma de la base imponible general y de la
base imponible del ahorro»), así que cada frontera se prueba también repartida entre las dos:
`general_tax_base` 20.000,00 + `savings_tax_base` 0,01 = 20.000,01 queda fuera en individual, y
30.000,00 + 10.000,00 = 40.000,00 entra en conjunta.

**Cuanticemos además la frontera del importe fijo.** Los 120,00 del Ocho.2 son a la vez la cuantía
y el techo de cada descendiente, porque el Ocho.6 solo manda **minorar**. Se prueba en su punto de
anulación (beca = 120,00 → `$0.00`), un céntimo por debajo (119,99 → `$0.01`) y un céntimo por
encima (120,01 → `$0.00`, suelo, no `-$0.01`).

**Escala autonómica y «cuota íntegra» del cuadro del BOE.** No aplican: el apartado Ocho no
contiene escala ni cuadro de cuota íntegra; es una deducción en cuota de cuantía fija que se resta
de una cuota que calcula otro módulo (ADR 003 §1.2 no tiene objeto aquí). El umbral en años tampoco
existe: el Ocho.5 remite al mínimo por descendientes del art. 58 LIRPF, que es un hecho del
llamador y no una edad que este `scope` compute.

**Cadena de excepciones.** El precepto no tiene ninguna: los supuestos a) y b) del Ocho.3 son
excluyentes y se seleccionan con un booleano (`large_family_title`), y la puerta de renta es previa
a todo. La prelación se prueba a los dos lados de cada puerta (§4 de escenarios A.5), no con
`label`/`exception`.

## 4. Clases de entrada obligatorias (`edge_classes_strict: true`)

### 4.1 `negative_money`

Ni una base imponible negativa ni una beca negativa existen como magnitudes del precepto —las becas
son «cantidades obtenidas» y el Ocho.3 habla de una suma que puede ser negativa sin que el texto la
excluya—, pero la regla de las deducciones en cuota acota el resultado en `$0` (ADR 003 §4.1) y el
límite de renta se mide sobre la suma tal cual.

- Bases negativas: `-$1,000.00` y `-$5,000.00`. La suma (−1.000,00 y −6.000,00) no supera el
  límite, así que el acceso se cumple y la deducción es la íntegra (`$120.00`). Una base negativa
  **no** anula la deducción ni se recorta a `$0` antes de comparar.
- Beca negativa: `-$50.00`. La deducción no puede crecer por una beca que no existe: el Ocho.6
  manda minorar y el Ocho.2 fija la cuantía en 120,00, de modo que el resultado es `$120.00` y no
  170,00. Caso `Negative_Scholarship_Keeps_120_00`; si el módulo lo dejara crecer, el hallazgo es
  del módulo y va al cierre JSON.

### 4.2 `zero_divisor`

El único divisor del cálculo es `taxpayers_sharing_deduction` (Ocho.4). La spec congelada no le
impone precondición escrita, así que se prueba la convención de la casa
`Integer.max of (n, 1)` —un divisor nulo **no reparte, no anula**—, la misma que usan los tickets
hermanos de la oleada: `Sharing_Zero_No_Prorate` ($120.00), `Sharing_Zero_With_Two_Descendants`
($240.00) y `Empty_List_With_Zero_Sharing` ($0.00). Queda como duda del cierre JSON, porque el texto
no contempla «cero declarantes con derecho».

### 4.3 `empty_and_singleton_list`

La lista del contrato es `descendants`. Los dos extremos se prueban: `[]` —sin descendientes
computables la suma de la lista vacía es `$0.00`, y el suelo del Ocho.2 no inventa una cuantía— y
las listas de un solo elemento, que son la mayoría de los escenarios; además, listas de dos, tres y
cuatro elementos para el suelo por sumando y el prorrateo agregado.

### 4.4 `boundary_dates`

El ticket **no declara** esta clase y la interfaz congelada no tiene ninguna entrada de tipo `date`:
ni el Ocho.5 (remisión al art. 58 LIRPF) ni el Ocho.6 (becas «obtenidas en el período impositivo»)
se computan aquí con fechas, porque ambos llegan resueltos del llamador. No hay, por tanto, plazo
ni edad que probar.

## 5. Escenarios

Todas las entradas del `scope` se fijan en cada caso, aunque repitan el valor por defecto, para que
el escenario se lea solo. Los cinco campos son `descendants`, `general_tax_base`,
`savings_tax_base`, `filing_mode`, `large_family_title` y `taxpayers_sharing_deduction`; el
descendiente solo lleva `scholarship_amount`.

### 5.A Puertas de renta del Ocho.3

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Ind_NoLarge_Sum_At_19999_99:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Ind_NoLarge_Sum_At_19999_99:
  # 15.000,00 + 4.999,99 = 19.999,99 ≤ 20.000,00 → acceso. Un descendiente sin beca: 120,00 − 0,00
  # = 120,00; 120,00 ÷ 1 = 120,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Ind_NoLarge_Sum_At_20000_00:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Ind_NoLarge_Sum_At_20000_00:
  # Frontera exacta del Ocho.3.a).1.º: «no supere los 20.000 euros» es <= (ADR 003 §1.1), así que
  # 20.000,00 + 0,00 = 20.000,00 SÍ deduce. 120,00 − 0,00 = 120,00; ÷ 1 = 120,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Ind_NoLarge_Sum_At_20000_01:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Ind_NoLarge_Sum_At_20000_01:
  # Un céntimo por encima de la puerta: 20.000,01 > 20.000,00 → sin derecho → 0,00 aunque haya
  # descendiente sin beca (el Ocho.3 es requisito, no tramo).
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Ind_NoLarge_Savings_Pushes_Over:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Ind_NoLarge_Savings_Pushes_Over:
  # La suma es de las DOS bases: 20.000,00 + 0,01 = 20.000,01 > 20.000,00 → 0,00. Mirar solo la
  # base general daría 120,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Joint_NoLarge_Sum_At_39999_99:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Joint_NoLarge_Sum_At_39999_99:
  # Conjunta sin familia numerosa, un céntimo por debajo de la puerta: 39.999,99 ≤ 40.000,00 →
  # 120,00 ÷ 1 = 120,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $39,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Joint_NoLarge_Sum_At_40000_00:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Joint_NoLarge_Sum_At_40000_00:
  # Frontera exacta del Ocho.3.a).2.º: 30.000,00 + 10.000,00 = 40.000,00 ≤ 40.000,00 → deduce.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Joint_NoLarge_Sum_At_40000_01:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Joint_NoLarge_Sum_At_40000_01:
  # 40.000,00 + 0,01 = 40.000,01 > 40.000,00 → 0,00 con tres descendientes sin beca: la puerta
  # se cierra antes de contar descendientes (120,00 × 3 = 360,00 sin la puerta).
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }; Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }; Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Ind_Large_Sum_At_32999_99:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Ind_Large_Sum_At_32999_99:
  # Familia numerosa en individual, un céntimo por debajo de 33.000,00 → acceso; 120,00 ÷ 1.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Ind_Large_Sum_At_33000_00:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Ind_Large_Sum_At_33000_00:
  # Frontera exacta del Ocho.3.b).1.º: 20.000,00 + 13.000,00 = 33.000,00 ≤ 33.000,00 → deduce.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Ind_Large_Sum_At_33000_01:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Ind_Large_Sum_At_33000_01:
  # 33.000,01 > 33.000,00 → 0,00 también con familia numerosa.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Joint_Large_Sum_At_52999_99:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Joint_Large_Sum_At_52999_99:
  # Conjunta con familia numerosa, un céntimo por debajo de 53.000,00 → acceso.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $52,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Joint_Large_Sum_At_53000_00:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Joint_Large_Sum_At_53000_00:
  # Frontera exacta del Ocho.3.b).2.º: 50.000,00 + 3.000,00 = 53.000,00 ≤ 53.000,00 → deduce.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $3,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Joint_Large_Sum_At_53000_01:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Joint_Large_Sum_At_53000_01:
  # 53.000,00 + 0,01 = 53.000,01 > 53.000,00 → 0,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $53,000.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

### 5.A.5 Prelación de los dos supuestos del Ocho.3

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Ind_Large_At_25000_00_Beats_NoLarge:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Ind_Large_At_25000_00_Beats_NoLarge:
  # 25.000,00 en individual: sin familia numerosa la puerta es 20.000,00 → 0,00; con familia
  # numerosa es 33.000,00 → 120,00. La misma base cambia de resultado según el supuesto del Ocho.3.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Joint_Large_At_45000_00_Beats_NoLarge:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Joint_Large_At_45000_00_Beats_NoLarge:
  # 45.000,00 en conjunta: sin familia numerosa la puerta es 40.000,00 → 0,00; con familia
  # numerosa es 53.000,00 → 120,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Joint_NoLarge_At_45000_00_No_Relief:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Joint_NoLarge_At_45000_00_No_Relief:
  # El otro lado del caso anterior: 45.000,00 en conjunta SIN familia numerosa → 0,00, porque el
  # límite aplicable es 40.000,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Ind_Large_At_40000_00_No_Joint_Relief:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Ind_Large_At_40000_00_No_Joint_Relief:
  # 40.000,00 en individual con familia numerosa: el límite del supuesto b).1.º es 33.000,00, así
  # que 40.000,00 queda fuera → 0,00. El límite de 40.000,00 es el de la declaración conjunta
  # sin familia numerosa (a).2.º) y no rescata una declaración individual.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

### 5.B Cuantía del Ocho.2 y minoración por becas del Ocho.6

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Scholarship_Zero_Singleton:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Scholarship_Zero_Singleton:
  # Sin beca: 120,00 − 0,00 = 120,00. Lista de un solo elemento.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Scholarship_0_01:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Scholarship_0_01:
  # Beca mínima positiva: 120,00 − 0,01 = 119,99. Es el «$0,01» de la frontera del suelo.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.01 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $119.99
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Scholarship_50_00:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Scholarship_50_00:
  # La beca cubre parte del gasto: 120,00 − 50,00 = 70,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $50.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $70.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Scholarship_119_99:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Scholarship_119_99:
  # Un céntimo antes de anular la deducción: 120,00 − 119,99 = 0,01.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $119.99 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Scholarship_120_00:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Scholarship_120_00:
  # La beca cubre la totalidad del importe: 120,00 − 120,00 = 0,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $120.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Scholarship_120_01_Floor:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Scholarship_120_01_Floor:
  # Un céntimo por encima: 120,00 − 120,01 = −0,01 → suelo 0,00, nunca un importe negativo
  # (ADR 003 §4.1).
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $120.01 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Scholarship_500_00_Floor:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Scholarship_500_00_Floor:
  # Beca muy superior al importe legal: 120,00 − 500,00 = −380,00 → suelo 0,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $500.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Two_Descendants_No_Scholarship:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Two_Descendants_No_Scholarship:
  # Cuantía por descendiente: (120,00 − 0,00) + (120,00 − 0,00) = 240,00; ÷ 1 = 240,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }; Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $240.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Three_Descendants_Mixed:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Three_Descendants_Mixed:
  # Tres descendientes: 120,00 − 0,00 = 120,00 ; 120,00 − 60,00 = 60,00 ; 120,00 − 200,00 =
  # −80,00 → 0,00. Suma = 180,00; ÷ 1 = 180,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }; Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $60.00 }; Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $200.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $180.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Floor_Per_Summand_Not_Global:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Floor_Per_Summand_Not_Global:
  # El suelo es por sumando: (120,00 − 200,00 = −80,00 → 0,00) + (120,00 − 0,00 = 120,00) =
  # 120,00. Recortar solo el total daría 120,00 − 200,00 + 120,00 = 40,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $200.00 }; Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Negative_Scholarship_Keeps_120_00:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Negative_Scholarship_Keeps_120_00:
  # Importe negativo literal: beca −50,00. El Ocho.6 manda MINORAR («deberá minorarse») y el
  # Ocho.2 fija la cuantía en 120,00 por descendiente, que es por tanto también su techo: una beca
  # negativa no puede elevar la deducción a 120,00 + 50,00 = 170,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: -$50.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

### 5.C Prorrateo del Ocho.4

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Sharing_One_Taxpayer:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Sharing_One_Taxpayer:
  # Un solo declarante con derecho: 120,00 ÷ 1 = 120,00 (no hay reparto).
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Sharing_One_Of_Two:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Sharing_One_Of_Two:
  # Dos declarantes con derecho: 120,00 ÷ 2 = 60,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.school_materials_deduction = $60.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Sharing_One_Of_Three:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Sharing_One_Of_Three:
  # Tres declarantes: 120,00 ÷ 3 = 40,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.school_materials_deduction = $40.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Sharing_One_Of_Four:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Sharing_One_Of_Four:
  # Cuatro declarantes: 120,00 ÷ 4 = 30,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Sharing_One_Of_Seven:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Sharing_One_Of_Seven:
  # División inexacta: 120,00 ÷ 7 = 17,142857142857… → 17,14 (un solo redondeo a céntimos).
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.school_materials_deduction = $17.14
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Sharing_Half_Cent_Rounds_Away_From_Zero:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Sharing_Half_Cent_Rounds_Away_From_Zero:
  # (120,00 − 0,01) ÷ 2 = 59,995, exactamente medio céntimo: la mitad se va hacia arriba en valor
  # absoluto (ADR 003 §4.2) → 60,00, no 59,99.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.01 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.school_materials_deduction = $60.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Sharing_Third_With_Scholarship:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Sharing_Third_With_Scholarship:
  # Prorrateo del importe YA minorado: (120,00 − 50,00) ÷ 3 = 70,00 ÷ 3 = 23,3333… → 23,33.
  # Repartir antes de minorar daría 40,00 − 16,6666… = 23,33 también, pero esto fija el orden
  # legal: el Ocho.4 prorratea «el importe de la misma», ya minorado por el Ocho.6.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $50.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.school_materials_deduction = $23.33
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Sharing_Two_Descendants_Of_Two:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Sharing_Two_Descendants_Of_Two:
  # Dos descendientes sin beca entre dos declarantes: (120,00 + 120,00) ÷ 2 = 240,00 ÷ 2 = 120,00.
  # Prorratear un único 120,00 por declaración daría 60,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }; Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Sharing_Two_Descendants_Of_Three:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Sharing_Two_Descendants_Of_Three:
  # (120,00 + 120,00) ÷ 3 = 240,00 ÷ 3 = 80,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }; Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.school_materials_deduction = $80.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Sharing_Four_Descendants_Of_Five:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Sharing_Four_Descendants_Of_Five:
  # (120,00 × 4) ÷ 5 = 480,00 ÷ 5 = 96,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }; Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }; Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }; Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 5
  assertion result.school_materials_deduction = $96.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Sharing_Zero_No_Prorate:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Sharing_Zero_No_Prorate:
  # Divisor a 0: el texto no contempla «cero declarantes con derecho», así que se aplica la
  # convención Integer.max of (n, 1) —un divisor nulo no reparte, no anula—: 120,00 ÷ 1 = 120,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Sharing_Zero_With_Two_Descendants:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Sharing_Zero_With_Two_Descendants:
  # Divisor a 0 con dos descendientes: (120,00 + 60,00) ÷ 1 = 180,00. El divisor nulo no reparte
  # lo ya minorado por la beca de 60,00 del segundo descendiente.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }; Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $60.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.school_materials_deduction = $180.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Sharing_Not_Applied_When_Gate_Fails:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Sharing_Not_Applied_When_Gate_Fails:
  # La puerta de renta se cierra antes del reparto: 20.000,01 > 20.000,00 en individual → 0,00,
  # no 120,00 ÷ 3 = 40,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Sharing_Two_With_Negative_Base:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Sharing_Two_With_Negative_Base:
  # Base imponible general negativa: −1.000,00 + 0,00 = −1.000,00 ≤ 20.000,00 → acceso. La
  # deducción no se recorta por el signo de la base: 120,00 ÷ 2 = 60,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.school_materials_deduction = $60.00
```

### 5.D Lista vacía, lista de un elemento y bases a cero

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Empty_List_Zero:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Empty_List_Zero:
  # Lista vacía: no hay descendiente con derecho al mínimo del art. 58, así que la suma es la suma
  # vacía → 0,00, aunque el acceso se cumpla con bases a 0,00.
  definition result.descendants equals []
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Empty_List_With_Zero_Sharing:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Empty_List_With_Zero_Sharing:
  # Lista vacía y divisor a 0: la suma vacía es 0,00 y el divisor blindado no la altera → 0,00
  # (no hay división por cero que explotar).
  definition result.descendants equals []
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Bases_At_Zero:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Bases_At_Zero:
  # Frontera inferior del umbral: 0,00 + 0,00 = 0,00 ≤ 20.000,00 → acceso; 120,00 ÷ 1 = 120,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Bases_At_One_Cent:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Bases_At_One_Cent:
  # El mínimo positivo de la suma de bases: 0,01 + 0,00 = 0,01 ≤ 20.000,00 → 120,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Savings_Alone_At_Limit:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Savings_Alone_At_Limit:
  # Toda la suma viene de la base del ahorro: 0,00 + 20.000,00 = 20.000,00 ≤ 20.000,00 → 120,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Negative_General_Base:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Negative_General_Base:
  # Importe negativo literal en una base: −1.000,00 + 0,00 = −1.000,00, que no supera 20.000,00
  # → acceso. El signo de la base no recorta la deducción: 120,00 − 0,00 = 120,00.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU10_Negative_Both_Bases:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_Oracle_Murcia_W2MU10_Negative_Both_Bases:
  # Las dos bases negativas: −1.000,00 + −5.000,00 = −6.000,00 ≤ 20.000,00 → acceso; 120,00 ÷ 1
  # = 120,00. Comparar la suma negativa con el límite es una comparación, no un recorte a cero.
  definition result.descendants equals
      [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant { -- scholarship_amount: $0.00 }]
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals -$5,000.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

## 6. Cobertura de las clases de entrada y de las fronteras

| Clase / umbral | Dónde se prueba |
| :--- | :--- |
| `negative_money` | §5.B `Negative_Scholarship_Keeps_120_00` (beca `-$50.00`); §5.D `Negative_General_Base` y `Negative_Both_Bases` (bases `-$1,000.00` y `-$5,000.00`) |
| `zero_divisor` | §5.C `Sharing_Zero_No_Prorate`, `Sharing_Zero_With_Two_Descendants` y §5.D `Empty_List_With_Zero_Sharing` (`taxpayers_sharing_deduction equals 0`) |
| `empty_and_singleton_list` | §5.D `Empty_List_Zero` y `Empty_List_With_Zero_Sharing` (`[]`); listas de un elemento en §5.A, §5.B y §5.C; de dos, tres y cuatro en §5.B y §5.C |
| `boundary_dates` | no declarada por el ticket y sin aplicación: el `scope` no recibe fechas |
| `$20,000.00` | §5.A 19.999,99 / 20.000,00 / 20.000,01 en individual, más el reparto entre las dos bases |
| `$40,000.00` | §5.A 39.999,99 / 40.000,00 / 40.000,01 en conjunta |
| `$33,000.00` | §5.A 32.999,99 / 33.000,00 / 33.000,01 en individual con familia numerosa |
| `$53,000.00` | §5.A 52.999,99 / 53.000,00 / 53.000,01 en conjunta con familia numerosa |
| `$120.00` (cuantía del Ocho.2 y techo por descendiente) | §5.B: beca 119,99 → `$0.01`; 120,00 → `$0.00`; 120,01 → `$0.00`; beca negativa → `$120.00` |
| suelo `$0` en `$0` y `$0.01` | §5.D `Bases_At_Zero` y `Bases_At_One_Cent`; §5.B `Scholarship_119_99` y `Scholarship_120_00` |
| redondeo único del prorrateo | §5.C `Sharing_One_Of_Seven` (17,14), `Sharing_Half_Cent_Rounds_Away_From_Zero` (60,00) y `Sharing_Third_With_Scholarship` (23,33) |
