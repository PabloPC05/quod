> Using Murcia_school_materials_deduction
> Using Fiscal_types

# Tests (Coder) — W2-MU-10 Deducción por gastos en la adquisición de material escolar y libros de texto

Los cuatro umbrales en dinero del ticket (art. 1.Ocho.3) se prueban en `u - 0,01`, `u` y `u + 0,01`,
cada punto con su importe literal en los bloques `catala` de abajo:

| Umbral | Precepto | Casos |
| :--- | :--- | :--- |
| `$20,000.00` | art. 1.Ocho.3.a).1.º, «no supere los 20.000 euros» en individual sin familia numerosa | `$19,999.99`, `$20,000.00`, `$20,000.01` |
| `$40,000.00` | art. 1.Ocho.3.a).2.º, «no supere los 40.000 euros» en conjunta sin familia numerosa | `$39,999.99`, `$40,000.00`, `$40,000.01` |
| `$33,000.00` | art. 1.Ocho.3.b).1.º, «no supere los 33.000 euros» en individual con familia numerosa | `$32,999.99`, `$33,000.00`, `$33,000.01` |
| `$53,000.00` | art. 1.Ocho.3.b).2.º, «no supere los 53.000 euros» en conjunta con familia numerosa | `$52,999.99`, `$53,000.00`, `$53,000.01` |

«No supere U» es `<= U`, así que el importe exacto conserva el derecho y solo el céntimo siguiente lo
retira (ADR 003 §1.1). La base que se mide es la suma de la base imponible general y de la del ahorro:
un caso por umbral reparte la suma entre las dos bases para fijar que se suman antes de comparar.

El importe `$0` se prueba en `$0.00` (sin beca, deducción íntegra de 120,00; y bases a cero, que están
dentro de todos los límites) y en `$0.01` (beca de un céntimo, deducción de 119,99).

Las clases de entrada del ticket se cubren así: `empty_and_singleton_list` con la lista vacía de
descendientes, que da `$0.00` sin regla aparte porque `Money.sum` de una lista vacía es cero, y con las
listas de un solo descendiente, que son la mayoría de los casos; `negative_money` con una beca negativa,
que la acotación de la resta en [0; 120] deja en la cuantía íntegra de 120,00 sin elevarla por encima, y
con una base imponible general negativa, que se conserva con su signo y no retira el derecho (arts. 48.a
y 50.3 LIRPF, ADR 003 §4.1); `zero_divisor` con `taxpayers_sharing_deduction = 0`, que el módulo acota en
1 con `Integer.max of (n, 1)` antes de dividir (ADR 003 §4.4), y con el divisor negativo, que cae en la
misma acotación.

Los importes esperados están calculados a mano desde el art. 1.Ocho y la aritmética de `money` de
`src/core/fiscal_types.catala_en.md` §4, sin ejecutar el módulo. La cadena de cada descendiente es
`max(0; 120 − beca) × min(1; max(0; 1 ÷ declarantes))`, con un único redondeo por sumando y la suma en
céntimos ya exactos (ADR 003 §3.d.1). El caso `Prorrateo_Redondeo_Por_Sumando` discrimina esa lectura:
con siete declarantes cada descendiente aporta 120,00 / 7 = 17,142857… → 17,14 y dos descendientes suman
34,28, mientras que una sola conversión a `money` al cerrar la suma daría 240,00 / 7 = 34,285714… → 34,29.

## Art. 1.Ocho.3.a).1.º — límite de 20.000 euros en declaración individual sin familia numerosa

```catala
#[test]
declaration scope Test_W2MU10_Coder_Ind_20000_u_menos_0_01:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Ind_20000_u_menos_0_01:
  # u - 0,01 del límite individual: 19.999,99 euros están dentro y la deducción es la cuantía íntegra
  # del art. 1.Ocho.2, 120,00 euros por descendiente, sin beca que la minore.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Ind_20000_u:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Ind_20000_u:
  # u del límite individual: «no supere los 20.000 euros» es `<=` (ADR 003 §1.1), de modo que los
  # 20.000,00 euros exactos conservan el derecho.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Ind_20000_u_mas_0_01:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Ind_20000_u_mas_0_01:
  # u + 0,01 del límite individual: el céntimo siguiente retira el derecho y la deducción es 0,00,
  # porque el apartado 3 es un requisito de acceso y no un recorte del importe.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Ind_20000_Suma_De_Las_Dos_Bases:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Ind_20000_Suma_De_Las_Dos_Bases:
  # El precepto mide «la cantidad resultante de la suma de la base imponible general y de la base
  # imponible del ahorro»: 10.000,00 + 10.000,01 = 20.000,01 supera el límite aunque ninguna de las dos
  # bases lo supere por separado.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Ind_Bases_Cero:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Ind_Bases_Cero:
  # Las dos bases a 0,00: la suma está dentro de los cuatro límites y la deducción es la cuantía
  # íntegra. Es el extremo inferior de la base imponible.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

## Art. 1.Ocho.3.a).2.º — límite de 40.000 euros en declaración conjunta sin familia numerosa

```catala
#[test]
declaration scope Test_W2MU10_Coder_Conj_40000_u_menos_0_01:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Conj_40000_u_menos_0_01:
  # u - 0,01 del límite conjunto sin familia numerosa: la suma de las bases queda dentro y la
  # deducción es 120,00 euros.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $9,999.99
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Conj_40000_u:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Conj_40000_u:
  # u del límite conjunto sin familia numerosa: 40.000,00 euros exactos conservan el derecho.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Conj_40000_u_mas_0_01:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Conj_40000_u_mas_0_01:
  # u + 0,01 del límite conjunto sin familia numerosa: sin derecho, la deducción es 0,00.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

## Art. 1.Ocho.3.b).1.º — límite de 33.000 euros en declaración individual con familia numerosa

```catala
#[test]
declaration scope Test_W2MU10_Coder_Ind_FN_33000_u_menos_0_01:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Ind_FN_33000_u_menos_0_01:
  # u - 0,01 del límite individual con familia numerosa: 32.999,99 euros están dentro y la cuantía
  # sigue siendo la del art. 1.Ocho.2, porque el título solo mueve el techo de renta.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Ind_FN_33000_u:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Ind_FN_33000_u:
  # u del límite individual con familia numerosa: 33.000,00 euros exactos conservan el derecho.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $33,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Ind_FN_33000_u_mas_0_01:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Ind_FN_33000_u_mas_0_01:
  # u + 0,01 del límite individual con familia numerosa: 33.000,01 euros retiran el derecho.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Ind_30000_Con_Y_Sin_Familia_Numerosa:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Ind_30000_Con_Y_Sin_Familia_Numerosa:
  # 30.000,00 euros en individual están fuera del límite de las familias no numerosas (20.000) y dentro
  # del de las numerosas (33.000): el título de familia numerosa elige la pareja de límites y no la
  # cuantía. Sin el título, 0,00.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Ind_30000_Familia_Numerosa:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Ind_30000_Familia_Numerosa:
  # Mismo supuesto que el caso anterior con el título de familia numerosa: el límite aplicable pasa a
  # ser de 33.000 euros y la deducción es la cuantía íntegra.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

## Art. 1.Ocho.3.b).2.º — límite de 53.000 euros en declaración conjunta con familia numerosa

```catala
#[test]
declaration scope Test_W2MU10_Coder_Conj_FN_53000_u_menos_0_01:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Conj_FN_53000_u_menos_0_01:
  # u - 0,01 del límite conjunto con familia numerosa: la suma de las bases queda dentro.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $7,999.99
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Conj_FN_53000_u:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Conj_FN_53000_u:
  # u del límite conjunto con familia numerosa: 53.000,00 euros exactos conservan el derecho.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $53,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Conj_FN_53000_u_mas_0_01:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Conj_FN_53000_u_mas_0_01:
  # u + 0,01 del límite conjunto con familia numerosa: sin derecho, la deducción es 0,00.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $53,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

## Art. 1.Ocho.2 y 1.Ocho.6 — cuantía de 120 euros y minoración por becas

```catala
#[test]
declaration scope Test_W2MU10_Coder_Beca_Cero:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Beca_Cero:
  # Clase `$0` en la entrada de la beca: sin becas ni ayudas, la deducción es la cuantía íntegra.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Beca_Un_Centimo:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Beca_Un_Centimo:
  # Clase `$0` en su primer céntimo: una beca de 0,01 euros minora la deducción en ese céntimo
  # (120,00 - 0,01 = 119,99) y no se redondea a la baja.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.01
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $119.99
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Beca_Parcial:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Beca_Parcial:
  # El apartado 6 minora «en la cantidad correspondiente a las becas y ayudas […] que cubra la
  # totalidad o parte de los gastos»: 120,00 - 50,00 = 70,00.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $50.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $70.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Beca_Igual_A_La_Cuantia:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Beca_Igual_A_La_Cuantia:
  # Una beca de 120,00 euros cubre la totalidad de la cuantía y la deja en 0,00.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $120.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Beca_Mayor_Que_La_Cuantia:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Beca_Mayor_Que_La_Cuantia:
  # Suelo en `$0` por sumando (ADR 003 §4.1): una beca de 200,00 euros deja el descendiente en 0,00 y
  # no genera una deducción negativa.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $200.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Beca_Negativa:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Beca_Negativa:
  # Clase `negative_money`: una beca negativa es un dato fuera de contrato y no puede elevar la
  # deducción por encima de los 120 euros del apartado 2; la resta de la beca queda acotada en
  # [0; 120] y el resultado es la cuantía íntegra (ADR 003 §4.1).
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: -$10.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Base_General_Negativa:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Base_General_Negativa:
  # Clase `negative_money`: la base imponible general negativa se conserva con su signo (arts. 48.a y
  # 50.3 LIRPF, ADR 003 §4.1); la suma de las bases queda dentro del límite y la deducción se aplica.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $120.00
```

## Art. 1.Ocho.4 — prorrateo por partes iguales entre los declarantes con derecho

```catala
#[test]
declaration scope Test_W2MU10_Coder_Prorrateo_Dos_Declarantes:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Prorrateo_Dos_Declarantes:
  # «el importe de la misma se prorrateará por partes iguales en la declaración de cada uno de ellos»:
  # 120,00 / 2 = 60,00 en cada declaración.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.school_materials_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Prorrateo_Tres_Declarantes:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Prorrateo_Tres_Declarantes:
  # 120,00 / 3 = 40,00 exactos por declarante.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.school_materials_deduction = $40.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Prorrateo_Con_Beca:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Prorrateo_Con_Beca:
  # El orden del precepto es el del apartado 2, el 6 y el 4: primero la minoración por becas
  # (120,00 - 10,00 = 110,00) y después el reparto (110,00 / 2 = 55,00).
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $10.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.school_materials_deduction = $55.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Prorrateo_Redondeo_Por_Sumando:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Prorrateo_Redondeo_Por_Sumando:
  # Un solo redondeo por sumando (ADR 003 §3.d.1): 120,00 / 7 = 17,142857… → 17,14 por descendiente y
  # dos descendientes suman 34,28. Una sola conversión a `money` al cerrar la suma daría 240,00 / 7 =
  # 34,285714… → 34,29.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     };
     Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.school_materials_deduction = $34.28
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Prorrateo_Dos_Descendientes_Con_Becas_Distintas:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Prorrateo_Dos_Descendientes_Con_Becas_Distintas:
  # La beca es por descendiente y el reparto va después: (120,00 - 10,00) / 4 = 27,50 para el primero y
  # 120,00 / 4 = 30,00 para el segundo; total 57,50.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $10.00
     };
     Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.school_materials_deduction = $57.50
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Prorrateo_Divisor_Cero:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Prorrateo_Divisor_Cero:
  # Clase `zero_divisor`: el divisor se acota en 1 antes de dividir (`Integer.max of (n, 1)`,
  # ADR 003 §4.4), de modo que un dato fuera de contrato no llega al denominador y la deducción queda
  # en la cuantía íntegra de 120,00.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Prorrateo_Divisor_Negativo:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Prorrateo_Divisor_Negativo:
  # La misma acotación con un divisor negativo: la fracción no puede superar 1 (ADR 003 §3.e.2), así
  # que la deducción no se eleva por encima de los 120 euros del apartado 2.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals -1
  assertion result.school_materials_deduction = $120.00
```

## Lista de descendientes — extremos del recorrido

```catala
#[test]
declaration scope Test_W2MU10_Coder_Lista_Vacia:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Lista_Vacia:
  # Clase `empty_and_singleton_list`, extremo inferior: sin descendientes que den derecho al mínimo del
  # art. 58 LIRPF no hay deducción. `Money.sum` de una lista vacía es cero y no hace falta regla aparte.
  definition result.descendants equals []
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU10_Coder_Dos_Descendientes_Suma:
  output result scope Murcia_school_materials_deduction.MurciaSchoolMaterialsDeduction

scope Test_W2MU10_Coder_Dos_Descendientes_Suma:
  # La cuantía es por descendiente: dos descendientes sin beca suman 120,00 + 120,00 = 240,00, que es
  # lo que distingue la lectura por descendiente de una cuantía única por declaración.
  definition result.descendants equals
    [Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     };
     Murcia_school_materials_deduction.MurciaSchoolMaterialsDescendant {
       -- scholarship_amount: $0.00
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $240.00
```
