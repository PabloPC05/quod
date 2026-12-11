> Using Valencia_school_materials_deduction
> Using Fiscal_types

# Tests de frontera — W2-CV-16. Deducción por adquisición de material escolar (art. 4.Uno.v de la Ley 13/1997)

El ticket no declara umbrales de frontera en dinero: la letra v) no compara ninguna magnitud con un
importe, sino que concede una cuantía fija de 110 euros por persona escolarizada. Los umbrales que sí
existen son los del prorrateo y el recuento, y se prueban así:

- **110 euros por persona:** una, dos y tres personas escolarizadas, contrastadas al céntimo, con la
  frontera de la cuantía fija en `$109.99` y `$110.01` alrededor del caso de una persona.
- **$0 del prorrateo por días:** cero días de cumplimiento del requisito del apartado 2 y un solo
  día de 365 (`$0.30`), que es la frontera inferior del prorrateo.
- **$0 del reparto entre declarantes:** el importe se contrasta en `$0` y en `$0.01` alrededor del
  caso en que el reparto deja al contribuyente sin nada, y en los dos lados de la igualdad exacta
  `330 ÷ 3 = $110.00`.
- **Límite superior del prorrateo por días:** más días de desempleo que días del período devuelven
  la cuantía entera y no una deducción mayor, porque la fracción se acota en `[0, 1]` (ADR 003
  §3.e.2).
- **Cada requisito por separado:** sin desempleo, sin el límite de renta del art. 4.Cuatro y sin
  personas escolarizadas, la deducción es `$0.00`.

Las dos clases de entrada del ticket se cubren en la última sección: `negative_money` con un recuento
de personas y un coeficiente negativos —ambos fuera de dominio— y la cota `> -$0.01` sobre la salida,
que es el céntimo negativo más próximo a cero que admite `money` con dos decimales, de modo que
«> -$0.01» es exactamente «no es negativo» (ADR 003 §4.1); y `zero_divisor` con `period_days` y
`taxpayers_sharing_deduction` a cero, que son los dos divisores que el módulo blinda con
`Integer.max` antes de dividir (ADR 003 §4.4).

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo.

## 1. Art. 4.Uno.v — la cuantía fija por persona escolarizada

```catala
#[test]
declaration scope Test_W2CV16_Coder_Una_Persona:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction

scope Test_W2CV16_Coder_Una_Persona:
  # Art. 4.Uno.v): «110 euros por hijo o hija o persona acogida o con delegación de guarda con fines
  # de adopción que … se encuentre escolarizada». Una persona escolarizada, con el requisito 2
  # cumplido todo el período, un solo declarante con derecho y coeficiente 1: 110,00 euros.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $110.00
  assertion result.school_materials_deduction > $109.99
  assertion result.school_materials_deduction < $110.01
```

```catala
#[test]
declaration scope Test_W2CV16_Coder_Tres_Personas:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction

scope Test_W2CV16_Coder_Tres_Personas:
  # La cuantía es fija por persona y no un porcentaje del gasto: tres personas escolarizadas
  # devengan 3 × 110 = 330,00 euros, sin techo propio en la letra v).
  definition result.eligible_children_count equals 3
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $330.00
  assertion result.school_materials_deduction > $329.99
  assertion result.school_materials_deduction < $330.01
```

```catala
#[test]
declaration scope Test_W2CV16_Coder_Cinco_Personas:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction

scope Test_W2CV16_Coder_Cinco_Personas:
  # Cinco personas escolarizadas: 5 × 110 = 550,00 euros. El recuento no tiene tramos ni escalón de
  # cierre, a diferencia de las letras a) y aa) del mismo apartado.
  definition result.eligible_children_count equals 5
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $550.00
```

```catala
#[test]
declaration scope Test_W2CV16_Coder_Dos_Personas_Coeficiente_Medio:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction

scope Test_W2CV16_Coder_Dos_Personas_Coeficiente_Medio:
  # ADR 005 §12: la letra v) es de cuantía fija, así que el coeficiente del art. 4.Cinco —que el
  # llamador entrega ya calculado— multiplica el importe: 2 × 110 × 0,5 = 110,00 euros.
  definition result.eligible_children_count equals 2
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.school_materials_deduction = $110.00
```

```catala
#[test]
declaration scope Test_W2CV16_Coder_Coeficiente_Cero:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction

scope Test_W2CV16_Coder_Coeficiente_Cero:
  # Un coeficiente de minoración nulo deja la deducción en 0,00 euros aunque concurran todos los
  # requisitos: el art. 4.Cinco no concede nada en ese tramo de base liquidable.
  definition result.eligible_children_count equals 2
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  assertion result.school_materials_deduction = $0
```

## 2. Art. 4.Uno.v, párrafo penúltimo — el reparto entre declarantes

```catala
#[test]
declaration scope Test_W2CV16_Coder_Dos_Declarantes:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction

scope Test_W2CV16_Coder_Dos_Declarantes:
  # «Cuando dos contribuyentes declarantes tengan derecho a la aplicación de esta deducción, su
  # importe se prorrateará entre ellos por partes iguales»: 2 × 110 = 220, entre 2 = 110,00 euros.
  definition result.eligible_children_count equals 2
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $110.00
```

```catala
#[test]
declaration scope Test_W2CV16_Coder_Tres_Declarantes_Reparto_Exacto:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction

scope Test_W2CV16_Coder_Tres_Declarantes_Reparto_Exacto:
  # ADR 003 §3.d.1: 330 ÷ 3 se reparte en `decimal` y se redondea una sola vez, de modo que la
  # parte de cada declarante es el tercio exacto —110,00 euros— y no el resultado de redondear
  # primero el importe y dividirlo después. Se fija por los dos lados de la igualdad.
  definition result.eligible_children_count equals 3
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 3
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $110.00
  assertion result.school_materials_deduction > $109.99
  assertion result.school_materials_deduction < $110.01
```

```catala
#[test]
declaration scope Test_W2CV16_Coder_Siete_Declarantes:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction

scope Test_W2CV16_Coder_Siete_Declarantes:
  # 3 × 110 = 330 entre 7 = 47,142857… euros; el único redondeo de la cadena da 47,14.
  definition result.eligible_children_count equals 3
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 7
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $47.14
```

```catala
#[test]
declaration scope Test_W2CV16_Coder_Tres_Declarantes_Un_Tercio:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction

scope Test_W2CV16_Coder_Tres_Declarantes_Un_Tercio:
  # 1 × 110 = 110 entre 3 = 36,6666… euros, que redondea a 36,67. La frontera inferior de la cuantía
  # por declarante se fija en 36,66 y la superior en 36,68.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 3
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $36.67
  assertion result.school_materials_deduction > $36.66
  assertion result.school_materials_deduction < $36.68
```

## 3. Art. 4.Uno.v, último párrafo — el prorrateo por días

```catala
#[test]
declaration scope Test_W2CV16_Coder_Medio_Periodo:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction

scope Test_W2CV16_Coder_Medio_Periodo:
  # «El importe de esta deducción se prorrateará por el número de días del periodo impositivo en los
  # que se cumpla el requisito del anterior apartado 2»: 110 × 182 ÷ 365 = 54,8493… euros.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 182
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $54.85
```

```catala
#[test]
declaration scope Test_W2CV16_Coder_Un_Solo_Dia:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction

scope Test_W2CV16_Coder_Un_Solo_Dia:
  # Frontera inferior no nula del prorrateo: un día de cumplimiento sobre 365 da
  # 110 ÷ 365 = 0,3013… euros, que redondea a 0,30.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 1
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $0.30
  assertion result.school_materials_deduction > $0
  assertion result.school_materials_deduction < $0.31
```

```catala
#[test]
declaration scope Test_W2CV16_Coder_Cero_Dias:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction

scope Test_W2CV16_Coder_Cero_Dias:
  # Sin ningún día del período en que se cumpla el requisito del apartado 2 no hay importe que
  # prorratear y la deducción es 0,00 euros, aunque el booleano del requisito llegue afirmado.
  definition result.eligible_children_count equals 2
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 0
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $0
  assertion result.school_materials_deduction < $0.01
```

```catala
#[test]
declaration scope Test_W2CV16_Coder_Dias_Por_Encima_Del_Periodo:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction

scope Test_W2CV16_Coder_Dias_Por_Encima_Del_Periodo:
  # ADR 003 §3.e.2: la fracción que prorratea se acota en `[0, 1]`, así que 400 días de cumplimiento
  # sobre un período de 365 devuelven la cuantía legal entera —110,00 euros— y no un 9,6 % de más.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 400
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $110.00
  assertion result.school_materials_deduction < $110.01
```

```catala
#[test]
declaration scope Test_W2CV16_Coder_Dias_Y_Declarantes:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction

scope Test_W2CV16_Coder_Dias_Y_Declarantes:
  # Los dos prorrateos se encadenan en `decimal` con un único redondeo (ADR 003 §3.d.1):
  # 2 × 110 = 220, × 200 ÷ 365 = 120,5479…, ÷ 3 = 40,1826… euros, que redondea a 40,18.
  definition result.eligible_children_count equals 2
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 200
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 3
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $40.18
```

## 4. Art. 4.Uno.v — los requisitos y el supuesto sin personas escolarizadas

```catala
#[test]
declaration scope Test_W2CV16_Coder_Sin_Desempleo:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction

scope Test_W2CV16_Coder_Sin_Desempleo:
  # Requisito 2: «Que el contribuyente se encuentre en situación de desempleo e inscrito como
  # demandante de empleo en un servicio público de empleo». Sin él —ni el contribuyente ni, si
  # conviven, su pareja— no hay deducción aunque haya personas escolarizadas y días contados.
  definition result.eligible_children_count equals 2
  definition result.unemployed_and_registered equals false
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV16_Coder_Sin_Limite_De_Renta:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction

scope Test_W2CV16_Coder_Sin_Limite_De_Renta:
  # Requisito 3: «Que la suma de la base liquidable general y de la base liquidable del ahorro no sea
  # superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo».
  # El límite llega resuelto del llamador (W2-CV-03) y sin él no hay deducción.
  definition result.eligible_children_count equals 2
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV16_Coder_Sin_Personas_Escolarizadas:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction

scope Test_W2CV16_Coder_Sin_Personas_Escolarizadas:
  # Requisito 1: solo dan derecho las personas que den derecho «a la aplicación del correspondiente
  # mínimo por descendientes» y estén escolarizadas. Sin ninguna, el recuento es cero y la deducción
  # es 0,00 euros: el `$0` en los dos lados de su frontera inferior.
  definition result.eligible_children_count equals 0
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $0
  assertion result.school_materials_deduction < $0.01
```

## 5. Clases de entrada del ticket — `zero_divisor` y `negative_money`

```catala
#[test]
declaration scope Test_W2CV16_Coder_Periodo_Cero_Dias:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction

scope Test_W2CV16_Coder_Periodo_Cero_Dias:
  # `zero_divisor` sobre `period_days`: el contrato del `scope` pide «> 0» y el módulo acota el
  # divisor con `Integer.max` (ADR 003 §4.4). Sin días de período y sin días de cumplimiento no hay
  # importe que prorratear: 0,00 euros, sin `DivisionByZero`.
  definition result.eligible_children_count equals 2
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 0
  definition result.period_days equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV16_Coder_Cero_Declarantes:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction

scope Test_W2CV16_Coder_Cero_Declarantes:
  # `zero_divisor` sobre `taxpayers_sharing_deduction`: el dato congelado exige «>= 1» y el módulo
  # acota el divisor a 1, de modo que el importe entero recae sobre el contribuyente en lugar de
  # llevar el cero al denominador (ADR 003 §4.4).
  definition result.eligible_children_count equals 2
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $220.00
```

```catala
#[test]
declaration scope Test_W2CV16_Coder_Negativos_Fuera_De_Dominio:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction

scope Test_W2CV16_Coder_Negativos_Fuera_De_Dominio:
  # `negative_money`: el `scope` no recibe ninguna magnitud en `money` —la cuantía es fija y el gasto
  # no entra—, así que el importe negativo solo puede nacer de un recuento o de un coeficiente
  # negativos, ambos fuera de dominio. El suelo en cero del ADR 003 §4.1 los devuelve en `$0` y la
  # salida nunca minoraría la cuota. `-$0.01` es el importe negativo más próximo a cero que admite
  # `money` con dos decimales, de modo que «> -$0.01» es exactamente «no es negativo».
  definition result.eligible_children_count equals -2
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $0
  assertion result.school_materials_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CV16_Coder_Coeficiente_Negativo:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction

scope Test_W2CV16_Coder_Coeficiente_Negativo:
  # `negative_money`: un coeficiente del art. 4.Cinco negativo está fuera de dominio de `[0, 1]` y
  # la deducción queda en `$0`, nunca en un importe negativo (ADR 003 §4.1).
  definition result.eligible_children_count equals 2
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  assertion result.school_materials_deduction = $0
  assertion result.school_materials_deduction > -$0.01
```
