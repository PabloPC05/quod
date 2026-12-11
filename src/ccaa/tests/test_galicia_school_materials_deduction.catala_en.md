> Using Galicia_school_materials_deduction

# Tests de frontera — W2-GA-14. Deducción por la adquisición de libros de texto y material escolar (art. 5.Veinticinco del Decreto Legislativo 1/2011)

Los cuatro umbrales del ticket se prueban en sus puntos de frontera y los importes que el módulo
devuelve se contrastan al céntimo en cada caso. Los esperados están calculados a mano desde el
texto del artículo, sin ejecutar el módulo.

- **Tope de 105 euros por descendiente matriculado (art. 5.Veinticinco.1).** Es el umbral que
  decide el importe, así que sus tres puntos se prueban sobre la deducción resultante: la base que
  da `$104.99` (`u - 0.01`), la que da exactamente `$105.00` (`u`) y la que daría `$105.01`
  (`u + 0.01`), que el tope rebaja otra vez a `$105.00`. El tope se prueba además con dos
  descendientes, donde vale `$210.00`.
- **Renta per cápita de 30.000 euros (art. 5.Veinticinco.4).** «Igual o inferior» es `<=` (ADR 003
  §1.1), de modo que `$30,000.00` de renta per cápita sí da derecho y `$30,000.01` no. Se prueba
  con un solo miembro computable —donde el cociente es la propia renta— y con tres y cuatro
  miembros, para que el umbral se ejercite sobre el cociente y no solo sobre el numerador.
- **15 % (art. 5.Veinticinco.1).** El porcentaje no es una condición, es el coeficiente de la
  cuantía: se contrasta con bases en las que el producto es exacto (`$175.00` → `$26.25`) y con
  bases en las que el producto deja fracción de céntimo, que es donde se ve el redondeo único
  (`$999.97` → `$150.00`; `$333.33` → `$50.00`, que trunca daría un céntimo menos).
- **33 % (art. 5.Veinticinco.4).** El grado de discapacidad no entra en el módulo: lo que entra es
  el número de miembros computables con la duplicación ya aplicada («computarán por dos los
  miembros que acrediten una discapacidad igual o superior al 33 %»). Su efecto se prueba desde
  los dos lados del umbral con la misma renta de `$120,000.00`: sin el doble cómputo son tres
  miembros y `$40,000.00` de renta per cápita —no hay deducción—, y con un miembro que acredita el
  grado son cuatro miembros y `$30,000.00` —sí la hay—. Los dos céntimos que rodean ese punto,
  `$120,000.04` y `$119,999.96`, cierran la frontera del cómputo.

El `$0` se prueba en `$0` y en `$0.01` de base, y aparece además en los supuestos que el texto deja
sin deducción: base sin descendientes matriculados, renta per cápita por encima de 30.000 euros y
beca o ayuda pública del mismo curso escolar.

La clase de entrada `zero_divisor` se cubre en el apartado 5: el denominador de la renta per cápita
es el número de miembros computables, que es la precondición que el ADR 003 §4.4 deja al llamador y
que el módulo blinda con `Decimal.max` en 1 antes de dividir. Se incluye también una base negativa
—dato fuera de dominio, porque la base es el importe satisfecho con derecho a deducción— para fijar
que la deducción se acota en `$0` y nunca es una minoración negativa de cuota (ADR 003 §4.1).

## 1. Art. 5.Veinticinco.1 — el 15 % y el tope de 105 euros

```catala
#[test]
declaration scope Test_W2GA14_Coder_Base_Cero:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Base_Cero:
  # `$0` en `$0`: sin cantidades satisfechas no hay deducción.
  definition result.school_materials_deduction_base equals $0
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Base_Un_Centimo:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Base_Un_Centimo:
  # `$0` en `$0.01`: el 15 % de un céntimo son 0,15 céntimos y redondea a `$0.00`.
  definition result.school_materials_deduction_base equals $0.01
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Porcentaje_Exacto:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Porcentaje_Exacto:
  # Art. 5.Veinticinco.1: el 15 % de $175.00 son $26.25 exactos, muy por debajo del tope.
  definition result.school_materials_deduction_base equals $175.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $26.25
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Tope_Menos_Un_Centimo:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Tope_Menos_Un_Centimo:
  # `u - 0.01` del tope de $105.00: el 15 % de $699.93 son 104,9895 euros, que redondean a
  # $104.99 y se quedan por debajo del límite.
  definition result.school_materials_deduction_base equals $699.93
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $104.99
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Tope_Exacto:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Tope_Exacto:
  # `u` del tope de $105.00: el 15 % de $700.00 son $105.00 exactos, que es el límite por un
  # descendiente matriculado y se aplica entero.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $105.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Tope_Mas_Un_Centimo:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Tope_Mas_Un_Centimo:
  # `u + 0.01` del tope de $105.00: el 15 % de $700.07 son $105.01 y el tope los rebaja a
  # $105.00. Es el caso que separa al tope de la deducción del tope de la base.
  definition result.school_materials_deduction_base equals $700.07
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $105.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Sin_Descendientes_Matriculados:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Sin_Descendientes_Matriculados:
  # Art. 5.Veinticinco.1: el tope es «por descendiente matriculado», así que sin descendientes vale
  # $0 y la deducción también, por mucha cantidad satisfecha que haya.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 0
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Tope_Dos_Descendientes_Bajo_Limite:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Tope_Dos_Descendientes_Bajo_Limite:
  # El tope se dobla con el número de descendientes matriculados: 2 × $105.00 son $210.00, y el
  # 15 % de $1,000.00 son $150.00, que no llega.
  definition result.school_materials_deduction_base equals $1,000.00
  definition result.qualifying_descendants_count equals 2
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Tope_Dos_Descendientes_Exacto:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Tope_Dos_Descendientes_Exacto:
  # El 15 % de $1,400.00 son $210.00, exactamente el tope de dos descendientes.
  definition result.school_materials_deduction_base equals $1,400.00
  definition result.qualifying_descendants_count equals 2
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $210.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Tope_Dos_Descendientes_Excedido:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Tope_Dos_Descendientes_Excedido:
  # El 15 % de $1,500.00 son $225.00 y el tope de dos descendientes los rebaja a $210.00.
  definition result.school_materials_deduction_base equals $1,500.00
  definition result.qualifying_descendants_count equals 2
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $210.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Redondeo_Unico_Al_Centimo:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Redondeo_Unico_Al_Centimo:
  # Art. 5.Veinticinco.1 y ADR 003 §3.d.1: el 15 % de $999.97 son 149,9955 euros. Un solo
  # redondeo al céntimo, mitad al alza, da $150.00; truncar daría $149.99.
  definition result.school_materials_deduction_base equals $999.97
  definition result.qualifying_descendants_count equals 2
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Redondeo_Unico_Hacia_Arriba:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Redondeo_Unico_Hacia_Arriba:
  # El 15 % de $333.33 son 49,9995 euros, que redondean a $50.00: un céntimo más que el
  # truncamiento y la prueba de que no hay dos productos encadenados sobre `money`.
  definition result.school_materials_deduction_base equals $333.33
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $50.00
```

## 2. Art. 5.Veinticinco.4 — renta per cápita igual o inferior a 30.000 euros

```catala
#[test]
declaration scope Test_W2GA14_Coder_Renta_29_999_99:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Renta_29_999_99:
  # `u - 0.01` del umbral, con un miembro computable: $29,999.99 de renta per cápita cumplen el
  # requisito y la deducción se aplica entera.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $29,999.99
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $105.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Renta_30_000_00:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Renta_30_000_00:
  # `u` del umbral: «igual o inferior a 30.000 euros» es `<=` (ADR 003 §1.1), así que la renta per
  # cápita de $30,000.00 exactos sí da derecho a la deducción.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $30,000.00
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $105.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Renta_30_000_01:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Renta_30_000_01:
  # `u + 0.01` del umbral: un céntimo más de renta per cápita deja el apartado 4 sin cumplir y la
  # regla base devuelve $0.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $30,000.01
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Renta_Per_Capita_Tres_Miembros_Bajo:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Renta_Per_Capita_Tres_Miembros_Bajo:
  # El apartado 4 divide la renta de la unidad familiar entre los miembros computables:
  # $89,999.97 entre 3 son $29,999.99 de renta per cápita y el requisito se cumple aunque la renta
  # de la unidad familiar sea casi el triple del umbral.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $89,999.97
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $105.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Renta_Per_Capita_Tres_Miembros_Exacta:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Renta_Per_Capita_Tres_Miembros_Exacta:
  # $90,000.00 entre 3 son $30,000.00 de renta per cápita: el cociente cae justo en el umbral y
  # el «igual o inferior» lo admite.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $90,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $105.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Renta_Per_Capita_Tres_Miembros_Excedida:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Renta_Per_Capita_Tres_Miembros_Excedida:
  # $90,000.03 entre 3 son $30,000.01 de renta per cápita: un céntimo por encima del umbral y la
  # deducción desaparece.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $90,000.03
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Cociente_Exacto_Frente_A_Money:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Cociente_Exacto_Frente_A_Money:
  # ADR 003 §3.a: el umbral se resuelve con el cociente exacto. $90,000.01 entre 3 son
  # 30.000,0033… euros de renta per cápita, que superan el límite; redondeado a `money` antes de
  # comparar serían $30,000.00 y el módulo habría admitido la deducción.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $90,000.01
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0
```

## 3. Art. 5.Veinticinco.5 — incompatibilidad con becas y ayudas públicas del mismo curso

```catala
#[test]
declaration scope Test_W2GA14_Coder_Beca_Mismo_Curso_Escolar:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Beca_Mismo_Curso_Escolar:
  # Art. 5.Veinticinco.5: una beca o ayuda pública del mismo curso que cubra libros de texto y
  # material escolar excluye la deducción aunque el resto de requisitos se cumplan.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals true
  assertion result.school_materials_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Beca_Y_Renta_Per_Capita_Excedida:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Beca_Y_Renta_Per_Capita_Excedida:
  # Los apartados 4 y 5 concurren: la beca y una renta per cápita de $40,000.00. Las reglas están
  # encadenadas como excepciones de excepción y no hay `Conflict`; el resultado es $0 en los dos
  # caminos.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $40,000.00
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals true
  assertion result.school_materials_deduction = $0
```

## 4. Art. 5.Veinticinco.4 — el 33 % que computa por dos lo aplica el llamador

```catala
#[test]
declaration scope Test_W2GA14_Coder_Treinta_Y_Tres_Por_Ciento_Sin_Duplicar:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Treinta_Y_Tres_Por_Ciento_Sin_Duplicar:
  # Tres miembros computables y $120,000.00 de renta: $40,000.00 de renta per cápita, por encima
  # del umbral, y sin deducción.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $120,000.00
  definition result.computable_family_members equals 3.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Treinta_Y_Tres_Por_Ciento_Computa_Por_Dos:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Treinta_Y_Tres_Por_Ciento_Computa_Por_Dos:
  # La misma familia de tres miembros, con uno que acredita una discapacidad igual o superior al
  # 33 %: computa por dos y el divisor es 4, así que la renta per cápita baja a $30,000.00 y la
  # deducción se aplica.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $120,000.00
  definition result.computable_family_members equals 4.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $105.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Treinta_Y_Tres_Por_Ciento_Un_Centimo_Menos:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Treinta_Y_Tres_Por_Ciento_Un_Centimo_Menos:
  # `u - 0.01` del umbral con el doble cómputo: $119,999.96 entre 4 son $29,999.99 de renta per
  # cápita.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $119,999.96
  definition result.computable_family_members equals 4.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $105.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Treinta_Y_Tres_Por_Ciento_Un_Centimo_Mas:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Treinta_Y_Tres_Por_Ciento_Un_Centimo_Mas:
  # `u + 0.01` del umbral con el doble cómputo: $120,000.04 entre 4 son $30,000.01 de renta per
  # cápita y no hay derecho.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $120,000.04
  definition result.computable_family_members equals 4.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0
```

## 5. Clase de entrada `zero_divisor` y acotación en `$0`

```catala
#[test]
declaration scope Test_W2GA14_Coder_Divisor_Cero_Miembros_Computables:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Divisor_Cero_Miembros_Computables:
  # `zero_divisor`: el número de miembros computables es el denominador de la renta per cápita y
  # es al menos 1 por contrato (ADR 003 §4.4). Un 0 no puede llegar al cociente: el módulo blinda
  # el divisor en 1 y el resultado es determinista en lugar de una división por cero.
  definition result.school_materials_deduction_base equals $700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 0.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $105.00
```

```catala
#[test]
declaration scope Test_W2GA14_Coder_Base_Negativa_Acotada_En_Cero:
  output result scope Galicia_school_materials_deduction.GaliciaSchoolMaterialsDeduction

scope Test_W2GA14_Coder_Base_Negativa_Acotada_En_Cero:
  # ADR 003 §4.1: la deducción en cuota es una minoración y su importe nunca es negativo. Una base
  # negativa es un dato fuera de dominio —el llamador entrega el importe satisfecho con derecho a
  # deducción— y el módulo la acota en $0 en vez de devolver $105.00 negativos.
  definition result.school_materials_deduction_base equals -$700.00
  definition result.qualifying_descendants_count equals 1
  definition result.family_income equals $20,000.00
  definition result.computable_family_members equals 1.0
  definition result.public_scholarship_for_same_school_year equals false
  assertion result.school_materials_deduction = $0
```
