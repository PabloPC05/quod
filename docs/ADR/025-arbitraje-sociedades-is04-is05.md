# ADR-025: Arbitraje de la Oleada 4B — el significado de la documentación del art. 18.3 (W4-IS-04) y el techo de la compensación del art. 26 (W4-IS-05)

- **Fecha:** 2026-12-12
- **Estado:** Aceptado (el Planner de la Oleada 4B actúa como árbitro; cierra las siete dudas del cierre del
  Oracle de `W4-IS-04` —una con `needs_adr` y de severidad `alta`— y las siete del cierre del Oracle más las
  tres del Coder de `W4-IS-05`, de las que quince aserciones del cruce ciego dependen)
- **Ámbito:** LIS 27/2014 arts. 16.1, 17.5, 17.6, 17.7, 17.10, 18.3, 18.6, 18.11 y 26.1 a 26.5. Enmienda la
  congelación de `Lis_related_party_transactions` (`W4-IS-04`) y de `Lis_loss_offset` (`W4-IS-05`), no la de
  los otros seis tickets de la oleada
- **Fuentes:**
  - LIS (`legalize-es`) fijada en `sources/MANIFEST.json` como `LIS_27_2014`: `BOE-A-2014-12328`, commit
    `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`, SHA-256
    `6c1ea52f09b6b3806f44d1b93253add103d9fa161d2a67f77d51b696bb9e17ba`, 941.607 bytes, consolidado con
    última actualización de 2026-11-21. Todas las citas están comprobadas contra ese fichero,
    `sources/lis_27_2014/2026/BOE-A-2014-12328.md`, y se dan por línea (`:NNNN`).
  - `docs/ADR/003-convenciones-de-modelado.md`: `money` frente a `decimal` y redondeo único (§3), suelo de las
    deducciones y precondiciones del llamador (§4), conservación del signo.
  - `docs/ADR/011-dudas-planner-sociedades.md`: la congelación de los ocho módulos; §4 (el límite porcentual
    con suelo en importe es el mayor de los dos), §5 (orden de aplicación de las bases negativas), §6 (la
    remisión del art. 41 LIRPF), §9 (las remisiones que no se pueden formalizar) y §10 (alcance de los
    artículos modelados parcialmente).
  - `docs/ADR/023-dudas-oracle-sociedades.md`: el precedente de método —decidir desde el BOE, leer el cierre
    del Oracle sin abrir el código del Coder y recongelar solo los tickets afectados—.
  - Informe del Oracle de `W4-IS-04` (`docs/ticket_reports/W4-IS-04__oracle.json` en la rama
    `wave-2c/W4-IS-04/oracle`), leído **sin abrir el código del Coder** (`src/lis/2026/lis_related_party_transactions.catala_en.md`
    de la rama `wave-2c/W4-IS-04/coder`), como exige `AGENTS.md` §5.2.
  - Para `W4-IS-05`, el árbitro sí lee los dos lados (`AGENTS.md` §5.13): la rama del Coder y la del Oracle,
    sus dos ficheros de tests y sus dos cierres JSON, más el cruce ciego
    `python3 scripts/cross_check_wave2.py W4-IS-05 --coder-branch wave-2c/W4-IS-05/coder --oracle-branch wave-2c/W4-IS-05/oracle --json`.

## Contexto

Dos encargos del mismo día, con la misma raíz: un contrato congelado que no fija lo que el texto sí fija.

1. **`W4-IS-04` (`Lis_related_party_transactions`, arts. 16 a 18).** El Oracle escaló siete dudas. Una sola
   lleva `needs_adr: true`, pero es de severidad `alta` y basta para bloquear la tanda
   (`collect_reports.py --strict` rechaza un `needs_adr`): el significado de `specific_documentation_required`.
   El Oracle retiró dos de sus aserciones para que el fichero no aseverara algo que el texto no determina, y
   pide que un ADR fije la lectura. Las otras seis son medios y bajas y se cierran aquí también.
2. **`W4-IS-05` (`Lis_loss_offset`, art. 26).** Coder y Oracle no se ponen de acuerdo después de tres
   intentos. Las dos ramas no se ven; el árbitro sí, y decide desde el BOE caso por caso. El cruce ciego
   informó de **18 fallos de 29** escenarios del Oracle contra el módulo del Coder en los tres backends, y el
   propio Oracle los repartió en dos ejes: quince casos que solo discreparían en `remaining_negative_bases` y
   tres que dependen del recorte del techo por la base imponible previa.

## Parte 1 — W4-IS-04: las siete dudas del cierre del Oracle

### 1.1. `specific_documentation_required` es la exigibilidad de la documentación del párrafo primero, no la de su versión no simplificada

**La duda (severidad `alta`, `needs_adr: true`).** El art. 18.3 tiene cuatro párrafos que hablan de la misma
documentación: el primero la impone, el segundo la reduce de contenido, el tercero excluye el contenido
reducido en cinco operaciones y el cuarto la declara no exigible en cuatro supuestos. De ahí salen dos
lecturas de la salida: «la documentación del párrafo primero es exigible» (que da verdadero también cuando el
contenido exigido es el simplificado) o «es exigible la documentación específica no simplificada» (que la
hace mutuamente excluyente con `simplified_documentation_required`).

El texto fijado dice, literalmente:

> «3. Las personas o entidades vinculadas, con objeto de justificar que las operaciones efectuadas se han
> valorado por su valor de mercado, deberán mantener a disposición de la Administración tributaria, de acuerdo
> con principios de proporcionalidad y suficiencia, **la documentación específica** que se establezca
> reglamentariamente.
>
> **Dicha documentación** tendrá un contenido simplificado en relación con las personas o entidades vinculadas
> cuyo importe neto de la cifra de negocios, definido en los términos establecidos en el artículo 101 de esta
> Ley, sea inferior a 45 millones de euros.
>
> En ningún caso, el contenido simplificado de la documentación resultará de aplicación a las siguientes
> operaciones: […]
>
> **La documentación específica no será exigible:** a) A las operaciones realizadas entre entidades que se
> integren en un mismo grupo de consolidación fiscal […] b) […] c) […] d) A las operaciones realizadas con la
> misma persona o entidad vinculada, siempre que el importe de la contraprestación del conjunto de operaciones
> no supere los 250.000 euros, de acuerdo con el valor de mercado.» (`:960`, `:962`, `:964`, `:976`)

**Decisión.** `specific_documentation_required` es la exigibilidad de la documentación del párrafo primero —el
objeto que el precepto llama «la documentación específica»— y vale **verdadero también cuando el contenido
exigido es el simplificado**. No es el complementario de `simplified_documentation_required`. El art. 18.3
tiene tres estados y no dos:

| Situación | `specific_documentation_required` | `simplified_documentation_required` |
| :--- | :---: | :---: |
| Un supuesto del párrafo cuarto («no será exigible») | falso | falso |
| Exigible con el contenido del párrafo segundo | **verdadero** | verdadero |
| Exigible con el contenido general (cifra de negocios ≥ 45 M €, o una de las cinco operaciones del párrafo tercero) | verdadero | falso |

**Fundamento.** Las tres razones son literales. (i) El párrafo primero **nombra la obligación**: «la
documentación específica que se establezca reglamentariamente», y «específica» es el adjetivo con el que ese
párrafo designa la documentación que él mismo impone; la oposición «específica / simplificada» **no aparece en
el texto**: el párrafo segundo no habla de otra documentación, habla de «un contenido simplificado» de «dicha
documentación». (ii) El párrafo segundo **no crea otra obligación ni exime de ninguna**: dice «**Dicha**
documentación tendrá un contenido simplificado», es decir, la misma documentación con menos contenido. (iii)
El único lugar donde la Ley dice que la documentación no se debe es el párrafo cuarto, encabezado por «La
documentación específica **no será exigible**»; el párrafo tercero no exime de documentar, sino que **niega el
contenido simplificado** («En ningún caso, el contenido simplificado de la documentación resultará de
aplicación»), de modo que una operación excluida sigue debiendo la documentación completa. La lectura
mutuamente excluyente tendría que sostener que la Ley reduce el contenido de algo que no se debe, que es
contradictorio.

**Consecuencias.** (a) Según el propio cierre del Oracle, las dos aserciones que retiró para no aseverar una
lectura no determinada eran exactamente las dos que daban rojo frente al módulo: el módulo devuelve `verdadero`
en los dos escenarios en que la documentación se debe con contenido simplificado, que son los dos únicos en que
las lecturas divergen. (b) El Oracle repone las dos aserciones con valor `verdadero`. (c) La `catala-metadata` del ticket fija el
significado en el comentario del `scope`, para que la duda no vuelva a nacer en el siguiente reintento.

### 1.2. La cifra de negocios de los 45 millones es la de «las personas o entidades vinculadas», y el llamador dice cuál

La duda (severidad `baja`, sin `needs_adr`) señala que el texto refiere el umbral a «las personas o entidades
vinculadas cuyo importe neto de la cifra de negocios … sea inferior a 45 millones de euros» (`:962`) y que la
spec recibe un solo `net_turnover_amount` sin decir de quién es.

**Decisión.** Es la cifra de la persona o entidad vinculada que documenta, que en el caso normal es el propio
declarante; si la entidad integra un grupo, el llamador aporta la consolidada. El art. 18.3 difiere al
reglamento («la documentación específica que se establezca reglamentariamente», `:960`) y el RIS (RD 634/2015)
**no está en `sources/`** (ADR 011 §9), así que la regla de qué cifra se toma cuando hay grupo no se puede
fijar aquí. Ninguna cifra del módulo cambia: el umbral entra como importe ya calificado, y el contrato se
escribe al lado del campo, como en el resto de las remisiones del ADR 011 §9.

### 1.3. Los dos requisitos cualitativos del art. 18.6 son precondiciones del llamador, y el scope se invoca socio a socio

La duda (severidad `media`) advierte de que la presunción del art. 18.6 exige tres cosas que la spec no recibe:
los «medios materiales y humanos adecuados» de la letra a), los criterios «por escrito» de la letra c) 1.º y la
aplicación socio a socio del último párrafo.

El texto:

> «a) Que más del 75 por ciento de los ingresos de la entidad procedan del ejercicio de actividades
> profesionales **y cuente con los medios materiales y humanos adecuados** para el desarrollo de la actividad.
> […] c) Que la cuantía de las retribuciones correspondientes a cada uno de los socios-profesionales cumplan
> los siguientes requisitos: 1.º Se determine en función de la contribución efectuada por estos a la buena
> marcha de la entidad, **siendo necesario que consten por escrito los criterios** cualitativos y/o
> cuantitativos aplicables. […]» (`:1008`, `:1014`)

> «El incumplimiento del requisito establecido en este número 2.º en relación con alguno de los
> socios-profesionales, no impedirá la aplicación de lo previsto en este apartado a los restantes
> socios-profesionales.» (`:1018`)

**Decisión.** Los dos requisitos **cualitativos** —los medios de la letra a) y los criterios por escrito de la
letra c) 1.º— son **precondiciones del llamador** (ADR 003 §4.4): quien invoca el `scope` afirma que concurren,
y `market_value_presumption_applicable` publica el resultado de los tres requisitos **cuantitativos** (el 75 por
ciento de los ingresos, el 75 por ciento del resultado previo y 1,5 veces el salario medio o 5 veces el IPREM).
No se añaden entradas: no son importes, no cambian ninguna cifra de los dieciséis escenarios y ampliar la
interfaz obligaría a relanzar Coder y Oracle por un dato que el módulo no usa para calcular nada. El último
párrafo no necesita campo: el `scope` ya es de un socio —recibe `partner_remuneration_amount`— y el llamador lo
invoca una vez por socio, que es lo que significa «no impedirá la aplicación … a los restantes».

### 1.4. El art. 17.6 con el 17.10 dentro del scope; el 17.7 y la prima de emisión fuera

La duda (severidad `media`) señala que el comentario congelado del `scope` dice «art. 17.6, 17.7 y 17.10» y que
su única entrada de hecho es `capital_reduction_returns_contributions`, de modo que la distribución de
beneficios del art. 17.7 y la prima de emisión del párrafo segundo del art. 17.6 no son expresables.

**Decisión.** El `scope` modela el **párrafo primero del art. 17.6 con la exclusión del art. 17.10**:

> «6. En la reducción de capital con devolución de aportaciones se integrará en la base imponible de los socios
> **el exceso** del valor de mercado de los elementos recibidos sobre el valor fiscal de la participación.»
> (`:910`)
>
> «10. La reducción de capital cuya finalidad sea diferente a la devolución de aportaciones **no determinará
> para los socios rentas, positivas o negativas**, integrables en la base imponible.» (`:926`)

Con `capital_reduction_returns_contributions` falso la renta es `$0.00`, que es la lectura del art. 17.10. El
art. 17.7 («En la distribución de beneficios se integrará en la base imponible de los socios el valor de mercado
de los elementos recibidos», `:920`) y la prima de emisión del párrafo segundo del art. 17.6 (`:912`) **quedan
fuera del `scope`**: ningún hecho de la interfaz los distingue de la reducción de aportaciones, y añadir una
entrada nueva para un régimen que el ticket no pidió reabriría los dos lados del cruce. El comentario de la
`catala-metadata` se corrige para no prometer lo que el `scope` no calcula. Los escenarios del Oracle esperan
`$0.00` cuando el booleano es falso, así que **la spec era la que inducía a error y el Oracle tiene razón en la
lectura**; no hay nada que corregir en su fichero.

### 1.5. Convenio de signo del art. 18.11: `agreed_value` es lo que la entidad paga al socio

La duda (severidad `media`) señala que el art. 18.11 habla de la diferencia «a favor del socio o partícipe» y
«a favor de la entidad» sin fijar convenio, y que la spec solo recibe `agreed_value` y `market_value`.

**Decisión.** `agreed_value` es la contraprestación que **la entidad paga al socio** en la operación vinculada y
`market_value` el valor de mercado de esa misma prestación; la diferencia es `agreed_value - market_value`.
Positiva → «a favor del socio o partícipe» (art. 18.11.a, `:1052`): la parte del porcentaje de participación es
«retribución de fondos propios para la entidad y … participación en beneficios para el socio» y el resto es
«utilidad percibida» para el socio. Negativa → «a favor de la entidad» (art. 18.11.b, `:1054`): la parte del
porcentaje es «aportación del socio o partícipe a los fondos propios» y el resto «renta para la entidad, y …
liberalidad para el socio o partícipe». El convenio es una elección de interfaz y no una lectura del precepto
—el precepto es simétrico—, pero hay que fijarlo porque la salida tiene cuatro importes y sin convenio el
signo de los cuatro es indeterminado. Se elige el que el Oracle ya asume en sus siete escenarios y el que el
módulo implementa: la operación se lee desde la entidad que declara.

### 1.6. El art. 17.5 integra la diferencia con signo; el art. 17.6 acota «el exceso» en `$0`

La duda (severidad `media`) pregunta si una integración en la base imponible puede ser negativa, dada la frase
del suelo `$0` de ADR 003 §4.1.

**Decisión.** **Sí, el art. 17.5 conserva el signo**: «la entidad transmitente integrará en su base imponible
**la diferencia** entre el valor de mercado de los elementos transmitidos y su valor fiscal» (`:902`). El
precepto integra una diferencia, no una deducción, y ADR 003 §4.1 acota en `$0` las **deducciones** y los
importes que la ley no permite negativos, no toda salida `money`. El contraste con el art. 17.6 es deliberado y
está en el texto: el 17.6 integra «el exceso» (`:910`), que por ser exceso no puede ser negativo, y por eso su
salida sí se acota en `$0.00`. Los dos casos del Oracle con `-$0.01` y `-$20,000.00` son correctos.

### 1.7. `net_financial_expenses` llega ya depurado de las letras g) y h) del art. 15 y del art. 15 bis

La duda (severidad `baja`) señala que el art. 16.1 define los gastos financieros netos «excluidos aquellos
gastos no deducibles a que se refieren las letras g) y h) del artículo 15 y el artículo 15 bis de esta ley»
(`:834`) y que la entrada no dice si el llamador ya aplicó la exclusión.

**Decisión.** Llega **ya depurada**. Son gastos no deducibles por su naturaleza y el art. 15 se modela en otro
ticket de la misma oleada (`Lis_non_deductible_expenses`, `W4-IS-03`); que este módulo los volviera a restar
sería una doble minoración del mismo importe. El contrato se escribe al lado del campo en la
`catala-metadata`. Nada cambia en la interfaz ni en ninguna cifra.

### 1.8. Qué cambia en `W4-IS-04` y qué no

| Declaración | Cambio | ¿Interfaz? |
| :--- | :--- | :--- |
| `LisRelatedPartyDocumentation` | Comentario que fija el significado de las dos salidas (§1.1) y de quién es la cifra de negocios (§1.2) | No |
| `LisCapitalReductionIncome` | Comentario corregido: art. 17.6 párrafo primero con el 17.10; el 17.7 y la prima de emisión fuera (§1.4) | No |
| `LisRelatedPartyProfessionalServices` | Comentario: precondiciones del llamador e invocación socio a socio (§1.3) | No |
| `LisRelatedPartyDifferenceAllocation` | Comentario: convenio de signo (§1.5) | No |
| `LisMarketValueIncome` | Comentario: la diferencia se integra con signo (§1.6) | No |
| `LisNetFinancialExpensesDeduction` | Comentario: la entrada llega depurada (§1.7) | No |

**Ningún puerto cambia de nombre, de tipo ni de número**: cada `scope` conserva sus mismos `input`,
`internal` y `output` con los mismos tipos, y lo único que cambia es el texto de los comentarios que fijan el
contrato. Por eso el Coder de `W4-IS-04` **no se relanza por la interfaz** —su módulo sigue tipando y sus tests
siguen valiendo—, y el Oracle solo tiene que **reponer las dos aserciones** de
`specific_documentation_required` que retiró, con valor `verdadero` (§1.1).

## Parte 2 — W4-IS-05: el cruce ciego del art. 26

### 2.0. Cómo se arbitró

El árbitro lee los dos lados, que es justo lo que ninguno de los dos puede hacer (`AGENTS.md` §5.2 limita al
Oracle, no al árbitro). Se han hecho tres cosas: (i) leer el módulo del Coder y los dos ficheros de tests con
sus cierres; (ii) recalcular los veintinueve escenarios del Oracle desde el texto fijado, uno a uno; (iii)
ejecutar la aritmética del módulo del Coder sobre las entradas de esos mismos veintinueve escenarios para
saber en qué casos discrepa y por qué, y contrastarlo con el cruce ciego de las dos ramas y con el intérprete.
El resultado está en la tabla de §2.6.

**La lectura que se fija**, en una sola pieza, con `prior_taxable_base` = base imponible previa a la reserva del
art. 25 y a la propia compensación, `days` = `tax_period_days`:

```
positive_base        = max($0, prior_taxable_base)                       # §2.1
quita_tranche        = min(positive_base, max($0, debt_waiver_income))   # §2.2
ordinary_base        = positive_base - quita_tranche
seventy_percent      = ordinary_base × 70 %, redondeado una sola vez     # §2.2
million              = $1,000,000 × min(1, max(0, days ÷ 365))            # ADR 011 §7
applicable_limit     = $0                              si concurre el art. 26.4
                       positive_base                   en el período de extinción (26.1, párrafo cuarto)
                       quita_tranche + max(seventy_percent, million)   si procede la limitación del 1.er párrafo
                       quita_tranche + million                          si solo la levanta el art. 26.3
applied_loss_offset  = max($0, min(total_pending, positive_base, applicable_limit))
```

### 2.1. El importe compensado nunca supera la base imponible previa positiva

> «1. Las bases imponibles negativas que hayan sido objeto de liquidación o autoliquidación podrán ser
> compensadas **con las rentas positivas de los períodos impositivos siguientes** con el límite del 70 por
> ciento de la base imponible previa a la aplicación de la reserva de capitalización establecida en el artículo
> 25 de esta Ley y a su compensación.» (`:1480`)

**Decisión.** El objeto de la compensación son las rentas positivas del período: `applied_loss_offset` no
puede exceder `max($0, prior_taxable_base)`. Con base previa `$0.00` o negativa no hay renta positiva con la que
compensar y el importe compensado es `$0.00`, aunque el «en todo caso … 1 millón de euros» del párrafo segundo
(`:1482`) valga un millón.

**Fundamento.** El párrafo segundo no crea renta: dice que «en todo caso, se podrán compensar … **bases
imponibles negativas** hasta el importe de 1 millón de euros», es decir, cuántas bases negativas entran, no
contra qué. La compensación se hace «con las rentas positivas», y una base imponible previa de `$0.00` o
`-$1,000.00` no lo es. La lectura contraria deja la base del período en negativa, y esa base negativa nace como
una base nueva que el propio art. 26 obligaría a compensar en los períodos siguientes: un bucle que el precepto
no puede haber querido, porque la compensación dejaría de reducir la tributación y pasaría a fabricar saldos.
ADR 011 §4 fija que el límite es el **mayor** de los dos importes y aquí se respeta: el máximo sigue siendo el
techo, pero el techo no puede exceder lo que hay que compensar.

**Casos del Oracle que esta regla decide:** `Zero_Prior_Base_Keeps_Bases_Pending` (`$0.00` de base, `$1,000,000.00`
pendientes → `$0.00`), `Negative_Prior_Base` (`-$1,000.00` → `$0.00` y las dos bases intactas) y
`Offset_Capped_At_Positive_Base` (`$500,000.00` de base con un techo de `$1,000,000.00` → `$500,000.00`).

### 2.2. Quitas y esperas: fuera del 70 por ciento, fuera del millón, y no consumen el millón

> «La limitación a la compensación de bases imponibles negativas no resultará de aplicación en el importe de las
> rentas correspondientes a quitas o esperas consecuencia de un acuerdo con los acreedores del contribuyente.
> Las bases imponibles negativas que sean objeto de compensación con dichas rentas **no se tendrán en
> consideración respecto del importe de 1 millón de euros** a que se refiere el párrafo anterior.» (`:1484`)

**Decisión.** El párrafo tercero tiene **dos frases y las dos obligan**, y el techo se compone de dos tramos:

1. **Tramo de quita.** El importe de las rentas de quita o espera se compensa **sin límite**: ni el 70 por
   ciento ni el millón le alcanzan. Se acota solo en la base previa positiva, porque una quita mayor que la base
   no puede compensar más renta de la que hay: `quita_tranche = min(positive_base, max($0, debt_waiver_income))`.
2. **Resto de la base.** Sobre `ordinary_base = positive_base - quita_tranche` se aplica el techo del apartado
   con su suelo: `max(70 % de ordinary_base, millón prorrateado)`. La segunda frase es la que impide restar la
   quita del millón: las bases que se compensan contra la quita **no se tienen en consideración respecto del
   importe de 1 millón de euros**, de modo que el millón queda **entero** para el tramo ordinario.

El techo aplicable es, por tanto, `quita_tranche + max(70 % de ordinary_base, millón)`, y después se acota por
la base previa (§2.1) y por el saldo pendiente. La lectura que **solo** resta la quita de la base sujeta —modelar
la primera frase e ignorar la segunda— deja el millón mermado por unas rentas que la Ley manda no computar:
compensa la quita, sí, pero con cargo al tramo ordinario, que es exactamente lo que la segunda frase prohíbe.

**Casos del Oracle que esta regla decide:** `Debt_Waiver_All_Base_Unlimited` (base `$2,000,000.00` íntegra de
quita → se compensan los `$2,000,000.00` de la base, no `$1,000,000.00`) y `Debt_Waiver_Bases_Do_Not_Consume_Million`
(`$1,000,000.00` de quita y `$200,000.00` de renta ordinaria → `1.000.000 + max(140.000, 1.000.000) = 2.000.000`,
acotado en la base previa de `$1,200,000.00`).

### 2.3. El art. 26.3 levanta solo el 70 por ciento; el millón y su prorrateo siguen rigiendo

> «3. **El límite establecido en el primer párrafo del apartado 1** de este artículo no resultará de aplicación
> en el caso de entidades de nueva creación a que se refiere el artículo 29.1 de esta Ley, en los 3 primeros
> períodos impositivos en que se genere una base imponible positiva previa a su compensación.» (`:1490`)

**Decisión.** La exención alcanza **solo** al párrafo primero —el 70 por ciento—. El millón del párrafo segundo
sigue rigiendo y el art. 26.2 lo trata como el límite que prorratea («en los términos establecidos en el
segundo párrafo del apartado anterior», `:1488`). En los tres primeros períodos con base positiva de una
entidad de nueva creación el techo es el **millón prorrateado**, no el saldo pendiente. El contraste con el
párrafo cuarto del art. 26.1 lo confirma: ese dice «**El límite previsto en este apartado**», sin «primer
párrafo», y por eso el período de extinción sí levanta los dos.

**Aquí las dos partes tienen razón y no hay nada que corregir en ninguna**: el Oracle lo asevera así
(`New_Entity_First_Positive_Period`, `New_Entity_Third_Positive_Period` → `$1,000,000.00`) y el módulo del Coder
lo implementa así (`offset_limit_applies` falso y techo = millón). La duda D-2 del Oracle y la cuarta duda del
Coder se cierran con esta frase.

### 2.4. La forma de `remaining_negative_bases`: una entrada por elemento, en el orden de entrada, con el saldo acotado en `$0.00`

La duda D-4 del Oracle (severidad `alta`) es la que la verificación ciega señaló como la de más peso: la spec no
dice si un ejercicio cuyo saldo queda a cero sigue en la lista ni si el orden es el de entrada o el de
generación, y el ADR 011 §5 solo dice «el saldo por año».

**Decisión.**

1. **Una entrada por cada elemento de `pending_negative_bases`, en el mismo orden de entrada.** La salida es el
   mapa posicional de la entrada, no una lista depurada.
2. **El saldo de cada entrada se acota en `$0.00`**: un ejercicio consumido del todo aparece con `$0.00`, no
   desaparece.
3. **La compensación se imputa por año de generación, del más antiguo al más reciente** (ADR 011 §5), y dentro
   de un mismo año, en el orden de la lista. El importe compensado se descuenta **una sola vez**.

**Fundamento.** (i) El art. 26.5 obliga al contribuyente a «acreditar las bases imponibles negativas **cuya
compensación pretenda**» (`:1508`): el saldo por año es la magnitud que se acredita, y un año agotado tiene que
seguir visible para poder documentar que se consumió y no que no se declaró. (ii) Una lista que se acorta según
el importe compensado hace que la forma de la salida dependa del resultado, que es lo que el llamador necesita
leer para arrastrar el saldo al período siguiente. (iii) Fijar el orden de entrada evita que el llamador tenga
que reordenar una lista que él mismo construyó; el FIFO lo decide `generation_tax_year`, no la posición.

**Por qué esto cierra la duda y no reabre el cruce.** El saldo que el fichero del Oracle asevera en sus casos
—«pendiente menos compensado» del único año de la lista— coincide con esta regla, y es lo que el módulo
devuelve. La divergencia que la verificación ciega atribuyó a esta salida en quince casos **no se reproduce**
con el fichero del Oracle en su revisión `35661820`: donde el ejercicio queda a cero, ese fichero ya no asevera
nada (lo dice su propio §13). Las quince aserciones no eran quince resultados distintos, eran la misma pregunta
sin respuesta en la spec, y aquí queda respondida.

### 2.5. `offset_limit_applies` publica solo la procedencia del límite del primer párrafo

**Decisión.** Vale `falso` en los dos supuestos en que la limitación no procede —el período de extinción
(art. 26.1, párrafo cuarto) y los tres primeros períodos con base positiva de una entidad de nueva creación
(art. 26.3)— y `verdadero` en el resto, incluidos los casos en que el pendiente ya cabe bajo el techo. No
publica si el techo llegó a recortar: eso se lee en `applied_loss_offset`. Es la única lectura que no obliga a
inventar un tercer valor para «no se aplica» frente a «no llega a recortar», distinción que ni el texto ni la
interfaz pueden expresar. El Oracle ya no asevera esta salida donde el régimen es ambiguo, y hace bien; con
esta regla puede aseverarla también en el período de extinción (`falso`) y en los tres períodos del art. 26.3
(`falso`).

### 2.6. Tabla del cruce: qué caso falla, quién tiene razón y qué hay que corregir

El recálculo del árbitro sobre los veintinueve escenarios del Oracle, ejecutando la aritmética del módulo del
Coder contra las entradas de cada caso, da **cinco escenarios en rojo y veinticuatro en verde**. Los cinco se
reparten en los dos ejes de §2.1 y §2.2, y en los cinco **el Oracle tiene razón**:

| # | Caso del Oracle | Módulo | Oracle | Quién tiene razón | Cita | Corrección necesaria |
| :--- | :--- | ---: | ---: | :--- | :--- | :--- |
| 1 | `Zero_Prior_Base_Keeps_Bases_Pending` | 1.000.000,00 | **0,00** | Oracle | art. 26.1: «compensadas **con las rentas positivas**» (`:1480`) | Coder: acotar el techo por la base previa positiva (§2.1) |
| 2 | `Negative_Prior_Base` | 1.000.000,00 | **0,00** | Oracle | ídem; una base negativa no es renta positiva | Coder: ídem; las dos bases quedan intactas |
| 3 | `Offset_Capped_At_Positive_Base` | 1.000.000,00 | **500.000,00** | Oracle | ídem: no hay más renta positiva que la base previa | Coder: ídem |
| 4 | `Debt_Waiver_All_Base_Unlimited` | 1.000.000,00 | **2.000.000,00** | Oracle | art. 26.1, párrafo tercero, primera frase (`:1484`) | Coder: sumar el tramo de quita al techo (§2.2) |
| 5 | `Debt_Waiver_Bases_Do_Not_Consume_Million` | 1.000.000,00 | **1.200.000,00** | Oracle | art. 26.1, párrafo tercero, **segunda** frase (`:1484`) | Coder: no descontar la quita del tramo ordinario (§2.2) |
| — | Los otros 24 | = | = | los dos | — | ninguna |

Y dos matices de la tabla, que el recuento de la verificación ciega no separaba:

- **El recuento: los 18 fallidos son 5 divergencias y 13 artefactos del aborto.** El cruce ciego
  (`python3 scripts/cross_check_wave2.py W4-IS-05 --coder-branch wave-2c/W4-IS-05/coder --oracle-branch
  wave-2c/W4-IS-05/oracle --json`) informa de **18 fallidos de 29 en los tres backends** (`ocaml`, `python`,
  `c`) y de **una sola aserción fallida**, siempre la misma: `src/lis/tests/test_lis_loss_offset_oracle.catala_en.md:669`
  —la de `Zero_Prior_Base_Keeps_Bases_Pending`, que es el escenario duodécimo del fichero—. No son dieciocho
  divergencias: los tres backends compilados **abortan el fichero en la primera aserción que falla** y los
  escenarios que quedan detrás se cuentan como fallidos sin haberse ejecutado; es el mismo artefacto que
  documentó el Oracle de `W2-AS-09` («30 fallidos de 58» con un solo fallo real). La prueba está en las dos
  cifras del propio informe: **pasan once**, y los once primeros escenarios del fichero son justo los que este
  ADR da por buenos, de modo que el duodécimo es el primero que falla. Ejecutado en el mismo cruce con
  `clerk test --backend interpret`, que no aborta, el fichero da **Interpreted 5 · 24 · 29 · 82 %**: los cinco
  escenarios de la tabla, ni uno más. Los trece que el aborto convierte en «fallidos» eran, en realidad, el
  mismo caso sin ejecutar. Por eso el reparto que la revisión del Oracle hizo de los 18 —«quince de
  `remaining_negative_bases` y tres del recorte»— no se sostiene: los quince no existen como divergencia, el
  saldo aseverado es el que el módulo devuelve y lo que no estaba fijado era la forma de la salida en el
  ejercicio agotado, que fija §2.4. Las aserciones del intérprete, con el valor del módulo a la izquierda y el
  del Oracle a la derecha: `$1,000,000.00 ≠ $0.00` (`:669`), `$1,000,000.00 ≠ $0.00` (`:734`), `$1,000,000.00 ≠
  $2,000,000.00` (`:1148`), `$1,000,000.00 ≠ $1,200,000.00` (`:1178`) y `$1,000,000.00 ≠ $500,000.00` con el
  saldo `$1,000,000.00 ≠ $1,500,000.00` (`:1263` y `:1264`).
- **Un defecto que ninguna de las dos partes probó.** La imputación por año que el módulo hace atribuye a cada
  elemento el mismo «ya aplicado en años anteriores»; si el llamador entrega **dos bases del mismo ejercicio** y
  la compensación es **parcial**, el importe compensado se descuenta dos veces sobre ese año y el saldo total
  sale corto (con `[2020: $400,000.00; 2020: $400,000.00]` y `$400,000.00` compensados, el saldo correcto es
  `$400,000.00` y el módulo devuelve `$0.00`). Con compensación total el error no se ve, y por eso el test del
  Coder con dos bases del mismo ejercicio pasa. §2.4.3 lo fija: el importe compensado se descuenta **una sola
  vez**.

### 2.7. Qué cambia en `W4-IS-05` y qué no

| Declaración | Cambio | ¿Interfaz? |
| :--- | :--- | :--- |
| `LisLossOffset` | Comentario que fija el recorte por la base previa (§2.1), los dos tramos de la quita (§2.2), el alcance del art. 26.3 (§2.3), la forma de `remaining_negative_bases` (§2.4) y el significado de `offset_limit_applies` (§2.5) | No |
| `LisNegativeBaseCarryforward` | Sin cambios | No |

**Ningún puerto cambia.** El Coder corrige la aritmética de una `definition` y de dos `let` internos; el Oracle
no mueve ninguna cifra, porque **las veintinueve son correctas**. El Coder tiene que corregir además **dos
esperados de su propio fichero de tests**, que hoy fijan el comportamiento equivocado:
`Test_Lis_Loss_Offset_Base_Previa_Cero` y `Test_Lis_Loss_Offset_Quitas_Y_Esperas_Fuera_De_La_Base_Sujeta` (§2.2),
y revisar los que dependen del saldo de un año agotado.

## Dudas del mismo lote que este ADR no reabre

- **`W4-IS-04`, art. 18.4 y 18.5 (métodos de valoración)** y **18.1 y 18.2 (definición de vinculación)**: fuera
  del alcance por ADR 011 §10. El valor de mercado entra como dato y la vinculación también.
- **`W4-IS-04`, art. 18.12 a 18.14**: comprobación, infracciones y eficacia en otros impuestos. Fuera por
  ADR 011 §10 y por razón de la materia (LGT).
- **`W4-IS-05`, art. 26.4.c) 2.º y c) 4.º** (actividad diferente o adicional con cifra de negocios superior al 50
  por ciento, y baja en el índice de entidades): el Coder propone añadir dos entradas. **No se añaden**: son
  hechos del llamador que el art. 26.4 declara concurrentes y ninguno es un importe; su prueba se documenta en
  el fichero del Oracle y quien invoca el `scope` la califica, como los del 25 por ciento y los 3 meses. Queda
  escrito aquí para que no se reabra por tercera vez.
- **`W4-IS-05`, cota superior de `tax_period_days`** (duda `baja` del Oracle): el art. 26.2 prorratea períodos
  «de duración inferior al año» y el art. 27 impide que el período pase de doce meses, así que el millón no se
  acota al millón entero en el módulo. Sin cambio.

## Consecuencias

1. **Recongelación de dos tickets.** `docs/wave4_backlog/sociedades.json` actualiza la `catala_metadata` de dos
   tickets y su huella, y la unión de los ocho en `planner_freeze`:

   | Objeto | Huella anterior | Huella nueva |
   | :--- | :--- | :--- |
   | `W4-IS-04` (`Lis_related_party_transactions`) | `206f9c2e7775b169aa21dc5a3f3f6f6ef26867c5d875da6c1deabf669ac43324` | `637171cfdf9377887f937089e8e6e33fcf9c1218c124d8112bcfe3ef5b60a0d4` |
   | `W4-IS-05` (`Lis_loss_offset`) | `203586b7ed5241dab9b32061f572686908cdbbb8bc2fee4829665ff65777e7a9` | `9c9f53f85f94c9f3e683232813b83feaf2bf5f6434657a39fba23e43d984276f` |
   | `planner_freeze.catala_metadata` (unión de los ocho) | `64dcccf73893f33467c756abe44d2a48199f8457e4871dd2b488c68b46267b61` | `ff91ea38349a7b0c287a18004766cac089af0e4a67242a4ba380ce229b09e4f9` |

   `frozen_at` sigue en `2026-12-12`. Los otros seis tickets no cambian: sus módulos están en implementación y
   ni su interfaz ni su huella se tocan.
2. **Notas y redondeos.** Las `notes` de `W4-IS-04` fijan el significado de las dos salidas del art. 18.3, de
   quién es la cifra de negocios, las precondiciones del art. 18.6, el convenio de signo del art. 18.11, el
   signo del art. 17.5, el alcance del art. 17.6 y la depuración de `net_financial_expenses`. Las de `W4-IS-05`
   fijan el recorte por la base previa, los dos tramos de la quita, el alcance del art. 26.3 y la forma de
   `remaining_negative_bases`, y sus `rounding_notes` añaden que el techo del art. 26 no introduce redondeos
   nuevos.
3. **La metadata nueva tipa.** El bloque de cada ticket y la unión de los ocho se han pasado por
   `LD_LIBRARY_PATH= nix develop --command catala typecheck -I src/core` (Catala 1.3.2) desde la raíz del repo,
   como ficheros temporales fuera del repo (`/tmp/p025/`), con `> Module Lis_scratch` (y `Lis_scratch_union`
   para la unión), `> Using Fiscal_types` y, en la unión, `> Using Fiscal_math`, y el bloque dentro de una valla
   ```` ```catala-metadata ````. Los tres terminan en «Typechecking successful!». La comprobación no es un verde
   en vacío: el mismo comando con un tipo inventado (`content moneda_inventada`) falla con «Unknown built-in
   type».
4. **A quién se relanza.** `W4-IS-04`: solo el Oracle, para reponer dos aserciones (§1.8); el Coder no se toca.
   `W4-IS-05`: el Coder, para corregir el techo (§2.1 y §2.2) y dos esperados de sus tests; el Oracle **no
   cambia ninguna cifra** y puede aseverar además `offset_limit_applies` donde antes no lo hacía (§2.5).
5. **`src/` no se toca desde el Planner.** El esqueleto de cada módulo conserva la metadata anterior dentro de
   su valla hasta que el Coder pegue la nueva; `scripts/check_repo.py` no compara esos ficheros con el
   fragmento, así que la tanda no se rompe por el desfase y la huella nueva es la que viaja en su prompt.
6. **`sources/` no se toca:** ninguna redacción nueva y ninguna instantánea histórica; `MANIFEST.json` sigue
   igual. El RIS sigue sin fijar, y por eso §1.2 y §1.3 dejan el dato en el llamador.
7. **Glosario.** No hay constructores ni entradas nuevas: `docs/glossary_proposals/W4-IS.md` no cambia.
8. **Riesgo asumido.** §1.1, §1.5, §1.6, §2.1, §2.2 y §2.4 son lecturas y no texto literal, aunque la de §1.1 y
   la de §2.1 se apoyan en frases del precepto que no admiten la contraria sin contradicción. Si el Manual
   práctico del Impuesto sobre Sociedades o una consulta vinculante fijan otro criterio —en particular sobre el
   reparto del techo entre el tramo de quita y el ordinario (§2.2) y sobre la forma de la lista del saldo
   (§2.4)—, se enmienda este ADR y se recongelan los dos tickets.
