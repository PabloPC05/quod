> Using Valencia_depopulation_residence_deduction

# Tests (Oracle) — W2-CV-21 Deducción por residir en un municipio en riesgo de despoblamiento (art. 4.Uno.aa y 4.Sexto)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §2.2 y §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el
hallazgo es que la implementación o la especificación congelada no reproducen el BOE, y se escala con
el cierre JSON del ticket, no se ajusta el caso.

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`), art. 4.Uno.aa) (líneas 670-676) y art. 4.Sexto
(líneas 834-836). La interfaz que se prueba es la `catala-metadata` congelada por el Planner (huella
`e53c76dbd73a0259647641baffd07e9388d20be0f749524a67f08057e0dd0417`):
`resident_in_depopulation_risk_municipality content boolean`,
`descendants content list of ValenciaDepopulationDescendant` (cada elemento con
`taxpayers_sharing_increment content integer`),
`municipality_beneficiary_of_depopulation_fund content boolean`,
`internal descendant_increment content decimal`,
`output depopulation_residence_deduction content money` y
`output depopulation_descendant_increment content money`.

## 0. Texto de los dos preceptos (cita literal)

**Art. 4.Uno.aa)** (párrafos primero a tercero):

«aa) Por residir habitualmente en un municipio en riesgo de despoblamiento: 330 euros.

El importe anterior se incrementará en 132, 198 o 264 euros en el caso de que el contribuyente tenga
derecho a la aplicación del mínimo por descendientes establecido por la normativa estatal reguladora
del impuesto por una, dos o tres o más personas, respectivamente. La aplicación de estos importes
adicionales será incompatible, para el mismo descendiente o asimilado, con las deducciones
establecidas en las letras a), b) y c) del presente apartado. Cuando dos o más contribuyentes tengan
derecho a la aplicación del mínimo por descendientes por una misma persona estos importes adicionales
se prorratearán entre ellos por partes iguales.

A estos efectos se estará al concepto de residencia habitual recogido en la normativa estatal
reguladora del impuesto.»

**Art. 4.Sexto:**

«Seis. A los efectos de esta ley, para que un municipio sea considerado en riesgo de despoblamiento
deberá ser beneficiario del Fondo de Cooperación Municipal para la lucha contra el despoblamiento de
los municipios de la Comunitat Valenciana en el ejercicio presupuestario en el que se produzca el
devengo del impuesto, o en el anterior, por cumplir los requisitos establecidos en la Ley 5/2023, de
13 de abril, integral de medidas contra el despoblamiento y por la equidad territorial en la
Comunitat Valenciana.»

## 1. Convenciones con las que se fijan los valores esperados

1. **Dos salidas, dos magnitudes.** La cuantía fija de `330 euros` y el incremento por descendientes se
   publican por separado porque la incompatibilidad del párrafo segundo («será incompatible … con las
   deducciones establecidas en las letras a), b) y c)») alcanza **solo a los importes adicionales**.
   Cada caso asevera las dos salidas y, en el comentario, la suma que vería el contribuyente
   (`330 + incremento`), que es la magnitud publicada por el Manual de Renta 2025.
2. **El art. 4.Sexto es la definición del supuesto, no un requisito añadido.** «Para que un municipio
   sea considerado en riesgo de despoblamiento deberá ser beneficiario del Fondo … en el ejercicio
   presupuestario en el que se produzca el devengo del impuesto, o en el anterior». Los dos booleanos
   del contrato son, por tanto, una **conjunción**: hay deducción si el contribuyente reside
   habitualmente allí **y** el municipio es beneficiario del Fondo. Que el municipio sea beneficiario
   no basta si no se reside en él, y residir en él no basta si no es beneficiario (§3). La referencia
   temporal del Fondo (devengo o ejercicio anterior) la resuelve el llamador y no se prueba aquí
   (ADR 003 §4.2).
3. **«El importe anterior se incrementará»: sin cuantía fija no hay incremento.** El incremento es una
   parte del importe de la letra aa), que nace de residir en el municipio. Si no concurre la residencia
   o el municipio no es beneficiario del Fondo, el importe anterior no existe y el incremento vale
   `$0.00` aunque haya descendientes en la lista (§3.5).
4. **El incremento es ÚNICO por tramo y no se acumula por descendiente.** El texto da tres importes
   —`132, 198 o 264`— «por una, dos o tres o más personas, respectivamente», no un importe por persona.
   Con tres descendientes el incremento es `264`, no `132 + 198 + 264` (§5).
5. **Lo que se reparte es el escalón marginal de cada descendiente** (ADR 005 §14): el primer
   descendiente aporta el escalón de `132` (el tramo de una persona), el segundo aporta `198 − 132 = 66`
   y el tercero `264 − 198 = 66`, y del cuarto en adelante `264 − 264 = 0`, porque el tramo de «tres o
   más» ya está completo. Cada escalón se divide entre los contribuyentes con derecho al mínimo **de
   ese** descendiente y los cocientes se suman.
6. **Se reparte por descendiente, no el total.** «Cuando dos o más contribuyentes tengan derecho a la
   aplicación del mínimo por descendientes por una misma persona estos importes adicionales se
   prorratearán entre ellos por partes iguales» reparte el escalón de **esa** persona. Repartir el
   incremento entero entre los declarantes es otra fórmula y los casos de §6 la descartan: con
   `[1, 2]` daría `198 ÷ 2 = 99` y el Manual publica `165` (§2.3).
7. **La lista llega ordenada de menor a mayor número de contribuyentes con derecho** (precondición
   documentada en el comentario congelado). El módulo no puede comprobar ese orden, así que una lista
   desordenada es dato fuera de dominio del llamador (ADR 003 §4.4) y no se prueba: todos los casos
   usan listas ordenadas de forma no decreciente.
8. **Un solo redondeo y en `decimal`.** `descendant_increment` es `decimal`; la suma de los cocientes
   se arrastra exacta y se convierte a `money` una sola vez, con el redondeo al céntimo más próximo y
   la mitad al alza de `money` (ADR 003 §3.c.1, §3.d.1 y `rounding_notes` del ticket). Redondear cada
   sumando separa el resultado un céntimo en los casos de §7.
9. **Suelo en `$0`.** El incremento es una minoración de la cuota íntegra autonómica y nunca es
   negativo (ADR 003 §4.1). El único importe negativo posible aquí es un recuento de contribuyentes
   negativo, que además es fuera de dominio (§9).
10. **`zero_divisor`: el divisor se blinda a `1`.** El reparto es el único cociente del módulo y
    `taxpayers_sharing_increment` es su divisor, con precondición `>= 1` en el comentario congelado.
    Un recuento `0` (o negativo) es fuera de dominio; la convención de la flota —`Integer.max of
    taxpayers_sharing_increment, 1`, fijada en `test_galicia_birth_deduction_oracle.catala_en.md`
    §9— no reduce el importe legal (§8).
11. **Ni escala autonómica ni `label`/`exception` en este contrato.** El art. 4.Uno.aa) es una cuantía
    fija con incrementos, sin escala ni cuota íntegra: la escala de la Comunitat Valenciana es el
    art. 2 y su ticket es W2-CV-01 (`test_valencia_scale_oracle.catala_en.md`), donde se contrasta
    límite a límite la columna «cuota íntegra» del cuadro del BOE. La `catala-metadata` congelada no
    publica ningún `label` ni `exception`: el scope es una sola definición. La prelación del párrafo
    segundo (incompatibilidad con las letras a), b) y c) **para el mismo descendiente o asimilado**) se
    resuelve antes de llamar al scope, porque el texto deja la elección al contribuyente (ADR 004 §2),
    y el efecto que el scope sí puede probar es que el incremento se publica aparte de la cuantía fija
    (§10).
12. **Sin fechas y sin umbrales en dinero.** `boundary_thresholds` del ticket está vacío: los importes
    del precepto (`330`, `132`, `198`, `264`) son cuantías fijas, no umbrales, y ninguna entrada del
    scope es una fecha. Las fronteras que sí existen son las **del número de personas** (`0`, `1`, `2`,
    `3`, `4`, `5` en §5) y las del **reparto** (`1` a `5`, `7`, `9`, `16` en §6 y §7).

## 2. Aritmética a mano

### 2.1 Escalones marginales del incremento (ADR 005 §14)

| Posición del descendiente en la lista | Tramo que completa | Escalón que aporta |
| :---: | :---: | ---: |
| 1.º | de una persona → `132` | `132 − 0 = 132` |
| 2.º | de dos personas → `198` | `198 − 132 = 66` |
| 3.º | de tres o más → `264` | `264 − 198 = 66` |
| 4.º y siguientes | «tres o más» ya está completo | `264 − 264 = 0` |

### 2.2 Coherencia con los tres importes del BOE

La descomposición marginal tiene que reproducir exactamente los tres importes del texto cuando ningún
descendiente está compartido (`k = 1` en todos), que es lo que se prueba en §5:

| Personas con derecho | Suma de escalones | Importe del BOE | ¿Coincide? |
| :---: | ---: | ---: | :---: |
| 0 | `—` | no hay incremento | sí (`$0.00`) |
| 1 | `132` | `132` | sí |
| 2 | `132 + 66 = 198` | `198` | sí |
| 3 | `132 + 66 + 66 = 264` | `264` | sí |
| 4 | `132 + 66 + 66 + 0 = 264` | `264` («tres o más») | sí |
| 5 | `132 + 66 + 66 + 0 + 0 = 264` | `264` («tres o más») | sí |

### 2.3 El caso de control del Manual de Renta 2025 (ADR 005 §14) — obligatorio

Dos progenitores con dos descendientes: uno de ellos —el primero de la lista— solo da derecho al
mínimo de uno de los progenitores, y el segundo da derecho a los dos.

| Progenitor | Lista (`taxpayers_sharing_increment`) | Incremento a mano | Cuantía fija | Suma |
| :--- | :--- | ---: | ---: | ---: |
| A | `[1, 2]` | `132 ÷ 1 + 66 ÷ 2 = 132 + 33 = 165` | `330` | `495` |
| B | `[2]` | `132 ÷ 2 = 66` | `330` | `396` |

El Manual publica la fórmula del progenitor A tal cual: «330 + 132 + [(198 − 132) ÷ 2] = 495». El
progenitor B tiene derecho al mínimo por una sola persona, así que su tramo es el de una persona
(`132`) y ese escalón se reparte entre los dos contribuyentes que tienen derecho a él: `132 ÷ 2 = 66`,
y `330 + 66 = 396`. Las dos cuantías son casos obligatorios de §6.1 y §6.2.

### 2.4 El reparto en `decimal` con un solo redondeo

| Caso | Cocientes exactos | Suma exacta | Redondeo final | Redondeando cada sumando |
| :--- | :--- | ---: | ---: | ---: |
| `[7]` | `132 ÷ 7 = 18,857142857…` | 18,857142857… | **`18.86`** | `18.86` (igual) |
| `[9]` | `132 ÷ 9 = 14,666666666…` | 14,666666666… | **`14.67`** | `14.67` (igual) |
| `[7, 7, 7]` | `18,857142857… + 9,428571428… + 9,428571428…` | 37,714285714… | **`37.71`** | `18.86 + 9.43 + 9.43 = 37.72` (**difiere**) |
| `[1, 9, 9]` | `132 + 7,333333333… + 7,333333333…` | 146,666666666… | **`146.67`** | `132 + 7.33 + 7.33 = 146.66` (**difiere**) |
| `[1, 16]` | `132 + 4,125` | 136,125 | **`136.13`** (mitad al alza) | `132 + 4.13 = 136.13` (igual; el caso fija que **no** se trunca a `136.12`) |

Los dos casos que difieren son los que separan el redondeo único (el que manda ADR 003 §3.d.1) del
redondeo por sumando, y el último fija el lado del empate al medio céntimo.

## 3. La cuantía fija y el art. 4.Sexto (la conjunción de residencia y Fondo)

Con la lista de descendientes vacía, la cuantía fija es el único importe en juego: los cuatro puntos
de la tabla de verdad de la conjunción del §1.2, y el acoplamiento del incremento a la cuantía fija del
§1.3.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Fixed_Amount_Resident_And_Beneficiary:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Fixed_Amount_Resident_And_Beneficiary:
  # Caso base y evidencia de la clase «lista vacía»: reside habitualmente en el municipio y
  # el municipio es beneficiario del Fondo en el ejercicio del devengo (art. 4.Sexto).
  # «Por residir habitualmente en un municipio en riesgo de despoblamiento: 330 euros» → 330,00.
  # Sin descendientes no hay «importe anterior» que incrementar → incremento 0,00.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      []
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Municipality_Not_Beneficiary_Of_The_Fund:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Municipality_Not_Beneficiary_Of_The_Fund:
  # Reside en el municipio, pero el municipio NO es beneficiario del Fondo de Cooperación
  # Municipal: el art. 4.Sexto dice que entonces no «sea considerado en riesgo de
  # despoblamiento», así que no concurre el supuesto de la letra aa) → 0,00.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals false
  definition result.descendants equals
      []
  assertion result.depopulation_residence_deduction = $0.00
  assertion result.depopulation_descendant_increment = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Not_Resident_In_The_Municipality:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Not_Resident_In_The_Municipality:
  # El municipio es beneficiario del Fondo, pero el contribuyente no reside habitualmente
  # en él. La deducción es «por residir habitualmente»: sin residencia no hay cuantía fija
  # → 0,00, y el hecho de que el municipio cumpla el art. 4.Sexto no la concede.
  definition result.resident_in_depopulation_risk_municipality equals false
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      []
  assertion result.depopulation_residence_deduction = $0.00
  assertion result.depopulation_descendant_increment = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Neither_Resident_Nor_Beneficiary:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Neither_Resident_Nor_Beneficiary:
  # Ni reside en el municipio ni el municipio es beneficiario del Fondo → 0,00.
  definition result.resident_in_depopulation_risk_municipality equals false
  definition result.municipality_beneficiary_of_depopulation_fund equals false
  definition result.descendants equals
      []
  assertion result.depopulation_residence_deduction = $0.00
  assertion result.depopulation_descendant_increment = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Increment_Coupled_To_The_Fixed_Amount:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Increment_Coupled_To_The_Fixed_Amount:
  # Dos descendientes exclusivos (el tramo de dos personas vale 198) con el municipio
  # fuera del Fondo: «El importe anterior se incrementará» es una ampliación del importe de
  # la letra aa), y ese importe anterior no existe, así que el incremento es 0,00 y no 198,00.
  # Descarta la lectura de un incremento autónomo de la residencia.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals false
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 }]
  assertion result.depopulation_residence_deduction = $0.00
  assertion result.depopulation_descendant_increment = $0.00
```

## 4. Lista de un solo elemento

La lista vacía está en §3.1. El extremo inferior del recorrido con un elemento es el tramo de una
persona (`132`) cuando ese único descendiente no está compartido.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Descendants_Singleton_Exclusive:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Descendants_Singleton_Exclusive:
  # Un descendiente que solo da derecho al mínimo de este contribuyente: tramo de una
  # persona → 132 ÷ 1 = 132,00. Total 330 + 132 = 462.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $132.00
```

## 5. Los tramos del número de personas (todos los descendientes en exclusiva)

Fronteras del número de personas con derecho al mínimo: `0` (§3.1), `1` (§4), `2`, `3`, `4` y `5`.
Con `k = 1` la suma de escalones tiene que dar exactamente `132`, `198`, `264` y `264` (§2.2), que es
la comprobación de que el incremento es único por tramo y no se acumula.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Two_Persons_Exclusive:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Two_Persons_Exclusive:
  # u del tramo de dos personas: 132 + 66 = 198, que es el importe que da el BOE para dos
  # personas. No es 132 + 198 = 330: el incremento no se acumula por descendiente.
  # Total 330 + 198 = 528.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $198.00
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Three_Persons_Exclusive:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Three_Persons_Exclusive:
  # u del tramo de «tres o más»: 132 + 66 + 66 = 264, el importe del BOE para tres o más
  # personas. Total 330 + 264 = 594.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $264.00
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Four_Persons_Exclusive:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Four_Persons_Exclusive:
  # u + 1 del tramo de «tres o más»: el cuarto descendiente aporta el escalón 264 − 264 = 0,
  # así que el incremento sigue siendo 264 y no crece. Total 330 + 264 = 594.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $264.00
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Five_Persons_Exclusive:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Five_Persons_Exclusive:
  # u + 2 del tramo: el quinto tampoco aporta escalón (0) y el incremento sigue en 264.
  # Total 330 + 264 = 594.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $264.00
```

## 6. El reparto del escalón marginal entre los contribuyentes con derecho (ADR 005 §14)

Cada escalón se divide entre los contribuyentes con derecho al mínimo **de ese descendiente** y los
cocientes se suman. Los dos primeros casos son el caso de control obligatorio del ADR 005 §14
(§2.3): el ejemplo del Manual de Renta 2025, `495 €`, y la otra mitad épica del mismo ejemplo,
`396 €`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Control_Single_Descendant_Shared_By_Two:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Control_Single_Descendant_Shared_By_Two:
  # CASO DE CONTROL (ADR 005 §14), progenitor B del ejemplo del Manual: un descendiente con
  # derecho al mínimo de dos contribuyentes. El tramo de una persona es 132 y ese escalón se
  # reparte «por partes iguales» entre los dos: 132 ÷ 2 = 66,00. Total 330 + 66 = 396.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 2 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $66.00
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Control_Manual_Renta_495:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Control_Manual_Renta_495:
  # CASO DE CONTROL (ADR 005 §14), progenitor A del ejemplo del Manual de Renta 2025:
  # «330 + 132 + [(198 − 132) ÷ 2] = 495». El primer descendiente da derecho al mínimo solo a
  # este contribuyente (132 ÷ 1 = 132); el segundo da derecho a dos y su escalón es 198 − 132 = 66,
  # que se reparte en dos (66 ÷ 2 = 33). Incremento 132 + 33 = 165. Total 330 + 165 = 495.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 2 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $165.00
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Singleton_Shared_By_Three:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Singleton_Shared_By_Three:
  # 132 ÷ 3 = 44,00 exacto. Total 330 + 44 = 374. Si el módulo repartiera el incremento del
  # tramo antes de dividir (es lo mismo) pero redondeara en `money` cada paso, el céntimo
  # seguiría siendo 44,00: el caso aísla el reparto de tres.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 3 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $44.00
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Singleton_Shared_By_Four:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Singleton_Shared_By_Four:
  # 132 ÷ 4 = 33,00 exacto. Total 330 + 33 = 363.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 4 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $33.00
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Singleton_Shared_By_Five:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Singleton_Shared_By_Five:
  # 132 ÷ 5 = 26,40 exacto en céntimos: el reparto no necesita redondeo.
  # Total 330 + 26,40 = 356,40.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 5 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $26.40
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_First_Exclusive_Second_Shared_By_Three:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_First_Exclusive_Second_Shared_By_Three:
  # 132 ÷ 1 + 66 ÷ 3 = 132 + 22 = 154,00. Total 330 + 154 = 484.
  # El escalón mayor recae en el descendiente menos compartido, que es el primero de la lista
  # ordenada: si el módulo repartiera el total del tramo (198) entre 2 y 3 daría otra cifra.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 3 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $154.00
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Three_Exclusive_Exclusive_Shared:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Three_Exclusive_Exclusive_Shared:
  # 132 ÷ 1 + 66 ÷ 1 + 66 ÷ 2 = 132 + 66 + 33 = 231,00. Total 330 + 231 = 561.
  # El reparto del tercer escalón no puede llevar el incremento a 264: la parte del
  # contribuyente de un descendiente compartido es solo su mitad.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 2 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $231.00
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Three_Exclusive_Shared_Shared:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Three_Exclusive_Shared_Shared:
  # 132 ÷ 1 + 66 ÷ 2 + 66 ÷ 2 = 132 + 33 + 33 = 198,00. Total 330 + 198 = 528.
  # Coincide con el tramo de dos personas por casualidad aritmética: es el mismo número por una
  # razón distinta, y por eso el caso no puede usarse para deducir el tramo.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 2 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 2 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $198.00
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Three_All_Shared_By_Two:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Three_All_Shared_By_Two:
  # 132 ÷ 2 + 66 ÷ 2 + 66 ÷ 2 = 66 + 33 + 33 = 132,00. Total 330 + 132 = 462.
  # Tres personas con derecho al mínimo, todas compartidas con otro contribuyente: el
  # incremento del contribuyente es la mitad del tramo de tres (264 ÷ 2 = 132).
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 2 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 2 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 2 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $132.00
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Three_Shared_One_Two_Three:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Three_Shared_One_Two_Three:
  # 132 ÷ 1 + 66 ÷ 2 + 66 ÷ 3 = 132 + 33 + 22 = 187,00. Total 330 + 187 = 517.
  # Los tres repartos del precepto en un solo caso, con el escalón mayor en el descendiente
  # menos compartido (la lista llega ordenada).
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 2 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 3 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $187.00
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Two_Shared_By_Three:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Two_Shared_By_Three:
  # 132 ÷ 3 + 66 ÷ 3 = 44 + 22 = 66,00. Total 330 + 66 = 396.
  # Tramo de dos personas repartido entre tres contribuyentes por cada descendiente.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 3 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 3 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $66.00
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Fourth_Descendant_Shared_Contributes_Zero:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Fourth_Descendant_Shared_Contributes_Zero:
  # 132 ÷ 1 + 66 ÷ 2 + 66 ÷ 3 + 0 ÷ 4 = 132 + 33 + 22 + 0 = 187,00. Total 330 + 187 = 517.
  # El cuarto descendiente aporta escalón 0 y su reparto no puede inventar céntimos: el
  # incremento es el mismo que con tres descendientes y los compartidos en 1, 2 y 3.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 2 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 3 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 4 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $187.00
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Fifth_Descendant_Contributes_Zero:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Fifth_Descendant_Contributes_Zero:
  # 132 ÷ 1 + 66 ÷ 2 + 66 ÷ 3 + 0 ÷ 4 + 0 ÷ 5 = 187,00. Total 330 + 187 = 517.
  # Los dos últimos escalones son 0: ningún reparto de cero puede cambiar el resultado.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 2 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 3 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 4 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 5 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $187.00
```

## 7. Un solo redondeo al final, en `decimal` (ADR 003 §3.c.1 y §3.d.1)

El reparto es el único cociente del módulo. Con divisores que no son divisores exactos del escalón,
el redondeo por sumando y el redondeo único difieren un céntimo (§2.4): los tres últimos casos
separan las dos lecturas y fijan el lado del empate.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Singleton_Shared_By_Seven:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Singleton_Shared_By_Seven:
  # 132 ÷ 7 = 18,857142857… → 18,86 (tercer decimal 7, al alza). Total 330 + 18,86 = 348,86.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 7 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $18.86
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Singleton_Shared_By_Nine:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Singleton_Shared_By_Nine:
  # 132 ÷ 9 = 14,666666666… → 14,67. Total 330 + 14,67 = 344,67.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 9 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $14.67
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Single_Rounding_Three_Shared_By_Seven:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Single_Rounding_Three_Shared_By_Seven:
  # 132 ÷ 7 + 66 ÷ 7 + 66 ÷ 7 = 18,857142857… + 9,428571428… + 9,428571428…
  # = 37,714285714… → 37,71 con un solo redondeo. Redondeando cada sumando daría
  # 18,86 + 9,43 + 9,43 = 37,72, un céntimo más. Total 330 + 37,71 = 367,71.
  # Sonda sintética: siete contribuyentes con derecho al mínimo por la misma persona son
  # legales (la precondición es >= 1), no un hogar realista; el caso aísla el redondeo.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 7 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 7 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 7 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $37.71
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Single_Rounding_Second_And_Third_Shared_By_Nine:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Single_Rounding_Second_And_Third_Shared_By_Nine:
  # 132 ÷ 1 + 66 ÷ 9 + 66 ÷ 9 = 132 + 7,333333333… + 7,333333333… = 146,666666666…
  # → 146,67 con un solo redondeo. Redondeando cada sumando: 132 + 7,33 + 7,33 = 146,66,
  # un céntimo menos. Total 330 + 146,67 = 476,67.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 9 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 9 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $146.67
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Half_Cent_Tie_Rounds_Away_From_Zero:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Half_Cent_Tie_Rounds_Away_From_Zero:
  # Empate exacto en el medio céntimo: 132 ÷ 1 + 66 ÷ 16 = 132 + 4,125 = 136,125.
  # `money` redondea al céntimo más próximo y la mitad alejándose de cero (ADR 003 §3.d.1 y
  # §3.e.1: se redondea, no se trunca) → 136,13 y no 136,12. Total 330 + 136,13 = 466,13.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 16 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $136.13
```

## 8. Clase de entrada `zero_divisor`: el reparto con recuento cero

`taxpayers_sharing_increment` es el divisor del único cociente y su precondición congelada es
`>= 1`. Un `0` es dato fuera de dominio del llamador (ADR 003 §4.4) y el módulo no puede dividir por
él: la convención de la flota es blindar el divisor con `Integer.max of
taxpayers_sharing_increment, 1`, de modo que un recuento nulo **no reduce** el importe legal. Los
casos fijan esa convención en el tramo de una, de dos y de tres personas.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Zero_Divisor_Singleton:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Zero_Divisor_Singleton:
  # zero_divisor: un descendiente con recuento 0. Sin nadie entre quien repartir, el escalón
  # de 132 no se divide (divisor blindado a 1) → 132,00. Total 330 + 132 = 462.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 0 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $132.00
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Zero_Divisor_Then_Exclusive:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Zero_Divisor_Then_Exclusive:
  # zero_divisor con el tramo de dos personas: 132 ÷ max(0, 1) + 66 ÷ 1 = 132 + 66 = 198,00.
  # Total 330 + 198 = 528.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 0 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 1 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $198.00
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Zero_Divisor_All_Three:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Zero_Divisor_All_Three:
  # zero_divisor en el tramo completo: 132 + 66 + 66 = 264,00 con los tres divisores blindados.
  # Total 330 + 264 = 594.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 0 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 0 };
       Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: 0 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment = $264.00
```

## 9. Clase de entrada `negative_money`

Este contrato **no tiene ninguna entrada `money`**: sus entradas son dos booleanos, una lista de
recuentos enteros y nada más. La clase `negative_money` no es materializable con un importe negativo
literal de una entrada, así que se documenta donde el signo sí puede aparecer: el recuento de
contribuyentes con signo negativo. Sin blindaje, el escalón del primer descendiente daría
`132 ÷ (−1) = -$132.00`, y ese importe restaría de la cuota íntegra autonómica en lugar de minorarla:
la deducción en cuota nunca es negativa (ADR 003 §4.1) y el reparto «por partes iguales» entre un
número negativo de contribuyentes no es un supuesto que el texto regule (ADR 003 §4.4). El valor
exacto del incremento con un recuento negativo no se asevera —es fuera de dominio y depende del
blindaje—; lo que se asevera es que la cuantía fija no se toca y que el incremento no puede ser un
importe negativo.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Negative_Money_No_Money_Input:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Negative_Money_No_Money_Input:
  # negative_money: el único dato negativo posible en este contrato es el recuento. La cuantía
  # fija de la letra aa) no depende de los descendientes y sigue en 330,00. El incremento no
  # puede ser negativo: sin blindaje del divisor, 132 ÷ (-1) daría -$132.00, que restaría cuota
  # en lugar de minorarla, y el suelo de ADR 003 §4.1 lo devuelve a cero.
  definition result.resident_in_depopulation_risk_municipality equals true
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: -1 }]
  assertion result.depopulation_residence_deduction = $330.00
  assertion result.depopulation_descendant_increment >= $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV21_Negative_Money_Without_Residence:
  output result scope Valencia_depopulation_residence_deduction.ValenciaDepopulationResidenceDeduction
scope Test_Oracle_Valencia_W2CV21_Negative_Money_Without_Residence:
  # negative_money sin el supuesto de la letra aa): sin residencia no hay cuantía fija (0,00) y
  # el incremento tampoco puede ser negativo: 0,00 en las dos salidas. Es el caso que descarta
  # un suelo escrito solo sobre la segunda salida: nada de este scope puede restar cuota.
  definition result.resident_in_depopulation_risk_municipality equals false
  definition result.municipality_beneficiary_of_depopulation_fund equals true
  definition result.descendants equals
      [Valencia_depopulation_residence_deduction.ValenciaDepopulationDescendant { -- taxpayers_sharing_increment: -1 }]
  assertion result.depopulation_residence_deduction = $0.00
  assertion result.depopulation_descendant_increment = $0.00
```

## 10. Qué queda fuera de este fichero y por qué

1. **La escala autonómica y la columna «cuota íntegra» del cuadro del BOE** no se prueban aquí: el
   art. 4.Uno.aa) es una deducción de cuantía fija en la cuota íntegra autonómica y no contiene
   tramos de base. La escala de la Comunitat Valenciana (art. 2) es el ticket W2-CV-01, con
   `test_valencia_scale_oracle.catala_en.md`.
2. **La cadena de excepciones.** La `catala-metadata` congelada no publica ningún `label` ni
   `exception`: el scope es una sola definición. La única prelación del precepto —la
   incompatibilidad del párrafo segundo con las letras a), b) y c) «para el mismo descendiente o
   asimilado»— la resuelve el contribuyente antes de llamar al scope (ADR 004 §2), y lo único que el
   scope puede garantizar es que el incremento se publica **aparte** de la cuantía fija, que es lo que
   aseveran todos los casos.
3. **El cumplimiento de los hechos** (que el municipio sea beneficiario del Fondo en el ejercicio del
   devengo o en el anterior, y que la residencia sea habitual en el sentido de la normativa estatal)
   llega resuelto en dos `boolean` y el módulo no puede comprobarlo (ADR 003 §4.2). La referencia
   temporal de dos ejercicios del art. 4.Sexto es del llamador.
4. **El orden de la lista de descendientes** es precondición del llamador (§1.7). Una lista desordenada
   cambia el reparto y no es un supuesto regulado: no se prueba, y el contrato no tiene forma de
   verificarla.
5. **Sin fronteras de fecha y sin umbrales en dinero:** `boundary_thresholds` está vacío y ninguna
   entrada es una fecha, así que las clases `boundary_dates` y las clases de lista no declaradas en el
   ticket no aplican. Las fronteras que se cubren son las del número de personas (§5: `0` a `5`) y las
   del reparto (§6, §7 y §8: `1`, `2`, `3`, `4`, `5`, `7`, `9`, `16` y `0`).
6. **Los recuentos `7`, `9` y `16`** de §7 son sondas sintéticas del redondeo único y del empate al
   medio céntimo, no hogares realistas: están dentro del dominio del contrato (precondición `>= 1`) y
   son los únicos divisores pequeños que separan las dos lecturas del redondeo.
