> Using Valencia_birth_and_foster_deductions

# Tests de frontera — W2-CV-04. Deducciones por nacimiento, adopción, acogimiento familiar y delegación de guarda (art. 4.Uno.a de la Ley 13/1997)

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo.

El ticket no declara umbrales de frontera en dinero: la letra a) no compara ninguna magnitud con un
importe, sino que concede cuantías fijas de 600, 750 y 900 euros según el ordinal del hijo o del
menor. Los umbrales del ticket son de otra naturaleza —183 días, 1 año y 2 años— y se prueban como
sigue: la ventana de tres ejercicios del número 1 en los períodos 0, 1 y 2, que devengan, y en el 3,
que ya no devenga; y el requisito de «más de ciento ochenta y tres días» del número 2 en 182, 183 y
184 días, con la comparación resuelta por el llamador en `kept_more_than_183_days` (ADR 003 §1.1:
«más de» es `>`, de modo que 183 días exactos no cumplen el requisito y 184 sí).

Los tres importes legales se prueban al céntimo como techos que son, en los tres puntos de frontera:
el céntimo inferior (`$599.99`, `$749.99` y `$899.99`), que se alcanza con el coeficiente del
art. 4.Cinco —el de la base liquidable de 27.000,03 euros, que vale 0,99999—; el importe exacto
(`$600.00`, `$750.00` y `$900.00`), con el coeficiente de la banda inferior a 27.000 euros, que vale
1; y el céntimo superior (`$600.01`, `$750.01` y `$900.01`), que el precepto no permite alcanzar
porque el coeficiente del art. 4.Cinco no pasa de 1 y el reparto entre declarantes solo divide, así
que se fija desde arriba con una cota estricta. Con las tres cotas, un módulo que devolviera el
céntimo de menos o el céntimo de más falla el test.

El `$0` aparece en los supuestos que el texto deja sin deducción: requisito de renta del art.
4.Cuatro no cumplido, tercer ejercicio posterior al del nacimiento o adopción, período negativo,
ordinal fuera de dominio, lista de menores vacía, menor adoptado en el período y día de duración
nulo. El redondeo único (ADR 003 §3.d.1) se fija con tres menores acogidos y el coeficiente del
céntimo inferior: la cadena exacta da 2.249,9775 → `$2,249.98`, mientras que redondear cada menor
por separado daría `$2,249.97`.

Las clases de entrada del ticket se cubren al final: `empty_and_singleton_list` con la lista vacía y
con listas de un solo menor; `zero_divisor` con `taxpayers_sharing_deduction` y `period_days` a cero,
que son las dos precondiciones del contrato; y `negative_money` con un coeficiente negativo y con
días de acogimiento negativos, ambos fuera de dominio, más la cota `> -$0.01` sobre las dos salidas
—el céntimo negativo más próximo a cero que admite `money` con dos decimales, de modo que «>
-$0.01» es exactamente «no es negativo»—.

## 1. Número 1 — importe por ordinal del hijo o hija

```catala
#[test]
declaration scope Test_W2CV04_Coder_Primer_Hijo_600:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction

scope Test_W2CV04_Coder_Primer_Hijo_600:
  # Art. 4.Uno.a).1.a: «600 euros si se trata del primero», en el período del nacimiento o adopción
  # y con el coeficiente del art. 4.Cinco de la banda inferior a 27.000 euros, que vale 1. Frontera
  # del importe por los dos lados: ni el céntimo de menos ni el céntimo de más.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $600.00
  assertion result.birth_or_adoption_deduction > $599.99
  assertion result.birth_or_adoption_deduction < $600.01
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Segundo_Hijo_750:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction

scope Test_W2CV04_Coder_Segundo_Hijo_750:
  # Art. 4.Uno.a).1.b: «750 euros si se trata del segundo», con su frontera en el céntimo inferior y
  # en el superior.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $750.00
  assertion result.birth_or_adoption_deduction > $749.99
  assertion result.birth_or_adoption_deduction < $750.01
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Tercer_Hijo_900:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction

scope Test_W2CV04_Coder_Tercer_Hijo_900:
  # Art. 4.Uno.a).1.c: «900 euros si se trata del tercero y sucesivos», en el ordinal tercero.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 3
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $900.00
  assertion result.birth_or_adoption_deduction > $899.99
  assertion result.birth_or_adoption_deduction < $900.01
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Cuarto_Hijo_Tramo_900:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction

scope Test_W2CV04_Coder_Cuarto_Hijo_Tramo_900:
  # «900 euros si se trata del tercero y sucesivos»: el ordinal cuarto sigue en el tramo de 900.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 4
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Posicion_Cero_Fuera_De_Dominio:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction

scope Test_W2CV04_Coder_Posicion_Cero_Fuera_De_Dominio:
  # El ordinal es un dato del llamador y la precondición es que sea 1 o más: con 0 no hay hijo o
  # hija en ninguna posición de la escala y no se devenga importe (ADR 003 §4.4).
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0
```

## 2. Número 1 — céntimo inferior de cada importe con el coeficiente del art. 4.Cinco

```catala
#[test]
declaration scope Test_W2CV04_Coder_Centimo_Inferior_600:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction

scope Test_W2CV04_Coder_Centimo_Inferior_600:
  # ADR 005 §12: en las cuantías fijas el coeficiente del art. 4.Cinco minora el importe. El
  # coeficiente 0,99999 es el de la base liquidable de 27.000,03 euros —100 × (1 − 0,03 ÷ 3.000)— y
  # deja la deducción en 600 × 0,99999 = 599,994, que redondea al céntimo inferior del importe legal.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.99999
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $599.99
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Centimo_Inferior_750:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction

scope Test_W2CV04_Coder_Centimo_Inferior_750:
  # 750 × 0,99999 = 749,9925, que redondea a 749,99: el céntimo inferior del tramo del segundo hijo.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.99999
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $749.99
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Centimo_Inferior_900:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction

scope Test_W2CV04_Coder_Centimo_Inferior_900:
  # 900 × 0,99999 = 899,991, que redondea a 899,99: el céntimo inferior del tramo de 900.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 3
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.99999
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $899.99
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Coeficiente_Mitad_Minora_El_Importe:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction

scope Test_W2CV04_Coder_Coeficiente_Mitad_Minora_El_Importe:
  # ADR 005 §12: el coeficiente multiplica el importe de la deducción —600 × 0,5 = 300— y no un
  # límite en euros, porque la letra a) es una cuantía fija sin tope propio.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $300.00
```

## 3. Número 1 — ventana de tres ejercicios (umbrales de 1 año y 2 años)

```catala
#[test]
declaration scope Test_W2CV04_Coder_Ejercicio_Siguiente_Uno:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction

scope Test_W2CV04_Coder_Ejercicio_Siguiente_Uno:
  # «Esta deducción podrá ser aplicada también en los dos ejercicios posteriores al del nacimiento o
  # adopción»: el primero de ellos es el período 1.
  definition result.periods_since_birth_or_adoption equals 1
  definition result.child_position_among_qualifying_children equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Ejercicio_Siguiente_Dos:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction

scope Test_W2CV04_Coder_Ejercicio_Siguiente_Dos:
  # El segundo ejercicio posterior —el último que devenga— es el período 2.
  definition result.periods_since_birth_or_adoption equals 2
  definition result.child_position_among_qualifying_children equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Tercer_Ejercicio_Fuera_De_La_Ventana:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction

scope Test_W2CV04_Coder_Tercer_Ejercicio_Fuera_De_La_Ventana:
  # El tercer ejercicio posterior ya queda fuera de los «dos ejercicios posteriores» y no devenga.
  definition result.periods_since_birth_or_adoption equals 3
  definition result.child_position_among_qualifying_children equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Periodo_Negativo_Fuera_De_Dominio:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction

scope Test_W2CV04_Coder_Periodo_Negativo_Fuera_De_Dominio:
  # Un período anterior al del nacimiento o adopción está fuera de la precondición del dato y no
  # devenga: la ventana es 0, 1 y 2 (ADR 003 §4.4).
  definition result.periods_since_birth_or_adoption equals -1
  definition result.child_position_among_qualifying_children equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0
```

## 4. Número 1 — requisito de renta y reparto entre declarantes

```catala
#[test]
declaration scope Test_W2CV04_Coder_Limite_De_Renta_No_Cumplido:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction

scope Test_W2CV04_Coder_Limite_De_Renta_No_Cumplido:
  # Art. 4.Cuatro, párrafo primero, al que remite el número 1: superados los 30.000 euros en
  # tributación individual —o los 47.000 en conjunta— no hay deducción.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 1
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Dos_Declarantes_Por_Partes_Iguales:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction

scope Test_W2CV04_Coder_Dos_Declarantes_Por_Partes_Iguales:
  # Último párrafo de la letra: el importe respectivo se prorratea entre los declarantes con
  # derecho por partes iguales. 600 ÷ 2 = 300.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Tres_Declarantes_Segundo_Hijo:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction

scope Test_W2CV04_Coder_Tres_Declarantes_Segundo_Hijo:
  # El reparto se hace sobre el importe del ordinal que corresponde —750 en el segundo— y no sobre
  # el tramo máximo: 750 ÷ 3 = 250.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.birth_or_adoption_deduction = $250.00
```

## 5. Número 2 — acogimiento: importes, prorrateo por días y regla de los 183 días

```catala
#[test]
declaration scope Test_W2CV04_Coder_Acogimiento_Un_Menor_Periodo_Completo:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction

scope Test_W2CV04_Coder_Acogimiento_Un_Menor_Periodo_Completo:
  # Art. 4.Uno.a).2.a: «600 euros si se trata del primer niño, niña o adolescente en régimen de
  # acogimiento familiar o delegación de guarda con fines de adopción». La situación cubre los 365
  # días del período, de modo que el prorrateo devuelve la cantidad legal exacta.
  definition result.fostered_minors equals
    [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 365
       -- kept_more_than_183_days: true
       -- adopted_within_period: false
       -- position_among_fostered_minors: 1
     }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $600.00
  assertion result.foster_care_deduction > $599.99
  assertion result.foster_care_deduction < $600.01
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Acogimiento_Primer_Menor_Sin_Requisito_De_183_Dias:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction

scope Test_W2CV04_Coder_Acogimiento_Primer_Menor_Sin_Requisito_De_183_Dias:
  # El requisito de «más de ciento ochenta y tres días» condiciona solo los importes de las letras
  # b) y c), es decir de la segunda posición en adelante: el primer menor devenga su 600 euros
  # aunque su situación dure 200 días, y la cantidad se prorratea por esos días
  # (600 × 200 ÷ 365 = 328,7671…).
  definition result.fostered_minors equals
    [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 200
       -- kept_more_than_183_days: true
       -- adopted_within_period: false
       -- position_among_fostered_minors: 1
     }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $328.77
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Acogimiento_Dos_Menores_600_Mas_750:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction

scope Test_W2CV04_Coder_Acogimiento_Dos_Menores_600_Mas_750:
  # Art. 4.Uno.a).2.a y .b: 600 euros el primer menor y 750 el segundo, con las dos situaciones
  # cubriendo el período completo. El total es 1.350 euros y su frontera queda en el céntimo
  # inferior y en el superior de esa suma.
  definition result.fostered_minors equals
    [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 365
       -- kept_more_than_183_days: true
       -- adopted_within_period: false
       -- position_among_fostered_minors: 1
     };
     Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 365
       -- kept_more_than_183_days: true
       -- adopted_within_period: false
       -- position_among_fostered_minors: 2
     }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Acogimiento_Tres_Menores_Redondeo_Unico:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction

scope Test_W2CV04_Coder_Acogimiento_Tres_Menores_Redondeo_Unico:
  # Art. 4.Uno.a).2.c (900 euros del tercero en adelante) y ADR 003 §3.d.1: 2.250 × 0,99999 =
  # 2.249,9775, que con un solo redondeo final da 2.249,98. Redondear cada menor antes de sumar
  # —599,99 + 749,99 + 899,99— daría 2.249,97, un céntimo menos.
  definition result.fostered_minors equals
    [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 365
       -- kept_more_than_183_days: true
       -- adopted_within_period: false
       -- position_among_fostered_minors: 1
     };
     Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 365
       -- kept_more_than_183_days: true
       -- adopted_within_period: false
       -- position_among_fostered_minors: 2
     };
     Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 365
       -- kept_more_than_183_days: true
       -- adopted_within_period: false
       -- position_among_fostered_minors: 3
     }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.99999
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $2,249.98
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Acogimiento_Prorrateo_Cien_Dias:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction

scope Test_W2CV04_Coder_Acogimiento_Prorrateo_Cien_Dias:
  # «se prorrateará dicha cantidad en función del número de días de duración dentro del período
  # impositivo»: 600 × 100 ÷ 365 = 164,3835…, que redondea a 164,38.
  definition result.fostered_minors equals
    [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 100
       -- kept_more_than_183_days: false
       -- adopted_within_period: false
       -- position_among_fostered_minors: 1
     }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $164.38
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Acogimiento_Frontera_182_Dias_Bloquea_El_Segundo:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction

scope Test_W2CV04_Coder_Acogimiento_Frontera_182_Dias_Bloquea_El_Segundo:
  # El umbral completo por abajo: 182 días tampoco son «más de ciento ochenta y tres», de modo que
  # el segundo menor no devenga y solo queda el 600 del primero prorrateado a 182 días
  # (600 × 182 ÷ 365 = 299,178…).
  definition result.fostered_minors equals
    [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 182
       -- kept_more_than_183_days: false
       -- adopted_within_period: false
       -- position_among_fostered_minors: 1
     };
     Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 182
       -- kept_more_than_183_days: false
       -- adopted_within_period: false
       -- position_among_fostered_minors: 2
     }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $299.18
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Acogimiento_Frontera_183_Dias_Bloquea_El_Segundo:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction

scope Test_W2CV04_Coder_Acogimiento_Frontera_183_Dias_Bloquea_El_Segundo:
  # Frontera inferior del umbral de los 183 días: la situación dura 183 días exactos, que no son
  # «más de ciento ochenta y tres» (ADR 003 §1.1), así que el segundo menor no devenga los 750
  # euros de la letra b). El primero sí devenga su 600 prorrateado a 183 días (300,8219…), porque
  # el requisito no le alcanza.
  definition result.fostered_minors equals
    [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 183
       -- kept_more_than_183_days: false
       -- adopted_within_period: false
       -- position_among_fostered_minors: 1
     };
     Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 183
       -- kept_more_than_183_days: false
       -- adopted_within_period: false
       -- position_among_fostered_minors: 2
     }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300.82
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Acogimiento_Frontera_184_Dias_Anula_El_Segundo:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction

scope Test_W2CV04_Coder_Acogimiento_Frontera_184_Dias_Anula_El_Segundo:
  # Frontera superior del mismo umbral: 184 días ya son «más de ciento ochenta y tres» y el segundo
  # menor devenga los 750 euros. El total prorrateado es 1.350 × 184 ÷ 365 = 680,5479…, que
  # redondea a 680,55.
  definition result.fostered_minors equals
    [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 184
       -- kept_more_than_183_days: true
       -- adopted_within_period: false
       -- position_among_fostered_minors: 1
     };
     Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 184
       -- kept_more_than_183_days: true
       -- adopted_within_period: false
       -- position_among_fostered_minors: 2
     }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $680.55
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Acogimiento_Primer_Menor_Corto_Bloquea_Al_Segundo:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction

scope Test_W2CV04_Coder_Acogimiento_Primer_Menor_Corto_Bloquea_Al_Segundo:
  # «será necesario que la primera y sucesivas personas computadas hayan permanecido acogidas o
  # guardadas … durante más de ciento ochenta y tres días»: el segundo menor permaneció 200 días,
  # pero el primero solo 100, así que la condición acumulada no se cumple y el segundo no devenga
  # los 750 euros de la letra b). Queda el 600 del primero prorrateado a 100 días (164,3835…).
  definition result.fostered_minors equals
    [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 100
       -- kept_more_than_183_days: false
       -- adopted_within_period: false
       -- position_among_fostered_minors: 1
     };
     Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 200
       -- kept_more_than_183_days: true
       -- adopted_within_period: false
       -- position_among_fostered_minors: 2
     }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $164.38
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Acogimiento_Menor_Adoptado_No_Se_Computa:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction

scope Test_W2CV04_Coder_Acogimiento_Menor_Adoptado_No_Se_Computa:
  # «En ningún caso, se computarán aquellas que hayan sido adoptadas durante dicho período
  # impositivo por el contribuyente»: el único menor de la lista fue adoptado en el período y no
  # devenga cantidad en este `scope`, sin perjuicio de la deducción del número 1.
  definition result.fostered_minors equals
    [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 365
       -- kept_more_than_183_days: true
       -- adopted_within_period: true
       -- position_among_fostered_minors: 1
     }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Acogimiento_Adoptado_Junto_A_Otro_Menor:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction

scope Test_W2CV04_Coder_Acogimiento_Adoptado_Junto_A_Otro_Menor:
  # El menor adoptado no se computa y el otro sigue devengando su propia cantidad: 600 euros del
  # primero en régimen de acogimiento, con el período completo.
  definition result.fostered_minors equals
    [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 365
       -- kept_more_than_183_days: true
       -- adopted_within_period: false
       -- position_among_fostered_minors: 1
     };
     Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 365
       -- kept_more_than_183_days: true
       -- adopted_within_period: true
       -- position_among_fostered_minors: 2
     }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Acogimiento_Coeficiente_Y_Dos_Declarantes:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction

scope Test_W2CV04_Coder_Acogimiento_Coeficiente_Y_Dos_Declarantes:
  # La cadena del número 2 encadena los tres factores en `decimal`: la suma prorrateada (1.350), la
  # minoración del art. 4.Cinco (0,5) y el reparto entre dos declarantes. 1.350 × 0,5 ÷ 2 = 337,50,
  # con un único redondeo (ADR 003 §3.d.1).
  definition result.fostered_minors equals
    [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 365
       -- kept_more_than_183_days: true
       -- adopted_within_period: false
       -- position_among_fostered_minors: 1
     };
     Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 365
       -- kept_more_than_183_days: true
       -- adopted_within_period: false
       -- position_among_fostered_minors: 2
     }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.foster_care_deduction = $337.50
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Acogimiento_Limite_De_Renta_No_Cumplido:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction

scope Test_W2CV04_Coder_Acogimiento_Limite_De_Renta_No_Cumplido:
  # Art. 4.Uno.a).2, párrafo penúltimo, que remite al párrafo primero del apartado cuatro: superados
  # los límites de renta no hay deducción por acogimiento.
  definition result.fostered_minors equals
    [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 365
       -- kept_more_than_183_days: true
       -- adopted_within_period: false
       -- position_among_fostered_minors: 1
     }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0
```

## 6. Clases de entrada del ticket

```catala
#[test]
declaration scope Test_W2CV04_Coder_Acogimiento_Lista_Vacia:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction

scope Test_W2CV04_Coder_Acogimiento_Lista_Vacia:
  # Clase `empty_and_singleton_list`, extremo inferior: sin ningún menor en régimen de acogimiento o
  # delegación de guarda no hay cantidad que sumar y la deducción es $0 sin regla aparte.
  definition result.fostered_minors equals []
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Acogimiento_Divisor_Dias_Cero:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction

scope Test_W2CV04_Coder_Acogimiento_Divisor_Dias_Cero:
  # Clase `zero_divisor`: `period_days` es 0, que queda fuera de la precondición «> 0» del dato
  # congelado. Sin días de período no hay cantidad que prorratear y el módulo devuelve $0 en lugar
  # de llevar el cero al denominador (ADR 003 §4.4).
  definition result.fostered_minors equals
    [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 0
       -- kept_more_than_183_days: true
       -- adopted_within_period: false
       -- position_among_fostered_minors: 1
     }]
  definition result.period_days equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Declarantes_Cero_Acotado_A_Uno:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction

scope Test_W2CV04_Coder_Declarantes_Cero_Acotado_A_Uno:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction` vale 0, fuera de la precondición «>= 1» del
  # reparto. El divisor se acota a 1 antes de dividir (ADR 003 §4.4) y el importe entero recae sobre
  # el contribuyente en lugar de llevar el cero al denominador.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.birth_or_adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Declarantes_Cero_En_Acogimiento_Acotado_A_Uno:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction

scope Test_W2CV04_Coder_Declarantes_Cero_En_Acogimiento_Acotado_A_Uno:
  # La misma clase en el número 2: con cero declarantes el reparto se acota a 1 y la deducción del
  # único menor es la cantidad legal íntegra.
  definition result.fostered_minors equals
    [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: 365
       -- kept_more_than_183_days: true
       -- adopted_within_period: false
       -- position_among_fostered_minors: 1
     }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.foster_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Coeficiente_Negativo_Fuera_De_Dominio:
  output result scope Valencia_birth_and_foster_deductions.ValenciaBirthOrAdoptionDeduction

scope Test_W2CV04_Coder_Coeficiente_Negativo_Fuera_De_Dominio:
  # Clase `negative_money`: el coeficiente del art. 4.Cinco está en [0, 1] y uno negativo es un dato
  # fuera de dominio; una deducción en cuota es una minoración y su importe nunca es negativo
  # (ADR 003 §4.1). `-$0.01` es el importe negativo más próximo a cero que admite `money` con dos
  # decimales, de modo que «> -$0.01» es exactamente «no es negativo».
  definition result.periods_since_birth_or_adoption equals 0
  definition result.child_position_among_qualifying_children equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0
  assertion result.birth_or_adoption_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CV04_Coder_Dias_De_Acogimiento_Negativos_Fuera_De_Dominio:
  output result scope Valencia_birth_and_foster_deductions.ValenciaFosterCareDeduction

scope Test_W2CV04_Coder_Dias_De_Acogimiento_Negativos_Fuera_De_Dominio:
  # Clase `negative_money` en el número 2: unos días de situación negativos están fuera de la
  # precondición del dato; no hay cantidad que prorratear y la salida se queda en $0, nunca en un
  # importe negativo (ADR 003 §4.1).
  definition result.fostered_minors equals
    [Valencia_birth_and_foster_deductions.ValenciaFosteredMinor {
       -- days_in_period: -100
       -- kept_more_than_183_days: true
       -- adopted_within_period: false
       -- position_among_fostered_minors: 1
     }]
  definition result.period_days equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0
  assertion result.foster_care_deduction > -$0.01
```
