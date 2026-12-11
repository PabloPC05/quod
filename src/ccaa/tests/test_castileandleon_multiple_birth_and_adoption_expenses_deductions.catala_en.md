> Using CastileAndLeon_multiple_birth_and_adoption_expenses_deductions

# Tests (Coder) — W2-CL-05 Deducciones por partos o adopciones múltiples y por gastos de adopción (arts. 4.4 y 4.5)

Los umbrales del ticket se prueban en sus tres puntos. Los tres que son recuentos de hijos —«dos
hijos» del art. 4.4.a) y «tres o más hijos» del art. 4.4.b)— son rangos de números enteros (ADR 003
§1.2.4), así que se prueban en `u-1`, `u` y `u+1`: uno, dos y tres hijos del parto, y dos, tres y
cuatro hijos. Los porcentajes del 50 % y del 100 % no son datos del llamador —el módulo los deduce
del número de hijos—, de modo que su frontera se prueba por el recuento que los dispara: dos hijos
dan el 50 % y tres dan el 100 %, y con un solo hijo no hay porcentaje que aplicar. Los «doce meses»
del art. 4.4 y los «dos años» del art. 4.4.c) se prueban por los dos extremos de su cómputo: la
ventana de doce meses, con una lista de dos nacimientos independientes —el módulo no recibe fechas
y la ventana es un hecho del llamador, así que su prueba es que el resultado es el mismo que el de un
parto de dos hijos con las mismas cuantías—, y los dos años, con una diferencia de 0, 1, 2 y 3
ejercicios entre el año del parto y el de la declaración.

El `$0` se prueba en `$0` y en `$0.01`, y aparece además en todos los supuestos que el texto deja sin
deducción: menos de dos hijos del parto o de la adopción múltiple, y adopción cuya inscripción en el
Registro Civil no cae en el período impositivo. Las dos cuantías fijas del art. 4.5 —784 euros y
3.625 euros— no son umbrales de comparación: se contrastan al céntimo, y con un prorrateo que deja
fracción de céntimo (784 entre 3 y 3.625 entre 3) para ver el redondeo único.

Las dos clases de entrada del ticket se cubren así: `zero_divisor` con `taxpayers_sharing_deduction`
a 0 en los dos `scope` del módulo, que son los que dividen y blindan el divisor con `Integer.max`
(ADR 003 §4.4); `empty_and_singleton_list` con la lista de cuantías vacía —ningún hijo del parto— y
con la lista de un solo elemento, que es el caso de un solo hijo y no da derecho al art. 4.4.

Los dos `scope` reciben `taxpayers_sharing_deduction` (art. 10.3.a), que en el módulo del art. 4.4
recongeló el ADR 007 §18), y todos los casos que no son de reparto lo fijan en 1 para que el divisor
no altere el importe. El prorrateo se prueba en los cuatro casos de control del ADR 007 §18 —1.242,50
con un contribuyente con derecho, 621,25 con dos, 450,50 con la letra c) de 901 euros entre dos y
300,33 entre tres, que deja fracción de céntimo— y en los casos del art. 4.5, que reparten 784 y
3.625 euros.

Los importes esperados están calculados a mano desde el texto de los apartados 4 y 5 del art. 4 y del
art. 10.3.a), sin ejecutar el módulo. El caso de control del ADR 006 §9 —gemelos en régimen general,
1.010,00 + 1.475,00 = 2.485,00— da 1.242,50 euros por el 50 % del art. 4.4.a).

## Artículo 4.4 — partos o adopciones múltiples

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_4_Cero_Hijos:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction

scope Test_W2CL05_Coder_Art4_4_Cero_Hijos:
  # Lista vacía de cuantías: no hay parto ni adopción múltiple que deducir. Es la lista vacía de la
  # clase `empty_and_singleton_list` y el `$0` de la frontera inferior.
  definition result.birth_or_adoption_deduction_amounts equals []
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_4_Un_Hijo:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction

scope Test_W2CL05_Coder_Art4_4_Un_Hijo:
  # `u - 1` del umbral «dos hijos» y lista de un solo elemento: con un hijo no hay parto ni adopción
  # múltiple, así que el art. 4.4 no da derecho a nada aunque el art. 4.1 sí deduzca por ese hijo
  # (esa cuantía se suma fuera de este `scope`).
  definition result.birth_or_adoption_deduction_amounts equals [$1,010.00]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_4_Dos_Hijos_General:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction

scope Test_W2CL05_Coder_Art4_4_Dos_Hijos_General:
  # `u` del umbral «dos hijos» y caso de control del ADR 006 §9: gemelos en régimen general, art.
  # 4.1 = 1.010,00 (primer hijo) + 1.475,00 (segundo) = 2.485,00; art. 4.4.a) = 50 % × 2.485,00 =
  # 1.242,50. El año del parto es el de la declaración, así que la letra c) no se devenga.
  definition result.birth_or_adoption_deduction_amounts equals [$1,010.00; $1,475.00]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $1,242.50
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_4_Tres_Hijos_General:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction

scope Test_W2CL05_Coder_Art4_4_Tres_Hijos_General:
  # `u` del umbral «tres hijos» y `u + 1` del de «dos hijos»: art. 4.1 = 1.010,00 + 1.475,00 +
  # 2.351,00 = 4.836,00; art. 4.4.b) = 100 % × 4.836,00 = 4.836,00.
  definition result.birth_or_adoption_deduction_amounts equals [$1,010.00; $1,475.00; $2,351.00]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $4,836.00
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_4_Tres_Hijos_Rural:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction

scope Test_W2CL05_Coder_Art4_4_Tres_Hijos_Rural:
  # Caso de control del ADR 006 §9 con las cuantías del art. 4.2: 1.420,00 + 2.070,00 + 3.300,00 =
  # 6.790,00; art. 4.4.b) = 100 % × 6.790,00 = 6.790,00.
  definition result.birth_or_adoption_deduction_amounts equals [$1,420.00; $2,070.00; $3,300.00]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $6,790.00
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_4_Cuatro_Hijos:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction

scope Test_W2CL05_Coder_Art4_4_Cuatro_Hijos:
  # `u + 1` del umbral «tres hijos»: el 100 % se mantiene con cuatro hijos, y la cuantía del tercero
  # y sucesivos es 2.351,00 por cada uno. 1.010,00 + 1.475,00 + 2.351,00 + 2.351,00 = 7.187,00.
  definition result.birth_or_adoption_deduction_amounts equals [
    $1,010.00; $1,475.00; $2,351.00; $2,351.00
  ]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $7,187.00
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_4_Dos_Nacimientos_Independientes:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction

scope Test_W2CL05_Coder_Art4_4_Dos_Nacimientos_Independientes:
  # Umbral «doce meses»: dos nacimientos independientes dentro de la ventana de doce meses entran en
  # la lista igual que los dos hijos de un parto múltiple (art. 4.4, «simultáneos o independientes
  # producidos en un periodo de doce meses»). La ventana la contrasta el llamador y no cambia la
  # aritmética: 1.420,00 + 2.070,00 = 3.490,00 y el 50 % del art. 4.4.a) da 1.745,00.
  definition result.birth_or_adoption_deduction_amounts equals [$1,420.00; $2,070.00]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $1,745.00
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_4_Ano_Del_Parto:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction

scope Test_W2CL05_Coder_Art4_4_Ano_Del_Parto:
  # Umbral «dos años» por su extremo inferior: en el propio año del parto la diferencia de ejercicios
  # es 0 y la letra c) no se devenga («durante los dos años siguientes al nacimiento o adopción»).
  # Solo queda el 50 % del art. 4.4.a) sobre 1.010,00 + 1.475,00 = 2.485,00, es decir 1.242,50.
  definition result.birth_or_adoption_deduction_amounts equals [$1,010.00; $1,475.00]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $1,242.50
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_4_Primer_Ano_Siguiente:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction

scope Test_W2CL05_Coder_Art4_4_Primer_Ano_Siguiente:
  # `u` del umbral «dos años», primer ejercicio siguiente: el parto múltiple fue en 2025, no hay
  # hijos nacidos en 2026 que entren en la lista —la lista se deja vacía porque el art. 4.4.a) solo
  # se practica en el período del parto— y la letra c) devenga los 901 euros.
  definition result.birth_or_adoption_deduction_amounts equals []
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2025
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $901.00
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_4_Segundo_Ano_Siguiente:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction

scope Test_W2CL05_Coder_Art4_4_Segundo_Ano_Siguiente:
  # `u` del umbral por su extremo superior: parto múltiple en 2024, segundo de los dos ejercicios
  # siguientes, 901 euros. Es el último ejercicio en que la letra c) se devenga.
  definition result.birth_or_adoption_deduction_amounts equals []
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2024
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $901.00
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_4_Tercer_Ano_Siguiente:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction

scope Test_W2CL05_Coder_Art4_4_Tercer_Ano_Siguiente:
  # `u + 1` del umbral «dos años»: el parto múltiple fue en 2023, tercer ejercicio siguiente, y la
  # letra c) ya no alcanza («durante los dos años siguientes»). Sin hijos en la lista, la deducción
  # es el `$0` de la frontera inferior.
  definition result.birth_or_adoption_deduction_amounts equals []
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2023
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_4_Dos_Hijos_Segundo_Ano:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction

scope Test_W2CL05_Coder_Art4_4_Dos_Hijos_Segundo_Ano:
  # Art. 4.4.a) y c) a la vez: un parto de dos hijos del año anterior suma el 50 % de sus cuantías
  # —1.010,00 + 1.475,00 = 2.485,00, el 50 % son 1.242,50— y los 901 euros de la letra c). Con un
  # solo contribuyente con derecho el art. 10.3.a) no reparte nada: total 2.143,50.
  definition result.birth_or_adoption_deduction_amounts equals [$1,010.00; $1,475.00]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2025
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $2,143.50
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_4_Redondeo_Unico:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction

scope Test_W2CL05_Coder_Art4_4_Redondeo_Unico:
  # Frontera de `$0.01` y redondeo único: 1.010,00 + 1.475,01 = 2.485,01 y el 50 % es 1.242,505,
  # que se redondea a céntimo una sola vez al convertir la cadena `decimal` a `money` (ADR 003
  # §3.c.1 y §3.d.1): 1.242,51. Redondear el 50 % de cada hijo por separado daría 505,00 + 737,50 =
  # 1.242,50 y se apartaría del céntimo.
  definition result.birth_or_adoption_deduction_amounts equals [$1,010.00; $1,475.01]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $1,242.51
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_4_Cuantias_De_Un_Centimo:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction

scope Test_W2CL05_Coder_Art4_4_Cuantias_De_Un_Centimo:
  # `$0.01` de la frontera inferior: dos cuantías de un céntimo suman 0,01 y el 50 % es 0,005, que
  # se redondea al alza una sola vez: 0,01. Es el caso mínimo con deducción positiva.
  definition result.birth_or_adoption_deduction_amounts equals [$0.01; $0.00]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_4_Importes_Negativos:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction

scope Test_W2CL05_Coder_Art4_4_Importes_Negativos:
  # Importes de entrada negativos, fuera de dominio: una deducción en cuota nunca es negativa, así
  # que el sumando se acota en `$0` (ADR 003 §4.1). -1.010,00 + -1.475,00 = -2.485,00 y el 100 %
  # del art. 4.4.b) daría -2.485,00, que el suelo devuelve como 0,00.
  definition result.birth_or_adoption_deduction_amounts equals [-$1,010.00; -$1,475.00]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_4_Negativo_Con_Letra_C:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction

scope Test_W2CL05_Coder_Art4_4_Negativo_Con_Letra_C:
  # El suelo se aplica a cada sumando por separado: con importes negativos el porcentaje se acota en
  # 0,00 pero los 901 euros de la letra c) —un importe legal, no un producto— se devengan igual
  # porque el parto múltiple fue en el ejercicio anterior.
  definition result.birth_or_adoption_deduction_amounts equals [-$1,010.00]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2025
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $901.00
```

## Casos de control del ADR 007 §18 — prorrateo del art. 10.3.a)

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_4_ADR007_Un_Contribuyente:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction

scope Test_W2CL05_Coder_Art4_4_ADR007_Un_Contribuyente:
  # Primer caso de control del ADR 007 §18: primer y segundo hijo de un parto doble en el período
  # —1.010,00 y 1.475,00, así que la letra c) no se devenga—, con un solo contribuyente con derecho.
  # El 50 % del art. 4.4.a) sobre 2.485,00 son 1.242,50 y el divisor 1 del art. 10.3.a) no cambia el
  # importe.
  definition result.birth_or_adoption_deduction_amounts equals [$1,010.00; $1,475.00]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $1,242.50
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_4_ADR007_Dos_Contribuyentes:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction

scope Test_W2CL05_Coder_Art4_4_ADR007_Dos_Contribuyentes:
  # Segundo caso de control del ADR 007 §18: el mismo parto doble con dos contribuyentes con
  # derecho. Art. 10.3.a): 1.242,50 ÷ 2 = 621,25 por declaración, que es la mitad exacta.
  definition result.birth_or_adoption_deduction_amounts equals [$1,010.00; $1,475.00]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.multiple_birth_deduction = $621.25
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_4_ADR007_Letra_C_Dos_Contribuyentes:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction

scope Test_W2CL05_Coder_Art4_4_ADR007_Letra_C_Dos_Contribuyentes:
  # Tercer caso de control del ADR 007 §18: lista vacía —el parto múltiple fue en el año anterior y
  # el art. 4.4.a) no se practica— y dos contribuyentes con derecho. Los 901 euros de la letra c)
  # también son una deducción del art. 4 y se reparten: 901,00 ÷ 2 = 450,50.
  definition result.birth_or_adoption_deduction_amounts equals []
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2025
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.multiple_birth_deduction = $450.50
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_4_ADR007_Letra_C_Tres_Contribuyentes:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction

scope Test_W2CL05_Coder_Art4_4_ADR007_Letra_C_Tres_Contribuyentes:
  # Cuarto caso de control del ADR 007 §18, con fracción de céntimo: el mismo supuesto con tres
  # contribuyentes con derecho, 901,00 ÷ 3 = 300,3333…, que es 300,33 con el único redondeo de la
  # cadena en `decimal` (ADR 003 §3.c.1 y §3.d.1).
  definition result.birth_or_adoption_deduction_amounts equals []
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2025
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.multiple_birth_deduction = $300.33
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_4_Cero_Contribuyentes:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonMultipleBirthDeduction

scope Test_W2CL05_Coder_Art4_4_Cero_Contribuyentes:
  # Clase `zero_divisor` en el `scope` del art. 4.4: el número de contribuyentes con derecho es una
  # precondición «entero ≥ 1» del contrato y un 0 está fuera de dominio; el divisor se blinda con
  # `Integer.max of (…, 1)` para que no divida por cero (ADR 003 §4.4), de modo que la deducción no
  # se reparte y quedan los 1.242,50 íntegros.
  definition result.birth_or_adoption_deduction_amounts equals [$1,010.00; $1,475.00]
  definition result.tax_year equals 2026
  definition result.last_multiple_birth_or_adoption_year equals 2026
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.multiple_birth_deduction = $1,242.50
```

## Artículo 4.5 — gastos de adopción

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_5_General:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction

scope Test_W2CL05_Coder_Art4_5_General:
  # Art. 4.5.a): 784 euros con carácter general, con un solo contribuyente con derecho (art.
  # 10.3.a). La inscripción en el Registro Civil cae en el período impositivo.
  definition result.adoption_registered_in_tax_period equals true
  definition result.international_adoption equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.adoption_expenses_deduction = $784.00
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_5_Internacional:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction

scope Test_W2CL05_Coder_Art4_5_Internacional:
  # Art. 4.5.b): «La deducción de la letra anterior será de 3.625 euros en el supuesto de adopción
  # internacional». Sustituye a los 784 euros de la letra a) y no se suma a ellos.
  definition result.adoption_registered_in_tax_period equals true
  definition result.international_adoption equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.adoption_expenses_deduction = $3,625.00
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_5_Sin_Inscripcion:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction

scope Test_W2CL05_Coder_Art4_5_Sin_Inscripcion:
  # Art. 4.5: la deducción se practica «en el período impositivo en que se produzca la inscripción en
  # el Registro Civil», así que fuera de ese período no hay deducción. Es el `$0` de la frontera
  # inferior.
  definition result.adoption_registered_in_tax_period equals false
  definition result.international_adoption equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.adoption_expenses_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_5_Sin_Inscripcion_Internacional:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction

scope Test_W2CL05_Coder_Art4_5_Sin_Inscripcion_Internacional:
  # La letra b) del art. 4.5 modifica la a) y no crea un supuesto autónomo: sin inscripción en el
  # período tampoco hay deducción por adopción internacional.
  definition result.adoption_registered_in_tax_period equals false
  definition result.international_adoption equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.adoption_expenses_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_5_Dos_Contribuyentes:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction

scope Test_W2CL05_Coder_Art4_5_Dos_Contribuyentes:
  # Art. 10.3.a): 784,00 entre dos contribuyentes con derecho son 392,00 exactos, sin fracción de
  # céntimo.
  definition result.adoption_registered_in_tax_period equals true
  definition result.international_adoption equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.adoption_expenses_deduction = $392.00
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_5_Tres_Contribuyentes:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction

scope Test_W2CL05_Coder_Art4_5_Tres_Contribuyentes:
  # Art. 10.3.a) con fracción de céntimo y un solo redondeo: 784,00 ÷ 3 = 261,3333…, que es 261,33
  # al céntimo (ADR 003 §3.c.1). Redondear cada parte por separado daría 261,33 × 3 = 783,99.
  definition result.adoption_registered_in_tax_period equals true
  definition result.international_adoption equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.adoption_expenses_deduction = $261.33
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_5_Internacional_Tres_Contribuyentes:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction

scope Test_W2CL05_Coder_Art4_5_Internacional_Tres_Contribuyentes:
  # Art. 4.5.b) y art. 10.3.a): 3.625,00 ÷ 3 = 1.208,3333…, que es 1.208,33 con el redondeo único
  # final.
  definition result.adoption_registered_in_tax_period equals true
  definition result.international_adoption equals true
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.adoption_expenses_deduction = $1,208.33
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_5_Internacional_Siete_Contribuyentes:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction

scope Test_W2CL05_Coder_Art4_5_Internacional_Siete_Contribuyentes:
  # Art. 10.3.a) con siete contribuyentes: 3.625,00 ÷ 7 = 517,857142…, que es 517,86 al céntimo.
  definition result.adoption_registered_in_tax_period equals true
  definition result.international_adoption equals true
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.adoption_expenses_deduction = $517.86
```

```catala
#[test]
declaration scope Test_W2CL05_Coder_Art4_5_Cero_Contribuyentes:
  output result scope CastileAndLeon_multiple_birth_and_adoption_expenses_deductions.CastileAndLeonAdoptionExpensesDeduction

scope Test_W2CL05_Coder_Art4_5_Cero_Contribuyentes:
  # Clase `zero_divisor`: el número de contribuyentes con derecho es una precondición «entero ≥ 1»
  # del contrato y un 0 está fuera de dominio; el divisor se blinda con `Integer.max of (…, 1)` para
  # que no divida por cero (ADR 003 §4.4), de modo que la deducción no se reparte y quedan los 784
  # euros íntegros.
  definition result.adoption_registered_in_tax_period equals true
  definition result.international_adoption equals false
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.adoption_expenses_deduction = $784.00
```
