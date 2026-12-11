> Using Canarias_health_and_care_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CA-17 Deducciones por gasto de enfermedad, por familiares dependientes con discapacidad y por cuotas de empleados del hogar

Oracle ciego del ticket `W2-CA-17` (arts. 16 ter, 16 quater y 16 quinquies del Texto Refundido de las
disposiciones legales de la Comunidad Autónoma de Canarias en materia de tributos cedidos por el
Estado, aprobado por el Decreto Legislativo 1/2009). Los valores esperados de este fichero están
deducidos a mano del texto fijado, con la aritmética escrita junto a cada caso, y **no** proceden de
ninguna ejecución del módulo (`AGENTS.md` §5.2). Si un caso falla, el hallazgo es que el módulo o la
spec están mal, y se escala con el cierre JSON.

Texto fijado: `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (BOC-j-2009-90008, líneas 701–767).
La interfaz que se prueba es la `catala-metadata` congelada en `docs/wave2_backlog/canarias.json`, con
huella `d5b438711cd0381640ee244fbdd5e525f651d54f443bca81d1f06fb56d9750af`.

Convenciones que fijan los valores esperados:

- **Un solo redondeo, al final** (ADR 003 §3.d y AGENTS.md §5.4): el porcentaje se compone en
  `decimal` (`deduction_before_limit` y las dos `internal … deduction` son `decimal`) y se convierte a
  `money` una sola vez, ya aplicado el tope. El céntimo se redondea alejándose de cero
  (`src/core/fiscal_types.catala_en.md` §4).
- **Suelo `$0` en cada sumando por separado** (ADR 003 §4.1): un gasto negativo no resta de la
  deducción; aporta cero. Por eso un caso con un gasto negativo y otro positivo no se salda por
  compensación (`Illness_Negative_Component_Does_Not_Offset`).
- **«mayor de N años» y «más de N años» se modelan como `completed_age >= N`** (ADR 002, integrado en
  ADR 003 §1.1): a los 65 años cumplidos ya hay incremento del art. 16 ter.1 y ya se cumple el 2.c del
  art. 16 quinquies. A los 75 cumplidos se cumple el 2.b del art. 16 quinquies («igual o superior a 75
  años», literal).
- **Los límites del art. 16 ter.4 prevalecen sobre el límite anual del párrafo cuarto del art. 16
  ter.1**: por encima de 46.455,00 euros en individual o de 61.770,00 en conjunta «el importe de la
  deducción tendrá un límite anual de 150 euros», de modo que el tope aplicable es el mínimo de los
  dos, jamás una suma. También aquí el incremento de 100 euros de los 65 años es irrelevante frente a
  los 150 (`Illness_One_Hundred_Fifty_Beats_Age_Increment`). El umbral «no … por importe superior a 46.455 euros» deja el valor exacto
  dentro (ADR 003 §1.1, «no supere U» → `<= U`).
- **El incremento de 100 euros es solo de la tributación individual**: el texto dice «Estos límites se
  incrementarán en 100 euros en tributación individual», de modo que en conjunta el tope es 700,00 sin
  incremento por edad ni por discapacidad (`Illness_Joint_Cap_Seven_Hundred` y
  `Illness_Joint_No_Increment_At_Eighty`).
- **Rentas a efectos del art. 16 ter.4 y del art. 16 quater.2**: la suma de `general_tax_base` y
  `savings_tax_base` (Manual de Renta 2025: «la suma de la base imponible general y la base imponible
  del ahorro»), que es lo que comparan los dos importes de base que recibe el *scope*.
- **Art. 16 quater.4 y art. 16 quinquies.1 son compatibles y cada uno lleva su tope de 500,00** (ADR
  006 §3): los dos scopes calculan el 20 % de las mismas cuotas y lo acotan con su propio tope. El
  límite del art. 18.1 (la suma de las deducciones no puede superar la cuota íntegra autonómica) es
  del módulo `Canarias_deduction_limits`, no de estos *scopes*.
- **Solo se asiertan salidas.** Los campos `internal` de la `catala-metadata` congelada
  (`income_limit_met`, `annual_limit`, `deduction_before_limit`, `dependants_deduction`,
  `assistance_contributions_deduction`, `requirements_met`, `contributions_deduction`) no son
  observables desde un *scope* de test: Catala solo expone los `output` de un *scope* invocado. Las
  fronteras se miden por tanto sobre `illness_expense_deduction`,
  `disabled_dependent_deduction` y `household_employee_contributions_deduction`, y cada caso se
  construye para que el importe de salida distinga por sí solo la rama del texto que se quiere
  probar (600,00 frente a 500,00 para el incremento; 150,00 frente a 500,00, 600,00 o 700,00 para el
  umbral de rentas; 0,00 frente al importe completo para la extinción del art. 16 quater.2).
- **Art. 16 quater.2 extingue la deducción entera** (el apartado 1 y el 4) cuando las rentas superan el
  umbral: «Esta deducción no se aplicará cuando el contribuyente haya obtenido rentas … por importe
  superior a 46.455 euros». En cambio el art. 16 quinquies **no tiene umbral de rentas**: solo los
  requisitos del apartado 2.
- **La escala autonómica no aparece en estos artículos**: el ticket no toca el art. 18 bis ni la
  columna «Cuota íntegra» del BOE, que se prueban en `test_canarias_scale_oracle.catala_en.md`; aquí
  no hay tramos que comprobar.

## 1. Texto fijado, copiado literalmente de `sources/`

### Artículo 16 ter — `sources/ccaa/2026/canarias/BOC-j-2009-90008.md:701-727`

```text
###### Artículo 16 ter. Deducción por gasto de enfermedad.

1\. Los contribuyentes podrán deducir un 12% de los gastos y honorarios profesionales abonados durante el periodo impositivo por la prestación de servicios realizada por quienes tengan la condición de profesionales médicos o sanitarios, excepto farmacéuticos, conforme a lo dispuesto en los artículos 2 y 3 de la Ley 44/2003, de 21 de noviembre, de ordenación de las profesiones sanitarias, por motivo de la prevención, diagnóstico y tratamiento de enfermedades, salud dental, embarazo y nacimiento de hijos, accidentes e invalidez, tanto propios como de las personas que se incluyan en el mínimo familiar.

En ningún caso se incluye la asistencia con fines estéticos, excepto cuando constituyan la reparación de daños causados por accidentes o intervenciones que afecten a las personas y los tratamientos destinados a la identidad sexual. Tampoco se integrarán en la base de la deducción las primas satisfechas por seguros médicos ni el importe de las prestaciones médicas que sean reintegrables por la Seguridad Social o las entidades que la sustituyan.

Los contribuyentes podrán deducir un 12% de los gastos en la adquisición de aparatos y complementos, incluidas las gafas graduadas y las lentillas, que por sus características objetivas solo puedan destinarse a suplir las deficiencias físicas de las personas.

Esta deducción tendrá un límite anual de 500 euros en tributación individual y 700 euros en tributación conjunta. Estos límites se incrementarán en 100 euros en tributación individual cuando el contribuyente sea una persona mayor de 65 años o con discapacidad y acredite un grado de discapacidad igual o superior al 65%.

2\. La base de esta deducción estará constituida por las cantidades justificadas con factura.

La factura deberá cumplir todas las condiciones establecidas en el reglamento por el que se regulan las obligaciones de facturación, aprobado por el Real Decreto 1619/2012, de 30 de noviembre. La factura recibida por el contribuyente deberá conservarse durante el plazo de prescripción.

3\. Cuando se trate de gastos y honorarios abonados a profesionales médicos o sanitarios, la aplicación de la deducción queda condicionada a la declaración por parte del contribuyente del número de identificación fiscal del prestador de cada servicio y de su importe anual.

4\. Tendrán derecho a la aplicación de esta deducción los contribuyentes que no hayan obtenido rentas en el periodo impositivo en el que se origina el derecho a la deducción por importe superior a 46.455 euros; y, en el supuesto de tributación conjunta, cuando la unidad familiar no haya obtenido rentas por importe superior a 61.770 euros.

Para contribuyentes que hayan obtenido rentas superiores a 46.455 en tributación individual o superiores a 61.770 euros en el supuesto de tributación conjunta, el importe de la deducción tendrá un límite anual de 150 euros.

> <small>Se modifica, con efectos de 1 de enero de 2025, por la disposición final 11.15 de la Ley 9/2025, de 23 de diciembre. [Ref. BOE-A-2026-7560](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-7560)</small>

> <small>Se modifica, con efectos desde el 1 de enero de 2024, por la disposición final 10.19 de la Ley 5/2024, de 26 de diciembre. [Ref. BOE-A-2025-4913](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-4913)</small>

> <small>Se añade el apartado 3 por la disposición final 7.5 de la Ley 19/2019, de 30 de diciembre. [Ref. BOE-A-2020-1566](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-1566)</small>

> <small>Se añade, con efectos desde el 1 de enero de 2017, por la disposición final 8.13 de la Ley 7/2017, de 27 de diciembre. [Ref. BOE-A-2018-1684](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-1684)</small>
```

### Artículo 16 quater — `sources/ccaa/2026/canarias/BOC-j-2009-90008.md:729-747`

```text
###### Artículo 16 quater. Deducción por familiares dependientes con discapacidad.

1\. Los contribuyentes que tengan derecho a la aplicación del mínimo por discapacidad de descendientes o ascendientes conforme a la normativa estatal del impuesto sobre la renta de las personas físicas, siempre que tales descendientes o ascendientes tuvieran una discapacidad igual o superior al 65%, podrán deducirse de la cuota íntegra autonómica la cantidad de 600 euros por persona con discapacidad.

2\. Esta deducción no se aplicará cuando el contribuyente haya obtenido rentas en el periodo impositivo en el que se origina el derecho a la deducción por importe superior a 46.455 euros; en el supuesto de tributación conjunta, cuando la unidad familiar haya obtenido rentas por importe superior a 61.770 euros.

3\. Cuando varios contribuyentes tengan derecho a la aplicación de la deducción prevista en el presente artículo, se estará a las reglas del prorrateo, convivencia y demás límites previstos en la normativa estatal del impuesto sobre la renta de las personas físicas.

4\. Asimismo, cuando se acredite que las personas con discapacidad necesitan ayuda de terceras personas y generen derecho a la aplicación del mínimo en concepto de gastos de asistencia, conforme a la normativa estatal reguladora del impuesto sobre la renta de las personas físicas, el contribuyente podrá deducirse de la cuota íntegra autonómica la cantidad resultante de aplicar el 20% de las cantidades satisfechas en el periodo impositivo por las cuotas a la Seguridad Social de un trabajador incluido en el Sistema Especial del Régimen General de la Seguridad Social de Empleados del Hogar, con el límite de 500 euros anuales por contribuyente.

Las cuotas satisfechas se atribuirán íntegramente al contribuyente que figure como empleador salvo que se trate de matrimonios en régimen de gananciales, en cuyo caso se atribuirán a los cónyuges por partes iguales. Se deberá consignar en la autoliquidación el número de identificación fiscal o número de identidad de extranjero del empleado que genera el derecho a esta deducción.

> <small>Se modifica, con efectos de 1 de enero de 2025, por la disposición final 11.16 de la Ley 9/2025, de 23 de diciembre. [Ref. BOE-A-2026-7560](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-7560)</small>

> <small>Se modifica, con efectos desde el 1 de enero de 2024, por el art. 1.3 del Decreto-ley 1/2025, de 3 de febrero. [Ref. BOE-A-2025-7592](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-7592)</small>

> <small>Se modifica, con efectos desde el 1 de enero de 2024, por la disposición final 10.20 de la Ley 5/2024, de 26 de diciembre. [Ref. BOE-A-2025-4913](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-4913)</small>

> <small>Se añade, con efectos desde el 1 de enero de 2017, por la disposición final 8.14 de la Ley 7/2017, de 27 de diciembre. [Ref. BOE-A-2018-1684](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-1684)</small>
```

### Artículo 16 quinquies — `sources/ccaa/2026/canarias/BOC-j-2009-90008.md:749-767`

```text
###### Artículo 16 quinquies. Deducción por cuotas satisfechas a la Seguridad Social por la contratación de empleados o empleadas de hogar.

1\. Los contribuyentes podrán deducir un 20 % de las cantidades satisfechas en el periodo impositivo por las cuotas a la Seguridad Social de un trabajador incluido en el Sistema Especial para Empleados del Hogar del Régimen General de la Seguridad Social, correspondiente a la cotización anual de un empleado o empleada del hogar familiar, que constituya la vivienda habitual del empleador o empleadora.

El importe máximo de la deducción no podrá superar los 500 euros anuales, con independencia del número de personas contratadas.

2\. Solo tendrán derecho a la aplicación de esta deducción cualquiera de los siguientes contribuyentes:

a) Los contribuyentes que a la fecha de devengo del impuesto tengan derecho a la aplicación del mínimo por descendientes regulado en la normativa del impuesto sobre la renta de las personas físicas, siempre que perciban rendimientos del trabajo o de actividades económicas.

b) Los contribuyentes que tengan una edad igual o superior a 75 años.

c) Los contribuyentes mayores de 65 años si tienen la consideración de personas con discapacidad física, orgánica o sensorial con un grado igual o superior al 65 por 100 o con discapacidad cognitiva, psicosocial, intelectual o del desarrollo con un grado igual o superior al 33 %.

3\. Las cuotas satisfechas se atribuirán íntegramente al contribuyente que figure como empleador salvo que se trate de matrimonios en régimen de gananciales, en cuyo caso se atribuirán a los cónyuges por partes iguales.

4\. La aplicación de la deducción queda condicionada a la declaración por parte del contribuyente del número de identificación fiscal o número de identidad de extranjero del trabajador incluido en el Sistema Especial para Empleados del Hogar del Régimen General de la Seguridad Social que genera el derecho a esta deducción.

> <small>Se añade, con efectos desde el 1 de enero de 2024, por la disposición final 10.21 de la Ley 5/2024, de 26 de diciembre. [Ref. BOE-A-2025-4913](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-4913)</small>
```

## 2. `CanariasIllnessExpenseDeduction` — art. 16 ter

La deducción es `0,12 × gastos médicos + 0,12 × aparatos y complementos`, cada sumando acotado en
cero y el conjunto acotado por el tope anual aplicable. Aritmética de cada tope:

- individual sin incremento: **500,00**; individual con incremento (65 años o discapacidad ≥ 65 %):
  **600,00**; conjunta: **700,00**; rentas por encima del umbral: **150,00**, cualquiera que sea el
  modo y la edad.
- El tope solo se alcanza multiplicando por 0,12, así que la rejilla de importes previos al tope es de
  0,12 céntimos: 500,00 se toca en 4.166,66 (0,12 × 4.166,66 = 499,9992 → 500,00) y 500,01 en
  4.166,75 (0,12 × 4.166,75 = 500,01); el céntimo exacto 499,99 no es alcanzable con un factor 0,12 y
  el punto inferior representable es 499,98 (4.166,50). La frontera se mide por tanto en 499,98 /
  500,00 / 500,01 antes del tope (`Illness_Cap_Individual_Just_Below`,
  `Illness_Cap_Individual_At_Cap` e `Illness_Cap_Individual_Just_Above`).

```catala
#[test]
declaration scope Test_Canarias_Health_Illness_Twelve_Percent_Base_Case:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Twelve_Percent_Base_Case:
  # Art. 16 ter.1: 0,12 × 1.000,00 = 120,00, por debajo del tope de 500,00.
  definition result.medical_expenses equals $1,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $120.00

#[test]
declaration scope Test_Canarias_Health_Illness_Cap_Individual_Just_Below:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Cap_Individual_Just_Below:
  # 0,12 × 4.166,50 = 499,98: un céntimo largo por debajo del tope de 500,00.
  definition result.medical_expenses equals $4,166.50
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $499.98

#[test]
declaration scope Test_Canarias_Health_Illness_Cap_Individual_At_Cap:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Cap_Individual_At_Cap:
  # 0,12 × 4.166,66 = 499,9992, que redondeado al céntimo es 500,00: la deducción previa al tope
  # coincide con el tope y el resultado es 500,00, no 499,99 (un solo redondeo, ADR 003 §3.d).
  definition result.medical_expenses equals $4,166.66
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $500.00

#[test]
declaration scope Test_Canarias_Health_Illness_Cap_Individual_Just_Above:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Cap_Individual_Just_Above:
  # 0,12 × 4.166,75 = 500,01 antes del tope: un céntimo por encima y el tope lo recorta a 500,00.
  definition result.medical_expenses equals $4,166.75
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $500.00

#[test]
declaration scope Test_Canarias_Health_Illness_Cap_Individual_Far_Above:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Cap_Individual_Far_Above:
  # 0,12 × 10.000,00 = 1.200,00, recortado al tope individual de 500,00.
  definition result.medical_expenses equals $10,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $500.00

#[test]
declaration scope Test_Canarias_Health_Illness_Devices_Only:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Devices_Only:
  # Art. 16 ter.1, párrafo tercero: también el 12 % de los aparatos y complementos (gafas,
  # lentillas). 0,12 × 2.000,00 = 240,00, bajo el tope.
  definition result.medical_expenses equals $0.00
  definition result.medical_devices_expenses equals $2,000.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $240.00

#[test]
declaration scope Test_Canarias_Health_Illness_Both_Components_Added:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Both_Components_Added:
  # Las dos bases del 12 % se suman: 0,12 × 1.000,00 + 0,12 × 1.000,00 = 120,00 + 120,00 = 240,00.
  definition result.medical_expenses equals $1,000.00
  definition result.medical_devices_expenses equals $1,000.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $240.00

#[test]
declaration scope Test_Canarias_Health_Illness_Increment_At_Sixty_Five:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Increment_At_Sixty_Five:
  # «mayor de 65 años» → completed_age >= 65 (ADR 002). Con 65 cumplidos el tope es 500,00 + 100,00
  # = 600,00 y 0,12 × 5.000,00 = 600,00 cabe entero.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 65
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $600.00

#[test]
declaration scope Test_Canarias_Health_Illness_Increment_At_Sixty_Four:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Increment_At_Sixty_Four:
  # Con 64 años no hay incremento: el tope sigue en 500,00 y 600,00 se recorta.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 64
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $500.00

#[test]
declaration scope Test_Canarias_Health_Illness_Increment_At_Sixty_Six:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Increment_At_Sixty_Six:
  # Con 66 años el incremento sigue vigente: tope 600,00, deducción 600,00.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $600.00

#[test]
declaration scope Test_Canarias_Health_Illness_Increment_Disability_At_Least_65:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Increment_Disability_At_Least_65:
  # «un grado de discapacidad igual o superior al 65%»: AtLeast65 da el incremento aunque la edad
  # sea 40. Tope 600,00 y deducción 600,00.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $600.00

#[test]
declaration scope Test_Canarias_Health_Illness_Increment_Disability_Between_33_And_65:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Increment_Disability_Between_33_And_65:
  # El art. 16 ter.1 exige un grado «igual o superior al 65%»: un grado entre el 33 % y el 65 % no
  # incrementa el tope, que se queda en 500,00.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals Between33And65
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $500.00

#[test]
declaration scope Test_Canarias_Health_Illness_Joint_Cap_Seven_Hundred:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Joint_Cap_Seven_Hundred:
  # Conjunta: 0,12 × 6.000,00 = 720,00, recortado al tope de 700,00.
  definition result.medical_expenses equals $6,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 30
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $700.00

#[test]
declaration scope Test_Canarias_Health_Illness_Joint_No_Increment_At_Eighty:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Joint_No_Increment_At_Eighty:
  # El incremento de 100 euros es «en tributación individual»: con 80 años y tributación conjunta el
  # tope es 700,00 y 720,00 se recorta en 700,00 (si se aplicara el incremento en conjunta saldría
  # 720,00).
  definition result.medical_expenses equals $6,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 80
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $700.00

#[test]
declaration scope Test_Canarias_Health_Illness_Joint_Below_Cap:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Joint_Below_Cap:
  # Conjunta por debajo del tope: 0,12 × 3.000,00 = 360,00.
  definition result.medical_expenses equals $3,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $360.00

#[test]
declaration scope Test_Canarias_Health_Illness_Joint_Cap_Just_Below:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Joint_Cap_Just_Below:
  # Frontera inferior del tope de 700,00: 0,12 × 5.833,25 = 699,99.
  definition result.medical_expenses equals $5,833.25
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $699.99

#[test]
declaration scope Test_Canarias_Health_Illness_Income_Threshold_Individual_At_Limit:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Income_Threshold_Individual_At_Limit:
  # Art. 16 ter.4: «no … por importe superior a 46.455 euros» deja el valor exacto dentro (ADR 003
  # §1.1). Con 46.455,00 de rentas el tope sigue siendo 500,00 y 0,12 × 5.000,00 = 600,00 se recorta.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $500.00

#[test]
declaration scope Test_Canarias_Health_Illness_Income_Threshold_Individual_Below:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Income_Threshold_Individual_Below:
  # 46.454,99 = 46.455,00 − 0,01: sigue dentro y el tope de 500,00 se aplica.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $46,454.99
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $500.00

#[test]
declaration scope Test_Canarias_Health_Illness_Income_Threshold_Individual_Above:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Income_Threshold_Individual_Above:
  # 46.455,01 = 46.455,00 + 0,01: «el importe de la deducción tendrá un límite anual de 150 euros»,
  # que prevalece sobre los 500,00 y sobre los 600,00.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $46,455.01
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $150.00

#[test]
declaration scope Test_Canarias_Health_Illness_Income_Threshold_Counts_Savings_Base:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Income_Threshold_Counts_Savings_Base:
  # La renta es la suma de las dos bases: 40.000,00 + 6.455,01 = 46.455,01 supera el umbral aunque
  # la base general se quede muy corta. Límite de 150,00.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.01
  assertion result.illness_expense_deduction = $150.00

#[test]
declaration scope Test_Canarias_Health_Illness_Income_Threshold_Savings_Base_Exact:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Income_Threshold_Savings_Base_Exact:
  # 40.000,00 + 6.455,00 = 46.455,00 exactos: dentro del umbral, tope de 500,00.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.00
  assertion result.illness_expense_deduction = $500.00

#[test]
declaration scope Test_Canarias_Health_Illness_Limit_One_Hundred_Fifty_At_Limit:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Limit_One_Hundred_Fifty_At_Limit:
  # Rentas altas: tope de 150,00. 0,12 × 1.250,00 = 150,00 exactos, de modo que el tope no cambia
  # nada y la deducción es 150,00.
  definition result.medical_expenses equals $1,250.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $150.00

#[test]
declaration scope Test_Canarias_Health_Illness_Limit_One_Hundred_Fifty_Just_Below:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Limit_One_Hundred_Fifty_Just_Below:
  # 0,12 × 1.249,92 = 149,9904 → 149,99: un céntimo por debajo del límite de 150,00.
  definition result.medical_expenses equals $1,249.92
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $149.99

#[test]
declaration scope Test_Canarias_Health_Illness_Limit_One_Hundred_Fifty_Just_Above:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Limit_One_Hundred_Fifty_Just_Above:
  # 0,12 × 1.250,08 = 150,0096, por encima del límite de 150,00: el importe se queda en 150,00.
  definition result.medical_expenses equals $1,250.08
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $150.00

#[test]
declaration scope Test_Canarias_Health_Illness_Joint_Income_Threshold_At_Limit:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Joint_Income_Threshold_At_Limit:
  # En conjunta el umbral es 61.770,00: con ese importe exacto el tope sigue siendo 700,00.
  definition result.medical_expenses equals $6,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $61,770.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $700.00

#[test]
declaration scope Test_Canarias_Health_Illness_Joint_Income_Threshold_Below:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Joint_Income_Threshold_Below:
  # 61.769,99 = 61.770,00 − 0,01: dentro del umbral de la conjunta, tope de 700,00.
  definition result.medical_expenses equals $6,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $61,769.99
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $700.00

#[test]
declaration scope Test_Canarias_Health_Illness_Joint_Income_Threshold_Above:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Joint_Income_Threshold_Above:
  # 61.770,01 = 61.770,00 + 0,01: límite de 150,00 también en conjunta.
  definition result.medical_expenses equals $6,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $61,770.01
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $150.00

#[test]
declaration scope Test_Canarias_Health_Illness_Joint_Threshold_Is_Not_Individual_One:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Joint_Threshold_Is_Not_Individual_One:
  # 50.000,00 supera el umbral individual (46.455,00) pero no el de la conjunta (61.770,00): en
  # conjunta no hay límite de 150,00 y el tope es 700,00.
  definition result.medical_expenses equals $6,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $700.00

#[test]
declaration scope Test_Canarias_Health_Illness_Individual_Threshold_Applies_At_Fifty_Thousand:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Individual_Threshold_Applies_At_Fifty_Thousand:
  # Las mismas rentas que el caso anterior en individual: 50.000,00 > 46.455,00, límite de 150,00.
  definition result.medical_expenses equals $6,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $150.00

#[test]
declaration scope Test_Canarias_Health_Illness_One_Hundred_Fifty_Beats_Age_Increment:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_One_Hundred_Fifty_Beats_Age_Increment:
  # Con 65 años y rentas altas el tope de 150,00 del art. 16 ter.4 prevalece sobre los 600,00 del
  # párrafo cuarto: 0,12 × 5.000,00 = 600,00, pero la deducción es 150,00.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 65
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $150.00

#[test]
declaration scope Test_Canarias_Health_Illness_Twelve_Percent_One_Hundred_Just_Below:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Twelve_Percent_One_Hundred_Just_Below:
  # Frontera de los 100,00 que añade el incremento, medida sobre la deducción: 0,12 × 833,25 =
  # 99,99.
  definition result.medical_expenses equals $833.25
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $99.99

#[test]
declaration scope Test_Canarias_Health_Illness_Twelve_Percent_One_Hundred_At:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Twelve_Percent_One_Hundred_At:
  # 0,12 × 833,33 = 99,9996 → 100,00: el redondeo al céntimo lleva el importe a 100,00 y el tope de
  # 500,00 no interviene.
  definition result.medical_expenses equals $833.33
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $100.00

#[test]
declaration scope Test_Canarias_Health_Illness_Twelve_Percent_One_Hundred_Just_Above:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Twelve_Percent_One_Hundred_Just_Above:
  # 0,12 × 833,42 = 100,0104 → 100,01, por encima de los 100,00 del incremento pero muy por debajo
  # del tope: la deducción no se recorta.
  definition result.medical_expenses equals $833.42
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $100.01

#[test]
declaration scope Test_Canarias_Health_Illness_Negative_Medical_Expenses:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Negative_Medical_Expenses:
  # negative_money: 0,12 × (−1.000,00) = −120,00 y una deducción en cuota no puede ser negativa
  # (ADR 003 §4.1): el suelo es $0.00.
  definition result.medical_expenses equals -$1,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $0.00

#[test]
declaration scope Test_Canarias_Health_Illness_Negative_Devices_Expenses:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Negative_Devices_Expenses:
  # negative_money en la segunda base: 0,12 × (−500,00) = −60,00, acotado en $0.00.
  definition result.medical_expenses equals $0.00
  definition result.medical_devices_expenses equals -$500.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $0.00

#[test]
declaration scope Test_Canarias_Health_Illness_Negative_Component_Does_Not_Offset:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Negative_Component_Does_Not_Offset:
  # El suelo se aplica a cada sumando por separado (ADR 003 §4.1): 0,12 × (−1.000,00) = −120,00
  # aporta 0,00 y 0,12 × 2.000,00 = 240,00 aporta 240,00; el resultado es 240,00 y no los 120,00 que
  # saldrían de compensar los dos gastos.
  definition result.medical_expenses equals -$1,000.00
  definition result.medical_devices_expenses equals $2,000.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $240.00

#[test]
declaration scope Test_Canarias_Health_Illness_Zero_Expenses:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Zero_Expenses:
  # $0 en las dos bases: la deducción es $0.00 y el tope es el general de 500,00.
  definition result.medical_expenses equals $0.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $0.00

#[test]
declaration scope Test_Canarias_Health_Illness_First_Cent_Of_Expense:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_First_Cent_Of_Expense:
  # $0.01 de gasto: 0,12 × 0,01 = 0,0012 → 0,00 al céntimo. El primer céntimo de deducción no
  # aparece hasta que el gasto llega a 0,05 (0,12 × 0,05 = 0,006 → 0,01).
  definition result.medical_expenses equals $0.01
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $0.00

#[test]
declaration scope Test_Canarias_Health_Illness_Negative_Income_Keeps_Limit:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction

scope Test_Canarias_Health_Illness_Negative_Income_Keeps_Limit:
  # Una base negativa no inventa un umbral: −1.000,00 + 0,00 ≤ 46.455,00, el límite de 150,00 no
  # entra y el tope es 500,00.
  definition result.medical_expenses equals $1,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $120.00
```

## 3. `CanariasDisabledDependentDeduction` — art. 16 quater

Son dos deducciones compatibles sobre la misma persona (ADR 006 §3 y Manual de Renta 2025: «podrá
aplicar simultáneamente por un mismo ascendiente o descendiente las deducciones previstas en los
apartados a) y b)»): `600,00 × personas con discapacidad` más, si la persona necesita ayuda de
terceras personas, `0,20 × cuotas` con tope propio de `500,00`. El art. 16 quater.2 extingue las dos
por encima de 46.455,00 (61.770,00 en conjunta).

El tope de 500,00 se toca exacto con cuotas de 2.500,00 (0,20 × 2.500,00 = 500,00) y su frontera en
el céntimo es alcanzable: 2.499,95 → 499,99 y 2.500,05 → 500,01, que el tope recorta a 500,00.

```catala
#[test]
declaration scope Test_Canarias_Health_Disabled_Dependant_Zero_Count:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction

scope Test_Canarias_Health_Disabled_Dependant_Zero_Count:
  # zero_divisor / lista vacía: sin personas con discapacidad (0) y sin cuotas de empleada del
  # hogar, la deducción es $0.00 y no hay ninguna división que romperse.
  definition result.disabled_dependants_count equals 0
  definition result.household_employee_contributions equals $0.00
  definition result.disabled_dependant_requires_assistance equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $0.00

#[test]
declaration scope Test_Canarias_Health_Disabled_Dependant_Singleton:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction

scope Test_Canarias_Health_Disabled_Dependant_Singleton:
  # Una sola persona con discapacidad: 600,00 × 1 = 600,00 (art. 16 quater.1).
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $0.00
  definition result.disabled_dependant_requires_assistance equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $600.00

#[test]
declaration scope Test_Canarias_Health_Disabled_Dependant_Two_Persons:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction

scope Test_Canarias_Health_Disabled_Dependant_Two_Persons:
  # Dos personas con discapacidad: 600,00 × 2 = 1.200,00, sin tope que lo recorte.
  definition result.disabled_dependants_count equals 2
  definition result.household_employee_contributions equals $0.00
  definition result.disabled_dependant_requires_assistance equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $1,200.00

#[test]
declaration scope Test_Canarias_Health_Disabled_Dependant_Three_Persons:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction

scope Test_Canarias_Health_Disabled_Dependant_Three_Persons:
  # Tres personas: 600,00 × 3 = 1.800,00.
  definition result.disabled_dependants_count equals 3
  definition result.household_employee_contributions equals $0.00
  definition result.disabled_dependant_requires_assistance equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $1,800.00

#[test]
declaration scope Test_Canarias_Health_Disabled_Assistance_Cap_At_Limit:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction

scope Test_Canarias_Health_Disabled_Assistance_Cap_At_Limit:
  # Art. 16 quater.4: 0,20 × 2.500,00 = 500,00, justo en el tope.
  definition result.disabled_dependants_count equals 0
  definition result.household_employee_contributions equals $2,500.00
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $500.00

#[test]
declaration scope Test_Canarias_Health_Disabled_Assistance_Cap_Just_Below:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction

scope Test_Canarias_Health_Disabled_Assistance_Cap_Just_Below:
  # 0,20 × 2.499,95 = 499,99: un céntimo por debajo del tope, y en este caso no hay tope que
  # aplique. Es la frontera que fija el ADR 006 §3.
  definition result.disabled_dependants_count equals 0
  definition result.household_employee_contributions equals $2,499.95
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $499.99

#[test]
declaration scope Test_Canarias_Health_Disabled_Assistance_Cap_Just_Above:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction

scope Test_Canarias_Health_Disabled_Assistance_Cap_Just_Above:
  # 0,20 × 2.500,05 = 500,01: un céntimo por encima del tope y ya se recorta a 500,00.
  definition result.disabled_dependants_count equals 0
  definition result.household_employee_contributions equals $2,500.05
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $500.00

#[test]
declaration scope Test_Canarias_Health_Disabled_Assistance_Cap_Far_Above:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction

scope Test_Canarias_Health_Disabled_Assistance_Cap_Far_Above:
  # 0,20 × 3.000,00 = 600,00, recortado al tope propio de 500,00.
  definition result.disabled_dependants_count equals 0
  definition result.household_employee_contributions equals $3,000.00
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $500.00

#[test]
declaration scope Test_Canarias_Health_Disabled_No_Assistance_Requested:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction

scope Test_Canarias_Health_Disabled_No_Assistance_Requested:
  # Sin acreditar que la persona necesita ayuda de terceras personas no hay deducción por cuotas
  # (el art. 16 quater.4 exige el mínimo por gastos de asistencia): solo los 600,00.
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $3,000.00
  definition result.disabled_dependant_requires_assistance equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $600.00

#[test]
declaration scope Test_Canarias_Health_Disabled_Both_Deductions_Adr006_Control:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction

scope Test_Canarias_Health_Disabled_Both_Deductions_Adr006_Control:
  # Caso de control del ADR 006 §3: cuotas 3.000,00, una persona con discapacidad que necesita ayuda
  # de terceras personas y rentas de 30.000,00 (≤ 46.455,00). 600,00 + min(0,20 × 3.000,00 =
  # 600,00; 500,00) = 600,00 + 500,00 = 1.100,00. El art. 16 quinquies sumará sus otros 500,00 sobre
  # las mismas cuotas: 1.600,00 en el capítulo.
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $3,000.00
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $1,100.00

#[test]
declaration scope Test_Canarias_Health_Disabled_Income_Threshold_At_Limit:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction

scope Test_Canarias_Health_Disabled_Income_Threshold_At_Limit:
  # Art. 16 quater.2: 46.455,00 exactos quedan dentro («no se aplicará cuando … por importe
  # superior a 46.455 euros»); la deducción completa es 600,00 + 500,00 = 1.100,00.
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $3,000.00
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $1,100.00

#[test]
declaration scope Test_Canarias_Health_Disabled_Income_Threshold_Below:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction

scope Test_Canarias_Health_Disabled_Income_Threshold_Below:
  # 46.454,99 = 46.455,00 − 0,01: dentro, 1.100,00.
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $3,000.00
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $46,454.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $1,100.00

#[test]
declaration scope Test_Canarias_Health_Disabled_Income_Threshold_Above:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction

scope Test_Canarias_Health_Disabled_Income_Threshold_Above:
  # 46.455,01 = 46.455,00 + 0,01: «Esta deducción no se aplicará», de modo que se pierden los dos
  # apartados, el 1 y el 4: la deducción es $0.00, no 150,00 (el art. 16 quater no tiene límite de
  # 150,00; eso es del art. 16 ter.4).
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $3,000.00
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $46,455.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $0.00

#[test]
declaration scope Test_Canarias_Health_Disabled_Income_Threshold_Counts_Savings_Base:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction

scope Test_Canarias_Health_Disabled_Income_Threshold_Counts_Savings_Base:
  # La renta del art. 16 quater.2 también es la suma de las dos bases: 40.000,00 + 6.455,01 =
  # 46.455,01 supera el umbral y la deducción se extingue.
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $0.00
  definition result.disabled_dependant_requires_assistance equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.01
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $0.00

#[test]
declaration scope Test_Canarias_Health_Disabled_Individual_Threshold_Not_Joint:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction

scope Test_Canarias_Health_Disabled_Individual_Threshold_Not_Joint:
  # 50.000,00 supera el umbral individual: en individual la deducción es $0.00 aunque haya una
  # persona con discapacidad.
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $0.00
  definition result.disabled_dependant_requires_assistance equals false
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $0.00

#[test]
declaration scope Test_Canarias_Health_Disabled_Joint_Threshold_At_Fifty_Thousand:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction

scope Test_Canarias_Health_Disabled_Joint_Threshold_At_Fifty_Thousand:
  # Las mismas 50.000,00 en conjunta están por debajo de 61.770,00: la deducción se aplica entera,
  # 600,00.
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $0.00
  definition result.disabled_dependant_requires_assistance equals false
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.disabled_dependent_deduction = $600.00

#[test]
declaration scope Test_Canarias_Health_Disabled_Joint_Threshold_At_Sixty_One_Seven_Seventy:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction

scope Test_Canarias_Health_Disabled_Joint_Threshold_At_Sixty_One_Seven_Seventy:
  # 61.770,00 exactos en conjunta: dentro del umbral, 600,00 + 500,00 = 1.100,00.
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $3,000.00
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $61,770.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.disabled_dependent_deduction = $1,100.00

#[test]
declaration scope Test_Canarias_Health_Disabled_Joint_Threshold_Above:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction

scope Test_Canarias_Health_Disabled_Joint_Threshold_Above:
  # 61.770,01 = 61.770,00 + 0,01 en conjunta: la deducción se extingue.
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $3,000.00
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $61,770.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.disabled_dependent_deduction = $0.00

#[test]
declaration scope Test_Canarias_Health_Disabled_Negative_Contributions:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction

scope Test_Canarias_Health_Disabled_Negative_Contributions:
  # negative_money: 0,20 × (−3.000,00) = −600,00 aporta cero al sumando de asistencia (suelo por
  # sumando, ADR 003 §4.1) y la deducción se queda en los 600,00 de la persona.
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals -$3,000.00
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $600.00

#[test]
declaration scope Test_Canarias_Health_Disabled_All_Zero:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction

scope Test_Canarias_Health_Disabled_All_Zero:
  # Con cero personas, cero cuotas y la ayuda acreditada no hay nada que deducir: $0.00.
  definition result.disabled_dependants_count equals 0
  definition result.household_employee_contributions equals $0.00
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $0.00

#[test]
declaration scope Test_Canarias_Health_Disabled_Negative_Income_Keeps_Deduction:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction

scope Test_Canarias_Health_Disabled_Negative_Income_Keeps_Deduction:
  # Una base negativa (−1.000,00) no supera el umbral y la deducción de 600,00 se aplica entera.
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $0.00
  definition result.disabled_dependant_requires_assistance equals false
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $600.00
```

## 4. `CanariasHouseholdEmployeeContributionsDeduction` — art. 16 quinquies

`0,20 × cuotas`, con tope de `500,00` «con independencia del número de personas contratadas» (por eso
el tope no depende de ningún conteo de empleadas: el *scope* recibe las cuotas agregadas y el tope es
único). Los requisitos del apartado 2 son alternativos («cualquiera de los siguientes»):
a) mínimo por descendientes **y** rendimientos del trabajo o de actividades económicas; b) 75 años o
más; c) «mayores de 65 años» (≥ 65 por ADR 002) con discapacidad ≥ 65 % o ≥ 33 %. Este artículo **no
tiene umbral de rentas**: no recibe bases imponibles.

```catala
#[test]
declaration scope Test_Canarias_Health_Household_Descendants_With_Income:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction

scope Test_Canarias_Health_Household_Descendants_With_Income:
  # Art. 16 quinquies.2.a: mínimo por descendientes y rendimientos del trabajo. 0,20 × 3.000,00 =
  # 600,00, recortado al tope de 500,00.
  definition result.household_employee_contributions equals $3,000.00
  definition result.entitled_to_descendants_allowance equals true
  definition result.receives_employment_or_business_income equals true
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $500.00

#[test]
declaration scope Test_Canarias_Health_Household_Descendants_Without_Income:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction

scope Test_Canarias_Health_Household_Descendants_Without_Income:
  # El 2.a exige «siempre que perciban rendimientos del trabajo o de actividades económicas»: con el
  # mínimo por descendientes pero sin esos rendimientos no hay derecho, y con 40 años el 2.b y el 2.c
  # tampoco concurren. Deducción $0.00 aunque haya cuotas.
  definition result.household_employee_contributions equals $3,000.00
  definition result.entitled_to_descendants_allowance equals true
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $0.00

#[test]
declaration scope Test_Canarias_Health_Household_Age_Seventy_Four:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction

scope Test_Canarias_Health_Household_Age_Seventy_Four:
  # Art. 16 quinquies.2.b: «edad igual o superior a 75 años». Con 74 años y sin discapacidad no se
  # cumple ningún requisito: $0.00.
  definition result.household_employee_contributions equals $1,000.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 74
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $0.00

#[test]
declaration scope Test_Canarias_Health_Household_Age_Seventy_Five:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction

scope Test_Canarias_Health_Household_Age_Seventy_Five:
  # 75 años cumplidos: requisito cumplido por el 2.b. 0,20 × 1.000,00 = 200,00.
  definition result.household_employee_contributions equals $1,000.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 75
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $200.00

#[test]
declaration scope Test_Canarias_Health_Household_Age_Seventy_Six:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction

scope Test_Canarias_Health_Household_Age_Seventy_Six:
  # 76 años: el 2.b sigue cumplido. 0,20 × 1.000,00 = 200,00.
  definition result.household_employee_contributions equals $1,000.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 76
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $200.00

#[test]
declaration scope Test_Canarias_Health_Household_Age_Sixty_Five_At_Least_65:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction

scope Test_Canarias_Health_Household_Age_Sixty_Five_At_Least_65:
  # 2.c «mayores de 65 años» con discapacidad ≥ 65 %: 65 cumplidos ya cumplen el umbral (ADR 002).
  # 0,20 × 1.000,00 = 200,00.
  definition result.household_employee_contributions equals $1,000.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 65
  definition result.taxpayer_disability_level equals AtLeast65
  assertion result.household_employee_contributions_deduction = $200.00

#[test]
declaration scope Test_Canarias_Health_Household_Age_Sixty_Four_At_Least_65:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction

scope Test_Canarias_Health_Household_Age_Sixty_Four_At_Least_65:
  # Con 64 años el 2.c no se cumple aunque haya discapacidad ≥ 65 %: $0.00.
  definition result.household_employee_contributions equals $1,000.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 64
  definition result.taxpayer_disability_level equals AtLeast65
  assertion result.household_employee_contributions_deduction = $0.00

#[test]
declaration scope Test_Canarias_Health_Household_Age_Sixty_Five_Between_33_And_65:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction

scope Test_Canarias_Health_Household_Age_Sixty_Five_Between_33_And_65:
  # 2.c admite «un grado igual o superior al 33 %» para la discapacidad cognitiva, psicosocial,
  # intelectual o del desarrollo: un grado entre el 33 % y el 65 % basta. 0,20 × 1.000,00 = 200,00.
  definition result.household_employee_contributions equals $1,000.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 65
  definition result.taxpayer_disability_level equals Between33And65
  assertion result.household_employee_contributions_deduction = $200.00

#[test]
declaration scope Test_Canarias_Health_Household_Age_Sixty_Five_No_Disability:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction

scope Test_Canarias_Health_Household_Age_Sixty_Five_No_Disability:
  # Con 65 años y sin discapacidad no concurre ninguno de los tres supuestos del apartado 2: $0.00.
  definition result.household_employee_contributions equals $1,000.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 65
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $0.00

#[test]
declaration scope Test_Canarias_Health_Household_Cap_At_Limit:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction

scope Test_Canarias_Health_Household_Cap_At_Limit:
  # 0,20 × 2.500,00 = 500,00, justo en el tope del art. 16 quinquies.1.
  definition result.household_employee_contributions equals $2,500.00
  definition result.entitled_to_descendants_allowance equals true
  definition result.receives_employment_or_business_income equals true
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $500.00

#[test]
declaration scope Test_Canarias_Health_Household_Cap_Just_Below:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction

scope Test_Canarias_Health_Household_Cap_Just_Below:
  # 0,20 × 2.499,95 = 499,99: un céntimo por debajo del tope y sin recorte.
  definition result.household_employee_contributions equals $2,499.95
  definition result.entitled_to_descendants_allowance equals true
  definition result.receives_employment_or_business_income equals true
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $499.99

#[test]
declaration scope Test_Canarias_Health_Household_Cap_Just_Above:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction

scope Test_Canarias_Health_Household_Cap_Just_Above:
  # 0,20 × 2.500,05 = 500,01: un céntimo por encima del tope y se recorta a 500,00.
  definition result.household_employee_contributions equals $2,500.05
  definition result.entitled_to_descendants_allowance equals true
  definition result.receives_employment_or_business_income equals true
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $500.00

#[test]
declaration scope Test_Canarias_Health_Household_Cap_Ignores_Number_Of_Employees:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction

scope Test_Canarias_Health_Household_Cap_Ignores_Number_Of_Employees:
  # «con independencia del número de personas contratadas»: 5.000,00 de cuotas de dos empleadas dan
  # 0,20 × 5.000,00 = 1.000,00, y el tope es único: 500,00, no 1.000,00.
  definition result.household_employee_contributions equals $5,000.00
  definition result.entitled_to_descendants_allowance equals true
  definition result.receives_employment_or_business_income equals true
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $500.00

#[test]
declaration scope Test_Canarias_Health_Household_Below_Cap:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction

scope Test_Canarias_Health_Household_Below_Cap:
  # 0,20 × 2.000,00 = 400,00, sin recorte.
  definition result.household_employee_contributions equals $2,000.00
  definition result.entitled_to_descendants_allowance equals true
  definition result.receives_employment_or_business_income equals true
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $400.00

#[test]
declaration scope Test_Canarias_Health_Household_Requirements_Gate_Before_Cap:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction

scope Test_Canarias_Health_Household_Requirements_Gate_Before_Cap:
  # Sin requisitos del apartado 2 la deducción es $0.00 aunque las cuotas lleguen al tope: el tope
  # acota, no concede.
  definition result.household_employee_contributions equals $2,500.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $0.00

#[test]
declaration scope Test_Canarias_Health_Household_Negative_Contributions:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction

scope Test_Canarias_Health_Household_Negative_Contributions:
  # negative_money: 0,20 × (−1.000,00) = −200,00 y la deducción se acota en $0.00 (ADR 003 §4.1).
  definition result.household_employee_contributions equals -$1,000.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 75
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $0.00

#[test]
declaration scope Test_Canarias_Health_Household_Zero_Contributions:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction

scope Test_Canarias_Health_Household_Zero_Contributions:
  # Con requisitos pero sin cuotas satisfechas la deducción es $0.00.
  definition result.household_employee_contributions equals $0.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 80
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $0.00
```

## 5. `boundary_dates` — de la fecha de devengo a la edad que reciben estos *scopes*

Los tres *scopes* del ticket reciben `taxpayer_completed_age` como entero: la edad a la fecha de
devengo la calcula el llamador con `Fiscal_types.CompletedAge` (art. 61.3.ª LIRPF), y aquí se fija la
frontera de fechas que alimenta los umbrales de 65 y de 75 años: fin de año (31 de diciembre, fecha de
devengo del art. 12 LIRPF) y 29 de febrero de un año bisiesto (con su recorte al 28 en los no
bisiestos, `src/core/fiscal_types.catala_en.md` §2). Los casos de deducción usan después esos enteros
(`Illness_Increment_At_Sixty_Four`, `_At_Sixty_Five` y `_At_Sixty_Six`; `Household_Age_Seventy_Four`,
`_Seventy_Five`, `_Seventy_Six` y `_Sixty_Five_At_Least_65`).

```catala
#[test]
declaration scope Test_Canarias_Health_Age_At_Year_End_Accrual:
  output age scope Fiscal_types.CompletedAge

scope Test_Canarias_Health_Age_At_Year_End_Accrual:
  # Fecha de devengo, 31 de diciembre de 2026: nacido el 31 de diciembre de 1960 cumple 66 años ese
  # mismo día y entra en el incremento del art. 16 ter.1.
  definition age.birth_date equals |1960-12-31|
  definition age.reference_date equals |2026-12-31|
  assertion age.completed_age = 66

#[test]
declaration scope Test_Canarias_Health_Age_Day_Before_Year_End:
  output age scope Fiscal_types.CompletedAge

scope Test_Canarias_Health_Age_Day_Before_Year_End:
  # Un día antes del devengo (30 de diciembre de 2026) la edad es 65, que por ADR 002 ya alcanza el
  # umbral de «mayor de 65 años» del art. 16 ter.1.
  definition age.birth_date equals |1960-12-31|
  definition age.reference_date equals |2026-12-30|
  assertion age.completed_age = 65

#[test]
declaration scope Test_Canarias_Health_Age_Leap_Day_To_Non_Leap_Year:
  output age scope Fiscal_types.CompletedAge

scope Test_Canarias_Health_Age_Leap_Day_To_Non_Leap_Year:
  # Nacido el 29 de febrero de 1960: en 2026 (no bisiesto) el aniversario se recorta al 28 de
  # febrero, de modo que ese día ya tiene 66 años.
  definition age.birth_date equals |1960-02-29|
  definition age.reference_date equals |2026-02-28|
  assertion age.completed_age = 66

#[test]
declaration scope Test_Canarias_Health_Age_Leap_Day_Day_Before:
  output age scope Fiscal_types.CompletedAge

scope Test_Canarias_Health_Age_Leap_Day_Day_Before:
  # El 27 de febrero de 2026 todavía tiene 65: el recorte al 28 de febrero no adelanta el aniversario
  # más allá de fin de mes.
  definition age.birth_date equals |1960-02-29|
  definition age.reference_date equals |2026-02-27|
  assertion age.completed_age = 65

#[test]
declaration scope Test_Canarias_Health_Age_Leap_Day_In_Leap_Year:
  output age scope Fiscal_types.CompletedAge

scope Test_Canarias_Health_Age_Leap_Day_In_Leap_Year:
  # 29 de febrero de 2024, año bisiesto: el aniversario existe sin recorte y nacido el 29 de febrero
  # de 1960 cumple 64 años, todavía por debajo del umbral de 65 del art. 16 ter.1.
  definition age.birth_date equals |1960-02-29|
  definition age.reference_date equals |2024-02-29|
  assertion age.completed_age = 64

#[test]
declaration scope Test_Canarias_Health_Age_Seventy_Five_At_Accrual:
  output age scope Fiscal_types.CompletedAge

scope Test_Canarias_Health_Age_Seventy_Five_At_Accrual:
  # Art. 16 quinquies.2.b, umbral de 75 años: nacido el 31 de diciembre de 1951, en el devengo de
  # 2026 tiene 75 y cumple el requisito.
  definition age.birth_date equals |1951-12-31|
  definition age.reference_date equals |2026-12-31|
  assertion age.completed_age = 75

#[test]
declaration scope Test_Canarias_Health_Age_Seventy_Four_Day_Before:
  output age scope Fiscal_types.CompletedAge

scope Test_Canarias_Health_Age_Seventy_Four_Day_Before:
  # Un día antes del devengo (30 de diciembre de 2026) tiene 74: el 2.b no se cumple y solo el 2.c
  # podría dar derecho a la deducción del art. 16 quinquies.
  definition age.birth_date equals |1951-12-31|
  definition age.reference_date equals |2026-12-30|
  assertion age.completed_age = 74
```

## 6. Cobertura de umbrales y clases de entrada

Los nombres de la tabla son los de cada `scope` de test sin el prefijo común
`Test_Canarias_Health_`. La frontera del céntimo solo puede medirse antes de aplicar el tope (por
encima del tope el resultado es el tope) y algunos céntimos no son alcanzables con el factor del
artículo: `$600.00` se alcanza con el número de personas, no con céntimos de gasto.

| Umbral | Casos | Aritmética de la frontera |
| :--- | :--- | :--- |
| `$500.00` | `Illness_Cap_Individual_Just_Below` / `_At_Cap` / `_Just_Above`; `Disabled_Assistance_Cap_Just_Below` / `_At_Limit` / `_Just_Above`; `Household_Cap_Just_Below` / `_At_Limit` / `_Just_Above` | con el 12 %: 499,98 / 500,00 / 500,01; con el 20 %: 499,99 / 500,00 / 500,01 |
| `$700.00` | `Illness_Joint_Cap_Just_Below` (699,99), `Illness_Joint_Cap_Seven_Hundred`, `Illness_Joint_Below_Cap` (360,00), `Illness_Joint_No_Increment_At_Eighty`, `Illness_Joint_Income_Threshold_At_Limit`, `Illness_Joint_Threshold_Is_Not_Individual_One` | 699,99 / 700,00; por encima, 720,00 se recorta |
| `$600.00` | `Disabled_Dependant_Zero_Count` / `_Singleton` / `_Two_Persons` / `_Three_Persons`; `Illness_Increment_At_Sixty_Five`, `_At_Sixty_Six`, `_Disability_At_Least_65` | 0 / 1 / 2 / 3 personas: 0,00 / 600,00 / 1.200,00 / 1.800,00; tope 500,00 + 100,00 |
| `$150.00` | `Illness_Limit_One_Hundred_Fifty_Just_Below` / `_At_Limit` / `_Just_Above`; `Illness_Income_Threshold_Individual_Above`, `_Counts_Savings_Base`; `Illness_Joint_Income_Threshold_Above`; `Illness_Individual_Threshold_Applies_At_Fifty_Thousand`; `Illness_One_Hundred_Fifty_Beats_Age_Increment` | 149,99 / 150,00 / 150,01 antes del límite |
| `$100.00` | `Illness_Increment_At_Sixty_Five` (600,00 = 500,00 + 100,00), `Illness_Increment_At_Sixty_Four` (500,00); `Illness_Twelve_Percent_One_Hundred_Just_Below` / `_At` / `_Just_Above` | 99,99 / 100,00 / 100,01 de deducción |
| `$46,455.00` | `Illness_Income_Threshold_Individual_At_Limit` / `_Below` / `_Above` / `_Savings_Base_Exact` / `_Counts_Savings_Base`; `Illness_Individual_Threshold_Applies_At_Fifty_Thousand`; `Disabled_Income_Threshold_At_Limit` / `_Below` / `_Above` / `_Counts_Savings_Base`; `Disabled_Individual_Threshold_Not_Joint`; `Disabled_Joint_Threshold_At_Fifty_Thousand` | 46.454,99 / 46.455,00 / 46.455,01 de rentas |
| `$61,770.00` | `Illness_Joint_Income_Threshold_At_Limit` / `_Below` / `_Above`; `Disabled_Joint_Threshold_At_Fifty_Thousand`, `Disabled_Joint_Threshold_At_Sixty_One_Seven_Seventy`, `Disabled_Joint_Threshold_Above` | 61.769,99 / 61.770,00 / 61.770,01 de rentas |
| `12 %` | todo el §2 | 0,12 × cada base, con el suelo por sumando |
| `20 %` | §3 y §4 | 0,20 × cuotas, con tope propio en cada *scope* |
| `65 años` | `Illness_Increment_At_Sixty_Four` / `_At_Sixty_Five` / `_At_Sixty_Six`; `Household_Age_Sixty_Four_At_Least_65` / `_Sixty_Five_At_Least_65` / `_Sixty_Five_No_Disability` / `_Sixty_Five_Between_33_And_65` | 64 / 65 / 66 cumplidos (ADR 002) |
| `75 años` | `Household_Age_Seventy_Four` / `_Seventy_Five` / `_Seventy_Six` | 74 / 75 / 76 cumplidos |
| `65 %` | `Illness_Increment_Disability_At_Least_65` / `_Between_33_And_65`; `Household_Age_Sixty_Five_At_Least_65` / `_Sixty_Four_At_Least_65` | `AtLeast65` frente a `Between33And65` y `None` |
| `33 %` | `Household_Age_Sixty_Five_Between_33_And_65` | `Between33And65` basta para el 2.c del art. 16 quinquies |

Clases de entrada declaradas por el ticket:

- **`negative_money`**: `Illness_Negative_Medical_Expenses` (`-$1,000.00` de gasto médico),
  `Illness_Negative_Devices_Expenses` (`-$500.00` de aparatos), `Illness_Negative_Component_Does_Not_Offset`
  (gasto negativo junto a otro positivo: no compensa), `Illness_Negative_Income_Keeps_Limit`
  (`-$1,000.00` de base general), `Disabled_Negative_Contributions` (`-$3,000.00` de cuotas),
  `Disabled_Negative_Income_Keeps_Deduction` (`-$1,000.00` de base general) y
  `Household_Negative_Contributions` (`-$1,000.00` de cuotas).
- **`zero_divisor`** (divisor propio del ticket, `dependant`): `Disabled_Dependant_Zero_Count` y
  `Disabled_All_Zero` con `disabled_dependants_count = 0`. El conteo del art. 16 quater.1 solo
  multiplica (600,00 × 0 = 0,00) y el tope del art. 16 quinquies no depende del número de empleadas
  (`Household_Cap_Ignores_Number_Of_Employees`): no hay otra división que blindar.
- **`boundary_dates`**: §5, con `|2026-12-31|` (fin de año y fecha de devengo), `|2026-12-30|`,
  `|2026-02-28|` (fin de febrero no bisiesto), `|2026-02-27|` y `|2024-02-29|` (29 de febrero de un año
  bisiesto).

La cadena de excepciones del texto queda probada donde el resultado cambia: el límite de 150,00 del
art. 16 ter.4 prevalece sobre el tope anual y sobre el incremento
(`Illness_Income_Threshold_Individual_Above`, `Illness_Joint_Income_Threshold_Above`,
`Illness_Individual_Threshold_Applies_At_Fifty_Thousand`,
`Illness_One_Hundred_Fifty_Beats_Age_Increment`); la extinción del art. 16 quater.2 prevalece sobre las
dos deducciones del artículo (`Disabled_Income_Threshold_Above`, `Disabled_Individual_Threshold_Not_Joint`,
`Disabled_Joint_Threshold_Above`); el incremento de 100,00 no se extiende a la conjunta
(`Illness_Joint_No_Increment_At_Eighty`); y el tope del art. 16 quinquies.1 no concede el derecho que
niega el apartado 2 (`Household_Requirements_Gate_Before_Cap`).

## 7. Lo que estos casos dejan fuera y las dudas que abren

1. **No hay escala autonómica en estos artículos.** Las columnas «Base liquidable» y «Cuota íntegra»
   del cuadro del art. 18 bis no intervienen en el art. 16 ter, 16 quater ni 16 quinquies, y la
   comprobación de los tramos es del ticket de la escala (`test_canarias_scale_oracle.catala_en.md`).
   El único límite de conjunto del capítulo es el del art. 18.1 y vive en `Canarias_deduction_limits`.
2. **Orden de los dos topes del art. 16 ter** (duda del Planner, D-7). Los casos fijan la lectura del
   Manual de Renta 2025: por encima del umbral de rentas el tope de 150,00 sustituye al de 500,00,
   600,00 o 700,00. El texto del apartado 4 admite leerse como una deducción distinta para quien supera
   el umbral; si la auditoría encuentra otra lectura, se cambia el caso, no el resultado.
3. **Compatibilidad de los dos 20 %** (ADR 006 §3). Los tests fijan el tope propio de cada *scope*
   (500,00 cada uno, 1.100,00 en el control del ADR para el art. 16 quater), pero la acumulación de los
   dos sobre las mismas cuotas y el límite del art. 18.1 no se pueden probar dentro de un solo *scope*:
   quedan del lado del módulo de límites y del contraste con Renta WEB que el ADR deja pendiente.
4. **La base del art. 16 ter.1 y las exclusiones del párrafo segundo** (asistencia estética, primas de
   seguros médicos y prestaciones reintegrables) son calificaciones del gasto que aporta el llamador:
   el *scope* recibe `medical_expenses` ya depurada y por eso no hay caso que las pruebe.
