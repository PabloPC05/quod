> Using Ss_contribution_quota

# Tests (Oracle) — W4-SS-02 Tipos de cotización y cuota del Régimen General: aportación empresarial y obrera por contingencia

Oracle ciego del ticket `W4-SS-02` (arts. 145 y 146 LGSS, con las tres salvedades que el propio
ticket fija: art. 147.2.e) *in fine*, art. 19.4 párrafos segundo y tercero, y art. 146.4). Los
valores esperados de este fichero están deducidos **a mano del texto legal**, con la aritmética
escrita junto a cada caso, y no proceden de ninguna ejecución del módulo ni de su código
(`AGENTS.md` §2 y §5.2). Si un caso falla, el hallazgo es que el módulo o la spec están mal: se
escala con el cierre JSON, no se ajusta el caso.

Texto fijado (el único admisible): `sources/lgss_8_2015/2026/BOE-A-2015-11724.md`
(BOE-A-2015-11724, commit `0ad8e3af910bb20bcf78c74380661288b1ebd12b`), líneas 2511-2515 (art. 145),
2517-2529 (art. 146), 2559 (art. 147.2.e) *in fine*) y 383 (art. 19.4, párrafo tercero). La interfaz
que se prueba es la `catala-metadata` congelada en `docs/wave4_backlog/cotizaciones.json`, con
huella `9d00fc766d7c5a59f53e15a226aa563235aa9ca14556201e550886742f1f4db0`.

Las tres correcciones que el `ADR 028` fija para este ticket están en los casos de §3.2, §3.10 a
§3.12 y §4:

1. **La base del Fondo de Garantía Salarial y de formación profesional es la de AT y EP** por el
   párrafo **tercero** del art. 19.4 (`:383`), con las horas extraordinarias dentro (art. 147.2.e),
   `:2559`), y no por el párrafo segundo, que solo alcanza al desempleo (`ADR 028` §1.1).
2. **Una cotización no se acota en `$0`**: ni el art. 145 ni el art. 146 contienen cláusula de no
   negatividad, así que la cuota de una contingencia es el producto del tipo por su base y su signo
   es el del producto (`ADR 028` §0.2 y §1.2, con el contraste del art. 85.1 RIRPF).
3. **`adjusted_rate` es el máximo que el art. 146.3 permite**, no el ajuste que la empresa aplica:
   con los tres booleanos en `false` devuelve `tariff_rate` exacto y con reducción, `tariff_rate × 0,9`
   (`ADR 028` §1.3).

## 1. Texto fijado, copiado literalmente de `sources/`

### Artículo 145. Tipo de cotización — `sources/lgss_8_2015/2026/BOE-A-2015-11724.md:2511-2515`

1\. El tipo de cotización tendrá carácter único para todo el ámbito de protección de este Régimen
General. Su establecimiento y su distribución, para determinar las aportaciones respectivas del
empresario y trabajador obligados a cotizar, se efectuarán en la correspondiente Ley de Presupuestos
Generales del Estado.

2\. El tipo de cotización se reducirá en el porcentaje o porcentajes correspondientes a aquellas
situaciones y contingencias que no queden comprendidas en la acción protectora que se determine de
acuerdo con lo previsto en el artículo 155.2, para quienes sean asimilados a trabajadores por cuenta
ajena, así como para otros supuestos establecidos legal o reglamentariamente.

### Artículo 146. Cotización por accidentes de trabajo y enfermedades profesionales — `sources/lgss_8_2015/2026/BOE-A-2015-11724.md:2517-2529`

1\. No obstante lo dispuesto en el artículo anterior, la cotización por las contingencias de
accidentes de trabajo y enfermedades profesionales se realizará mediante la aplicación de los tipos
de cotización establecidos para cada actividad económica, ocupación, o situación en la tarifa de
primas establecida legalmente. Para el cálculo de dichos tipos de cotización se computará el coste
de las prestaciones y las exigencias de los servicios preventivos y rehabilitadores.

2\. De igual forma se podrán establecer, para las empresas que ofrezcan riesgos de enfermedades
profesionales, tipos adicionales a la cotización de accidentes de trabajo, en relación a la
peligrosidad de la industria o clase de trabajo y a la eficacia de los medios de prevención
empleados.

3\. La cuantía de los tipos de cotización a que se refieren los apartados anteriores podrá reducirse
en el supuesto de empresas que se distingan por el empleo de medios eficaces de prevención.
Asimismo, dicha cuantía podrá aumentarse en el caso de empresas que incumplan sus obligaciones en
materia de seguridad y salud en el trabajo. La reducción y el aumento previstos en este apartado no
podrán exceder del 10 por ciento de los tipos de cotización, si bien el aumento podrá llegar hasta
un 20 por ciento en caso de reiterado incumplimiento de las aludidas obligaciones.

4\. Los empresarios que ocupen a trabajadores, a quienes en razón de su actividad les resulte de
aplicación un coeficiente reductor de la edad de jubilación, deberán cotizar por el tipo de
cotización por accidentes de trabajo y enfermedades profesionales más alto de los establecidos,
siempre y cuando el establecimiento de ese coeficiente reductor no lleve aparejada una cotización
adicional por tal concepto.

Lo previsto en este apartado no será de aplicación a los empresarios que ocupen a trabajadores
incluidos en el ámbito de aplicación del Real Decreto 1539/2003, de 5 de diciembre, por el que se
establecen coeficientes reductores de la edad de jubilación a favor de los trabajadores que
acreditan un grado importante de discapacidad. Tampoco resultará de aplicación a los trabajadores
embarcados en barcos de pesca hasta 10 Toneladas de Registro Bruto incluidos en el Régimen Especial
de Trabajadores del Mar.

<small>Se añade el apartado 4 por la disposición final 2.3 del Real Decreto-ley 28/2018, de 28 de
diciembre. [Ref. BOE-A-2018-17992#df-2](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-17992)</small>

### Artículo 147.2.e) *in fine* — `sources/lgss_8_2015/2026/BOE-A-2015-11724.md:2559`

e) Las horas extraordinarias, salvo para la cotización por accidentes de trabajo y enfermedades
profesionales de la Seguridad Social.

### Artículo 19.4, párrafos segundo y tercero — `sources/lgss_8_2015/2026/BOE-A-2015-11724.md:381` y `:383`

La base de cotización para la contingencia de desempleo, en todos los regímenes de la Seguridad
Social que tengan cubierta la misma, será la correspondiente a las contingencias de accidentes de
trabajo y enfermedades profesionales.

De igual modo, la base de cotización para determinar las aportaciones al Fondo de Garantía Salarial
y para formación profesional, en todos los regímenes de la Seguridad Social en los que exista la
obligación de efectuarlas, será la correspondiente a las contingencias de accidentes de trabajo y
enfermedades profesionales.

## 2. Qué fija el texto y qué aporta el llamador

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
   su distribución «para determinar las aportaciones respectivas del empresario y trabajador» es lo
   que se publica en la Ley de Presupuestos). De ahí las tres salidas del *scope*: aportación
   empresarial, aportación obrera y su suma.
2. **Hay dos bases, no una con una excepción** (`ADR 016` §5). La del art. 147.2.e) excluye las
   horas extraordinarias «salvo para la cotización por accidentes de trabajo y enfermedades
   profesionales», y el art. 19.4 extiende la base de AT y EP al desempleo (párrafo segundo) y a las
   aportaciones al Fondo de Garantía Salarial y a formación profesional (párrafo tercero). El
   contrato lo recoge por contingencia con `applies_to_overtime_remuneration`, de modo que la base de
   una contingencia es `contribution_base` más `overtime_remuneration` solo cuando el tipo lo declara.
3. **El ajuste del art. 146.3 tiene dos topes**: la reducción y el aumento «no podrán exceder del 10
   por ciento de los tipos de cotización, si bien el aumento podrá llegar hasta un 20 por ciento en
   caso de reiterado incumplimiento de las aludidas obligaciones».

## 3. Convenciones con las que se calculan los valores esperados

- **Un solo redondeo por importe legal** (`ADR 003` §3.c.1 y §3.d). La cuota de una contingencia es
  un único producto `money × decimal`; los casos están elegidos para que **todos** los productos de
  cada escenario den céntimos exactos, de modo que el valor esperado no depende de si el módulo suma
  en `decimal` y redondea una vez, como manda `ADR 003` §3.d, o redondea cada producto: las dos
  lecturas dan el mismo céntimo. Los casos con fracción de céntimo (§3.4, §3.6 y §3.9) llevan **una
  sola** contingencia, y ahí las dos lecturas también coinciden.
- **Tipos como fracción** (`ADR 003` §3.e.2): `23.6%` es `0.236`; los tipos nunca se convierten a
  `money` ni se redondean a dos decimales del porcentaje, porque el art. 145.1 no los expresa con un
  número fijo de decimales.
- **La aportación total es la suma de las dos aportaciones ya redondeadas** del art. 145.1: en todos
  los casos de este fichero la suma de céntimos exactos es exacta.
- **El ajuste del art. 146.3 se compone en `decimal`** (`ADR 003` §3.a y la nota de redondeo del
  ticket): el 10 y el 20 por ciento acotan un tipo, no un importe, y el resultado se publica como
  fracción. Los tres casos del tope están elegidos para que `t × 0,9`, `t + 0,1·t` y `t × 1,1` den el
  mismo resultado, de modo que el caso no depende de cómo se componga la fórmula.
- **Ningún sumando se acota en `$0`** (`ADR 028` §0.2 y §1.2): las dos aportaciones son la suma
  exacta de los productos por contingencia, con el signo que resulte.

## 4. `SsGeneralRegimeContributionQuota` — art. 145.1 con las bases del 147.2.e) y del 19.4

Cinco contingencias con tipos que producen céntimos exactos sobre una base redonda de `$2,000.00`:
23,6 % y 4,7 % (comunes), 1,5 % (AT y EP), 5,5 % y 1,55 % (desempleo), 0,2 % (Fondo de Garantía
Salarial) y 0,6 % y 0,1 % (formación profesional). El 1,5 %, el 5,5 %, el 0,2 % y el 0,6 %/0,1 % se
aplican sobre `$2,500.00` porque son las cuatro contingencias cuya base es la de AT y EP: las dos
primeras por el art. 147.2.e) *in fine* y el art. 19.4, párrafo segundo; las dos últimas por el
párrafo **tercero** (`ADR 028` §1.1). La común se aplica sobre `$2,000.00`.

### 4.1 Las cinco contingencias, con las horas extraordinarias en las cuatro bases del 19.4

Base `$2,000.00`, horas extraordinarias `$500.00`, base de las cuatro contingencias marcadas
`$2,500.00`. Aportación empresarial: 2.000,00 × 23,6 % = 472,00; 2.500,00 × 1,5 % = 37,50;
2.500,00 × 5,5 % = 137,50; 2.500,00 × 0,2 % = 5,00; 2.500,00 × 0,6 % = 15,00; suma
472,00 + 37,50 + 137,50 + 5,00 + 15,00 = **667,00**. Aportación obrera: 2.000,00 × 4,7 % = 94,00;
2.500,00 × 0 % = 0,00; 2.500,00 × 1,55 % = 38,75; 2.500,00 × 0 % = 0,00; 2.500,00 × 0,1 % = 2,50;
suma 94,00 + 0,00 + 38,75 + 0,00 + 2,50 = **135,25**. Total 667,00 + 135,25 = **802,25**.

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
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.WageGuaranteeFund -- employer_rate: 0.2% -- employee_rate: 0% -- applies_to_overtime_remuneration: true };
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.VocationalTraining -- employer_rate: 0.6% -- employee_rate: 0.1% -- applies_to_overtime_remuneration: true }
  ]
  assertion result.employer_contribution = $667.00
  assertion result.employee_contribution = $135.25
  assertion result.total_contribution = $802.25
```

### 4.2 Fondo de Garantía Salarial y formación profesional solos, sobre la base de AT y EP

El párrafo tercero del art. 19.4 (`:383`) manda que la base de esas dos aportaciones «será la
correspondiente a las contingencias de accidentes de trabajo y enfermedades profesionales», y esa
base lleva dentro las horas extraordinarias por el art. 147.2.e) *in fine* (`:2559`). Con base
`$2,000.00` y horas extraordinarias `$300.00` la base es `$2,300.00`: 2.300,00 × 0,2 % = **4,60** y
2.300,00 × 0,6 % = **13,80** de aportación empresarial, suma 18,40; 2.300,00 × 0,1 % = **2,30** de
aportación obrera. Total 18,40 + 2,30 = **20,70**. El caso está calcado de las dos cifras que el
`ADR 028` §1.1 cita para estas contingencias (4,60 y 13,80 con 300 de horas extraordinarias) y es
el que distingue la base del párrafo tercero de la del párrafo segundo: si el llamador marcara estas
dos contingencias en `false`, los dos productos darían 4,00 y 12,00, y el caso fallaría.

```catala
#[test]
declaration scope Test_Ss_Quota_Fogasa_And_Training_On_Professional_Base:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota

scope Test_Ss_Quota_Fogasa_And_Training_On_Professional_Base:
  # contribution_base: $2,000.00.
  definition result.contribution_base equals $2,000.00
  # overtime_remuneration: $300.00, horas extraordinarias del art. 147.2.e) in fine.
  definition result.overtime_remuneration equals $300.00
  definition result.contingency_rates equals [
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.WageGuaranteeFund -- employer_rate: 0.2% -- employee_rate: 0% -- applies_to_overtime_remuneration: true };
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.VocationalTraining -- employer_rate: 0.6% -- employee_rate: 0.1% -- applies_to_overtime_remuneration: true }
  ]
  assertion result.employer_contribution = $18.40
  assertion result.employee_contribution = $2.30
  assertion result.total_contribution = $20.70
```

### 4.3 Frontera inferior `$0`: base cero y sin horas extraordinarias

El art. 145.1 aplica un tipo a la base; con base `$0.00` el producto es `$0.00` en las cinco
contingencias y las tres salidas quedan a `$0.00`. Es el punto `u` del umbral `$0` del backlog, y
también su segunda lectura («cuota nula con base cero o sin horas extraordinarias en la base de AT y
EP»): la base de las contingencias marcadas es 0,00 + 0,00 = 0,00.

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
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.Unemployment -- employer_rate: 5.5% -- employee_rate: 1.55% -- applies_to_overtime_remuneration: true };
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.WageGuaranteeFund -- employer_rate: 0.2% -- employee_rate: 0% -- applies_to_overtime_remuneration: true }
  ]
  assertion result.employer_contribution = $0.00
  assertion result.employee_contribution = $0.00
  assertion result.total_contribution = $0.00
```

### 4.4 Frontera superior `$0.01`: un céntimo de base redondea a `$0.00`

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

### 4.5 Lista vacía de tipos: no hay contingencia que cotizar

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

### 4.6 Lista de un solo elemento, con fracción de céntimo

`empty_and_singleton_list`, extremo de un elemento, y uno de los casos de redondeo del fichero. Base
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

### 4.7 Medio céntimo exacto: se redondea alejándose de cero

`ADR 003` §3 abre diciendo que `money` «redondea a céntimos alejándose de cero» en cada operación, y
`ADR 003` §3.d fija que ese es el redondeo del último paso. El mismo medio céntimo está ya fijado y
en verde en el repositorio: el caso c04 del Manual en `src/lirpf/tests/test_golden_redondeo.catala_en.md`
asserta 1.379,70 × 75 % = 1.034,775 → `$1,034.78`. Base `$1.00` y tipo `12.5%`: 1,00 × 12,5 % =
0,125, que cae justo en el medio céntimo y sube a `$0.13`; la aportación obrera al 0 % es `$0.00` y el
total `$0.13`. Una sola contingencia, de modo que el caso no depende del orden de redondeo; un módulo
que truncara daría `$0.12`.

```catala
#[test]
declaration scope Test_Ss_Quota_Half_Cent_Rounds_Away_From_Zero:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota

scope Test_Ss_Quota_Half_Cent_Rounds_Away_From_Zero:
  # contribution_base: $1.00, base mínima con céntimos.
  definition result.contribution_base equals $1.00
  # overtime_remuneration: $0.00.
  definition result.overtime_remuneration equals $0.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 12.5% -- employee_rate: 0% -- applies_to_overtime_remuneration: false }]
  assertion result.employer_contribution = $0.13
  assertion result.employee_contribution = $0.00
  assertion result.total_contribution = $0.13
```

### 4.8 Horas extraordinarias negativas fuera de la contingencia que no las declara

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

### 4.9 El mismo caso con la contingencia marcada: las horas extraordinarias sí minoran la base

Mismo par de entradas que §4.8 —la misma contingencia, la misma base, las mismas horas
extraordinarias—, con el único cambio de `applies_to_overtime_remuneration: true`. La base pasa a
2.000,00 + (-500,00) = 1.500,00, y el signo negativo de la hora extraordinaria resta de la base en
lugar de desaparecer: 1.500,00 × 23,6 % = `$354.00` empresarial y 1.500,00 × 4,7 % = `$70.50` obrera,
total `$424.50`. Los dos casos juntos son la prueba de que el campo del tipo cambia la base en el
sentido del precepto y en ningún otro, y de la coherencia que pide el `ADR 028` §1.2: con el suelo
`$0` retirado, la base negativa y la hora extraordinaria negativa reciben el mismo trato.

```catala
#[test]
declaration scope Test_Ss_Quota_Negative_Overtime_Lowers_Declared_Base:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota

scope Test_Ss_Quota_Negative_Overtime_Lowers_Declared_Base:
  # contribution_base: $2,000.00.
  definition result.contribution_base equals $2,000.00
  # overtime_remuneration: -$500.00, hora extraordinaria negativa que la contingencia declarada consume.
  definition result.overtime_remuneration equals -$500.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.ProfessionalContingencies -- employer_rate: 23.6% -- employee_rate: 4.7% -- applies_to_overtime_remuneration: true }]
  assertion result.employer_contribution = $354.00
  assertion result.employee_contribution = $70.50
  assertion result.total_contribution = $424.50
```

### 4.10 Base negativa: la cuota conserva el signo del producto

`negative_money`. Ni el art. 145 ni el art. 146 contienen cláusula de no negatividad, así que la
cuota de una contingencia es el producto del tipo por su base y no se acota en `$0` (`ADR 028` §0.2
y §1.2; el art. 85.1 RIRPF es el contraste de cómo se escribe la cláusula cuando el legislador la
quiere). Con base `-$1,000.00`: (-1.000,00) × 23,6 % = `-$236.00` y (-1.000,00) × 4,7 % =
`-$47.00`; total -236,00 + (-47,00) = `-$283.00`.

```catala
#[test]
declaration scope Test_Ss_Quota_Negative_Base_Keeps_Sign:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota

scope Test_Ss_Quota_Negative_Base_Keeps_Sign:
  # contribution_base: -$1,000.00, importe negativo literal fuera del dominio del art. 148.
  definition result.contribution_base equals -$1,000.00
  # overtime_remuneration: $0.00.
  definition result.overtime_remuneration equals $0.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 23.6% -- employee_rate: 4.7% -- applies_to_overtime_remuneration: false }]
  assertion result.employer_contribution = -$236.00
  assertion result.employee_contribution = -$47.00
  assertion result.total_contribution = -$283.00
```

### 4.11 Base negativa y horas extraordinarias negativas sobre el Fondo y la formación profesional

Es el caso que delata un `Money.max of $0, (…)` en cada sumando: la base de AT y EP es
-2.000,00 + (-500,00) = -2.500,00 y los dos productos son negativos. 2.500,00 × 0,2 % = 5,00 y
2.500,00 × 0,6 % = 15,00, con signo: `-$5.00` y `-$15.00`, suma `-$20.00` de aportación empresarial;
2.500,00 × 0,1 % = `-$2.50` de aportación obrera; total -20,00 + (-2,50) = `-$22.50`. Con el suelo por
sumando que el `ADR 028` §1.2 retira, las tres salidas serían `$0.00`.

```catala
#[test]
declaration scope Test_Ss_Quota_Negative_Base_And_Overtime_Not_Floored:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota

scope Test_Ss_Quota_Negative_Base_And_Overtime_Not_Floored:
  # contribution_base: -$2,000.00.
  definition result.contribution_base equals -$2,000.00
  # overtime_remuneration: -$500.00.
  definition result.overtime_remuneration equals -$500.00
  definition result.contingency_rates equals [
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.WageGuaranteeFund -- employer_rate: 0.2% -- employee_rate: 0% -- applies_to_overtime_remuneration: true };
    Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.VocationalTraining -- employer_rate: 0.6% -- employee_rate: 0.1% -- applies_to_overtime_remuneration: true }
  ]
  assertion result.employer_contribution = -$20.00
  assertion result.employee_contribution = -$2.50
  assertion result.total_contribution = -$22.50
```

### 4.12 Base negativa con céntimos: el redondeo también se aleja de cero

Simétrico de §4.6 con el signo cambiado. (-1.234,56) × 23,6 % = -291,35616 → `-$291.36`;
(-1.234,56) × 4,7 % = -58,02432 → `-$58.02`; total -291,36 + (-58,02) = `-$349.38`. Un módulo que
truncara hacia cero daría -291,35 y -58,02.

```catala
#[test]
declaration scope Test_Ss_Quota_Negative_Base_With_Cents:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota

scope Test_Ss_Quota_Negative_Base_With_Cents:
  # contribution_base: -$1,234.56.
  definition result.contribution_base equals -$1,234.56
  # overtime_remuneration: $0.00.
  definition result.overtime_remuneration equals $0.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 23.6% -- employee_rate: 4.7% -- applies_to_overtime_remuneration: false }]
  assertion result.employer_contribution = -$291.36
  assertion result.employee_contribution = -$58.02
  assertion result.total_contribution = -$349.38
```

### 4.13 Frontera inferior del tipo por contingencia: 0 %

El tipo por contingencia es parámetro del llamador (art. 145.1), y su frontera inferior es el 0 %:
2.000,00 × 0 % = `$0.00` en las dos aportaciones, total `$0.00`. Es también la prueba de que un tipo
nulo no se sustituye por otro ni cae al de la contingencia común.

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

### 4.14 Frontera superior del tipo por contingencia: 100 %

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

### 4.15 La sexta contingencia del enumerado: cese de actividad

`CessationOfActivity` es un valor del enumerado que comparten los tickets del RETA (art. 308.1.b),
y en el Régimen General el art. 145.1 no le da ningún trato propio: entra como una contingencia más
con el tipo que el llamador entregue. Con 2.000,00 × 0,9 % = `$18.00` y 2.000,00 × 0,1 % = `$2.00`,
total `$20.00`. El caso prueba que el enumerado es dato y no política: el *scope* no añade ni quita
aportaciones por el nombre de la contingencia.

```catala
#[test]
declaration scope Test_Ss_Quota_Cessation_Of_Activity_Is_One_More_Contingency:
  output result scope Ss_contribution_quota.SsGeneralRegimeContributionQuota

scope Test_Ss_Quota_Cessation_Of_Activity_Is_One_More_Contingency:
  # contribution_base: $2,000.00.
  definition result.contribution_base equals $2,000.00
  # overtime_remuneration: $0.00.
  definition result.overtime_remuneration equals $0.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CessationOfActivity -- employer_rate: 0.9% -- employee_rate: 0.1% -- applies_to_overtime_remuneration: false }]
  assertion result.employer_contribution = $18.00
  assertion result.employee_contribution = $2.00
  assertion result.total_contribution = $20.00
```

## 5. `SsProfessionalContingenciesRateAdjustment` — art. 146.3

El precepto tiene tres supuestos y dos topes:

- reducción «en el supuesto de empresas que se distingan por el empleo de medios eficaces de
  prevención»;
- aumento «en el caso de empresas que incumplan sus obligaciones en materia de seguridad y salud en
  el trabajo»;
- y el tope doble: «La reducción y el aumento previstos en este apartado no podrán exceder del 10 por
  ciento de los tipos de cotización, si bien el aumento podrá llegar hasta un 20 por ciento en caso de
  reiterado incumplimiento de las aludidas obligaciones».

El texto no cuantifica la reducción ni el aumento dentro del tope y usa el verbo «podrá», así que la
única magnitud que el precepto permite calcular es su **máximo** (`ADR 028` §1.3): con un tipo de
tarifa `t`, el máximo es `t` con los tres booleanos en `false`, `t × 0,90` con medios eficaces de
prevención, `t × 1,10` con incumplimiento y `t × 1,20` con incumplimiento reiterado. Los dos topes se
leen como porcentaje del tipo y no como puntos: con `t = 0,05` son 0,005 y 0,01, no «0,01 y 0,02».

### 5.1 Sin ninguno de los supuestos: el máximo es el tipo de la tarifa, exacto

`ADR 028` §1.3 fija el contrato: un caso con los tres booleanos en `false` devuelve `tariff_rate`
exacto, sin tolerancia y sin normalizar. Con `5%` → `0.05`, y con un tipo de tres decimales como
`1.5%` → `0.015` (segundo bloque), que es el que delata una suma o un redondeo de más.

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

#[test]
declaration scope Test_Ss_Adjustment_No_Adjustment_Keeps_Three_Decimals:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment

scope Test_Ss_Adjustment_No_Adjustment_Keeps_Three_Decimals:
  # tariff_rate: 1.5%, tipo de la tarifa de primas del art. 146.1.
  definition result.tariff_rate equals 1.5%
  definition result.uses_effective_prevention_means equals false
  definition result.breaches_occupational_safety_obligations equals false
  definition result.repeated_breach equals false
  assertion result.adjusted_rate = 0.015
```

### 5.2 Reducción en el tope del 10 %: 5 % → 4,5 %

0,05 × 0,90 = 0,045; la reducción es 0,005, exactamente el 10 % del tipo, que es el máximo que el
art. 146.3 permite. El valor coincide con el de la otra forma de componerla, 0,05 - 0,05 × 0,10.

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

### 5.3 Aumento en el tope del 10 %: 5 % → 5,5 %

0,05 × 1,10 = 0,055; el aumento es 0,005, el 10 % del tipo, y no el 20 %, porque no media
reiteración.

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

### 5.4 Aumento en el tope del 20 % por incumplimiento reiterado: 5 % → 6 %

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

### 5.5 Frontera del tope: el 10 % es un porcentaje del tipo, no un importe

Con un tipo de `1.5%` la reducción máxima es 0,0015 (no 0,01) y el aumento máximo 0,0015:
0,015 × 0,90 = `0.0135` y 0,015 × 1,10 = `0.0165`. Si el módulo restara o sumara un 10 % en puntos
(0,015 ± 0,01) daría 0,005 y 0,025; si acotara a 0,01 daría 0,01. Los dos casos lo delatan.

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

#[test]
declaration scope Test_Ss_Adjustment_Increase_Proportional_On_Fifteen_Per_Mille:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment

scope Test_Ss_Adjustment_Increase_Proportional_On_Fifteen_Per_Mille:
  # tariff_rate: 1.5%.
  definition result.tariff_rate equals 1.5%
  definition result.uses_effective_prevention_means equals false
  definition result.breaches_occupational_safety_obligations equals true
  definition result.repeated_breach equals false
  assertion result.adjusted_rate = 0.0165
```

### 5.6 Frontera del tope del 20 %: también es un porcentaje del tipo

Con `1%`, el 20 % es 0,002: 0,01 × 1,20 = `0.012`, mientras que la reducción del 10 % es 0,001 y da
0,01 × 0,90 = `0.009`. Los dos casos comprueban los dos topes sobre la misma tarifa pequeña, que es
donde un tope en puntos se separa más del proporcional.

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

### 5.7 Frontera `$0` del tipo de la tarifa: tarifa nula

Con tipo `0` el 10 % son 0 y el 20 % también: 0 × 0,90 = 0, 0 × 1,10 = 0, 0 × 1,20 = 0. Un módulo
que sumara puntos en lugar de multiplicar daría un tipo negativo en la reducción y uno positivo en el
aumento, y estos dos casos lo delatan. Es la frontera inferior del tipo del art. 146.1.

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

### 5.8 Los dos supuestos a la vez: la spec encadena y prevalece el aumento

El precepto no prevé que la reducción y el aumento concurran («podrá reducirse […] Asimismo, dicha
cuantía podrá aumentarse»), así que un caso con las dos circunstancias no tiene respuesta en el BOE.
La spec congelada sí la tiene: resuelve con `label` y `exception` «en el orden del precepto: primero
la reducción, después el aumento, y el 20 por ciento solo cuando media reiteración», de modo que el
incumplimiento prevalece y la reducción no se aplica. 0,05 × 1,10 = `0.055` y, con reiteración,
0,05 × 1,20 = `0.06`. El caso se afirma tal como la spec lo fija y la concurrencia queda como duda en
el cierre, porque la decisión no está en el texto.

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

### 5.9 Los topes con el tipo en el 10 % y en el 20 % exactos

Un tipo de tarifa del `10%` deja la reducción en 0,10 × 0,90 = `0.09` y el aumento en 0,10 × 1,10 =
`0.11`; con reiteración, 0,10 × 1,20 = `0.12`. Un tipo del `20%` da 0,20 × 0,90 = `0.18` y
0,20 × 1,20 = `0.24`. Los cuatro casos fijan que el 10 y el 20 por ciento del art. 146.3 son la
fracción que se aplica al tipo, no un techo del tipo resultante: si el módulo interpretara el tope
como un máximo del tipo del 10 % o del 20 %, la reducción del 20 % daría 0,10 en lugar de 0,18.

```catala
#[test]
declaration scope Test_Ss_Adjustment_Ten_Percent_Tariff_Reduction:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment

scope Test_Ss_Adjustment_Ten_Percent_Tariff_Reduction:
  # tariff_rate: 10%, el tope del art. 146.3 leído como tipo de tarifa.
  definition result.tariff_rate equals 10%
  definition result.uses_effective_prevention_means equals true
  definition result.breaches_occupational_safety_obligations equals false
  definition result.repeated_breach equals false
  assertion result.adjusted_rate = 0.09

#[test]
declaration scope Test_Ss_Adjustment_Ten_Percent_Tariff_Increase:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment

scope Test_Ss_Adjustment_Ten_Percent_Tariff_Increase:
  # tariff_rate: 10%.
  definition result.tariff_rate equals 10%
  definition result.uses_effective_prevention_means equals false
  definition result.breaches_occupational_safety_obligations equals true
  definition result.repeated_breach equals false
  assertion result.adjusted_rate = 0.11

#[test]
declaration scope Test_Ss_Adjustment_Twenty_Percent_Tariff_Reduction:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment

scope Test_Ss_Adjustment_Twenty_Percent_Tariff_Reduction:
  # tariff_rate: 20%, el tope del 20 por ciento leído como tipo de tarifa.
  definition result.tariff_rate equals 20%
  definition result.uses_effective_prevention_means equals true
  definition result.breaches_occupational_safety_obligations equals false
  definition result.repeated_breach equals false
  assertion result.adjusted_rate = 0.18

#[test]
declaration scope Test_Ss_Adjustment_Twenty_Percent_Tariff_Repeated_Increase:
  output result scope Ss_contribution_quota.SsProfessionalContingenciesRateAdjustment

scope Test_Ss_Adjustment_Twenty_Percent_Tariff_Repeated_Increase:
  # tariff_rate: 20%.
  definition result.tariff_rate equals 20%
  definition result.uses_effective_prevention_means equals false
  definition result.breaches_occupational_safety_obligations equals true
  definition result.repeated_breach equals true
  assertion result.adjusted_rate = 0.24
```

## 6. Lo que este fichero no prueba, y por qué

- **Art. 146.4** (tipo más alto para los trabajadores con coeficiente reductor de la edad de
  jubilación, con la excepción del Real Decreto 1539/2003 y de los embarcados en barcos de pesca de
  hasta 10 toneladas de registro bruto): la lista de coeficientes reductores y el Real Decreto no
  están en `sources/`, así que el tipo llega ya elegido en `contingency_rates` y el módulo no tiene
  regla que probar. La decisión es del Planner y consta en la nota del ticket.
- **Art. 146.2** (tipos adicionales por riesgo de enfermedades profesionales): entran agregados en el
  `tariff_rate` del llamador; el módulo no los separa y no hay nada que aislar en un caso.
- **Art. 145.2** (reducción del tipo para las situaciones no comprendidas en la acción protectora de
  los asimilados): la aplica el llamador al construir `contingency_rates`, y el art. 155.2 al que
  remite queda fuera de la oleada.
- **Cómo se reparte entre redondeo por producto y redondeo único de la suma**: los casos de este
  fichero están elegidos para que las dos lecturas den el mismo céntimo (§3) porque la nota de
  redondeo del ticket admite las dos. Si la auditoría *streaming* quiere fijar una, hace falta una
  frase más en esa nota, no un caso de este fichero: se deja como duda de severidad baja en el
  cierre.
- **La cuantía de los tipos**: no está en `sources/` (art. 145.1 para los tipos generales y art.
  146.1 para la tarifa de primas), así que todos los tipos de este fichero son vectores de prueba del
  llamador y no derecho aplicable.
