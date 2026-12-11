> Using CastileAndLeon_disability_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-CL-08 Deducción por discapacidad del contribuyente (art. 6)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado de
Castilla y León y no procede de ninguna ejecución del módulo (`AGENTS.md` §5.2). No se ha leído el
módulo del Coder ni sus tests: si un caso falla, el hallazgo es que la implementación (o la
`catala-metadata` congelada) no reproduce el BOE, y se escala con el cierre JSON del ticket sin
tocar el caso.

Norma fijada: `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md` (BOCL-h-2013-90254, commit
`fc8b325b6bc25f43f1be19f97fd7af0dec512274`), artículos **6** (líneas 296-302), **10.1** (línea 474)
y **10.2.c)** (línea 482). La interfaz que se prueba es la `catala-metadata` congelada por el Planner
en `docs/wave2_backlog/castilla_y_leon.json`, con huella
`66d72fd5d44b604ddb67c29f159aecef92c490cb4f45de5200c790a7aa5885dd`.

El `scope` modelado es uno solo, `CastileAndLeonDisabilityDeduction`, con siete entradas acreditadas
por el llamador y una salida (`disability_deduction`). **Este ticket no lleva escala autonómica:** el
art. 6 no grava ninguna base, concede dos cuantías fijas, así que no hay tramos que probar en sus
límites ni columna «cuota íntegra» que cerrar; ese punto de la chuleta se sustituye por la
comprobación de las fronteras de la **edad** y del **grado** (§7 y §8) y por la del **límite de
renta** del art. 10.1 (§9 y §10).

## 0. Texto fijado (cita literal)

### deduccion_discapacidad — `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md` líneas 296–302

```text
###### Artículo 6. Deducción por discapacidad.

Los contribuyentes que estén afectados por un grado de discapacidad y no sean usuarios de residencias públicas o concertadas de la Comunidad podrán deducirse:

a) 300 euros, si tienen menos de 65 años de edad y su grado de discapacidad es igual o superior al 65 % o, si tienen una edad igual o superior a 65 años, su grado de discapacidad es igual o superior al 33 %.

b) La deducción de la letra anterior será de 656 euros cuando, si tienen una edad igual o superior a 65 años, su grado de discapacidad es igual o superior al 65 %.
```

### limite_de_renta — `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md` líneas 474–474

```text
1\. Las deducciones reguladas en este capítulo, salvo las previstas en los artículos 3, 4, artículo 7 (apartado 2 y 3), artículo 8 y artículo 9 [letras f) y g)], no serán de aplicación a los contribuyentes cuya base imponible total, menos el mínimo personal y familiar, supere la cuantía de 18.900 euros en tributación individual o 31.500 euros en el caso de tributación conjunta.
```

### baremo_discapacidad — `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md` líneas 482–482

```text
c) El grado de discapacidad será el determinado conforme al baremo al que se refiere el artículo 148 del texto refundido de la Ley General de la Seguridad Social, aprobado por el Decreto Legislativo 1/1994, de 20 de junio o normativa que la sustituya. Igualmente, se considerará acreditado un grado de discapacidad igual o superior al 65 por 100 cuando se trate de discapacitados cuya incapacidad sea declarada judicialmente, aunque no se alcance dicho grado.
```

## 1. Convenciones con las que se fijan los valores esperados

1. **Art. 6 es una de las deducciones sujetas al límite de renta del art. 10.1.** La lista de
   excepciones del art. 10.1 es cerrada —«salvo las previstas en los artículos 3, 4, artículo 7
   (apartado 2 y 3), artículo 8 y artículo 9 [letras f) y g)]»— y **no menciona el art. 6**. Es la
   diferencia con el ticket hermano W2-CL-03 (art. 3, exento); aquí el límite se aplica y los casos
   de §9 y §10 lo prueban en sus dos ramas.
2. **«supere la cuantía de U» → `> U`, no `>= U`** (ADR 003 §1.1, fila «superior a U / exceda de U /
   más de U»). El límite se incumple cuando la magnitud **excede** el umbral, de modo que el valor
   exacto del umbral **conserva** la deducción y es `u + 0,01` el que la pierde. Es la frontera al
   revés que la del art. 6.2 de Andalucía («no sea superior a») y por eso se prueba con los tres
   puntos: `u − 0,01`, `u` y `u + 0,01`.
3. **La magnitud limitada es `general_tax_base + savings_tax_base − state_personal_and_family_allowance`.**
   El texto dice «base imponible total, menos el mínimo personal y familiar»: la base imponible total
   es la suma de la general y la del ahorro (arts. 44 a 49 LIRPF, W1-13) y el mínimo personal y
   familiar es el de los arts. 57 a 60 LIRPF, que es exactamente la suma de los cuatro mínimos que
   publica `Minimo_personal.TotalPersonalAndFamilyAllowance` como
   `state_personal_and_family_allowance` (`src/lirpf/2026/minimo_personal.catala_en.md`, art. 56.3:
   «el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y
   discapacidad»). La suma es algebraica: una base negativa compensa a la otra y un mínimo mayor que
   las bases deja la magnitud en negativo (§11).
4. **«tengan menos de 65 años de edad» → `completed_age < 65`; «una edad igual o superior a 65 años»
   → `completed_age >= 65`** (ADR 002 y ADR 003 §1.1 y §1.3), con la edad cumplida a la fecha de
   devengo (art. 61.3.ª LIRPF, `Fiscal_types.CompletedAge`). El 65 es el valor exacto del umbral y se
   prueba en 64, 65 y 66 años (§7).
5. **Los porcentajes del art. 6 son fronteras de enumeración, no de importe.** `Fiscal_types.DisabilityLevel`
   no lleva el grado numérico: `None` es la ausencia de grado acreditado, `Between33And65` es el
   grado «igual o superior al 33 %» y `AtLeast65` el «igual o superior al 65 %». El 33 % exacto se
   corresponde con `Between33And65` y el 65 % exacto con `AtLeast65`; no existe un «32,99 %» que
   probar. El art. 10.2.c) añade que la incapacidad declarada judicialmente **acredita** el 65 %
   aunque no se alcance: es un hecho del llamador que se entrega ya como `AtLeast65`, y ningún caso
   de este fichero puede distinguirlo de un grado baremado del 65 %.
6. **La letra b) sustituye a la letra a), no la incrementa.** «La deducción de la letra anterior
   **será de** 656 euros»: con 65 años o más y grado igual o superior al 65 % la deducción es
   656,00 y **no** 300,00 + 656,00 = 956,00 ni 300,00 (§6, casos 8 y 9).
7. **Las cuantías son fijas: 300,00 y 656,00 euros.** No hay porcentaje, producto, división ni
   prorrateo en el art. 6 (`rounding_notes` del ticket), así que no hay redondeo que probar: el
   importe no disminuye cuando las bases son pequeñas y con bases a cero la deducción sigue siendo
   el importe legal íntegro. El único suelo es el `$0` de la deducción (ADR 003 §4.1) y tampoco
   puede hacer falta, porque una cuantía fija nunca es negativa (§11).
8. **No hay cadena de excepciones entre `label` en este ticket.** El único orden de prelación del
   texto es el de las letras a) y b) del art. 6 (que §1.6 resuelve) y el art. 10.1, que no es una
   excepción entre dos deducciones sino un requisito de la propia deducción: se modela con el
   booleano `income_limit_met` que la `catala-metadata` congelada ya declara, no con un `Conflict`
   entre dos definiciones. Por eso no hay `label` que encadenar aquí y el caso 31 fija la
   prevalencia del límite sobre el importe legal.

### Fórmula cerrada que se contrasta

```text
grado     = taxpayer_disability_level
edad      = completed_age(taxpayer_birth_date, accrual_date)
base      = general_tax_base + savings_tax_base − state_personal_and_family_allowance
umbral    = 18.900,00  si filing_mode = Individual
            31.500,00  si filing_mode = Joint
limite    = base <= umbral
derecho   = (grado ≠ None) y (no public_or_concerted_residence_user) y limite
             y ( (edad < 65 y grado = AtLeast65) o (edad >= 65 y grado ∈ {Between33And65, AtLeast65}) )

disability_deduction = 656,00  si derecho y edad >= 65 y grado = AtLeast65        (art. 6.b)
                       300,00  si derecho y no se cumple la fila anterior          (art. 6.a)
                          0,00  en cualquier otro caso
```

## 2. Tabla de casos

La numeración es la que lleva el comentario de cada `#[test]`. «Base total − mínimo» es
`general_tax_base + savings_tax_base − state_personal_and_family_allowance`; salvo donde la fila
dice otra cosa, `general_tax_base = $10,000.00`, `savings_tax_base = $0.00` y el mínimo
`$5,550.00`, es decir 4.450,00 de magnitud depurada. La columna «Art.» es el precepto que concede
el importe y «—» marca que no hay derecho.

| # | Edad | Grado | Residencia | Base total − mínimo | Modo | Art. | Esperado |
| ---: | ---: | :--- | :--- | ---: | :--- | :--- | ---: |
| 1 | 76 | AtLeast65 | sí | 4.450,00 | Individual | chapeau | $0.00 |
| 2 | 76 | None | no | 4.450,00 | Individual | chapeau | $0.00 |
| 3 | 36 | AtLeast65 | no | 4.450,00 | Individual | 6.a) 1.º | $300.00 |
| 4 | 64 | AtLeast65 | no | 4.450,00 | Individual | 6.a) 1.º | $300.00 |
| 5 | 65 | Between33And65 | no | 4.450,00 | Individual | 6.a) 2.º | $300.00 |
| 6 | 76 | Between33And65 | no | 4.450,00 | Individual | 6.a) 2.º | $300.00 |
| 7 | 64 | Between33And65 | no | 4.450,00 | Individual | — | $0.00 |
| 8 | 65 | AtLeast65 | no | 4.450,00 | Individual | 6.b) | $656.00 |
| 9 | 76 | AtLeast65 | no | 4.450,00 | Individual | 6.b) | $656.00 |
| 10 | 64 | AtLeast65 | no | 4.450,00 | Individual | 6.a) 1.º | $300.00 |
| 11 | 66 | AtLeast65 | no | 4.450,00 | Individual | 6.b) | $656.00 |
| 12 | 38 | AtLeast65 | no | 4.450,00 | Individual | 6.a) 1.º | $300.00 |
| 13 | 66 | AtLeast65 | no | 4.450,00 | Individual | 6.b) | $656.00 |
| 14 | 65 | AtLeast65 | no | 4.450,00 | Individual | 6.b) | $656.00 |
| 15 | 76 | None | no | 4.450,00 | Individual | — | $0.00 |
| 16 | 76 | Between33And65 | no | 4.450,00 | Individual | 6.a) 2.º | $300.00 |
| 17 | 76 | AtLeast65 | no | 4.450,00 | Individual | 6.b) | $656.00 |
| 18 | 64 | Between33And65 | no | 4.450,00 | Individual | — | $0.00 |
| 19 | 36 | AtLeast65 | no | 18.899,99 | Individual | 6.a) 1.º | $300.00 |
| 20 | 36 | AtLeast65 | no | 18.900,00 | Individual | 6.a) 1.º | $300.00 |
| 21 | 36 | AtLeast65 | no | 18.900,01 | Individual | 10.1 | $0.00 |
| 22 | 36 | AtLeast65 | no | 18.900,00 (12.000,00 + 6.900,00) | Individual | 6.a) 1.º | $300.00 |
| 23 | 36 | AtLeast65 | no | 18.900,01 (12.000,00 + 6.900,01) | Individual | 10.1 | $0.00 |
| 24 | 76 | AtLeast65 | no | 31.499,99 | Joint | 6.b) | $656.00 |
| 25 | 76 | AtLeast65 | no | 31.500,00 | Joint | 6.b) | $656.00 |
| 26 | 76 | AtLeast65 | no | 31.500,01 | Joint | 10.1 | $0.00 |
| 27 | 76 | AtLeast65 | no | 25.000,00 | Joint | 6.b) | $656.00 |
| 28 | 76 | AtLeast65 | no | 25.000,00 | Individual | 10.1 | $0.00 |
| 29 | 36 | AtLeast65 | no | −7.000,00 | Individual | 6.a) 1.º | $300.00 |
| 30 | 36 | AtLeast65 | no | −40.000,00 | Individual | 6.a) 1.º | $300.00 |
| 31 | 76 | AtLeast65 | no | 18.900,01 | Individual | 10.1 | $0.00 |
| 32 | 76 | AtLeast65 | no | 18.900,00 | Individual | 6.b) | $656.00 |
| 33 | 76 | AtLeast65 | sí | 18.900,00 | Individual | chapeau | $0.00 |
| 34 | 64 | Between33And65 | sí | 18.900,01 | Individual | chapeau | $0.00 |
| 35 | 76 | Between33And65 | no | 31.500,00 | Joint | 6.a) 2.º | $300.00 |

## 3. Chapeau del art. 6 — grado acreditado y no ser usuario de residencia

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Residence_User:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Residence_User:
  # Caso 1. art. 6, chapeau: «no sean usuarios de residencias públicas o concertadas de la
  # Comunidad». Todo lo demás cumple (76 años, grado >= 65 %, 4.450,00 de base depurada, que
  # no excede 18.900,00), pero el requisito negativo no se cumple: la deducción es $0.00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals true
  definition result.taxpayer_birth_date equals |1950-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_No_Degree:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_No_Degree:
  # Caso 2. art. 6, chapeau: «contribuyentes que estén afectados por un grado de discapacidad».
  # Sin grado acreditado (DisabilityLevel.None) no hay derecho: $0.00. 10.000,00 + 0,00 -
  # 5.550,00 = 4.450,00 <= 18.900,00, así que el único requisito que falla es el grado.
  definition result.taxpayer_disability_level equals None
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1950-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

## 4. Art. 6.a) — los 300 euros, primera rama (menos de 65 años y grado ≥ 65 %)

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Art6a_Under65_AtLeast65:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Art6a_Under65_AtLeast65:
  # Caso 3. art. 6.a), primera rama: menos de 65 años y grado >= 65 %. Nacido el 15-01-1990:
  # 2026 - 1990 = 36 años cumplidos al 31-12-2026 (art. 61.3.ª y CompletedAge). Base depurada:
  # 10.000,00 + 0,00 - 5.550,00 = 4.450,00 <= 18.900,00. Deducción = 300,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Art6a_Under65_Age64:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Art6a_Under65_Age64:
  # Caso 4. art. 6.a), primera rama, en el punto 64 años: nacido el 01-01-1962 cumple 64 años el
  # 01-01-2026 y aún no ha cumplido los 65 al devengarse el impuesto el 31-12-2026 (art. 12.2 y
  # art. 61.3.ª). Con grado >= 65 % la primera rama concede 300,00 (no 656,00: la letra b) exige
  # 65 años o más). Base depurada 4.450,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $300.00
```

## 5. Art. 6.a) — los 300 euros, segunda rama (65 años o más y grado ≥ 33 %)

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Art6a_Age65_Between33And65:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Art6a_Age65_Between33And65:
  # Caso 5. art. 6.a), segunda rama, en los dos umbrales a la vez: exactamente 65 años (nacido el
  # 31-12-1961, aniversario el mismo día del devengo: la edad cumplida es 65, no 64) y grado
  # «igual o superior al 33 %» sin llegar al 65 % (Between33And65). Deducción = 300,00.
  # Base depurada 10.000,00 + 0,00 - 5.550,00 = 4.450,00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Art6a_Age76_Between33And65:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Art6a_Age76_Between33And65:
  # Caso 6. art. 6.a), segunda rama, bien dentro del tramo: 76 años (1950 + 76 = 2026) y grado
  # entre el 33 % y el 64 %. Deducción = 300,00 (la letra b) no llega: exige el 65 %).
  definition result.taxpayer_disability_level equals Between33And65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1950-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Art6a_Age64_Between33And65:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Art6a_Age64_Between33And65:
  # Caso 7. Frontera del 33 % por debajo de los 65 años: el art. 6.a) solo admite el grado >= 33 %
  # «si tienen una edad igual o superior a 65 años», de modo que con 64 años y Between33And65 no
  # hay derecho: $0.00. (Mismos datos que el caso 5 salvo la edad.)
  definition result.taxpayer_disability_level equals Between33And65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

## 6. Art. 6.b) — los 656 euros (65 años o más y grado ≥ 65 %)

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Art6b_Age65_AtLeast65:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Art6b_Age65_AtLeast65:
  # Caso 8. art. 6.b) en el umbral exacto de edad: 65 años cumplidos el mismo día del devengo
  # (nacido el 31-12-1961) y grado >= 65 %. «La deducción de la letra anterior será de 656 euros»:
  # 656,00 y no 300,00 ni 956,00. Base depurada 4.450,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $656.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Art6b_Age76_AtLeast65:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Art6b_Age76_AtLeast65:
  # Caso 9. art. 6.b) bien dentro del tramo: 76 años y grado >= 65 %. Deducción = 656,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1950-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $656.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Art6b_Not_Reached_Age64:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Art6b_Not_Reached_Age64:
  # Caso 10. Frontera inferior de la letra b): el mismo grado >= 65 % con 64 años no llega a la
  # letra b) («cuando, si tienen una edad igual o superior a 65 años») y se queda en los 300,00 de
  # la letra a). Es la prueba de que la edad de la letra b) es un requisito real.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $300.00
```

## 7. Fronteras de la edad (65 años) con fechas

Los tres puntos de la frontera `u = 65` en años cumplidos son 64, 65 y 66. La edad se mide con
`Fiscal_types.CompletedAge` a la fecha de devengo (art. 61.3.ª LIRPF), que es el 31 de diciembre
(art. 12.2) salvo fallecimiento (art. 13.2).

La frontera se contrasta **por la salida**: la `catala-metadata` congelada declara `taxpayer_age`
como `internal` y Catala solo admite `assertion` sobre las salidas declaradas del `scope`, así que
el punto alto de la edad se lee en el importe (300,00 por debajo de 65 años y 656,00 desde 65 con
grado >= 65 %, art. 6.a) y b)). Con grado `Between33And65` los dos lados de la frontera darían
300,00 y el caso 5 lo fija en el lado alto con una fecha de aniversario el mismo día del devengo.

| Punto | Nacimiento | Devengo | Edad cumplida | Art. 6.b) |
| :--- | :--- | :--- | ---: | :--- |
| `u − 0,01` (64) | `1962-01-01` | `2026-12-31` | 64 | no (300,00 por 6.a) |
| `u` (65) | `1961-12-31` | `2026-12-31` | 65 | sí (656,00) |
| `u + 0,01` (66) | `1960-12-31` | `2026-12-31` | 66 | sí (656,00) |

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Age_Boundary_66:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Age_Boundary_66:
  # Caso 11. u + 0,01 en años: nacido el 31-12-1960 hace 66 años justos el 31-12-2026. Fecha de fin
  # de mes en los dos lados (boundary_dates). Deducción = 656,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1960-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $656.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Age_Leap_29Feb:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Age_Leap_29Feb:
  # Caso 12. Nacido el 29 de febrero de un año bisiesto (|1988-02-29|) con devengo al 31-12-2026:
  # en 2026 (no bisiesto) el aniversario se recorta al 28 de febrero (art. 5.1 CC y
  # Fiscal_types.CompletedAge, ADR 003 §2.2), y a 31 de diciembre los 38 años están cumplidos de
  # sobra: edad 38. Con grado >= 65 % la letra a) da 300,00 (menos de 65 años).
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Age_Leap_Clamp_Reached:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Age_Leap_Clamp_Reached:
  # Caso 13. Fecha del 29 de febrero con un devengo legalmente posible dentro del año: el
  # fallecimiento del contribuyente el 28-02-2026 devenga el impuesto ese día (art. 13.2 LIRPF).
  # Nacido el 29-02-1960: en 2026 no existe el 29 de febrero, así que el aniversario se entiende
  # cumplido el último día del mes (28-02, art. 5.1 CC y ADR 003 §2.2) y ese día la edad cumplida
  # es 66. Deducción = 656,00 (letra b). El caso fija además que el cómputo del aniversario
  # recortado no puede caer en una fecha ambigua ni sacar al contribuyente del tramo de 65 o más.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1960-02-29|
  definition result.accrual_date equals |2026-02-28|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $656.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Age_Leap_Clamp_Not_Reached:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Age_Leap_Clamp_Not_Reached:
  # Caso 14. El día anterior al caso 13 (fallecimiento el 27-02-2026, art. 13.2): el aniversario
  # recortado al 28-02 todavía no se ha alcanzado y la edad cumplida es 65, no 66. Deducción =
  # 656,00. Con 65 y con 66 el importe de la letra b) coincide, así que este par de casos no se
  # distingue por la salida: lo que blindan es el cómputo de la fecha (recorte al último día del
  # mes sin fecha ambigua) y que la rama de 65 o más se alcanza en los dos lados del 29 de febrero.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1960-02-29|
  definition result.accrual_date equals |2026-02-27|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $656.00
```

## 8. Fronteras del grado de discapacidad (33 % y 65 %)

`Fiscal_types.DisabilityLevel` es una enumeración: el 33 % exacto es `Between33And65` y el 65 %
exacto es `AtLeast65`. Los tres puntos se prueban con los tres constructores y edad de 76 años, de
modo que el único requisito que cambia es el grado.

| Punto | Grado | Art. 6 | Esperado |
| :--- | :--- | :--- | ---: |
| por debajo del 33 % | `None` | chapeau: no hay grado acreditado | $0.00 |
| 33 % (u) | `Between33And65` | 6.a) segunda rama | $300.00 |
| 65 % (u) | `AtLeast65` | 6.b) | $656.00 |

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Degree_None_Age76:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Degree_None_Age76:
  # Caso 15. Punto 0 del grado: sin grado acreditado y con todo lo demás cumplido (76 años,
  # 4.450,00 de base depurada, no usuario de residencia) la deducción es $0.00.
  definition result.taxpayer_disability_level equals None
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1950-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Degree_33_Age76:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Degree_33_Age76:
  # Caso 16. Umbral del 33 % exacto (Between33And65) con 65 años o más: art. 6.a) segunda rama,
  # 300,00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1950-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Degree_65_Age76:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Degree_65_Age76:
  # Caso 17. Umbral del 65 % exacto (AtLeast65) con 65 años o más: art. 6.b), 656,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1950-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $656.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Degree_33_Age64:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Degree_33_Age64:
  # Caso 18. El 33 % exacto con 64 años no da derecho: el art. 6.a) exige el 65 % cuando la edad
  # es inferior a 65 años. $0.00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

## 9. Art. 10.1 — límite de renta en tributación individual ($18,900.00)

La magnitud es `general_tax_base + savings_tax_base − state_personal_and_family_allowance` y el
límite se incumple con `> 18.900,00`, así que el valor exacto **conserva** la deducción.

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Limit_Individual_Under:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Limit_Individual_Under:
  # Caso 19. u - 0,01 del umbral individual: 30.000,00 + 0,00 - 11.100,01 = 18.899,99, que no
  # excede 18.900,00. Deducción = 300,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $11,100.01
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Limit_Individual_Exact:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Limit_Individual_Exact:
  # Caso 20. u exacto: 30.000,00 + 0,00 - 11.100,00 = 18.900,00. El precepto pierde la deducción
  # con «supere la cuantía», no con «no sea superior»: 18.900,00 no supera 18.900,00 y la
  # deducción se conserva (300,00).
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $11,100.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Limit_Individual_Over:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Limit_Individual_Over:
  # Caso 21. u + 0,01: 30.000,01 + 0,00 - 11.100,00 = 18.900,01, que supera 18.900,00. La
  # deducción no es de aplicación: $0.00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $11,100.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Limit_Individual_Summed_Bases:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Limit_Individual_Summed_Bases:
  # Caso 22. La magnitud limitada es la suma, no cada base: 12.000,00 + 6.900,00 - 0,00 = 18.900,00
  # pasa el umbral individual de 18.900,00 aunque ninguna de las dos bases llegue por separado.
  # Deducción = 300,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $6,900.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Limit_Individual_Summed_Over:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Limit_Individual_Summed_Over:
  # Caso 23. La misma suma un céntimo por encima: 12.000,00 + 6.900,01 - 0,00 = 18.900,01 >
  # 18.900,00. $0.00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $6,900.01
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

## 10. Art. 10.1 — límite de renta en tributación conjunta ($31,500.00)

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Limit_Joint_Under:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Limit_Joint_Under:
  # Caso 24. u - 0,01 del umbral conjunto: 25.000,00 + 6.499,99 - 0,00 = 31.499,99 <= 31.500,00.
  # Con 76 años y grado >= 65 % la deducción es la de la letra b): 656,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1950-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $6,499.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.disability_deduction = $656.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Limit_Joint_Exact:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Limit_Joint_Exact:
  # Caso 25. u exacto del umbral conjunto: 25.000,00 + 6.500,00 - 0,00 = 31.500,00, que no supera
  # 31.500,00. Deducción = 656,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1950-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $6,500.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.disability_deduction = $656.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Limit_Joint_Over:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Limit_Joint_Over:
  # Caso 26. u + 0,01 del umbral conjunto: 25.000,00 + 6.500,01 - 0,00 = 31.500,01 > 31.500,00.
  # $0.00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1950-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $6,500.01
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Mode_Chooses_Threshold_Joint:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Mode_Chooses_Threshold_Joint:
  # Caso 27. La modalidad elige el umbral: 25.000,00 + 0,00 - 0,00 = 25.000,00 supera los 18.900,00
  # individuales pero no los 31.500,00 conjuntos. En tributación conjunta la deducción se conserva:
  # 656,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1950-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.disability_deduction = $656.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Mode_Chooses_Threshold_Individual:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Mode_Chooses_Threshold_Individual:
  # Caso 28. Los mismos datos que el caso 27 en tributación individual: 25.000,00 > 18.900,00 y la
  # deducción no es de aplicación. $0.00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1950-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

## 11. Importes negativos (`negative_money`)

Las bases imponibles negativas son datos fuera de dominio que el `scope` no corrige ni reinterpreta
(ADR 003 §4.4): el signo entra en la suma tal cual. Lo que se acota en `$0` es la deducción, nunca
la base (ADR 003 §4.1), y como las cuantías son fijas el suelo nunca llega a operar.

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Negative_Bases:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Negative_Bases:
  # Caso 29. Las dos bases negativas: -5.000,00 + -2.000,00 - 0,00 = -7.000,00, que no supera
  # 18.900,00. El límite se cumple y la deducción es 300,00 (36 años, grado >= 65 %).
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals -$2,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Allowance_Over_Bases:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Allowance_Over_Bases:
  # Caso 30. Mínimo mayor que la base imponible total: 10.000,00 + 0,00 - 50.000,00 = -40.000,00.
  # La magnitud es negativa, así que no supera el umbral y la deducción se conserva: 300,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $50,000.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $300.00
```

## 12. El límite prevalece sobre el importe legal y sobre el chapeau

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Limit_Beats_Art6b:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Limit_Beats_Art6b:
  # Caso 31. El art. 6 no está en la lista de excepciones del art. 10.1, así que el límite manda
  # sobre el importe legal: 76 años y grado >= 65 % (letra b, 656,00) pero 30.000,01 - 11.100,00 =
  # 18.900,01 > 18.900,00. Deducción = $0.00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1950-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $11,100.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Limit_Exact_Keeps_Art6b:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Limit_Exact_Keeps_Art6b:
  # Caso 32. El mismo contribuyente justo en el límite: 30.000,00 - 11.100,00 = 18.900,00. La
  # deducción de la letra b) se conserva íntegra: 656,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1950-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $11,100.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $656.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Residence_Beats_Everything:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Residence_Beats_Everything:
  # Caso 33. Usuario de residencia pública o concertada con el límite de renta cumplido justo en
  # el umbral: el chapeau del art. 6 excluye la deducción aunque todo lo demás encaje. $0.00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.public_or_concerted_residence_user equals true
  definition result.taxpayer_birth_date equals |1950-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $11,100.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_All_Requirements_Fail:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_All_Requirements_Fail:
  # Caso 34. Los tres requisitos fallan a la vez (usuario de residencia, 64 años con grado
  # Between33And65 y base depurada 18.900,01): la deducción es $0.00 y no aparece ningún importe
  # negativo.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.public_or_concerted_residence_user equals true
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $11,100.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Joint_Grade33_At_Limit:
  output result scope CastileAndLeon_disability_deduction.CastileAndLeonDisabilityDeduction
scope Test_Oracle_CastileAndLeon_Disability_W2CL08_Joint_Grade33_At_Limit:
  # Caso 35. Combinación de las tres fronteras del ticket sin ninguna variable fuera de tramo:
  # 76 años (>= 65), grado del 33 % (Between33And65, art. 6.a) segunda rama), tributación conjunta
  # y base depurada 20.000,00 + 11.500,00 - 0,00 = 31.500,00, el umbral conjunto exacto. Deducción
  # = 300,00.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.public_or_concerted_residence_user equals false
  definition result.taxpayer_birth_date equals |1950-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $11,500.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.disability_deduction = $300.00
```

## 13. Cobertura de las clases de entrada del ticket

| Clase | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` | Casos 29 (`general_tax_base = -$5,000.00` y `savings_tax_base = -$2,000.00`) y 30 (mínimo 50.000,00 sobre una base de 10.000,00, que deja la magnitud en −40.000,00) |
| `boundary_dates` | Casos 5, 8 y 11 con `2026-12-31`, fecha de fin de mes y aniversario el mismo día del devengo; casos 12, 13 y 14 con nacimiento el `1988-02-29` y el `1960-02-29` |

El ticket no declara `zero_divisor` ni `empty_and_singleton_list`: el art. 6 no divide por ningún
dato del llamador ni recorre ninguna lista, así que no hay divisor que blindar ni lista que probar
en sus dos extremos. El `$0.00` de la deducción se prueba en los casos 1, 2, 7, 15, 18, 21, 23, 26, 28, 31,
33 y 34, y el importe mínimo positivo, 300,00, en el resto.
