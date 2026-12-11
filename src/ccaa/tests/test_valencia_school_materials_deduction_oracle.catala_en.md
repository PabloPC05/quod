> Using Valencia_school_materials_deduction

# Tests (Oracle) — W2-CV-16 Deducción por adquisición de material escolar (art. 4.Uno.v)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md` §5.2).
No se ha leído ni ejecutado el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que la
implementación (o la especificación congelada) no reproduce el BOE, y se escala con el cierre JSON del
ticket sin tocar el caso.

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`), **artículo 4, apartado Uno, letra v)** (líneas 590-604),
con los apartados **Cuatro** (límite de renta al que remite el requisito 3) y **Cinco** (coeficiente que
minora el importe) como preceptos de enganche. La interfaz que se prueba es la `catala-metadata`
congelada por el Planner en `docs/wave2_backlog/comunitat_valenciana.json`, con huella
`a17de683a44e5bdd5653d1caa056924cff0e1129e8e9b76f95fcf11441d48ccf`.

## 0. Texto de partida (cita literal)

Extraído byte a byte de `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:590-604`:

```text
v) Por cantidades destinadas a la adquisición de material escolar: 110 euros por hijo o hija o persona acogida o con delegación de guarda con fines de adopción que, a la fecha del devengo del impuesto, se encuentre escolarizada en educación primaria, educación secundaria obligatoria o en unidades de educación especial en un centro público o privado concertado.

Serán requisitos para el disfrute de esta deducción los siguientes:

1\. Que las personas que den derecho a la aplicación de la deducción den derecho, a su vez, a la aplicación del correspondiente mínimo por descendientes establecido por la normativa estatal reguladora del impuesto.

2\. Que el contribuyente se encuentre en situación de desempleo e inscrito como demandante de empleo en un servicio público de empleo.

Cuando los padres, acogedores o guardadores vivan juntos esta circunstancia podrá cumplirse por su pareja.

3\. Que la suma de la base liquidable general y de la base liquidable del ahorro no sea superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.

Cuando dos contribuyentes declarantes tengan derecho a la aplicación de esta deducción, su importe se prorrateará entre ellos por partes iguales.

El importe de esta deducción se prorrateará por el número de días del periodo impositivo en los que se cumpla el requisito del anterior apartado 2 y, en el caso de acogimiento o delegación de guarda, el número de días efectivos que se haya mantenido dicha situación. A estos efectos, cuando los acogedores o guardadores que vivan juntos cumplan dicho requisito, se tendrá en cuenta la suma de los días de ambos, con el límite del periodo impositivo.
```

## 1. Método: de dónde sale cada valor esperado

1. **La cuantía es fija y por hijo, no un porcentaje del gasto.** «110 euros por hijo o hija o persona
   acogida o con delegación de guarda con fines de adopción que … se encuentre escolarizada». El
   precepto no pide factura ni importe satisfecho: el `scope` no recibe gasto alguno y el importe base
   es `110 × eligible_children_count`, sin tope y sin multiplicar por ningún coeficiente de renta más
   que el del art. 4.Cinco.
2. **El art. 4.Cinco minora el importe, no el resultado** (ADR 005 §12, primer guion, que enumera la
   letra v) entre las deducciones de cuantía fija): `110 × hijos × deduction_amount_coefficient`. La
   fórmula del 4.Cinco publica una fracción en `[0, 1]`, no un porcentaje en escala 0-100 (ADR 003
   §3.e.2): 1,0 en el suelo del tramo (27.000,00 euros individuales), 0,5 en 28.500,00, 0,1 en
   29.700,00, 0,996 en 27.012,00 y 0,0 en el techo (30.000,00).
3. **El requisito 3 (límite de renta) prevalece sobre todo lo demás.** «Que la suma de la base
   liquidable general y de la base liquidable del ahorro no sea superior a los límites establecidos en
   el párrafo primero del apartado cuatro de este artículo». Llega ya resuelto en
   `general_income_limit_met` (consumido de W2-CV-03); si es falso, no hay importe que prorratear.
4. **El requisito 2 es una condición de derecho y sus días son un prorrateo.** «Que el contribuyente se
   encuentre en situación de desempleo e inscrito como demandante de empleo» es la puerta
   (`unemployed_and_registered`, incluida la vía de la pareja que convive: «esta circunstancia podrá
   cumplirse por su pareja»); «El importe de esta deducción se prorrateará por el número de días del
   periodo impositivo en los que se cumpla el requisito del anterior apartado 2» es el factor
   `days_meeting_unemployment_requirement / period_days`. Las dos piezas se aplican a la vez: sin
   requisito 2, `$0`, con cualquier número de días.
5. **La suma de los días de los dos progenitores se acota en el período.** «cuando los acogedores o
   guardadores que vivan juntos cumplan dicho requisito, se tendrá en cuenta la suma de los días de
   ambos, con el límite del periodo impositivo». Es el único tope del factor de días y es explícito en
   el texto: `min(días, period_days) / period_days`.
6. **El reparto entre declarantes es «por partes iguales»** y divide el importe ya calculado: «Cuando
   dos contribuyentes declarantes tengan derecho a la aplicación de esta deducción, su importe se
   prorrateará entre ellos por partes iguales». No es el caso del ADR 004 §11 (allí se prorratea la
   base); aquí la ley prorratea «su importe».
7. **Un solo redondeo** (ADR 003 §3.d.1): el producto por el coeficiente, el factor de días y el reparto
   entre declarantes se arrastran en `decimal` y se convierten a `money` una sola vez, con redondeo al
   céntimo más próximo y mitad al alza. Los casos de §7 están elegidos para que la cadena con redondeos
   intermedios dé otro céntimo.
8. **Ninguna deducción en cuota es negativa** (ADR 003 §4.1): la salida se acota en `$0`. El caso se
   escribe con un coeficiente negativo literal y, además, con la cota `> -$0.01`, que es exactamente
   «no es negativo» en `money` de dos decimales.
9. **El requisito 1 viaja dentro del recuento.** «Que las personas que den derecho a la aplicación de la
   deducción den derecho, a su vez, a la aplicación del correspondiente mínimo por descendientes» y la
   escolarización en primaria, ESO o unidades de educación especial en centro público o privado
   concertado son hechos del llamador: el recuento llega ya depurado (nota del backlog) y este fichero
   no los vuelve a probar.

### 1.1 Coeficientes usados y la base que los produce

| Coeficiente | Fórmula del 4.Cinco | Base (individual) |
| ---: | :--- | :--- |
| 1.0 | `1 − 0 / 3.000` | suelo del tramo: 27.000,00 (y todo lo inferior) |
| 0.996 | `1 − 12,00 / 3.000` | 27.012,00 |
| 0.5 | `1 − 1.500 / 3.000` | 28.500,00 |
| 0.1 | `1 − 2.700 / 3.000` | 29.700,00 |
| 0.0000033333 | `1 − 2.999,99 / 3.000 = 1/300.000` | 29.999,99 |
| 0.0 | `1 − 3.000 / 3.000` | techo del tramo: 30.000,00 |

El coeficiente de 29.999,99 no tiene representación decimal finita; se entrega truncado muy por debajo
del céntimo de la deducción (110 × 1/300.000 = 0,0003666…), de modo que el importe legal no cambia.

## 2. La cuantía: 110 euros por hijo escolarizado

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_One_Child_Full_Year:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_One_Child_Full_Year:
  # Un hijo escolarizado, desempleo todo el año, suelo del tramo del 4.Cinco, un declarante:
  # 110 × 1 = 110,00; × 1,0 = 110,00; × 365/365 = 110,00; ÷ 1 = 110,00.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $110.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Zero_Children:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Zero_Children:
  # «110 euros POR HIJO o hija»: sin ningún hijo escolarizado no hay hecho que devengue la deducción,
  # aunque se cumplan los tres requisitos. 110 × 0 = 0,00.
  definition result.eligible_children_count equals 0
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Two_Children:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Two_Children:
  # «110 euros por hijo»: 110 × 2 = 220,00.
  definition result.eligible_children_count equals 2
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Three_Children:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Three_Children:
  # 110 × 3 = 330,00. La ley no topa el importe por hijo: no hay límite de hijos ni de cuantía total.
  definition result.eligible_children_count equals 3
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $330.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Five_Children:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Five_Children:
  # 110 × 5 = 550,00.
  definition result.eligible_children_count equals 5
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $550.00
```

## 3. Los tres requisitos prevalecen sobre la cuantía

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Limit_Not_Met:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Limit_Not_Met:
  # Requisito 3: rentas por encima de los límites del párrafo primero del 4.Cuatro. El hecho existe y
  # el coeficiente es 1, pero la deducción no se aplica. 110 × 1 × 1,0 × 1 × 1 = 0,00.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Not_Unemployed:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Not_Unemployed:
  # Requisito 2: ni el contribuyente ni su pareja están desempleados e inscritos. Sin requisito 2 no
  # hay deducción, aunque el llamador entregue el período entero como días «de cumplimiento».
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals false
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Not_Unemployed_Zero_Days:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Not_Unemployed_Zero_Days:
  # Requisito 2 sin cumplir y cero días de cumplimiento: las dos piezas coinciden en anular el importe.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals false
  definition result.days_meeting_unemployment_requirement equals 0
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Not_Unemployed_And_Limit_Not_Met:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Not_Unemployed_And_Limit_Not_Met:
  # Los requisitos 2 y 3 fallan a la vez con dos hijos: el importe base de 220,00 no se devenga.
  definition result.eligible_children_count equals 2
  definition result.unemployed_and_registered equals false
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Coefficient_Zero_Ceiling:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Coefficient_Zero_Ceiling:
  # Techo exacto del tramo del 4.Cinco.1, 30.000,00 individuales: el requisito 3 se cumple («no sea
  # superior») y la fórmula vale 1 − 3.000/3.000 = 0. Dos condiciones distintas, ciertas a la vez:
  # límite sí, coeficiente 0. 110 × 1 × 0,0 = 0,00.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Limit_Not_Met_Coefficient_Zero:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Limit_Not_Met_Coefficient_Zero:
  # Por encima del techo (30.000,01): límite no cumplido y coeficiente 0, las dos vías anulan.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 0.0
  assertion result.school_materials_deduction = $0.00
```

## 4. Prorrateo por días del requisito 2

El eje de frontera de este ticket no es un importe sino el número de días frente al período: se prueban
`período − 1`, el período exacto y `período + 1` (que el texto acota expresamente), más el año bisiesto
de 366 días, los dos extremos del tramo de medio año y el caso de un solo día.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Days_364:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Days_364:
  # Un día menos que el período (`u − 1`): 110 × 364 ÷ 365 = 40.040 ÷ 365 = 109,698630… → 109,70.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 364
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $109.70
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Days_365:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Days_365:
  # Período completo (`u`): 365 ÷ 365 = 1, no prorratea. 110,00.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $110.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Days_366_Clamped:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Days_366_Clamped:
  # Un día más que el período (`u + 1`): el texto acota el cómputo — «con el límite del periodo
  # impositivo» —, así que 366 se lee como 365 y el factor vale 1: 110 × 1 = 110,00, no 110,30.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 366
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $110.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Days_400_Couple_Sum_Capped:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Days_400_Couple_Sum_Capped:
  # «cuando los acogedores o guardadores que vivan juntos cumplan dicho requisito, se tendrá en cuenta
  # la suma de los días de ambos, con el límite del periodo impositivo»: 250 + 150 = 400 días se leen
  # como 365. 110 × 365/365 = 110,00, no 120,55 ni 220,00.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 400
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $110.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Days_182:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Days_182:
  # Un día por debajo de la mitad del período: 110 × 182 ÷ 365 = 20.020 ÷ 365 = 54,849315… → 54,85.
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
declaration scope Test_Oracle_Valencia_W2CV16_Days_183:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Days_183:
  # Un día por encima de la mitad del período: 110 × 183 ÷ 365 = 20.130 ÷ 365 = 55,150684… → 55,15.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 183
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $55.15
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Days_1:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Days_1:
  # Un solo día de desempleo cumplido: 110 × 1 ÷ 365 = 0,301369… → 0,30.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 1
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $0.30
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Days_0:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Days_0:
  # Cero días de cumplimiento del requisito 2 dentro del período: el factor de prorrateo es 0.
  # 110 × 0 ÷ 365 = 0,00.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 0
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Leap_366_of_366:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Leap_366_of_366:
  # Período impositivo bisiesto de 366 días con los 366 cumplidos: 366 ÷ 366 = 1 → 110,00.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 366
  definition result.period_days equals 366
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $110.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Leap_365_of_366:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Leap_365_of_366:
  # Período bisiesto de 366 días con 365 cumplidos: 110 × 365 ÷ 366 = 40.150 ÷ 366 = 109,699453…
  # → 109,70. Un día de período sin desempleo se descuenta.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 366
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $109.70
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Two_Children_200_Days:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Two_Children_200_Days:
  # Dos hijos y 200 días: 220 × 200 = 44.000 ÷ 365 = 120,547945… → 120,55.
  definition result.eligible_children_count equals 2
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 200
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $120.55
```

## 5. Reparto «por partes iguales» entre declarantes

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Four_Children_Sharing_Two:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Four_Children_Sharing_Two:
  # Cuatro hijos y dos declarantes con derecho: 110 × 4 = 440,00; ÷ 2 = 220,00.
  definition result.eligible_children_count equals 4
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Sharing_Two:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Sharing_Two:
  # El caso que el texto nombra: «Cuando dos contribuyentes declarantes tengan derecho … por partes
  # iguales». 110,00 ÷ 2 = 55,00.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $55.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Sharing_Three:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Sharing_Three:
  # Tres declarantes (el texto no lo limita a dos; «por partes iguales» es la regla del reparto):
  # 110 ÷ 3 = 36,666666… → 36,67.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 3
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $36.67
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Sharing_Seven:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Sharing_Seven:
  # Reparto no exacto entre siete: 110 ÷ 7 = 15,714285… → 15,71.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 7
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $15.71
```

## 6. El coeficiente del art. 4.Cinco minora el importe

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Coefficient_Half:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Coefficient_Half:
  # Suma de bases 28.500,00 individuales: 1 − 1.500/3.000 = 0,5. 110 × 1 × 0,5 = 55,00.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.school_materials_deduction = $55.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Coefficient_Tenth:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Coefficient_Tenth:
  # Suma de bases 29.700,00: 1 − 2.700/3.000 = 0,1. 110 × 0,1 = 11,00.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.1
  assertion result.school_materials_deduction = $11.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Coefficient_0_996:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Coefficient_0_996:
  # Suma de bases 27.012,00: 1 − 12,00/3.000 = 0,996. 110 × 0,996 = 109,56.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.996
  assertion result.school_materials_deduction = $109.56
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Coefficient_Near_Zero:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Coefficient_Near_Zero:
  # Suma de bases 29.999,99: 1 − 2.999,99/3.000 = 0,01/3.000 = 1/300.000 = 0,0000033333…
  # 110 × 0,0000033333 = 0,00036666 → 0,00. El importe se extingue antes de llegar al techo.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0000033333
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Coefficient_Half_Two_Children:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Coefficient_Half_Two_Children:
  # El coeficiente minora el importe completo (110 × 2), no un importe por hijo redondeado antes:
  # 220 × 0,5 = 110,00.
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
declaration scope Test_Oracle_Valencia_W2CV16_Coefficient_Half_Two_Children_Sharing_Three:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Coefficient_Half_Two_Children_Sharing_Three:
  # 220 × 0,5 = 110,00; ÷ 3 = 36,666666… → 36,67.
  definition result.eligible_children_count equals 2
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 3
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.school_materials_deduction = $36.67
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Coefficient_Negative_Floor:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Coefficient_Negative_Floor:
  # Coeficiente fuera de dominio por abajo: 110 × (−0,5) = −55,00. Una deducción en cuota no puede
  # ser negativa (ADR 003 §4.1) y se acota en $0; la cota `> -$0.01` es «no es negativo» en money de
  # dos decimales (es también la evidencia de la clase `negative_money`, que este contrato solo puede
  # aportar por aquí: el `scope` no recibe ninguna entrada `money`).
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  assertion result.school_materials_deduction = $0.00
  assertion result.school_materials_deduction > -$0.01
```

## 7. Redondeo único (ADR 003 §3.d.1)

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Single_Rounding_996_330_2:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Single_Rounding_996_330_2:
  # Dos hijos, coeficiente 0,996 (base 27.012,00), 330 días de 365 y dos declarantes.
  # Cadena exacta: 220 × 0,996 = 219,12; × 330 = 72.309,60; ÷ 365 = 198,1084931…; ÷ 2 = 99,0542465… → 99,05.
  # La cadena que redondea el prorrateo de días en money daría 198,11 ÷ 2 = 99,055 → 99,06.
  definition result.eligible_children_count equals 2
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 330
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.996
  assertion result.school_materials_deduction = $99.05
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Single_Rounding_Half_8_2:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Single_Rounding_Half_8_2:
  # Coeficiente 0,5 (base 28.500,00), 8 días de 365 y dos declarantes.
  # Cadena exacta: 55,00 × 8 = 440,00; ÷ 365 = 1,20547945…; ÷ 2 = 0,60273972… → 0,60.
  # La cadena que redondea el prorrateo de días en money daría 1,21 ÷ 2 = 0,605 → 0,61.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 8
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.school_materials_deduction = $0.60
```

## 8. Clases de entrada `zero_divisor` y `negative_money`

Divisores del ticket (`zero_divisor_fields` del backlog): `period_days` y
`taxpayers_sharing_deduction`. La convención de la tanda es que **un divisor nulo no reparte, no anula**
(es la que ya usan W2-CV-04, W2-CV-08, W2-GA-05 y W2-M-17) y que todo divisor va blindado con
`Integer.max` antes de dividir.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Sharing_Zero_No_Prorate:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Sharing_Zero_No_Prorate:
  # zero_divisor: cero declarantes. El reparto «por partes iguales» no tiene a quién repartir y el
  # importe queda íntegro: 110 ÷ max(0, 1) = 110,00.
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $110.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV16_Zero_Days_Zero_Period_No_Prorate:
  output result scope Valencia_school_materials_deduction.ValenciaSchoolMaterialsDeduction
scope Test_Oracle_Valencia_W2CV16_Zero_Days_Zero_Period_No_Prorate:
  # zero_divisor: período impositivo de cero días con cero días de cumplimiento. El divisor se blinda
  # con Integer.max (0, 1) = 1 y el numerador es 0, de modo que el factor es 0 ÷ 1 = 0 y el importe
  # 0,00 sea cual sea la lectura del cociente (el `scope` no puede devolver un cociente sin dividir).
  definition result.eligible_children_count equals 1
  definition result.unemployed_and_registered equals true
  definition result.days_meeting_unemployment_requirement equals 0
  definition result.period_days equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.school_materials_deduction = $0.00
```

`negative_money` se acredita en `Test_Oracle_Valencia_W2CV16_Coefficient_Negative_Floor` (§6): el
contrato no recibe ningún importe y el único camino a un valor negativo es el coeficiente fuera de
dominio, con la cota `> -$0.01` sobre la salida.

## 9. Lo que este fichero no prueba, y por qué

- **No hay fronteras en dinero que cubrir**: `boundary_thresholds` del ticket está vacío. La cifra del
  precepto —110 euros— es una cuantía fija por hijo, no un umbral de base ni un límite, y sus fronteras
  serían las del recuento de hijos (0 y 1, cubiertas en §2) y el eje de días frente al período
  (§4: `período − 1`, período, `período + 1`).
- **`empty_and_singleton_list` no aplica**: el `scope` no recibe ninguna lista.
- **`boundary_dates` no aplica**: el contrato no recibe fechas; el período llega como número de días.
- **La escala autonómica no interviene en este `scope`**: el art. 4.Cinco llega ya resuelto como
  coeficiente de W2-CV-03, y su comprobación de tramos vive en `test_valencia_scale_oracle` y
  `test_valencia_deduction_limits_oracle`.
- **La cadena de excepciones no tiene nada que encadenar aquí**: la letra v) no hace prevalecer ninguna
  regla sobre otra ni tiene incompatibilidades declaradas; los tres requisitos son conjuntivos y se
  prueban por separado en §3.
- **El requisito 1 y la escolarización no se prueban**: son hechos del llamador que el recuento ya
  incorpora (nota del backlog); volver a probarlos exigiría entradas que la spec congelada no tiene.
