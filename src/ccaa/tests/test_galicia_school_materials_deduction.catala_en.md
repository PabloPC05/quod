> Using Galicia_school_materials_deduction

# Tests (Coder) — W2-GA-14. Deducción por la adquisición de libros de texto y material escolar (art. 5.Veinticinco)

Los umbrales del ticket se prueban en sus tres puntos. Los dos importes se prueban en el espacio de
la entrada, que es donde se mueven:

- **Tope de 105,00 euros por descendiente** (art. 5.Veinticinco.1): el 15 por 100 de 699,93 euros da
  104,9895 → 104,99 (`u - 0,01`), el de 700,00 euros da 105,00 exactos (`u`) y el de 700,07 euros da
  105,0105 → 105,01, que el tope recorta a 105,00 (`u + 0,01`). El límite es por descendiente y no
  por declaración, así que el punto `u + 0,01` del tope se comprueba también con dos descendientes a
  la vez.
- **Renta per cápita de 30.000,00 euros** (art. 5.Veinticinco.4): con tres miembros computables, una
  renta de 89.999,97 euros da 29.999,99 (`u - 0,01`), 90.000,00 euros da 30.000,00 (`u`) y 90.000,03
  euros da 30.000,01 (`u + 0,01`). «Igual o inferior» es `<=`, así que el punto exacto concede la
  deducción (ADR 003 §1.1).

El **15 por 100** no es un importe con céntimos: sus tres puntos son los del producto, 14,99, 15,00 y
15,01 euros de deducción, que se alcanzan con 99,93, 100,00 y 100,07 euros de gasto. El **33 por 100**
del apartado 4 tampoco se calcula aquí: es el grado acreditado que hace que un miembro compute por
dos, y el módulo recibe el número de miembros ya contado, así que se prueba por su efecto sobre el
cociente —tres miembros computables de dos personas del que una acredita el grado, frente a dos sin
él, con la misma renta— y no con una comparación de grado que la `catala-metadata` congelada no
recibe (decisión 7 del módulo).

Clase de entrada obligatoria del ticket, `zero_divisor`: el divisor es `computable_family_members`, y
se prueba a `0`, por debajo de su precondición («miembros >= 1», art. 5.Veinticinco.4), con renta
justo en el umbral y un céntimo por encima. El módulo acota el divisor con `Decimal.max of …, 1.0`
antes de dividir, de modo que un dato fuera de contrato no llega nunca al denominador (ADR 003 §4.4).

Redondeo único por sumando (ADR 003 §3.d.1 y ADR 004 §8):
`Test_W2GA14_Coder_Dos_Descendientes_Redondeo_Por_Sumando` fija el criterio del ADR 004 §8 con dos
descendientes de 0,10 euros —cada 15 por 100 es 0,015, que redondeado es 0,02, y la suma 0,04; una
sola conversión a `money` al cerrar la suma daría 0,03—, y
`Test_W2GA14_Coder_Dos_Descendientes_Tope_Por_Descendiente` separa la lectura por descendiente de la
del tope agregado: 1.000,00 y 100,00 euros de gasto dan 105,00 + 15,00 = 120,00 euros, no 165,00.

Clase `$0`: el gasto de `$0.00` y el de `$0.01` no generan deducción, y una lista vacía de
descendientes da `$0.00` sin regla aparte. Los importes esperados están calculados a mano desde el
art. 5.Veinticinco y el redondeo de `money` de `src/core/fiscal_types.catala_en.md` §4, sin ejecutar
el módulo.

## 1. Art. 5.Veinticinco.1 — tope de 105 euros por descendiente

```catala
#[test]
declaration scope Test_W2GA14_Coder_Tope_105_Cero:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Tope_105_Cero:
  # Extremo inferior: sin gasto no hay cantidad sobre la que aplicar el 15 por 100.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $0.00
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Tope_105_u_menos_0_01:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Tope_105_u_menos_0_01:
  # u - 0,01 del tope: 699,93 × 15 % = 104,9895, que redondeado una sola vez es 104,99, un céntimo
  # por debajo del límite del art. 5.Veinticinco.1.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $699.93
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $104.99
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Tope_105_u:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Tope_105_u:
  # u del tope: 700,00 × 15 % = 105,00 exactos, que es el límite «por descendiente matriculado».
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $700.00
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $105.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Tope_105_u_mas_0_01:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Tope_105_u_mas_0_01:
  # u + 0,01 del tope: 700,07 × 15 % = 105,0105, que redondeado es $105.01; el tope lo recorta a
  # 105,00. Prueba que el límite entra con `Money.min` sobre el producto ya compuesto.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $700.07
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $105.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Tope_105_Cuanto_Mas_Gasto:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Tope_105_Cuanto_Mas_Gasto:
  # El tope es un límite absoluto por descendiente: 10.000,00 × 15 % son 1.500,00 y la deducción
  # sigue siendo 105,00. No hay proporcionalidad por encima del límite.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $10,000.00
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $105.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Dos_Descendientes_Tope_Por_Descendiente:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Dos_Descendientes_Tope_Por_Descendiente:
  # ADR 004 §8: el tope es por descendiente. 1.000,00 al 15 % son 150,00, que se recortan a 105,00,
  # y 100,00 al 15 % son 15,00: total 120,00. Un solo tope sobre la base agregada de 1.100,00 daría
  # 165,00 (el 15 % del total, sin agotar el límite del segundo descendiente).
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $1,000.00
       -- public_scholarship_for_same_school_year: false
     };
     Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $100.00
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Dos_Descendientes_Redondeo_Por_Sumando:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Dos_Descendientes_Redondeo_Por_Sumando:
  # ADR 004 §8 y ADR 003 §3.d.1: un redondeo por sumando. Dos descendientes de 0,10 euros de gasto
  # dan 0,015 cada uno, que redondeado es 0,02; la deducción es 0,04. Una sola conversión a `money`
  # al cerrar la suma de 0,03 exactos daría 0,03.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $0.10
       -- public_scholarship_for_same_school_year: false
     };
     Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $0.10
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $0.04
```

## 2. Art. 5.Veinticinco.4 — renta per cápita de 30.000 euros

```catala
#[test]
declaration scope Test_W2GA14_Coder_Renta_Per_Capita_u_menos_0_01:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Renta_Per_Capita_u_menos_0_01:
  # u - 0,01 del umbral: 89.999,97 / 3 = 29.999,99 de renta per cápita, por debajo del límite, así
  # que la deducción se aplica íntegra.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $700.00
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $89,999.97
  definition result.computable_family_members equals 3.0
  assertion result.school_materials_deduction = $105.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Renta_Per_Capita_u:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Renta_Per_Capita_u:
  # u del umbral: 90.000,00 / 3 = 30.000,00. «Igual o inferior a 30.000 euros» es `<=` y el valor
  # exacto queda dentro (ADR 003 §1.1).
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $700.00
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $90,000.00
  definition result.computable_family_members equals 3.0
  assertion result.school_materials_deduction = $105.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Renta_Per_Capita_u_mas_0_01:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Renta_Per_Capita_u_mas_0_01:
  # u + 0,01 del umbral: 90.000,03 / 3 = 30.000,01. Sin el requisito del art. 5.Veinticinco.4 no
  # hay deducción, aunque el gasto sea el máximo que da derecho al tope.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $700.00
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $90,000.03
  definition result.computable_family_members equals 3.0
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Renta_Per_Capita_Sin_Redondeo:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Renta_Per_Capita_Sin_Redondeo:
  # ADR 004 §8: el cociente se compara exacto, sin redondearlo a `money`. 90.000,01 / 3 es
  # 30.000,00333…, mayor que 30.000,00, así que no concede la deducción; el cociente redondeado a
  # céntimos sería 30.000,00 y sí la concedería.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $700.00
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $90,000.01
  definition result.computable_family_members equals 3.0
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Renta_Per_Capita_Con_Fraccion_Bajo_El_Umbral:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Renta_Per_Capita_Con_Fraccion_Bajo_El_Umbral:
  # El cociente es 29.999,99666… y también queda por debajo del umbral: la comparación en `decimal`
  # funciona en los dos sentidos y no solo con importes divisibles entre tres.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $700.00
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $89,999.99
  definition result.computable_family_members equals 3.0
  assertion result.school_materials_deduction = $105.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Discapacidad_33_Computa_Por_Dos:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Discapacidad_33_Computa_Por_Dos:
  # Art. 5.Veinticinco.4: «computarán por dos los miembros que acrediten una discapacidad igual o
  # superior al 33 %». Una unidad familiar de dos personas en la que una acredita el grado tiene
  # tres miembros computables: 90.000,00 / 3 = 30.000,00 y la deducción se aplica.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $700.00
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $90,000.00
  definition result.computable_family_members equals 3.0
  assertion result.school_materials_deduction = $105.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Sin_Discapacidad_No_Computa_Por_Dos:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Sin_Discapacidad_No_Computa_Por_Dos:
  # La misma unidad familiar de dos personas sin el grado del 33 % computa por dos, no por tres:
  # 90.000,00 / 2 = 45.000,00 y la deducción no procede. El efecto del umbral del 33 % sobre el
  # cociente es el único que este `scope` puede probar, porque recibe el número ya contado.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $700.00
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $90,000.00
  definition result.computable_family_members equals 2.0
  assertion result.school_materials_deduction = $0.00
```

## 3. Art. 5.Veinticinco.1 — el 15 por ciento

```catala
#[test]
declaration scope Test_W2GA14_Coder_Quince_Por_Ciento_Cero:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Quince_Por_Ciento_Cero:
  # Clase `$0`: un gasto de 0,00 euros no genera deducción.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $0.00
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Quince_Por_Ciento_Cero_Uno:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Quince_Por_Ciento_Cero_Uno:
  # Clase `$0` en el céntimo siguiente: 0,01 × 15 % = 0,0015, que redondeado es 0,00.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $0.01
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Quince_Por_Ciento_u_menos_0_01:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Quince_Por_Ciento_u_menos_0_01:
  # u - 0,01 del producto: 99,93 × 15 % = 14,9895, que redondeado una sola vez es 14,99.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $99.93
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $14.99
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Quince_Por_Ciento_u:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Quince_Por_Ciento_u:
  # u del producto: 100,00 × 15 % = 15,00 exactos, por debajo del tope de 105,00.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $100.00
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Quince_Por_Ciento_u_mas_0_01:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Quince_Por_Ciento_u_mas_0_01:
  # u + 0,01 del producto: 100,07 × 15 % = 15,0105, que redondeado es 15,01.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $100.07
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $15.01
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Quince_Por_Ciento_Medio_Centimo_Al_Alza:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Quince_Por_Ciento_Medio_Centimo_Al_Alza:
  # El redondeo de `money` de `src/core/fiscal_types.catala_en.md` §4 redondea alejándose de cero:
  # 0,10 × 15 % = 0,015 da 0,02 y no 0,01. No hay regla propia en el módulo.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $0.10
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $0.02
```

## 4. Art. 5.Veinticinco.5 — becas y ayudas del mismo curso escolar

```catala
#[test]
declaration scope Test_W2GA14_Coder_Beca_Un_Descendiente_No_Deduce:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Beca_Un_Descendiente_No_Deduce:
  # ADR 004 §8 y Manual práctico de Renta 2025: la incompatibilidad es «para cada descendiente». El
  # primero, sin beca, agota su tope de 105,00; el segundo, con beca del mismo curso, no aporta
  # nada. La beca de uno no anula la deducción del otro.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $700.00
       -- public_scholarship_for_same_school_year: false
     };
     Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $100.00
       -- public_scholarship_for_same_school_year: true
     }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $105.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Beca_Todos_Los_Descendientes:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Beca_Todos_Los_Descendientes:
  # Con beca del mismo curso en todos los descendientes no queda gasto con derecho: la deducción es
  # cero aunque el gasto sea alto y la renta per cápita esté dentro del límite.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $700.00
       -- public_scholarship_for_same_school_year: true
     };
     Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_school_year: true
     }]
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Sin_Descendientes:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Sin_Descendientes:
  # Lista vacía: la suma de los sumandos de una lista vacía es cero y no hace falta regla aparte.
  definition result.descendants equals []
  definition result.family_income equals $0.00
  definition result.computable_family_members equals 1.0
  assertion result.school_materials_deduction = $0.00
```

## 5. Clase `zero_divisor` — el divisor `computable_family_members`

```catala
#[test]
declaration scope Test_W2GA14_Coder_Divisor_Cero_En_El_Umbral:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Divisor_Cero_En_El_Umbral:
  # Clase `zero_divisor`: el número de miembros computables a 0 está fuera de su precondición
  # (art. 5.Veinticinco.4: al menos un miembro computable). El módulo acota el divisor en 1 con
  # `Decimal.max of …, 1.0`, de modo que 30.000,00 / 1 = 30.000,00 y la deducción no se pierde por
  # un dato fuera de contrato (ADR 003 §4.4).
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $700.00
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $30,000.00
  definition result.computable_family_members equals 0.0
  assertion result.school_materials_deduction = $105.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Divisor_Cero_Sobre_El_Umbral:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Divisor_Cero_Sobre_El_Umbral:
  # El mismo divisor a 0 con la renta un céntimo por encima: acotado a 1 da 30.000,01, que ya no
  # cumple el requisito. El blindaje no convierte en cero el cociente ni concede la deducción.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $700.00
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $30,000.01
  definition result.computable_family_members equals 0.0
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Divisor_Menor_Que_Uno:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Divisor_Menor_Que_Uno:
  # Un divisor de 0,5 también está por debajo de la precondición y se acota en 1: 30.000,00 / 1 da
  # 30.000,00 y la deducción se aplica. Sin el blindaje, 30.000,00 / 0,5 = 60.000,00 la anularía.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $700.00
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $30,000.00
  definition result.computable_family_members equals 0.5
  assertion result.school_materials_deduction = $105.00
```

## 6. Síntesis — tope, renta per cápita y beca a la vez

```catala
#[test]
declaration scope Test_W2GA14_Coder_Sintesis_Dos_Descendientes:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Sintesis_Dos_Descendientes:
  # Dos descendientes sin beca y renta per cápita justo en el límite: 500,00 × 15 % = 75,00 y
  # 800,00 × 15 % = 120,00, recortado este último a 105,00. Total 180,00. La suma no tiene tope
  # propio: el límite de 105,00 es por descendiente (ADR 004 §8).
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_school_year: false
     };
     Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $800.00
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $60,000.00
  definition result.computable_family_members equals 2.0
  assertion result.school_materials_deduction = $180.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Sintesis_Sobre_Renta:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Sintesis_Sobre_Renta:
  # Los mismos descendientes con dos céntimos más de renta familiar: 60.000,02 / 2 = 30.000,01 y la
  # deducción del art. 5.Veinticinco desaparece entera, no descendiente a descendiente.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_school_year: false
     };
     Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $800.00
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $60,000.02
  definition result.computable_family_members equals 2.0
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Negative_Expense_Does_Not_Reduce_Other_Descendant:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Negative_Expense_Does_Not_Reduce_Other_Descendant:
  # Auditoría de la Tanda 3: el gasto negativo de un descendiente no puede restar de la deducción del
  # otro. El suelo en `$0` se aplica a cada sumando (ADR 003 §4.1), así que el descendiente con −100
  # euros aporta $0.00 y la deducción es el tope del otro, $105.00, no $90.00 (105,00 − 15,00).
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: -$100.00
       -- public_scholarship_for_same_school_year: false
     };
     Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $1,000.00
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $40,000.00
  definition result.computable_family_members equals 2.0
  assertion result.school_materials_deduction = $105.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Renta_Per_Capita_29999_99:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Renta_Per_Capita_29999_99:
  # Frontera inferior de la renta per cápita en `$29,999.99`: 59.999,98 / 2 queda por debajo de los
  # 30.000 euros del apartado 4 y la deducción se practica con su cuantía íntegra, el 15 % de 500,00
  # = $75.00.
  definition result.descendants equals
    [Galicia_school_materials_deduction.GaliciaSchoolMaterialsExpense {
       -- deductible_expense: $500.00
       -- public_scholarship_for_same_school_year: false
     }]
  definition result.family_income equals $59,999.98
  definition result.computable_family_members equals 2.0
  assertion result.school_materials_deduction = $75.00
```
