> Using Lsc_profit_sharing_remuneration

# Tests (Oracle) — W4-LSC-06 Remuneración mediante participación en beneficios (art. 218) y remuneración vinculada a las acciones (art. 219)

Oracle ciego del ticket `W4-LSC-06` (arts. 218 y 219 del texto refundido de la Ley de Sociedades
de Capital). Los valores esperados de este fichero están deducidos **a mano** del texto fijado, con
la aritmética escrita junto a cada caso, y no proceden de ninguna ejecución del módulo
(`AGENTS.md` §5.2). Si un caso falla, el hallazgo es que el módulo o la spec están mal: se escala
con el cierre JSON, no se ajusta el caso.

Texto fijado: `sources/lsc_1_2010/2026/BOE-A-2010-10544.md` (BOE-A-2010-10544, commit
71d07b76177e89a689b272407a8a08ec108cd77c) [LSC_1_2010]. La interfaz que se prueba es la
`catala-metadata` congelada en `docs/wave4_backlog/lsc.json`, con huella
`7d4965ebb0ab6c45af6bd6a7801e3aaf092805a7457c29bd7f620cd943828fbd` (la que fija el recongelado de `ADR 048`, que añade la entrada `profit_for_the_year`; la
anterior, `ffaee9e6…83674f`, era la del `ADR 030 §8.6` y la de antes, `9f42eb13…f9609a`, solo
cambiaba el comentario del alcance del art. 219). Las dos lecturas que el árbitro fijó para este ticket son `ADR 030 §6.2` (el exceso
del art. 219 es aritmético) y `ADR 030 §6.3` (el suelo `$0` de la cadena del art. 218.3 recae sobre
la detracción y no sobre el remanente).

## 0. Convenciones que fijan los valores esperados

- **Los porcentajes se entregan como fracción** (`percentage_applicable`,
  `statutory_maximum_percentage`, `general_meeting_percentage`,
  `statutory_preferential_dividend_percentage`): el diez por ciento del art. 218.2 es `10%` y el
  cuatro por ciento del art. 218.3 es `4%`. La nota del Planner en `consumes` lo dice («como
  fracción») y es la única lectura coherente con un `content decimal`.
- **Un solo redondeo por importe legal** (ADR 003 §3.d y §3.c.1). Cada importe legal de este
  módulo —el dividendo preferente del art. 218.3 y la participación del art. 218.2— es **un solo
  producto** `money * decimal`, con el redondeo al céntimo alejándose de cero que `money` aplica en
  cada operación (`src/core/fiscal_types.catala_en.md` §4). Por eso `$1,234.56 × 4 % = $49.3824`
  vale `$49.38` y `$10.10 × 5 % = $0.505` vale `$0.51` (mitad al alza, que en importes positivos es
  alejarse de cero).
- **`profit_available_for_sharing` es un importe legal**, no un artefacto intermedio: es «los
  beneficios líquidos» del art. 218.3 después de cubrir las atenciones de las dos reservas y de
  haber reconocido el dividendo preferente. Por eso la spec lo declara `content money` y cada resta
  es exacta al céntimo entre importes ya redondeados (ADR 003 §3.c.2).
- **El suelo `$0` de la cadena del art. 218.3 recae sobre la detracción, no sobre el remanente**
  (ADR 030 §6.3). `profit_available_for_sharing` —«los beneficios líquidos» menos las dos
  atenciones y el dividendo preferente— **conserva su signo**, porque es un importe que la ley
  nombra y el precepto no lo declara no negativo; lo que el art. 218.3 prohíbe es detraer una
  participación negativa, y por eso el suelo se aplica al final, sobre `profit_sharing_amount`. Con
  un remanente de `−$0.01` y un porcentaje del `10 %` la detracción sería `−$0.001`, que el suelo
  deja en `$0.00`; el remanente publicado sigue siendo `−$0.01`. El dividendo preferente conserva
  su importe en todo caso, porque es un derecho ya reconocido a los accionistas.
- **Un beneficio negativo conserva su signo hasta el suelo** (ADR 023 §2): `distributable_profit`
  negativo entra con signo negativo y el resultado cae en `$0.00` por el suelo, no por un valor
  absoluto.
- **Cuotas de titularidad y porcentajes en `[0, 1]`** (ADR 003 §3.e.2): ni un porcentaje negativo
  ni uno superior al 100 % producen un resultado fuera de rango.
- **Las meras comparaciones de porcentaje se hacen en `decimal`** (ADR 003 §3.a), de modo que el
  umbral del diez por ciento del art. 218.2 no se desplaza un céntimo: `10.01 %` supera el tope y
  `10 %` no.
- **`statutory_maximum_exceeded` es la infracción del tope legal del art. 218.2**, no el exceso de
  la junta sobre el máximo estatutario. El art. 218.2 dice literalmente «el porcentaje máximo de
  participación en ningún caso podrá ser superior al diez por ciento»: lo que se compara con el diez
  por ciento es el **máximo estatutario**, y en la sociedad anónima el art. 218 no fija tope alguno,
  así que la marca es `false` fuera de la sociedad limitada. El exceso de la junta sobre el máximo
  estatutario no deja rastro en la spec más que en el recorte de `percentage_applicable`, que sí se
  prueba en §2.3.

## 1. Texto fijado, copiado literalmente de `sources/`

### Artículo 218 LSC — `sources/lsc_1_2010/2026/BOE-A-2010-10544.md:2303-2312`

```text
###### Artículo 218. Remuneración mediante participación en beneficios.

1\. Cuando el sistema de retribución incluya una participación en los beneficios, los estatutos sociales determinarán concretamente la participación o el porcentaje máximo de la misma. En este último caso, la junta general determinará el porcentaje aplicable dentro del máximo establecido en los estatutos sociales.

2\. En la sociedad de responsabilidad limitada, el porcentaje máximo de participación en ningún caso podrá ser superior al diez por ciento de los beneficios repartibles entre los socios.

3\. En la sociedad anónima, la participación solo podrá ser detraída de los beneficios líquidos y después de estar cubiertas las atenciones de la reserva legal y de la estatutaria y de haberse reconocido a los accionistas un dividendo del cuatro por ciento del valor nominal de las acciones o el tipo más alto que los estatutos hayan establecido.

<small>Se modifica por el art. único.11 de la Ley 31/2014, de 3 de diciembre. [Ref. BOE-A-2014-12589](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12589).</small>
```

### Artículo 219 LSC — `sources/lsc_1_2010/2026/BOE-A-2010-10544.md:2313-2320`

```text
###### Artículo 219. Remuneración vinculada a las acciones de la sociedad.

1\. En la sociedad anónima, cuando el sistema de remuneración de los administradores incluya la entrega de acciones o de opciones sobre acciones, o retribuciones referenciadas al valor de las acciones deberá preverse expresamente en los estatutos sociales y su aplicación requerirá un acuerdo de la junta general de accionistas.

2\. El acuerdo de la junta general de accionistas deberá incluir el número máximo de acciones que se podrán asignar en cada ejercicio a este sistema de remuneración, el precio de ejercicio o el sistema de cálculo del precio de ejercicio de las opciones sobre acciones, el valor de las acciones que, en su caso, se tome como referencia y el plazo de duración del plan.

<small>Se modifica por el art. único.12 de la Ley 31/2014, de 3 de diciembre. [Ref. BOE-A-2014-12589](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12589).</small>
```

## 2. Alcance `LscDirectorProfitSharingPercentage` (art. 218.1 y 218.2)

La cadena del art. 218.1 y 218.2, en tres pasos:

1. Los estatutos fijan «la participación o el porcentaje máximo»; el llamador entrega ese máximo en
   `statutory_maximum_percentage`.
2. La junta general determina «el porcentaje aplicable **dentro del máximo establecido en los
   estatutos**»; el llamador entrega su decisión en `general_meeting_percentage`.
3. En la sociedad de responsabilidad limitada, ese máximo «en ningún caso podrá ser superior al
   diez por ciento de los beneficios repartibles», así que el techo efectivo de una sociedad
   limitada es `min(statutory_maximum_percentage, 10%)`; en la anónima no hay tope legal en el
   art. 218 y el techo es el estatutario.

De ahí `percentage_applicable = min(general_meeting_percentage, techo efectivo)`, acotado a `[0, 1]`
(ADR 003 §3.e.2), y `statutory_maximum_exceeded = true` solo si el máximo estatutario de una
sociedad limitada supera el `10%`.

### 2.1 Sociedad anónima: el techo es el estatutario y no hay tope del diez por ciento

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Percentage_Sa_Within_Statutory_Ceiling:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingPercentage

scope Test_Lsc_Profit_Sharing_Percentage_Sa_Within_Statutory_Ceiling:
  # is_limited_liability_company: false — sociedad anónima (art. 218.3 abre la regla de la anónima).
  # statutory_maximum_percentage: 15% — máximo estatutario del art. 218.1 (fracción).
  # general_meeting_percentage: 12% — acuerdo de la junta dentro del máximo (art. 218.1).
  definition result.is_limited_liability_company equals false
  definition result.statutory_maximum_percentage equals 15%
  definition result.general_meeting_percentage equals 12%
  # min(12%, 15%) = 12%: la junta se movió dentro del máximo estatutario.
  assertion result.percentage_applicable = 12%
  # El art. 218 no impone tope a la anónima: la marca del art. 218.2 no aplica.
  assertion result.statutory_maximum_exceeded = false
```

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Percentage_Sa_Meeting_Above_Statutory_Maximum:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingPercentage

scope Test_Lsc_Profit_Sharing_Percentage_Sa_Meeting_Above_Statutory_Maximum:
  # is_limited_liability_company: false — sociedad anónima.
  # statutory_maximum_percentage: 15% — máximo estatutario del art. 218.1.
  # general_meeting_percentage: 20% — la junta se excede del máximo estatutario.
  definition result.is_limited_liability_company equals false
  definition result.statutory_maximum_percentage equals 15%
  definition result.general_meeting_percentage equals 20%
  # «dentro del máximo establecido en los estatutos»: el aplicable se recorta a 15%, no al 20%.
  assertion result.percentage_applicable = 15%
  # El exceso de la junta no es el hecho del art. 218.2, que habla del máximo estatutario.
  assertion result.statutory_maximum_exceeded = false
```

### 2.2 El tope del diez por ciento del art. 218.2 en su frontera: `9 %`, `10 %` y `11 %`

El umbral es el diez por ciento **del máximo estatutario** de una sociedad limitada. El límite es
del tramo que lo cumple: `10 %` todavía no supera el tope («no podrá ser superior al diez por
ciento»), y `10.01 %` sí.

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Percentage_Srl_Statutory_Maximum_9_99_Percent:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingPercentage

scope Test_Lsc_Profit_Sharing_Percentage_Srl_Statutory_Maximum_9_99_Percent:
  # is_limited_liability_company: true — sociedad de responsabilidad limitada (art. 218.2).
  # statutory_maximum_percentage: 9.99% — 10% − 0.01, un punto por debajo del tope legal.
  # general_meeting_percentage: 9.99% — la junta aplica todo el máximo.
  definition result.is_limited_liability_company equals true
  definition result.statutory_maximum_percentage equals 9.99%
  definition result.general_meeting_percentage equals 9.99%
  # min(9.99%, min(9.99%, 10%)) = 9.99%: por debajo del tope no hay recorte.
  assertion result.percentage_applicable = 9.99%
  assertion result.statutory_maximum_exceeded = false
```

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Percentage_Srl_Statutory_Maximum_10_Percent:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingPercentage

scope Test_Lsc_Profit_Sharing_Percentage_Srl_Statutory_Maximum_10_Percent:
  # is_limited_liability_company: true — sociedad de responsabilidad limitada.
  # statutory_maximum_percentage: 10% — exactamente el tope del art. 218.2, que se cumple.
  # general_meeting_percentage: 10% — la junta aplica el máximo íntegro.
  definition result.is_limited_liability_company equals true
  definition result.statutory_maximum_percentage equals 10%
  definition result.general_meeting_percentage equals 10%
  # «en ningún caso podrá ser superior al diez por ciento»: el diez por ciento es legal.
  assertion result.percentage_applicable = 10%
  assertion result.statutory_maximum_exceeded = false
```

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Percentage_Srl_Statutory_Maximum_10_01_Percent:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingPercentage

scope Test_Lsc_Profit_Sharing_Percentage_Srl_Statutory_Maximum_10_01_Percent:
  # is_limited_liability_company: true — sociedad de responsabilidad limitada.
  # statutory_maximum_percentage: 10.01% — un punto por encima del tope del art. 218.2.
  # general_meeting_percentage: 10.01% — la junta aplica el máximo estatutario íntegro.
  definition result.is_limited_liability_company equals true
  definition result.statutory_maximum_percentage equals 10.01%
  definition result.general_meeting_percentage equals 10.01%
  # El tope se impone a la cláusula estatutaria: el aplicable se queda en 10%.
  assertion result.percentage_applicable = 10%
  # 10.01% > 10%: la cláusula estatutaria infringe el art. 218.2.
  assertion result.statutory_maximum_exceeded = true
```

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Percentage_Srl_Statutory_Maximum_20_Percent:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingPercentage

scope Test_Lsc_Profit_Sharing_Percentage_Srl_Statutory_Maximum_20_Percent:
  # is_limited_liability_company: true — sociedad de responsabilidad limitada.
  # statutory_maximum_percentage: 20% — cláusula estatutaria muy por encima del tope legal.
  # general_meeting_percentage: 10% — la junta se queda prudentemente en el tope.
  definition result.is_limited_liability_company equals true
  definition result.statutory_maximum_percentage equals 20%
  definition result.general_meeting_percentage equals 10%
  # min(10%, min(20%, 10%)) = 10% por las dos vías.
  assertion result.percentage_applicable = 10%
  # La infracción la produce el estatuto (20% > 10%), no la junta.
  assertion result.statutory_maximum_exceeded = true
```

### 2.3 El recorte de la junta sobre el máximo estatutario (art. 218.1)

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Percentage_Srl_Meeting_Above_Statutory_Maximum:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingPercentage

scope Test_Lsc_Profit_Sharing_Percentage_Srl_Meeting_Above_Statutory_Maximum:
  # is_limited_liability_company: true — sociedad de responsabilidad limitada.
  # statutory_maximum_percentage: 8% — máximo estatutario dentro del tope legal.
  # general_meeting_percentage: 12% — la junta se sale del máximo estatutario.
  definition result.is_limited_liability_company equals true
  definition result.statutory_maximum_percentage equals 8%
  definition result.general_meeting_percentage equals 12%
  # «dentro del máximo establecido en los estatutos»: el aplicable es 8%.
  assertion result.percentage_applicable = 8%
  # El estatuto (8%) cumple el tope del 10%: la marca del art. 218.2 es false.
  assertion result.statutory_maximum_exceeded = false
```

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Percentage_Srl_Meeting_Zero:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingPercentage

scope Test_Lsc_Profit_Sharing_Percentage_Srl_Meeting_Zero:
  # is_limited_liability_company: true — sociedad de responsabilidad limitada.
  # statutory_maximum_percentage: 10% — máximo estatutario en el tope legal.
  # general_meeting_percentage: 0% — la junta no concede participación alguna.
  definition result.is_limited_liability_company equals true
  definition result.statutory_maximum_percentage equals 10%
  definition result.general_meeting_percentage equals 0.00
  # min(0%, 10%) = 0%: sin participación no hay retribución en beneficios.
  assertion result.percentage_applicable = 0.00
  assertion result.statutory_maximum_exceeded = false
```

### 2.4 El acotado `[0, 1]` de los porcentajes (ADR 003 §3.e.2)

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Percentage_Sa_Above_One_Clamped:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingPercentage

scope Test_Lsc_Profit_Sharing_Percentage_Sa_Above_One_Clamped:
  # is_limited_liability_company: false — sociedad anónima, sin tope del art. 218.2.
  # statutory_maximum_percentage: 120% — máximo estatutario imposible (más que el beneficio).
  # general_meeting_percentage: 120% — la junta aplica ese máximo imposible.
  definition result.is_limited_liability_company equals false
  definition result.statutory_maximum_percentage equals 120%
  definition result.general_meeting_percentage equals 120%
  # Una fracción que prorratea un beneficio se acota a la unidad (ADR 003 §3.e.2).
  assertion result.percentage_applicable = 100%
  # El art. 218 no fija tope a la anónima: el acotado es de aritmética, no del art. 218.2.
  assertion result.statutory_maximum_exceeded = false
```

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Percentage_Srl_Negative_Meeting_Percentage:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingPercentage

scope Test_Lsc_Profit_Sharing_Percentage_Srl_Negative_Meeting_Percentage:
  # is_limited_liability_company: true — sociedad de responsabilidad limitada.
  # statutory_maximum_percentage: 10% — máximo estatutario en el tope legal.
  # general_meeting_percentage: -5% — acuerdo imposible: una participación negativa.
  definition result.is_limited_liability_company equals true
  definition result.statutory_maximum_percentage equals 10%
  definition result.general_meeting_percentage equals -5%
  # El suelo del acotado es 0: una participación no puede ser negativa (ADR 003 §3.e.2).
  assertion result.percentage_applicable = 0.00
  assertion result.statutory_maximum_exceeded = false
```

## 3. Alcance `LscDirectorProfitSharingAmount` (art. 218.2 y 218.3)

### 3.1 La cadena del art. 218.3 en la sociedad anónima

«La participación solo podrá ser detraída de los beneficios líquidos y después de estar cubiertas
las atenciones de la reserva legal y de la estatutaria y de haberse reconocido a los accionistas un
dividendo del cuatro por ciento del valor nominal de las acciones o el tipo más alto que los
estatutos hayan establecido». La cadena, con un solo redondeo por importe legal:

1. `priority_dividend_percentage = max(4 %, statutory_preferential_dividend_percentage)` — «el
   cuatro por ciento … **o el tipo más alto** que los estatutos hayan establecido».
2. `priority_dividend_amount = nominal_share_value × priority_dividend_percentage` (un producto,
   redondeado al céntimo).
3. `profit_available_for_sharing = distributable_profit − legal_reserve_endowment −
   statutory_reserve_endowment − priority_dividend_amount`, **sin suelo**: el remanente conserva su
   signo cuando las atenciones y el dividendo agotan o superan los beneficios líquidos, porque el
   art. 218.3 nombra ese importe y no lo declara no negativo (ADR 030 §6.3).
4. `profit_sharing_amount = max($0, profit_available_for_sharing × percentage_applicable)` (un
   producto redondeado al céntimo y **el suelo `$0` sobre la detracción**): lo que el precepto
   prohíbe es detraer una participación negativa, no que el remanente sea negativo (ADR 030 §6.3).

### 3.2 El umbral del cuatro por ciento en su frontera: `3 %`, `4 %` y `5 %`

Casos comunes a §3.2.1 a §3.2.5: `distributable_profit = $100,000.00`,
`legal_reserve_endowment = $10,000.00`, `statutory_reserve_endowment = $5,000.00`,
`nominal_share_value = $50,000.00`, `percentage_applicable = 5 %`.

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Amount_Sa_Preferential_Dividend_3_Percent_Below_Four:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Lsc_Profit_Sharing_Amount_Sa_Preferential_Dividend_3_Percent_Below_Four:
  # is_limited_liability_company: false — sociedad anónima (art. 218.3).
  # distributable_profit: $100,000.00 — beneficios líquidos y repartibles entre los socios.
  # percentage_applicable: 5% — participación aprobada conforme al art. 218.1.
  # legal_reserve_endowment: $10,000.00 — atención de la reserva legal (art. 218.3 y 274.1).
  # statutory_reserve_endowment: $5,000.00 — atención de la reserva estatutaria (art. 218.3).
  # nominal_share_value: $50,000.00 — valor nominal de las acciones (art. 218.3).
  # statutory_preferential_dividend_percentage: 3% — tipo estatutario por debajo del legal.
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $100,000.00
  definition result.profit_for_the_year equals $100,000.00
  definition result.percentage_applicable equals 5%
  definition result.legal_reserve_endowment equals $10,000.00
  definition result.statutory_reserve_endowment equals $5,000.00
  definition result.nominal_share_value equals $50,000.00
  definition result.statutory_preferential_dividend_percentage equals 3%
  # max(4%, 3%) = 4%: prevalece el tipo legal del art. 218.3.
  # $50,000.00 × 4% = $2,000.00 (producto en un solo paso).
  assertion result.priority_dividend_amount = $2,000.00
  # $100,000.00 − $10,000.00 − $5,000.00 − $2,000.00 = $83,000.00 disponibles.
  # $83,000.00 × 5% = $4,150.00 de participación.
  assertion result.profit_sharing_amount = $4,150.00
```

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Amount_Sa_Preferential_Dividend_4_Percent_Exact:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Lsc_Profit_Sharing_Amount_Sa_Preferential_Dividend_4_Percent_Exact:
  # is_limited_liability_company: false — sociedad anónima.
  # distributable_profit: $100,000.00 — beneficios líquidos del art. 218.3.
  # percentage_applicable: 5% — participación aprobada.
  # legal_reserve_endowment: $10,000.00 — reserva legal.
  # statutory_reserve_endowment: $5,000.00 — reserva estatutaria.
  # nominal_share_value: $50,000.00 — valor nominal de las acciones.
  # statutory_preferential_dividend_percentage: 4% — el tipo estatutario coincide con el legal.
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $100,000.00
  definition result.profit_for_the_year equals $100,000.00
  definition result.percentage_applicable equals 5%
  definition result.legal_reserve_endowment equals $10,000.00
  definition result.statutory_reserve_endowment equals $5,000.00
  definition result.nominal_share_value equals $50,000.00
  definition result.statutory_preferential_dividend_percentage equals 4%
  # max(4%, 4%) = 4%: el empate se resuelve en el tipo legal.
  # $50,000.00 × 4% = $2,000.00.
  assertion result.priority_dividend_amount = $2,000.00
  # ($100,000.00 − $10,000.00 − $5,000.00 − $2,000.00) × 5% = $83,000.00 × 5% = $4,150.00.
  assertion result.profit_sharing_amount = $4,150.00
```

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Amount_Sa_Preferential_Dividend_5_Percent_Above_Four:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Lsc_Profit_Sharing_Amount_Sa_Preferential_Dividend_5_Percent_Above_Four:
  # is_limited_liability_company: false — sociedad anónima.
  # distributable_profit: $100,000.00 — beneficios líquidos del art. 218.3.
  # percentage_applicable: 5% — participación aprobada.
  # legal_reserve_endowment: $10,000.00 — reserva legal.
  # statutory_reserve_endowment: $5,000.00 — reserva estatutaria.
  # nominal_share_value: $50,000.00 — valor nominal de las acciones.
  # statutory_preferential_dividend_percentage: 5% — tipo estatutario más alto que el legal.
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $100,000.00
  definition result.profit_for_the_year equals $100,000.00
  definition result.percentage_applicable equals 5%
  definition result.legal_reserve_endowment equals $10,000.00
  definition result.statutory_reserve_endowment equals $5,000.00
  definition result.nominal_share_value equals $50,000.00
  definition result.statutory_preferential_dividend_percentage equals 5%
  # max(4%, 5%) = 5%: «o el tipo más alto que los estatutos hayan establecido».
  # $50,000.00 × 5% = $2,500.00.
  assertion result.priority_dividend_amount = $2,500.00
  # $100,000.00 − $10,000.00 − $5,000.00 − $2,500.00 = $82,500.00.
  # $82,500.00 × 5% = $4,125.00.
  assertion result.profit_sharing_amount = $4,125.00
```

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Amount_Sa_No_Statutory_Preferential_Dividend:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Lsc_Profit_Sharing_Amount_Sa_No_Statutory_Preferential_Dividend:
  # is_limited_liability_company: false — sociedad anónima.
  # distributable_profit: $100,000.00 — beneficios líquidos del art. 218.3.
  # percentage_applicable: 5% — participación aprobada.
  # legal_reserve_endowment: $10,000.00 — reserva legal.
  # statutory_reserve_endowment: $5,000.00 — reserva estatutaria.
  # nominal_share_value: $50,000.00 — valor nominal de las acciones.
  # statutory_preferential_dividend_percentage: 0% — los estatutos no fijan tipo más alto.
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $100,000.00
  definition result.profit_for_the_year equals $100,000.00
  definition result.percentage_applicable equals 5%
  definition result.legal_reserve_endowment equals $10,000.00
  definition result.statutory_reserve_endowment equals $5,000.00
  definition result.nominal_share_value equals $50,000.00
  definition result.statutory_preferential_dividend_percentage equals 0.00
  # max(4%, 0%) = 4%: sin tipo estatutario rige el cuatro por ciento legal.
  # $50,000.00 × 4% = $2,000.00.
  assertion result.priority_dividend_amount = $2,000.00
  # $83,000.00 × 5% = $4,150.00.
  assertion result.profit_sharing_amount = $4,150.00
```

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Amount_Sa_Preferential_Dividend_6_Percent:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Lsc_Profit_Sharing_Amount_Sa_Preferential_Dividend_6_Percent:
  # is_limited_liability_company: false — sociedad anónima.
  # distributable_profit: $100,000.00 — beneficios líquidos del art. 218.3.
  # percentage_applicable: 5% — participación aprobada.
  # legal_reserve_endowment: $10,000.00 — reserva legal.
  # statutory_reserve_endowment: $5,000.00 — reserva estatutaria.
  # nominal_share_value: $50,000.00 — valor nominal de las acciones.
  # statutory_preferential_dividend_percentage: 6% — tipo estatutario alto.
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $100,000.00
  definition result.profit_for_the_year equals $100,000.00
  definition result.percentage_applicable equals 5%
  definition result.legal_reserve_endowment equals $10,000.00
  definition result.statutory_reserve_endowment equals $5,000.00
  definition result.nominal_share_value equals $50,000.00
  definition result.statutory_preferential_dividend_percentage equals 6%
  # max(4%, 6%) = 6%; $50,000.00 × 6% = $3,000.00.
  assertion result.priority_dividend_amount = $3,000.00
  # $100,000.00 − $10,000.00 − $5,000.00 − $3,000.00 = $82,000.00; × 5% = $4,100.00.
  assertion result.profit_sharing_amount = $4,100.00
```

### 3.3 La sociedad limitada no pasa por la cadena del art. 218.3

El art. 218.3 empieza «En la sociedad anónima» y el art. 218.2, para la limitada, solo habla de los
«beneficios repartibles entre los socios». En la limitada, por tanto, no hay dividendo preferente
del cuatro por ciento ni atención previa de reservas dentro de este artículo: el disponible es el
beneficio repartible y la participación su porcentaje, con el tope del diez por ciento ya aplicado
en §2.

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Amount_Srl_Ten_Percent_Of_Distributable_Profit:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Lsc_Profit_Sharing_Amount_Srl_Ten_Percent_Of_Distributable_Profit:
  # is_limited_liability_company: true — sociedad de responsabilidad limitada (art. 218.2).
  # distributable_profit: $100,000.00 — beneficios repartibles entre los socios (art. 218.2).
  # percentage_applicable: 10% — el tope del art. 218.2, ya aprobado en el alcance del porcentaje.
  # legal_reserve_endowment: $10,000.00 — dotación de la reserva legal (art. 274.1).
  # statutory_reserve_endowment: $5,000.00 — reserva estatutaria.
  # nominal_share_value: $50,000.00 — valor nominal de las participaciones.
  # statutory_preferential_dividend_percentage: 6% — tipo estatutario que en la anónima sería el preferente.
  definition result.is_limited_liability_company equals true
  definition result.distributable_profit equals $100,000.00
  definition result.profit_for_the_year equals $100,000.00
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $10,000.00
  definition result.statutory_reserve_endowment equals $5,000.00
  definition result.nominal_share_value equals $50,000.00
  definition result.statutory_preferential_dividend_percentage equals 6%
  # El art. 218.3 no rige en la limitada: no hay dividendo preferente del cuatro por ciento.
  assertion result.priority_dividend_amount = $0.00
  # Tampoco se restan aquí las reservas: «diez por ciento de los beneficios repartibles».
  # $100,000.00 × 10% = $10,000.00.
  assertion result.profit_sharing_amount = $10,000.00
```

### 3.4 El umbral `$0` en su frontera: `$0.00` y `$0.01`

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Amount_Srl_Zero_Distributable_Profit:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Lsc_Profit_Sharing_Amount_Srl_Zero_Distributable_Profit:
  # is_limited_liability_company: true — sociedad de responsabilidad limitada.
  # distributable_profit: $0.00 — no hay beneficios repartibles (art. 218.2).
  # percentage_applicable: 10% — el tope del art. 218.2.
  # legal_reserve_endowment: $0.00 — sin dotación ese ejercicio.
  # statutory_reserve_endowment: $0.00 — sin reserva estatutaria.
  # nominal_share_value: $0.00 — sin valor nominal relevante en la limitada.
  # statutory_preferential_dividend_percentage: 0% — sin tipo estatutario.
  definition result.is_limited_liability_company equals true
  definition result.distributable_profit equals $0.00
  definition result.profit_for_the_year equals $0.00
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $0.00
  definition result.statutory_reserve_endowment equals $0.00
  definition result.nominal_share_value equals $0.00
  definition result.statutory_preferential_dividend_percentage equals 0.00
  # $0.00 × 10% = $0.00: cero es el suelo y el resultado.
  assertion result.profit_sharing_amount = $0.00
  assertion result.priority_dividend_amount = $0.00
```

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Amount_Srl_One_Cent_Distributable_Profit:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Lsc_Profit_Sharing_Amount_Srl_One_Cent_Distributable_Profit:
  # is_limited_liability_company: true — sociedad de responsabilidad limitada.
  # distributable_profit: $0.01 — un céntimo de beneficios repartibles.
  # percentage_applicable: 10% — el tope del art. 218.2.
  # legal_reserve_endowment: $0.00 — sin dotación.
  # statutory_reserve_endowment: $0.00 — sin reserva estatutaria.
  # nominal_share_value: $0.00 — sin valor nominal relevante.
  # statutory_preferential_dividend_percentage: 0% — sin tipo estatutario.
  definition result.is_limited_liability_company equals true
  definition result.distributable_profit equals $0.01
  definition result.profit_for_the_year equals $0.01
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $0.00
  definition result.statutory_reserve_endowment equals $0.00
  definition result.nominal_share_value equals $0.00
  definition result.statutory_preferential_dividend_percentage equals 0.00
  # $0.01 × 10% = $0.001, que redondeado al céntimo es $0.00 (no llega a medio céntimo).
  assertion result.profit_sharing_amount = $0.00
  assertion result.priority_dividend_amount = $0.00
```

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Amount_Srl_Ten_Cents_Distributable_Profit:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Lsc_Profit_Sharing_Amount_Srl_Ten_Cents_Distributable_Profit:
  # is_limited_liability_company: true — sociedad de responsabilidad limitada.
  # distributable_profit: $0.10 — diez céntimos de beneficios repartibles.
  # percentage_applicable: 10% — el tope del art. 218.2.
  # legal_reserve_endowment: $0.00 — sin dotación.
  # statutory_reserve_endowment: $0.00 — sin reserva estatutaria.
  # nominal_share_value: $0.00 — sin valor nominal relevante.
  # statutory_preferential_dividend_percentage: 0% — sin tipo estatutario.
  definition result.is_limited_liability_company equals true
  definition result.distributable_profit equals $0.10
  definition result.profit_for_the_year equals $0.10
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $0.00
  definition result.statutory_reserve_endowment equals $0.00
  definition result.nominal_share_value equals $0.00
  definition result.statutory_preferential_dividend_percentage equals 0.00
  # $0.10 × 10% = $0.01 exacto: el primer céntimo de participación posible.
  assertion result.profit_sharing_amount = $0.01
  assertion result.priority_dividend_amount = $0.00
```

### 3.5 El suelo `$0` cuando las reservas y el dividendo agotan o superan el beneficio

El remanente del paso 3 se publica con su signo y el suelo recae sobre la participación detraída
(ADR 030 §6.3): en los casos con remanente negativo la participación esperada es `$0.00` por el
suelo de la detracción, no porque el remanente se haya recortado antes de operar.

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Amount_Sa_Available_Exactly_Zero:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Lsc_Profit_Sharing_Amount_Sa_Available_Exactly_Zero:
  # is_limited_liability_company: false — sociedad anónima (art. 218.3).
  # distributable_profit: $17,000.00 — beneficios líquidos del ejercicio.
  # percentage_applicable: 5% — participación aprobada.
  # legal_reserve_endowment: $10,000.00 — atención de la reserva legal.
  # statutory_reserve_endowment: $5,000.00 — atención de la reserva estatutaria.
  # nominal_share_value: $50,000.00 — valor nominal de las acciones.
  # statutory_preferential_dividend_percentage: 0% — rige el cuatro por ciento legal.
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $17,000.00
  definition result.profit_for_the_year equals $17,000.00
  definition result.percentage_applicable equals 5%
  definition result.legal_reserve_endowment equals $10,000.00
  definition result.statutory_reserve_endowment equals $5,000.00
  definition result.nominal_share_value equals $50,000.00
  definition result.statutory_preferential_dividend_percentage equals 0.00
  # $50,000.00 × 4% = $2,000.00.
  assertion result.priority_dividend_amount = $2,000.00
  # $17,000.00 − $10,000.00 − $5,000.00 − $2,000.00 = $0.00 exacto: el dividendo se reconoce
  # íntegro y no queda nada que detraer.
  assertion result.profit_sharing_amount = $0.00
```

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Amount_Sa_Available_Fifty_Cents:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Lsc_Profit_Sharing_Amount_Sa_Available_Fifty_Cents:
  # is_limited_liability_company: false — sociedad anónima.
  # distributable_profit: $17,000.50 — medio euro por encima de las atenciones y el dividendo.
  # percentage_applicable: 10% — participación aprobada en el tope legal de la anónima.
  # legal_reserve_endowment: $10,000.00 — atención de la reserva legal.
  # statutory_reserve_endowment: $5,000.00 — atención de la reserva estatutaria.
  # nominal_share_value: $50,000.00 — valor nominal de las acciones.
  # statutory_preferential_dividend_percentage: 0% — rige el cuatro por ciento legal.
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $17,000.50
  definition result.profit_for_the_year equals $17,000.50
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $10,000.00
  definition result.statutory_reserve_endowment equals $5,000.00
  definition result.nominal_share_value equals $50,000.00
  definition result.statutory_preferential_dividend_percentage equals 0.00
  # $50,000.00 × 4% = $2,000.00.
  assertion result.priority_dividend_amount = $2,000.00
  # $17,000.50 − $10,000.00 − $5,000.00 − $2,000.00 = $0.50 disponibles.
  # $0.50 × 10% = $0.05.
  assertion result.profit_sharing_amount = $0.05
```

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Amount_Sa_Available_One_Cent_Of_Profit:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Lsc_Profit_Sharing_Amount_Sa_Available_One_Cent_Of_Profit:
  # is_limited_liability_company: false — sociedad anónima.
  # distributable_profit: $17,000.10 — deja exactamente un céntimo de disponible.
  # percentage_applicable: 10% — participación aprobada.
  # legal_reserve_endowment: $10,000.00 — atención de la reserva legal.
  # statutory_reserve_endowment: $5,000.00 — atención de la reserva estatutaria.
  # nominal_share_value: $50,000.00 — valor nominal de las acciones.
  # statutory_preferential_dividend_percentage: 0% — rige el cuatro por ciento legal.
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $17,000.10
  definition result.profit_for_the_year equals $17,000.10
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $10,000.00
  definition result.statutory_reserve_endowment equals $5,000.00
  definition result.nominal_share_value equals $50,000.00
  definition result.statutory_preferential_dividend_percentage equals 0.00
  assertion result.priority_dividend_amount = $2,000.00
  # $17,000.10 − $10,000.00 − $5,000.00 − $2,000.00 = $0.10 disponibles.
  # $0.10 × 10% = $0.01.
  assertion result.profit_sharing_amount = $0.01
```

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Amount_Sa_Available_Negative_One_Cent:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Lsc_Profit_Sharing_Amount_Sa_Available_Negative_One_Cent:
  # is_limited_liability_company: false — sociedad anónima.
  # distributable_profit: $16,999.99 — un céntimo menos que las atenciones y el dividendo.
  # percentage_applicable: 10% — participación aprobada.
  # legal_reserve_endowment: $10,000.00 — atención de la reserva legal.
  # statutory_reserve_endowment: $5,000.00 — atención de la reserva estatutaria.
  # nominal_share_value: $50,000.00 — valor nominal de las acciones.
  # statutory_preferential_dividend_percentage: 0% — rige el cuatro por ciento legal.
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $16,999.99
  definition result.profit_for_the_year equals $16,999.99
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $10,000.00
  definition result.statutory_reserve_endowment equals $5,000.00
  definition result.nominal_share_value equals $50,000.00
  definition result.statutory_preferential_dividend_percentage equals 0.00
  # El dividendo del art. 218.3 se reconoce íntegro: es anterior a la participación.
  assertion result.priority_dividend_amount = $2,000.00
  # $16,999.99 − $10,000.00 − $5,000.00 − $2,000.00 = −$0.01 de remanente, con su signo (ADR 030
  # §6.3); la detracción sería −$0.01 × 10% = −$0.001, que el suelo $0 deja en $0.00.
  assertion result.profit_sharing_amount = $0.00
```

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Amount_Sa_Reserves_Exceed_Profit:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Lsc_Profit_Sharing_Amount_Sa_Reserves_Exceed_Profit:
  # is_limited_liability_company: false — sociedad anónima.
  # distributable_profit: $10,000.00 — beneficios líquidos del ejercicio.
  # percentage_applicable: 10% — participación aprobada.
  # legal_reserve_endowment: $8,000.00 — reserva legal.
  # statutory_reserve_endowment: $4,000.00 — reserva estatutaria.
  # nominal_share_value: $50,000.00 — valor nominal de las acciones.
  # statutory_preferential_dividend_percentage: 4% — tipo estatutario del cuatro por ciento.
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $10,000.00
  definition result.profit_for_the_year equals $10,000.00
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $8,000.00
  definition result.statutory_reserve_endowment equals $4,000.00
  definition result.nominal_share_value equals $50,000.00
  definition result.statutory_preferential_dividend_percentage equals 4%
  # $50,000.00 × 4% = $2,000.00, reconocido a los accionistas antes de la participación.
  assertion result.priority_dividend_amount = $2,000.00
  # $10,000.00 − $8,000.00 − $4,000.00 − $2,000.00 = −$4,000.00 de remanente, con su signo
  # (ADR 030 §6.3); la detracción sería −$4,000.00 × 10% = −$400.00, que el suelo $0 deja en $0.00.
  assertion result.profit_sharing_amount = $0.00
```

### 3.6 Beneficio negativo (clase `negative_money`)

Un beneficio líquido negativo no es una base de participación, pero el importe **conserva su signo**
hasta la operación (ADR 023 §2 y ADR 030 §6.3): nunca se convierte en un valor absoluto ni se acota
el remanente. El suelo `$0` recae sobre la detracción, que es lo que el art. 218.3 no permite que
sea negativa.

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Amount_Srl_Negative_Distributable_Profit:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Lsc_Profit_Sharing_Amount_Srl_Negative_Distributable_Profit:
  # is_limited_liability_company: true — sociedad de responsabilidad limitada.
  # distributable_profit: -$1,000.00 — pérdidas: no hay beneficio repartible (art. 218.2).
  # percentage_applicable: 10% — el tope del art. 218.2.
  # legal_reserve_endowment: $0.00 — sin dotación.
  # statutory_reserve_endowment: $0.00 — sin reserva estatutaria.
  # nominal_share_value: $0.00 — sin valor nominal relevante en la limitada.
  # statutory_preferential_dividend_percentage: 0% — sin tipo estatutario.
  definition result.is_limited_liability_company equals true
  definition result.distributable_profit equals -$1,000.00
  definition result.profit_for_the_year equals -$1,000.00
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $0.00
  definition result.statutory_reserve_endowment equals $0.00
  definition result.nominal_share_value equals $0.00
  definition result.statutory_preferential_dividend_percentage equals 0.00
  # −$1,000.00 × 10% = −$100.00: la detracción conserva el signo del beneficio y el suelo $0 de la
  # participación la deja en $0.00 (ADR 030 §6.3 y ADR 023 §2).
  assertion result.profit_sharing_amount = $0.00
  # En la limitada no hay dividendo preferente del art. 218.3.
  assertion result.priority_dividend_amount = $0.00
```

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Amount_Sa_Negative_Distributable_Profit:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Lsc_Profit_Sharing_Amount_Sa_Negative_Distributable_Profit:
  # is_limited_liability_company: false — sociedad anónima.
  # distributable_profit: -$1,000.00 — pérdidas del ejercicio.
  # percentage_applicable: 10% — participación aprobada.
  # legal_reserve_endowment: $0.00 — sin atención de reserva legal ese ejercicio.
  # statutory_reserve_endowment: $0.00 — sin reserva estatutaria.
  # nominal_share_value: $50,000.00 — valor nominal de las acciones.
  # statutory_preferential_dividend_percentage: 0% — rige el cuatro por ciento legal.
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals -$1,000.00
  definition result.profit_for_the_year equals -$1,000.00
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $0.00
  definition result.statutory_reserve_endowment equals $0.00
  definition result.nominal_share_value equals $50,000.00
  definition result.statutory_preferential_dividend_percentage equals 0.00
  # $50,000.00 × 4% = $2,000.00: el dividendo es un derecho reconocido y no depende del signo
  # del beneficio del ejercicio.
  assertion result.priority_dividend_amount = $2,000.00
  # -$1,000.00 − $0.00 − $0.00 − $2,000.00 = −$3,000.00 de remanente, con su signo (ADR 030 §6.3);
  # la detracción sería −$3,000.00 × 10% = −$300.00, que el suelo $0 deja en $0.00.
  assertion result.profit_sharing_amount = $0.00
```

### 3.7 Participación nula y redondeo de medio céntimo

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Amount_Sa_Zero_Percentage_Applicable:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Lsc_Profit_Sharing_Amount_Sa_Zero_Percentage_Applicable:
  # is_limited_liability_company: false — sociedad anónima.
  # distributable_profit: $100,000.00 — beneficios líquidos.
  # percentage_applicable: 0% — la junta no aprobó participación alguna.
  # legal_reserve_endowment: $10,000.00 — reserva legal.
  # statutory_reserve_endowment: $5,000.00 — reserva estatutaria.
  # nominal_share_value: $50,000.00 — valor nominal de las acciones.
  # statutory_preferential_dividend_percentage: 0% — rige el cuatro por ciento legal.
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $100,000.00
  definition result.profit_for_the_year equals $100,000.00
  definition result.percentage_applicable equals 0.00
  definition result.legal_reserve_endowment equals $10,000.00
  definition result.statutory_reserve_endowment equals $5,000.00
  definition result.nominal_share_value equals $50,000.00
  definition result.statutory_preferential_dividend_percentage equals 0.00
  # El dividendo del art. 218.3 se reconoce igualmente: $50,000.00 × 4% = $2,000.00.
  assertion result.priority_dividend_amount = $2,000.00
  # $83,000.00 × 0% = $0.00.
  assertion result.profit_sharing_amount = $0.00
```

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Amount_Srl_Half_Cent_Rounding:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Lsc_Profit_Sharing_Amount_Srl_Half_Cent_Rounding:
  # is_limited_liability_company: true — sociedad de responsabilidad limitada.
  # distributable_profit: $10.10 — beneficios repartibles que dan medio céntimo exacto.
  # percentage_applicable: 5% — participación aprobada.
  # legal_reserve_endowment: $0.00 — sin dotación.
  # statutory_reserve_endowment: $0.00 — sin reserva estatutaria.
  # nominal_share_value: $0.00 — sin valor nominal relevante en la limitada.
  # statutory_preferential_dividend_percentage: 0% — sin tipo estatutario.
  definition result.is_limited_liability_company equals true
  definition result.distributable_profit equals $10.10
  definition result.profit_for_the_year equals $10.10
  definition result.percentage_applicable equals 5%
  definition result.legal_reserve_endowment equals $0.00
  definition result.statutory_reserve_endowment equals $0.00
  definition result.nominal_share_value equals $0.00
  definition result.statutory_preferential_dividend_percentage equals 0.00
  # $10.10 × 5% = $0.505: `money` redondea el céntimo alejándose de cero → $0.51.
  # Un solo producto, un solo redondeo (ADR 003 §3.d): encadenar redondeos daría $0.50.
  assertion result.profit_sharing_amount = $0.51
  assertion result.priority_dividend_amount = $0.00
```

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Amount_Sa_Preferential_Dividend_Fractional_Cent:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Lsc_Profit_Sharing_Amount_Sa_Preferential_Dividend_Fractional_Cent:
  # is_limited_liability_company: false — sociedad anónima.
  # distributable_profit: $1,000.00 — beneficios líquidos.
  # percentage_applicable: 10% — participación aprobada.
  # legal_reserve_endowment: $0.00 — sin dotación de reserva legal.
  # statutory_reserve_endowment: $0.00 — sin reserva estatutaria.
  # nominal_share_value: $1,234.56 — valor nominal de las acciones con céntimos.
  # statutory_preferential_dividend_percentage: 0% — rige el cuatro por ciento legal.
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $1,000.00
  definition result.profit_for_the_year equals $1,000.00
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $0.00
  definition result.statutory_reserve_endowment equals $0.00
  definition result.nominal_share_value equals $1,234.56
  definition result.statutory_preferential_dividend_percentage equals 0.00
  # $1,234.56 × 4% = $49.3824 → $49.38 (un producto, un redondeo).
  assertion result.priority_dividend_amount = $49.38
  # $1,000.00 − $0.00 − $0.00 − $49.38 = $950.62 disponibles.
  # $950.62 × 10% = $95.062 → $95.06.
  assertion result.profit_sharing_amount = $95.06
```

### 3.4 Beneficios líquidos del ejercicio frente a máximo distribuible

```catala
#[test]
declaration scope Test_Lsc_Profit_Sharing_Amount_Sa_Zero_Year_Profit_Free_Reserves:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Lsc_Profit_Sharing_Amount_Sa_Zero_Year_Profit_Free_Reserves:
  # is_limited_liability_company: false — sociedad anónima.
  # profit_for_the_year: $0.00 — el ejercicio no ha generado beneficio.
  # distributable_profit: $200,000.00 — máximo distribuible del art. 273.2, que incluye reservas de
  #   libre disposición y no es la base del art. 218.3.
  # percentage_applicable: 10% — participación aprobada.
  # legal_reserve_endowment y statutory_reserve_endowment: $0.00 — sin dotaciones que hacer.
  # nominal_share_value: $100,000.00 y 0% estatutario — rige el cuatro por ciento legal.
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $200,000.00
  definition result.profit_for_the_year equals $0.00
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $0.00
  definition result.statutory_reserve_endowment equals $0.00
  definition result.nominal_share_value equals $100,000.00
  definition result.statutory_preferential_dividend_percentage equals 0.00
  # $100,000.00 × 4% = $4,000.00 de dividendo preferente.
  assertion result.priority_dividend_amount = $4,000.00
  # $0.00 − $0.00 − $0.00 − $4,000.00 = −$4,000.00 disponibles: el suelo $0 recae sobre la
  # detracción, así que la participación es $0.00 y no $0.00 × 10% de $200,000.00 = $20,000.00.
  assertion result.profit_sharing_amount = $0.00
```

## 4. Alcance `LscShareBasedDirectorRemuneration` (art. 219)

El art. 219.1 acumula dos requisitos —«deberá preverse expresamente en los estatutos sociales **y**
su aplicación requerirá un acuerdo de la junta general»—, de modo que el sistema solo es aplicable
si concurren los dos. El art. 219.2 añade el contenido del acuerdo, del que este módulo solo toma
«el número máximo de acciones que se podrán asignar en cada ejercicio» frente a las asignadas.

**El exceso es aritmético y la aplicabilidad se publica aparte** (ADR 030 §6.2). El único número que
el precepto nombra es el máximo acordado, así que
`shares_exceeding_agreement = max(shares_assigned_in_the_year − maximum_shares_agreed, 0)` **en los
dos regímenes**: asignar menos que el máximo no es excederlo, y la falta de previsión estatutaria o
de acuerdo no inventa un exceso —el art. 219 no dice qué ocurre si se aplica el sistema sin ellas, y
una consecuencia que el texto no prevé no se deduce de su silencio (ADR 003 §1.2.6)—. Ese hecho se
publica en `share_based_remuneration_applicable`.

```catala
#[test]
declaration scope Test_Lsc_Share_Based_Remuneration_Assignment_At_Maximum:
  output result scope Lsc_profit_sharing_remuneration.LscShareBasedDirectorRemuneration

scope Test_Lsc_Share_Based_Remuneration_Assignment_At_Maximum:
  # share_based_remuneration_set_in_bylaws: true — previsión expresa en los estatutos (art. 219.1).
  # general_meeting_agreement: true — acuerdo de la junta general de accionistas (art. 219.1).
  # maximum_shares_agreed: 1,000 — número máximo por ejercicio del acuerdo (art. 219.2).
  # shares_assigned_in_the_year: 1,000 — asignación que agota justo el máximo.
  definition result.share_based_remuneration_set_in_bylaws equals true
  definition result.general_meeting_agreement equals true
  definition result.maximum_shares_agreed equals 1000
  definition result.shares_assigned_in_the_year equals 1000
  # Estatutos y acuerdo concurren: el sistema es aplicable (art. 219.1).
  assertion result.share_based_remuneration_applicable = true
  # 1,000 − 1,000 = 0: agotar el máximo no es excederlo.
  assertion result.shares_exceeding_agreement = 0
```

```catala
#[test]
declaration scope Test_Lsc_Share_Based_Remuneration_Assignment_One_Above_Maximum:
  output result scope Lsc_profit_sharing_remuneration.LscShareBasedDirectorRemuneration

scope Test_Lsc_Share_Based_Remuneration_Assignment_One_Above_Maximum:
  # share_based_remuneration_set_in_bylaws: true — previsión estatutaria.
  # general_meeting_agreement: true — acuerdo de la junta general.
  # maximum_shares_agreed: 1,000 — número máximo por ejercicio.
  # shares_assigned_in_the_year: 1,001 — una acción por encima del máximo acordado.
  definition result.share_based_remuneration_set_in_bylaws equals true
  definition result.general_meeting_agreement equals true
  definition result.maximum_shares_agreed equals 1000
  definition result.shares_assigned_in_the_year equals 1001
  assertion result.share_based_remuneration_applicable = true
  # 1,001 − 1,000 = 1 acción fuera del acuerdo del art. 219.2.
  assertion result.shares_exceeding_agreement = 1
```

```catala
#[test]
declaration scope Test_Lsc_Share_Based_Remuneration_Assignment_One_Below_Maximum:
  output result scope Lsc_profit_sharing_remuneration.LscShareBasedDirectorRemuneration

scope Test_Lsc_Share_Based_Remuneration_Assignment_One_Below_Maximum:
  # share_based_remuneration_set_in_bylaws: true — previsión estatutaria.
  # general_meeting_agreement: true — acuerdo de la junta general.
  # maximum_shares_agreed: 1,000 — número máximo por ejercicio.
  # shares_assigned_in_the_year: 999 — una acción por debajo del máximo.
  definition result.share_based_remuneration_set_in_bylaws equals true
  definition result.general_meeting_agreement equals true
  definition result.maximum_shares_agreed equals 1000
  definition result.shares_assigned_in_the_year equals 999
  assertion result.share_based_remuneration_applicable = true
  # 999 − 1,000 = −1, que el suelo 0 deja en 0: no hay exceso.
  assertion result.shares_exceeding_agreement = 0
```

```catala
#[test]
declaration scope Test_Lsc_Share_Based_Remuneration_Zero_Shares:
  output result scope Lsc_profit_sharing_remuneration.LscShareBasedDirectorRemuneration

scope Test_Lsc_Share_Based_Remuneration_Zero_Shares:
  # share_based_remuneration_set_in_bylaws: true — previsión estatutaria.
  # general_meeting_agreement: true — acuerdo de la junta general.
  # maximum_shares_agreed: 0 — el acuerdo agota el sistema sin acciones.
  # shares_assigned_in_the_year: 0 — cero acciones asignadas en el ejercicio (umbral $0 del ticket).
  definition result.share_based_remuneration_set_in_bylaws equals true
  definition result.general_meeting_agreement equals true
  definition result.maximum_shares_agreed equals 0
  definition result.shares_assigned_in_the_year equals 0
  assertion result.share_based_remuneration_applicable = true
  # 0 − 0 = 0: sin acciones no hay exceso.
  assertion result.shares_exceeding_agreement = 0
```

```catala
#[test]
declaration scope Test_Lsc_Share_Based_Remuneration_Zero_Maximum_With_Assignments:
  output result scope Lsc_profit_sharing_remuneration.LscShareBasedDirectorRemuneration

scope Test_Lsc_Share_Based_Remuneration_Zero_Maximum_With_Assignments:
  # share_based_remuneration_set_in_bylaws: true — previsión estatutaria.
  # general_meeting_agreement: true — acuerdo de la junta general.
  # maximum_shares_agreed: 0 — el acuerdo no fija acciones asignables.
  # shares_assigned_in_the_year: 10 — diez acciones asignadas sin cobertura del acuerdo.
  definition result.share_based_remuneration_set_in_bylaws equals true
  definition result.general_meeting_agreement equals true
  definition result.maximum_shares_agreed equals 0
  definition result.shares_assigned_in_the_year equals 10
  assertion result.share_based_remuneration_applicable = true
  # 10 − 0 = 10 acciones fuera del máximo del art. 219.2.
  assertion result.shares_exceeding_agreement = 10
```

```catala
#[test]
declaration scope Test_Lsc_Share_Based_Remuneration_Not_Provided_In_Bylaws:
  output result scope Lsc_profit_sharing_remuneration.LscShareBasedDirectorRemuneration

scope Test_Lsc_Share_Based_Remuneration_Not_Provided_In_Bylaws:
  # share_based_remuneration_set_in_bylaws: false — los estatutos no lo prevén (art. 219.1).
  # general_meeting_agreement: true — la junta acordó, pero sin previsión estatutaria.
  # maximum_shares_agreed: 1,000 — número máximo del acuerdo.
  # shares_assigned_in_the_year: 0 — ninguna acción asignada.
  definition result.share_based_remuneration_set_in_bylaws equals false
  definition result.general_meeting_agreement equals true
  definition result.maximum_shares_agreed equals 1000
  definition result.shares_assigned_in_the_year equals 0
  # «deberá preverse expresamente en los estatutos sociales»: sin estatutos no es aplicable.
  assertion result.share_based_remuneration_applicable = false
  # 0 − 1,000 = −1,000, que el suelo 0 deja en 0.
  assertion result.shares_exceeding_agreement = 0
```

```catala
#[test]
declaration scope Test_Lsc_Share_Based_Remuneration_Without_General_Meeting_Agreement:
  output result scope Lsc_profit_sharing_remuneration.LscShareBasedDirectorRemuneration

scope Test_Lsc_Share_Based_Remuneration_Without_General_Meeting_Agreement:
  # share_based_remuneration_set_in_bylaws: true — previsión estatutaria.
  # general_meeting_agreement: false — la junta no ha acordado su aplicación.
  # maximum_shares_agreed: 1,000 — número máximo que el acuerdo debería fijar.
  # shares_assigned_in_the_year: 0 — ninguna acción asignada.
  definition result.share_based_remuneration_set_in_bylaws equals true
  definition result.general_meeting_agreement equals false
  definition result.maximum_shares_agreed equals 1000
  definition result.shares_assigned_in_the_year equals 0
  # «su aplicación requerirá un acuerdo de la junta general»: sin acuerdo no es aplicable.
  assertion result.share_based_remuneration_applicable = false
  assertion result.shares_exceeding_agreement = 0
```

```catala
#[test]
declaration scope Test_Lsc_Share_Based_Remuneration_Neither_Requirement:
  output result scope Lsc_profit_sharing_remuneration.LscShareBasedDirectorRemuneration

scope Test_Lsc_Share_Based_Remuneration_Neither_Requirement:
  # share_based_remuneration_set_in_bylaws: false — sin previsión estatutaria.
  # general_meeting_agreement: false — sin acuerdo de la junta.
  # maximum_shares_agreed: 0 — ningún máximo acordado.
  # shares_assigned_in_the_year: 0 — ninguna acción asignada.
  definition result.share_based_remuneration_set_in_bylaws equals false
  definition result.general_meeting_agreement equals false
  definition result.maximum_shares_agreed equals 0
  definition result.shares_assigned_in_the_year equals 0
  # Faltan los dos requisitos del art. 219.1 a la vez.
  assertion result.share_based_remuneration_applicable = false
  assertion result.shares_exceeding_agreement = 0
```

### 4.1 El caso discriminante del ADR 030 §6.2: el sistema no aplicable no inventa un exceso

Los escenarios de §4 que hasta aquí publicaban `0` de exceso con el sistema no aplicable llevaban
**cero** acciones asignadas, así que no distinguían la lectura aritmética de la lectura que cuenta
todas las asignadas como exceso. Los cuatro casos siguientes sí discriminan: dos con el sistema no
aplicable y acciones asignadas **por debajo** del máximo (exceso `0`, que es lo que la lectura
aritmética predice y la otra lectura no), y dos con acciones asignadas **por encima** del máximo
(exceso `200`, que se publica igual con el sistema aplicable y sin él).

```catala
#[test]
declaration scope Test_Lsc_Share_Based_Remuneration_Not_Provided_In_Bylaws_Fifty_Shares:
  output result scope Lsc_profit_sharing_remuneration.LscShareBasedDirectorRemuneration

scope Test_Lsc_Share_Based_Remuneration_Not_Provided_In_Bylaws_Fifty_Shares:
  # share_based_remuneration_set_in_bylaws: false — los estatutos no prevén el sistema (art. 219.1).
  # general_meeting_agreement: true — la junta general sí acordó su aplicación.
  # maximum_shares_agreed: 1,000 — número máximo por ejercicio del acuerdo (art. 219.2).
  # shares_assigned_in_the_year: 50 — cincuenta acciones asignadas, muy por debajo del máximo.
  definition result.share_based_remuneration_set_in_bylaws equals false
  definition result.general_meeting_agreement equals true
  definition result.maximum_shares_agreed equals 1000
  definition result.shares_assigned_in_the_year equals 50
  # «deberá preverse expresamente en los estatutos sociales»: falta un requisito del art. 219.1.
  assertion result.share_based_remuneration_applicable = false
  # 50 − 1,000 = −950, que el suelo 0 deja en 0: la falta de previsión estatutaria no convierte en
  # exceso las 50 acciones asignadas (ADR 030 §6.2).
  assertion result.shares_exceeding_agreement = 0
```

```catala
#[test]
declaration scope Test_Lsc_Share_Based_Remuneration_Two_Hundred_Above_Agreed_Maximum:
  output result scope Lsc_profit_sharing_remuneration.LscShareBasedDirectorRemuneration

scope Test_Lsc_Share_Based_Remuneration_Two_Hundred_Above_Agreed_Maximum:
  # share_based_remuneration_set_in_bylaws: true — previsión estatutaria (art. 219.1).
  # general_meeting_agreement: true — acuerdo de la junta general (art. 219.1).
  # maximum_shares_agreed: 1,000 — número máximo por ejercicio (art. 219.2).
  # shares_assigned_in_the_year: 1,200 — doscientas acciones por encima del máximo.
  definition result.share_based_remuneration_set_in_bylaws equals true
  definition result.general_meeting_agreement equals true
  definition result.maximum_shares_agreed equals 1000
  definition result.shares_assigned_in_the_year equals 1200
  # Los dos requisitos concurren: el sistema es aplicable.
  assertion result.share_based_remuneration_applicable = true
  # 1,200 − 1,000 = 200 acciones fuera del número máximo del art. 219.2.
  assertion result.shares_exceeding_agreement = 200
```

```catala
#[test]
declaration scope Test_Lsc_Share_Based_Remuneration_Without_Agreement_One_Hundred_Shares:
  output result scope Lsc_profit_sharing_remuneration.LscShareBasedDirectorRemuneration

scope Test_Lsc_Share_Based_Remuneration_Without_Agreement_One_Hundred_Shares:
  # share_based_remuneration_set_in_bylaws: true — previsión estatutaria.
  # general_meeting_agreement: false — «su aplicación requerirá un acuerdo de la junta general».
  # maximum_shares_agreed: 1,000 — número máximo que consta en el acuerdo (art. 219.2).
  # shares_assigned_in_the_year: 100 — cien acciones asignadas, por debajo del máximo.
  definition result.share_based_remuneration_set_in_bylaws equals true
  definition result.general_meeting_agreement equals false
  definition result.maximum_shares_agreed equals 1000
  definition result.shares_assigned_in_the_year equals 100
  # Sin acuerdo de la junta el sistema no es aplicable (art. 219.1).
  assertion result.share_based_remuneration_applicable = false
  # 100 − 1,000 = −900, que el suelo 0 deja en 0: sin acuerdo no hay exceso que publicar
  # (ADR 030 §6.2).
  assertion result.shares_exceeding_agreement = 0
```

```catala
#[test]
declaration scope Test_Lsc_Share_Based_Remuneration_Without_Agreement_Above_Maximum:
  output result scope Lsc_profit_sharing_remuneration.LscShareBasedDirectorRemuneration

scope Test_Lsc_Share_Based_Remuneration_Without_Agreement_Above_Maximum:
  # share_based_remuneration_set_in_bylaws: true — previsión estatutaria.
  # general_meeting_agreement: false — falta el acuerdo de la junta (art. 219.1).
  # maximum_shares_agreed: 1,000 — el número máximo del art. 219.2 (ADR 030 §6.2, fila 3 de su
  # tabla: el máximo consta aunque falte el acuerdo).
  # shares_assigned_in_the_year: 1,200 — doscientas acciones por encima del máximo.
  definition result.share_based_remuneration_set_in_bylaws equals true
  definition result.general_meeting_agreement equals false
  definition result.maximum_shares_agreed equals 1000
  definition result.shares_assigned_in_the_year equals 1200
  # Sin acuerdo no es aplicable, pero el exceso se mide igualmente contra el máximo acordado.
  assertion result.share_based_remuneration_applicable = false
  # 1,200 − 1,000 = 200: el exceso es aritmético en los dos regímenes (ADR 030 §6.2).
  assertion result.shares_exceeding_agreement = 200
```

## 5. Cobertura de los umbrales y de las clases de borde del ticket

| Umbral del backlog | Fronteras probadas | Casos |
| :--- | :--- | :--- |
| `10 %` (art. 218.2) | `9.99 %`, `10 %` y `10.01 %` de máximo estatutario en la limitada, más `20 %` | §2.2 |
| `4 %` (art. 218.3) | `3 %`, `4 %`, `5 %` y `6 %` de tipo estatutario, en la anónima | §3.2 |
| `$0` | `$0.00` y `$0.01` de beneficio repartible, y `$0.00`/`$0.01`/`$0.50` de disponible | §3.4 y §3.5 |

El art. 219.2 no fija un umbral en dinero —su máximo es un número de acciones, `content integer`—,
así que el ticket no lo declara en `boundary_thresholds`; se prueba igualmente en su frontera entera
con `999`, `1,000` y `1,001` acciones asignadas contra un máximo de `1,000` (§4), más el máximo `0`
(§4) y el exceso de `200` del caso discriminante de ADR 030 §6.2 (§4.1).

`shares_exceeding_agreement` se prueba en los dos regímenes de aplicabilidad (§4.1): si la lectura
del módulo contara como exceso todas las acciones asignadas cuando el sistema no es aplicable, los
esperados `0` de los casos con `50` y `100` acciones asignadas fallarían, que es exactamente el
hallazgo que fijó ADR 030 §6.2.

La única clase de entrada declarada por el ticket es `negative_money`, y se acredita con dos
importes negativos literales (`-$1,000.00` de beneficio en la limitada y en la anónima, §3.6), con
el suelo `$0` comprobado en los dos. Este módulo no recorre listas ni calcula plazos con fechas, así
que `empty_and_singleton_list` y `boundary_dates` no tienen entrada donde aplicarse y el ticket no
las declara.

Las fronteras de la escala del impuesto (ADR 003 §1.2) y la columna «cuota íntegra» del BOE no
aplican a este ticket: los arts. 218 y 219 LSC no contienen escala ni tabla de cuota íntegra, sino
un porcentaje único del diez por ciento y un tipo de referencia del cuatro por ciento, que se prueban
en §2.2 y §3.2.
