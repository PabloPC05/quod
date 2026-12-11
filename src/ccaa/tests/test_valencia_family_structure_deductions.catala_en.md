> Using Valencia_family_structure_deductions

# Tests de frontera — W2-CV-05. Deducciones por nacimiento múltiple, discapacidad del nacido y familia numerosa o monoparental (art. 4.Uno.b, c y d de la Ley 13/1997)

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo.

Las tres deducciones son cuantías fijas y los importes en dinero del ticket son cuatro: 246 euros
(letras b y c), 303 euros (letra c), 330 euros (letra d, categoría general) y 660 euros (letra d,
categoría especial). Cada uno se prueba en sus tres puntos de frontera, con el importe legal como
`$…` literal: el céntimo inferior (`$245.99`, `$302.99`, `$329.99` y `$659.99`), que se alcanza con el
coeficiente del art. 4.Cinco —el de una base liquidable un céntimo por encima del suelo de la banda,
que vale 0,99997 y 0,99999—; el importe exacto (`$246.00`, `$303.00`, `$330.00` y `$660.00`), con el
coeficiente 1 de la banda inferior a 27.000 y a 31.000 euros; y el céntimo superior (`$246.01`,
`$303.01`, `$330.01` y `$660.01`), que el precepto no permite alcanzar porque el coeficiente del
art. 4.Cinco no pasa de 1 y el reparto entre declarantes solo divide, así que se fija desde arriba con
una cota estricta. Con las tres cotas, un módulo que devolviera el céntimo de menos o el de más falla
el test.

El `$0` aparece en los supuestos que el texto deja sin deducción: sin parto múltiple ni adopciones
constituidas en la misma fecha, sin ninguna persona con el grado de discapacidad exigido, sin título
de familia numerosa o monoparental, y fuera del límite de renta del art. 4.Cuatro que corresponda a la
categoría. El redondeo único (ADR 003 §3.d.1) se fija con el coeficiente 0,99995 y dos declarantes: la
cadena exacta da 122,99385 → `$122.99`, mientras que redondear en dos pasos daría `$123.00`, y lo
mismo en la categoría especial (329,9835 → `$329.98` frente a `$329.99`).

Las clases de entrada del ticket se cubren al final: `negative_money` con coeficientes negativos,
fuera de dominio, más la cota `> -$0.01` sobre las salidas —el céntimo negativo más próximo a cero que
admite `money` con dos decimales, de modo que «> -$0.01» es exactamente «no es negativo»—; y
`zero_divisor` con `taxpayers_sharing_deduction` a cero, que es la precondición del reparto.

Los umbrales de grado de la letra c) —65 % de discapacidad general y 33 % de discapacidad intelectual
o mental— no son importes y no entran como `input` en la `catala-metadata` congelada: el hecho lo
contrasta el llamador al contar las personas con derecho, igual que los «demás requisitos que den
derecho a la aplicación del correspondiente mínimo por descendientes». Los tests lo fijan por los dos
lados del recuento: una persona con el grado devenga la cuantía y cero personas no devengan ninguna.

## 1. Letra b) — nacimiento o adopción múltiples (246 euros)

```catala
#[test]
declaration scope Test_W2CV05_Coder_Parto_Multiple_246:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction

scope Test_W2CV05_Coder_Parto_Multiple_246:
  # Art. 4.Uno.b): «Por nacimiento o adopción múltiples, durante el período impositivo, como
  # consecuencia de parto múltiple o de dos o más adopciones constituidas en la misma fecha: 246
  # euros», con el coeficiente del art. 4.Cinco de la banda inferior a 27.000 euros, que vale 1.
  # Frontera del importe por los dos lados: ni el céntimo de menos ni el céntimo de más.
  definition result.multiple_birth_or_adoption_events equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $246.00
  assertion result.multiple_birth_deduction > $245.99
  assertion result.multiple_birth_deduction < $246.01
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Parto_Multiple_Centimo_Inferior:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction

scope Test_W2CV05_Coder_Parto_Multiple_Centimo_Inferior:
  # Art. 4.Cinco.1: con la base liquidable en 27.000,09 euros el coeficiente es
  # 100 × (1 – 0,09 / 3.000) / 100 = 0,99997, y los 246 euros quedan en 245,99262 → $245.99. Es el
  # céntimo inferior de la frontera del importe, alcanzable por la minoración del apartado cinco.
  definition result.multiple_birth_or_adoption_events equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.99997
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $245.99
  assertion result.multiple_birth_deduction > $245.98
  assertion result.multiple_birth_deduction < $246.00
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Parto_Multiple_Sin_Eventos:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction

scope Test_W2CV05_Coder_Parto_Multiple_Sin_Eventos:
  # Sin parto múltiple ni dos o más adopciones constituidas en la misma fecha en el período no hay
  # hecho que retribuir: la deducción es $0.
  definition result.multiple_birth_or_adoption_events equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Parto_Multiple_Limite_De_Renta_No_Cumplido:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction

scope Test_W2CV05_Coder_Parto_Multiple_Limite_De_Renta_No_Cumplido:
  # Art. 4.Uno.b), que remite al párrafo primero del apartado cuatro: superados los límites de renta
  # no hay deducción por nacimiento o adopción múltiples.
  definition result.multiple_birth_or_adoption_events equals 1
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Parto_Multiple_Dos_Eventos_Misma_Cuantia:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction

scope Test_W2CV05_Coder_Parto_Multiple_Dos_Eventos_Misma_Cuantia:
  # El precepto fija la cuantía del hecho «durante el período impositivo» y no la distribuye «por
  # cada» nacimiento o adopción múltiples, así que el importe no se multiplica por el número de
  # eventos del período (nota 2 de las decisiones de modelado del módulo).
  definition result.multiple_birth_or_adoption_events equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $246.00
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Parto_Multiple_Dos_Declarantes:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction

scope Test_W2CV05_Coder_Parto_Multiple_Dos_Declarantes:
  # «Cuando más de un contribuyente declarante tenga derecho a la aplicación de esta deducción, su
  # importe se prorrateará entre ellos por partes iguales»: 246 ÷ 2 = 123.
  definition result.multiple_birth_or_adoption_events equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.multiple_birth_deduction = $123.00
```

## 2. Letra c) — discapacidad del nacido, adoptado, acogido o guardado (246 y 303 euros)

```catala
#[test]
declaration scope Test_W2CV05_Coder_Discapacidad_Unica_246:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction

scope Test_W2CV05_Coder_Discapacidad_Unica_246:
  # Art. 4.Uno.c), primer guion: «246 euros, cuando sea el único hijo o hija, o persona menor de edad
  # acogida o con delegación de guarda con fines de adopción por el contribuyente que padezca dicha
  # discapacidad». Frontera del importe por los dos lados.
  definition result.disabled_children_count equals 1
  definition result.another_person_generating_the_deduction equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_child_birth_deduction = $246.00
  assertion result.disabled_child_birth_deduction > $245.99
  assertion result.disabled_child_birth_deduction < $246.01
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Discapacidad_Unica_Centimo_Inferior:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction

scope Test_W2CV05_Coder_Discapacidad_Unica_Centimo_Inferior:
  # El céntimo inferior de los 246 euros por la minoración del art. 4.Cinco.1 (coeficiente 0,99997):
  # 245,99262 → $245.99.
  definition result.disabled_children_count equals 1
  definition result.another_person_generating_the_deduction equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.99997
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_child_birth_deduction = $245.99
  assertion result.disabled_child_birth_deduction > $245.98
  assertion result.disabled_child_birth_deduction < $246.00
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Discapacidad_Convivencia_303:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction

scope Test_W2CV05_Coder_Discapacidad_Convivencia_303:
  # Art. 4.Uno.c), segundo guion: «303 euros, cuando conviva con otra persona que dé derecho a la
  # aplicación de esta deducción». El hecho lo entrega el llamador, que es quien conoce la
  # convivencia. Frontera del importe por los dos lados.
  definition result.disabled_children_count equals 2
  definition result.another_person_generating_the_deduction equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_child_birth_deduction = $303.00
  assertion result.disabled_child_birth_deduction > $302.99
  assertion result.disabled_child_birth_deduction < $303.01
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Discapacidad_Convivencia_Centimo_Inferior:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction

scope Test_W2CV05_Coder_Discapacidad_Convivencia_Centimo_Inferior:
  # El céntimo inferior de los 303 euros: 303 × 0,99997 = 302,99091 → $302.99.
  definition result.disabled_children_count equals 2
  definition result.another_person_generating_the_deduction equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.99997
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_child_birth_deduction = $302.99
  assertion result.disabled_child_birth_deduction > $302.98
  assertion result.disabled_child_birth_deduction < $303.00
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Discapacidad_Recuento_Cero:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction

scope Test_W2CV05_Coder_Discapacidad_Recuento_Cero:
  # Frontera inferior del hecho de la letra c): sin ninguna persona nacida, adoptada, acogida o
  # guardada que padezca el grado de discapacidad exigido —el recuento que entrega el llamador— no
  # hay deducción, aunque el llamador afirme la convivencia.
  definition result.disabled_children_count equals 0
  definition result.another_person_generating_the_deduction equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_child_birth_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Discapacidad_Limite_De_Renta_No_Cumplido:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction

scope Test_W2CV05_Coder_Discapacidad_Limite_De_Renta_No_Cumplido:
  # Art. 4.Uno.c), que remite al párrafo primero del apartado cuatro: superados los límites de renta
  # no hay deducción por la discapacidad del nacido.
  definition result.disabled_children_count equals 2
  definition result.another_person_generating_the_deduction equals true
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_child_birth_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Discapacidad_Dos_Declarantes:
  output result scope Valencia_family_structure_deductions.ValenciaDisabledChildBirthDeduction

scope Test_W2CV05_Coder_Discapacidad_Dos_Declarantes:
  # «Cuando más de un contribuyente declarante tenga derecho a la aplicación de esta deducción su
  # importe se prorrateará entre ellos por partes iguales»: 303 ÷ 2 = 151,50.
  definition result.disabled_children_count equals 2
  definition result.another_person_generating_the_deduction equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.disabled_child_birth_deduction = $151.50
```

## 3. Letra d) — familia numerosa o monoparental (330 y 660 euros)

```catala
#[test]
declaration scope Test_W2CV05_Coder_Familia_Categoria_General_330:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction

scope Test_W2CV05_Coder_Familia_Categoria_General_330:
  # Art. 4.Uno.d), primer guion: «330 euros, cuando se trate de familia numerosa o monoparental de
  # categoría general», con el límite del párrafo primero del apartado cuatro y el coeficiente del
  # Cinco.1 de la banda inferior a 27.000 euros, que vale 1. Frontera del importe por los dos lados.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals false
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.special_category_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $330.00
  assertion result.large_or_single_parent_family_deduction > $329.99
  assertion result.large_or_single_parent_family_deduction < $330.01
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Familia_Categoria_General_Centimo_Inferior:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction

scope Test_W2CV05_Coder_Familia_Categoria_General_Centimo_Inferior:
  # El céntimo inferior de los 330 euros: 330 × 0,99997 = 329,9901 → $329.99.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals false
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 0.99997
  definition result.special_category_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $329.99
  assertion result.large_or_single_parent_family_deduction > $329.98
  assertion result.large_or_single_parent_family_deduction < $330.00
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Familia_Categoria_Especial_660:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction

scope Test_W2CV05_Coder_Familia_Categoria_Especial_660:
  # Art. 4.Uno.d), segundo guion: «660 euros, cuando se trate de familia numerosa o monoparental de
  # categoría especial», con el límite del párrafo segundo del apartado cuatro y el coeficiente del
  # Cinco.2 de la banda inferior a 31.000 euros, que vale 1. Frontera del importe por los dos lados.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals true
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.special_category_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $660.00
  assertion result.large_or_single_parent_family_deduction > $659.99
  assertion result.large_or_single_parent_family_deduction < $660.01
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Familia_Categoria_Especial_Centimo_Inferior:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction

scope Test_W2CV05_Coder_Familia_Categoria_Especial_Centimo_Inferior:
  # Art. 4.Cinco.2: con la base liquidable en 31.000,04 euros el coeficiente es
  # 100 × (1 – 0,04 / 4.000) / 100 = 0,99999, y los 660 euros quedan en 659,99340 → $659.99.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals true
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.special_category_deduction_coefficient equals 0.99999
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $659.99
  assertion result.large_or_single_parent_family_deduction > $659.98
  assertion result.large_or_single_parent_family_deduction < $660.00
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Familia_Sin_Titulo:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction

scope Test_W2CV05_Coder_Familia_Sin_Titulo:
  # «Por ostentar, a la fecha del devengo del impuesto, la condición de familia numerosa o
  # monoparental»: sin el título no hay deducción, ni siquiera con las dos categorías y los dos
  # límites de renta afirmados.
  definition result.large_or_single_parent_family_title equals false
  definition result.special_category equals true
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.special_category_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Familia_General_Limite_No_Cumplido:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction

scope Test_W2CV05_Coder_Familia_General_Limite_No_Cumplido:
  # Art. 4.Cuatro, párrafo primero: superados los 30.000 euros en tributación individual —47.000 en
  # conjunta— no hay deducción para la categoría general.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals false
  definition result.general_income_limit_met equals false
  definition result.special_category_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.special_category_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Familia_Especial_Limite_No_Cumplido:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction

scope Test_W2CV05_Coder_Familia_Especial_Limite_No_Cumplido:
  # Art. 4.Cuatro, párrafo segundo: la categoría especial lleva su propio techo de renta, 35.000
  # euros individuales y 58.000 conjuntos. Superados los dos —el general y el especial— no hay
  # deducción.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals true
  definition result.general_income_limit_met equals false
  definition result.special_category_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.special_category_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Familia_Especial_Solo_Su_Limite:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction

scope Test_W2CV05_Coder_Familia_Especial_Solo_Su_Limite:
  # La categoría especial se rige por el párrafo segundo del apartado cuatro y no por el primero:
  # con una base liquidable por encima de 30.000 euros y por debajo de 35.000, el límite general no
  # se cumple y el especial sí, y la deducción es la de 660 euros con el coeficiente del Cinco.2.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals true
  definition result.general_income_limit_met equals false
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.special_category_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $660.00
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Familia_Especial_Dos_Declarantes:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction

scope Test_W2CV05_Coder_Familia_Especial_Dos_Declarantes:
  # «Cuando más de un contribuyente declarante del impuesto tenga derecho a la aplicación de esta
  # deducción, su importe se prorrateará entre ellos por partes iguales»: 660 × 0,5 ÷ 2 = 165.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals true
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.special_category_deduction_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_or_single_parent_family_deduction = $165.00
```

## 4. Redondeo único de la cadena (ADR 003 §3.d.1)

```catala
#[test]
declaration scope Test_W2CV05_Coder_Parto_Multiple_Redondeo_Unico:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction

scope Test_W2CV05_Coder_Parto_Multiple_Redondeo_Unico:
  # 246 × 0,99995 ÷ 2 = 122,99385 → $122.99 con un solo redondeo al final de la cadena. Redondear
  # en dos pasos daría 245,9877 → 245,99 ÷ 2 = 122,995 → $123.00, que es el valor que el test
  # descarta.
  definition result.multiple_birth_or_adoption_events equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.99995
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.multiple_birth_deduction = $122.99
  assertion result.multiple_birth_deduction < $123.00
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Familia_Especial_Redondeo_Unico:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction

scope Test_W2CV05_Coder_Familia_Especial_Redondeo_Unico:
  # La misma comprobación en la categoría especial: 660 × 0,99995 ÷ 2 = 329,9835 → $329.98, frente
  # a los $329.99 de la cadena con dos redondeos (659,967 → 659,97 ÷ 2 = 329,985).
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals true
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.special_category_deduction_coefficient equals 0.99995
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_or_single_parent_family_deduction = $329.98
  assertion result.large_or_single_parent_family_deduction < $329.99
```

## 5. Clases de entrada del ticket

```catala
#[test]
declaration scope Test_W2CV05_Coder_Coeficiente_Negativo_En_Parto_Multiple:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction

scope Test_W2CV05_Coder_Coeficiente_Negativo_En_Parto_Multiple:
  # Clase `negative_money`: el coeficiente del art. 4.Cinco está en [0, 1] y uno negativo es un dato
  # fuera de dominio; una deducción en cuota es una minoración y su importe nunca es negativo
  # (ADR 003 §4.1). `-$0.01` es el importe negativo más próximo a cero que admite `money` con dos
  # decimales, de modo que «> -$0.01» es exactamente «no es negativo».
  definition result.multiple_birth_or_adoption_events equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0
  assertion result.multiple_birth_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Coeficiente_Especial_Negativo:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction

scope Test_W2CV05_Coder_Coeficiente_Especial_Negativo:
  # Clase `negative_money` en la categoría especial: el coeficiente del Cinco.2 también está en
  # [0, 1] y un dato negativo deja la deducción en $0, nunca en un importe negativo (ADR 003 §4.1).
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals true
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.special_category_deduction_coefficient equals -0.25
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_or_single_parent_family_deduction = $0
  assertion result.large_or_single_parent_family_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Declarantes_Cero_En_Parto_Multiple:
  output result scope Valencia_family_structure_deductions.ValenciaMultipleBirthDeduction

scope Test_W2CV05_Coder_Declarantes_Cero_En_Parto_Multiple:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction` vale 0, fuera de la precondición «>= 1» del
  # reparto. El divisor se acota a 1 antes de dividir (ADR 003 §4.4) y el importe entero recae sobre
  # el contribuyente en lugar de llevar el cero al denominador.
  definition result.multiple_birth_or_adoption_events equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.multiple_birth_deduction = $246.00
```

```catala
#[test]
declaration scope Test_W2CV05_Coder_Declarantes_Cero_En_Familia:
  output result scope Valencia_family_structure_deductions.ValenciaLargeOrSingleParentFamilyDeduction

scope Test_W2CV05_Coder_Declarantes_Cero_En_Familia:
  # La misma clase en la letra d): con cero declarantes el reparto se acota a 1 y la deducción de la
  # categoría general es la cuantía legal íntegra.
  definition result.large_or_single_parent_family_title equals true
  definition result.special_category equals false
  definition result.general_income_limit_met equals true
  definition result.special_category_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.special_category_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.large_or_single_parent_family_deduction = $330.00
```
