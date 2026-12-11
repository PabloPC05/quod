> Using Valencia_home_lease_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CV-11 Deducciones por arrendamiento de la vivienda habitual y por traslado laboral (art. 4.Uno.n, ñ)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo
es que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`), **art. 4.Uno.n)** (líneas 440-466) y **art. 4.Uno.ñ)**
(líneas 468-480). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/comunitat_valenciana.json`, con huella
`a11398909aeb246353c70cdaf0a5ca671fb7c94e6b0060d05fcd781ee83052fa` (recongelada por el ADR 005
§20, que añade `input permanent_intellectual_or_mental_disability content boolean` al scope de la
letra n) con la misma regla que el §19 fijó para la letra h).

## 0. Texto de los dos artículos (cita literal)

### Art. 4.Uno.n) — arrendamiento de la vivienda habitual (líneas 440-466)

```text
n) Por arrendamiento o pago por la cesión en uso de la vivienda habitual, sobre las cantidades satisfechas en el periodo impositivo, siempre que figure de manera separada en el recibo que se le emita por la entidad titular la parte que se corresponda con este concepto.

– El 20 %, con el límite de 800 euros.

– El 25 %, con el límite de 950 euros, si el arrendatario reúne una de las siguientes condiciones, o del 30 %, con el límite de 1.100 euros, si reúne dos o más:

● Tener una edad igual o inferior a 35 años.

● Tener un grado de discapacidad igual o superior al 65 %, o un grado de discapacidad intelectual o mental reconocido de manera permanente igual o superior al 33 %.

● Tener la consideración de víctima de violencia de género según lo dispuesto en la Ley 7/2012, de 23 de noviembre, de la Generalitat, integral contra la violencia sobre la mujer en el ámbito de la Comunitat Valenciana.

Serán requisitos para el disfrute de esta deducción los siguientes:

1.º Que se trate del arrendamiento de la vivienda habitual del contribuyente, ocupada efectivamente por el mismo, siempre que la fecha del contrato sea posterior al 23 de abril de 1998 y su duración sea igual o superior a un año. A estos efectos, se estará al concepto de vivienda habitual recogido en la normativa estatal reguladora del impuesto.

2.º Que, durante al menos la mitad del periodo impositivo, ni el contribuyente ni ninguno de los miembros de su unidad familiar sean titulares, de manera individual o conjuntamente, de la totalidad del pleno dominio o de un derecho real de uso o disfrute constituido sobre otra vivienda distante a menos de cincuenta kilómetros de la vivienda arrendada, salvo que exista una resolución administrativa o judicial que les impida su uso como residencia. No se computará como otra vivienda la que su titular ceda a la Entidad Valenciana de Vivienda y Suelo para la cesión en alquiler social cuando la persona cedente sea mayor de 65 años y pase a ser usuaria de una vivienda colaborativa, de interés social, en régimen de cesión de uso.

En el caso de tratarse de una mujer víctima de violencia de género, a efectos de la aplicación de esta deducción, se considerará que no forma parte de la unidad familiar el cónyuge agresor no separado legalmente. Tampoco computará el inmueble que la contribuyente compartía con la persona agresora como residencia habitual.

3.º Que el contribuyente no tenga derecho por el mismo período impositivo a ninguna deducción por inversión en vivienda habitual.

4.º Que la suma de la base liquidable general y de la base liquidable del ahorro no sea superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.

Esta deducción resultará compatible con la recogida en la letra ñ de este apartado.

El límite de esta deducción se prorrateará por el número de días en que permanezca vigente el arrendamiento dentro del periodo impositivo y en que se cumplan las circunstancias personales requeridas para la aplicación de los distintos porcentajes de deducción. Cuando dos o más contribuyentes declarantes del impuesto tengan derecho a la aplicación de esta deducción por una misma vivienda, el límite se prorrateará entre ellos por partes iguales. Esto último será de aplicación, en particular, en el supuesto de cónyuges sujetos al régimen económico matrimonial de gananciales que hayan satisfecho las rentas con cargo a bienes comunes, con independencia de quien figure en el contrato de arrendamiento.
```

### Art. 4.Uno.ñ) — traslado laboral (líneas 468-480)

```text
ñ) Por el arrendamiento de una vivienda, como consecuencia de la realización de una actividad, por cuenta propia o ajena, en municipio distinto de aquel en el que el contribuyente residía con anterioridad: el 10 % de las cantidades satisfechas en el periodo impositivo, con el límite de 224 euros.

Para tener derecho al disfrute de esta deducción será necesario el cumplimiento de los siguientes requisitos:

1.º Que la vivienda arrendada, radicada en la Comunitat Valenciana, diste más de 50 kilómetros de aquella en la que el contribuyente residía inmediatamente antes del arrendamiento.

2.º Que las cantidades satisfechas en concepto de arrendamiento no sean retribuidas por el empleador.

3.º Que la suma de la base liquidable general y de la base liquidable del ahorro no sea superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.

El límite de esta deducción se prorrateará por el número de días en que permanezca vigente el arrendamiento dentro del periodo impositivo y, además, cuando dos o más contribuyentes declarantes del impuesto tengan derecho a la aplicación de esta deducción por una misma vivienda, el límite se prorrateará entre ellos por partes iguales.

Esta deducción resultará compatible con la recogida en la letra *n* de este apartado.
```

## 1. Convenciones con las que se fijan los valores esperados

1. **Las tres «circunstancias personales» del art. 4.Uno.n) son condiciones contables, no tres
   deducciones.** El precepto fija tres escalones según cuántas concurran: ninguna (20 % / 800),
   una (25 % / 950) y «dos o más» (30 % / 1.100). Son tres: edad «igual o inferior a 35 años»,
   discapacidad y violencia de género.
2. **La frontera de la edad es 35 inclusive**: «igual o inferior a 35 años» (`<= 35`, ADR 003
   §1.1, fila «igual o inferior»). 35 años cumple, 36 no.
3. **La discapacidad es una sola condición, y la banda `Between33And65` sólo cuenta si el grado es
   intelectual o mental permanente** (ADR 005 §20, recongelado). El precepto enuncia dos ramas: «un
   grado de discapacidad igual o superior al 65 %, o un grado de discapacidad intelectual o mental
   reconocido de manera permanente igual o superior al 33 %». La enumeración `Fiscal_types` no
   distingue la naturaleza del grado, así que el scope recibe además
   `permanent_intellectual_or_mental_disability`:

   | `disability_level` | `permanent_intellectual_or_mental_disability` | ¿Condición? |
   | :--- | :--- | :--- |
   | `AtLeast65` | cualquiera | **sí** (primera rama: el 65 % basta, sin calificar el grado) |
   | `Between33And65` | `true` | **sí** (segunda rama: 33 % intelectual o mental permanente) |
   | `Between33And65` | `false` | **no** (un 40 % físico no es ninguna de las dos ramas) |
   | `None` | cualquiera | **no** |

   Consecuencia que se prueba abajo: la discapacidad, cuando cuenta, aporta **una** condición, no
   dos, y `AtLeast65` no depende del booleano.
4. **Aritmética del límite, en `decimal` y en un solo arrastre** (ADR 003 §3.d.1 y §3.d.2,
   ADR 005 §12, `rounding_notes` del ticket):

   `límite_aplicable = límite_escalonado × coeficiente × días_de_vigencia ÷ días_del_período ÷ declarantes`

   y la deducción es `min(porcentaje × rent_amount, límite_aplicable)`, acotada en `$0` y
   convertida a `money` **una sola vez**, al final, al céntimo más próximo y mitad al alza
   (`src/core/fiscal_types.catala_en.md` §4).
5. **El coeficiente del art. 4.Cinco minora el LÍMITE, no el resultado** (ADR 005 §12): con
   coeficiente 0,5 y 20 %, un alquiler de $3,000.00 da `min($600.00, $400.00) = $400.00`; la
   lectura contraria (`min($600.00, $800.00) × 0,5`) daría `$300.00`, y por eso ese caso se prueba.
6. **El reparto entre declarantes reparte el límite, no la deducción ya topada**: 30 %, dos
   declarantes y $3,000.00 de alquiler dan `min($900.00, $1,100.00 ÷ 2) = $550.00`; la lectura
   contraria daría `$450.00`. El caso `..._Sharing_2_30_Pct` lo discrimina.
7. **Requisitos que el llamador ya resolvió en *booleanos*** (requisitos 3.º y 4.º de la n), y 3.º
   de la ñ): `general_income_limit_met = false` y `entitled_to_home_investment_deduction = true`
   anulan la deducción. Se prueban **en solitario**, con todo lo demás cumplido, para que la
   anulación no se pueda confundir con un tope.
8. **Requisito 1.º de la letra ñ): «diste más de 50 kilómetros» es estricto** (`> 50`): 51 km
   cumple, 50 km **no** cumple y 49 km tampoco. Los dos kilómetros son la unidad `integer` del
   campo, así que la frontera no tiene céntimos.
9. **Divisores** (`zero_divisor_fields` del backlog: `period_days` y `taxpayers_sharing`):
   - `taxpayers_sharing_deduction = 0` está fuera del dominio de la spec («Precondición: >= 1») y
     la convención de la oleada (W2-CV-04, W2-CV-08, W2-M-17) es que **un divisor nulo no reparte,
     no anula**: se blinda con `Integer.max of (n, 1)` y el límite queda íntegro. Se prueba.
   - `period_days` y `lease_days_within_period` llevan también precondición «> 0»; un período
     impositivo de cero días no existe y el cociente no está definido por el texto (ADR 003
     §4.4), así que `period_days = 0` **no se prueba**: se prueba el mínimo del dominio
     (`period_days = 1`) y `lease_days_within_period = 0`, que sí es un supuesto real (el
     arrendamiento no estuvo vigente en el período) y da `$0.00` sin cociente indefinido.
10. **`boundary_dates`**: la interfaz no recibe ninguna fecha ni `Period`; recibe los días ya
    contados por el llamador. El 29 de febrero se cubre con el período de 366 días
    (`..._Days_366_Leap_Period`, `..._Days_183_Of_366_Leap_Period`,
    `..._Days_365_Of_366_Leap_Period`), que es la forma en que ese calendario entra en el `scope`.
11. **`empty_and_singleton_list`: no aplica.** El ticket no la declara y ninguna de las dos letras
    recorre ninguna lista.
12. **Escala autonómica y cadena de excepciones: no aplican.** Ni la n) ni la ñ) contienen tipos
    de gravamen ni tramos, y sus requisitos son **copulativos**: no hay ningún supuesto que
    prevalezca sobre otro, así que no hay `label`/`exception` que probar; cada requisito fallido
    baja el importe a `$0.00` y se prueba fallando **en solitario**.
13. **Hechos del llamador que no son entradas de la spec congelada** (ADR 003 §4.4): la fecha del
    contrato posterior al 23 de abril de 1998 y su duración igual o superior a un año (requisito
    1.º de la n), la titularidad de otra vivienda a menos de 50 km (requisito 2.º de la n) y la
    residencia en municipio distinto (enunciado de la ñ) no tienen campo en la interfaz. Este
    fichero no los prueba: quien invoca el `scope` afirma que concurren.

## 2. Aritmética a mano de las dos letras

| Letra | Fórmula | Suelo |
| :--- | :--- | ---: |
| n) | `min(porcentaje × rent_amount; L × coeficiente × días ÷ días del período ÷ declarantes)`, con `L = $800.00` (0 condiciones), `$950.00` (1) o `$1,100.00` (2 o más) y porcentaje 20 %, 25 % o 30 % | `$0.00` |
| ñ) | `min(10 % × rent_amount; $224.00 × coeficiente × días ÷ días del período ÷ declarantes)` si `distancia > 50` y el alquiler no lo retribuye el empleador | `$0.00` |

Los casos de §3 a §10 usan `lease_days_within_period = 365`, `period_days = 365`,
`taxpayers_sharing_deduction = 1` y `deduction_amount_coefficient = 1.0` salvo que la sección diga
lo contrario, para que el único factor que mueve el resultado sea el que cada sección aísla.

## 3. Art. 4.Uno.n): el escalón de circunstancias personales

Con un alquiler de $1,000.00 el tope nunca muerde (`20 % = $200.00`, `25 % = $250.00`,
`30 % = $300.00`), de modo que estos casos fijan el **porcentaje** solo; los de §4 fijan el
**límite** solo.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_No_Conditions_20_Pct:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_No_Conditions_20_Pct:
  # Cero circunstancias: 36 años, sin discapacidad, no víctima. «El 20 %, con el límite de
  # 800 euros»: 20 % de 1.000,00 = 200,00 < 800,00 → 200,00.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_No_Conditions_Cap_800:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_No_Conditions_Cap_800:
  # Mismas cero circunstancias con 10.000,00 de alquiler: el 20 % sería 2.000,00 y muerde el
  # límite de 800 euros → 800,00.
  definition result.rent_amount equals $10,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Age_35_One_Condition_25_Pct:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Age_35_One_Condition_25_Pct:
  # Frontera de la edad por arriba: «igual o inferior a 35 años» incluye los 35 exactos, así que
  # es UNA condición → «El 25 %, con el límite de 950 euros»: 25 % de 1.000,00 = 250,00.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Age_34_One_Condition_25_Pct:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Age_34_One_Condition_25_Pct:
  # Un año por debajo de la frontera: sigue siendo una condición, mismo escalón.
  # 25 % de 1.000,00 = 250,00.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 34
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Disability_None_Zero_Conditions:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Disability_None_Zero_Conditions:
  # El otro lado de la frontera de la edad: 36 años y sin discapacidad. El booleano va a TRUE para
  # fijar que no hay grado que calificar: «grado de discapacidad» exige un grado y `None` no es
  # ninguna de las dos ramas, así que el booleano no lo rescata (ADR 005 §20).
  # 20 % de 1.000,00 = 200,00.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals true
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Disability_Between33And65_Permanent_False_20_Pct:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Disability_Between33And65_Permanent_False_20_Pct:
  # Una banda `Between33And65` que NO es intelectual o mental permanente (un 40 % físico) no es
  # ninguna de las dos ramas del guion: no cuenta como condición y el escalón es el de cero
  # condiciones, «El 20 %, con el límite de 800 euros» (ADR 005 §20, caso de control).
  # 20 % de 1.000,00 = 200,00.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals Between33And65
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Disability_Between33And65_Permanent_True_25_Pct:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Disability_Between33And65_Permanent_True_25_Pct:
  # La segunda rama del enunciado —«grado de discapacidad intelectual o mental reconocido de
  # manera permanente igual o superior al 33 %»— con el booleano a TRUE satisface la condición de
  # discapacidad, y la satisface como UNA condición (no dos): «El 25 %, con el límite de 950
  # euros» (ADR 005 §20, caso de control). 25 % de 1.000,00 = 250,00.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals Between33And65
  definition result.permanent_intellectual_or_mental_disability equals true
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Disability_Permanent_Plus_Victim_30_Pct:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Disability_Permanent_Plus_Victim_30_Pct:
  # La discapacidad del 33 % intelectual o mental permanente cuenta UNA vez, no dos: con 40 años y
  # víctima de violencia de género suma dos condiciones —discapacidad y violencia— y abre «el
  # 30 %, con el límite de 1.100 euros» (ADR 005 §20). 30 % de 1.000,00 = 300,00.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals Between33And65
  definition result.permanent_intellectual_or_mental_disability equals true
  definition result.gender_violence_victim equals true
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Disability_AtLeast65_One_Condition:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Disability_AtLeast65_One_Condition:
  # La primera rama —«grado de discapacidad igual o superior al 65 %»— es la MISMA condición, no
  # una segunda: el escalón es el de una condición, no el de dos. El booleano va a FALSE a
  # propósito, para fijar que el 65 % basta sin calificar el grado de discapacidad y que la
  # segunda rama no le añade un requisito (ADR 005 §20). 25 % de 1.000,00 = 250,00.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals AtLeast65
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Victim_One_Condition_25_Pct:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Victim_One_Condition_25_Pct:
  # «Tener la consideración de víctima de violencia de género»: una condición con 36 años y sin
  # discapacidad. 25 % de 1.000,00 = 250,00.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals true
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Two_Conditions_30_Pct:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Two_Conditions_30_Pct:
  # «o del 30 %, con el límite de 1.100 euros, si reúne dos o más»: 35 años + víctima = dos
  # condiciones. 30 % de 1.000,00 = 300,00.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals true
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Three_Conditions_Still_30_Pct:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Three_Conditions_Still_30_Pct:
  # Las tres condiciones a la vez (20 años, discapacidad del 65 % y víctima) NO abren un cuarto
  # escalón: «dos o más» ya es el máximo, 30 % y 1.100 euros. La discapacidad entra por la primera
  # rama con el booleano a false, que no la estorba (ADR 005 §20). 30 % de 1.000,00 = 300,00.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 20
  definition result.disability_level equals AtLeast65
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals true
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Two_Conditions_Cap_1100:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Two_Conditions_Cap_1100:
  # Con el escalón de 30 % y 10.000,00 de alquiler, el 30 % (3.000,00) muerde el límite de
  # 1.100 euros → 1.100,00. Las dos condiciones son la edad (35) y la discapacidad del 65 %, que
  # entra por la primera rama con el booleano a false (ADR 005 §20).
  definition result.rent_amount equals $10,000.00
  definition result.taxpayer_age equals 35
  definition result.disability_level equals AtLeast65
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $1,100.00
```

## 4. Art. 4.Uno.n): frontera de los tres límites en euros

El tope es `min(porcentaje × alquiler; límite)`, así que la frontera de cada límite se sitúa en el
alquiler que da exactamente el límite: `800 ÷ 20 % = $4,000.00`, `950 ÷ 25 % = $3,800.00` y
`1.100 ÷ 30 % = $3,666.666…`. Los tres puntos son `u - 0,01`, `u` y `u + 0,01` del **límite**; en el
tercero el alquiler admite céntimos y en el 30 % el punto `u` se alcanza redondeando
($3,666.66 × 30 % = $1,099.9980 → $1,100.00).

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Cap_800_Under:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Cap_800_Under:
  # u - 0,01 del límite de 800: 20 % de 3.999,95 = 799,99, por debajo del tope → 799,99.
  definition result.rent_amount equals $3,999.95
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $799.99
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Cap_800_At:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Cap_800_At:
  # u del límite de 800: 20 % de 4.000,00 = 800,00, tope exacto → 800,00.
  definition result.rent_amount equals $4,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Cap_800_Over:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Cap_800_Over:
  # u + 0,01 del límite de 800: 20 % de 4.000,05 = $800.01 y ya supera el tope → 800,00.
  definition result.rent_amount equals $4,000.05
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Cap_950_Under:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Cap_950_Under:
  # u - 0,01 del límite de 950, con el escalón de una condición (35 años): 25 % de 3.799,95 =
  # 949,9875, por debajo del tope → 949,99 (medio céntimo al alza).
  definition result.rent_amount equals $3,799.95
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $949.99
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Cap_950_At:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Cap_950_At:
  # u del límite de 950: 25 % de 3.800,00 = 950,00, tope exacto → 950,00.
  definition result.rent_amount equals $3,800.00
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $950.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Cap_950_Over:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Cap_950_Over:
  # u + 0,01 del límite de 950: 25 % de 3.800,05 = $950.01 y ya supera el tope → 950,00.
  definition result.rent_amount equals $3,800.05
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $950.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Cap_1100_Under:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Cap_1100_Under:
  # u - 0,01 del límite de 1.100, con el escalón de dos condiciones (35 años + víctima):
  # 30 % de 3.666,63 = 1.099,9890 → 1.099,99, por debajo del tope.
  definition result.rent_amount equals $3,666.63
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals true
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $1,099.99
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Cap_1100_At:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Cap_1100_At:
  # u del límite de 1.100: el alquiler que lo alcanza no tiene céntimos exactos, así que el punto
  # se fija con el que redondea a él: 30 % de 3.666,66 = 1.099,9980 → 1.100,00.
  definition result.rent_amount equals $3,666.66
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals true
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Cap_1100_Over:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Cap_1100_Over:
  # u + 0,01 del límite de 1.100: 30 % de 3.666,70 = $1,100.01 y ya supera el tope → 1.100,00.
  definition result.rent_amount equals $3,666.70
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals true
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $1,100.00
```

## 5. Art. 4.Uno.n): prorrateo del límite por días de vigencia

«El límite de esta deducción se prorrateará por el número de días en que permanezca vigente el
arrendamiento dentro del periodo impositivo y en que se cumplan las circunstancias personales
requeridas». Es un único cociente sobre el límite (no sobre la deducción ya topada) y se arrastra
en `decimal`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Days_183_Of_365:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Days_183_Of_365:
  # Medio año menos un día de 365: 800,00 × 183 ÷ 365 = 401,0958… → 401,10. Con el alquiler a
  # 10.000,00 el 20 % no muerde, así que el resultado es el límite prorrateado.
  definition result.rent_amount equals $10,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 183
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $401.10
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Days_1_Of_365:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Days_1_Of_365:
  # Un solo día de vigencia en un período de 365 (el mínimo del dominio de días):
  # 800,00 ÷ 365 = 2,1917… → 2,19.
  definition result.rent_amount equals $10,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 1
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $2.19
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Days_Zero:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Days_Zero:
  # El arrendamiento no está vigente ningún día del período: 800,00 × 0 ÷ 365 = 0,00. No hay
  # cociente indefinido (el divisor es 365, no 0) y el límite prorrateado es nulo.
  definition result.rent_amount equals $10,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 0
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Days_366_Leap_Period:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Days_366_Leap_Period:
  # Período impositivo de 366 días, el del año bisiesto que contiene el 29 de febrero
  # (|2024-02-29|, último día de febrero): el arrendamiento cubre los 366 días,
  # 800,00 × 366 ÷ 366 = 800,00, sin prorrateo.
  definition result.rent_amount equals $10,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 366
  definition result.period_days equals 366
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Days_183_Of_366_Leap_Period:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Days_183_Of_366_Leap_Period:
  # Mitad exacta del período bisiesto de 366 días: 800,00 × 183 ÷ 366 = 400,00. La misma fracción
  # que el caso de 183 de 365 da un importe distinto (401,10), de modo que el módulo no puede
  # estar usando un 365 fijo.
  definition result.rent_amount equals $10,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 183
  definition result.period_days equals 366
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Days_365_Of_366_Leap_Period:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Days_365_Of_366_Leap_Period:
  # Un día menos que el período bisiesto: 800,00 × 365 ÷ 366 = 797,8142… → 797,81. Es el caso
  # que impide que el año bisiesto se trate como si fueran 365 días (daría 800,00).
  definition result.rent_amount equals $10,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 366
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $797.81
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Days_60_Of_365_30_Pct:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Days_60_Of_365_30_Pct:
  # El escalón alto también se prorratea: 1.100,00 × 60 ÷ 365 = 180,8219… → 180,82 con dos
  # condiciones (35 años + víctima) y el alquiler por encima del tope.
  definition result.rent_amount equals $10,000.00
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals true
  definition result.lease_days_within_period equals 60
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $180.82
```

## 6. Art. 4.Uno.n): reparto del límite entre declarantes

«Cuando dos o más contribuyentes declarantes del impuesto tengan derecho a la aplicación de esta
deducción por una misma vivienda, el límite se prorrateará entre ellos por partes iguales».

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Sharing_2_30_Pct:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Sharing_2_30_Pct:
  # Dos declarantes con derecho y escalón de 30 %: el límite se reparte (1.100,00 ÷ 2 = 550,00) y
  # el 30 % de 3.000,00 (900,00) queda por encima. Si el módulo repartiera la deducción ya topada
  # daría 450,00; el valor correcto es 550,00.
  definition result.rent_amount equals $3,000.00
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals true
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $550.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Sharing_3_30_Pct:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Sharing_3_30_Pct:
  # Tres declarantes: 1.100,00 ÷ 3 = 366,6666… → 366,67 (un único redondeo al final; redondear
  # antes de dividir daría 366,66).
  definition result.rent_amount equals $10,000.00
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals true
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 3
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $366.67
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Sharing_4_20_Pct:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Sharing_4_20_Pct:
  # Cuatro declarantes con escalón de 20 %: 800,00 ÷ 4 = 200,00.
  definition result.rent_amount equals $10,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 4
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Sharing_Zero_No_Prorate:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Sharing_Zero_No_Prorate:
  # zero_divisor: la spec congelada exige «Precondición: >= 1» en el número de declarantes, así
  # que 0 está fuera de dominio y el divisor se blinda (Integer.max of 1, ADR 003 §3.e.2): un
  # divisor nulo no reparte, no anula. El límite queda íntegro: 800,00.
  definition result.rent_amount equals $10,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $800.00
```

## 7. Art. 4.Uno.n) con el coeficiente del art. 4.Cinco

`deduction_amount_coefficient` minora el **límite** —el escalón de 800, 950 o 1.100 euros— antes
del prorrateo por días y del reparto entre declarantes, y no el resultado ya topado (ADR 005 §12).
Cada caso de esta sección está elegido para que las dos lecturas den importes distintos.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Coef_Half_20_Pct:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Coef_Half_20_Pct:
  # Coeficiente 0,5 y escalón de 20 %: límite 800,00 × 0,5 = 400,00; el 20 % de 3.000,00 es
  # 600,00 y muerde → 400,00. Minorando el resultado ya topado daría 300,00.
  definition result.rent_amount equals $3,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Coef_Half_25_Pct:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Coef_Half_25_Pct:
  # Coeficiente 0,5 y escalón de 25 %: límite 950,00 × 0,5 = 475,00 frente al 25 % de 3.000,00
  # (750,00) → 475,00.
  definition result.rent_amount equals $3,000.00
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $475.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Coef_Quarter_30_Pct:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Coef_Quarter_30_Pct:
  # Coeficiente 0,25 y escalón de 30 %: 1.100,00 × 0,25 = 275,00.
  definition result.rent_amount equals $10,000.00
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals true
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.25
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $275.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Coef_Half_Days_25_Pct:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Coef_Half_Days_25_Pct:
  # Coeficiente 0,5 sobre el límite y prorrateo por días en el escalón de 25 %:
  # 950,00 × 0,5 × 183 ÷ 365 = 238,1506… → 238,15. Todo en decimal y una sola conversión.
  definition result.rent_amount equals $10,000.00
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 183
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $238.15
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Coef_Zero:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Coef_Zero:
  # Coeficiente nulo (bases por encima de los umbrales del art. 4.Cuatro, que calcula el módulo
  # del que procede): el límite se anula aunque el 20 % de 1.000,00 sea 200,00 → 0,00.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Coef_Negative_Floor:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Coef_Negative_Floor:
  # Un coeficiente negativo está fuera de dominio (ADR 003 §3.e.2 lo acota en [0, 1] y §4.1 pone
  # suelo a la deducción): 800,00 × (−0,5) = −400,00 se acota en 0,00.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Coef_Days_Sharing_Chain:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Coef_Days_Sharing_Chain:
  # La cadena completa del `rounding_notes` del ticket, con los tres factores a la vez y sin
  # redondeos intermedios: 1.100,00 × 0,5 = 550,00; × 183 ÷ 366 = 275,00; ÷ 3 = 91,6666… → 91,67.
  definition result.rent_amount equals $10,000.00
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals true
  definition result.lease_days_within_period equals 183
  definition result.period_days equals 366
  definition result.taxpayers_sharing_deduction equals 3
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $91.67
```

## 8. Art. 4.Uno.n): requisitos 3.º y 4.º, cada uno fallando en solitario

Requisito 3.º: «Que el contribuyente no tenga derecho por el mismo período impositivo a ninguna
deducción por inversión en vivienda habitual». Requisito 4.º: «Que la suma de la base liquidable
general y de la base liquidable del ahorro no sea superior a los límites establecidos en el párrafo
primero del apartado cuatro». Los dos llegan ya resueltos al `scope`; aquí se prueba que cada uno
anula la deducción por sí solo, con todo lo demás cumplido y con un alquiler cuyo 20 % ($200.00) no
toca ningún tope, para que la anulación no se pueda confundir con un límite.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_General_Income_Limit_Not_Met:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_General_Income_Limit_Not_Met:
  # Falla solo el requisito 4.º → 0,00.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Entitled_To_Home_Investment_Deduction:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Entitled_To_Home_Investment_Deduction:
  # Falla solo el requisito 3.º: el contribuyente sí tiene derecho a una deducción por inversión
  # en vivienda habitual, luego no puede aplicar esta → 0,00.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals true
  assertion result.primary_residence_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Both_Requirements_Fail:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Both_Requirements_Fail:
  # Los dos requisitos a la vez: 0,00, sin que ninguno de los dos pueda rescatar al otro.
  definition result.rent_amount equals $1,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals true
  assertion result.primary_residence_lease_deduction = $0.00
```

## 9. Art. 4.Uno.n): `negative_money` y la base en `$0` / `$0.01`

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Negative_Rent_Floor_At_Zero:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Negative_Rent_Floor_At_Zero:
  # negative_money: una cantidad satisfecha negativa es un dato fuera de dominio; la deducción,
  # que minora la cuota, no puede ser negativa (ADR 003 §4.1). 20 % de −1.000,00 = −200,00 → 0,00.
  definition result.rent_amount equals -$1,000.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Negative_Rent_One_Cent_Floor_At_Zero:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Negative_Rent_One_Cent_Floor_At_Zero:
  # El céntimo negativo también se acota en 0,00 (20 % de −0,01 = −0,002).
  definition result.rent_amount equals -$0.01
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Zero_Rent:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Zero_Rent:
  # $0 en la base: 20 % de 0,00 = 0,00, sin que el tope de 800,00 lo rescate.
  definition result.rent_amount equals $0.00
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_One_Cent_Rent:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_One_Cent_Rent:
  # $0,01: 20 % de 0,01 = 0,002 → 0,00 al céntimo (el primer alquiler que produce un céntimo de
  # deducción es 0,05, cuyo 20 % sí es 0,01).
  definition result.rent_amount equals $0.01
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $0.00
```

## 10. Art. 4.Uno.n): un solo redondeo

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Rounding_25_Pct:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Rounding_25_Pct:
  # 25 % de 1.234,51 = 308,6275 → 308,63 (sube porque el tercer decimal de la fracción lo pide).
  definition result.rent_amount equals $1,234.51
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $308.63
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Rounding_30_Pct:
  output result scope Valencia_home_lease_deductions.ValenciaPrimaryResidenceLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Rounding_30_Pct:
  # 30 % de 1.234,56 = 370,368 → 370,37.
  definition result.rent_amount equals $1,234.56
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.permanent_intellectual_or_mental_disability equals false
  definition result.gender_violence_victim equals true
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.entitled_to_home_investment_deduction equals false
  assertion result.primary_residence_lease_deduction = $370.37
```

## 11. Art. 4.Uno.ñ): 10 % y límite de 224 euros

`10 % × rent_amount`, con el tope `224,00 × coeficiente × días ÷ días del período ÷ declarantes` y
suelo `$0`. La frontera del límite está en `224 ÷ 10 % = $2,240.00` de alquiler. La vivienda debe
diste «más de 50 kilómetros» (`> 50`, estricto) y el alquiler no puede estar retribuido por el
empleador.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Base_10_Pct:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Base_10_Pct:
  # 51 km, alquiler no retribuido, período completo: 10 % de 1.000,00 = 100,00, por debajo de
  # 224,00.
  definition result.rent_amount equals $1,000.00
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Distance_50_Not_Enough:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Distance_50_Not_Enough:
  # Frontera del requisito 1.º: «diste más de 50 kilómetros» es estricto, así que 50 km exactos
  # NO cumplen → 0,00.
  definition result.rent_amount equals $1,000.00
  definition result.distance_from_previous_residence_km equals 50
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Distance_49:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Distance_49:
  # Por debajo de la frontera: 49 km → 0,00.
  definition result.rent_amount equals $1,000.00
  definition result.distance_from_previous_residence_km equals 49
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Cap_224_Under:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Cap_224_Under:
  # u - 0,01 del límite de 224: 10 % de 2.239,90 = 223,99 → 223,99.
  definition result.rent_amount equals $2,239.90
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $223.99
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Cap_224_At:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Cap_224_At:
  # u del límite de 224: 10 % de 2.240,00 = 224,00, tope exacto → 224,00.
  definition result.rent_amount equals $2,240.00
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $224.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Cap_224_Over:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Cap_224_Over:
  # u + 0,01 del límite de 224: 10 % de 2.240,10 = $224.01 y ya supera el tope → 224,00.
  definition result.rent_amount equals $2,240.10
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $224.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Cap_224_Bites:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Cap_224_Bites:
  # 10.000,00 de alquiler: el 10 % sería 1.000,00 y el tope muerde → 224,00.
  definition result.rent_amount equals $10,000.00
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $224.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Reimbursed_By_Employer:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Reimbursed_By_Employer:
  # Requisito 2.º: «Que las cantidades satisfechas en concepto de arrendamiento no sean
  # retribuidas por el empleador». Retribuidas → no hay deducción, 0,00.
  definition result.rent_amount equals $1,000.00
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals true
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Income_Limit_Not_Met:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Income_Limit_Not_Met:
  # Requisito 3.º de la ñ) en solitario, con la distancia y la no retribución cumplidas → 0,00.
  definition result.rent_amount equals $1,000.00
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Sharing_2:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Sharing_2:
  # «el límite se prorrateará entre ellos por partes iguales»: 224,00 ÷ 2 = 112,00, por debajo del
  # 10 % de 10.000,00 → 112,00.
  definition result.rent_amount equals $10,000.00
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $112.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Sharing_3:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Sharing_3:
  # Tres declarantes: 224,00 ÷ 3 = 74,6666… → 74,67 con un único redondeo final.
  definition result.rent_amount equals $10,000.00
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 3
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $74.67
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Sharing_Zero_No_Prorate:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Sharing_Zero_No_Prorate:
  # zero_divisor en la ñ): cero declarantes está fuera de dominio («Precondición: >= 1») y el
  # divisor blindado no reparte: el límite queda íntegro en 224,00.
  definition result.rent_amount equals $10,000.00
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $224.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Days_183_Of_365:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Days_183_Of_365:
  # Prorrateo por días del límite: 224,00 × 183 ÷ 365 = 112,3068… → 112,31.
  definition result.rent_amount equals $10,000.00
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 183
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $112.31
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Days_183_Of_366_Leap:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Days_183_Of_366_Leap:
  # Período bisiesto de 366 días, mitad exacta: 224,00 × 183 ÷ 366 = 112,00, un céntimo por
  # debajo del caso de 183 de 365, de modo que el módulo no puede fijar el año en 365.
  definition result.rent_amount equals $10,000.00
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 183
  definition result.period_days equals 366
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $112.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Days_1_Of_365:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Days_1_Of_365:
  # Mínimo del dominio de días (período de 365, un día de vigencia): 224,00 ÷ 365 = 0,6136… → 0,61.
  definition result.rent_amount equals $10,000.00
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 1
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $0.61
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Days_Zero:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Days_Zero:
  # Ningún día de vigencia: 224,00 × 0 ÷ 365 = 0,00.
  definition result.rent_amount equals $10,000.00
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 0
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Coef_Half_On_Limit:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Coef_Half_On_Limit:
  # Coeficiente 0,5 sobre el LÍMITE de 224 (ADR 005 §12): 112,00 frente al 10 % de 1.500,00
  # (150,00) → 112,00. Minorando el resultado ya topado daría 75,00.
  definition result.rent_amount equals $1,500.00
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.work_relocation_lease_deduction = $112.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Coef_Half_Not_Biting:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Coef_Half_Not_Biting:
  # El mismo coeficiente con el 10 % de 1.000,00 (100,00) por debajo del límite minorado
  # (112,00): manda el porcentaje → 100,00.
  definition result.rent_amount equals $1,000.00
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.work_relocation_lease_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Coef_Zero:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Coef_Zero:
  # Coeficiente nulo: el límite se anula → 0,00 aunque el 10 % de 1.000,00 sea 100,00.
  definition result.rent_amount equals $1,000.00
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  assertion result.work_relocation_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Coef_Negative_Floor:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Coef_Negative_Floor:
  # Coeficiente negativo fuera de dominio (ADR 003 §3.e.2 y §4.1): 224,00 × (−0,5) = −112,00 se
  # acota en 0,00.
  definition result.rent_amount equals $1,000.00
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  assertion result.work_relocation_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Coef_Days_Sharing_Chain:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Coef_Days_Sharing_Chain:
  # Cadena completa con un único redondeo: 224,00 × 0,5 = 112,00; × 183 ÷ 365 = 56,1534…;
  # ÷ 2 = 28,0767… → 28,08.
  definition result.rent_amount equals $10,000.00
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 183
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.work_relocation_lease_deduction = $28.08
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Negative_Rent_Floor_At_Zero:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Negative_Rent_Floor_At_Zero:
  # negative_money en la ñ): 10 % de −1.000,00 = −100,00, acotado en el suelo de la deducción
  # (ADR 003 §4.1) → 0,00.
  definition result.rent_amount equals -$1,000.00
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_Zero_Rent:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_Zero_Rent:
  # $0 en la base: 10 % de 0,00 = 0,00.
  definition result.rent_amount equals $0.00
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV11_Relocation_One_Cent_Rent:
  output result scope Valencia_home_lease_deductions.ValenciaWorkRelocationLeaseDeduction
scope Test_Oracle_Valencia_W2CV11_Relocation_One_Cent_Rent:
  # $0,01: 10 % de 0,01 = 0,001 → 0,00 al céntimo.
  definition result.rent_amount equals $0.01
  definition result.distance_from_previous_residence_km equals 51
  definition result.rent_reimbursed_by_employer equals false
  definition result.lease_days_within_period equals 365
  definition result.period_days equals 365
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.work_relocation_lease_deduction = $0.00
```

## 12. Lo que este fichero no prueba, y por qué

1. **La compatibilidad de las dos letras** («Esta deducción resultará compatible con la recogida en
   la letra ñ) de este apartado» y la frase simétrica de la ñ). La compatibilidad es una regla de
   suma de la cuota íntegra autonómica, no de ninguna de las dos salidas: cada `scope` devuelve su
   importe por separado y este fichero fija los dos por separado. Que las dos se sumen sin
   incompatibilidad se decide en el módulo que agrega la cuota.
2. **Los requisitos sin campo en la interfaz congelada**: fecha del contrato posterior al 23 de
   abril de 1998 y duración de al menos un año (requisito 1.º de la n), titularidad de otra vivienda
   a menos de 50 km durante la mitad del período (requisito 2.º de la n) con su excepción de la
   Entidad Valenciana de Vivienda y Suelo y la regla de la mujer víctima de violencia de género, y
   que la vivienda arrendada radique en la Comunitat Valenciana (enunciado de la ñ). Quien invoca
   los dos `scope` afirma que concurren (ADR 003 §4.4).
3. **El tramo de la escala autonómica.** Ni la n) ni la ñ) contienen tipos de gravamen: el
   «apartado cuatro» que ambas citan solo suministra el umbral de renta, que llega ya resuelto en
   `general_income_limit_met`. No hay ninguna «cuota íntegra» del cuadro del BOE que comprobar en
   estas dos letras, y por eso este fichero no aporta casos de escala.
4. **La cadena de `label`/`exception`.** Los requisitos de las dos letras son copulativos y no hay
   ningún supuesto que la ley haga prevalecer sobre otro, así que no existe prelación que probar:
   cada requisito fallido se prueba **en solitario** (§8 y §11) y basta con un único fallo para que
   la deducción sea `$0.00`.
