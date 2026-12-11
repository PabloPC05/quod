> Using Andalucia_care_deductions
> Using Minimo_personal
> Using Fiscal_types

# Tests (Oracle) — W2-AN-08 Deducción por asistencia a personas con discapacidad (art. 18) y por ayuda doméstica (art. 19)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo
es que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del
ticket.

Norma fijada: `sources/ccaa/2026/andalucia/BOE-A-2021-17915.md` (BOE-A-2021-17915, commit
`feeb17585f1e3df312b83aae43ad8f81ce6f41f2`), artículo **18** (líneas 371-382) y artículo **19**
(líneas 383-400). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/andalucia.json`, con huella
`bcb1ac3f51650fcf0192cb86c54dd363715ca64951ccb7e085bc5518f57c215a`.

## 0. Texto de los artículos (cita literal)

### Artículo 18

```text
###### Artículo 18. Deducción autonómica por asistencia a personas con discapacidad.

1\. Los contribuyentes que tengan derecho a la aplicación del mínimo por discapacidad de descendientes o ascendientes conforme a la normativa estatal del impuesto sobre la renta de las personas físicas podrán deducirse de la cuota íntegra autonómica la cantidad de 100 euros por persona con discapacidad.

Tendrán derecho a aplicar esta deducción aquellos contribuyentes cuando la suma de las bases imponibles general y del ahorro no sea superior a 80.000 euros, en tributación individual, o a 100.000 euros en caso de tributación conjunta.

2\. Cuando varios contribuyentes tengan derecho a la aplicación de la deducción prevista en el apartado 1 de este artículo, se estará a las reglas del prorrateo, convivencia y demás límites previstos en la normativa estatal del impuesto sobre la renta de las personas físicas.

3\. Asimismo, cuando se acredite que las personas con discapacidad necesitan ayuda de terceras personas y generen derecho a la aplicación del mínimo en concepto de gastos de asistencia, conforme a la normativa estatal reguladora del impuesto sobre la renta de las personas físicas, el contribuyente podrá deducirse de la cuota íntegra autonómica la cantidad resultante de aplicar el 20% del importe satisfecho a la Seguridad Social, en concepto de cuota fija que sea por cuenta del empleador o empleadora, de conformidad con lo establecido en el Sistema Especial del Régimen General de la Seguridad Social de Empleados del Hogar, con el límite de 500 euros anuales por contribuyente.

Únicamente tendrá derecho a esta deducción el contribuyente titular del hogar familiar que conste como tal en la Tesorería General de la Seguridad Social, por la afiliación en Andalucía al Sistema Especial del Régimen General de la Seguridad Social de Empleados del Hogar, de acuerdo con lo previsto en la normativa de aplicación.

```

### Artículo 19

```text
###### Artículo 19. Deducción autonómica por ayuda doméstica.

1\. La persona titular del hogar familiar, siempre que constituya su vivienda habitual, y que conste en la Tesorería General de la Seguridad Social por la afiliación en Andalucía al Sistema Especial del Régimen General de la Seguridad Social de Empleados del Hogar, podrá deducirse de la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas la cantidad resultante de aplicar el 20 % del importe satisfecho en el periodo impositivo por cuenta del empleador o empleadora a la Seguridad Social correspondiente a la cotización de un empleado o empleada, con un límite máximo de 500 euros anuales, cuando concurra cualquiera de los siguientes requisitos en la fecha del devengo del impuesto:

a) Que la persona titular del hogar familiar, o, en su caso, su cónyuge o pareja inscrita en el Registro de Parejas de Hecho de la Comunidad Autónoma de Andalucía o en registros análogos de otras Administraciones públicas, sea madre o padre de hijos que den derecho al mínimo por descendientes y perciba rendimientos del trabajo o de actividades económicas.

En el supuesto de cónyuges o miembros integrantes de la pareja inscrita en el Registro de Parejas de Hecho de la Comunidad Autónoma de Andalucía o en registros análogos de otras Administraciones Públicas, ambos deberán percibir rendimientos del trabajo o de actividades económicas.

b) Que la persona titular del hogar familiar, o, en su caso, su cónyuge o pareja inscrita en el Registro de Parejas de Hecho de la Comunidad Autónoma de Andalucía o en registros análogos de otras Administraciones públicas, sea de edad igual o superior a 75 años.

2\. A los efectos de este artículo, se entenderá por titular del hogar familiar el previsto en la normativa reguladora del Sistema Especial del Régimen General de la Seguridad Social de Empleados del Hogar.

3\. Esta deducción será incompatible con la deducción autonómica regulada en el apartado 3 del artículo 18, cuando se trate de la misma persona empleada la que dé derecho a la aplicación de ambas deducciones.

4\. En el supuesto de cónyuges o miembros integrantes de la pareja inscrita en el Registro de Parejas de Hecho de la Comunidad Autónoma de Andalucía o en registros análogos de otras Administraciones públicas, se podrá aplicar la deducción indistintamente el titular del hogar familiar o su cónyuge o pareja de hecho.

> <small>Se modifica el apartado 1 y se añade el apartado 4 por la disposición final 11.3 de la Ley 1/2022, de 27 de diciembre. [Ref. BOE-A-2023-1604](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-1604)</small>

```

## 1. Convenciones con las que se fijan los valores esperados

1. **«no sea superior a U»** (art. 18.1, párrafo segundo) → `<= U` (ADR 003 §1.1, fila «no supere /
   no exceda»): el valor exacto del umbral **cumple** y `u + 0,01` **no cumple**. El umbral es
   `80.000,00` en tributación individual y `100.000,00` en conjunta.
2. **La magnitud limitada es la suma de las bases, no cada base.** «la suma de las bases imponibles
   general y del ahorro»: `40.000,00 + 40.000,00 = 80.000,00` pasa el umbral individual aunque
   ninguna base llegue sola al umbral, y `80.000,00 + 0,01` no lo pasa aunque la base general esté
   justo en el umbral. La suma es algebraica: una base negativa compensa a la otra (§6).
3. **«100 euros por persona con discapacidad»** (art. 18.1) es una cuantía fija por persona. La
   persona cuenta si está en las listas **y** es persona con discapacidad: art. 60.3 LIRPF (grado
   igual o superior al 33 %) = `Fiscal_types.DisabilityLevel` distinto de `None`
   (`src/lirpf/2026/minimo_personal.catala_en.md`, nota 7). Las listas que el llamador entrega son
   las de `AllowanceGeneratingDescendants` / `AllowanceGeneratingAscendants` de `Minimo_personal`,
   que filtran por los arts. 58 y 59 **pero no por discapacidad**; por eso el caso de §4 comprueba
   que un descendiente con `disability_level: None` dentro de la lista no suma 100 euros.
4. **«se estará a las reglas del prorrateo»** (art. 18.2) remite al art. 61.1.ª LIRPF: el importe se
   divide por partes iguales entre los contribuyentes con derecho. El módulo recibe ese número en
   `taxpayers_sharing_deduction`, así que la deducción es `n × 100 € ÷ contribuyentes`, con el
   reparto en `[0, 1]` (ADR 003 §3.e.2) y suelo en `$0` por sumando (ADR 003 §4.1). El cociente se
   hace en `decimal` y se convierte a `money` **una sola vez** (ADR 003 §3.d.1 y `rounding_notes`
   del ticket): `2 × 100 ÷ 3 = 66,666…` da `66,67` y no `33,33 × 2 = 66,66`.
5. **Divisores a salvo de cero con `Integer.max of (n, 1)`** (ADR 003 §3.e.2 y regla dura del
   contrato): `taxpayers_sharing_deduction` a `0` (y a un negativo) se comporta como `1` y la
   deducción es la íntegra (§5).
6. **«20 % del importe satisfecho … con el límite máximo de 500 euros anuales»** (arts. 18.3 y
   19.1) → `min(redondeo(0,20 × cotizaciones), 500,00)`. El producto se hace en `decimal` y se
   convierte a `money` una sola vez: `0,20 × 1.234,58 = 246,916` da `246,92` (céntimo más próximo,
   ADR 003 §3.d), no `246,91` truncado.
7. **Suelo en `$0` en cada deducción** (ADR 003 §4.1, regla de las deducciones en cuota): una
   cotización negativa da un 20 % negativo, que la deducción no puede devolver. Se prueba en §7 y
   §10 con importes negativos literales.
8. **Requisitos copulativos del art. 18.3**: «necesitan ayuda de terceras personas y generen derecho
   al mínimo en concepto de gastos de asistencia» **y** «titular del hogar familiar … por la
   afiliación en Andalucía». Los dos llegan como hechos acreditados del llamador (ADR 003 §4.2). El
   fallo de cualquiera deja la deducción en `0,00`.
9. **Requisitos del art. 19.1**: afiliación en Andalucía **y** («cualquiera de los siguientes») la
   letra a) **o** la letra b). La letra a) exige hijos con derecho al mínimo por descendientes y
   rendimientos del trabajo o de actividades económicas; **«en el supuesto de cónyuges …, ambos
   deberán percibir»** los rendimientos, de modo que con cónyuge presente los dos booleanos tienen
   que ser `true` y sin cónyuge basta el del titular (`spouse_or_partner_birth_date` `Absent` es la
   única señal de que no hay cónyuge en la interfaz congelada). La letra b) no pide rentas: solo
   edad «igual o superior a 75 años» del titular **o** de su cónyuge.
10. **Edad** (art. 19.1.b y art. 61.3.ª LIRPF): años cumplidos a la fecha de devengo
    (`Fiscal_types.CompletedAge`), umbral `>= 75` (ADR 002: la AEAT aplica el umbral con 75 años
    cumplidos). El aniversario del 29 de febrero se recorta al 28 de febrero en años no bisiestos
    (`src/core/fiscal_types.catala_en.md` §2).
11. **Art. 19.3 es una incompatibilidad entre las dos deducciones, no dentro de un scope.** Ni el
    art. 18.3 ni el art. 19.1 reciben la deducción del otro, así que el caso de §11 fija que los dos
    scopes devuelven su importe legal completo a la vez, sin `Conflict`, y la prelación («cuando se
    trate de la misma persona empleada») la resuelve el llamador.

## 2. Aritmética a mano de los tres scopes

| Scope | Deducción | Condiciones (todas copulativas) |
| :--- | :--- | :--- |
| `AndaluciaDisabledPersonAssistanceDeduction` (art. 18.1 y 18.2) | `redondeo(n × 100,00 ÷ max(contribuyentes, 1))` | `general_tax_base + savings_tax_base <= $80,000.00` (individual) o `<= $100,000.00` (conjunta); `n` = personas con `disability_level` distinto de `None` en las dos listas |
| `AndaluciaDependentCareContributionsDeduction` (art. 18.3) | `min(redondeo(0,20 × cotizaciones), $500.00)` | `disabled_person_requires_third_party_assistance and household_family_title_holder_registered_in_andalusia` |
| `AndaluciaHouseholdEmploymentDeduction` (art. 19.1) | `min(redondeo(0,20 × cotizaciones), $500.00)` | `household_family_title_holder_registered_in_andalusia and (a or b)`; `a` = `children and titular_income and (sin cónyuge or cónyuge_income)`; `b` = `edad_titular >= 75 or edad_cónyuge >= 75` |

En cualquier otro caso la deducción es `$0.00`.

## 3. Art. 18.1 — umbral de `$80,000.00` (individual) y `$100,000.00` (conjunta)

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Individual_Under:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Individual_Under:
  # u - 0,01 del umbral individual: 50.000,00 + 29.999,99 = 79.999,99 <= 80.000,00. La
  # cuantía del art. 18.1 es fija por persona: 1 × 100,00 ÷ 1 contribuyente = 100,00.
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2015-03-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $29,999.99
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Individual_At:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Individual_At:
  # u del umbral individual: 70.000,00 + 10.000,00 = 80.000,00. «no sea superior a» es
  # <= (ADR 003 §1.1), así que el valor exacto SÍ cumple: 100,00.
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2015-03-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $70,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Individual_Over:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Individual_Over:
  # u + 0,01 del umbral individual: 70.000,00 + 10.000,01 = 80.000,01 > 80.000,00. No hay
  # derecho a la deducción: 0,00, no una deducción reducida.
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2015-03-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $70,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Individual_Limit_Is_Sum:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Individual_Limit_Is_Sum:
  # El umbral se aplica a la suma: 40.000,00 + 40.000,00 = 80.000,00 <= 80.000,00 aunque
  # ninguna de las dos bases llegue sola al umbral. Deducción: 100,00.
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2015-03-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Individual_Sum_Cent_Over:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Individual_Sum_Cent_Over:
  # El céntimo que rompe el umbral está en la base del ahorro: 40.000,00 + 40.000,01 =
  # 80.000,01 > 80.000,00. Prueba que la magnitud limitada es la suma y no solo la base
  # general. Deducción: 0,00.
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2015-03-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Individual_General_At_Savings_Cent:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Individual_General_At_Savings_Cent:
  # Base general exactamente en el umbral y un céntimo de ahorro: 80.000,00 + 0,01 =
  # 80.000,01 > 80.000,00. Una base general «que no supera» el umbral no basta por sí sola:
  # la suma es la que manda (art. 18.1, párrafo segundo). Deducción: 0,00.
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2015-03-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $80,000.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Joint_Under:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Joint_Under:
  # u - 0,01 del umbral de la conjunta: 60.000,00 + 39.999,99 = 99.999,99 <= 100.000,00.
  # Deducción: 1 × 100,00 ÷ 2 contribuyentes = 50,00 (art. 18.2).
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2015-03-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $39,999.99
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.disabled_person_assistance_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Joint_At:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Joint_At:
  # u del umbral de la conjunta: 60.000,00 + 40.000,00 = 100.000,00 <= 100.000,00. El
  # valor exacto cumple. Deducción con un solo titular: 100,00.
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2015-03-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Joint_Over:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Joint_Over:
  # u + 0,01 del umbral de la conjunta: 60.000,00 + 40.000,01 = 100.000,01 > 100.000,00.
  # Deducción: 0,00.
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2015-03-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $40,000.01
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Joint_Crosses_Individual_Threshold:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Joint_Crosses_Individual_Threshold:
  # 90.000,00 supera el umbral individual (80.000,00) pero no el de la conjunta: con
  # filing_mode Joint la deducción es 100,00. Prueba que el umbral aplicable depende de la
  # modalidad de tributación.
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2015-03-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $90,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Individual_Does_Not_Reach_Joint_Threshold:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Individual_Does_Not_Reach_Joint_Threshold:
  # 99.999,99 está por debajo del umbral de la conjunta pero supera el de la individual:
  # con filing_mode Individual la deducción es 0,00.
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2015-03-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $39,999.99
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_General_Only_Under_80k:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_General_Only_Under_80k:
  # u - 0,01 del umbral individual en una sola base: 79.999,99 + 0,00 = 79.999,99
  # <= 80.000,00. Deducción: 100,00.
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2015-03-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $79,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_General_Only_Over_80k:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_General_Only_Over_80k:
  # u + 0,01 del umbral individual en una sola base: 80.000,01 + 0,00 = 80.000,01
  # > 80.000,00. Deducción: 0,00.
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2015-03-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $80,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Joint_General_Only_Under_100k:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Joint_General_Only_Under_100k:
  # u - 0,01 del umbral de la conjunta en una sola base: 99.999,99 + 0,00 =
  # 99.999,99 <= 100.000,00. Deducción con un solo titular: 100,00.
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2015-03-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $99,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Joint_General_Only_Over_100k:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Joint_General_Only_Over_100k:
  # u + 0,01 del umbral de la conjunta en una sola base: 100.000,01 + 0,00 =
  # 100.000,01 > 100.000,00. Deducción: 0,00.
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2015-03-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $100,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $0.00
```

## 4. Art. 18.1 — 100 euros por persona con discapacidad (listas vacía y unitarias)

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Empty_Lists:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Empty_Lists:
  # Ninguna persona con discapacidad en las listas (lista vacía en las dos): 0 × 100,00 =
  # 0,00 aunque el umbral de bases se cumpla. Evidencia de la clase
  # empty_and_singleton_list.
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Singleton_Descendant:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Singleton_Descendant:
  # Un único descendiente con discapacidad (grado del 33 %: Between33And65, art. 60.3):
  # 1 × 100,00 ÷ 1 = 100,00. Evidencia de la clase empty_and_singleton_list.
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-09-15| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Singleton_Ascendant:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Singleton_Ascendant:
  # Un único ascendiente con discapacidad (grado del 65 % o más: AtLeast65): 1 × 100,00 =
  # 100,00. El art. 18.1 no gradúa la cuantía por el grado ni por ser ascendiente o
  # descendiente. Evidencia de la clase empty_and_singleton_list.
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1948-05-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_One_Descendant_One_Ascendant:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_One_Descendant_One_Ascendant:
  # Dos personas con discapacidad, una en cada lista: 2 × 100,00 ÷ 1 = 200,00. Las dos
  # listas suman personas; ninguna sustituye a la otra.
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-09-15| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals [Minimo_personal.Ascendant { -- ascendant_birth_date: |1948-05-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Three_Descendants:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Three_Descendants:
  # Tres descendientes con discapacidad: 3 × 100,00 ÷ 1 = 300,00.
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2010-09-15| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2013-01-20| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2018-11-05| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Non_Disabled_In_List_Not_Counted:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Non_Disabled_In_List_Not_Counted:
  # La lista de descendientes es la de los que generan derecho al mínimo de los arts. 58 y
  # 59, que no filtra por discapacidad: aquí hay dos elementos y solo uno es persona con
  # discapacidad (art. 60.3: DisabilityLevel distinto de None). El art. 18.1 da «100 euros
  # por persona con discapacidad», así que la deducción es 1 × 100,00 = 100,00 y no 200,00.
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2010-09-15| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2016-02-10| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $100.00
```

## 5. Art. 18.2 — prorrateo por partes iguales y divisor a cero

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Prorrateo_Two_Taxpayers:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Prorrateo_Two_Taxpayers:
  # Dos contribuyentes con derecho a la deducción de una persona con discapacidad:
  # 1 × 100,00 ÷ 2 = 50,00 («reglas del prorrateo», art. 61.1.ª LIRPF).
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-09-15| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.disabled_person_assistance_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Prorrateo_Three_Taxpayers:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Prorrateo_Three_Taxpayers:
  # 1 × 100,00 ÷ 3 = 33,3333… → 33,33 con un solo redondeo al céntimo (ADR 003 §3.d.1).
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-09-15| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.disabled_person_assistance_deduction = $33.33
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Prorrateo_Three_Taxpayers_Two_Persons:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Prorrateo_Three_Taxpayers_Two_Persons:
  # 2 × 100,00 ÷ 3 = 66,6666… → 66,67. Si el módulo prorrateara primero una persona
  # (33,33) y luego multiplicara, daría 66,66: el redondeo único del ADR 003 §3.d.1 exige
  # componer la cadena en decimal y convertir a money una sola vez.
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2010-09-15| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-30| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.disabled_person_assistance_deduction = $66.67
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Prorrateo_Two_Taxpayers_Three_Persons:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Prorrateo_Two_Taxpayers_Three_Persons:
  # 3 × 100,00 ÷ 2 = 150,00 exacto: el prorrateo no cambia la suma cuando el cociente es
  # entero.
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2010-09-15| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-30| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2019-04-02| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.disabled_person_assistance_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Prorrateo_Seven_Taxpayers:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Prorrateo_Seven_Taxpayers:
  # 1 × 100,00 ÷ 7 = 14,2857… → 14,29 (céntimo más próximo, ADR 003 §3.d).
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-09-15| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.disabled_person_assistance_deduction = $14.29
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Zero_Taxpayers:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Zero_Taxpayers:
  # Divisor a cero (clase zero_divisor): con taxpayers_sharing_deduction a 0 el módulo no
  # puede dividir. El divisor se blinda con Integer.max of (n, 1), así que se comporta como
  # un contribuyente y la deducción es 1 × 100,00 ÷ 1 = 100,00 (nunca 0,00 ni un importe
  # indefinido).
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-09-15| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.disabled_person_assistance_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Negative_Taxpayers:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Negative_Taxpayers:
  # Un número negativo de contribuyentes está fuera de contrato, pero Integer.max of (n, 1)
  # lo lleva a 1 y la deducción sigue siendo 100,00: el mismo blindaje que el cero, sin
  # producir un importe negativo por un divisor negativo.
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-09-15| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals -2
  assertion result.disabled_person_assistance_deduction = $100.00
```

## 6. Art. 18.1 — bases negativas (clase negative_money)

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Negative_General_Base_At_Threshold:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Negative_General_Base_At_Threshold:
  # Base general negativa que compensa a la del ahorro: -10.000,00 + 90.000,00 = 80.000,00
  # <= 80.000,00. El signo entra en la suma tal cual (art. 48.a LIRPF) y la deducción es
  # 100,00. Evidencia de la clase negative_money (importe negativo literal).
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-09-15| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $90,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Negative_General_Base_Cent_Over:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Negative_General_Base_Cent_Over:
  # -10.000,00 + 90.000,01 = 80.000,01 > 80.000,00: el céntimo de más sigue fuera del
  # umbral aunque una de las bases sea negativa. Deducción: 0,00.
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-09-15| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $90,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Both_Bases_Negative:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Both_Bases_Negative:
  # Las dos bases negativas: -3.000,00 + -2.000,00 = -5.000,00 <= 80.000,00, así que el
  # límite se cumple y la deducción es la cuantía legal íntegra: 100,00. La base no se
  # acota (ADR 003 §4.1: se acota la deducción, nunca la base).
  definition result.allowance_generating_descendants equals [Minimo_personal.Descendant { -- descendant_birth_date: |2010-09-15| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals -$3,000.00
  definition result.savings_tax_base equals -$2,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.disabled_person_assistance_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_Over_Limit_With_Prorrateo:
  output result scope Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction
scope Test_W2AN08_Oracle_Art18_Over_Limit_With_Prorrateo:
  # Umbral superado y prorrateo a la vez: 80.000,01 > 80.000,00 deja la deducción en 0,00
  # aunque haya dos personas con discapacidad y tres contribuyentes. El límite de bases se
  # aplica antes que el reparto y anula el importe entero.
  definition result.allowance_generating_descendants equals [
              Minimo_personal.Descendant { -- descendant_birth_date: |2010-09-15| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
              Minimo_personal.Descendant { -- descendant_birth_date: |2014-07-30| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  definition result.general_tax_base equals $70,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.disabled_person_assistance_deduction = $0.00
```

## 7. Art. 18.3 — 20 % con el límite de `$500.00` (asistencia con ayuda de terceras personas)

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_3_Below_Cap:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Oracle_Art18_3_Below_Cap:
  # u - 0,01 de la base del límite: 0,20 × 2.499,95 = 499,99 <= 500,00. Deducción: 499,99.
  definition result.social_security_household_employee_contributions equals $2,499.95
  definition result.disabled_person_requires_third_party_assistance equals true
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.dependent_care_contributions_deduction = $499.99
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_3_At_Cap:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Oracle_Art18_3_At_Cap:
  # u del límite: 0,20 × 2.500,00 = 500,00 exacto, que es el «límite de 500 euros anuales
  # por contribuyente». Deducción: 500,00 (el límite no recorta nada).
  definition result.social_security_household_employee_contributions equals $2,500.00
  definition result.disabled_person_requires_third_party_assistance equals true
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.dependent_care_contributions_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_3_Over_Cap:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Oracle_Art18_3_Over_Cap:
  # u + 0,01 del límite: 0,20 × 2.500,05 = 500,01, que excede el límite de 500,00.
  # Deducción: 500,00, no 500,01.
  definition result.social_security_household_employee_contributions equals $2,500.05
  definition result.disabled_person_requires_third_party_assistance equals true
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.dependent_care_contributions_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_3_Simple_Twenty_Percent:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Oracle_Art18_3_Simple_Twenty_Percent:
  # 0,20 × 1.000,00 = 200,00; por debajo del límite de 500,00. Deducción: 200,00.
  definition result.social_security_household_employee_contributions equals $1,000.00
  definition result.disabled_person_requires_third_party_assistance equals true
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.dependent_care_contributions_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_3_Rounding_Up:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Oracle_Art18_3_Rounding_Up:
  # 0,20 × 1.234,58 = 246,916 → 246,92 con un único redondeo al céntimo más próximo
  # (ADR 003 §3.d); truncar daría 246,91.
  definition result.social_security_household_employee_contributions equals $1,234.58
  definition result.disabled_person_requires_third_party_assistance equals true
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.dependent_care_contributions_deduction = $246.92
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_3_Rounding_Down:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Oracle_Art18_3_Rounding_Down:
  # 0,20 × 1.234,52 = 246,904 → 246,90 (el tercer decimal es 4: no sube).
  definition result.social_security_household_employee_contributions equals $1,234.52
  definition result.disabled_person_requires_third_party_assistance equals true
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.dependent_care_contributions_deduction = $246.90
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_3_Huge_Contributions:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Oracle_Art18_3_Huge_Contributions:
  # 0,20 × 100.000,00 = 20.000,00, muy por encima del límite: la deducción queda en 500,00.
  definition result.social_security_household_employee_contributions equals $100,000.00
  definition result.disabled_person_requires_third_party_assistance equals true
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.dependent_care_contributions_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_3_Zero_Contributions:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Oracle_Art18_3_Zero_Contributions:
  # Sin cotizaciones satisfechas: 0,20 × 0,00 = 0,00. Deducción: 0,00.
  definition result.social_security_household_employee_contributions equals $0
  definition result.disabled_person_requires_third_party_assistance equals true
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.dependent_care_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_3_One_Cent:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Oracle_Art18_3_One_Cent:
  # 0,20 × 0,01 = 0,002 → 0,00 al céntimo. Frontera inferior de la deducción en $0,01
  # (el $0 se prueba en el caso anterior).
  definition result.social_security_household_employee_contributions equals $0.01
  definition result.disabled_person_requires_third_party_assistance equals true
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.dependent_care_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_3_No_Third_Party_Assistance:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Oracle_Art18_3_No_Third_Party_Assistance:
  # La persona con discapacidad no necesita ayuda de terceras personas: falta el primero
  # de los requisitos del art. 18.3, así que no hay deducción aunque se cotice el máximo y
  # el titular esté afiliado en Andalucía. Deducción: 0,00.
  definition result.social_security_household_employee_contributions equals $2,500.00
  definition result.disabled_person_requires_third_party_assistance equals false
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.dependent_care_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_3_Not_Registered:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Oracle_Art18_3_Not_Registered:
  # «Únicamente tendrá derecho … el contribuyente titular del hogar familiar que conste …
  # por la afiliación en Andalucía»: sin esa afiliación no hay deducción. Deducción: 0,00.
  definition result.social_security_household_employee_contributions equals $2,500.00
  definition result.disabled_person_requires_third_party_assistance equals true
  definition result.household_family_title_holder_registered_in_andalusia equals false
  assertion result.dependent_care_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_3_Neither_Requirement:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Oracle_Art18_3_Neither_Requirement:
  # Los dos requisitos del art. 18.3 fallan a la vez: deducción 0,00.
  definition result.social_security_household_employee_contributions equals $2,500.00
  definition result.disabled_person_requires_third_party_assistance equals false
  definition result.household_family_title_holder_registered_in_andalusia equals false
  assertion result.dependent_care_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_3_Negative_Contributions:
  output result scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
scope Test_W2AN08_Oracle_Art18_3_Negative_Contributions:
  # Importe negativo literal (clase negative_money): 0,20 × -1.000,00 = -200,00. Una
  # deducción en cuota nunca es negativa, así que la salida se acota en $0 (ADR 003 §4.1).
  definition result.social_security_household_employee_contributions equals -$1,000.00
  definition result.disabled_person_requires_third_party_assistance equals true
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.dependent_care_contributions_deduction = $0.00
```

## 8. Art. 19.1.a) — hijos con derecho al mínimo por descendientes y rendimientos

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art19_1a_Single_Title_Holder:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Oracle_Art19_1a_Single_Title_Holder:
  # Titular sin cónyuge (spouse_or_partner_birth_date: Absent), con hijos que dan derecho al
  # mínimo por descendientes y con rendimientos del trabajo: cumple la letra a) y no hay
  # segundo perceptor al que exigir rentas. 0,20 × 1.000,00 = 200,00.
  definition result.social_security_household_employee_contributions equals $1,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1980-05-20|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art19_1a_Couple_Both_Income:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Oracle_Art19_1a_Couple_Both_Income:
  # Cónyuge presente y los dos con rendimientos del trabajo o de actividades económicas:
  # «ambos deberán percibir» se cumple. 0,20 × 1.000,00 = 200,00.
  definition result.social_security_household_employee_contributions equals $1,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals true
  definition result.title_holder_birth_date equals |1980-05-20|
  definition result.spouse_or_partner_birth_date equals Present content |1982-02-11|
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art19_1a_Spouse_Without_Income:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Oracle_Art19_1a_Spouse_Without_Income:
  # Con cónyuge y «ambos deberán percibir rendimientos»: si el cónyuge no los percibe, la
  # letra a) no se cumple y no hay deducción (0,00) aunque el titular sí los perciba y haya
  # hijos con derecho al mínimo.
  definition result.social_security_household_employee_contributions equals $1,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1980-05-20|
  definition result.spouse_or_partner_birth_date equals Present content |1982-02-11|
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art19_1a_Title_Holder_Without_Income:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Oracle_Art19_1a_Title_Holder_Without_Income:
  # El titular no percibe rendimientos: la letra a) exige que los perciba el titular (o su
  # cónyuge, pero con cónyuge presente los dos) y falla. Deducción: 0,00.
  definition result.social_security_household_employee_contributions equals $1,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals false
  definition result.spouse_or_partner_work_or_business_income equals true
  definition result.title_holder_birth_date equals |1980-05-20|
  definition result.spouse_or_partner_birth_date equals Present content |1982-02-11|
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art19_1a_No_Children:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Oracle_Art19_1a_No_Children:
  # Sin hijos con derecho al mínimo por descendientes y con 46 años (1980-05-20 a
  # 2026-12-31): ni la letra a) ni la letra b). Deducción: 0,00.
  definition result.social_security_household_employee_contributions equals $1,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1980-05-20|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $0.00
```

## 9. Art. 19.1.b) — edad igual o superior a 75 años

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art19_1b_Title_Holder_75_At:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Oracle_Art19_1b_Title_Holder_75_At:
  # u exacto del umbral de edad: nacido el 31 de diciembre de 1951, devengo el 31 de
  # diciembre de 2026 → edad cumplida 2026 − 1951 = 75. «edad igual o superior a 75 años»
  # es >= 75 (ADR 002), así que cumple la letra b) sin hijos y sin rendimientos:
  # 0,20 × 1.000,00 = 200,00. Fecha de fin de año (clase boundary_dates).
  definition result.social_security_household_employee_contributions equals $1,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.title_holder_work_or_business_income equals false
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1951-12-31|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art19_1b_Title_Holder_74:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Oracle_Art19_1b_Title_Holder_74:
  # u − 1 año: nacido el 1 de enero de 1952, devengo el 31 de diciembre de 2026 → 74 años
  # cumplidos (2026 − 1952 = 74, aniversario del 1 de enero ya pasado). No llega al umbral
  # y no hay hijos: deducción 0,00.
  definition result.social_security_household_employee_contributions equals $1,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1952-01-01|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art19_1b_End_Of_Month_75:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Oracle_Art19_1b_End_Of_Month_75:
  # El día del aniversario es el último del mes: nacido el 30 de junio de 1951 y devengo el
  # 30 de junio de 2026 → 75 años cumplidos ese mismo día (el aniversario cuenta el día del
  # cumpleaños, src/core/fiscal_types.catala_en.md §2): 0,20 × 1.000,00 = 200,00.
  definition result.social_security_household_employee_contributions equals $1,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.title_holder_work_or_business_income equals false
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1951-06-30|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-06-30|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art19_1b_Leap_Birthday_75:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Oracle_Art19_1b_Leap_Birthday_75:
  # Nacido el 29 de febrero de 1952: en 2027 (no bisiesto) el aniversario se recorta al 28
  # de febrero, así que el 28 de febrero de 2027 ya ha cumplido 2027 − 1952 = 75 años.
  # Devengo en esa fecha (art. 13.2 LIRPF: el período se cierra el día del fallecimiento):
  # letra b) cumplida y deducción 0,20 × 1.000,00 = 200,00. Evidencia de la clase
  # boundary_dates con un 29 de febrero bisiesto.
  definition result.social_security_household_employee_contributions equals $1,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.title_holder_work_or_business_income equals false
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1952-02-29|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2027-02-28|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art19_1b_Leap_Birthday_74:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Oracle_Art19_1b_Leap_Birthday_74:
  # El mismo nacido el 29 de febrero de 1952, con devengo el 28 de febrero de 2026 (año no
  # bisiesto): ese día cumple 2026 − 1952 = 74 años, no 75. Tampoco hay hijos: 0,00.
  definition result.social_security_household_employee_contributions equals $1,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.title_holder_work_or_business_income equals false
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1952-02-29|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-02-28|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art19_1b_Spouse_75:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Oracle_Art19_1b_Spouse_75:
  # «o, en su caso, su cónyuge o pareja … sea de edad igual o superior a 75 años»: el
  # titular tiene 46 años y el cónyuge 75 (nacido el 31-12-1951, devengo 31-12-2026), sin
  # hijos y sin rendimientos. La letra b) no exige rentas: 0,20 × 1.000,00 = 200,00.
  definition result.social_security_household_employee_contributions equals $1,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.title_holder_work_or_business_income equals false
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1980-05-20|
  definition result.spouse_or_partner_birth_date equals Present content |1951-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art19_1b_Spouse_74:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Oracle_Art19_1b_Spouse_74:
  # Cónyuge de 74 años (nacido el 1 de enero de 1952) y titular de 46: ninguno alcanza los
  # 75 y no hay hijos con derecho al mínimo. Deducción: 0,00.
  definition result.social_security_household_employee_contributions equals $1,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals true
  definition result.title_holder_birth_date equals |1980-05-20|
  definition result.spouse_or_partner_birth_date equals Present content |1952-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art19_Not_Registered:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Oracle_Art19_Not_Registered:
  # Falta la afiliación en Andalucía al Sistema Especial de Empleados del Hogar: sin ese
  # hecho no hay deducción (0,00) aunque el titular tenga 75 años y cotice el máximo.
  definition result.social_security_household_employee_contributions equals $2,500.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1951-12-31|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals false
  assertion result.household_employment_deduction = $0.00
```

## 10. Art. 19.1 — el 20 % y el límite de `$500.00`

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art19_Cap_At:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Oracle_Art19_Cap_At:
  # u del límite: 0,20 × 2.500,00 = 500,00, exactamente el «límite máximo de 500 euros
  # anuales». Deducción: 500,00.
  definition result.social_security_household_employee_contributions equals $2,500.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1980-05-20|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art19_Cap_Under:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Oracle_Art19_Cap_Under:
  # u − 0,01 de la base del límite: 0,20 × 2.499,95 = 499,99. Deducción: 499,99.
  definition result.social_security_household_employee_contributions equals $2,499.95
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1980-05-20|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $499.99
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art19_Cap_Over:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Oracle_Art19_Cap_Over:
  # u + 0,01: 0,20 × 2.500,05 = 500,01, recortado por el límite máximo: 500,00.
  definition result.social_security_household_employee_contributions equals $2,500.05
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1980-05-20|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art19_Rounding_Up:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Oracle_Art19_Rounding_Up:
  # 0,20 × 1.234,58 = 246,916 → 246,92 con un único redondeo al céntimo (ADR 003 §3.d: se
  # compone en decimal y se convierte a money una sola vez).
  definition result.social_security_household_employee_contributions equals $1,234.58
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1980-05-20|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $246.92
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art19_Zero_Contributions:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Oracle_Art19_Zero_Contributions:
  # Sin cotizaciones: 0,20 × 0,00 = 0,00.
  definition result.social_security_household_employee_contributions equals $0
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1980-05-20|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art19_One_Cent:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Oracle_Art19_One_Cent:
  # 0,20 × 0,01 = 0,002 → 0,00 al céntimo. Frontera inferior en $0,01.
  definition result.social_security_household_employee_contributions equals $0.01
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1980-05-20|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art19_Negative_Contributions:
  output result scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Oracle_Art19_Negative_Contributions:
  # Importe negativo literal (clase negative_money): 0,20 × -500,00 = -100,00, que una
  # deducción en cuota no puede devolver: se acota en $0 (ADR 003 §4.1).
  definition result.social_security_household_employee_contributions equals -$500.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.title_holder_work_or_business_income equals true
  definition result.spouse_or_partner_work_or_business_income equals false
  definition result.title_holder_birth_date equals |1980-05-20|
  definition result.spouse_or_partner_birth_date equals Absent
  definition result.accrual_date equals |2026-12-31|
  definition result.household_family_title_holder_registered_in_andalusia equals true
  assertion result.household_employment_deduction = $0.00
```

## 11. Art. 19.3 — la incompatibilidad vive en el llamador, no en los scopes

```catala
#[test]
declaration scope Test_W2AN08_Oracle_Art18_3_And_Art19_Are_Independent:
  output assist scope Andalucia_care_deductions.AndaluciaDependentCareContributionsDeduction
  output employment scope Andalucia_care_deductions.AndaluciaHouseholdEmploymentDeduction
scope Test_W2AN08_Oracle_Art18_3_And_Art19_Are_Independent:
  # Art. 19.3: la deducción por ayuda doméstica es incompatible con la del art. 18.3
  # «cuando se trate de la misma persona empleada la que dé derecho a la aplicación de
  # ambas». Ninguno de los dos scopes recibe la deducción del otro, así que los dos
  # devuelven su importe legal completo a la vez y la elección es del llamador:
  # 0,20 × 2.500,00 = 500,00 en cada uno, sin Conflict.
  definition assist.social_security_household_employee_contributions equals $2,500.00
  definition assist.disabled_person_requires_third_party_assistance equals true
  definition assist.household_family_title_holder_registered_in_andalusia equals true
  definition employment.social_security_household_employee_contributions equals $2,500.00
  definition employment.children_entitled_to_descendants_allowance equals true
  definition employment.title_holder_work_or_business_income equals true
  definition employment.spouse_or_partner_work_or_business_income equals false
  definition employment.title_holder_birth_date equals |1980-05-20|
  definition employment.spouse_or_partner_birth_date equals Absent
  definition employment.accrual_date equals |2026-12-31|
  definition employment.household_family_title_holder_registered_in_andalusia equals true
  assertion assist.dependent_care_contributions_deduction = $500.00
  assertion employment.household_employment_deduction = $500.00
```

## 12. Resumen de fronteras cubiertas

| Umbral del BOE | Casos |
| :--- | :--- |
| `$80,000.00` (art. 18.1, individual) | §3: 79.999,99 / 80.000,00 / 80.000,01 como base general única; suma 40.000,00 + 40.000,00 y su céntimo; base general en el umbral con 0,01 de ahorro; 99.999,99 en individual; bases negativas −10.000,00 + 90.000,00 y su céntimo |
| `$100,000.00` (art. 18.1, conjunta) | §3: 99.999,99 / 100.000,00 / 100.000,01 como base general única en conjunta; 90.000,00 en conjunta (cruza el umbral individual) |
| `$500.00` (arts. 18.3 y 19.1) | §7 y §10: base 2.499,95 / 2.500,00 / 2.500,05, más 100.000,00, y el suelo en $0 y $0,01 |
| `75 años` (art. 19.1.b) | §9: 75 exactos (31-12-1951), 74 (01-01-1952), fin de mes (30-06-1951), 29 de febrero bisiesto (75 en 2027 y 74 en 2026), cónyuge en 75 y en 74 |
| `$0` (suelo de la deducción, ADR 003 §4.1) | §4 y §7 a §10: importes negativos, cotización a $0 y a $0,01 |
| Clases de entrada | `negative_money` (§6, §7 y §10), `zero_divisor` (§5, `taxpayers_sharing_deduction` a 0 y a −2), `empty_and_singleton_list` (§4) y fechas de frontera (29 de febrero, 31-12 y 30-06 en §9) |
