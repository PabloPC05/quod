> Using Galicia_assistance_and_internet_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-GA-06 Deducción por ayuda de terceras personas a mayores con discapacidad (art. 5.Seis) y deducción por nuevas tecnologías (art. 5.Ocho)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (BOE-A-2011-18161, commit
`0cf377100bb14930bea220ecc7128940ffb15f5a`), artículo 5, apartados **Seis** (líneas 351-359) y
**Ocho** (líneas 379-389). La interfaz que se prueba es la `catala-metadata` congelada por el
Planner en `docs/wave2_backlog/galicia.json`, con huella
`05a1e6bb361c9611eaf5c7f4d327d01af7790c6b2399e3f7b7ed2608a32b54a9`.

## 0. Texto de los dos apartados (cita literal)

**Seis. Deducción por sujetos pasivos discapacitados, de edad igual o superior a sesenta y cinco
años, que precisen ayuda de terceras personas.**

Los contribuyentes de edad igual o superior a sesenta y cinco años afectados por un grado de
discapacidad igual o superior al 65 % y que precisen ayuda de terceras personas podrán deducir de la
cuota íntegra autonómica el 10 % de las cantidades satisfechas a los terceros, con un límite máximo
de 600 euros, siempre que:

a) La base imponible total menos los mínimos personal y familiar a efectos del IRPF no exceda de
22.000 euros en tributación individual o de 31.000 euros en tributación conjunta.

b) Se acredite la necesidad de la ayuda de terceras personas.

c) El contribuyente no sea usuario de residencias públicas o concertadas de la Comunidad Autónoma
de Galicia.

**Ocho. Deducción por gastos dirigidos al uso de nuevas tecnologías en los hogares gallegos.**

Los contribuyentes que durante el ejercicio accedan a internet mediante la contratación de líneas de
alta velocidad podrán deducir de la cuota íntegra autonómica el 30% de las cantidades satisfechas en
concepto de cuota de alta y cuotas mensuales, con un límite máximo de 100 euros y según los
requisitos siguientes:

a) Solo podrá aplicarse en el ejercicio en que se suscribe el contrato de conexión a líneas de alta
velocidad.

b) La línea de alta velocidad contratada estará destinada al uso exclusivo del hogar y no estará
vinculada al ejercicio de cualquier actividad empresarial o profesional.

c) No resultará de aplicación si el contrato de conexión supone simplemente un cambio de compañía
prestadora del servicio y el contrato con la compañía anterior se realizó en otro ejercicio. Tampoco
resultará de aplicación cuando se contrate la conexión a una línea de alta velocidad y el
contribuyente mantenga, al mismo tiempo, otras líneas contratadas en ejercicios anteriores.

d) El límite máximo de la deducción se aplica respecto a todas las cantidades satisfechas durante el
ejercicio, ya correspondan a un solo contrato de conexión, ya a varios que se mantengan
simultáneamente.

## 1. Convenciones con las que se fijan los valores esperados

1. **Un solo producto sobre la base y un solo redondeo** (ADR 003 §3.c.1 y §3.d.1, y `rounding_notes`
   del ticket): el porcentaje (10 % y 30 %) se expresa como coeficiente `decimal` y se aplica con un
   único producto sobre la base; la conversión a `money` es final y el tope se aplica después con
   `Money.min`. Los casos están elegidos para que el producto sea exacto al céntimo salvo los que se
   marcan expresamente como prueba de redondeo (§2.5).
2. **Tope de `$600.00` (art. 5.Seis)** → `min(10 % × base, $600.00)`; **tope de `$100.00`
   (art. 5.Ocho)** → `min(30 % × base, $100.00)`. El texto dice «límite máximo», de modo que el
   importe en el tope exacto es `$600.00` / `$100.00`, y el tope solo recorta por encima.
3. **«no exceda de 22.000 euros en tributación individual o de 31.000 euros en tributación
   conjunta»** → `<= $22,000.00` en `Individual` y `<= $31,000.00` en `Joint` (ADR 003 §1.1, fila
   «no supere / no exceda»): **22.000,00 € cumple** y 22.000,01 € no; **31.000,00 € cumple** en
   conjunta y 31.000,01 € no. Los dos umbrales son **excluyentes por modalidad**: el de la conjunta
   no se extiende a la individual (31.000,00 € en individual no da derecho).
4. **«edad igual o superior a sesenta y cinco años»** → `completed_age >= 65` (ADR 003 §1.1 y
   ADR 002), con la edad cumplida a la fecha de devengo del art. 61.3.ª y con el aniversario del 29
   de febrero recortado al 28 de febrero en años no bisiestos
   (`src/core/fiscal_types.catala_en.md` §2): quien cumple 65 años el día del devengo sí tiene
   derecho y quien tiene 64 no.
5. **«grado de discapacidad igual o superior al 65 %»** → `Fiscal_types.DisabilityLevel.AtLeast65`.
   La frontera del 65 % se cruza entre `Between33And65` (grado inferior al 65 %) y `AtLeast65`
   (grado igual o superior al 65 %), que es exactamente la que fija el texto: un grado del 65 %
   queda del lado que da derecho. El grado llega ya resuelto por el llamador y el módulo no lo
   recalcula (ADR 003 §4.2).
6. **Requisito b) del art. 5.Seis**: «se acredite la necesidad de la ayuda de terceras personas» es
   un hecho acreditado y entra como `requires_assistance_or_reduced_mobility` (término del glosario,
   `docs/GLOSSARY.md` línea 42, que agrupa «ayuda de terceras personas / movilidad reducida»): el
   booleano significa «el requisito está acreditado». No es una condición que el módulo pueda
   deducir de otro dato.
7. **Exclusión del art. 5.Seis.c)**: «no sea usuario de residencias públicas o concertadas de la
   Comunidad Autónoma de Galicia». Es una exclusión del derecho, no una minoración: con el booleano
   a `true` el importe es `$0.00` aunque el resto de requisitos se cumpla.
8. **Art. 5.Ocho.c) son dos supuestos con una sola entrada** (nota del backlog): «simplemente un
   cambio de compañía» con contrato anterior en otro ejercicio y «mantener otras líneas contratadas
   en ejercicios anteriores» comparten `provider_change_or_previous_lines`. Los dos son excluyentes
   y el booleano significa «concurre alguno de los dos», que es lo que el llamador resuelve. Los
   casos de §11 lo prueban con el booleano a `true` y el resto de requisitos cumplidos.
9. **Art. 5.Ocho.d)**: el límite de `$100.00` es **único para todas las cantidades del ejercicio**,
   con uno o varios contratos simultáneos. Por eso la base es la suma de todas las cantidades
   satisfechas y el tope se aplica una sola vez (§10.3: dos contratos de 125,00 € dan 75,00 € y no
   2 × 37,50 € ni 2 × 100,00 €).
10. **Cadena de excepciones: no hay ninguna.** Ninguno de los dos apartados hace prevalecer un
    supuesto sobre otro: los requisitos son **copulativos** (`siempre que` + letras a) a c)),
    de modo que la deducción se aplica solo si concurren todos y, si falla uno, el importe es
    `$0.00`. Lo que el texto llama exclusión (art. 5.Seis.c y art. 5.Ocho.c) es un requisito más,
    no una prelación. La prueba de que el modelo no se inventa una cadena es el conjunto de casos de
    requisito fallido de §6 y §11: cada uno falla **en solitario**, con el resto cumplido, y el
    resultado baja a `$0.00`.
11. **Sin escala autonómica en este ticket.** Los dos apartados son «porcentaje × importe con tope»:
    no hay tramos que probar ni columna «Cuota íntegra» del BOE que contrastar. La comprobación de
    los tramos del art. 4 y de su columna de cuota es del ticket `W2-GA-01`
    (`test_galicia_scale_oracle.catala_en.md`).
12. **`negative_money` solo en las dos bases de la deducción (§12).** El ticket no declara esa clase
    de entrada y los importes de entrada son cantidades satisfechas a terceros, cantidades
    satisfechas a un operador y una base imponible ya practicada: un importe negativo en ellos es un
    dato fuera de dominio (ADR 003 §4.4), no un supuesto regulado. La §12 fija el resultado del
    modelo para esas dos bases negativas —`$0.00`, nunca un importe que reste de la cuota— porque el
    importe de una deducción en cuota no puede ser negativo (ADR 003 §4.1). La base imponible de la
    letra a) del art. 5.Seis se sigue probando solo en positivo.

## 2. Aritmética a mano de los dos apartados

| Apartado | Fórmula | Tope |
| :--- | :--- | ---: |
| 5.Seis | `min(10 % × cantidades satisfechas a terceros, tope)` | `$600.00` |
| 5.Ocho | `min(30 % × (cuota de alta + cuotas mensuales), tope)` | `$100.00` |

### 2.1 Tope de `$600.00` (art. 5.Seis, 10 %)

La base que agota el tope es `600 ÷ 0,10 = 6.000,00` €, que **sí** es un importe en céntimos: el
punto `u` es alcanzable exactamente y los tres puntos de frontera existen sin aproximaciones.

| Punto | Base | Producto | Importe |
| :--- | ---: | ---: | ---: |
| u − 0,01 | `$5,999.90` | 5.999,90 × 10 % = 599,99 | `$599.99` |
| u (por redondeo) | `$5,999.95` | 5.999,95 × 10 % = 599,995 → 600,00 | `$600.00` |
| u | `$6,000.00` | 6.000,00 × 10 % = 600,00 | `$600.00` |
| u + 0,01 | `$6,000.10` | 6.000,10 × 10 % = 600,01 → el tope lo devuelve | `$600.00` |
| tope mordiendo | `$10,000.00` | 10.000,00 × 10 % = 1.000,00 | `$600.00` |

### 2.2 Umbrales de base del art. 5.Seis.a)

| Modalidad | Umbral | u − 0,01 | u | u + 0,01 |
| :--- | ---: | :--- | :--- | :--- |
| Individual | `$22,000.00` | 21.999,99 → aplica | 22.000,00 → aplica | 22.000,01 → no aplica |
| Conjunta | `$31,000.00` | 30.999,99 → aplica | 31.000,00 → aplica | 31.000,01 → no aplica |

Con base `$1,000.00` la deducción cuando aplica es `1.000,00 × 10 % = 100,00` y cuando no aplica es
`$0.00`. Los dos cruces que prueban que los umbrales son excluyentes: **31.000,00 € en individual no
da derecho** (el umbral de la conjunta no se extiende) y **22.000,01 € en conjunta sí** (supera el de
la individual y no el de la conjunta).

### 2.3 Edad del art. 5.Seis y grado del 65 %

Con devengo el 31 de diciembre de 2026:

| Nacimiento | Edad cumplida | ¿≥ 65? |
| :--- | ---: | :--- |
| `\|1960-02-29\|` con devengo `\|2026-02-28\|` | 66 (aniversario recortado al 28 de febrero) | sí |
| `\|1961-01-01\|` | 65 | sí (u) |
| `\|1961-12-31\|` con devengo `\|2026-12-31\|` | 65 (el aniversario cae el mismo día del devengo) | sí |
| `\|1961-12-31\|` con devengo `\|2026-12-30\|` | 64 (el aniversario aún no llegó) | no |
| `\|1962-01-01\|` | 64 | no (u − 1) |

| Grado | Constructor | ¿≥ 65 %? |
| :--- | :--- | :--- |
| Sin discapacidad | `None` | no |
| Entre el 33 % y el 65 % | `Between33And65` | no (u − 1 de la escala) |
| Igual o superior al 65 % | `AtLeast65` | sí (u) |

### 2.4 Tope de `$100.00` (art. 5.Ocho, 30 %)

La base que agota el tope es `100 ÷ 0,30 = 333,3333…` €, que **no** es un importe en céntimos: el
punto `u` exacto es inalcanzable y por eso hay tres casos alrededor del tope.

| Punto | Base | Producto | Importe |
| :--- | ---: | ---: | ---: |
| u − 0,01 | `$333.30` | 333,30 × 30 % = 99,99 | `$99.99` |
| más próximo por debajo | `$333.33` | 333,33 × 30 % = 99,999 → 100,00 | `$100.00` |
| más próximo por encima | `$333.34` | 333,34 × 30 % = 100,002 → 100,00 (el tope no llega a morder) | `$100.00` |
| u + 0,01 | `$333.35` | 333,35 × 30 % = 100,005 → 100,01 → el tope lo devuelve | `$100.00` |
| tope mordiendo | `$1,000.00` | 1.000,00 × 30 % = 300,00 | `$100.00` |

### 2.5 Redondeo al céntimo (ADR 003 §3.d.1: se redondea, no se trunca)

| Caso | Operación | Exacto | Importe |
| :--- | :--- | ---: | ---: |
| 5.Seis | 1.234,55 × 10 % | 123,455 | `$123.46` (mitad hacia arriba) |
| 5.Seis | 1.234,54 × 10 % | 123,454 | `$123.45` |
| 5.Ocho | 150,05 × 30 % | 45,015 | `$45.02` (mitad hacia arriba) |
| 5.Ocho | 150,01 × 30 % | 45,003 | `$45.00` |

## 3. Art. 5.Seis — tope de `$600.00` en el 10 %

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Cap_600_Under:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Cap_600_Under:
  # u - 0,01 del tope: 5.999,90 x 10 % = 599,99, por debajo de los 600.
  definition result.taxpayer_birth_date equals |1955-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $5,999.90
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $599.99
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Cap_600_Rounding:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Cap_600_Rounding:
  # 5.999,95 x 10 % = 599,995: redondeo al céntimo más próximo (mitad hacia
  # arriba) da 600,00, de modo que el importe coincide con el tope sin que el
  # tope llegue a recortar nada.
  definition result.taxpayer_birth_date equals |1955-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $5,999.95
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Cap_600_At:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Cap_600_At:
  # u del tope: 6.000,00 x 10 % = 600,00 exactos.
  definition result.taxpayer_birth_date equals |1955-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $6,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Cap_600_Over:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Cap_600_Over:
  # u + 0,01 del tope: el producto sin tope sería $600.01 (6.000,10 x 10 %) y
  # el límite máximo lo devuelve a 600,00.
  definition result.taxpayer_birth_date equals |1955-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $6,000.10
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Cap_600_Bites:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Cap_600_Bites:
  # Tope mordiendo: 10.000,00 x 10 % = 1.000,00, que el límite deja en 600,00.
  definition result.taxpayer_birth_date equals |1955-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $10,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $600.00
```

## 4. Art. 5.Seis — redondeo único del producto

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Rounding_Half_Up:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Rounding_Half_Up:
  # 1.234,55 x 10 % = 123,455: mitad exacta, se redondea alejándose de cero
  # (ADR 003 §3.d.1), así que el importe es 123,46.
  definition result.taxpayer_birth_date equals |1955-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $1,234.55
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $123.46
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Rounding_Half_Down:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Rounding_Half_Down:
  # 1.234,54 x 10 % = 123,454: no es truncamiento (123,45 sale igual, pero por
  # redondeo, no por corte de la tercera cifra).
  definition result.taxpayer_birth_date equals |1955-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $1,234.54
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $123.45
```

## 5. Art. 5.Seis.a) — umbral de `$22,000.00` en tributación individual

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Individual_Limit_Under:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Individual_Limit_Under:
  # u - 0,01 del umbral de 22.000 (individual): 21.999,99 no excede, así que
  # aplica el 10 % de 1.000,00 = 100,00.
  definition result.taxpayer_birth_date equals |1955-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $1,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $21,999.99
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Individual_Limit_At:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Individual_Limit_At:
  # u del umbral de 22.000: «no exceda de» es <= (ADR 003 §1.1). 22.000,00
  # cumple.
  definition result.taxpayer_birth_date equals |1955-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $1,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Individual_Limit_Over:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Individual_Limit_Over:
  # u + 0,01 del umbral de 22.000: 22.000,01 excede y el requisito a) no se
  # cumple, así que no hay deducción aunque la base sea la misma.
  definition result.taxpayer_birth_date equals |1955-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $1,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.01
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Individual_No_Joint_Extension:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Individual_No_Joint_Extension:
  # 31.000,00 € en tributación individual: el umbral de la conjunta NO se
  # extiende a la individual, así que no hay deducción.
  definition result.taxpayer_birth_date equals |1955-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $1,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $0.00
```

## 6. Art. 5.Seis.a) — umbral de `$31,000.00` en tributación conjunta

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Joint_Above_Individual_Limit:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Joint_Above_Individual_Limit:
  # 22.000,01 en conjunta: por encima del umbral individual y por debajo del de
  # la conjunta, así que sí aplica. Es el caso que prueba que la rama usa el
  # umbral de 31.000 cuando filing_mode es Joint.
  definition result.taxpayer_birth_date equals |1955-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $1,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.01
  definition result.filing_mode equals Joint
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Joint_Limit_Under:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Joint_Limit_Under:
  # u - 0,01 del umbral de 31.000: 30.999,99 no excede.
  # 1.000,00 x 10 % = 100,00.
  definition result.taxpayer_birth_date equals |1955-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $1,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $30,999.99
  definition result.filing_mode equals Joint
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Joint_Limit_At:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Joint_Limit_At:
  # u del umbral de 31.000: 31.000,00 cumple el «no exceda de».
  definition result.taxpayer_birth_date equals |1955-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $1,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.00
  definition result.filing_mode equals Joint
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Joint_Limit_Over:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Joint_Limit_Over:
  # u + 0,01 del umbral de 31.000: 31.000,01 excede y no hay deducción.
  definition result.taxpayer_birth_date equals |1955-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $1,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.01
  definition result.filing_mode equals Joint
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $0.00
```

## 7. Art. 5.Seis — edad de 65 años a la fecha de devengo

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Age_At_65:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Age_At_65:
  # u de la edad: nacido el 31-12-1961, el devengo es el 31-12-2026, día del
  # aniversario: 65 años cumplidos. «igual o superior a sesenta y cinco» cumple.
  # 5.000,00 x 10 % = 500,00.
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $5,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Age_Over_65:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Age_Over_65:
  # Por encima del umbral: nacido el 01-01-1961, 65 años cumplidos el
  # 01-01-2026. 5.000,00 x 10 % = 500,00.
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $5,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Age_Under_65:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Age_Under_65:
  # u - 1 de la edad: nacido el 01-01-1962, 64 años cumplidos el 01-01-2026.
  # No alcanza los 65 y no hay deducción aunque el resto se cumpla.
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $5,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Age_Anniversary_Not_Reached:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Age_Anniversary_Not_Reached:
  # Nacido el 31-12-1961 con devengo el 30-12-2026: el aniversario de los 65 no
  # ha llegado, la edad cumplida es 64 y no hay deducción. Es el mismo nacimiento
  # que el caso anterior con un día menos de devengo.
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-30|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $5,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Age_Leap_Day_Anniversary:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Age_Leap_Day_Anniversary:
  # Nacido el 29-02-1960 con devengo el 28-02-2026 (2026 no es bisiesto): el
  # aniversario se recorta al 28 de febrero, la edad cumplida es 66 y sí hay
  # deducción. 5.000,00 x 10 % = 500,00.
  definition result.taxpayer_birth_date equals |1960-02-29|
  definition result.accrual_date equals |2026-02-28|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $5,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $500.00
```

## 8. Art. 5.Seis — grado de discapacidad del 65 %

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Disability_Between_33_And_65:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Disability_Between_33_And_65:
  # u - 1 del grado: un grado entre el 33 % y el 65 % no alcanza el 65 % que
  # exige el artículo, así que no hay deducción.
  definition result.taxpayer_birth_date equals |1955-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals Between33And65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $5,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Disability_None:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Disability_None:
  # Sin discapacidad acreditada no hay derecho: $0.00 con todo lo demás igual.
  definition result.taxpayer_birth_date equals |1955-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $5,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $0.00
```

## 9. Art. 5.Seis.b) y c) — requisitos de ayuda acreditada y de residencia

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Assistance_Not_Credited:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Assistance_Not_Credited:
  # Requisito b) fallido en solitario: no se acredita la necesidad de la ayuda
  # de terceras personas, con edad, grado, base y umbral cumplidos. $0.00.
  definition result.taxpayer_birth_date equals |1955-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals false
  definition result.third_party_assistance_deduction_base equals $5,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Public_Residence_User:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Public_Residence_User:
  # Exclusión de la letra c) en solitario: es usuario de una residencia pública
  # o concertada de Galicia, así que no hay deducción aunque el gasto exista.
  definition result.taxpayer_birth_date equals |1955-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $5,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals true
  assertion result.disabled_senior_assistance_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Seis_Zero_Base:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Seis_Zero_Base:
  # Clase de entrada zero_divisor: la base de la deducción en su valor cero.
  # 0,00 x 10 % = 0,00 y el tope no actúa. No hay cantidad satisfecha a
  # terceros, así que no hay importe que deducir.
  definition result.taxpayer_birth_date equals |1955-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals $0.00
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $0.00
```

## 10. Art. 5.Ocho — tope de `$100.00` en el 30 %

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Cap_100_Under:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Cap_100_Under:
  # u - 0,01 del tope: 333,30 x 30 % = 99,99, por debajo de los 100.
  definition result.internet_deduction_base equals $333.30
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals false
  assertion result.high_speed_internet_deduction = $99.99
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Cap_100_Rounding_Below:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Cap_100_Rounding_Below:
  # El tope exacto exigiría una base de 333,3333… €, imposible en céntimos. El
  # punto más próximo por debajo es 333,33 x 30 % = 99,999, que redondea a
  # 100,00: el importe coincide con el tope sin que el tope recorte nada.
  definition result.internet_deduction_base equals $333.33
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals false
  assertion result.high_speed_internet_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Cap_100_Rounding_Above:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Cap_100_Rounding_Above:
  # El punto más próximo por encima: 333,34 x 30 % = 100,002, que redondea a
  # 100,00 antes de comparar con el tope. El tope tampoco recorta aquí.
  definition result.internet_deduction_base equals $333.34
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals false
  assertion result.high_speed_internet_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Cap_100_Over:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Cap_100_Over:
  # u + 0,01 del tope: el producto sin tope sería $100.01 (333,35 x 30 % =
  # 100,005, que redondea a 100,01) y el límite máximo lo devuelve a 100,00. Es
  # la base más pequeña con la que el tope muerde.
  definition result.internet_deduction_base equals $333.35
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals false
  assertion result.high_speed_internet_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Cap_100_Bites:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Cap_100_Bites:
  # Tope mordiendo: 1.000,00 x 30 % = 300,00, que el límite deja en 100,00.
  definition result.internet_deduction_base equals $1,000.00
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals false
  assertion result.high_speed_internet_deduction = $100.00
```

## 11. Art. 5.Ocho — redondeo, límite único del ejercicio y requisitos

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Rounding_Half_Up:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Rounding_Half_Up:
  # 150,05 x 30 % = 45,015: mitad exacta, se redondea alejándose de cero
  # (ADR 003 §3.d.1), así que el importe es 45,02 y no 45,01.
  definition result.internet_deduction_base equals $150.05
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals false
  assertion result.high_speed_internet_deduction = $45.02
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Rounding_Truncation_Would_Differ:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Rounding_Truncation_Would_Differ:
  # 150,01 x 30 % = 45,003: trunca y redondeo coinciden (45,00), y así se fija
  # que el redondeo no altera los importes por debajo del medio céntimo.
  definition result.internet_deduction_base equals $150.01
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals false
  assertion result.high_speed_internet_deduction = $45.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Single_Limit_Multiple_Contracts:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Single_Limit_Multiple_Contracts:
  # Art. 5.Ocho.d): el límite es único para todas las cantidades del ejercicio.
  # Dos contratos de 125,00 € dan una base de 250,00 y 250,00 x 30 % = 75,00,
  # que se compara con los 100,00 una sola vez (no dos topes de 100).
  definition result.internet_deduction_base equals $250.00
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals false
  assertion result.high_speed_internet_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Contract_Not_Subscribed_In_Period:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Contract_Not_Subscribed_In_Period:
  # Requisito a) fallido en solitario: el contrato no se suscribió en el
  # ejercicio, así que no hay deducción aunque el gasto exista.
  definition result.internet_deduction_base equals $333.30
  definition result.contract_subscribed_in_period equals false
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals false
  assertion result.high_speed_internet_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Not_Sole_Household_Use:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Not_Sole_Household_Use:
  # Requisito b) fallido en solitario: la línea no está destinada al uso
  # exclusivo del hogar (está vinculada a una actividad económica).
  definition result.internet_deduction_base equals $333.30
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals false
  definition result.provider_change_or_previous_lines equals false
  assertion result.high_speed_internet_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Provider_Change_Or_Previous_Lines:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Provider_Change_Or_Previous_Lines:
  # Requisito c) fallido en solitario: es un simple cambio de compañía o se
  # mantienen otras líneas contratadas en ejercicios anteriores. Es el caso que
  # ejercita la entrada que agrupa los dos supuestos del precepto.
  definition result.internet_deduction_base equals $333.30
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals true
  assertion result.high_speed_internet_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Zero_Base:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_Oracle_Galicia_W2GA06_Art5Ocho_Zero_Base:
  # Clase de entrada zero_divisor: la base de la deducción en su valor cero.
  # 0,00 x 30 % = 0,00 y el tope no actúa. No hay gasto, así que no hay importe
  # que deducir.
  definition result.internet_deduction_base equals $0.00
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals false
  assertion result.high_speed_internet_deduction = $0.00
```

## 12. Saneamiento de la tanda 2B — la base negativa y el tope positivo

Los dos apartados aplican «un porcentaje de las cantidades satisfechas» con un tope en euros. Un
importe satisfecho negativo no es un supuesto que la ley regule —los arts. 5.Seis y 5.Ocho cuentan un
gasto—, de modo que el dato negativo es la clase de entrada `negative_money` fuera de dominio
(ADR 003 §4.4). Lo que el modelo no puede hacer es devolver una deducción negativa: restaría euros de
la cuota íntegra autonómica en lugar de minorarla, y una base negativa vencería al tope positivo del
artículo si el recorte solo tuviera cota superior.

Aritmética a mano, sin ejecutar el módulo:

- Art. 5.Seis, 10 % de `-$1,234.56` = `-123,456` → `-123,46` al céntimo; con el tope de `$600.00` el
  mínimo sigue siendo negativo y el suelo en `0` lo devuelve a `$0.00`.
- Art. 5.Seis, 10 % de `-$6,000.00` = `-600,00`, que es justo el tope con el signo cambiado; el
  resultado es `$0.00` y no `-$600.00`.
- Art. 5.Ocho, 30 % de `-$250.00` = `-75,00` con el tope de `$100.00`; resultado `$0.00`.
- Art. 5.Ocho, 30 % de `-$333.33` = `-99,999` → `-100,00`, el tope con el signo cambiado; resultado
  `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Art5Seis_Negative_Base:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_Art5Seis_Negative_Base:
  definition result.taxpayer_birth_date equals |1958-02-28|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals -$1,234.56
  definition result.tax_base_minus_personal_and_family_allowance equals $21,999.99
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $0.00

#[test]
declaration scope Test_Oracle_Galicia_Art5Seis_Negative_Base_At_The_Cap:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_Art5Seis_Negative_Base_At_The_Cap:
  definition result.taxpayer_birth_date equals |1958-02-28|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals -$6,000.00
  definition result.tax_base_minus_personal_and_family_allowance equals $21,999.99
  definition result.filing_mode equals Individual
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $0.00

#[test]
declaration scope Test_Oracle_Galicia_Art5Seis_Negative_Base_Joint_Filing:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaDisabledSeniorAssistanceDeduction
scope Test_Oracle_Galicia_Art5Seis_Negative_Base_Joint_Filing:
  # La modalidad conjunta decide el tope de la letra a) (31.000), no el signo de la base: 0,00.
  definition result.taxpayer_birth_date equals |1958-02-28|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.requires_assistance_or_reduced_mobility equals true
  definition result.third_party_assistance_deduction_base equals -$1,234.56
  definition result.tax_base_minus_personal_and_family_allowance equals $30,999.99
  definition result.filing_mode equals Joint
  definition result.public_or_concerted_residence_user equals false
  assertion result.disabled_senior_assistance_deduction = $0.00

#[test]
declaration scope Test_Oracle_Galicia_Art5Ocho_Negative_Base:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_Oracle_Galicia_Art5Ocho_Negative_Base:
  definition result.internet_deduction_base equals -$250.00
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals false
  assertion result.high_speed_internet_deduction = $0.00

#[test]
declaration scope Test_Oracle_Galicia_Art5Ocho_Negative_Base_At_The_Cap:
  output result scope Galicia_assistance_and_internet_deductions.GaliciaHighSpeedInternetDeduction
scope Test_Oracle_Galicia_Art5Ocho_Negative_Base_At_The_Cap:
  definition result.internet_deduction_base equals -$333.33
  definition result.contract_subscribed_in_period equals true
  definition result.line_for_sole_household_use equals true
  definition result.provider_change_or_previous_lines equals false
  assertion result.high_speed_internet_deduction = $0.00
```

## 13. Resumen de cobertura

| Umbral del backlog | Artículo | Casos de frontera | Clase de entrada |
| :--- | :--- | :--- | :--- |
| `$22,000.00` | 5.Seis.a) individual | §5: u − 0,01, u, u + 0,01 y el cruce con 31.000 en individual | — |
| `$31,000.00` | 5.Seis.a) conjunta | §6: u − 0,01, u, u + 0,01 y el cruce de 22.000,01 en conjunta | — |
| `$600.00` | 5.Seis, límite máximo | §3: u − 0,01, redondeo, u, u + 0,01 y tope mordiendo | — |
| `$100.00` | 5.Ocho, límite máximo | §10: u − 0,01, los dos puntos por redondeo, u + 0,01 y tope mordiendo | — |
| `65 años` | 5.Seis | §7: 65 cumplidos el día del devengo, 64 por un día, 64 por un año y el 29 de febrero | `boundary_dates` |
| `65 %` | 5.Seis | §8: `Between33And65` frente a `AtLeast65` | — |

Las dos clases de entrada del ticket quedan cubiertas: `zero_divisor` con las dos bases a `$0.00`
(§9 y §11, último caso de cada apartado) y `boundary_dates` con el devengo `|2026-12-31|` (fin de
mes), el `|2026-12-30|` del aniversario no alcanzado y el nacimiento del `|1960-02-29|` con devengo
del `|2026-02-28|` (§7).
