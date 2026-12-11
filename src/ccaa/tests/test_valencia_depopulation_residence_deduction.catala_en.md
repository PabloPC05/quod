> Using Valencia_depopulation_residence_deduction

# Tests de frontera — W2-CV-21. Deducción por residir habitualmente en un municipio en riesgo de despoblamiento (art. 4.Uno.aa y art. 4.Sexto de la Ley 13/1997)

El ticket no declara umbrales de frontera en dinero: la letra aa) no compara ninguna magnitud con
un importe, sino que concede una cuantía fija de 330 euros y un incremento único por tramo de 132,
198 o 264 euros. Los umbrales que sí existen son ordinales —el número de personas por las que el
contribuyente tiene derecho al mínimo por descendientes—, así que se prueban como rangos de enteros
(ADR 003 §1.2.4): una, dos, tres y cuatro personas, con el escalón de «tres o más» fijado en los
dos lados. Los cuatro importes legales se contrastan al céntimo en cada caso, y el `$0` aparece en
los supuestos que el texto deja sin deducción (sin residencia en un municipio en riesgo de
despoblamiento, sin la condición de beneficiario del Fondo del art. 4.Sexto, y sin descendientes
para el incremento).

El reparto del párrafo segundo se prueba con los casos del ADR 005 §14: el escalón marginal de cada
descendiente —132 euros el primero, 66 el segundo, 66 el tercero y 0 del cuarto en adelante— se
divide entre los contribuyentes con derecho al mínimo de esa persona. El caso de control del ADR,
tomado del Manual de Renta 2025, es 330 + 132 + [(198 − 132) ÷ 2] = 495 euros, con el primer
descendiente no compartido y el segundo compartido por dos contribuyentes; se fija con las dos
salidas y con su suma. Los casos de tres descendientes compartidos por siete contribuyentes
comprueban el redondeo único (ADR 003 §3.d.1): la suma de los escalones se arrastra en `decimal` y
da 37,71 euros, mientras que encadenar tres redondeos daría 37,72.

La clase de entrada `zero_divisor` se cubre con un descendiente cuyo número de contribuyentes con
derecho es 0: es una precondición del llamador (el dato congelado exige «>= 1») y el módulo acota el
divisor a 1 antes de dividir, de modo que el escalón entero recae sobre el contribuyente en lugar de
llevar el cero al denominador. La clase `negative_money` se cubre en el último caso: el `scope` no
recibe ninguna magnitud en `money` —la residencia y la condición del Fondo son booleanos y de la
lista de descendientes solo se lee un contador de contribuyentes—, así que un importe negativo no
puede entrar y lo que se fija es que ninguna de las dos salidas baja de cero.

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo.

## 1. Art. 4.Uno.aa y art. 4.Sexto — el presupuesto de la deducción

```catala
#[test]
declaration scope Test_W2CV21_Coder_Sin_Residencia_Ni_Fondo:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction

scope Test_W2CV21_Coder_Sin_Residencia_Ni_Fondo:
  # Sin residencia habitual en un municipio en riesgo de despoblamiento no hay cuantía fija ni
  # incremento (art. 4.Uno.aa, párrafo primero).
  definition result.resident_in_depopulation_risk_municipality equals false
  definition result.municipality_beneficiary_of_depopulation_fund equals false
  definition result.descendants equals []
  assertion result.depopulation_residence_deduction = $0
  assertion result.depopulation_descendant_increment = $0
```

```catala
#[test]
declaration scope Test_W2CV21_Coder_Residencia_Sin_Fondo:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction

scope Test_W2CV21_Coder_Residencia_Sin_Fondo:
  # Art. 4.Sexto: un municipio solo está «en riesgo de despoblamiento» si es beneficiario del
  # Fondo de Cooperación Municipal en el ejercicio del devengo o en el anterior. Sin esa
  # condición el presupuesto de la letra aa) no se cierra y la deducción es $0.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals false
  definition result.descendants equals []
  assertion result.depopulation_residence_deduction = $0
  assertion result.depopulation_descendant_increment = $0
```

```catala
#[test]
declaration scope Test_W2CV21_Coder_Fondo_Sin_Residencia:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction

scope Test_W2CV21_Coder_Fondo_Sin_Residencia:
  # La condición del Fondo no concede nada por sí sola: el art. 4.Sexto solo cualifica el
  # municipio y el derecho nace de residir habitualmente en él (art. 4.Uno.aa).
  definition result.resident_in_depopulation_risk_municipality equals false
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals []
  assertion result.depopulation_residence_deduction = $0
  assertion result.depopulation_descendant_increment = $0
```

```catala
#[test]
declaration scope Test_W2CV21_Coder_Sin_Descendientes_Lista_Vacia:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction

scope Test_W2CV21_Coder_Sin_Descendientes_Lista_Vacia:
  # Residencia y Fondo cumplidos, sin descendientes con derecho al mínimo: 330 euros de cuantía
  # fija y ningún incremento (el párrafo segundo exige al menos una persona). La lista vacía no
  # necesita regla aparte porque `Decimal.sum` de una lista vacía es cero.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals []
  assertion result.depopulation_residence_deduction = $330
  assertion result.depopulation_descendant_increment = $0
```

## 2. Párrafo segundo — tramo por número de descendientes

```catala
#[test]
declaration scope Test_W2CV21_Coder_Un_Descendiente_Un_Titular:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction

scope Test_W2CV21_Coder_Un_Descendiente_Un_Titular:
  # Tramo de una persona: el incremento es de 132 euros y el único contribuyente con derecho al
  # mínimo de ese descendiente lo recibe entero (132 / 1).
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
    [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 1
     }]
  assertion result.depopulation_residence_deduction = $330
  assertion result.depopulation_descendant_increment = $132
```

```catala
#[test]
declaration scope Test_W2CV21_Coder_Un_Descendiente_Dos_Titulares:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction

scope Test_W2CV21_Coder_Un_Descendiente_Dos_Titulares:
  # Un solo descendiente compartido por dos contribuyentes: el tramo sigue siendo el de una
  # persona (132 euros) y se reparte «por partes iguales» (132 / 2 = 66).
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
    [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 2
     }]
  assertion result.depopulation_residence_deduction = $330
  assertion result.depopulation_descendant_increment = $66
```

```catala
#[test]
declaration scope Test_W2CV21_Coder_Dos_Descendientes_Un_Titular_Cada_Uno:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction

scope Test_W2CV21_Coder_Dos_Descendientes_Un_Titular_Cada_Uno:
  # Tramo de dos personas: 132 + 66 = 198 euros, que es la cuantía que la letra nombra para dos
  # descendientes. Los dos escalones se suman sin reparto porque no hay cotitulares.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
    [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 1
     };
     Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 1
     }]
  assertion result.depopulation_residence_deduction = $330
  assertion result.depopulation_descendant_increment = $198
```

```catala
#[test]
declaration scope Test_W2CV21_Coder_Tres_Descendientes_Un_Titular_Cada_Uno:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction

scope Test_W2CV21_Coder_Tres_Descendientes_Un_Titular_Cada_Uno:
  # `u` del tramo «tres o más personas»: 132 + 66 + 66 = 264 euros.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
    [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 1
     };
     Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 1
     };
     Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 1
     }]
  assertion result.depopulation_residence_deduction = $330
  assertion result.depopulation_descendant_increment = $264
```

```catala
#[test]
declaration scope Test_W2CV21_Coder_Cuatro_Descendientes_Un_Titular_Cada_Uno:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction

scope Test_W2CV21_Coder_Cuatro_Descendientes_Un_Titular_Cada_Uno:
  # `u + 1` del tramo «tres o más personas»: el cuarto descendiente aporta un escalón de 0 euros
  # porque 132 + 66 + 66 ya cierra los 264 euros del tramo y el incremento no se acumula por
  # descendiente (ADR 005 §14). La suma sigue siendo 264.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
    [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 1
     };
     Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 1
     };
     Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 1
     };
     Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 1
     }]
  assertion result.depopulation_residence_deduction = $330
  assertion result.depopulation_descendant_increment = $264
```

## 3. Reparto del escalón marginal (ADR 005 §14)

```catala
#[test]
declaration scope Test_W2CV21_Coder_Caso_De_Control_Manual_495:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction

scope Test_W2CV21_Coder_Caso_De_Control_Manual_495:
  # Caso de control del ADR 005 §14, tomado del ejemplo del Manual de Renta 2025: el primer
  # descendiente no está compartido (recibe los 132 euros enteros) y el segundo lo comparten dos
  # contribuyentes (66 / 2 = 33). 330 + 132 + 33 = 495 euros.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
    [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 1
     };
     Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 2
     }]
  assertion result.depopulation_residence_deduction = $330
  assertion result.depopulation_descendant_increment = $165
  assertion result.depopulation_residence_deduction
            + result.depopulation_descendant_increment = $495
```

```catala
#[test]
declaration scope Test_W2CV21_Coder_Dos_Descendientes_Dos_Titulares_Cada_Uno:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction

scope Test_W2CV21_Coder_Dos_Descendientes_Dos_Titulares_Cada_Uno:
  # Los dos descendientes compartidos por dos contribuyentes cada uno: 132 / 2 = 66 y
  # 66 / 2 = 33, es decir 99 euros. No se reparte el incremento entero por el número de
  # declarantes (198 / 2 = 99 coincide aquí por casualidad, pero cada escalón se divide entre los
  # titulares de su propio descendiente).
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
    [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 2
     };
     Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 2
     }]
  assertion result.depopulation_residence_deduction = $330
  assertion result.depopulation_descendant_increment = $99
```

```catala
#[test]
declaration scope Test_W2CV21_Coder_Tres_Descendientes_Tres_Titulares_Cada_Uno:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction

scope Test_W2CV21_Coder_Tres_Descendientes_Tres_Titulares_Cada_Uno:
  # Tres descendientes compartidos por tres contribuyentes cada uno: 132 / 3 = 44, 66 / 3 = 22 y
  # 66 / 3 = 22, es decir 88 euros. Como los tres titulares coinciden, el reparto por descendiente
  # da lo mismo que repartir los 264 euros del tramo entre tres; el caso siguiente separa las dos
  # lecturas.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
    [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 3
     };
     Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 3
     };
     Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 3
     }]
  assertion result.depopulation_residence_deduction = $330
  assertion result.depopulation_descendant_increment = $88
```

```catala
#[test]
declaration scope Test_W2CV21_Coder_Tres_Descendientes_Siete_Titulares_Redondeo_Unico:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction

scope Test_W2CV21_Coder_Tres_Descendientes_Siete_Titulares_Redondeo_Unico:
  # Tres descendientes compartidos por siete contribuyentes cada uno, que es donde el reparto
  # deja fracción de céntimo: 132 / 7 + 66 / 7 + 66 / 7 = 37,714285… → 37,71 euros con un solo
  # redondeo al final (ADR 003 §3.d.1). Encadenar el redondeo de cada escalón daría 37,72
  # (18,86 + 9,43 + 9,43), así que el caso fija el céntimo del arrastre en `decimal`.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
    [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 7
     };
     Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 7
     };
     Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 7
     }]
  assertion result.depopulation_residence_deduction = $330
  assertion result.depopulation_descendant_increment = $37.71
```

```catala
#[test]
declaration scope Test_W2CV21_Coder_Tres_Descendientes_Reparto_Distinto_Por_Descendiente:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction

scope Test_W2CV21_Coder_Tres_Descendientes_Reparto_Distinto_Por_Descendiente:
  # El reparto es por descendiente y no del total: 132 / 1 + 66 / 2 + 66 / 3 es
  # 132 + 33 + 22 = 187 euros, mientras que repartir los 264 euros del tramo entre los
  # declarantes daría otra cifra. La lista llega ordenada de menor a mayor número de titulares,
  # como exige la precondición del dato congelado.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
    [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 1
     };
     Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 2
     };
     Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 3
     }]
  assertion result.depopulation_residence_deduction = $330
  assertion result.depopulation_descendant_increment = $187
```

## 4. Clases de entrada del ticket

```catala
#[test]
declaration scope Test_W2CV21_Coder_Descendiente_Sin_Titulares_Acotado_A_Uno:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction

scope Test_W2CV21_Coder_Descendiente_Sin_Titulares_Acotado_A_Uno:
  # Clase `zero_divisor`: el número de contribuyentes con derecho al mínimo de un descendiente es
  # 0, que está fuera de la precondición «>= 1» del dato congelado. El módulo acota el divisor a
  # 1 antes de dividir (ADR 003 §4.4) y el escalón entero —132 euros— recae sobre el
  # contribuyente en lugar de llevar el cero al denominador.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
    [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 0
     }]
  assertion result.depopulation_residence_deduction = $330
  assertion result.depopulation_descendant_increment = $132
```

```catala
#[test]
declaration scope Test_W2CV21_Coder_Negative_Money_Sin_Importes_En_La_Entrada:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction

scope Test_W2CV21_Coder_Negative_Money_Sin_Importes_En_La_Entrada:
  # Clase `negative_money`: el `scope` no recibe ninguna magnitud en `money` —la residencia, la
  # condición del Fondo y el número de contribuyentes que comparten el escalón de cada
  # descendiente son booleanos y enteros—, así que un importe negativo no puede entrar en el
  # cálculo. Lo que se fija con el caso es que ninguna de las dos salidas baja de cero:
  # `-$0.01` es el importe negativo más próximo a cero que admite `money` con dos decimales, de
  # modo que «> -$0.01» es exactamente «no es negativo».
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
    [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant {
       -- taxpayers_sharing_increment: 1
     }]
  assertion result.depopulation_residence_deduction > -$0.01
  assertion result.depopulation_descendant_increment > -$0.01
```
