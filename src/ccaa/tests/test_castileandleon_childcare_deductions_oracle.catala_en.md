> Using CastileAndLeon_childcare_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CL-06 Deducción por cuidado de hijos menores: persona empleada del hogar y guarderías (art. 5.1)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo
es que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del
ticket.

Norma fijada: `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md` (BOCL-h-2013-90254, commit
`fc8b325b6bc25f43f1be19f97fd7af0dec512274`), artículo **5.1** (líneas 274-290), artículo **10.1**
(línea 474), artículo **10.3.a)** (línea 500) y artículo **10.3.c)** (línea 504). La interfaz que se
prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/castilla_y_leon.json`, con huella
`7f17ff81b92352f34b89856e052bf74568adb65ba1b7aa81da1c791cd71d912c`.

## 0. Texto de los artículos (cita literal)

### Art. 5.1 — cuidado de hijos

```text
1\. Los contribuyentes que por motivos de trabajo, por cuenta propia o ajena, tengan que dejar a sus hijos menores al cuidado de una persona empleada de hogar o en guarderías o centros escolares, podrán optar por deducirse una de las siguientes cantidades:

a) El 30 por 100 de las cantidades satisfechas en el período impositivo a la persona empleada del hogar, con el límite máximo de 322 euros.

b) El 100 por 100 de los gastos satisfechos de preinscripción y de matrícula, así como los gastos de asistencia en horario general y ampliado y los gastos de alimentación, siempre que se hayan producido por meses completos, en escuelas infantiles, centros y guarderías infantiles de la Comunidad de Castilla y León, inscritas en el registro de centros para la conciliación de la vida familiar y laboral, con el límite máximo de 1.320 euros.

En el supuesto de que el contribuyente tuviera derecho al incremento de la deducción estatal por maternidad a que se refiere el artículo 81.2 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, el importe de la misma minorará la cuantía determinada conforme al párrafo anterior. En este supuesto, el límite de 1.320 euros se verá reducido en la cantidad a que el contribuyente tuviera derecho por la deducción estatal.

Para la aplicación de esta deducción, deberán concurrir los siguientes requisitos:

a) Que a la fecha de devengo del impuesto los hijos a los que sea de aplicación el mínimo por descendiente tuvieran menos de 4 años de edad.

b) Que los progenitores que tienen derecho a la aplicación del mínimo por descendiente respecto a los hijos que cumplen los requisitos de la letra a) realicen una actividad por cuenta propia o ajena, por la cual estén dados de alta en el régimen correspondiente de la Seguridad Social o Mutualidad.

c) Que, en el supuesto de que la deducción sea aplicable por gastos de custodia por una persona empleada del hogar, ésta esté dada de alta en el Sistema Especial de Empleados de Hogar del Régimen General de la Seguridad Social.

El importe total de la deducción aplicada por ambos progenitores, más el importe en su caso, del incremento de la deducción estatal por maternidad, más la cuantía de las ayudas públicas percibidas por este concepto no podrá superar, para el mismo ejercicio, el importe total del gasto efectivo del mismo. En el caso de que el importe de todas las deducciones y ayudas públicas mencionadas superase el gasto satisfecho por la guardería, se minorará el importe máximo de la deducción en la cuantía necesaria.
```

### Art. 10.1 — límite de renta

```text
1\. Las deducciones reguladas en este capítulo, salvo las previstas en los artículos 3, 4, artículo 7 (apartado 2 y 3), artículo 8 y artículo 9 [letras f) y g)], no serán de aplicación a los contribuyentes cuya base imponible total, menos el mínimo personal y familiar, supere la cuantía de 18.900 euros en tributación individual o 31.500 euros en el caso de tributación conjunta.
```

### Art. 10.3.a) — prorrateo

```text
a) Cuando exista más de un contribuyente con derecho a practicar las deducciones establecidas en los artículos 3 a 5, ambos incluidos, el importe de las mismas se prorrateará en la declaración de cada uno de ellos.
```

### Art. 10.3.c) — incompatibilidad con ayudas análogas

```text
c) Las deducciones autonómicas reguladas en los artículos 4 y 5 son incompatibles con la percepción de ayudas y prestaciones públicas otorgadas por la Junta de Castilla y León de análoga naturaleza por causa de nacimiento o adopción, por cuidado de hijos menores o por conciliación. En el supuesto de que se hubiera optado por solicitar las mencionadas ayudas y prestaciones públicas otorgadas por la Junta de Castilla y León y se hubieran concedido, no se tendrá derecho a la aplicación de estas deducciones.
```

## 1. Convenciones con las que se fijan los valores esperados

Las convenciones son las del ADR 003 y las de la `catala-metadata` congelada; no se ha leído ninguna
implementación.

1. **«supere la cuantía de 18.900 euros / 31.500 euros»** (art. 10.1) → `> U` como causa de exclusión,
   es decir `<= U` para tener derecho (ADR 003 §1.1, fila «no supere / no exceda»). El valor exacto
   del umbral **cumple**; `U + 0,01` **no cumple**. El umbral depende de `filing_mode`:
   `18.900,00` en `Individual` y `31.500,00` en `Joint`.
2. **La magnitud limitada es la base imponible total menos el mínimo personal y familiar**, no cada
   base: `general + ahorro − mínimo` (art. 10.1, con la remisión del art. 10.2.h y 10.2.i que anota
   la metadata). La suma es algebraica: una base general negativa compensa a la del ahorro.
3. **«podrán optar por deducirse una de las siguientes cantidades»** (art. 5.1): la opción es del
   contribuyente, así que cada scope calcula su propia letra y el llamador entrega `$0` en la que no
   ejerce (nota del backlog y ADR 004 §2). Ningún caso de este fichero presume que un scope lea el
   resultado del otro.
4. **«El 30 por 100» (letra a) y «El 100 por 100» (letra b)** se aplican como `30%` y `100%` en
   `decimal` sobre las cantidades satisfechas y la conversión a `money` es **una sola**, al final
   (ADR 003 §3.d.1). En la letra a) el redondeo único se hace sobre `30% × gastos ÷ cotitulares`,
   nunca sobre un cociente ya convertido a `money`.
5. **«con el límite máximo de 322 euros» / «de 1.320 euros»** son topes sobre la deducción, no sobre
   la base: `Money.min` sobre importes legales en `money` (ADR 003 §3.b). Se aplican **después** del
   prorrateo de las cantidades satisfechas, porque el art. 10.3.a) prorratea «el importe» y la nota
   del backlog (Manual de Renta 2025) precisa que se prorratean las cantidades satisfechas
   «respetando, en todo caso, el límite máximo de la deducción»: el tope no se divide entre los
   cotitulares.
6. **El prorrateo del art. 10.3.a) es por partes iguales** (art. 61.1.ª LIRPF): cuota
   `1 ÷ max(cotitulares, 1)`, acotada en `[0, 1]` (ADR 003 §3.e.2) y con el divisor blindado por
   `Integer.max of (n, 1)`: `taxpayers_sharing_deduction` a `0` o negativo se comporta como `1`.
   Por eso los casos §7 (con `0` y con `-2`) y §13 (con `0`) esperan exactamente lo mismo que con
   `1`: la deducción íntegra, no una división por cero.
7. **«El importe de la misma minorará la cuantía determinada conforme al párrafo anterior»**
   (art. 5.1, párrafo tercero): en la letra b) el incremento estatal del art. 81.2 LIRPF se resta a
   la cuantía **después** de aplicar el tope de 1.320,00. La segunda frase del párrafo («el límite de
   1.320 euros se verá reducido en la cantidad a que el contribuyente tuviera derecho por la
   deducción estatal») es la misma operación vista desde el tope, porque
   `min(gastos, 1.320,00) − I = min(gastos − I, 1.320,00 − I)`: la deducción más el incremento estatal
   nunca supera `min(gastos, 1.320,00)`, que es la lectura literal y en el orden del precepto. La
   composición alternativa (`min(gastos, 1.320,00 − I) − I`, que descuenta `I` dos veces sobre el
   tope) da un importe menor; se abre como duda en el cierre del ticket.
8. **Suelo `$0` en toda deducción y en cada sumando** (ADR 003 §4.1, regla de las deducciones en
   cuota): una cantidad satisfecha o una base fuera de dominio no produce una deducción negativa.
9. **Tope del gasto efectivo** (art. 5.1, párrafo final): la deducción, más el incremento estatal del
   art. 81.2 y las ayudas públicas percibidas por este concepto, no puede superar el gasto efectivo;
   el exceso minora la deducción. En la letra a) los dos sumandos distintos de la deducción que la
   metadata recibe son las subvenciones públicas, así que el tope es
   `max($0, gastos − subvenciones)`. En la letra b) son tres: el incremento estatal, la deducción del
   otro progenitor y las ayudas, así que el tope es
   `max($0, gastos − incremento − otro progenitor − ayudas)`.
10. **Los requisitos del art. 5.1 son hechos acreditados del llamador**
    (`child_under_four_at_accrual_date`, `parents_registered_with_social_security`,
    `household_employee_registered_with_social_security`, `nursery_registered_for_work_life_balance`).
    El umbral de «cuatro años» se prueba por sus dos lados: un hijo que a la fecha de devengo aún no
    ha cumplido los 4 años (`true`) y otro que los cumple en la propia fecha de devengo (`false`,
    porque el precepto exige «menos de 4 años»). No hay entrada de fecha en la metadata, así que la
    frontera temporal la resuelve el llamador y el módulo solo recibe el hecho acreditado.
11. **`analogous_public_aid_received`** recoge el supuesto del art. 10.3.c) en que se optó por las
    ayudas de la Junta y se concedieron: anula el derecho en las dos letras. El «Bono Concilia» y las
    ayudas por reducción de jornada y excedencia **no** son análogos (Manual de Renta 2025, nota de la
    metadata) y no activan esta entrada; por eso no se modelan como casos propios: el llamador los
    entrega como `false`.
12. **Ni escala ni listas.** Este ticket no contiene ninguna escala autonómica ni cuadro con columna
    «cuota íntegra»; esa comprobación corresponde a W2-CL-01 (`CastileAndLeon_scale`) y aquí no se
    replica. La interfaz tampoco tiene listas ni fechas, así que las clases de entrada
    `empty_and_singleton_list` y `boundary_dates` no son aplicables (el backlog declara solo
    `negative_money` y `zero_divisor`).

## 2. Requisitos del art. 5.1 (letra a) — persona empleada del hogar

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51a_All_Requirements_Met:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art51a_All_Requirements_Met:
  # Todos los requisitos del art. 5.1 concurren y la base imponible total menos el mínimo
  # (15.000,00 − 0,00 = 15.000,00) no supera 18.900,00. Deducción: 30 % × 1.000,00 = 300,00,
  # por debajo del tope de 322,00 y del gasto efectivo (1.000,00 − 0,00).
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51a_Child_Four_Years_Old_At_Accrual:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art51a_Child_Four_Years_Old_At_Accrual:
  # Requisito a) del art. 5.1: «tuvieran menos de 4 años de edad» a la fecha de devengo. Un hijo
  # que cumple los 4 años en la propia fecha de devengo NO cumple el requisito (4 no es «menos
  # de 4»), y el llamador lo entrega como false. Deducción: 0,00.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals false
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51a_Parents_Not_Registered:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art51a_Parents_Not_Registered:
  # Requisito b) del art. 5.1: alta de los progenitores en el régimen correspondiente de la
  # Seguridad Social o Mutualidad. Sin alta no hay deducción: 0,00.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals false
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51a_Employee_Not_Registered:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art51a_Employee_Not_Registered:
  # Requisito c) del art. 5.1: la persona empleada del hogar debe estar dada de alta en el
  # Sistema Especial de Empleados de Hogar del Régimen General. Sin ese alta: 0,00.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals false
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art103c_Analogous_Aid_Received:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art103c_Analogous_Aid_Received:
  # Art. 10.3.c): si se optó por las ayudas de la Junta de Castilla y León de análoga naturaleza
  # y se concedieron, «no se tendrá derecho a la aplicación de estas deducciones». Deducción:
  # 0,00 aunque el gasto y el límite de renta sobren.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals true
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51a_All_Exclusions_At_Once:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art51a_All_Exclusions_At_Once:
  # Concurren a la vez los tres requisitos incumplidos del art. 5.1, la ayuda análoga del
  # art. 10.3.c) y el exceso del límite de renta del art. 10.1 (40.000,00 > 18.900,00). La
  # cadena de excepciones debe resolver sin conflicto y devolver 0,00 (AGENTS.md §1.2,
  # ADR 003 §3.f.3): la consecuencia es la misma para todos los supuestos.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals false
  definition result.parents_registered_with_social_security equals false
  definition result.household_employee_registered_with_social_security equals false
  definition result.analogous_public_aid_received equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $0.00
```

## 3. Letra a) — el 30 por 100 y el suelo $0

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51a_Thirty_Percent_Capped:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art51a_Thirty_Percent_Capped:
  # «El 30 por 100 de las cantidades satisfechas»: 30 % × 2.000,00 = 600,00, que supera el tope
  # de 322,00 y se queda en 322,00.
  definition result.household_employee_expenses equals $2,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $322.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51a_Zero_Expenses:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art51a_Zero_Expenses:
  # Punto inferior del tope: cantidades satisfechas de 0,00 → 30 % × 0,00 = 0,00. Evidencia de
  # la frontera $0 (AGENTS.md §3).
  definition result.household_employee_expenses equals $0
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51a_One_Cent_Expenses:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art51a_One_Cent_Expenses:
  # Frontera superior de $0: 30 % × 0,01 = 0,003, que redondeado al céntimo es 0,00 (el
  # resultado legal de un céntimo de gasto es cero). Evidencia de la frontera $0,01.
  definition result.household_employee_expenses equals $0.01
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51a_Thirty_Percent_With_Cents:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art51a_Thirty_Percent_With_Cents:
  # Redondeo único (ADR 003 §3.d.1): 30 % × 1.000,01 = 300,003 → 300,00.
  definition result.household_employee_expenses equals $1,000.01
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51a_Thirty_Percent_Rounding_Up:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art51a_Thirty_Percent_Rounding_Up:
  # 30 % × 333,33 = 99,999 → 100,00: el céntimo de la fracción se redondea al alza (mitad al
  # alza, ADR 003 §3.d.1), no se trunca (el truncamiento de §3.e es solo para los tipos
  # expresados con dos decimales).
  definition result.household_employee_expenses equals $333.33
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $100.00
```

## 4. Letra a) — frontera del tope de 322,00

El tope se alcanza cuando `30 % × gastos = 322,00`, es decir con `gastos = 1.073,3333…`. Los tres
puntos se fijan con las cantidades satisfechas que dan `321,99`, `322,00` y un valor ya recortado
por encima del tope.

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51a_Cap_322_Below:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art51a_Cap_322_Below:
  # u − 0,01 del tope: 30 % × 1.073,31 = 321,993 → 321,99 (por debajo de 322,00).
  definition result.household_employee_expenses equals $1,073.31
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $321.99
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51a_Cap_322_At:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art51a_Cap_322_At:
  # u del tope: 30 % × 1.073,33 = 321,999 → 322,00, justo en «el límite máximo de 322 euros».
  definition result.household_employee_expenses equals $1,073.33
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $322.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51a_Cap_322_Above:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art51a_Cap_322_Above:
  # u + 0,01 del tope: 30 % × 1.073,34 = 322,002 → recortado a 322,00 (no a 322,01).
  definition result.household_employee_expenses equals $1,073.34
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $322.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51a_Cap_322_Two_Cents_Below:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art51a_Cap_322_Two_Cents_Below:
  # 30 % × 1.073,32 = 321,996 → 322,00: con dos céntimos menos de gasto que el punto exacto
  # la deducción aún llega al tope por el redondeo al céntimo. Fija que la frontera del tope
  # está en el gasto (1.073,3333…) y no en un importe de gasto redondo.
  definition result.household_employee_expenses equals $1,073.32
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $322.00
```

## 5. Art. 10.1 — límite de renta en tributación individual (18.900,00)

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art101_Individual_Below:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art101_Individual_Below:
  # u − 0,01 del límite individual: 18.899,99 − 0,00 = 18.899,99 <= 18.900,00. Deducción:
  # 30 % × 1.000,00 = 300,00.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $18,899.99
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art101_Individual_At:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art101_Individual_At:
  # u del límite individual: 18.900,00 − 0,00 = 18.900,00. El precepto excluye solo a quien
  # «supere» la cuantía, así que el valor exacto cumple (ADR 003 §1.1). Deducción: 300,00.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $18,900.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art101_Individual_Above:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art101_Individual_Above:
  # u + 0,01 del límite individual: 18.900,01 − 0,00 = 18.900,01 > 18.900,00 → «no serán de
  # aplicación». Deducción: 0,00.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $18,900.01
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art101_Individual_Allowance_Brings_Under:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art101_Individual_Allowance_Brings_Under:
  # La magnitud limitada es la base total MENOS el mínimo: 25.000,00 + 1.000,00 − 7.100,01 =
  # 18.899,99 <= 18.900,00. Las dos bases juntas (26.000,00) superarían el umbral, pero el
  # mínimo personal y familiar lo reduce (art. 10.1). Deducción: 300,00.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.state_personal_and_family_allowance equals $7,100.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art101_Individual_Allowance_At:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art101_Individual_Allowance_At:
  # El mínimo deja la base justo en el umbral: 25.000,00 + 1.000,00 − 7.100,00 = 18.900,00.
  # Cumple. Deducción: 300,00.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.state_personal_and_family_allowance equals $7,100.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art101_Individual_Allowance_Over:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art101_Individual_Allowance_Over:
  # Un céntimo menos de mínimo deja la base por encima: 25.000,00 + 1.000,00 − 7.099,99 =
  # 18.900,01 > 18.900,00. Deducción: 0,00.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.state_personal_and_family_allowance equals $7,099.99
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $0.00
```

## 6. Art. 10.1 — límite de renta en tributación conjunta (31.500,00)

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art101_Joint_Below:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art101_Joint_Below:
  # u − 0,01 del límite de la conjunta: 31.499,99 − 0,00 = 31.499,99 <= 31.500,00.
  # Deducción: 300,00.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $31,499.99
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art101_Joint_At:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art101_Joint_At:
  # u del límite de la conjunta: 31.500,00 − 0,00 = 31.500,00. Cumple. Deducción: 300,00.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $31,500.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art101_Joint_Above:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art101_Joint_Above:
  # u + 0,01 del límite de la conjunta: 31.500,01 − 0,00 = 31.500,01 > 31.500,00.
  # Deducción: 0,00.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $31,500.01
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art101_Same_Base_Individual_Over:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art101_Same_Base_Individual_Over:
  # 25.000,00 supera el umbral individual (18.900,00) pero no el de la conjunta (31.500,00):
  # con filing_mode Individual la deducción es 0,00. Prueba que el umbral aplicable depende de
  # la modalidad de tributación del art. 10.1.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art101_Same_Base_Joint_Under:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art101_Same_Base_Joint_Under:
  # La misma base de 25.000,00 con filing_mode Joint queda por debajo de 31.500,00:
  # deducción 30 % × 1.000,00 = 300,00.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art101_Joint_Well_Above:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art101_Joint_Well_Above:
  # 40.000,00 supera también el umbral de la conjunta: 0,00.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $0.00
```

## 7. Art. 10.3.a) — prorrateo de las cantidades satisfechas (letra a)

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art103a_One_Taxpayer:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art103a_One_Taxpayer:
  # Un solo contribuyente con derecho: cuota 1 ÷ 1 = 1. 30 % × 1.000,00 = 300,00.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art103a_Two_Taxpayers:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art103a_Two_Taxpayers:
  # Dos contribuyentes con derecho: cuota 1 ÷ 2 = 0,5; cantidades prorrateadas 1.000,00 × 0,5 =
  # 500,00; 30 % × 500,00 = 150,00.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art103a_Cap_Not_Divided:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art103a_Cap_Not_Divided:
  # Se prorratean las cantidades satisfechas y el tope de 322,00 se respeta sin dividir:
  # 2.000,00 × 0,5 = 1.000,00; 30 % × 1.000,00 = 300,00 <= 322,00 → 300,00. La lectura
  # contraria (recortar primero al tope y dividir después) daría 322,00 ÷ 2 = 161,00.
  definition result.household_employee_expenses equals $2,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art103a_Three_Taxpayers:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art103a_Three_Taxpayers:
  # Tres contribuyentes: 30 % × 1.000,03 ÷ 3 = 300,009 ÷ 3 = 100,003 → 100,00.
  definition result.household_employee_expenses equals $1,000.03
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art103a_Two_Taxpayers_Single_Rounding:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art103a_Two_Taxpayers_Single_Rounding:
  # Caso que separa el redondeo único del doble (ADR 003 §3.d.1): 30 % × 500,03 ÷ 2 =
  # 150,009 ÷ 2 = 75,0045 → 75,00. Si se redondeara el cociente a money antes
  # (500,03 ÷ 2 = 250,015 → 250,02) el 30 % daría 75,006 → 75,01. El valor esperado es 75,00.
  definition result.household_employee_expenses equals $500.03
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art103a_Three_Taxpayers_Single_Rounding:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art103a_Three_Taxpayers_Single_Rounding:
  # Segundo caso que separa el redondeo único: 30 % × 500,05 ÷ 3 = 150,015 ÷ 3 = 50,005 →
  # 50,01. Con el cociente redondeado antes (500,05 ÷ 3 = 166,6833… → 166,68) el 30 % daría
  # 50,004 → 50,00. El valor esperado es 50,01 (ADR 003 §3.d.1).
  definition result.household_employee_expenses equals $500.05
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $50.01
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art103a_Zero_Taxpayers:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art103a_Zero_Taxpayers:
  # zero_divisor: `taxpayers_sharing_deduction` a 0. El divisor se blinda con
  # `Integer.max of (n, 1)`, de modo que la cuota es 1 ÷ 1 = 1 y la deducción es la misma que
  # con un solo contribuyente: 30 % × 1.000,00 = 300,00, no una división por cero.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art103a_Negative_Taxpayers:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art103a_Negative_Taxpayers:
  # zero_divisor por el otro lado: un número de contribuyentes negativo es un dato fuera de
  # dominio y `Integer.max of (n, 1)` lo lleva a 1 (ADR 003 §3.e.2): deducción
  # 30 % × 1.000,00 = 300,00.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals -2
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $300.00
```

## 8. Art. 5.1, párrafo final — tope del gasto efectivo (letra a)

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51a_Global_Cap_At:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art51a_Global_Cap_At:
  # u del tope: deducción 300,00 + subvenciones 700,00 = 1.000,00 = gasto efectivo, luego el
  # tope es 1.000,00 − 700,00 = 300,00 y la deducción se queda en 300,00 (igualar no minora).
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $700.00
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51a_Global_Cap_Below:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art51a_Global_Cap_Below:
  # u − 0,01 del tope: 1.000,00 − 699,99 = 300,01 > 300,00, así que la deducción sigue siendo
  # 300,00 (el tope no la minora).
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $699.99
  assertion result.household_employee_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51a_Global_Cap_Above:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art51a_Global_Cap_Above:
  # u + 0,01 del tope: 1.000,00 − 700,01 = 299,99 < 300,00. «Se minorará el importe máximo de
  # la deducción en la cuantía necesaria»: deducción 299,99.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $700.01
  assertion result.household_employee_childcare_deduction = $299.99
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51a_Global_Cap_Bites:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art51a_Global_Cap_Bites:
  # El tope del gasto muerde antes que el de 322,00: subvenciones de 350,00 sobre un gasto de
  # 500,00 dejan un tope de 150,00, y la cuantía del 30 % (30 % × 500,00 = 150,00) coincide.
  definition result.household_employee_expenses equals $500.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $350.00
  assertion result.household_employee_childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51a_Global_Cap_Floor_Zero:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Art51a_Global_Cap_Floor_Zero:
  # Ayudas públicas que superan el gasto: 1.000,00 − 2.000,00 = −1.000,00, acotado en 0,00
  # (ADR 003 §4.1). Deducción: 0,00.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $2,000.00
  assertion result.household_employee_childcare_deduction = $0.00
```

## 9. Importes negativos (clase `negative_money`)

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Negative_Expenses_Floor_Zero:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Negative_Expenses_Floor_Zero:
  # negative_money: cantidades satisfechas negativas (−100,00). 30 % × (−100,00) = −30,00 y el
  # tope del gasto es max(0,00; −100,00) = 0,00. La deducción es una minoración de cuota y
  # nunca es negativa: suelo $0 (ADR 003 §4.1). Deducción: 0,00.
  definition result.household_employee_expenses equals -$100.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Negative_Subventions:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Negative_Subventions:
  # negative_money: subvenciones de −100,00 (dato fuera de dominio). El tope del gasto es
  # 500,00 − (−100,00) = 600,00, que no muerde, y la cuantía es 30 % × 500,00 = 150,00.
  definition result.household_employee_expenses equals $500.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals -$100.00
  assertion result.household_employee_childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Negative_Base_Meets_Income_Limit:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonHouseholdEmployeeChildcareDeduction
scope Test_W2CL06_Oracle_Negative_Base_Meets_Income_Limit:
  # negative_money: base general de −5.000,00 más ahorro 0,00 menos mínimo 0,00 = −5.000,00,
  # que no «supera» 18.900,00. Deducción: 30 % × 1.000,00 = 300,00.
  definition result.household_employee_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.household_employee_registered_with_social_security equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.public_subventions_received equals $0
  assertion result.household_employee_childcare_deduction = $300.00
```

## 10. Letra b) — guarderías: el 100 por 100 y la frontera de 1.320,00

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Hundred_Percent_Plain:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Hundred_Percent_Plain:
  # «El 100 por 100 de los gastos»: 100 % × 1.000,00 = 1.000,00, por debajo del tope de
  # 1.320,00, sin incremento estatal ni otras ayudas. Deducción: 1.000,00.
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Cap_1320_Below:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Cap_1320_Below:
  # u − 0,01 del tope: 100 % × 1.319,99 = 1.319,99 < 1.320,00. Deducción: 1.319,99.
  definition result.nursery_expenses equals $1,319.99
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $1,319.99
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Cap_1320_At:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Cap_1320_At:
  # u del tope: 100 % × 1.320,00 = 1.320,00, justo en «el límite máximo de 1.320 euros».
  definition result.nursery_expenses equals $1,320.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $1,320.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Cap_1320_Above:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Cap_1320_Above:
  # u + 0,01 del tope: 100 % × 1.320,01 = 1.320,01 > 1.320,00 → se recorta a 1.320,00.
  definition result.nursery_expenses equals $1,320.01
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $1,320.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Zero_Expenses:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Zero_Expenses:
  # Punto inferior: gastos de 0,00 → 100 % × 0,00 = 0,00. Evidencia de la frontera $0.
  definition result.nursery_expenses equals $0
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_One_Cent_Expenses:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_One_Cent_Expenses:
  # Frontera $0,01: 100 % × 0,01 = 0,01 (el 100 por 100 no mueve el céntimo). Evidencia de la
  # frontera $0,01.
  definition result.nursery_expenses equals $0.01
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Nursery_Not_Registered:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Nursery_Not_Registered:
  # Art. 5.1.b): el centro debe estar «inscrito en el registro de centros para la conciliación
  # de la vida familiar y laboral». Si no lo está, deducción: 0,00.
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals false
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Child_Four_Years_Old_At_Accrual:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Child_Four_Years_Old_At_Accrual:
  # El requisito de edad del art. 5.1 se aplica igual a la letra b): un hijo que cumple los
  # 4 años en la fecha de devengo no es «menor de 4 años». Deducción: 0,00.
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals false
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Analogous_Aid_Received:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Analogous_Aid_Received:
  # Art. 10.3.c) en la letra b): ayuda análoga de la Junta concedida → no hay derecho a la
  # deducción. Deducción: 0,00 (el «Bono Concilia» no es análogo y no se modela).
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals true
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Income_Limit_At:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Income_Limit_At:
  # Art. 10.1 en la letra b), justo en el umbral individual: 18.900,00 − 0,00 = 18.900,00, que
  # no «supera»: deducción 1.000,00. La letra b) no está entre las excepciones del art. 10.1
  # (arts. 3, 4, 7.2 y 3, 8 y 9), así que el límite de renta le aplica igual que a la letra a).
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $18,900.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Income_Limit_Above:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Income_Limit_Above:
  # Art. 10.1 en la letra b), un céntimo por encima del umbral individual:
  # 18.900,01 − 0,00 = 18.900,01 > 18.900,00 → 0,00.
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $18,900.01
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Income_Limit_Joint_At:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Income_Limit_Joint_At:
  # Art. 10.1 en conjunta justo en el umbral: 31.500,00 − 0,00 = 31.500,00 → 1.000,00.
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $31,500.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Income_Limit_Joint_Above:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Income_Limit_Joint_Above:
  # Art. 10.1 en conjunta un céntimo por encima: 31.500,01 − 0,00 = 31.500,01 → 0,00.
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $31,500.01
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $0.00
```

## 11. Art. 5.1, párrafo tercero — incremento estatal del art. 81.2 LIRPF (letra b)

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Maternity_Increment_Subtracts:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Maternity_Increment_Subtracts:
  # «El importe de la misma minorará la cuantía»: 100 % × 1.000,00 = 1.000,00, menos el
  # incremento estatal de 200,00 → 800,00.
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $200.00
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $800.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Maternity_Increment_Exceeds_Expenses:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Maternity_Increment_Exceeds_Expenses:
  # El incremento (600,00) supera los gastos (500,00): 500,00 − 600,00 = −100,00, acotado en
  # 0,00 (ADR 003 §4.1). Deducción: 0,00.
  definition result.nursery_expenses equals $500.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $600.00
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Maternity_Increment_With_Cap:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Maternity_Increment_With_Cap:
  # Con gastos por encima del tope el incremento se resta una sola vez: la cuantía es
  # min(1.400,00; 1.320,00) = 1.320,00 y el incremento de 100,00 la minora → 1.220,00, que es
  # también el resultado de aplicar el límite reducido (1.320,00 − 100,00) a la cuantía ya
  # minorada (1.400,00 − 100,00 = 1.300,00). Lectura del párrafo tercero en su orden literal:
  # la deducción más el incremento estatal no supera 1.320,00.
  definition result.nursery_expenses equals $1,400.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $100.00
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $1,220.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Maternity_Increment_Equals_Cap:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Maternity_Increment_Equals_Cap:
  # Incremento igual al tope: 1.500,00 → min(1.500,00; 1.320,00) = 1.320,00, menos 1.320,00
  # de incremento → 0,00.
  definition result.nursery_expenses equals $1,500.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $1,320.00
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $0.00
```

## 12. Art. 5.1, párrafo final — tope del gasto efectivo (letra b)

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Global_Cap_No_Aids:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Global_Cap_No_Aids:
  # Sin ayudas ni deducción del otro progenitor el tope coincide con el gasto:
  # 1.000,00 − 0,00 − 0,00 − 0,00 = 1.000,00 y la deducción es 1.000,00.
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Global_Cap_Aids_At:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Global_Cap_Aids_At:
  # u del tope: ayudas de 200,00 → 1.000,00 − 200,00 = 800,00. Deducción: 800,00.
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $200.00
  assertion result.nursery_childcare_deduction = $800.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Global_Cap_Aids_Below:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Global_Cap_Aids_Below:
  # u − 0,01 del tope: ayudas de 199,99 → 1.000,00 − 199,99 = 800,01, que es el importe de la
  # deducción porque la cuantía del 100 % (1.000,00) lo supera. Deducción: 800,01.
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $199.99
  assertion result.nursery_childcare_deduction = $800.01
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Global_Cap_Aids_Above:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Global_Cap_Aids_Above:
  # u + 0,01 del tope: ayudas de 200,01 → 1.000,00 − 200,01 = 799,99. Deducción: 799,99.
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $200.01
  assertion result.nursery_childcare_deduction = $799.99
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Global_Cap_Other_Parent:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Global_Cap_Other_Parent:
  # «El importe total de la deducción aplicada por ambos progenitores»: la deducción del otro
  # progenitor (400,00) entra en el tope: 1.000,00 − 0,00 − 400,00 − 0,00 = 600,00, y la
  # deducción se queda en 600,00 porque 600,00 + 400,00 = 1.000,00 es todo el gasto.
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $400.00
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Global_Cap_Plus_Increment:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Global_Cap_Plus_Increment:
  # Los tres sumandos a la vez: gastos 1.000,00, incremento estatal 200,00 y ayudas 800,00 →
  # tope 1.000,00 − 200,00 − 0,00 − 800,00 = 0,00. La cuantía del 100 % minorada es
  # 1.000,00 − 200,00 = 800,00, pero el tope la deja en 0,00.
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $200.00
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $800.00
  assertion result.nursery_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Global_Cap_Floor_Zero:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Global_Cap_Floor_Zero:
  # La deducción del otro progenitor (1.400,00) supera el gasto: tope max(0,00;
  # 1.000,00 − 0,00 − 1.400,00 − 0,00) = 0,00. Deducción: 0,00 (ADR 003 §4.1).
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $1,400.00
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $0.00
```

## 13. Art. 10.3.a) — prorrateo en la letra b) y cierre de la cadena de excepciones

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art103a_Nursery_One_Taxpayer:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art103a_Nursery_One_Taxpayer:
  # Un solo contribuyente: 100 % × 2.000,00 = 2.000,00, recortado al tope de 1.320,00.
  definition result.nursery_expenses equals $2,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $1,320.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art103a_Nursery_Two_Taxpayers:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art103a_Nursery_Two_Taxpayers:
  # Dos contribuyentes: gastos prorrateados 1.000,00 × 0,5 = 500,00; 100 % × 500,00 = 500,00.
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art103a_Nursery_Cap_Not_Divided:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art103a_Nursery_Cap_Not_Divided:
  # El tope de 1.320,00 se respeta sin dividir: 2.640,00 × 0,5 = 1.320,00 y 100 % × 1.320,00 =
  # 1.320,00. La lectura contraria (recortar al tope y dividir después) daría 660,00.
  definition result.nursery_expenses equals $2,640.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $1,320.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art103a_Nursery_Zero_Taxpayers:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art103a_Nursery_Zero_Taxpayers:
  # zero_divisor en la letra b): `taxpayers_sharing_deduction` a 0 → `Integer.max of (n, 1)` = 1
  # → 100 % × 1.000,00 = 1.000,00, la misma deducción que con un titular.
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Negative_Nursery_Expenses_Floor_Zero:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Negative_Nursery_Expenses_Floor_Zero:
  # negative_money en la letra b): gastos de −100,00 → 100 % × (−100,00) = −100,00, que se
  # acota en 0,00, y tope max(0,00; −100,00 − 0,00 − 0,00 − 0,00) = 0,00. Deducción: 0,00.
  definition result.nursery_expenses equals -$100.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Negative_Nursery_Base_Meets_Income_Limit:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Negative_Nursery_Base_Meets_Income_Limit:
  # negative_money: base general de −5.000,00 → base total menos mínimo = −5.000,00, que no
  # «supera» 18.900,00. Deducción: 100 % × 1.000,00 = 1.000,00.
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_All_Exclusions_At_Once:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_All_Exclusions_At_Once:
  # Cierre de la cadena de excepciones de la letra b): concurren el requisito de edad
  # incumplido, el centro sin inscripción, la ayuda análoga del art. 10.3.c) y el exceso del
  # límite de renta (40.000,00 > 18.900,00). Debe resolver sin conflicto y dar 0,00.
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals false
  definition result.parents_registered_with_social_security equals false
  definition result.nursery_registered_for_work_life_balance equals false
  definition result.analogous_public_aid_received equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Joint_Threshold_Not_Individual:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Joint_Threshold_Not_Individual:
  # La misma base de 25.000,00 con filing_mode Joint queda por debajo de 31.500,00, así que
  # la letra b) da 100 % × 1.000,00 = 1.000,00 mientras que en tributación individual
  # (art. 10.1) daría 0,00.
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CL06_Oracle_Art51b_Individual_Same_Base_Zero:
  output result scope CastileAndLeon_childcare_deductions.CastileAndLeonNurseryChildcareDeduction
scope Test_W2CL06_Oracle_Art51b_Individual_Same_Base_Zero:
  # La misma base de 25.000,00 con filing_mode Individual supera 18.900,00: deducción 0,00.
  definition result.nursery_expenses equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.parents_registered_with_social_security equals true
  definition result.nursery_registered_for_work_life_balance equals true
  definition result.analogous_public_aid_received equals false
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  definition result.state_maternity_increment equals $0
  definition result.other_parent_deduction equals $0
  definition result.public_aids_received equals $0
  assertion result.nursery_childcare_deduction = $0.00
```
