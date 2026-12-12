# ADR-016: Dudas del Planner de la Oleada 4A (cotizaciones a la Seguridad Social: LGSS 8/2015, RDL 13/2022 y LETA 20/2007)

- **Fecha:** 2026-12-12
- **Estado:** Aceptado (Planner de la Oleada 4A; `W4-SS-01` a `W4-SS-07`)
- **Ámbito:** LGSS arts. 19.2 y 19.4, 145 a 148, 305.2 y 308.1; RDL 13/2022 disposiciones transitorias 1.ª, 3.ª y 5.ª; LETA art. 38 ter; LIRPF arts. 28.1 y 30.2.1.ª
- **Fuentes:**
  - LGSS (`legalize-es`) fijada en `sources/MANIFEST.json` como `LGSS_8_2015`: `BOE-A-2015-11724`,
    commit `0ad8e3af910bb20bcf78c74380661288b1ebd12b`, SHA-256
    `c2068c7751f7ed2fd03ea2b52a40e5d8fdf961f9a785dca56175b5f2d30b6c04`, 1.468.908 bytes,
    consolidada con última actualización de 2026-11-25. Todas las citas de este ADR están
    comprobadas contra ese fichero, `sources/lgss_8_2015/2026/BOE-A-2015-11724.md`.
  - RDL 13/2022 fijado como `RDL_13_2022_COTIZACION_AUTONOMOS`: `BOE-A-2022-12482`, commit
    `bb6bda53d7bc0927e483548e602564d62ec46ad6`, SHA-256
    `d393251fad93ea9052f9a379efa2d7c323c91b2a273120e9cf8992b1bc3e702e`, fichero
    `sources/lgss_8_2015/2026/BOE-A-2022-12482.md`.
  - LETA fijada como `LETA_20_2007`: `BOE-A-2007-13409`, commit
    `9d5f9391e6f2bdadec1418790092dc04eee21362`, SHA-256
    `e524a147fc54a03d6064734788a884f324ae6bf525ac3021e38c17c5c8e8361b`, fichero
    `sources/aux/2026/BOE-A-2007-13409.md`.
  - LIRPF fijada como `LIRPF_35_2006`: `BOE-A-2006-20764`, commit
    `688dc2066620c95c604b1d2673bcc8e1b8c5386b`, SHA-256
    `37c43499c50d45cb82a18330281d91de82840cc4073a2faac854fadf1db07347`.
  - `docs/ADR/003-convenciones-de-modelado.md`: desigualdades (§1), cómputo de plazos (§2),
    `money` frente a `decimal` (§3) y precondiciones del llamador (§4).
  - `docs/ADR/013-reorientacion-estatal-iva-cotizaciones-lgt-lsc.md`: encargo de la oleada y
    alcance (RETA por ingresos reales, Régimen General en lo que importa para el coste de una
    nómina frente a un dividendo; fuera prestaciones, regímenes especiales distintos y recargos).
  - `docs/CATALA_1X_SPEC.md`: sintaxis verificada de Catala 1.3.2 y trampas de la Oleada 1.

## Contexto y ambigüedad detectada

El Planner de la Oleada 4A congela la spec de siete módulos (`docs/wave4_backlog/cotizaciones.json`).
Al leer el texto fijado aparecen tres clases de problema que ningún módulo puede resolver por su
cuenta:

1. **La norma que trae las cifras no está en `sources/` y no es la que se modela.** El sistema de
   cotización por ingresos reales del RETA es un esqueleto de procedimiento: el art. 308.1 LGSS
   fija cómo se calcula la base y la cuota, pero remite las tablas de tramos, las bases mínimas y
   máximas y los tipos de cotización a la Ley de Presupuestos Generales del Estado de cada año
   (`:5625`), y hace lo mismo con el tope máximo de la base del Régimen General (`:2571`), con el
   tipo de cotización y su distribución entre empresario y trabajador (`:2513`) y con las primas
   de accidentes de trabajo y enfermedades profesionales (`:2521` y `:383`). La disposición
   transitoria 1.ª del RDL 13/2022 (`:1423-1489`) solo fija las tablas de **2023, 2024 y 2025**, y
   su apartado 3 ordena al Gobierno determinar **antes de 1 de enero de 2026** el calendario del
   nuevo sistema (`:1487`). La cuota reducida del art. 38 ter está en la misma situación: la
   disposición transitoria 5.ª del RDL 13/2022 la fija en 80 euros «durante el periodo comprendido
   entre los años 2023 y 2025» y añade que «a partir del año 2026, el importe de dichas cuotas será
   fijado por la Ley de Presupuestos Generales del Estado de cada ejercicio» (`:1525-1529`).

2. **La regla de cálculo es circular si se lee de forma ingenua.** El art. 308.1.c) regla 1.ª
   define el rendimiento computable como el rendimiento neto del IRPF «incrementado en el importe de
   las cuotas de la Seguridad Social y aportaciones a mutualidades alternativas del titular de la
   actividad» (`:5657`). Pero las cuotas son, a su vez, un gasto deducible del rendimiento neto del
   IRPF (art. 28.1 LIRPF, que remite a las normas del Impuesto sobre Sociedades, y art. 30.2.1.ª
   LIRPF para las mutualidades de previsión social, `:1134` y `:1176`). Leído como una ecuación, el
   rendimiento computable depende de la cuota y la cuota depende del rendimiento computable.

3. **Dos preceptos miden lo mismo con números distintos.** El art. 305.2.b) presume el control
   efectivo de la sociedad «cuando las acciones o participaciones del trabajador supongan, al menos,
   la mitad del capital social» (`:5563`), «igual o superior a la tercera parte» (`:5569`) o «igual o
   superior a la cuarta parte» con funciones de dirección y gerencia (`:5571`); el art. 308.1.c)
   regla 1.ª, párrafo quinto, computa los rendimientos del socio cuando reúne «una participación
   igual o superior al 33 % del capital social o teniendo la condición de administrador, una
   participación igual o superior al 25 %» (`:5663`). La tercera parte es el 33,33 por ciento y no
   el 33 por ciento, y la diferencia decide casos reales.

Las diez dudas del fragmento (`D-1` a `D-10`) se cierran en los apartados de este ADR; ninguna
queda con `needs_adr` y ninguna con severidad `alta` en los cierres de los tickets.

## Decisiones

### 1. Las tablas de tramos y los tipos de cotización son parámetros del llamador

**Decisión.** El fragmento no contiene **ninguna cifra** de tramo, base mínima, base máxima, tope ni
tipo de cotización. Los cuatro elementos entran como entradas del llamador con su contrato escrito:

| Elemento | Tipo declarado | Precepto que lo remite a la LPGE |
| :--- | :--- | :--- |
| Tabla general y tabla reducida del RETA | `list of SsRetaBracket` (suelo, techo opcional, base mínima y base máxima) | Art. 308.1, párrafos tercero y cuarto; art. 308.1.a) reglas 1.ª y 2.ª |
| Tipos de cotización y su reparto empresario/trabajador | `list of SsContingencyRate` (`contingency`, `employer_rate`, `employee_rate`) | Art. 145.1 (Régimen General) y art. 308.1.b) (RETA) |
| Tipo de la tarifa de primas de AT y EP | `decimal` dentro de `SsContingencyRate` y del ajuste del art. 146.3 | Art. 146.1, con art. 19.4 |
| Tope máximo y tope mínimo de la base del Régimen General | `money` y `optional of money` | Art. 148.1 y 148.3, con art. 19.2 |
| Base mínima de contingencias comunes del grupo 7 | `money` | Art. 308.1.a) regla 4.ª y 308.1.c) regla 5.ª |
| Cuota reducida del art. 38 ter y cuota del mes vigesimoquinto | `money` | Art. 38 ter.1, párrafo segundo, y DT 5.ª del RDL 13/2022 |
| Salario mínimo interprofesional (mensual y anual) | `money` | Art. 19.2 y art. 38 ter.2 |

**Por qué no se usan las tablas de 2023 a 2025.** Son las únicas que están en el texto fijado, pero
la DT 1.ª acota su vigencia a esos tres ejercicios y el modelo es de 2026. Copiarlas sería modelar
derecho derogado. Los tickets dejan constancia de que el vector de prueba del Oracle puede tomar la
fila de 2025 **citándola como vector y no como derecho aplicable**, que es la única forma de
ejercitar las cuatro fronteras de un umbral que en 2026 fija la LPGE.

**Consecuencia para la puerta de fronteras.** Los umbrales paramétricos se declaran en
`boundary_thresholds` con la marca «(parámetro del llamador)» y el tester elige el valor `u`; los
cuatro puntos (`0`, `u-0.01`, `u`, `u+0.01`) se siguen probando igual, solo que `u` no se lee del
BOE fijado sino que lo aporta el caso.

### 2. La circularidad cuota ↔ rendimiento neto se rompe con el incremento de la regla 1.ª

**Decisión.** El rendimiento computable del RETA consume el rendimiento neto **ya calculado** por
`DirectBusinessNetIncome` (W1-06) y le suma el importe de las cuotas como **dato del llamador**. El
módulo no resuelve ningún punto fijo, no itera y no recalcula la cuota para volver a introducirla.

**Fundamento.** El incremento de la regla 1.ª es exactamente el mecanismo que la ley usa para
neutralizar la deducción: el rendimiento neto del IRPF ya ha minorado las cuotas, y la regla las
suma de nuevo para que la base de cotización no dependa de ellas. Modelar la cuota como gasto
deducible dentro del mismo cálculo sería resolver una ecuación que el legislador ya resolvió por
construcción. La dirección del contrato es, por tanto:

```
DirectBusinessNetIncome.direct_business_net_income  ──▶  SsRetaComputableIncome.net_income
(IRPF, ya minorado por las cuotas)                        (+ cuotas, dato del llamador)
                                                          ──▶ computable_income
```

**Lo que queda abierto y no se cierra aquí.** El importe de las cuotas que se suma es el
efectivamente satisfecho, que a su vez depende de la base elegida: el llamador debe aportar un
importe, no una función. Ningún módulo de la oleada cierra ese bucle, y el ADR lo deja escrito para
que la Oleada 7 no lo abra por accidente.

**La base mínima del grupo 7 no se deriva del salario mínimo.** El art. 308.1.a) regla 4.ª y el
art. 308.1.c) regla 5.ª remiten a «la base de cotización mínima para contingencias comunes para los
trabajadores incluidos en el Régimen General ... del grupo de cotización 7», que la LPGE fija con
una cuantía propia y que **no coincide** con el tope mínimo del art. 19.2 (salario mínimo
incrementado en un sexto). Son dos magnitudes distintas, se modelan en módulos distintos y ninguna
se obtiene de la otra.

### 3. La cuota reducida del art. 38 ter es un importe, no un producto de base por tipo

**Decisión.** `Ss_reta_reduced_quota` **no calcula** la cuota reducida: la recibe como `money` del
llamador y publica el resultado de decidir si se aplica, cuál es el período, si hay exención de cese
de actividad y formación profesional, cuál es la base de prestaciones y si procede regularización.
Las cifras de 80 y 160 euros de la DT 5.ª del RDL 13/2022 se excluyen citándolas.

**Fundamento.** El art. 38 ter.1, párrafo segundo, dice que «la cuantía anual de la cuota reducida
se establecerá en la respectiva Ley de Presupuestos Generales del Estado y su distribución entre las
referidas contingencias se determinará reglamentariamente» (`:1055`). Ni la cuantía ni el reparto
están en el texto fijado, y la cuota reducida no es el producto de una base por un tipo: es una
cuantía plana que sustituye a la cuota. Modelarla como producto de base por tipo produciría un
número con la forma correcta y el valor equivocado.

**Los umbrales del art. 38 ter sí son del texto y sí se prueban.** Los dos años del párrafo
introductorio (`:1051`), los tres años del apartado 4 (`:1071`), los doce meses del apartado 1
(`:1053`), los 24 y 36 meses del apartado 10 (`:1085`), el mes vigesimoquinto de la DT 5.ª
(`:1527`) y el 33 por ciento del apartado 10 son cifras del BOE fijado y llevan sus cuatro puntos
de frontera.

### 4. El tope mínimo del art. 148.3 tiene dos ramas y una excepción expresa

**Decisión.** `Ss_general_regime_minimum_contribution_base` recibe el salario mínimo
interprofesional y, **opcionalmente**, la cuantía que fije la Ley de Presupuestos. Si la cuantía
llega (`Present content x`), se aplica ella; si no llega (`Absent`), se aplica la fórmula del
art. 19.2 (`salario mínimo × 7/6`, en `decimal` y con un solo redondeo). La rama se declara con
`label` y `exception`, no con una condición negativa.

**Fundamento.** El art. 148.3 remite al art. 19.2 (`:2575`), y el art. 19.2 fija el tope mínimo en
«las cuantías del salario mínimo interprofesional vigente en cada momento, incrementadas en un
sexto, **salvo disposición expresa en contrario**» (`:375`). La salvedad es una excepción del propio
precepto y por eso se transcribe como excepción. El llamador decide si la LPGE del ejercicio incurre
en ella aportando o no la cuantía; el módulo no adivina qué hizo la LPGE.

### 5. La base de cotización del Régimen General no es única por contingencia

**Decisión.** `W4-SS-01` publica **dos** magnitudes separadas —`monthly_computable_remuneration`
(sin horas extraordinarias) y `overtime_remuneration`— y `W4-SS-02` decide **por contingencia** con
el campo `applies_to_overtime_remuneration` de `SsContingencyRate`.

**Fundamento.** El art. 147.2.e) excluye las horas extraordinarias de la base «salvo para la
cotización por accidentes de trabajo y enfermedades profesionales» (`:2559`), y el art. 19.4,
párrafo segundo, añade que la base de desempleo es la de AT y EP (`:383`). Hay por tanto dos bases
legales, no una con una excepción. Modelarlo como una base única con una condición negativa
(`not overtime_contingency`) sería el atajo que `AGENTS.md` §1.2 prohíbe, y además daría un
`Conflict` en cuanto un tipo concurrente pidiera las dos cosas.

**La dirección del contrato** es `W4-SS-01` → `W4-SS-02` por dos campos, y no se pliega en un solo
importe porque plegarlo perdería la información que el art. 147.2.e) exige conservar.

### 6. Los divisores de los prorrateos son datos del llamador y se blindan

**Decisión.** Los tres prorrateos del fragmento usan un divisor que **no** es una constante legal:

| Magnitud | División | Precepto | Campo en `zero_divisor_fields` |
| :--- | :--- | :--- | :--- |
| Promedio mensual del rendimiento computable y bases definitivas | rendimientos del período ÷ meses | Art. 308.1.c) reglas 1.ª y 3.ª (`:5633`, `:5673`) | `months_of_the_regularised_period` |
| Parte proporcional del segundo período de la cuota reducida | rendimientos ÷ meses afectados | Art. 38 ter.6, párrafo tercero (`:1081`) | `months_of_the_second_period_affected_by_reduction` |
| Prorrateo de percepciones de vencimiento superior al mensual | importe ÷ 12 | Art. 147.1, párrafo segundo (`:2537`) | — (doce es constante del texto) |

Los módulos que reciben el divisor del llamador lo blindan con `Integer.max of (x, 1)` para que un
valor cero o negativo sea un error de dominio y no una excepción de ejecución, y lo declaran en
`zero_divisor_fields` para que la puerta de fronteras lo pruebe en `0`, `1` y `2`. El prorrateo de
las percepciones de vencimiento superior al mensual es el único de los tres que no lo necesita:
su divisor es el literal 12 del precepto y no puede venir fuera de dominio.

**Fundamento.** El art. 308.1.c) regla 3.ª dice «se distribuirá proporcionalmente en el período a
regularizar» sin decir cuál es el período cuando el alta no cubre el año natural; el art. 38 ter.6
dice «la parte proporcional, de dichos rendimientos, correspondiente a los meses afectados por la
reducción». En los dos casos el número de meses es un hecho de la vida del trabajador y no una
cifra del BOE. El art. 147.1, párrafo segundo, sí escribe «los doce meses del año» y por eso su
divisor es constante y no se declara.

**El caso del segundo período de la cuota reducida.** El art. 38 ter.2 exige que, «cuando este
segundo periodo abarque parte de dos años naturales, el requisito relativo a los rendimientos se
deberá cumplir en cada uno de ellos» (`:1061`). Una sola fecha de referencia no basta: el módulo
recibe `second_period_spans_two_natural_years` y `prior_natural_year_income_below_interprofessional_wage`
y exige la conjunción cuando el período parte el año natural, en lugar de evaluar solo el año de la
fecha de referencia. Es la lectura literal del precepto y evita una condición oculta.

### 7. Los noventa días en alta son una regla de suficiencia, no de permanencia

**Decisión.** Con **noventa días o más** en alta durante el período a regularizar se aplica el
3 por ciento del art. 308.1.c) regla 2.ª (y la base mínima del grupo 7 del art. 308.1.a) regla 4.ª).
Por **debajo de noventa días** no se alcanza el supuesto y opera la regla general del **7 por
ciento** (y la base mínima del tramo, sin la cota del grupo 7).

**Fundamento.** El precepto dice «Para la aplicación del último porcentaje indicado del 3 por ciento
**bastará** con haber figurado noventa días en alta en este régimen especial, en cualquiera de los
supuestos contemplados en las referidas letras, durante el período a regularizar» (`:5671`). La
palabra «bastará» convierte el umbral en una regla de suficiencia: no hay que estar de alta todo el
período, con noventa días llega. La consecuencia para el lado contrario es la que fija la estructura
del precepto: el 7 por ciento es la regla principal («se les aplicará una deducción por gastos
genéricos del 7 por ciento, salvo en el caso ... en que la deducción será del 3 por ciento», `:5669`)
y el 3 por ciento es la excepción, de modo que sin el requisito de los noventa días no hay excepción
y rige la principal.

**Riesgo asumido.** La lectura contraria —que por debajo de noventa días el 3 por ciento también se
aplique, porque la regla solo habla de suficiencia y no de exigencia— es defendible y no se puede
descartar con el texto. Se elige la que deja el 7 por ciento como suelo porque es la que el precepto
escribe como principal y porque es la única que no deja un supuesto sin cobertura. Si el contraste
con un caso del Manual de la Seguridad Social mostrara lo contrario, el cambio es una línea en
`Ss_reta_computable_income` y no toca la spec congelada del tipo ni de los umbrales.

### 8. Los dos juegos de umbrales de participación del socio no se unifican

**Decisión.** `SsCorporateAutonomoControlTest` usa **la mitad (50 %), la tercera parte (1/3) y la
cuarta parte (1/4)** del capital, que son las del art. 305.2.b); `SsCorporateAutonomoComputableIncome`
usa **el 33 % y el 25 %**, que son las del art. 308.1.c) regla 1.ª, párrafo quinto. Cada uno para su
propia función: el primero decide el **encuadramiento** en el RETA, el segundo el **cómputo de los
rendimientos** del ya encuadrado.

**Fundamento.** La tercera parte (33,33 %) y el 33 % no son el mismo número, y entre el 33,00 % y el
33,33 % hay un tramo de participaciones en el que el socio está comprendido en el RETA por la
presunción 2.ª del art. 305.2.b) pero **no** reúne el umbral del art. 308.1.c) regla 1.ª por sí solo
(solo lo alcanza si es administrador y llega al 25 %). Unificar los dos umbrales en una sola
constante borraría ese caso. Los cuatro puntos de frontera de la tercera parte se prueban por tanto
en `1/3 - 0,01`, `1/3` y `1/3 + 0,01` **en `decimal`**, no en `money` (ADR 003 §3.a).

**Lo que se cita y no se modela.** El art. 305.2.e) (socios trabajadores de sociedades laborales y
el 50 por ciento junto con cónyuge y parientes hasta el segundo grado) no genera scope propio: es la
misma comparación que ya resuelve `SsCorporateAutonomoControlTest` con `capital_share` y
`family_holds_at_least_half_of_the_capital`.

### 9. Alcance: qué se modela y qué se cita

**Se modela** lo que el art. 308.1 y los arts. 145 a 148 LGSS permiten calcular con el texto fijado:
la base del Régimen General con sus exclusiones y sus topes, la cuota del Régimen General por
contingencia, el rendimiento computable del RETA con la deducción por gastos genéricos, el tramo, la
base y la cuota mensual del RETA, la regularización anual, la cuota reducida del art. 38 ter y el
autónomo societario.

**Se cita y no se modela**, con motivo escrito en cada ticket:

- **Prestaciones** de la Seguridad Social, en cualquiera de sus modalidades. No son cotización.
- **Regímenes especiales** distintos del RETA y del General.
- **Recargos e intereses** de la Seguridad Social (arts. 28 y siguientes LGSS): la instrucción de la
  oleada los excluye expresamente. Por eso el módulo de regularización no cuantifica recargos y
  anula la devolución cuando la deuda no se ingresó en período voluntario, sin calcular el recargo
  que la ley apareja.
- **Bonificaciones y reducciones de cuota** distintas de la cuota reducida del art. 38 ter (arts. 31,
  31 bis, 32 y 32 bis LETA, art. 38 bis, 38 quater y 38 quinquies LETA y las bonificaciones por
  contratación): ni la LETA en su redacción anterior ni la Ley 43/2006 están en `sources/` con la
  vigencia de 2026.
- **Cotización en supuestos especiales** (arts. 149 a 153 bis y 309 a 313 LGSS).
- **Los ejercicios 2023 a 2025 y 2032** y siguientes: DT 2.ª, 3.ª, 4.ª, 6.ª y 7.ª y DA 1.ª del
  RDL 13/2022.

**El encuadramiento** en el RETA y en el Régimen General como cuestión de afiliación y alta
(arts. 136 a 139 y 305 a 307 LGSS) queda fuera; solo se modela el del socio de sociedad de capital,
y solo en lo que condiciona su base.

### 10. Interfaz con el IRPF, con la Oleada 4B y con la Oleada 7

| Dirección | Módulo de la 4A | Contraparte real | Estado |
| :--- | :--- | :--- | :--- |
| Consume | `SsRetaComputableIncome.net_income` | `Business_direct_estimation.DirectBusinessNetIncome.direct_business_net_income` (W1-06) | Enlazado |
| Consume | `SsCorporateAutonomoComputableIncome.equity_profit_distributions` | `Movable_capital_income.gross_movable_capital_income` (W1-05) | Enlazado |
| Produce | `SsRetaMonthlyQuota.monthly_quota_by_contingency` | Límite del art. 30.2.1.ª LIRPF (cuota máxima por contingencias comunes del RETA) | **Sin consumidor**: no existe módulo del art. 30.2.1.ª LIRPF |
| Produce | `SsGeneralRegimeContributionQuota.employer_contribution` + `employee_contribution` | Coste de la nómina frente al dividendo (Oleada 4B y Oleada 7) | **Sin consumidor todavía** |

**Por qué el art. 30.2.1.ª LIRPF no tiene módulo y no se crea aquí.** El precepto fija un límite de
deducción de las aportaciones a mutualidades de previsión social para los profesionales no
integrados en el RETA, y ese límite es la cuota máxima por contingencias comunes del régimen
especial. Es una deducción del IRPF y su módulo pertenece a la Oleada 1; crearlo en esta oleada
sería abrir un módulo de `src/lirpf/` desde un Planner de cotizaciones. Mientras no exista, la
magnitud entra como input del llamador y el contrato queda escrito en
`closing_interface.consumers` del fragmento.

**Lo que la Oleada 4B necesita y esta oleada ya publica.** La comparación nómina/dividendo de una
sociedad de capital necesita el coste empresarial del Régimen General (salario bruto más
`employer_contribution`) y la cuota del RETA del socio. Los dos contratos están publicados y ningún
módulo de esta oleada los consume internamente.

## Consecuencias

1. **Los siete módulos quedan congelados** en `docs/wave4_backlog/cotizaciones.json`, con la
   `catala-metadata` de cada ticket, la unión de las siete en `planner_freeze.catala_metadata` y su
   SHA-256 `fb793cbaae2b4697f7e1bc2213d18f6aa0a3050f11cd9180edf402520f057895`. La metadata de la
   unión se ha pasado por `catala typecheck -I src/core` (Catala 1.3.2) en un fichero temporal fuera
   del repo y tipa con código 0.

2. **Ningún ticket arrastra una duda con `needs_adr` ni de severidad `alta`.** Las diez dudas del
   fragmento (`D-1` a `D-10`) se resuelven en los apartados §1, §1, §3, §2, §2, §8, §6, §6, §4 y §5
   de este ADR, y cada una lo dice en `open_doubts[].resolution` y en el cierre JSON de su ticket.

3. **El fragmento no contiene ninguna cifra de la Ley de Presupuestos.** Es una consecuencia
   deliberada de §1: el modelo es correcto para cualquier ejercicio y no queda obsoleto el 1 de
   enero. Lo que caduca es el **llamador**, no el módulo, y esa es la razón por la que
   `engine/total_burden.py` puede seguir marcando la oleada como `parametrico` (ADR 013).

4. **Deuda documental abierta.** La Ley de Presupuestos Generales del Estado, el Real Decreto anual
   del salario mínimo interprofesional, la Orden anual del método de estimación objetiva, la tarifa
   de primas de AT y EP y el Estatuto de los Trabajadores no están en `sources/`. Mientras no se
   fijen, las magnitudes que dependen de ellos son entradas del llamador y **ningún módulo de la
   oleada puede pasar a `validado_aeat` por sí solo**: la coincidencia al céntimo exige un caso
   golden con las cuantías de un ejercicio concreto, y el repo no tiene ninguna norma que las fije.

5. **Riesgo asumido.** Los apartados §7 (los noventa días como regla de suficiencia) y §8 (los dos
   juegos de umbrales de participación) son lecturas, no texto literal. Si la Inspección o el
   Manual de la Seguridad Social fijaran otro criterio, se enmienda este ADR y se recongelan
   `W4-SS-03` (más `W4-SS-04` y `W4-SS-07` para el segundo), sin tocar los tipos ni la unión.

6. **Sin instantánea histórica nueva.** `sources/MANIFEST.json` no gana ninguna entrada: las tres
   normas que la oleada necesita (`LGSS_8_2015`, `RDL_13_2022_COTIZACION_AUTONOMOS` y
   `LETA_20_2007`) ya estaban fijadas, y la LIRPF se usa solo para el enlace con el rendimiento neto
   de actividades.
