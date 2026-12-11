> Using Valencia_childcare_and_reconciliation_deductions
> Using Fiscal_types

# Tests de frontera — W2-CV-06. Custodia de menores de tres años y conciliación del trabajo con la vida familiar (art. 4.Uno.e y f de la Ley 13/1997)

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo.

El ticket declara tres umbrales —3 años, 5 años y 15 %— y dos importes fijos, 297 y 460 euros. Los dos
importes se prueban en los tres puntos de frontera de `AGENTS.md` §3 como literales de dinero en los
bloques ```catala de este fichero: `$296.99`, `$297.00` y `$297.01` para el límite de la letra e), y
`$459.99`, `$460.00` y `$460.01` para el de la letra f). El céntimo inferior del límite de 297 euros
se alcanza por la rama del 15 por 100 —un gasto de `$1,979.93` da 296,9895, que redondea a 296,99— y
el céntimo inferior del de 460 euros por el tope de las cotizaciones. Los dos céntimos superiores no
son alcanzables, porque el límite de la letra e) no pasa de 297 euros y el importe de la letra f) no
pasa de 460 con doce meses y un solo menor, así que se fijan desde arriba con una cota estricta. El
`$0` se prueba en `$0` y en `$0.01`: el importe deducible más pequeño que no llega a un céntimo de
deducción —15 por 100 de `$0.01` son 0,0015— devuelve `$0`, y ninguna de las dos salidas es negativa.

El umbral del 15 por 100 se prueba además en el punto en que la rama del porcentaje iguala al límite
en euros: con un gasto de `$1,980.00` el 15 por 100 son 297,00 euros exactos, de modo que `$1,979.99`
—296,9985, que redondea igual— y `$1,980.01` —297,0015, que el límite recorta— fijan la frontera por
los dos lados.

Los umbrales de edad se prueban con la edad cumplida a la fecha de devengo (ADR 002 y ADR 003 §1.3):
la frontera de los tres años separa la letra e) —`completed_age < 3`— de la letra f)
—`completed_age >= 3`—, y la de los cinco años cierra la letra f), que exige un menor de edad
inferior a cinco. Los tests encadenan `Fiscal_types.CompletedAge` con fechas de fin de mes y con un 29
de febrero bisiesto, y derivan de la edad los dos datos que el `scope` recibe ya resueltos —los días
bajo tres años y el número de menores elegibles—, que es el contrato del llamador que el módulo
documenta.

Las clases de entrada del ticket se cubren al final: `empty_and_singleton_list` con la lista vacía de
gastos y con listas de un solo menor; `zero_divisor` con `period_days`, `qualifying_months` y los dos
campos de reparto entre declarantes a cero; `negative_money` con un gasto, unos días, unas
cotizaciones y un coeficiente negativos, ambos fuera de dominio, más la cota `> -$0.01` sobre las dos
salidas —el céntimo negativo más próximo a cero que admite `money` con dos decimales, de modo que «>
-$0.01» es exactamente «no es negativo»—; y `boundary_dates` con las fechas de fin de mes y el 29 de
febrero de los tests de edad.

## 1. Letra e) — frontera del límite de 297 euros

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Limite_297:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Limite_297:
  # Art. 4.Uno.e): «el 15 por 100 de las cantidades satisfechas, con un límite de 297 euros por cada
  # una de ellas». Con 2.000 euros de guardería el porcentaje daría 300,00 euros y el límite lo
  # recorta a 297,00: el umbral en su punto exacto, con el céntimo inferior y el superior.
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $2,000.00
       -- days_under_three: 365
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $297.00
  assertion result.childcare_deduction > $296.99
  assertion result.childcare_deduction < $297.01
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Centimo_Inferior_296_99:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Centimo_Inferior_296_99:
  # El céntimo inferior del límite por la rama del porcentaje: 15 por 100 de 1.979,93 euros son
  # 296,9895, que redondean a 296,99 con el único redondeo de la cadena (ADR 003 §3.d.1). El límite
  # de 297 euros no llega a recortar, así que el importe es el del porcentaje.
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $1,979.93
       -- days_under_three: 365
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $296.99
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Nunca_Supera_297_01:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Nunca_Supera_297_01:
  # El céntimo superior del límite no es alcanzable: el tope de 297 euros se aplica antes de la
  # conversión a `money` y con un gasto desorbitado sigue topando en 297,00. La cota se fija desde
  # arriba para que un módulo que devolviera el céntimo de más falle el test.
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $9,999.99
       -- days_under_three: 365
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $297.00
  assertion result.childcare_deduction < $297.01
```

## 2. Letra e) — frontera del 15 por 100 contra el límite en euros

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Quince_Por_Ciento_Justo_En_El_Limite:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Quince_Por_Ciento_Justo_En_El_Limite:
  # El punto en que las dos ramas del mínimo se tocan: 15 por 100 de 1.980,00 euros son 297,00
  # euros, exactamente el límite. Por debajo manda el porcentaje y por encima el límite.
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $1,980.00
       -- days_under_three: 365
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $297.00
  assertion result.childcare_deduction > $296.99
  assertion result.childcare_deduction < $297.01
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Un_Centimo_Antes_Del_Cruce:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Un_Centimo_Antes_Del_Cruce:
  # Un céntimo de gasto menos que el cruce: 15 por 100 de 1.979,99 euros son 296,9985, que redondean
  # a 297,00 porque `money` redondea al céntimo más próximo. La frontera del porcentaje no cambia el
  # resultado hasta el céntimo siguiente de gasto, y eso es lo que fija este caso.
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $1,979.99
       -- days_under_three: 365
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $297.00
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Un_Centimo_Despues_Del_Cruce:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Un_Centimo_Despues_Del_Cruce:
  # Un céntimo de gasto más que el cruce: 15 por 100 de 1.980,01 euros son 297,0015, que el límite
  # de 297 euros recorta. El mínimo se toma contra el límite y no al revés (ADR 005 §12).
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $1,980.01
       -- days_under_three: 365
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $297.00
```

## 3. Letra e) — minoración del límite, prorrateo por días y reparto entre declarantes

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Caso_De_Control_ADR_005:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Caso_De_Control_ADR_005:
  # Caso de control obligatorio del ADR 005 §12: 1.000 euros de guardería con el coeficiente 0,5 del
  # art. 4.Cinco —el de la base liquidable de 28.500 euros— dan min(150,00; 297 × 0,5 = 148,50) =
  # 148,50 euros, y no los 75,00 que saldrían si el coeficiente minorara el resultado ya topado.
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $1,000.00
       -- days_under_three: 365
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.childcare_deduction = $148.50
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Prorrateo_Por_Dias_182:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Prorrateo_Por_Dias_182:
  # «El límite de esta deducción se prorrateará por el número de días del periodo impositivo en que
  # el niño o niña sea menor de 3 años»: 297 × 182 ÷ 365 = 148,0931506…, que redondea a 148,09. El
  # 15 por 100 de 2.000 euros (300,00) queda muy por encima, así que la deducción es el límite.
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $2,000.00
       -- days_under_three: 182
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $148.09
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Dos_Declarantes_Por_El_Mismo_Menor:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Dos_Declarantes_Por_El_Mismo_Menor:
  # «Cuando dos contribuyentes declarantes tengan derecho a la aplicación de esta deducción por el
  # mismo menor, su límite se prorrateará entre ellos por partes iguales»: el límite de 297 euros se
  # divide en 148,50 y el 15 por 100 de 2.000 euros (300,00) topa contra él.
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $2,000.00
       -- days_under_three: 365
       -- taxpayers_sharing_deduction: 2
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $148.50
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Dos_Menores_Redondeo_Unico:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Dos_Menores_Redondeo_Unico:
  # ADR 003 §3.d.1 y la nota de redondeo del ticket: el límite minorado por el coeficiente 0,99999
  # vale 296,99703 por menor, y la suma de los dos —593,99406— redondea a 593,99 con el único
  # redondeo de la lista. Redondear cada menor antes de sumar daría 297,00 + 297,00 = 594,00, un
  # céntimo más.
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $2,000.00
       -- days_under_three: 365
       -- taxpayers_sharing_deduction: 1
     };
     Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $2,000.00
       -- days_under_three: 365
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.99999
  assertion result.childcare_deduction = $593.99
```

## 4. Letra e) — supuestos sin deducción y frontera de los tres años

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Sin_Actividad_Por_Cuenta_Ajena:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Sin_Actividad_Por_Cuenta_Ajena:
  # Art. 4.Uno.e).1: «Que las personas con el parentesco o función a que se refiere el primer párrafo
  # desarrollen actividades por cuenta propia o ajena» es requisito de la deducción; sin él no hay
  # importe aunque el gasto y el límite estén completos.
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $2,000.00
       -- days_under_three: 365
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Limite_De_Renta_No_Cumplido:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Limite_De_Renta_No_Cumplido:
  # Art. 4.Uno.e).2, que remite al párrafo primero del apartado cuatro: superados los 30.000 euros en
  # tributación individual —o los 47.000 en conjunta— no hay deducción por custodia.
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $2,000.00
       -- days_under_three: 365
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Cero_Dias_Bajo_Tres_Anios:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Cero_Dias_Bajo_Tres_Anios:
  # Frontera inferior del umbral de los tres años: el menor cumple los tres años el primer día del
  # período, de modo que no hay ningún día del período en que sea «menor de 3 años». El límite
  # prorrateado es cero y con él la deducción.
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $2,000.00
       -- days_under_three: 0
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Tres_Dias_Bajo_Tres_Anios:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Tres_Dias_Bajo_Tres_Anios:
  # Frontera superior del mismo umbral, medida en días: tres días bajo tres años dan un límite de
  # 297 × 3 ÷ 365 = 2,4410958…, que redondea a 2,44. Un solo día de más y el importe cambia, que es
  # lo que el prorrateo por días del precepto mide.
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $2,000.00
       -- days_under_three: 3
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $2.44
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Solo_Un_Centimo_De_Gasto:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Solo_Un_Centimo_De_Gasto:
  # Frontera inferior del gasto deducible, el `$0.01` de `AGENTS.md` §3: el 15 por 100 de un céntimo
  # son 0,0015 euros, que redondean a cero. La deducción es `$0` y nunca negativa.
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $0.01
       -- days_under_three: 365
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $0
  assertion result.childcare_deduction > -$0.01
```

## 5. Letra e) — edad cumplida en la frontera de los tres años

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Edad_Tres_Anios_Cumplidos_Fin_De_Anio:
  output age scope Fiscal_types.CompletedAge
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Edad_Tres_Anios_Cumplidos_Fin_De_Anio:
  # Frontera del umbral de los tres años por el lado de la letra e): el menor nace el 31 de diciembre
  # de 2023 y cumple los tres años el 31 de diciembre de 2026, la fecha de devengo, así que ya no es
  # «menor de 3 años» en ningún día del período (ADR 002 y ADR 003 §1.3: «menor de N años» es
  # `completed_age < N`) y el llamador entrega cero días. La fecha de nacimiento es fin de mes, que es
  # donde se rompen los aniversarios (ADR 003 §2.2).
  definition age.birth_date equals |2023-12-31|
  definition age.reference_date equals |2026-12-31|
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $2,000.00
       -- days_under_three: (if age.completed_age < 3 then 365 else 0)
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion age.completed_age = 3
  assertion result.childcare_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Edad_Dos_Anios_Cumplidos_Fin_De_Anio:
  output age scope Fiscal_types.CompletedAge
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Edad_Dos_Anios_Cumplidos_Fin_De_Anio:
  # El otro lado de la misma frontera: el menor nace el 31 de diciembre de 2024, tiene dos años
  # cumplidos a la fecha de devengo de 2026 y sigue siendo «menor de 3 años» los 365 días del
  # período. El límite íntegro de 297 euros recorta el 15 por 100 de 2.000 euros.
  definition age.birth_date equals |2024-12-31|
  definition age.reference_date equals |2026-12-31|
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $2,000.00
       -- days_under_three: (if age.completed_age < 3 then 365 else 0)
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion age.completed_age = 2
  assertion result.childcare_deduction = $297.00
```

## 6. Letra f) — importe de 460 euros y tope de las cotizaciones

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Importe_460:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Importe_460:
  # Art. 4.Uno.f): 460 euros por cada menor de tres a cinco años, con los doce meses del período y
  # las cotizaciones de la ventana por encima del importe. Es el umbral en su punto exacto, con el
  # céntimo inferior y el superior.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $460.00
  assertion result.work_family_reconciliation_deduction > $459.99
  assertion result.work_family_reconciliation_deduction < $460.01
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Centimo_Inferior_459_99:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Centimo_Inferior_459_99:
  # El céntimo inferior del importe lo alcanza el tope de las cotizaciones: con 459,99 euros
  # devengados en la ventana de tres a cinco años, el importe legal de 460 euros queda recortado.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $459.99
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $459.99
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Nunca_Supera_460_01:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Nunca_Supera_460_01:
  # El céntimo superior no es alcanzable con un solo menor y doce meses: el importe legal topa en
  # 460,00 por mucho que las cotizaciones sean mayores. La cota se fija desde arriba.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $9,999.99
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $460.00
  assertion result.work_family_reconciliation_deduction < $460.01
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Seis_Meses_Proporcional:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Seis_Meses_Proporcional:
  # «La deducción se calculará de forma proporcional al número de meses en que se cumplan los
  # requisitos anteriores»: 460 × 6 ÷ 12 = 230,00 euros.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 6
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $230.00
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Siete_Meses_Fraccion:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Siete_Meses_Fraccion:
  # El prorrateo por meses no da céntimos exactos en todos los casos: 460 × 7 ÷ 12 = 268,3333…, que
  # redondea a 268,33 con el único redondeo de la cadena (ADR 003 §3.d.1).
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 7
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $268.33
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Coeficiente_Mitad_Minora_El_Importe:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Coeficiente_Mitad_Minora_El_Importe:
  # ADR 005 §12 sobre la letra f): el coeficiente del art. 4.Cinco minora el importe de 460 euros y
  # no el tope de las cotizaciones, que se computan «por sus importes íntegros». 460 × 0,5 = 230,00.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $230.00
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Coeficiente_No_Minora_Las_Cotizaciones:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Coeficiente_No_Minora_Las_Cotizaciones:
  # El tope de las cotizaciones no se minora nunca: con el coeficiente 0,5 el importe baja a 230,00
  # pero las cotizaciones siguen topando por su importe íntegro, así que con 240,00 devengados manda
  # el importe (230,00) y no una cotización mermada a la mitad (ADR 005 §12 y el párrafo quinto de la
  # letra, que las computa «por sus importes íntegros»).
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $240.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $230.00
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Dos_Menores:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Dos_Menores:
  # «460 euros por cada hijo o hija o persona acogida»: dos menores de tres a cinco años con los
  # doce meses cumplidos devengan 460 × 2 = 920,00 euros, por debajo de las cotizaciones.
  definition result.eligible_children_count equals 2
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $920.00
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Dos_Menores_Redondeo_Unico:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Dos_Menores_Redondeo_Unico:
  # ADR 003 §3.d.1: 460 × 0,99999 × 2 = 919,9908, que redondea a 919,99 con el único redondeo de la
  # cadena. Redondear el importe de cada menor antes de sumar daría 460,00 + 460,00 = 920,00.
  definition result.eligible_children_count equals 2
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $5,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.99999
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $919.99
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Dos_Declarantes_Mismo_Menor:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Dos_Declarantes_Mismo_Menor:
  # «Cuando existan varios contribuyentes declarantes con derecho a la aplicación de esta deducción
  # con respecto a una misma persona, su importe se prorrateará entre ellos por partes iguales»:
  # 460 ÷ 2 = 230,00 euros por declarante, con las cotizaciones por encima.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.work_family_reconciliation_deduction = $230.00
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Reparto_Antes_Del_Tope:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Reparto_Antes_Del_Tope:
  # El orden de las dos operaciones del último párrafo: el importe se reparte entre los declarantes y
  # se topa DESPUÉS en las cotizaciones, que es lo que fija la spec congelada. Con 300,00 euros de
  # cotizaciones y dos declarantes el importe repartido es 230,00 y el tope no llega a operar; si el
  # tope se aplicara antes del reparto, cada uno cobraría 150,00.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $300.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.work_family_reconciliation_deduction = $230.00
```

## 7. Letra f) — supuestos sin deducción y frontera de los cinco años

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Limite_De_Renta_No_Cumplido:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Limite_De_Renta_No_Cumplido:
  # Art. 4.Uno.f).3, que remite al párrafo primero del apartado cuatro: superados los límites de renta
  # no hay deducción por conciliación.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Ningun_Menor_En_La_Ventana:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Ningun_Menor_En_La_Ventana:
  # «mayor de tres años y menor de cinco años»: sin ningún menor en esa ventana de edad —o con todos
  # fuera de ella— no hay importe que multiplicar y la deducción es `$0`.
  definition result.eligible_children_count equals 0
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Cero_Meses:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Cero_Meses:
  # Frontera inferior del prorrateo por meses: sin ningún mes en que se cumplan los requisitos el
  # importe proporcional es cero.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 0
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Edad_Tres_Anios_Incluido:
  output age scope Fiscal_types.CompletedAge
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Edad_Tres_Anios_Incluido:
  # Frontera inferior del umbral de los tres años por el lado de la letra f): el menor nace el 31 de
  # diciembre de 2021 y cumple tres años el 31 de diciembre de 2024, así que ya es «mayor de tres
  # años» (ADR 002: `completed_age >= 3`) y entra en la ventana de la letra f). El límite de la letra
  # e) lo ha dejado de alcanzar en el mismo punto, porque exige `completed_age < 3`.
  definition age.birth_date equals |2021-12-31|
  definition age.reference_date equals |2024-12-31|
  definition result.eligible_children_count equals
    (if age.completed_age >= 3 and age.completed_age < 5 then 1 else 0)
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion age.completed_age = 3
  assertion result.work_family_reconciliation_deduction = $460.00
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Edad_Cuatro_Anios_Incluido:
  output age scope Fiscal_types.CompletedAge
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Edad_Cuatro_Anios_Incluido:
  # El último año que devenga: cuatro años cumplidos siguen siendo «menor de cinco años». El menor
  # nace el 31 de diciembre de 2020 y la fecha de devengo es el 31 de diciembre de 2024.
  definition age.birth_date equals |2020-12-31|
  definition age.reference_date equals |2024-12-31|
  definition result.eligible_children_count equals
    (if age.completed_age >= 3 and age.completed_age < 5 then 1 else 0)
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion age.completed_age = 4
  assertion result.work_family_reconciliation_deduction = $460.00
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Edad_Cinco_Anios_Excluido:
  output age scope Fiscal_types.CompletedAge
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Edad_Cinco_Anios_Excluido:
  # Frontera superior del umbral de los cinco años: con cinco años cumplidos el menor ya no es «menor
  # de cinco años» (ADR 003 §1.1: «menor de» es `<`) y no devenga en la letra f). Nace el 31 de
  # diciembre de 2020 y la fecha de devengo es el 31 de diciembre de 2025.
  definition age.birth_date equals |2020-12-31|
  definition age.reference_date equals |2025-12-31|
  definition result.eligible_children_count equals
    (if age.completed_age >= 3 and age.completed_age < 5 then 1 else 0)
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion age.completed_age = 5
  assertion result.work_family_reconciliation_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Edad_Veintinueve_De_Febrero:
  output age scope Fiscal_types.CompletedAge
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Edad_Veintinueve_De_Febrero:
  # El aniversario del 29 de febrero se recorta al último día de febrero cuando el año no es bisiesto
  # (ADR 001 y ADR 003 §2.2): el menor nace el 29 de febrero de 2024 y el 28 de febrero de 2027 ya
  # tiene tres años cumplidos, de modo que entra en la ventana de la letra f) sin esperar al 1 de
  # marzo.
  definition age.birth_date equals |2024-02-29|
  definition age.reference_date equals |2027-02-28|
  definition result.eligible_children_count equals
    (if age.completed_age >= 3 and age.completed_age < 5 then 1 else 0)
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion age.completed_age = 3
  assertion result.work_family_reconciliation_deduction = $460.00
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Un_Dia_Antes_De_Los_Cinco:
  output age scope Fiscal_types.CompletedAge
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Un_Dia_Antes_De_Los_Cinco:
  # El día anterior al quinto aniversario: el menor nace el 31 de diciembre de 2020 y la fecha de
  # devengo es el 30 de diciembre de 2025, fin de mes también, así que todavía tiene cuatro años
  # cumplidos y devenga. Es la frontera del umbral de los cinco años por el lado que sí deduce.
  definition age.birth_date equals |2020-12-31|
  definition age.reference_date equals |2025-12-30|
  definition result.eligible_children_count equals
    (if age.completed_age >= 3 and age.completed_age < 5 then 1 else 0)
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion age.completed_age = 4
  assertion result.work_family_reconciliation_deduction = $460.00
```

## 8. Clases de entrada del ticket

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Lista_Vacia:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Lista_Vacia:
  # Clase `empty_and_singleton_list`, extremo inferior: sin ningún menor en guardería no hay cantidad
  # que sumar y la deducción es `$0` sin una regla aparte.
  definition result.children equals []
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $0
  assertion result.childcare_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Lista_De_Un_Menor:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Lista_De_Un_Menor:
  # Clase `empty_and_singleton_list`, extremo superior del recorrido mínimo: un solo menor, con el
  # límite íntegro de 297 euros.
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $2,000.00
       -- days_under_three: 365
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $297.00
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Divisor_Dias_Cero:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Divisor_Dias_Cero:
  # Clase `zero_divisor`: `period_days` vale 0, fuera de la precondición «> 0» del dato congelado. Sin
  # días de período no hay límite que prorratear y el módulo devuelve `$0` en lugar de llevar el cero
  # al denominador (ADR 003 §4.4).
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $2,000.00
       -- days_under_three: 365
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.period_days equals 0
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Declarantes_Cero_Acotado_A_Uno:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Declarantes_Cero_Acotado_A_Uno:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction` vale 0, fuera de la precondición del reparto.
  # El divisor se acota a 1 antes de dividir (ADR 003 §4.4) y el límite entero recae sobre el
  # contribuyente en lugar de llevar el cero al denominador.
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $2,000.00
       -- days_under_three: 365
       -- taxpayers_sharing_deduction: 0
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $297.00
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Declarantes_Cero_Acotado_A_Uno:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Declarantes_Cero_Acotado_A_Uno:
  # La misma clase `zero_divisor` en la letra f): con cero declarantes el reparto se acota a 1 y el
  # importe de 460 euros no se divide (ADR 003 §4.4).
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.work_family_reconciliation_deduction = $460.00
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Gasto_Negativo_Fuera_De_Dominio:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Gasto_Negativo_Fuera_De_Dominio:
  # Clase `negative_money`: una cantidad destinada a la custodia negativa es un dato fuera de
  # dominio. Una deducción en cuota es una minoración y su importe nunca es negativo (ADR 003 §4.1):
  # el importe se queda en `$0` y nunca resta de la cuota. `-$0.01` es el importe negativo más
  # próximo a cero que admite `money` con dos decimales.
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: -$1,234.56
       -- days_under_three: 365
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $0
  assertion result.childcare_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Dias_Negativos_Fuera_De_Dominio:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Dias_Negativos_Fuera_De_Dominio:
  # Clase `negative_money` en el prorrateo por días: unos días bajo tres años negativos están fuera de
  # la precondición del dato; no hay límite que aplicar y la salida se queda en `$0` (ADR 003 §4.1).
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $2,000.00
       -- days_under_three: -100
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $0
  assertion result.childcare_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Custodia_Coeficiente_Negativo_Fuera_De_Dominio:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction

scope Test_W2CV06_Coder_Custodia_Coeficiente_Negativo_Fuera_De_Dominio:
  # Clase `negative_money`: el coeficiente del art. 4.Cinco está en [0, 1] y uno negativo es un dato
  # fuera de dominio; el límite minorado sería negativo y la deducción se acota en cero (ADR 003
  # §4.1).
  definition result.children equals
    [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense {
       -- childcare_amount: $2,000.00
       -- days_under_three: 365
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  assertion result.childcare_deduction = $0
  assertion result.childcare_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Cotizaciones_Negativas_Fuera_De_Dominio:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Cotizaciones_Negativas_Fuera_De_Dominio:
  # Clase `negative_money` en la letra f): unas cotizaciones negativas son un dato fuera de dominio y
  # el tope las tomaría como tales; la salida se acota en `$0` y nunca resta de la cuota (ADR 003
  # §4.1).
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals -$1,234.56
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $0
  assertion result.work_family_reconciliation_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CV06_Coder_Conciliacion_Meses_Negativos_Fuera_De_Dominio:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction

scope Test_W2CV06_Coder_Conciliacion_Meses_Negativos_Fuera_De_Dominio:
  # Clase `zero_divisor` y `negative_money` en el prorrateo por meses: un número de meses negativo
  # está fuera de la precondición del dato y el módulo lo acota a cero antes de componer el importe,
  # así que la deducción es `$0` y no un importe negativo (ADR 003 §4.1 y §4.4).
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals -3
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $0
  assertion result.work_family_reconciliation_deduction > -$0.01
```
