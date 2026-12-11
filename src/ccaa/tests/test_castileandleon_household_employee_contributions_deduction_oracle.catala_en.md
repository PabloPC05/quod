> Using CastileAndLeon_household_employee_contributions_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-CL-07 Deducción por cuotas a la Seguridad Social de empleados del hogar (art. 5.2)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado y la `catala-metadata` congelada, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído ni ejecutado el módulo del Coder ni sus tests: si un caso falla,
el hallazgo es que la implementación o la especificación no reproducen el BOE, y se escala con el
cierre JSON del ticket sin ajustar el caso.

Texto fijado: `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md` (norma
`BOCL-h-2013-90254`, commit `fc8b325b6bc25f43f1be19f97fd7af0dec512274`), artículo **5.2** (líneas
292-294) y artículo **10** (apartados 1 y 3; líneas 472-474 y 488-490). Interfaz probada: la
`catala-metadata` congelada por el Planner para `W2-CL-07`, huella
`9bd31713f5e3ea7d41ddfd4b6ba68dbbe5544df9dba9708cca4ce8d0116d3774`.

## 0. Texto de los preceptos (cita literal)

### Artículo 5.2 (líneas 292-294)

```text
2\. Los contribuyentes que a la fecha de devengo del impuesto tengan un hijo menor de 4 años, al que sea de aplicación el mínimo por descendiente, podrán deducirse el 15 por 100 de las cantidades que hayan satisfecho en el período impositivo por las cuotas a la Seguridad Social de un trabajador incluido en el Sistema Especial de Empleados de Hogar del Régimen General de la Seguridad Social, con el límite máximo de 300 euros.

> <small>Se modifica por el art. 1.1 de la Ley 1/2021, de 22 de febrero. [Ref. BOE-A-2021-4321](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-4321)</small>

```

### Artículo 10.1 (línea 474)

```text
1\. Las deducciones reguladas en este capítulo, salvo las previstas en los artículos 3, 4, artículo 7 (apartado 2 y 3), artículo 8 y artículo 9 [letras f) y g)], no serán de aplicación a los contribuyentes cuya base imponible total, menos el mínimo personal y familiar, supere la cuantía de 18.900 euros en tributación individual o 31.500 euros en el caso de tributación conjunta.
```

### Artículo 10.2.h) (base imponible total) y artículo 10.3.a) y c) (líneas 488-490)

```text
h) La base imponible total es igual a la base imponible general más la base imponible del ahorro.
```

```text
a) Cuando exista más de un contribuyente con derecho a practicar las deducciones establecidas en los artículos 3 a 5, ambos incluidos, el importe de las mismas se prorrateará en la declaración de cada uno de ellos.
```

```text
c) Las deducciones autonómicas reguladas en los artículos 4 y 5 son incompatibles con la percepción de ayudas y prestaciones públicas otorgadas por la Junta de Castilla y León de análoga naturaleza por causa de nacimiento o adopción, por cuidado de hijos menores o por conciliación. En el supuesto de que se hubiera optado por solicitar las mencionadas ayudas y prestaciones públicas otorgadas por la Junta de Castilla y León y se hubieran concedido, no se tendrá derecho a la aplicación de estas deducciones.
```

## 1. Convenciones con las que se fijan los valores esperados

1. **«supere la cuantía de 18.900 euros»** → el requisito se cumple con `base imponible total −
   mínimo personal y familiar <= 18.900,00` (ADR 003 §1.1, fila «no supere / no exceda», redacción
   equivalente: el valor exacto queda dentro). Así, `$18,900.00` cumple y `$18,900.01` no; en
   conjunta `$31,500.00` cumple y `$31,500.01` no.
2. **Base imponible total = general + ahorro** (art. 10.2.h), y a esa suma se le **resta** el
   mínimo personal y familiar (art. 10.1). El mínimo resta, no suma: §3.4 lo discrimina.
3. **Los dos umbrales de renta son excluyentes por modalidad.** El de 18.900 es «en tributación
   individual» y el de 31.500 «en el caso de tributación conjunta»; ninguno de los dos se extiende
   al otro modo (§3.5 y §4.4 lo fijan).
4. **El art. 5.2 no está entre las excepciones del art. 10.1** (arts. 3, 4, 7.2 y 7.3, 8 y 9 f) y
   g)), así que la deducción de empleados del hogar **sí** queda sujeta al límite de renta.
5. **15 % de las cantidades satisfechas, con el límite máximo de 300 euros.** La cadena es
   `min(15 % × cantidades; $300,00)`: el tope se aplica sobre el importe ya calculado (ADR 003 §3.c,
   topes con `Money.min`). El umbral de 2.000,00 euros de cuotas es el punto en que el 15 % iguala los
   300 euros exactos.
6. **Un solo redondeo** (ADR 003 §3.d.1 y `src/core/fiscal_types.catala_en.md` §4): el 15 % y el
   prorrateo se arrastran en `decimal` y se convierten a `money` una sola vez, al céntimo más próximo
   y **mitad al alza**. Ejemplos usados: `1.333,33 × 15 % = 199,9995` → `$200.00`; `1.111,11 × 15 % =
   166,6665` → `$166.67`; `1.000,10 × 15 % ÷ 3 = 50,005` → `$50.01`.
7. **Prorrateo del art. 10.3.a): se reparten las cantidades satisfechas, no el importe ya
   acotado.** El Manual Práctico de Renta de la AEAT («Por cuotas a la Seguridad Social de empleados
   del hogar», <https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-castilla-leon/cuotas-seguridad-social-empleados-hogar.html>) concreta el art. 10.3.a) así: «las
   cuotas satisfechas se atribuirán íntegramente al contribuyente que figure como empleador salvo que
   se trate de matrimonios en régimen de gananciales en cuyo caso se atribuirán a los cónyuges por
   partes iguales», y añade que «el límite máximo de la deducción opera tanto en tributación
   individual como en conjunta». Por eso la cadena del *scope* es `15 % × (C ÷ n)` con el tope de 300
   euros aplicado **después**, sobre la cuota ya prorrateada de cada declaración: es la lectura que
   hace operativo el tope por contribuyente y la que sostienen los campos congelados
   `sharing_share` y `prorated_contributions`. §6.4 y §6.5 fijan el punto donde las dos lecturas
   posibles divergen.
8. **Divisor a salvo de cero** (ADR 003 §3.e.4): `taxpayers_sharing_deduction` es el número de
   contribuyentes con derecho y se blinda con `Integer.max of (n, 1)`, de modo que `0` y `-1` dan una
   cuota entera (§6.10, §6.11). La cuota de titularidad se acota en `[0, 1]` (ADR 003 §3.e.2), lo que
   con un entero ya blindado siempre da `1`.
9. **Suelo `$0` en la deducción y en cada sumando por separado** (ADR 003 §4.1, «regla de las
   deducciones»): unas cuotas satisfechas negativas (dato fuera de dominio) no pueden producir una
   deducción negativa que sume a la cuota. §8.1 y §8.2 lo fijan.
10. **Sin `label`/`exception` en este artículo.** Los requisitos del art. 5.2 (hijo menor de cuatro
    años al que sea de aplicación el mínimo por descendiente), del art. 10.3.c) (ayudas análogas de
    la Junta) y del art. 10.1 (límite de renta) son **acumulativos**: ninguno prevalece sobre otro y
    todos se resuelven en un importe nulo. §7 comprueba que cada uno anula por separado, con el resto
    cumplido, y §7.3 que dos requisitos fallidos a la vez no producen ni un importe distinto de cero
    ni un `Conflict` (AGENTS.md §1.2).
11. **Clases de entrada del ticket.** `negative_money` se acredita con importes negativos literales
    (§8.1, §8.2 y §8.3) y `zero_divisor` con `definition result.taxpayers_sharing_deduction equals 0`
    (§6.10 y §6.11). `empty_and_singleton_list` y `boundary_dates` no aplican: la *metadata*
    congelada no declara ninguna lista ni ninguna fecha. La fecha de devengo, la edad del hijo menor
    de cuatro años y la condición «al que sea de aplicación el mínimo por descendiente» viajan en
    `child_under_four_at_accrual_date`, que es una atestación booleana del llamador (ADR 003 §4.4):
    por eso el umbral «cuatro años» se prueba por sus dos lados lógicos (`true`/`false`) y no por
    fechas.

## 2. Aritmética a mano

### 2.1 Fórmula

```text
base imponible total  = general_tax_base + savings_tax_base
renta computable      = base imponible total − state_personal_and_family_allowance
income_limit_met      = renta computable <= 18.900,00 (Individual) | <= 31.500,00 (Joint)
requirements_met      = child_under_four_at_accrual_date and not (analogous_public_aid_received)
cuota prorrateada     = max(household_employee_social_security_contributions, 0) / max(n, 1)
importe               = min(15 % × cuota prorrateada, 300,00)
deducción             = importe si (income_limit_met and requirements_met); 0,00 si no
```

### 2.2 Límite de renta del art. 10.1

| Umbral | Modo | u − 0,01 | u | u + 0,01 |
| :--- | :--- | ---: | ---: | ---: |
| `$18,900.00` | Individual | 18.899,99 → aplica | 18.900,00 → aplica | 18.900,01 → no aplica |
| `$31,500.00` | Joint | 31.499,99 → aplica | 31.500,00 → aplica | 31.500,01 → no aplica |

### 2.3 15 % y tope de `$300.00` (un solo contribuyente)

| Cuotas satisfechas | 15 % exacto | Tope | Importe |
| ---: | ---: | :--- | ---: |
| `$0.00` | 0,0000 | no muerde | `$0.00` |
| `$0.01` | 0,0015 | no muerde | `$0.00` |
| `$1,000.11` | 150,0165 | no muerde | `$150.02` |
| `$1,111.11` | 166,6665 | no muerde | `$166.67` |
| `$1,234.56` | 185,1840 | no muerde | `$185.18` |
| `$1,333.33` | 199,9995 | no muerde | `$200.00` |
| `$1,999.93` | 299,9895 | no muerde | `$299.99` |
| `$1,999.99` | 299,9985 | no muerde | `$300.00` |
| `$2,000.00` | 300,0000 | iguala el tope | `$300.00` |
| `$2,000.07` | 300,0105 | muerde | `$300.00` |
| `$6,000.00` | 900,0000 | muerde | `$300.00` |

### 2.4 Prorrateo del art. 10.3.a)

| Cuotas | `n` | Cuota prorrateada | 15 % de la cuota | Tope | Importe |
| ---: | ---: | ---: | ---: | :--- | ---: |
| `$2,000.00` | 1 | 2.000,00 | 300,0000 | iguala | `$300.00` |
| `$1,000.00` | 2 | 500,00 | 75,0000 | no | `$75.00` |
| `$2,000.00` | 2 | 1.000,00 | 150,0000 | no | `$150.00` |
| `$4,000.00` | 2 | 2.000,00 | 300,0000 | iguala | `$300.00` |
| `$6,000.00` | 2 | 3.000,00 | 450,0000 | muerde | `$300.00` |
| `$8,000.00` | 2 | 4.000,00 | 600,0000 | muerde | `$300.00` |
| `$1,000.10` | 3 | 333,366666… | 50,0050 | no | `$50.01` |
| `$3,000.00` | 3 | 1.000,00 | 150,0000 | no | `$150.00` |
| `$1,200.00` | 4 | 300,00 | 45,0000 | no | `$45.00` |
| `$2,000.00` | 0 → 1 | 2.000,00 | 300,0000 | iguala | `$300.00` |
| `$10,000.00` | 0 → 1 | 10.000,00 | 1.500,0000 | muerde | `$300.00` |

## 3. Art. 10.1 — límite de `$18,900.00` en tributación individual

Los tres primeros casos concentran la renta computable en un solo campo
(`general_tax_base` = umbral, `savings_tax_base` y mínimo a `$0.00`) para fijar el valor exacto del
umbral; los tres siguientes la reparten entre las tres entradas para probar que el módulo suma las
dos bases y **resta** el mínimo.

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Individual_Limit_Under:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Individual_Limit_Under:
  # u - 0,01 del umbral individual: renta computable 18.899,99 + 0,00 - 0,00 =
  # 18.899,99, que no supera 18.900,00. Cuotas 1.000,00 -> 15 % = 150,0000, por
  # debajo del tope: deducción 150,00.
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $18,899.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Individual_Limit_At:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Individual_Limit_At:
  # u del umbral individual: 18.900,00 + 0,00 - 0,00 = 18.900,00 exacto. «Supere»
  # excluye solo lo que es mayor, así que el valor exacto SÍ cumple (ADR 003 §1.1).
  # 15 % de 1.000,00 = 150,00.
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $18,900.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Individual_Limit_Over:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Individual_Limit_Over:
  # u + 0,01: 18.900,01 supera el umbral, no hay derecho y la deducción es cero
  # aunque las cuotas satisfechas sean las mismas que en los dos casos anteriores.
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $18,900.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Individual_Sum_Under:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Individual_Sum_Under:
  # Suma repartida: 20.000,00 + 8.899,99 = 28.899,99; menos el mínimo 10.000,00 =
  # 18.899,99, un céntimo por debajo del umbral. 15 % de 1.000,00 = 150,00.
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $8,899.99
  definition result.state_personal_and_family_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Individual_Sum_At:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Individual_Sum_At:
  # 20.000,00 + 8.900,00 = 28.900,00; menos 10.000,00 = 18.900,00 exacto: cumple.
  # 15 % de 1.000,00 = 150,00.
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $8,900.00
  definition result.state_personal_and_family_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Individual_Sum_Over:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Individual_Sum_Over:
  # 20.000,00 + 8.900,01 = 28.900,01; menos 10.000,00 = 18.900,01: supera el
  # umbral en un céntimo y no hay deducción.
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $8,900.01
  definition result.state_personal_and_family_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

### 3.4 El mínimo personal y familiar resta (no suma)

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Allowance_Is_Subtracted:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Allowance_Is_Subtracted:
  # 25.000,00 + 0,00 = 25.000,00; menos el mínimo 6.500,00 = 18.500,00, que no
  # supera 18.900,00: la deducción procede. Si el módulo sumara el mínimo saldría
  # 31.500,00 y no habría deducción: 15 % de 1.000,00 = 150,00.
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $6,500.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Negative_Savings_Exact:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Negative_Savings_Exact:
  # La base del ahorro puede ser negativa (pérdidas patrimoniales): 20.000,00 +
  # (-1.100,00) - 0,00 = 18.900,00 exacto, que cumple el límite. 150,00.
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals -$1,100.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```

### 3.5 El umbral de la conjunta no se extiende a la individual

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Individual_No_Joint_Extension:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Individual_No_Joint_Extension:
  # 30.000,00 + 1.000,00 - 0,00 = 31.000,00 en declaración INDIVIDUAL: cabe en los
  # 31.500 de la conjunta pero supera los 18.900 de la individual, luego no hay
  # deducción. Un módulo que comparara siempre con 31.500 diría 150,00.
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

## 4. Art. 10.1 — límite de `$31,500.00` en tributación conjunta

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Joint_Limit_Under:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Joint_Limit_Under:
  # u - 0,01 del umbral de la conjunta: 31.499,99 + 0,00 - 0,00 = 31.499,99, no
  # supera 31.500,00. 15 % de 1.000,00 = 150,00.
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $31,499.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Joint_Limit_At:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Joint_Limit_At:
  # u de la conjunta: 31.500,00 + 0,00 - 0,00 = 31.500,00 exacto, que cumple
  # («supere» es > , ADR 003 §1.1). 15 % de 1.000,00 = 150,00.
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $31,500.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Joint_Limit_Over:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Joint_Limit_Over:
  # u + 0,01 de la conjunta: 31.500,01 supera el límite y no hay deducción.
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $31,500.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Joint_Sum_With_Allowance_At:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Joint_Sum_With_Allowance_At:
  # 40.000,00 + 2.000,00 = 42.000,00; menos el mínimo 10.500,00 = 31.500,00 exacto
  # en conjunta: cumple. 15 % de 1.000,00 = 150,00.
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $10,500.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```

### 4.4 La conjunta usa 31.500, no 18.900

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Joint_Uses_Joint_Limit:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Joint_Uses_Joint_Limit:
  # 20.000,00 + 0,00 - 0,00 = 20.000,00 en declaración CONJUNTA: supera los 18.900
  # de la individual pero no los 31.500 de la conjunta, así que la deducción
  # procede. 15 % de 1.000,00 = 150,00.
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```

## 5. El 15 % y el tope de `$300.00` (art. 5.2)

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Contributions_Zero:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Contributions_Zero:
  # El cero de la deducción: cuotas satisfechas 0,00 -> 15 % = 0,0000 -> 0,00.
  definition result.household_employee_social_security_contributions equals $0.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Contributions_One_Cent:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Contributions_One_Cent:
  # Un céntimo de cuotas: 0,01 × 15 % = 0,0015, que redondeado al céntimo es 0,00.
  definition result.household_employee_social_security_contributions equals $0.01
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Fifteen_Percent_Product:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Fifteen_Percent_Product:
  # 1.234,56 × 15 % = 185,1840 -> 185,18. Discrimina el 15 % de cualquier otro
  # porcentaje y el redondeo al céntimo.
  definition result.household_employee_social_security_contributions equals $1,234.56
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $185.18
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Fifteen_Percent_Half_Up:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Fifteen_Percent_Half_Up:
  # 1.111,11 × 15 % = 166,6665 -> la mitad exacta sube: 166,67. Si el módulo
  # truncara daría 166,66 y si redondeara a la baja también.
  definition result.household_employee_social_security_contributions equals $1,111.11
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $166.67
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Fifteen_Percent_Exact_Half:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Fifteen_Percent_Exact_Half:
  # 1.333,33 × 15 % = 199,9995 -> 200,00. El céntimo de la mitad se adelanta.
  definition result.household_employee_social_security_contributions equals $1,333.33
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Percent_Decomposition:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Percent_Decomposition:
  # 1.000,11 × 15 % = 150,0165 -> 150,02: el producto no es exacto al céntimo y
  # obliga a redondear una sola vez al final de la cadena.
  definition result.household_employee_social_security_contributions equals $1,000.11
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.02
```

### 5.7 El tope de `$300.00` en su frontera (cuotas de 2.000,00 euros = 15 % exacto)

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Cap_Under:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Cap_Under:
  # u - 0,01 del tope expresado en cuotas: 1.999,93 × 15 % = 299,9895 -> 299,99.
  # Es el último céntimo de deducción por debajo de 300,00.
  definition result.household_employee_social_security_contributions equals $1,999.93
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $299.99
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Cap_Product_Rounds_To_At:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Cap_Product_Rounds_To_At:
  # 1.999,99 × 15 % = 299,9985 -> 300,00 sin que el tope llegue a morder: el
  # redondeo a la mitad al alza ya deja el importe en el máximo.
  definition result.household_employee_social_security_contributions equals $1,999.99
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Cap_At:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Cap_At:
  # u del tope expresado en cuotas: 2.000,00 × 15 % = 300,0000 exacto, el máximo
  # legal (300 euros) ni más ni menos.
  definition result.household_employee_social_security_contributions equals $2,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Cap_Over:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Cap_Over:
  # u + 0,01 del tope expresado en cuotas: 2.000,07 × 15 % = 300,0105, que el
  # límite máximo recorta a 300,00 (Money.min, ADR 003 §3.c).
  definition result.household_employee_social_security_contributions equals $2,000.07
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Cap_Far_Over:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Cap_Far_Over:
  # 6.000,00 × 15 % = 900,0000 -> el tope deja la deducción en 300,00: el módulo
  # no puede devolver el 15 % cuando supera el máximo legal.
  definition result.household_employee_social_security_contributions equals $6,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $300.00
```

## 6. Prorrateo del art. 10.3.a) y divisor blindado

Se reparten las cuotas satisfechas por partes iguales entre los contribuyentes con derecho (Manual
de Renta, apdo. 1.7) y el 15 % se calcula sobre la cuota ya prorrateada; el tope de 300 euros se
aplica **después**, sobre el importe de cada declaración.

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Single_Taxpayer:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Single_Taxpayer:
  # Un solo contribuyente con derecho: la cuota prorrateada es la cuota entera.
  # 2.000,00 × 15 % = 300,0000 -> 300,00.
  definition result.household_employee_social_security_contributions equals $2,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Two_Below_Cap:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Two_Below_Cap:
  # Dos contribuyentes (matrimonio en gananciales): cuota prorrateada 1.000,00 / 2
  # = 500,00; 15 % = 75,0000, muy por debajo del tope -> 75,00 por declaración.
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.household_employee_contributions_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Two_At_Cap:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Two_At_Cap:
  # 2.000,00 / 2 = 1.000,00 de cuota prorrateada; 15 % = 150,0000 -> 150,00. Con
  # dos contribuyentes el 15 % de cada mitad no agota el tope.
  definition result.household_employee_social_security_contributions equals $2,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.household_employee_contributions_deduction = $150.00
```

### 6.4 El punto discriminante: el prorrateo se hace sobre las cuotas, no sobre el importe acotado

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Two_Four_Thousand:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Two_Four_Thousand:
  # 4.000,00 / 2 = 2.000,00 de cuota prorrateada; 15 % = 300,0000, exactamente el
  # tope -> 300,00 para esa declaración. La lectura contraria (acotar en 300,00 el
  # 15 % de las 4.000,00 enteras y prorratear después) daría 150,00: el Manual de
  # Renta atribuye las CUOTAS a los cónyuges (apdo. 1.7) y el tope de 300 euros
  # opera sobre la deducción de cada declaración.
  definition result.household_employee_social_security_contributions equals $4,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.household_employee_contributions_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Two_Six_Thousand:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Two_Six_Thousand:
  # 6.000,00 / 2 = 3.000,00; 15 % = 450,0000 -> el tope recorta a 300,00. Es la
  # única combinación en que el tope muerde después del prorrateo.
  definition result.household_employee_social_security_contributions equals $6,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.household_employee_contributions_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Two_Above_Cap:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Two_Above_Cap:
  # 8.000,00 / 2 = 4.000,00; 15 % = 600,0000 -> 300,00 por declaración. La suma de
  # las dos declaraciones (600,00) no supera el 15 % de las cuotas, y cada una
  # respeta el máximo de 300 euros.
  definition result.household_employee_social_security_contributions equals $8,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.household_employee_contributions_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Three_Single_Rounding:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Three_Single_Rounding:
  # Un solo redondeo para la cadena entera: 1.000,10 / 3 = 333,366666...; 15 % =
  # 50,0050 -> 50,01. Redondear dos veces (cuota y luego 15 %) daría 50,01 o
  # 50,00 según el orden; el céntimo correcto es el de la cadena completa.
  definition result.household_employee_social_security_contributions equals $1,000.10
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.household_employee_contributions_deduction = $50.01
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Three_Exact:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Three_Exact:
  # 3.000,00 / 3 = 1.000,00; 15 % = 150,0000 -> 150,00.
  definition result.household_employee_social_security_contributions equals $3,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.household_employee_contributions_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Four:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Four:
  # 1.200,00 / 4 = 300,00; 15 % = 45,0000 -> 45,00. La cuota de titularidad se
  # mantiene en [0, 1] (ADR 003 §3.e.2) y no se agota el tope.
  definition result.household_employee_social_security_contributions equals $1,200.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.household_employee_contributions_deduction = $45.00
```

### 6.10 `zero_divisor` — número de contribuyentes a cero

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Zero_Divisor:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Zero_Divisor:
  # Divisor cero: la cuota de titularidad no existe y se blinda con
  # Integer.max of (n, 1) (ADR 003 §3.e.4), de modo que el contribuyente único
  # deduce 2.000,00 × 15 % = 300,0000 -> 300,00 y el módulo no divide por cero.
  definition result.household_employee_social_security_contributions equals $2,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.household_employee_contributions_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Zero_Divisor_Ten_Thousand:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Zero_Divisor_Ten_Thousand:
  # Divisor cero con cuotas altas: 10.000,00 × 15 % = 1.500,0000 -> el tope deja
  # 300,00. Si el módulo dividiera por 0 la salida no existiría; si tratara el 0
  # como «sin contribuyentes» daría 0,00.
  definition result.household_employee_social_security_contributions equals $10,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.household_employee_contributions_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Negative_Divisor:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Sharing_Negative_Divisor:
  # Entero fuera de dominio (-1 contribuyente): el mismo blindaje da cuota 1, y
  # 2.000,00 × 15 % = 300,00. Nunca una cuota de titularidad negativa (ADR 003
  # §3.e.2: se acota en [0, 1]).
  definition result.household_employee_social_security_contributions equals $2,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals -1
  assertion result.household_employee_contributions_deduction = $300.00
```

## 7. Requisitos acumulativos: hijo menor de cuatro años y ayudas análogas

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Child_Under_Four_Missing:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Child_Under_Four_Missing:
  # Sin hijo menor de cuatro años a la fecha de devengo (o sin derecho al mínimo
  # por descendiente) no hay deducción, con las cuotas y la renta en orden: el
  # requisito del art. 5.2 anula por sí solo 300,00.
  definition result.household_employee_social_security_contributions equals $2,000.00
  definition result.child_under_four_at_accrual_date equals false
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Analogous_Aid_Received:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Analogous_Aid_Received:
  # Art. 10.3.c): se optó por las ayudas análogas de la Junta y se concedieron, así
  # que no se tiene derecho a la deducción aunque el hijo y la renta cumplan.
  definition result.household_employee_social_security_contributions equals $2,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Two_Requirements_Fail:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Two_Requirements_Fail:
  # Dos requisitos fallidos a la vez: el art. 5.2 exige el hijo y el art. 10.3.c)
  # prohíbe la ayuda percibida, y el texto no establece prelación entre ellos. El
  # importe es 0,00 y el módulo no puede devolver un Conflict: son condiciones
  # copulativas, no excepciones que se silencien (AGENTS.md §1.2).
  definition result.household_employee_social_security_contributions equals $2,000.00
  definition result.child_under_four_at_accrual_date equals false
  definition result.analogous_public_aid_received equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Income_And_Child_Fail:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Income_And_Child_Fail:
  # Límite de renta superado (25.000,00 > 18.900,00) y sin hijo menor de cuatro
  # años: tampoco aquí hay prelación que probar y el importe es 0,00.
  definition result.household_employee_social_security_contributions equals $2,000.00
  definition result.child_under_four_at_accrual_date equals false
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Aid_With_Sharing:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Aid_With_Sharing:
  # La incompatibilidad del art. 10.3.c) anula también cuando el prorrateo daría
  # 300,00 (4.000,00 / 2 = 2.000,00; 15 % = 300,0000): la ayuda no se compensa con
  # el reparto entre contribuyentes.
  definition result.household_employee_social_security_contributions equals $4,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Income_Exactly_Met:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Income_Exactly_Met:
  # Todo en el filo: renta computable 18.900,00 exacta (cumple), hijo menor de
  # cuatro años sí, sin ayudas, un solo contribuyente y cuotas de 2.000,00 ->
  # 15 % = 300,0000 -> 300,00. Es el caso de control del artículo.
  definition result.household_employee_social_security_contributions equals $2,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $18,900.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Only_Income_Fails:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Only_Income_Fails:
  # Único requisito fallido: la renta (25.000,00 > 18.900,00). Con cuotas de
  # 3.000,00 el 15 % sería 450,0000 y el tope 300,00, pero el límite de renta deja
  # la deducción en 0,00: el importe del tope no rescata el requisito.
  definition result.household_employee_social_security_contributions equals $3,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

## 8. Importes negativos (`negative_money`)

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Negative_Contributions:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Negative_Contributions:
  # Cuotas satisfechas negativas (dato fuera de dominio): una deducción en cuota
  # nunca es negativa, así que el sumando se acota en $0,00 (ADR 003 §4.1) y el
  # tope tampoco puede producir un importe negativo.
  definition result.household_employee_social_security_contributions equals -$1,234.56
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Negative_Contributions_Cent:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Negative_Contributions_Cent:
  # Un céntimo negativo: -0,01 × 15 % = -0,0015 quedaría por debajo de cero, y el
  # suelo de la deducción lo deja en 0,00, no en -0,00 ni en $0.01.
  definition result.household_employee_social_security_contributions equals -$0.01
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Negative_General_Base:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Negative_General_Base:
  # Base imponible general negativa (pérdidas): -5.000,00 + 0,00 - 0,00 =
  # -5.000,00, que no supera 18.900,00, así que el límite de renta se cumple. La
  # base negativa NO se acota a cero (ADR 003 §4.1: solo se acota la deducción) y
  # 15 % de 1.000,00 = 150,00.
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```

## 9. Casos de control

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Control_Comfortable:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Control_Comfortable:
  # Caso holgado: 8.000,00 + 1.000,00 - 2.000,00 = 7.000,00, muy por debajo del
  # umbral; cuotas 1.500,00 -> 15 % = 225,0000, sin tocar el máximo -> 225,00.
  definition result.household_employee_social_security_contributions equals $1,500.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $8,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $225.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Control_At_Old_Threshold:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction
scope Test_Oracle_CastileAndLeon_HouseholdEmployee_Control_At_Old_Threshold:
  # Control negativo del umbral vigente: 18.900,00 exactos con el mínimo ya restado
  # cumplen y dan 150,00, mientras que 18.900,01 no dan nada (§3.2 y §3.3). Las
  # cuotas se mantienen en 1.000,00 para que la diferencia sea solo del límite.
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $28,900.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```
