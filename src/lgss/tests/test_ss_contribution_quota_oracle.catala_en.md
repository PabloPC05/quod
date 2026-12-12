> Using Ss_contribution_quota

# Tests (Oracle) — W4-SS-02 Tipos de cotización y cuota del Régimen General: aportación empresarial y obrera por contingencia

Oracle ciego del ticket `W4-SS-02` (arts. 145 y 146 LGSS, con las tres salvedades que el propio
ticket fija: art. 147.2.e) *in fine*, art. 19.4 párrafo segundo y art. 146.4). Los valores esperados
de este fichero están deducidos **a mano del texto legal**, con la aritmética escrita junto a cada
caso, y no proceden de ninguna ejecución del módulo ni de su código (`AGENTS.md` §2 y §5.2).

Texto fijado: `sources/lgss_8_2015/2026/BOE-A-2015-11724.md` (BOE-A-2015-11724, commit
`0ad8e3af910bb20bcf78c74380661288b1ebd12b`), líneas 2511-2515 (art. 145), 2517-2529 (art. 146), 2559
(art. 147.2.e) *in fine*) y 383 (art. 19.4, párrafo segundo). La interfaz que se prueba es la
`catala-metadata` congelada en `docs/wave4_backlog/cotizaciones.json`, con huella
`928df821c231112ef35219787848b10432f2c127f45ee36ca35b588497447be4`.

## 1. Qué fija el texto y qué aporta el llamador

El art. 145.1 no publica ningún tipo: «El tipo de cotización tendrá carácter único para todo el
ámbito de protección de este Régimen General. Su establecimiento y su distribución, para determinar
las aportaciones respectivas del empresario y trabajador obligados a cotizar, se efectuarán en la
correspondiente Ley de Presupuestos Generales del Estado». El art. 146.1 hace lo mismo con la tarifa
de primas de AT y EP («los tipos de cotización establecidos para cada actividad económica, ocupación,
o situación en la tarifa de primas establecida legalmente»). Ni los tipos de 2026 ni la tarifa de
primas están en `sources/`, así que son dato del llamador (`ADR 003` §4.2): la lista
`contingency_rates` y el `tariff_rate`. Por eso **ningún caso de este fichero inventa una cifra
legal**: los tipos de cada escenario son parámetros del llamador y lo que se prueba es la aritmética
que el precepto describe, no su cuantía.

Lo que el texto sí fija, y es lo que se prueba aquí:

1. **La cuota es base por tipo, separando empresario y trabajador** (art. 145.1: el tipo es único y
   su *distribución* «para determinar las aportaciones respectivas del empresario y trabajador» es lo
   que se publica en la Ley de Presupuestos). De ahí las tres salidas del *scope*: aportación
   empresarial, aportación obrera y su suma.
2. **Cada contingencia se aplica sobre su base, y solo las de accidentes de trabajo y enfermedades
   profesionales llevan las horas extraordinarias** (art. 147.2.e) *in fine*: las horas
   extraordinarias quedan fuera de la base «salvo para la cotización por accidentes de trabajo y
   enfermedades profesionales»). El art. 19.4, párrafo segundo, extiende esa misma base a la
   contingencia de desempleo. El contrato recoge la salvedad por contingencia con
   `applies_to_overtime_remuneration` (`ADR 016` §5), de modo que la base de una contingencia es
   `contribution_base` más `overtime_remuneration` solo cuando el tipo lo declara.
3. **El ajuste del art. 146.3 tiene dos topes**: la reducción y el aumento «no podrán exceder del 10
   por ciento de los tipos de cotización, si bien el aumento podrá llegar hasta un 20 por ciento en
   caso de reiterado incumplimiento de las aludidas obligaciones».

## 2. Convenciones con las que se calculan los valores esperados

- **Un solo redondeo por importe legal** (`ADR 003` §3.c.1 y §3.d). La cuota de una contingencia es
  un único producto `money × decimal`; los casos están elegidos para que **todos** los productos de
  cada escenario den céntimos exactos, de modo que el valor esperado no depende de si el módulo suma
  en `decimal` y redondea una vez o redondea cada producto: las dos lecturas dan el mismo céntimo. El
  único caso con fracción de céntimo (§3.3 y §3.6) lleva **una sola** contingencia, y ahí las dos
  lecturas también coinciden.
- **Tipos como fracción** (`ADR 003` §3.e.2): `23.6%` es `0.236`; los tipos nunca se convierten a
  `money`.
- **La aportación total es la suma de las dos aportaciones ya redondeadas** del art. 145.1: en todos
  los casos de este fichero la suma de céntimos exactos es exacta.
- **El ajuste del art. 146.3 se compone en `decimal`** (`ADR 003` §3.a): el 10 y el 20 por ciento
  acotan un tipo, no un importe, y el resultado se publica como fracción.

## 3. `SsGeneralRegimeContributionQuota` — art. 145.1 con las salvedades del 147.2.e) y del 19.4

Cinco contingencias con tipos que producen céntimos exactos sobre una base redonda de `$2,000.00`:
23,6 % y 4,7 % (comunes), 1,5 % (AT y EP), 5,5 % y 1,55 % (desempleo), 0,2 % (FOGASA) y 0,6 % y 0,1 %
(formación profesional). Nótese que el 1,5 %, el 5,5 % y el 1,55 % se aplican sobre `$2,500.00`
porque son las tres contingencias marcadas con `applies_to_overtime_remuneration`; el resto, sobre
`$2,000.00`.

### 3.1 Las cinco contingencias, con horas extraordinarias en la base de AT y EP y de desempleo

Base `$2,000.00`, horas extraordinarias `$500.00`, base de las contingencias marcadas `$2,500.00`
(art. 147.2.e) *in fine* y art. 19.4, párrafo segundo). Aportación empresarial:
2.000,00 × 23,6 % = 472,00; 2.500,00 × 1,5 % = 37,50; 2.500,00 × 5,5 % = 137,50; 2.000,00 × 0,2 % =
4,00; 2.000,00 × 0,6 % = 12,00; suma 472,00 + 37,50 + 137,50 + 4,00 + 12,00 = **663,00**. Aportación
obrera: 2.000,00 × 4,7 % = 94,00; 2.500,00 × 0 % = 0,00; 2.500,00 × 1,55 % = 38,75; 2.000,00 × 0 % =
0,00; 2.000,00 × 0,1 % = 2,00; suma 94,00 + 0,00 + 38,75 + 0,00 + 2,00 = **134,75**. Total
663,00 + 134,75 = **797,75**.

```catala
#[test]
declaration scope Test_Ss_Quota_Five_Contingencies_With_Overtime:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota

scope Test_Ss_Quota_Five_Contingencies_With_Overtime:
  # contribution_base: $2,000.00, base del art. 148 acotada entre topes por W4-SS-01.
  definition result.contribution_base equals $2,000.00
  # overtime_remuneration: $500.00, horas extraordinarias del art. 147.2.e) in fine.
  definition result.overtime_remuneration equals $500.00
  definition result.contingency_rates equals [
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 23.6% -- employee_rate: 4.7% -- applies_to_overtime_remuneration: false };
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.ProfessionalContingencies -- employer_rate: 1.5% -- employee_rate: 0% -- applies_to_overtime_remuneration: true };
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.Unemployment -- employer_rate: 5.5% -- employee_rate: 1.55% -- applies_to_overtime_remuneration: true };
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.WageGuaranteeFund -- employer_rate: 0.2% -- employee_rate: 0% -- applies_to_overtime_remuneration: false };
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.VocationalTraining -- employer_rate: 0.6% -- employee_rate: 0.1% -- applies_to_overtime_remuneration: false }
  ]
  assertion result.employer_contribution = $663.00
  assertion result.employee_contribution = $134.75
  assertion result.total_contribution = $797.75
```

### 3.2 La frontera inferior `$0`: base cero

El art. 145.1 aplica un tipo a la base; con base `$0.00` el producto es `$0.00` en las cinco
contingencias y las tres salidas quedan a `$0.00`. Es el punto `$0` del umbral del backlog.

```catala
#[test]
declaration scope Test_Ss_Quota_Zero_Base:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota

scope Test_Ss_Quota_Zero_Base:
  # contribution_base: $0.00, base nula.
  definition result.contribution_base equals $0.00
  # overtime_remuneration: $0.00, sin horas extraordinarias.
  definition result.overtime_remuneration equals $0.00
  definition result.contingency_rates equals [
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 23.6% -- employee_rate: 4.7% -- applies_to_overtime_remuneration: false };
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.ProfessionalContingencies -- employer_rate: 1.5% -- employee_rate: 0% -- applies_to_overtime_remuneration: true };
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.Unemployment -- employer_rate: 5.5% -- employee_rate: 1.55% -- applies_to_overtime_remuneration: true }
  ]
  assertion result.employer_contribution = $0.00
  assertion result.employee_contribution = $0.00
  assertion result.total_contribution = $0.00
```

### 3.3 La frontera inferior `$0.01`: un céntimo de base redondea a `$0.00`

Punto `u + 0.01` del umbral `$0`. Con base `$0.01`: 0,01 × 23,6 % = 0,00236 → `$0.00` y
0,01 × 4,7 % = 0,00047 → `$0.00`. Una sola contingencia, de modo que el redondeo por producto y el
redondeo único del total dan lo mismo: 0,00283 → `$0.00`.

```catala
#[test]
declaration scope Test_Ss_Quota_One_Cent_Base_Rounds_To_Zero:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota

scope Test_Ss_Quota_One_Cent_Base_Rounds_To_Zero:
  # contribution_base: $0.01, frontera superior del umbral $0.
  definition result.contribution_base equals $0.01
  # overtime_remuneration: $0.00.
  definition result.overtime_remuneration equals $0.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 23.6% -- employee_rate: 4.7% -- applies_to_overtime_remuneration: false }]
  assertion result.employer_contribution = $0.00
  assertion result.employee_contribution = $0.00
  assertion result.total_contribution = $0.00
```

### 3.4 Lista vacía de tipos: no hay contingencia que cotizar

`empty_and_singleton_list`, extremo vacío. Sin tipos en la lista, la suma del art. 145.1 no tiene
sumandos y las tres salidas son `$0.00`; el módulo no puede inventar un tipo que la Ley de
Presupuestos no le ha dado.

```catala
#[test]
declaration scope Test_Ss_Quota_Empty_Rate_List:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota

scope Test_Ss_Quota_Empty_Rate_List:
  # contribution_base: $2,000.00, base con contenido que no llega a cotizar.
  definition result.contribution_base equals $2,000.00
  # overtime_remuneration: $0.00.
  definition result.overtime_remuneration equals $0.00
  definition result.contingency_rates equals []
  assertion result.employer_contribution = $0.00
  assertion result.employee_contribution = $0.00
  assertion result.total_contribution = $0.00
```

### 3.5 Lista de un solo elemento, con fracción de céntimo

`empty_and_singleton_list`, extremo de un elemento, y el caso de redondeo del fichero. Base
`$1,234.56` y el par común 23,6 % / 4,7 %: 1.234,56 × 23,6 % = 291,35616 → `$291.36`;
1.234,56 × 4,7 % = 58,02432 → `$58.02`; total 291,36 + 58,02 = `$349.38` (la suma exacta
349,38048 redondeada también da 349,38).

```catala
#[test]
declaration scope Test_Ss_Quota_Singleton_Rate_List_Rounding:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota

scope Test_Ss_Quota_Singleton_Rate_List_Rounding:
  # contribution_base: $1,234.56, base con céntimos.
  definition result.contribution_base equals $1,234.56
  # overtime_remuneration: $0.00.
  definition result.overtime_remuneration equals $0.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 23.6% -- employee_rate: 4.7% -- applies_to_overtime_remuneration: false }]
  assertion result.employer_contribution = $291.36
  assertion result.employee_contribution = $58.02
  assertion result.total_contribution = $349.38
```

### 3.6 Importe negativo: las horas extraordinarias no entran cuando la contingencia no las declara

`negative_money`. Es el mismo par de entradas que el caso siguiente salvo el signo de las horas
extraordinarias, y sirve para lo que el art. 147.2.e) *in fine* dice: la contingencia común **no**
lleva horas extraordinarias, así que su cuantía —y su signo— no puede mover la cuota. Se espera
2.000,00 × 23,6 % = `$472.00` y 2.000,00 × 4,7 % = `$94.00`, total `$566.00`, con
`overtime_remuneration` a `-$500.00`.

```catala
#[test]
declaration scope Test_Ss_Quota_Negative_Overtime_Excluded_From_Common_Contingencies:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota

scope Test_Ss_Quota_Negative_Overtime_Excluded_From_Common_Contingencies:
  # contribution_base: $2,000.00.
  definition result.contribution_base equals $2,000.00
  # overtime_remuneration: -$500.00, importe negativo literal que la contingencia común no consume.
  definition result.overtime_remuneration equals -$500.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 23.6% -- employee_rate: 4.7% -- applies_to_overtime_remuneration: false }]
  assertion result.employer_contribution = $472.00
  assertion result.employee_contribution = $94.00
  assertion result.total_contribution = $566.00
```

### 3.7 El mismo caso con la contingencia marcada: las horas extraordinarias sí entran

Mismo par de entradas que §3.6 —la misma contingencia, la misma base, las mismas horas
extraordinarias—, con el único cambio de `applies_to_overtime_remuneration: true`, que es cómo el
llamador marca la contingencia de AT y EP del art. 147.2.e) *in fine* y la de desempleo del art.
19.4, párrafo segundo. La base pasa a 2.000,00 + 500,00 = 2.500,00 y la cuota a
2.500,00 × 23,6 % = `$590.00` empresarial y 2.500,00 × 4,7 % = `$117.50` obrera, total `$707.50`. Los
dos casos juntos son la prueba de que el campo del tipo cambia la base en el sentido del precepto y
en ningún otro.

```catala
#[test]
declaration scope Test_Ss_Quota_Overtime_Included_When_Contingency_Declares_It:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota

scope Test_Ss_Quota_Overtime_Included_When_Contingency_Declares_It:
  # contribution_base: $2,000.00.
  definition result.contribution_base equals $2,000.00
  # overtime_remuneration: $500.00, horas extraordinarias del art. 147.2.e) in fine.
  definition result.overtime_remuneration equals $500.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 23.6% -- employee_rate: 4.7% -- applies_to_overtime_remuneration: true }]
  assertion result.employer_contribution = $590.00
  assertion result.employee_contribution = $117.50
  assertion result.total_contribution = $707.50
```

### 3.8 Frontera inferior del tipo por contingencia: 0 %

El tipo por contingencia es parámetro del llamador (art. 145.1), y su frontera inferior es el 0 %:
2.000,00 × 0 % = `$0.00` en las dos aportaciones, total `$0.00`. Es también la prueba de que un tipo
nulo no se sustituye por otro.

```catala
#[test]
declaration scope Test_Ss_Quota_Zero_Contingency_Rate:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota

scope Test_Ss_Quota_Zero_Contingency_Rate:
  # contribution_base: $2,000.00.
  definition result.contribution_base equals $2,000.00
  # overtime_remuneration: $0.00.
  definition result.overtime_remuneration equals $0.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 0% -- employee_rate: 0% -- applies_to_overtime_remuneration: false }]
  assertion result.employer_contribution = $0.00
  assertion result.employee_contribution = $0.00
  assertion result.total_contribution = $0.00
```

### 3.9 Frontera superior del tipo por contingencia: 100 %

El tipo es una fracción en `[0, 1]` (`ADR 003` §3.e.2), así que su frontera superior es el 100 %: la
cuota es la base entera, 1.000,00 × 100 % = `$1,000.00`, con la aportación obrera al 0 % a `$0.00`.
El total no puede exceder la base.

```catala
#[test]
declaration scope Test_Ss_Quota_Hundred_Percent_Contingency_Rate:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota

scope Test_Ss_Quota_Hundred_Percent_Contingency_Rate:
  # contribution_base: $1,000.00.
  definition result.contribution_base equals $1,000.00
  # overtime_remuneration: $0.00.
  definition result.overtime_remuneration equals $0.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 100% -- employee_rate: 0% -- applies_to_overtime_remuneration: false }]
  assertion result.employer_contribution = $1,000.00
  assertion result.employee_contribution = $0.00
  assertion result.total_contribution = $1,000.00
```

## 4. `SsProfessionalContingenciesRateAdjustment` — art. 146.3

El precepto tiene tres supuestos y dos topes:

- reducción «en el supuesto de empresas que se distingan por el empleo de medios eficaces de
  prevención»;
- aumento «en el caso de empresas que incumplan sus obligaciones en materia de seguridad y salud en
  el trabajo»;
- y el tope doble: «La reducción y el aumento previstos en este apartado no podrán exceder del 10 por
  ciento de los tipos de cotización, si bien el aumento podrá llegar hasta un 20 por ciento en caso de
  reiterado incumplimiento de las aludidas obligaciones».

El texto no cuantifica la reducción ni el aumento dentro del tope: fija el **máximo**. El único
importe que el precepto permite deducir es el del tope, así que los casos de este apartado fijan el
ajuste en el tope del 10 % (o del 20 % con reiteración) y así se declara en el cierre JSON. Con un
tipo de tarifa `t`, el ajuste en el tope es `t × 0,90` con medios eficaces de prevención, `t × 1,10`
con incumplimiento y `t × 1,20` con incumplimiento reiterado. Las tres cuentas son exactas en
`decimal`: 0,05 × 0,90 = 0,045; 0,05 × 1,10 = 0,055; 0,05 × 1,20 = 0,06.

### 4.1 Sin ninguno de los supuestos: el tipo de la tarifa no se toca

```catala
#[test]
declaration scope Test_Ss_Adjustment_No_Adjustment:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment

scope Test_Ss_Adjustment_No_Adjustment:
  # tariff_rate: 5%, tipo de la tarifa de primas del art. 146.1 (dato del llamador).
  definition result.tariff_rate equals 5%
  definition result.uses_effective_prevention_means equals false
  definition result.breaches_occupational_safety_obligations equals false
  definition result.repeated_breach equals false
  assertion result.adjusted_rate = 0.05
```

### 4.2 Reducción en el tope del 10 %: 5 % → 4,5 %

0,05 × 0,90 = 0,045. La reducción aplicada es 0,005, exactamente el 10 % de 0,05, que es el máximo
que el art. 146.3 permite.

```catala
#[test]
declaration scope Test_Ss_Adjustment_Reduction_At_Ten_Percent_Cap:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment

scope Test_Ss_Adjustment_Reduction_At_Ten_Percent_Cap:
  # tariff_rate: 5%.
  definition result.tariff_rate equals 5%
  definition result.uses_effective_prevention_means equals true
  definition result.breaches_occupational_safety_obligations equals false
  definition result.repeated_breach equals false
  assertion result.adjusted_rate = 0.045
```

### 4.3 Aumento en el tope del 10 %: 5 % → 5,5 %

0,05 × 1,10 = 0,055; el aumento es 0,005, el 10 % del tipo.

```catala
#[test]
declaration scope Test_Ss_Adjustment_Increase_At_Ten_Percent_Cap:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment

scope Test_Ss_Adjustment_Increase_At_Ten_Percent_Cap:
  # tariff_rate: 5%.
  definition result.tariff_rate equals 5%
  definition result.uses_effective_prevention_means equals false
  definition result.breaches_occupational_safety_obligations equals true
  definition result.repeated_breach equals false
  assertion result.adjusted_rate = 0.055
```

### 4.4 Aumento en el tope del 20 % por incumplimiento reiterado: 5 % → 6 %

0,05 × 1,20 = 0,06; el aumento es 0,01, el 20 % del tipo. Es la única rama que pasa del 10 %.

```catala
#[test]
declaration scope Test_Ss_Adjustment_Repeated_Breach_At_Twenty_Percent_Cap:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment

scope Test_Ss_Adjustment_Repeated_Breach_At_Twenty_Percent_Cap:
  # tariff_rate: 5%.
  definition result.tariff_rate equals 5%
  definition result.uses_effective_prevention_means equals false
  definition result.breaches_occupational_safety_obligations equals true
  definition result.repeated_breach equals true
  assertion result.adjusted_rate = 0.06
```

### 4.5 Los dos supuestos a la vez: prevalece el aumento

El texto no prevé que la reducción y el aumento concurran; la spec congelada los encadena en el orden
del precepto —primero la reducción, después el aumento como excepción—, de modo que el incumplimiento
prevalece y el tipo no baja. 0,05 × 1,10 = 0,055. Queda como duda en el cierre, porque el precepto no
ordena esa concurrencia.

```catala
#[test]
declaration scope Test_Ss_Adjustment_Increase_Prevails_Over_Reduction:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment

scope Test_Ss_Adjustment_Increase_Prevails_Over_Reduction:
  # tariff_rate: 5%.
  definition result.tariff_rate equals 5%
  definition result.uses_effective_prevention_means equals true
  definition result.breaches_occupational_safety_obligations equals true
  definition result.repeated_breach equals false
  assertion result.adjusted_rate = 0.055
```

### 4.6 Los dos supuestos y la reiteración: prevalece el aumento del 20 %

0,05 × 1,20 = 0,06, y el tope del 10 % de la reducción no rebaja nada porque el aumento manda.

```catala
#[test]
declaration scope Test_Ss_Adjustment_Repeated_Increase_Prevails_Over_Reduction:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment

scope Test_Ss_Adjustment_Repeated_Increase_Prevails_Over_Reduction:
  # tariff_rate: 5%.
  definition result.tariff_rate equals 5%
  definition result.uses_effective_prevention_means equals true
  definition result.breaches_occupational_safety_obligations equals true
  definition result.repeated_breach equals true
  assertion result.adjusted_rate = 0.06
```

### 4.7 El tope del 10 % es proporcional, no un importe: tarifa del 1,5 %

Un tipo de AT y EP realista de la tarifa de primas. Reducción: 0,015 × 0,90 = 0,0135; el 10 % de
0,015 es 0,0015. Si el módulo restara un 10 % en puntos (0,015 − 0,01 = 0,005) o acotara a 0,01, el
caso lo delata.

```catala
#[test]
declaration scope Test_Ss_Adjustment_Reduction_Proportional_On_Fifteen_Per_Mille:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment

scope Test_Ss_Adjustment_Reduction_Proportional_On_Fifteen_Per_Mille:
  # tariff_rate: 1.5%, tipo de la tarifa de primas del art. 146.1.
  definition result.tariff_rate equals 1.5%
  definition result.uses_effective_prevention_means equals true
  definition result.breaches_occupational_safety_obligations equals false
  definition result.repeated_breach equals false
  assertion result.adjusted_rate = 0.0135
```

### 4.8 La misma proporción con una tarifa del 1 %: reducción y aumento reiterado

Reducción: 0,01 × 0,90 = 0,009. Aumento reiterado: 0,01 × 1,20 = 0,012. Los dos topes se comprueban
sobre la misma tarifa pequeña, donde el 10 % son 0,001 y el 20 %, 0,002.

```catala
#[test]
declaration scope Test_Ss_Adjustment_Reduction_Proportional_On_One_Percent:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment

scope Test_Ss_Adjustment_Reduction_Proportional_On_One_Percent:
  # tariff_rate: 1%.
  definition result.tariff_rate equals 1%
  definition result.uses_effective_prevention_means equals true
  definition result.breaches_occupational_safety_obligations equals false
  definition result.repeated_breach equals false
  assertion result.adjusted_rate = 0.009

#[test]
declaration scope Test_Ss_Adjustment_Repeated_Increase_Proportional_On_One_Percent:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment

scope Test_Ss_Adjustment_Repeated_Increase_Proportional_On_One_Percent:
  # tariff_rate: 1%.
  definition result.tariff_rate equals 1%
  definition result.uses_effective_prevention_means equals false
  definition result.breaches_occupational_safety_obligations equals true
  definition result.repeated_breach equals true
  assertion result.adjusted_rate = 0.012
```

### 4.9 Frontera `$0` del tipo de la tarifa: tarifa nula

Con tarifa `0` el tope del 10 % son 0 y el del 20 % también: 0 × 0,90 = 0, 0 × 1,20 = 0. Un módulo que
sumara puntos en lugar de multiplicar daría un tipo negativo en la reducción y uno positivo en el
aumento, y este caso lo delata.

```catala
#[test]
declaration scope Test_Ss_Adjustment_Zero_Tariff_Reduction:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment

scope Test_Ss_Adjustment_Zero_Tariff_Reduction:
  # tariff_rate: 0%, frontera inferior del tipo del art. 146.1.
  definition result.tariff_rate equals 0%
  definition result.uses_effective_prevention_means equals true
  definition result.breaches_occupational_safety_obligations equals false
  definition result.repeated_breach equals false
  assertion result.adjusted_rate = 0.0

#[test]
declaration scope Test_Ss_Adjustment_Zero_Tariff_Repeated_Increase:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment

scope Test_Ss_Adjustment_Zero_Tariff_Repeated_Increase:
  # tariff_rate: 0%.
  definition result.tariff_rate equals 0%
  definition result.uses_effective_prevention_means equals false
  definition result.breaches_occupational_safety_obligations equals true
  definition result.repeated_breach equals true
  assertion result.adjusted_rate = 0.0
```

## 5. Lo que este fichero no prueba, y por qué

- **Art. 146.4** (tipo más alto para los trabajadores con coeficiente reductor de la edad de
  jubilación, con la excepción del Real Decreto 1539/2003 y de los embarcados en barcos de pesca de
  hasta 10 toneladas de registro bruto): la lista de coeficientes reductores y el Real Decreto no
  están en `sources/`, así que el tipo llega ya elegido en `contingency_rates` y el módulo no tiene
  regla que probar. La decisión es del Planner y consta en el fragmento del ticket.
- **Art. 146.2** (tipos adicionales por riesgo de enfermedades profesionales): entran agregados en el
  `tariff_rate` del llamador; el módulo no los separa y no hay nada que aislar en un caso.
- **Art. 145.2** (reducción del tipo para las situaciones no comprendidas en la acción protectora de
  los asimilados): la aplica el llamador al construir `contingency_rates`, y el art. 155.2 al que
  remite queda fuera de la oleada.
- **Base de cotización negativa**: es un dato fuera de dominio del art. 148 y `ADR 003` §4.4 dice que
  el *scope* no lo corrige ni inventa un resultado. Este fichero no fija qué debe devolver; queda
  como duda en el cierre del ticket.
