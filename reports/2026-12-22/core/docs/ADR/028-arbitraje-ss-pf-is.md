# ADR-028: Arbitraje de la Oleada 4 — el suelo `$0` fuera de las deducciones en cuota, la base fija del alta de oficio del RETA y el reparto de la letra i) del art. 15

- **Fecha:** 2026-12-13
- **Estado:** Aceptado (el Planner de la Oleada 4 actúa como árbitro; cierra las dudas con `needs_adr`
  o de severidad `alta` de **ocho** cierres de la oleada —`W4-SS-02:auditor`, `W4-SS-03:auditor`,
  `W4-SS-04:oracle`, `W4-PF-02:auditor`, `W4-PF-03:oracle`, `W4-PF-06:coder`, `W4-PF-06:oracle` y
  `W4-IS-03:auditor`— y con ellas las treinta dudas que esos cierres dejan abiertas)
- **Ámbito:** LGSS 8/2015 arts. 19.4, 145.1, 146.3, 147.2.e) y 308.1; RIRPF 439/2007 arts. 95.1, 100,
  102 y 103; LIS 27/2014 art. 15, letras e), i) y l). Enmienda la congelación de `Ss_contribution_quota`
  (`W4-SS-02`), `Ss_reta_computable_income` (`W4-SS-03`), `Ss_reta_contribution` (`W4-SS-04`),
  `Pf_urban_lease_withholding` (`W4-PF-02`), `Pf_professional_activity_withholding` (`W4-PF-03`),
  `Pf_payments_in_kind_on_account` (`W4-PF-06`) y `Lis_non_deductible_expenses` (`W4-IS-03`), no la de
  los otros veintidós tickets de la oleada
- **Fuentes:**
  - LGSS (`legalize-es`) fijada en `sources/MANIFEST.json` como `LGSS_8_2015`: `BOE-A-2015-11724`,
    commit `0ad8e3af910bb20bcf78c74380661288b1ebd12b`, SHA-256
    `c2068c7751f7ed2fd03ea2b52a40e5d8fdf961f9a785dca56175b5f2d30b6c04`, 1.468.908 bytes. Todas las
    citas están comprobadas contra `sources/lgss_8_2015/2026/BOE-A-2015-11724.md` y se dan por línea
    (`:NNNN`).
  - LIS 27/2014 fijada como `LIS_27_2014`: `BOE-A-2014-12328`, commit
    `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`, SHA-256
    `6c1ea52f09b6b3806f44d1b93253add103d9fa161d2a67f77d51b696bb9e17ba`,
    `sources/lis_27_2014/2026/BOE-A-2014-12328.md`.
  - RIRPF 439/2007 fijado como `RIRPF_439_2007`: `BOE-A-2007-6820`, commit
    `d21982c4b567d6ec3694c18ed93c3e5fbf1ad76d`, SHA-256
    `475b41ff1678c27a334e833ac2afcb607addb961c059aa5b2d6eb177bd3b48d6`,
    `sources/lirpf_35_2006/2026/BOE-A-2007-6820.md`.
  - LIRPF 35/2006 fijada como `LIRPF_35_2006` (commit `688dc2066620…`, SHA-256 `37c43499c50d…`) y su
    instantánea `LIRPF_35_2006_PRE2027_A`
    (`sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md`, commit
    `dd330ae0614f9cf0baed9f67923437b00efbd706`), que es la que fija el `source_lines` del art. 101.8 en
    `W4-PF-02` y la del art. 101.5.a) en `W4-PF-03`. Se citan solo para el contraste de la reducción de
    Ceuta y Melilla y para la cláusula de no negatividad que **no** existe en los preceptos arbitrados.
  - `docs/ADR/003-convenciones-de-modelado.md`: `money` frente a `decimal` y redondeo único (§3), suelo
    de las deducciones y precondiciones del llamador (§4.1 y §4.4), conservación del signo.
  - `docs/ADR/017-dudas-planner-pagos-a-cuenta.md`: el tipo del art. 95.1 y la reducción del 60 por
    ciento de Ceuta y Melilla (§5 y §6).
  - `docs/ADR/023-dudas-oracle-sociedades.md`: el precedente de método y, en particular, §2 (un sumando
    de base conserva su signo), §2.4 (la frase de la chuleta que se leía sobre una base) y §1.2 (un
    `internal … content money` entre dos operaciones redondea dos veces).
  - `docs/ADR/025-arbitraje-sociedades-is04-is05.md`: forma y método —decisión desde el BOE, cierre del
    rol leído sin abrir el código del otro lado cuando la duda es del Oracle, recongelación solo de los
    tickets afectados y tabla de veredictos—.
  - Los ocho cierres escalados (`docs/ticket_reports/<ticket>__<rol>.json` en la rama de cada rol) y el
    cruce ciego de las dos ramas con tests (`W4-SS-04` y `W4-PF-03`), más el intérprete de Catala 1.3.2
    sobre las ramas fusionadas (`clerk test --backend interpret`), que es el único backend que no aborta
    el fichero en la primera aserción fallida.

## Contexto

Ocho cierres de la Oleada 4 quedaron bloqueados por la misma puerta de `AGENTS.md` §5.6: una duda con
`needs_adr`, o de severidad `alta`, impide cerrar la tanda. Leídas juntas, las **treinta** dudas de los
ocho cierres son **cinco preguntas**, y la primera, la tercera y la cuarta ya estaban decididas en un ADR
anterior: se volvieron a abrir porque la chuleta de reglas duras que reciben el Coder y el Oracle seguía
admitiendo dos lecturas.

| Pregunta | Tickets | Dudas | Se decide en |
| :--- | :--- | ---: | :--- |
| ¿Dónde cabe el suelo `$0`? ¿Se extiende a una base, a una cuota o a una cotización? | SS-02, PF-02, PF-03, PF-06 | 4 | §0 |
| ¿El alta de oficio del RETA fija la base o la acota por abajo? | SS-04 | 4 | §3 |
| ¿Cómo se reparte la letra i) del art. 15 entre los dos `scope` del ticket? | IS-03 | 2 | §7.1, §7.2 |
| ¿Qué magnitud es intermedia y por tanto se arrastra en `decimal`? | PF-06 | 1 | §6.1 |
| Contratos de entrada, numeración de párrafos, citas de `sources/` y redondeos de un céntimo | los siete | 19 | §1 a §7 |

## Parte 0 — La regla transversal: el suelo `$0` es de la deducción en cuota, no de la base ni de la cuota

### 0.1. Lo que dicen las tres reglas vigentes

`ADR 003` §4.1:

> «**Bases e importes negativos: solo se acota a `$0` donde la ley lo dice.** […] **Fuera de esos casos
> el signo se conserva y se ve**: una pérdida patrimonial es un importe negativo y `Tax_bases_integration`
> decide con él […]. Cuando un *scope* acota, el comentario cita el precepto que lo manda. […] **Regla de
> las deducciones (Oleada 2, 2026-12-10):** toda deducción en cuota (estatal o autonómica) es una
> minoración y su importe nunca es negativo […]. No es una excepción a la conservación del signo de las
> bases (arts. 48.a y 50.3): **afecta a la deducción, no a la base.**»

`ADR 023` §2.1 y §2.2: un reparto de gasto entre parte deducible y no deducible **conserva el signo**; el
art. 14 LIS no contiene ninguna cláusula de no negatividad y la regla de las deducciones de ADR 003 §4.1
está limitada por su propio texto a la deducción **en cuota**.

La chuleta (`scripts/orchestrate_wave2.py`, `CHEATSHEET`) decía, antes de este ADR:

> «Suelo `$0` en toda deducción **en cuota** y en **cada sumando** por separado (ADR 003 §4.1); un gasto,
> una base o un sumando de la base negativos **conservan su signo** (ADR 023 §2).»

### 0.2. Decisión

El suelo `$0` se aplica **solo** en estos cuatro sitios, y en el último porque está declarado como
interpretación y no como mandato:

| Objeto | ¿Suelo `$0`? | Fundamento |
| :--- | :---: | :--- |
| Deducción **en cuota** (estatal o autonómica) y **cada uno de sus sumandos** | sí | ADR 003 §4.1: es una minoración de la cuota y su importe nunca es negativo |
| Base, base liquidable, gasto, rendimiento, **cuota**, aportación o **cotización**, y cada sumando suyo | **no** | ADR 003 §4.1 (solo donde la ley lo dice) y ADR 023 §2: el signo se conserva y se ve |
| Importe que una cláusula de no negatividad del propio precepto acota | sí | Arts. 20, 32.2.4.º, 50 y 64 LIRPF; **art. 85.1 RIRPF**: «sin que pueda resultar negativa como consecuencia de tal minoración» (`sources/lirpf_35_2006/2026/BOE-A-2007-6820.md:2605`, `:2611` y `:2615`, aplicado en `src/lirpf/2026/withholdings.catala_en.md:306-313`) |
| Excepciones interpretativas ya registradas (art. 92.3 LIRPF y art. 38.2.a) LIRPF) | sí | ADR 003 §4.1 las declara como tales: se acotan «porque el resultado negativo no tiene encaje legal, no porque el texto lo diga» |

**La contradicción con ADR 003 §4.1 es aparente y aquí se resuelve por escrito.** No hay dos reglas
enfrentadas: hay una regla con dos oraciones y una chuleta que se leía sin la primera. §4.1 empieza
diciendo «solo se acota a `$0` donde la ley lo dice» y su regla de las deducciones se autolimita a «toda
deducción **en cuota**», con la precisión de que «afecta a la deducción, no a la base». Lo que la chuleta
añadía —«y en **cada sumando** por separado»— solo puede leerse como *cada sumando de esa deducción*:
leído sobre una base o sobre una cuota, dice lo contrario de la regla que resume. Una cotización no es una
deducción en cuota sino la deuda contraria —el art. 145.1 LGSS dice que «el tipo de cotización tendrá
carácter único […]» y que se aplica **sobre** la base (`sources/lgss_8_2015/2026/BOE-A-2015-11724.md:2513`),
de modo que la cuota es el producto y no una minoración—, y lo mismo una base de retención (arts. 95.1 y
100 RIRPF) o un gasto de la base del Impuesto sobre Sociedades (art. 10.3 LIS).

**La chuleta se corrige** para que la duda no vuelva a nacer: pasa a decir «Suelo `$0` en toda deducción
**en cuota** (estatal o autonómica) y en **cada sumando de esa deducción**, y solo donde el precepto lo
dice: un gasto, una base, una cuota, una cotización y cada sumando suyo **conservan su signo**», y la
lista de redondeos que recibe el Auditor dice «cada sumando de una **deducción en cuota** […] que no se
extiende a bases, gastos, cuotas ni cotizaciones». Es el mismo movimiento que hizo ADR 023 §2.4 con la
redacción anterior.

### 0.3. Qué NO cambia con esta regla

No se toca ninguna deducción en cuota ya modelada, ni las dos excepciones interpretativas registradas, ni
la acotación del art. 20 LIRPF: el suelo donde el texto lo manda sigue donde estaba. Lo único que cambia
es que **deja de aplicarse** en los sitios donde lo aplicó un módulo por analogía, y esos sitios son los
tickets `W4-SS-02`, `W4-PF-02` y `W4-PF-03` de este lote (`W4-PF-06` no acota, pero su caso de base
negativa se decide con la misma regla).

## Parte 1 — W4-SS-02 (`Ss_contribution_quota`, arts. 145 y 146 LGSS): tres dudas del Auditor

### 1.1. La base del Fondo de Garantía Salarial y de formación profesional es la de AT y EP por el párrafo **tercero** del art. 19.4, y el módulo cita el segundo

**La duda (severidad `alta`, sin `needs_adr`).** La nota 2 y el comentario de la línea 133 del módulo
extienden la base de accidentes de trabajo y enfermedades profesionales a las demás contingencias citando
el art. 19.4, «párrafos primero y segundo», y transcriben solo los dos primeros. El segundo alcanza
únicamente al desempleo:

> «4. Sin perjuicio de lo indicado en el apartado 1, […] Las primas correspondientes tendrán a todos los
> efectos la condición de cuotas de la Seguridad Social.
>
> **La base de cotización para la contingencia de desempleo**, en todos los regímenes de la Seguridad
> Social que tengan cubierta la misma, **será la correspondiente a las contingencias de accidentes de
> trabajo y enfermedades profesionales.**
>
> **De igual modo, la base de cotización para determinar las aportaciones al Fondo de Garantía Salarial y
> para formación profesional**, en todos los regímenes de la Seguridad Social en los que exista la
> obligación de efectuarlas, **será la correspondiente a las contingencias de accidentes de trabajo y
> enfermedades profesionales.**» (`:379`, `:381`, `:383`)

**Decisión.** La regla que el módulo aplica es la del **párrafo tercero** (`:383`), que es la que nombra al
Fondo de Garantía Salarial y a formación profesional; el párrafo segundo solo habla del desempleo. El
`source_lines` del ticket ya fija `:383` (`tarifa_de_primas_art_19_4`), así que el defecto está en la
transcripción y en la cita, no en la congelación: hay que transcribir el párrafo tercero y corregir las
notas 2 y 3, el comentario de la línea 133 y el comentario del test que marca
`applies_to_overtime_remuneration: true` en esas dos contingencias. **El resultado aritmético no cambia**
—las dos contingencias sí llevan las horas extraordinarias en su base (art. 147.2.e), `:2559`)—, y por eso
el Auditor tiene razón en el defecto y no hay ninguna cifra del módulo que se mueva.

**Quién tenía razón.** El **Auditor**, en la cita y en la transcripción; y **ninguno** en cuanto a las
cifras, porque con el párrafo tercero los dos casos `Test_Ss_Quota_Full_Rates_*` valen lo mismo (4,60 y
13,80 con 300 de horas extraordinarias).

### 1.2. Una cotización no se acota en `$0`: fuera los dos `Money.max` de las aportaciones

**La duda (severidad `alta`, `needs_adr: true`).** El módulo envuelve cada sumando de la aportación
empresarial y de la del trabajador en `Money.max of $0, (…)` y lo justifica con ADR 003 §4.1. El Auditor
objeta que §4.1 solo autoriza acotar donde la ley lo dice, que su regla del suelo es de «toda deducción en
cuota» y que una cotización no es una deducción; los arts. 145 y 146 no dicen en ningún momento que la
cuota no pueda resultar negativa. Añade una incoherencia: la base negativa se neutraliza pero la hora
extraordinaria negativa **sí** minora la base de AT y EP, de modo que el mismo dato fuera de dominio recibe
dos tratos.

**Decisión.** Se retiran los dos suelos. `employer_contribution` y `employee_contribution` son la suma
exacta de los productos por contingencia, con el signo que resulte, y `total_contribution` su suma. El
precepto que gobierna el cálculo es el art. 145.1 —«El tipo de cotización tendrá carácter único para todo
el ámbito de protección de este Régimen General. Su establecimiento y su distribución, para determinar las
aportaciones respectivas del empresario y trabajador obligados a cotizar, se efectuarán en la
correspondiente Ley de Presupuestos Generales del Estado.» (`:2513`)— y el art. 146.3, que solo habla de la
cuantía de los tipos (`:2523`): **ninguno contiene cláusula de no negatividad**. Es el caso simétrico del
art. 85.1 RIRPF, que sí la contiene y por eso el módulo de retenciones sí acota
(`withholdings.catala_en.md:306-313`): el contraste prueba que el legislador escribe la cláusula cuando la
quiere, y que donde no la escribe no se puede suplir (§0.2).

**Fundamento de la coherencia que pedía el Auditor.** Con los suelos fuera, las dos entradas negativas
reciben el mismo trato: la base negativa resta de su cuota y la hora extraordinaria negativa resta de la
base de AT y EP. Un dato fuera de dominio sigue siendo un dato fuera de dominio, y ADR 003 §4.4 dice que
«el *scope* no lo corrige ni inventa un resultado»: quien llama responde de que la base y las horas estén
en su dominio. La consecuencia es la que el propio test del Oracle ya declaraba: el módulo **no fija** qué
devuelve un caso con importes negativos, y por eso su fichero no lo asevera
(`test_ss_contribution_quota_oracle.catala_en.md:511`).

**Quién tenía razón.** El **Auditor**. El módulo se corrige (dos `Money.max` que desaparecen) y sus dos
tests de frontera negativa (`Test_Ss_Quota_Negative_Inputs` y
`Test_Ss_Quota_Negative_Overtime_Positive_Base`) pasan a esperar los importes con signo.

### 1.3. `adjusted_rate` publica el máximo legal del art. 146.3, y el ajuste concedido lo fija el reglamento

**La duda (severidad `media`, `needs_adr: true`).** El módulo fija `consequence equals -0.10`, `0.10` y
`0.20`, es decir, aplica siempre el tope. El texto dice «**podrá** reducirse», «**podrá** aumentarse» y «no
podrán exceder del 10 por ciento […] si bien el aumento podrá llegar hasta un 20 por ciento en caso de
reiterado incumplimiento» (`:2523`): acota un máximo, no ordena aplicarlo, y el ajuste efectivamente
concedido —si es que se concede— lo fija el desarrollo reglamentario, que no está en `sources/`.

**Decisión.** Se mantiene la aritmética y **se fija el significado de la salida**: `adjusted_rate` es el
**tipo máximo que el art. 146.3 permite** dadas las circunstancias, no el tipo que la empresa va a aplicar.
El ajuste concedido entra por `tariff_rate` —el llamador que lo conozca entrega el tipo ya ajustado y deja
los tres booleanos en `false`, con lo que `adjusted_rate` devuelve exactamente `tariff_rate`—. No se añade
ninguna entrada: un `input` con el ajuste concedido dejaría los tres booleanos inertes y volvería el módulo
una multiplicación, y renombrar la salida a `maximum_adjusted_rate` obligaría a relanzar los dos lados por
un nombre. La `catala-metadata` pasa a decirlo en el comentario del `scope`.

**Quién tenía razón.** Los **dos**: el Auditor en que el módulo no puede publicar como aplicado lo que solo
es un tope, y el Coder en que la única magnitud que el precepto deja calcular es el tope.

## Parte 2 — W4-SS-03 (`Ss_reta_computable_income`, art. 308.1.c) regla 1.ª): cinco dudas del Auditor

### 2.1. El párrafo de las entidades en atribución de rentas entra en el ticket, y su regla no lleva el incremento de las cuotas

**La duda (severidad `alta`, `needs_adr: true`).** El párrafo quinto de la regla 1.ª está copiado en el
módulo pero no se modela ni se declara fuera de alcance, y su regla no es la general:

> «Para las actividades económicas que determinen el rendimiento neto por el método de estimación directa,
> el rendimiento computable será el rendimiento neto, **incrementado en el importe de las cuotas de la
> Seguridad Social y aportaciones a mutualidades alternativas del titular de la actividad**.» (`:5657`)
>
> «Para los rendimientos de actividades económicas imputados al contribuyente **por entidades en atribución
> de rentas**, el rendimiento computable imputado a la persona trabajadora por cuenta propia o autónoma
> será, para el método de estimación directa, **el rendimiento neto** y, para el método de estimación
> objetiva, en el caso de actividades agrícolas, forestales y ganaderas, el rendimiento neto minorado, y el
> rendimiento neto previo en el resto de los supuestos.» (`:5661`)

**Decisión.** El supuesto **entra en este ticket** y se distingue con una entrada nueva,
`income_imputed_by_entity_in_income_attribution content boolean` en `SsRetaComputableIncome`, que en
estimación directa suprime el incremento de las cuotas y en estimación objetiva no cambia nada —allí el
párrafo quinto repite la regla del párrafo cuarto—. No es una decisión de estilo: el quinto de los dos
párrafos mide lo mismo con una palabra de menos, y «el rendimiento neto» sin incremento es deliberado,
porque las cuotas que se suman son las del titular de la actividad y la que se ejerce a través de una
entidad no lo es. Sin la entrada, un comunero o un socio de una entidad en atribución de rentas obtiene un
rendimiento computable más alto que el del texto y, con él, otro tramo (`W4-SS-04`) y otra cuota. Es el
supuesto que ADR 025 §1.4 descartó **porque ningún hecho de la interfaz lo distinguía**; aquí un booleano
sí lo distingue y el párrafo está dentro del artículo del ticket, así que dejarlo fuera sería declarar
fuera de alcance un precepto que el módulo ya transcribe.

**Alternativas descartadas.** (i) Dejarlo fuera de alcance: el párrafo está en el `source_lines` del ticket
(`rendimientos_computables_art_308_1_c_regla_1`, `:5653-5667`) y ningún otro módulo de `src/lgss/` lo
modela, de modo que quedaría sin dueño. (ii) Sumar siempre las cuotas y documentarlo como precondición del
llamador: la diferencia es un importe que el módulo puede calcular, no un hecho cualitativo, y ADR 003 §4.2
manda modelar el dato cuando la norma lo pide.

**Quién tenía razón.** El **Auditor**, en los tres puntos: el párrafo falta, su regla no es la general y la
numeración de párrafos estaba corrida (§2.5).

### 2.2. El `scope` calcula una actividad y las sumas de la regla 1.ª son aditivas

**La duda (severidad `media`).** El contrato de `net_income` habla del rendimiento de *una* actividad
mientras la regla 1.ª exige «la totalidad de los rendimientos netos […] por sus distintas actividades […]
y con independencia de que las realicen a título individual o como socios o integrantes de cualquier tipo
de entidad» (`:5653`), y la nota del fragmento decía que «la suma de todas las actividades entra en
`net_income`».

**Decisión.** El `scope` calcula **una actividad** —así lo dice su `catala-metadata` y así lo exige el
incremento de las cuotas, que es por titular de la actividad— y el llamador suma. Las dos lecturas dan **la
misma cifra**, porque todos los sumandos de la regla 1.ª son aditivos: `Σ(neto_i + cuotas_i) = Σneto_i +
Σcuotas_i` y `Σ(neto_previo_i − minoración_i) = Σneto_previo_i − Σminoración_i`. Por eso el llamador puede
entregar el agregado sin cambiar ningún resultado, y la nota del fragmento se corrige para decirlo, en vez
de prometer un `scope` agregado que el contrato no declara.

**Quién tenía razón.** El **Auditor** en la observación y el Coder en la aritmética: el defecto es del texto
que describe el contrato, no del cálculo.

### 2.3. El divisor de la regla 3.ª sigue blindado en `Integer.max of (…, 1)`

**La duda (severidad `baja`).** Un cero meses se convierte en «el rendimiento anual completo es el promedio
mensual», y ADR 003 §3.e.4 y §4.4 pedirían `optional`/`Absent` o error del llamador.

**Decisión.** Sin cambio: el blindaje es la decisión que el Planner congeló en el fragmento y la pauta de
`minimo_personal.catala_en.md:350`, y la salida congelada es `money` no opcional. Se registra que el cero es
un dato fuera de dominio del llamador —y así lo documenta el contrato de la entrada—, y que la próxima
revisión de la spec puede elegir entre `optional of money` y esta nota. Ningún resultado del ticket cambia
con una u otra opción.

### 2.4. La sección de los tres scopes encadenados debe encadenarlos

**La duda (severidad `baja`).** La sección 6 del test del Coder se titula «Los tres scopes encadenados» pero
repite los importes en vez de enlazarlos, de modo que un cableado equivocado no lo detectaría nadie.

**Decisión.** Indicación al Coder sin efecto en la spec ni en ningún resultado: los cuatro literales pasan a
ser `equals income.computable_income` y `equals deduction.net_computable_income`, como ya hace el Oracle. Es
la única forma de que el caso pruebe también la unión entre scopes.

### 2.5. La numeración de párrafos del art. 308.1.c) regla 1.ª queda fijada

**La duda (severidad `baja`).** El módulo dice modelar los «párrafos segundo a cuarto» y llama «párrafo
quinto» al del art. 305.2.b), que es el sexto.

**Decisión.** La cuenta correcta, con el encabezado «1.ª Los importes económicos…» como primero, es la del
texto fijado línea a línea: segundo = `:5655` (remisión al IRPF), tercero = `:5657` (estimación directa),
cuarto = `:5659` (estimación objetiva), **quinto = `:5661` (entidades en atribución de rentas)**, sexto =
`:5663` (305.2.b)), séptimo = `:5665` (cooperativas), octavo = `:5667` (305.2 c), d) y e)). Es la numeración
de este ADR y la que se escribe en el fragmento. El error de cuenta es la causa de que el párrafo de §2.1 se
quedara sin dueño: el fragmento asignó «regla 1.ª, párrafo quinto» a `W4-SS-07` cuando el quinto es el de
las entidades. Se corrige la nota del ticket, no la asignación de `W4-SS-07`, que sigue siendo el sexto.

## Parte 3 — W4-SS-04 (`Ss_reta_contribution`, art. 308.1.a) y b)): el cruce ciego y cuatro dudas del Oracle

### 3.0. Cómo se arbitró y qué dicen los números

El cruce ciego de las dos ramas informa de **16 fallidos de 48 en los tres backends** (`c`, `ocaml` y
`python`, 66 % de pasados), pero ese 16 no son dieciséis divergencias: los tres backends compilados
**abortan el fichero del Oracle en la primera aserción que falla** y los escenarios que quedan detrás se
cuentan como fallidos sin haberse ejecutado —el artefacto que ADR 025 §2.6 documentó para `W4-IS-05`—. El
árbitro ha fusionado las dos ramas en un worktree desechable y ha corrido los dos ficheros con
`clerk test --backend interpret`, que no aborta:

```
Interpreted   4   82   86   95 %
```

**Cuatro escenarios en rojo y ochenta y dos en verde**, contando los dos ficheros de tests (38 del Coder y
48 del Oracle). Los cuatro son los de la regla 5.ª, y son exactamente los que el Oracle señaló:

| # | Caso del Oracle | Módulo | Oracle | Quién tiene razón | Cita |
| :--- | :--- | ---: | ---: | :--- | :--- |
| 1 | `Test_Ss_Reta_Base_Ex_Officio_Inside_First_Bracket_Takes_First_General_Minimum` (`:935`) | 1.400,00 | **1.000,00** | **los dos**, con el contrato a la vista (§3.1) | 308.1.a) regla 5.ª (`:5643`) |
| 2 | `Test_Ss_Reta_Base_Ex_Officio_Forces_First_General_Minimum` (`:957`) | 1.700,00 | **1.000,00** | **los dos**, ídem | ídem |
| 3 | `Test_Ss_Reta_Base_Ex_Officio_Above_First_General_Minimum` (`:999`) | 1.000,01 | **1.000,00** | **los dos**, ídem | ídem |
| 4 | `Test_Ss_Reta_Base_Ex_Officio_Prevails_Over_Group_Seven_Minimum` (`:1042`) | 1.700,00 | **1.000,00** | **los dos**, ídem | ídem |
| — | `Test_Ss_Reta_Base_Ex_Officio_Below_First_General_Minimum` (`:980`) y los otros 43 | = | = | los dos | — |

### 3.1. La regla 5.ª **fija** la base en la mínima del tramo 1: no es un suelo de la base elegida

**La duda (severidad `alta`, `needs_adr: true`).** El Oracle lee que en el alta de oficio la base «será» la
mínima del tramo 1 de la tabla general y que la única excepción es la base que la Inspección hubiera fijado
expresamente **superior**; el módulo, en cambio, devuelve la base elegida cuando es mayor que esa mínima, es
decir, la lee como un suelo.

El texto, literal:

> «5.ª En los supuestos de alta de oficio en este régimen especial, durante el período comprendido entre la
> fecha del alta y el último día del mes natural inmediatamente anterior a la fecha de efectos del alta, así
> como durante el período comprendido entre el inicio de la actividad por cuenta propia y el mes en el que
> se solicite el alta, de formularse esta solicitud a partir del mes siguiente al del inicio de la
> actividad, **la base de cotización mensual aplicable será la base mínima del tramo 1 de la tabla general**
> a que se refiere la regla 1.ª, establecida en cada ejercicio, **salvo que, en las altas de oficio
> efectuadas a propuesta de la Inspección de Trabajo y Seguridad Social, esta hubiese fijado expresamente
> otra base de cotización mensual superior**. En los períodos indicados no resultará de aplicación el
> procedimiento de regularización a que se refiere el párrafo c) de este apartado 1.» (`:5643`)

Y la regla 3.ª, que reparte el juego entre las cinco primeras:

> «3.ª Las personas trabajadoras por cuenta propia o autónomas deberán cambiar su base de cotización […]
> pudiendo optar a tal efecto por cualquiera de las bases de cotización comprendidas en las tablas a que se
> refieren las reglas 1.ª y 2.ª, **excepto en los supuestos a que se refieren las reglas 4.ª y 5.ª**»
> (`:5637`)

**Decisión.** El Oracle tiene razón en la lectura y el módulo en la aritmética, porque la interfaz congelada
ya resuelve la excepción en el mismo sitio: **en los períodos de la regla 5.ª la base elegida no opera**, y
`chosen_contribution_base` lleva ahí la base que la Inspección de Trabajo y Seguridad Social haya fijado
expresamente —que el precepto exige **superior**— o nada. Con ese contrato, el máximo de los dos importes
**es** la transcripción literal del precepto, porque un importe inferior a la mínima no puede desplazarla:
el texto solo admite «otra base […] superior». Por tanto:

1. `contribution_base` = la mínima del tramo 1 de la tabla general; si la Inspección fijó expresamente una
   base **superior**, esa. Nunca la base elegida durante el período de la regla 5.ª.
2. La `catala-metadata` pasa a decir (i) que en los períodos de la regla 5.ª la elección no opera por
   mandato de la regla 3.ª y (ii) que `chosen_contribution_base` es, en ese supuesto, la base de la
   Inspección y solo ella.
3. **Los cuatro escenarios del Oracle pasan un dato fuera de dominio**: una base elegida por el trabajador
   en un período en el que la ley le prohíbe elegir. Por eso divergen en el valor y no en la lectura. Se
   rehacen con entradas en dominio (§3.5) y el valor esperado `$1,000.00` **no se toca**.
4. El `$1,000.01` del escenario 3 es el más claro de los cuatro: está por encima de la mínima y por debajo de
   todo, y solo puede salir de la base si la regla 5.ª fuera un suelo. No lo es.

**Fundamento de la lectura (y de por qué no es una interpretación).** El párrafo cuarto del art. 308.1 fija
el límite inferior de rendimientos del tramo 1 de la tabla general en la base mínima del Régimen General
(`:5627`) y la regla 5.ª dice que la base **será** la base mínima del tramo 1, con una sola salvedad
expresada como excepción («salvo que») y cualificada («superior»). Una lectura de suelo necesitaría que el
texto dijera «no podrá ser inferior» —como hace la regla 4.ª, que es literalmente «no podrán elegir una base
de cotización mensual inferior a aquella que determine […] el grupo de cotización 7» (`:5639`)—; el
legislador escribe la fórmula del suelo cuando la quiere, y la regla 4.ª y la 5.ª están en el mismo párrafo
para probarlo. Además, la regla 3.ª suprime la opción en los dos supuestos de las reglas 4.ª y 5.ª: si la
base elegida siguiera operando, la supresión no serviría de nada.

**Quién tenía razón.** **El Oracle en la lectura** y **el módulo en el cálculo**, con el contrato escrito; la
corrección es del contrato (§3.1.2) y de los cuatro escenarios (§3.1.3), no de la fórmula.

### 3.2. Un promedio mensual negativo es un rendimiento computable y cae en el primer tramo de la tabla reducida

**La duda (severidad `media`, `needs_adr: true`).** La regla 2.ª manda ir a la tabla reducida cuando el
promedio «pueda quedar por debajo del importe de aquellos que determinen la base mínima del tramo 1 de la
tabla general» (`:5635`), y un promedio de −$1,000.00 queda por debajo; pero ningún precepto asigna el tramo
concreto de un rendimiento negativo, porque los «tramos consecutivos de importes de rendimientos netos
mensuales» del párrafo tercero (`:5625`) no contemplan importes negativos.

**Decisión.** Un promedio negativo **es admisible como entrada** —la regla 1.ª manda computar «la totalidad
de los rendimientos netos» y una pérdida de la actividad es un rendimiento computable que `W4-SS-03` publica
con su signo— y **se asigna al primer tramo de la tabla reducida**: el tramo de menor rendimiento. No es una
elección: ADR 003 §1.2 fija que el límite de una tabla de escala pertenece al tramo inferior y que los tramos
son consecutivos, de modo que un importe por debajo del primer suelo cae en el primer tramo y no en un limbo.
El `scope` lo resuelve por el techo de cada tramo, sin mirar el suelo, y la `catala-metadata` pasa a decirlo.

**Quién tenía razón.** El **Oracle** en que la spec no lo fijaba; la lectura es la de ADR 003 §1.2 y no mueve
ninguna cifra.

### 3.3. La base que fija la Inspección ya tiene entrada: es `chosen_contribution_base`

**La duda (severidad `media`).** «Salvo que […] esta hubiese fijado expresamente otra base de cotización
mensual superior» no tiene entrada propia y por eso el fichero del Oracle no puede probar la excepción.

**Decisión.** No se añade ninguna: la base de la Inspección entra por `chosen_contribution_base`, que es el
único importe de la interfaz que puede llevarla, y §3.1 fija ese contrato en la spec. El escenario que la
prueba es el de la regla 5.ª con un importe superior a la mínima del tramo 1 (`$1,700.00` con la mínima en
`$1,000.00`), y no hace falta ni una entrada ni una nota de «fuera de alcance».

**Quién tenía razón.** El **Oracle** en que faltaba el contrato; el Coder en que la interfaz ya lo tenía.

### 3.4. `minimum_base_raised_to_group_7` publica la elevación efectiva, y el booleano es una convención de la spec

**La duda (severidad `baja`).** El texto no define ningún booleano; es una convención de la spec congelada.

**Decisión.** Vale `true` cuando la regla 4.ª ha elevado **efectivamente** el mínimo aplicable —concurren las
letras b), e) o k) del art. 305.2, hay 90 días o más en alta (`:5641`) y la base mínima del grupo 7 supera la
del tramo—, y `false` en el resto, incluido el caso en que la base elegida ya superaba la del grupo 7. Es la
lectura que el Oracle ya asevera y la única que el llamador necesita para saber qué mínimo ha operado; se
escribe en la spec para que no vuelva a preguntarse.

### 3.5. Indicaciones al Oracle para rehacer los cuatro escenarios (sin mirar el módulo)

Los cuatro casos de §3.0 pasan una base elegida por el trabajador en un período de alta de oficio, donde la
regla 3.ª excluye la elección (`:5637`). Rehágalos así, calculando a mano desde `:5643`:

| Escenario | Entrada que cambia | Valor esperado |
| :--- | :--- | ---: |
| «alta de oficio, sin base de la Inspección» (sustituye a los casos 1, 2 y 3) | `chosen_contribution_base = $0.00` y `ex_officio_registration = true`, con la mínima del tramo 1 en `$1,000.00` | `contribution_base = $1,000.00` |
| «alta de oficio con la base que fija la Inspección» (cubre la salvedad de §3.3) | `chosen_contribution_base = $1,700.00`, superior a la mínima del tramo 1 | `contribution_base = $1,700.00` |
| «alta de oficio con la Inspección fijando una base **inferior** a la mínima» (fuera de dominio, no aseverar) | `chosen_contribution_base = $900.00` | no se asevera: el precepto solo admite una base «superior» |
| «promedio negativo» (§3.2) | `monthly_average_net_income = -$1,000.00` | `reduced_table_applies = true` y `applicable_bracket` = primer tramo de la tabla reducida |

Y conserve la frontera que ya tiene: con la mínima del tramo 1 en `$1,000.00`, `$999.99` y `$1,000.01` dan
los dos `$1,000.00` cuando la base de la Inspección es `$0.00`; el caso del céntimo discrimina un suelo de
una fijación.

## Parte 4 — W4-PF-02 (`Pf_urban_lease_withholding`, art. 100 RIRPF): tres dudas del Auditor

### 4.1. El art. 100 no acota la base en `$0`

**La duda (severidad `alta`, `needs_adr: true`).** `withholding_base` se define como
`Money.max of (lease_consideration_excluding_vat, $0)` y el art. 100 no ordena acotar nada.

El texto es una sola frase:

> «La retención a practicar sobre los rendimientos procedentes del arrendamiento o subarrendamiento de
> inmuebles urbanos, cualquiera que sea su calificación, **será el resultado de aplicar el porcentaje del 19
> por ciento sobre todos los conceptos que se satisfagan al arrendador, excluido el Impuesto sobre el Valor
> Añadido**.» (`sources/lirpf_35_2006/2026/BOE-A-2007-6820.md:3158`)

**Decisión.** Se retira el suelo: la base es la suma de los conceptos satisfechos, **con su signo**, y el
importe es su producto por el tipo. No hay cláusula de no negatividad en el art. 100 —ni en el art. 75.3,
que excluye la **obligación** y no la base—, y el contraste con el art. 85.1 RIRPF es el mismo de §1.2: la
única vez que el Reglamento dice «sin que pueda resultar negativa» es en la cuota de retención del trabajo
(`:2605`, `:2611`, `:2615`), y allí el módulo de retenciones sí acota
(`src/lirpf/2026/withholdings.catala_en.md:306-313`).

**Por qué no vale registrarlo como tercera excepción interpretativa.** Porque las dos que ADR 003 §4.1
registra lo están con un motivo declarado —«el resultado negativo no tiene encaje legal»— y aquí sí lo
tiene: un arrendador puede devolver al arrendatario conceptos satisfechos de más, y una base negativa es la
forma de declararlo. Convertir cada `Money.max of $0` en una excepción nueva vaciaría de contenido la regla
de conservación del signo, que es la que permite al llamador ver la anomalía.

**Quién tenía razón.** El **Auditor**. El módulo retira el suelo y su test de frontera negativa
(`Test_Pf_urban_lease_withholding_Negative_Consideration`) pasa a esperar base `-$1,234.56` e importe
`-$234.57` (`-1.234,56 × 0,19 = -234,5664`), que es lo que el Oracle ya calculaba sin aseverarlo
(`test_pf_urban_lease_withholding_oracle.catala_en.md` §7.2).

### 4.2. La cita de `sources/` del art. 101.8 está mal compuesta: la instantánea `pre2027` tiene su propio commit y su propio id

**La duda (severidad `media`).** La cabecera del módulo cita
`sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md` con el commit
`688dc2066620c95c604b1d2673bcc8e1b8c5386b` y el id `LIRPF_35_2006`, que son los del fichero principal.

**Decisión.** El Auditor tiene razón: en `sources/MANIFEST.json` la instantánea es `LIRPF_35_2006_PRE2027_A`,
con commit `dd330ae0614f9cf0baed9f67923437b00efbd706`, SHA-256 `f6d1505b2ae6…` y 1.186.660 bytes. La cita se
compone con la ruta, el id propio, el commit propio y el `boe_id` `BOE-A-2006-20764`, y el `source_lines` del
ticket (`tipo_y_reduccion_lirpf_101_8`, sobre el fichero `pre2027`) no cambia. No afecta a ninguna cifra: el
art. 101.8 no está entre los cuatro preceptos reformados con efectos 2027 y su texto es idéntico en los dos
ficheros.

### 4.3. La misma atribución, en la cabecera del fichero del Oracle

**La duda (severidad `baja`).** El fichero del Oracle cita la ruta del RIRPF `pre2027` con el `boe_id`
`BOE-A-2006-20764`, que es el de la LIRPF.

**Decisión.** Es un defecto documental del Oracle: la ruta y el commit (`42269705b9fe…`) son los del RIRPF
`pre2027`, y el identificador entre paréntesis debe ser `BOE-A-2007-6820`. Se corrige en su fichero; los
casos del §3 con el 7,6 % no dependen de esa cita y no cambian.

## Parte 5 — W4-PF-03 (`Pf_professional_activity_withholding`, art. 95.1 RIRPF): el cruce ciego y siete dudas del Oracle

### 5.0. Los números

El cruce ciego informa de **2 fallidos de 20 en los tres backends** (90 % de pasados). El árbitro fusionó las
dos ramas y corrió el intérprete: **2 fallidos de 46** en los dos ficheros (44 en verde, 95 %), con cuatro
aserciones en rojo que son las dos de un caso y las dos del siguiente:

```
test…withholding_oracle.catala_en.md:610  Assertion failed: $0.00 ≠ -$1,234.56
test…withholding_oracle.catala_en.md:612  Assertion failed: $0.00 ≠ -$185.18
test…withholding_oracle.catala_en.md:633  Assertion failed: $0.00 ≠ -$1,234.56
test…withholding_oracle.catala_en.md:635  Assertion failed: $0.00 ≠ -$86.42
```

No hay artefacto de aborto que descontar aquí —los dos casos están al final del fichero—, y en los dos **el
Oracle tiene razón**.

### 5.1. `withholding_base` es `gross_income_paid` con su signo

**La duda (severidad `alta`, `needs_adr: true`).** La base se acota en `$0` y el art. 95.1 no contiene
cláusula de no negatividad.

> «1. Cuando los rendimientos sean contraprestación de una actividad profesional, se aplicará el tipo de
> retención del 15 por ciento **sobre los ingresos íntegros satisfechos**.» (`:2997`)

**Decisión.** La base es `gross_income_paid` **con su signo**, y el importe su producto por el tipo aplicable.
Es la misma decisión de §1.2 y §4.1, y su cálculo a mano es el del Oracle:

| Caso | Base | Tipo | Retención |
| :--- | ---: | ---: | ---: |
| `Negative_Income_General_Rate` | **-$1,234.56** | 0,15 | **-$185.18** (`-185,184`) |
| `Negative_Income_Start_Up_Rate` | **-$1,234.56** | 0,07 | **-$86.42** (`-86,4192`) |

**Quién tenía razón.** El **Oracle**. El módulo retira su suelo y los dos esperados de su fichero se alinean
con estas dos cifras.

### 5.2. El índice de período de inicio se acota en `[0, 2]`

**La duda (severidad `media`).** El párrafo segundo acota el tramo por arriba («y en los dos siguientes»)
pero no dice nada de un índice negativo, y un índice −1 recibiría el 7 por ciento en un período anterior al
inicio de la actividad, que no existe legalmente.

**Decisión.** El tramo es `0 ≤ tax_periods_since_activity_start ≤ 2`, y el índice −1 **no** está en el
tramo: cae en el tipo general. No es una interpretación nueva —ADR 003 §1.2 resuelve los rangos de índices
con el mismo criterio que los importes— y el propio contrato de la entrada dice qué significa cada índice (0
el de inicio, 1 y 2 los dos siguientes). Se escribe en la spec para que el límite inferior no dependa de la
lectura de un fichero.

### 5.3. El 60 por ciento de Ceuta y Melilla alcanza también al 7 por ciento de inicio: 0,028

**La duda (severidad `media`).** «No obstante lo dispuesto en el párrafo anterior» desplaza el tipo del
párrafo primero, no el 7 por ciento del párrafo cuarto, y queda abierto el cruce de un contribuyente que
inicia la actividad y además es supuesto de Ceuta y Melilla con tipo de entrada 0,028.

El párrafo final dice:

> «**Estos porcentajes** se reducirán en un 60 por ciento cuando los rendimientos tengan derecho a la
> deducción en la cuota prevista en el artículo 68.4 de la Ley del Impuesto.» (`:3013`)

**Decisión.** «Estos porcentajes» es plural y se refiere a **todos** los del artículo, incluido el 7 por
ciento del párrafo segundo: un contribuyente en el período de inicio con derecho a la deducción del art. 68.4
LIRPF tiene un tipo de **0,07 × 0,40 = 0,028**, y no de 0,07. El resultado coincide con el tipo que W1-18
entrega cuando el tramo no es de inicio, de modo que el cruce es continuo: 0,028 en los tres períodos de
inicio y 0,028 después (0,07 × 0,40 y 0,19 × 0,40, ya reducido en origen). Se escribe en la spec, y el aviso
del Oracle sobre el tipo que llega ya reducido de W1-18 queda resuelto: la entrada no es inerte en el tramo
de inicio, porque el 7 por ciento nace en este `scope` y su reducción también.

**Quién tenía razón.** El **Oracle** en que el cruce no estaba fijado; la lectura es la del párrafo final.

### 5.4. Las cuatro dudas de severidad `baja` del mismo cierre

- **Fronteras del ticket:** los `boundary_thresholds` son porcentajes (15 %, 7 %, 2,8 %) e índices de
  período, no importes, y `check_boundaries.py` no exige `u-0,01`/`u`/`u+0,01` en euros para ellos. Las
  fronteras de importe del fichero son las de la base (`$0` y `$0.01`) y el importe negativo literal. Sin
  cambio.
- **Clases de borde:** el ticket declara solo `negative_money`, y la interfaz no admite las demás (no hay
  divisor, lista ni fecha). Sin cambio.
- **Escala del impuesto:** el ticket no aplica ninguna escala; el único importe legal que se verifica al
  céntimo es el producto base × tipo. Si el backlog esperaba una escala en este módulo, es una errata de su
  ficha, y no se corrige aquí porque no cambia ninguna cifra.
- **El tipo que llega de W1-18 se consume tal cual** fuera del tramo de inicio, sin imponer el 15 por
  ciento: es lo que dicen ADR 017 §5 y §6 y lo que el Oracle asevera en sus casos de traspaso.

## Parte 6 — W4-PF-06 (`Pf_payments_in_kind_on_account`, arts. 102 y 103 RIRPF): las dudas del Coder y del Oracle

### 6.1. `payment_on_account_base` pasa a `decimal`: es un intermedio de una sola cadena

**La duda (severidad `alta`, `needs_adr: true`, escalada por el Oracle; el Coder registró la misma raíz como
`baja`).** La spec congelada declara `internal payment_on_account_base content money` y sus propias
`rounding_notes` prohíben `(valor × 1,2 en money) × tipo`. Un `money` intermedio es una magnitud ya
redondeada al céntimo, así que un módulo que lo defina así y calcule el importe como
`payment_on_account_base * tipo` redondea dos veces: `$100.11 × 1,2 = $120.132 → $120.13` y
`$120.13 × 0,19 = $22.8247 → $22.82`, cuando el cálculo de una sola vez da
`$100.11 × 1,2 × 0,19 = $22.82508 → $22.83`. La contradicción está dentro de la congelación, no en un lado.

El texto:

> «1. La cuantía del ingreso a cuenta que corresponda realizar por las retribuciones satisfechas en especie se
> calculará aplicando el porcentaje previsto en la sección 2.ª del capítulo II anterior **al resultado de
> incrementar en un 20 por ciento el valor de adquisición o el coste para el pagador**.» (`:3188`)

**Decisión.** `internal payment_on_account_base content decimal`. La magnitud que el precepto nombra es
**una**: la cuantía del ingreso a cuenta, producto del porcentaje por un resultado que el propio párrafo
describe como un incremento del valor, no como un importe que se declare. ADR 003 §3.c.2 solo admite un
`money` intermedio cuando el importe intermedio «es él mismo un importe legal (una cuota acumulada de la
escala, un límite legal, una base que la ley nombra)», y éste no lo es: no hay ninguna obligación de declarar
$120.13, y ADR 023 §1.2 ya resolvió el caso gemelo del art. 14.9 LIS en el mismo sentido. Con `decimal`, el
importe se compone en una sola cadena y se convierte a `money` **una vez**:

```
payment_on_account_base    = (decimal del valor de adquisición o coste) × 120 %     # art. 103.1
                           = decimal de (valor convenido − valor de mercado)        # art. 103.2
payment_on_account_amount  = money de (payment_on_account_base × tipo)
```

Los dos casos del Oracle que discriminan el redondeo pasan a ser alcanzables: `$100.11` al 19 % da
`$22.83` (`22,82508`) y `$100.08` al 15 % da `$18.01` (`18,0144`), mientras que redondear la base antes
—`$120.10`— daría `$18.02` (`18,015`). Los esperados que ya estaban escritos se mantienen.

**Quién tenía razón.** Los **dos**, y el defecto es de la congelación: el Oracle al detectar que la interfaz
y la nota de redondeo no pueden cumplirse a la vez, y el Coder al resolverlo por el lado del importe. La
corrección es de la spec (`money` → `decimal`), y con ella los dos lados tienen que relanzarse.

### 6.2. `payment_on_account_required` no depende del importe

**La duda (severidad `media`).** La spec no dice de qué depende el booleano, y su nombre invita a derivarlo
de que el importe sea distinto de cero.

> «2. **No existirá obligación de efectuar ingresos a cuenta** respecto a las contribuciones satisfechas por
> los promotores de planes de pensiones, de planes de previsión social empresarial y de mutualidades de
> previsión social que reduzcan la base imponible.» (`:3184`)

**Decisión.** La obligación existe siempre que haya retribución en especie y **la única exclusión es la del
art. 102.2**: con un valor de `$0.00` o de `$0.01` la obligación subsiste y lo que vale cero es la cuantía
(`$0.01 × 0,19 = $0.0019 → $0.00`). La obligación y la cuantía son dos preguntas distintas: la primera la
decide el hecho —hay o no una contribución del art. 102.2—, la segunda el producto. El contraste con el art.
106 RIRPF lo confirma: el retenedor presenta «declaración negativa cuando, a pesar de haber satisfecho rentas
sometidas a retención o ingreso a cuenta, no hubiera procedido, **por razón de su cuantía**, la práctica de
retención o ingreso a cuenta alguno» (`:3228`), es decir, el supuesto de cuantía cero es una declaración
**con** obligación y sin importe.

**Quién tenía razón.** El **Oracle**: sus dos casos (`Zero_Value_Zero_Amount` y
`One_Cent_Value_Rounds_To_Zero`) aseveran `required = true` con `$0.00` y son correctos. Se escribe en la
spec.

### 6.3. La base del ajuste secundario conserva el signo

**La duda (severidad `media`).** La spec no dice si la base del art. 103.2 se acota en `$0` cuando el valor
convenido es inferior al de mercado.

> «2. Cuando la obligación de ingresar a cuenta tenga su origen en el ajuste secundario derivado de lo
> previsto en el artículo 18.11 de la Ley 27/2014, […] constituirá la base del ingreso a cuenta **la
> diferencia entre el valor convenido y el valor de mercado**.» (`:3190`)

**Decisión.** Conserva el signo: es una diferencia entre dos importes legales, el precepto no la acota y no
es una deducción en cuota (§0.2). Los casos del Oracle con `-$38.00` y `-$112.50` son correctos. El llamador
es responsable de que la combinación tenga sentido en el Modelo 111; el módulo no la corrige (ADR 003 §4.4).

### 6.4. El acuerdo previo de valoración es precondición del llamador

**La duda (severidad `baja`).** «La aplicación, en su caso, del procedimiento previsto en la disposición
adicional segunda» de este Reglamento no se modela.

**Decisión.** Sin cambio: es un acto administrativo que fija el valor, y el valor entra ya determinado en
`payment_in_kind_value` (`:3182`). ADR 003 §4.2: lo que no está en `sources/` entra como dato resuelto y se
documenta como precondición.

## Parte 7 — W4-IS-03 (`Lis_non_deductible_expenses`, art. 15 LIS): tres dudas del Auditor

### 7.1. La letra i) no es una clase de gasto no deducible: es un límite, y su sitio es `LisSeverancePaymentDeduction`

**La duda (severidad `alta`, `needs_adr: true`).** La clase `SeverancePayments` del enumerado congelado se
resuelve como gasto no deducible en su importe íntegro, y el texto no lo dice:

> «i) Los gastos derivados de la extinción de la relación laboral, común o especial, o de la relación mercantil
> a que se refiere el artículo 17.2.e) de la Ley 35/2006, […] aun cuando se satisfagan en varios períodos
> impositivos, **que excedan, para cada perceptor, del mayor de los siguientes importes:**
>
> 1.º 1 millón de euros.
>
> 2.º El importe establecido con carácter obligatorio en el Estatuto de los Trabajadores […] sin que pueda
> considerarse como tal la establecida en virtud de convenio, pacto o contrato. […]»
> (`sources/lis_27_2014/2026/BOE-A-2014-12328.md:700`, `:702`, `:704`)

**Decisión.** `SeverancePayments` **sale** de `LisNonDeductibleExpenseClass`. La letra i) es la única del art.
15 que no declara un gasto íntegramente no deducible sino el **exceso** sobre el mayor de dos importes, y su
cálculo exige el importe obligatorio del Estatuto, que este `scope` no recibe y el otro sí. Mantener la clase
en el enumerado no es una opción neutral: una indemnización de 250,00 € es deducible entera, y con la clase
dentro del `else $0` el módulo la declara no deducible al 100 %. Además, el mismo euro enrutado también a
`LisSeverancePaymentDeduction` —que es el `scope` que el propio ticket congela para la letra i)— se contaría
dos veces: deducible en un `scope` y no deducible en el otro, que es el defecto que la decisión 10 del módulo
quiere evitar.

Con la clase fuera, el reparto es el siguiente y solo uno:

| Gasto | Scope | Salidas |
| :--- | :--- | :--- |
| Indemnización por extinción de la relación laboral o mercantil | `LisSeverancePaymentDeduction` | deducible hasta el mayor de 1 M € y del importe obligatorio del Estatuto, por perceptor; el resto, no deducible |
| Cualquier otro gasto del art. 15, letras a) a n) salvo i) | `LisNonDeductibleExpenses` | la calificación de su letra y el límite del 1 % del art. 15.e) |

**Alternativa descartada.** Añadir a `LisExpenseItem` un importe obligatorio del Estatuto por partida y
calcular el exceso dentro de `LisNonDeductibleExpenses`: duplicaría `LisSeverancePaymentDeduction` (mismo
precepto, misma aritmética, dos salidas que el llamador tendría que reconciliar) y dejaría dos módulos con la
misma regla, que es peor que retirar la clase.

**Quién tenía razón.** El **Auditor**, en los tres puntos: la letra no dice lo que el módulo hace, el test
sellaba la lectura contraria y la doble contabilización era real. El comentario del caso que enumera las
letras «a), b), c), d), f), k), l), m) y n)» y omite la i) deja de ser una errata: es el reparto.

### 7.2. El art. 15.l) es una deducción **hasta** el importe integrado, no una excepción que exija igualdad

**La duda (severidad `media`, `needs_adr: true`).** El módulo deduce la disminución de valor hasta el importe
del incremento previo integrado en la base y el Auditor sostiene que «se haya integrado […] **del mismo
importe**» exige igualdad estricta, de modo que con 200,00 € integrados frente a 500,00 € de disminución la
letra no ampararía ninguna deducción.

> «l) Las disminuciones de valor originadas por aplicación del criterio del valor razonable correspondientes a
> valores representativos de las participaciones en el capital o en los fondos propios de entidades a que se
> refiere la letra anterior, que se imputen en la cuenta de pérdidas y ganancias, **salvo que, con carácter
> previo, se haya integrado en la base imponible, en su caso, un incremento de valor correspondiente a valores
> homogéneos del mismo importe**.» (`:716`)

**Decisión.** La disminución es deducible **hasta el importe del incremento previamente integrado**:
`min(mayor(0, disminución), mayor(0, incremento previo))`, y el resto no es deducible. Con 200,00 € integrados
y 500,00 € de disminución, el par es 200,00 € deducibles y 300,00 € no deducibles.

**Fundamento.** (i) El «en su caso» del precepto declara contingente el incremento previo y **hace del
importe la magnitud que mide la excepción**: si la condición fuera la igualdad, el hecho sería booleano y el
importe integrado no serviría para nada. (ii) La finalidad de la letra es evitar la doble imposición de un
incremento ya gravado: con igualdad estricta, integrar 200,00 € no daría derecho a nada y 500,00 € daría
500,00 €, una discontinuidad que el «salvo» no puede haber querido. (iii) «Del mismo importe» califica la
**correspondencia** entre la disminución y el incremento —valores homogéneos—, no la existencia de una
igualdad aritmética entre dos importes que la ley no obliga a que coincidan. (iv) La lectura proporcional es
la única que hace verdadera la remisión a «valores homogéneos»: con igualdad estricta, dos valores homogéneos
de importes distintos nunca se compensarían.

**Alternativa descartada.** Igualdad estricta: dejaría la letra sin efecto en todos los casos en que el
mercado se mueve en tramos —que es el caso normal— y no explicaría por qué la spec congelada pide el importe
integrado como `money` y no como booleano.

**Quién tenía razón.** El **Coder** en la lectura. El Oracle hace bien en no aseverar el caso discriminante
mientras no hubiera ADR (`test_lis_non_deductible_expenses_oracle.catala_en.md:1187`); con esta decisión puede
aseverarlo: 200,00 € integrados frente a 500,00 € de disminución dan `deductible_expenses = 200,00` y
`non_deductible_expenses = 300,00`.

### 7.3. El límite del 1 por ciento se compone en `decimal` y se compara en `money`: no hay divergencia

**La duda (severidad `baja`).** El módulo redondea el límite del 1 % a `money` y lo compara en `money`,
cuando la nota de redondeo del ticket pedía componerlo en `decimal` y comparar «el gasto en `decimal`, no con
`money * decimal`».

**Decisión.** Sin cambio en el módulo: el límite del 1 % **es** un importe legal —el art. 15.e), párrafo
tercero dice «serán deducibles con el límite del 1 por ciento del importe neto de la cifra de negocios del
período impositivo» (`:688`)— y ADR 003 §3.c.2 admite el `money` intermedio cuando lo es; el tope se aplica
con `Money.min` sobre `money`, como manda §3.b. No es una de las comparaciones con porcentaje de §3.a (que
existen para no desplazar un umbral al redondear antes de comparar) porque aquí el umbral es el propio límite
legal ya redondeado. El Auditor comprobó que **no hay divergencia de resultado** en todo el rango barrido:
`min(suma, red(1 % × cifra))` coincide céntimo a céntimo con `red(min(suma, 1 % × cifra))`. Se corrige la nota
del fragmento, que era la que se solapaba con §3.a, no el módulo.

## Reparto de indicaciones por rol y por ticket

Cada indicación se deduce de la decisión de su apartado; las del Oracle no citan, describen ni deducen nada
del código ni de los tests del Coder.

### W4-SS-02 (`Ss_contribution_quota`)

- **Indicaciones al Coder.** Transcribir el párrafo **tercero** del art. 19.4 (`:383`) y corregir las notas 2
  y 3 y el comentario del `scope` para citarlo (la base de FOGASA y formación profesional es la de AT y EP).
  Retirar los dos `Money.max of $0, (…)` de `employer_contribution` y de `employee_contribution` y dejar las
  dos sumas con su signo (§1.2). Corregir los dos esperados negativos de su fichero de tests y el comentario
  del test que marca `applies_to_overtime_remuneration` en esas dos contingencias. `adjusted_rate` no cambia
  de aritmética: cambia su comentario de contrato (§1.3).
- **Indicaciones al Oracle.** La cuota de una contingencia es el producto del tipo por la base de esa
  contingencia y su signo es el del producto: no hay cláusula de no negatividad en los arts. 145 y 146 (§0.2,
  con el contraste del art. 85.1 RIRPF en `:2605`). La base de FOGASA y de formación profesional es la de AT y
  EP por el párrafo tercero del art. 19.4 (`:383`), con las horas extraordinarias dentro (art. 147.2.e),
  `:2559`). `adjusted_rate` es el **máximo** del art. 146.3 (`:2523`): un caso con los tres booleanos en
  `false` debe devolver `tariff_rate` exacto, y uno con reducción, `tariff_rate × 0,9`.
- **Indicaciones al Auditor.** El suelo `$0` no se extiende a una cotización (§0.2) y la cita de la base de
  FOGASA y formación profesional es la del párrafo tercero del art. 19.4.

### W4-SS-03 (`Ss_reta_computable_income`)

- **Indicaciones al Coder.** El `scope` gana la entrada
  `income_imputed_by_entity_in_income_attribution content boolean` (§2.1): con `true`, en estimación directa
  el rendimiento computable es `net_income` **sin** sumar `social_security_and_mutual_fund_contributions`; en
  estimación objetiva no cambia nada. Corregir la tabla y la sección «Fuera de alcance» a la numeración de
  párrafos de §2.5 (se modelan los párrafos segundo a quinto, y el del art. 305.2.b) es el sexto). Encadenar
  por nombre los dos scopes en su sección 6 (§2.4).
- **Indicaciones al Oracle.** El párrafo quinto de la regla 1.ª (`:5661`) quiere «el rendimiento neto» sin el
  incremento de las cuotas del párrafo tercero (`:5657`), y el sexto es el del art. 305.2.b) (`:5663`). Casos
  calculados a mano: con `net_income = $10,000.00` y cuotas de `$3,000.00`, una actividad propia en estimación
  directa da `$13,000.00` y la imputada por una entidad en atribución de rentas `$10,000.00`; con
  `objective_estimation_prior_net_income = $5,000.00` y minoración de `$500.00`, una actividad agrícola da
  `$4,500.00` con las dos ramas de la entrada. La deducción del 7 % y del 3 % no depende de ella.
- **Indicaciones al Auditor.** La numeración de párrafos es la de §2.5 y el cero meses sigue siendo fuera de
  dominio con el divisor blindado (§2.3).

### W4-SS-04 (`Ss_reta_contribution`)

- **Indicaciones al Coder.** En los períodos de la regla 5.ª la base elegida no opera (§3.1): el comentario
  del `scope` y del test debe decir que `chosen_contribution_base` lleva ahí solo la base fijada expresamente
  por la Inspección, que el precepto exige superior (`:5643`), y que sin ella la base es la mínima del tramo
  1. Añadir un caso con `chosen_contribution_base = $0.00` y otro con la base de la Inspección superior a la
  mínima. Documentar el tramo de un promedio negativo (§3.2) y el significado de
  `minimum_base_raised_to_group_7` (§3.4) en el comentario de la salida.
- **Indicaciones al Oracle.** Rehágase la tabla de §3.5: los cuatro casos de la regla 5.ª llevan hoy una base
  elegida en un período en el que la regla 3.ª excluye la elección (`:5637`), de modo que su entrada es fuera
  de dominio y no su esperado. Con `chosen_contribution_base = $0.00` la base es la mínima del tramo 1
  (`$1,000.00` en los casos del fichero), y con una base de la Inspección superior a la mínima es esa base. Un
  promedio mensual negativo cae en el primer tramo de la tabla reducida (ADR 003 §1.2), con la tabla
  declarada de menor a mayor rendimiento.
- **Indicaciones al Auditor.** La regla 5.ª fija la base y no la acota (§3.1); comprobar que el módulo no deja
  una base elegida desplazar la mínima del tramo 1.

### W4-PF-02 (`Pf_urban_lease_withholding`)

- **Indicaciones al Coder.** Retirar el `Money.max of (…, $0)` de `withholding_base` (§4.1) y alinear el
  esperado de `Test_Pf_urban_lease_withholding_Negative_Consideration` con la base y el importe negativos.
  Corregir la cita de `sources/` de su cabecera con el id, el commit y el SHA-256 de la instantánea `pre2027`
  (§4.2).
- **Indicaciones al Oracle.** El art. 100 (`:3158`) es una sola frase y no acota: con
  `lease_consideration_excluding_vat = -$1,234.56` y tipo 0,19, la base es `-$1,234.56` y el importe
  `-$234.57` (`-234,5664` redondeado al céntimo más próximo). La exclusión del art. 75.3.g) deja base e
  importe en `$0.00` sin cambiar la regla general. Corregir el `boe_id` de su cabecera (§4.3).
- **Indicaciones al Auditor.** No hay tercera excepción interpretativa que registrar: el importe negativo
  tiene encaje y se ve (§0.2 y §4.1).

### W4-PF-03 (`Pf_professional_activity_withholding`)

- **Indicaciones al Coder.** Retirar el suelo de `withholding_base` (§5.1) y alinear los dos esperados
  negativos de su fichero. Escribir en el comentario de la entrada el tramo `[0, 2]` del índice (§5.2) y la
  reducción del 60 por ciento sobre el 7 por ciento de inicio (§5.3).
- **Indicaciones al Oracle.** Cálculo a mano: `-$1,234.56` al 15 % da base `-$1,234.56` e importe `-$185.18`
  (`-185,184`); al 7 % de inicio, `-$86.42` (`-86,4192`). La base conserva el signo porque el art. 95.1
  (`:2997`) no contiene cláusula de no negatividad. El índice −1 está fuera del tramo (§5.2) y el cruce de
  inicio con Ceuta y Melilla da 0,028 (`:3013`, «estos porcentajes»), de modo que ya se puede escribir el caso
  que hoy no está.
- **Indicaciones al Auditor.** El suelo de la cuota de retención del trabajo es del art. 85.1 RIRPF y de
  ningún otro precepto del Reglamento (§0.2).

### W4-PF-06 (`Pf_payments_in_kind_on_account`)

- **Indicaciones al Coder.** `internal payment_on_account_base` pasa a `decimal` (§6.1) y el importe se
  convierte a `money` una sola vez, con la cadena completa para las dos ramas del art. 103. Documentar que
  `payment_on_account_required` no depende del importe (§6.2) y que la base del ajuste secundario conserva el
  signo (§6.3).
- **Indicaciones al Oracle.** La base del art. 103.1 es un intermedio de una sola cadena: con un valor de
  adquisición de `$100.11` y tipo 0,19, el importe es `$22.83` (`100,11 × 1,2 × 0,19 = 22,82508`), y con
  `$100.08` al 15 %, `$18.01` (`100,08 × 1,2 × 0,15 = 18,0144`); redondear la base a `$120.10` daría
  `$18.02` (`18,015`), que es el céntimo que separa las dos cadenas. Un valor de `$0.01` al 19 % da `$0.00` de cuantía **con** obligación de ingresar a
  cuenta, porque la única exclusión es la del art. 102.2 (`:3184`). Con el ajuste secundario, la base es la
  diferencia del art. 103.2 (`:3190`) con su signo.
- **Indicaciones al Auditor.** La contradicción entre la interfaz y la nota de redondeo se resuelve en la spec
  (§6.1); no hay doble redondeo admisible.

### W4-IS-03 (`Lis_non_deductible_expenses`)

- **Indicaciones al Coder.** Retirar `SeverancePayments` del enumerado (§7.1) y la partida de 250,00 € de su
  caso, ajustando las dos salidas. Documentar el contrato de `prior_increase_in_taxable_base` como «deducción
  hasta el importe integrado» (§7.2). No tocar el límite del 1 % (§7.3).
- **Indicaciones al Oracle.** La letra i) (`:700`) no declara no deducible el gasto entero sino el exceso sobre
  el mayor de 1 M € y del importe obligatorio del Estatuto, por perceptor, y su `scope` es
  `LisSeverancePaymentDeduction`; `LisNonDeductibleExpenses` no la recibe. Cálculo a mano: una indemnización de
  250,00 € con el Estatuto en 33.000,00 € es deducible entera; una de 1.400.000,00 € deja 1.000.000,00 €
  deducibles y 400.000,00 € no deducibles. La letra l) (`:716`) admite deducir hasta el importe integrado:
  200,00 € integrados con 500,00 € de disminución dan 200,00 € deducibles.
- **Indicaciones al Auditor.** La ausencia de la letra i) en el enumerado es el reparto, no una errata, y el
  límite del 1 % no es una comparación con porcentaje de ADR 003 §3.a (§7.3).

## Consecuencias

1. **Recongelación de siete tickets y de las tres uniones.** `docs/wave4_backlog/cotizaciones.json` (tres
   tickets), `docs/wave4_backlog/pagos_a_cuenta.json` (tres) y `docs/wave4_backlog/sociedades.json` (uno)
   actualizan su `catala_metadata`, su `catala_metadata_sha256` y la unión de `planner_freeze`. `frozen_at`
   sigue en la fecha de la congelación original de cada fragmento, como en ADR 025 §1.

   | Objeto | Huella anterior | Huella nueva |
   | :--- | :--- | :--- |
   | `W4-SS-02` (`Ss_contribution_quota`) | `928df821c231112ef35219787848b10432f2c127f45ee36ca35b588497447be4` | `9d00fc766d7c5a59f53e15a226aa563235aa9ca14556201e550886742f1f4db0` |
   | `W4-SS-03` (`Ss_reta_computable_income`) | `e62767af1f88867f35e450008606618e530f464ff6bc399b0f623100df6b328c` | `37a237f4fc9670c718a829831912c25f6bc517bd4e0636b23737e76d61a80555` |
   | `W4-SS-04` (`Ss_reta_contribution`) | `d74d039bdbf966361eb18dfa676fd7de706c5da5ef921acba9107857dd83e3ef` | `a3ec17320af9c95ff7b013095157a2345f81f69723aaf2ecda93585e0e115ac9` |
   | `planner_freeze` de `cotizaciones` | `fb793cbaae2b4697f7e1bc2213d18f6aa0a3050f11cd9180edf402520f057895` | `5a7365f6660307617486669c6644d82d0b79c4922913cbe2611b37d2b7fde7a8` |
   | `W4-PF-02` (`Pf_urban_lease_withholding`) | `65ec7da7f855116fc9e7fb96d43a2c632dbb7488ba8c3080b2d79b9b6227541d` | `8b8093d0f1b3daaba81847eec5e0edeb55f20c4f7bb71b5c5fcde919599cfbb2` |
   | `W4-PF-03` (`Pf_professional_activity_withholding`) | `f5fed69e1d08c84bd781ba5a99bc530e33d362f05ce9f22f112a14f8d396a9fe` | `03eaecf51be4a89db815aac92b72781d1f5d05f81fc154677bcc6ff83abed921` |
   | `W4-PF-06` (`Pf_payments_in_kind_on_account`) | `6131ff57f9a3f6e4dbeabcaa7ccdf17c6a42f68df658437036c1f4c3dedee47e` | `d68b63a937be894a0e358562e814e312e1d0800c67e35755bcebce818699b28a` |
   | `planner_freeze` de `pagos_a_cuenta` | `bbdc4c8b4ed8f7952e0b2c1be33fa4db7951f28180206c19ea5baa7de31aa6e7` | `55a400ecde8142644b2edacbc8ff53938c147c6d022a89913886b8ff1474b409` |
   | `W4-IS-03` (`Lis_non_deductible_expenses`) | `a5d5ee81744be5998603987588e4ade01ec6fae574b14e29eeb6f2f6c028b81f` | `f936598d7af2e7cf15611dca89021ebcf9b2f98f1c73c232b9e8759b2ab36968` |
   | `planner_freeze` de `sociedades` | `64dcccf73893f33467c756abe44d2a48199f8457e4871dd2b488c68b46267b61` | `925e705dbe2e8f300b4fb9b07937f308f398cd00026c7ef3b40e478dae292831` |

2. **Tres cambios de interfaz y cuatro de contrato.** Solo tres decisiones tocan un puerto: `W4-SS-03` gana la
   entrada `income_imputed_by_entity_in_income_attribution` (`boolean`), `W4-PF-06` cambia `internal
   payment_on_account_base` de `money` a `decimal` y `W4-IS-03` retira la variante `SeverancePayments` de su
   enumerado. Los otros cuatro tickets no cambian ningún nombre, tipo ni número: su congelación se rehace para
   que el contrato escrito diga lo que el texto manda (§1.1, §1.2, §1.3, §2.2, §2.5, §3.1, §3.2, §3.4, §4.1,
   §5.1 a §5.3, §6.2, §6.3 y §7.2).
3. **La metadata nueva tipa.** Los siete bloques y las tres uniones se han pasado por `catala typecheck
   --stdlib=… -I src/core -I src/lgss/2026` (Catala 1.3.2) desde la raíz del repo, como ficheros temporales
   fuera del worktree (`/tmp/p028/tc/`), con `> Module <X>_scratch`, `> Using Fiscal_types` y, donde el bloque
   cita otro módulo, `> Using Ss_contribution_quota` o `> Using Fiscal_math`. Los diez terminan en
   «Typechecking successful!», con los avisos esperables de un bloque sin cuerpo. La comprobación no es un
   verde en vacío: el mismo comando con un tipo inventado (`content moneyz`) falla con «Unknown built-in
   type».
4. **`python3 scripts/check_repo.py` y `python3 scripts/check_contracts.py` en verde** (rc=0 los dos) después
   del recongelado: las diez huellas declaradas son el SHA-256 de su texto y el contrato de nombres
   `consumes`/`produces` sigue cumpliéndose (la entrada nueva de `W4-SS-03` no figura en ningún `consumes`
   porque es dato del llamador, igual que las demás entradas de su `scope` que no están cableadas).
5. **Notas, redondeos y prosa de los fragmentos.** Las `notes` de `W4-SS-03` pasan a la numeración de párrafos
   de §2.5 y estrenan la entrada nueva (§2.1); la `rounding_notes` de `W4-IS-03` deja de solapar ADR 003 §3.a
   con §3.b (§7.3). No cambian ninguna huella, porque el SHA-256 congelado es el del texto de la
   `catala_metadata`.
6. **La chuleta de reglas duras se corrige** en sus dos apariciones de `scripts/orchestrate_wave2.py` (§0.2),
   que es lo que impide que la duda vuelva a nacer en el siguiente reintento. No cambia ningún prompt en su
   estructura, solo el texto de la regla del suelo.
7. **A quién se relanza.** `W4-SS-02`: el Coder (transcripción del párrafo tercero del art. 19.4, retirada de
   los dos suelos y dos esperados); el Oracle no necesita cambios, porque sus cifras ya coinciden. `W4-SS-03`:
   **los dos**, por la entrada nueva. `W4-SS-04`: el Oracle rehace cuatro escenarios y el Coder ajusta
   comentarios y añade dos casos. `W4-PF-02`: el Coder retira el suelo y corrige su cita; el Oracle corrige el
   `boe_id` de su cabecera. `W4-PF-03`: el Coder retira el suelo y alinea dos esperados; el Oracle no cambia
   ninguna cifra y puede añadir el caso del cruce de Ceuta y Melilla. `W4-PF-06`: **los dos**, por el cambio
   de tipo del interno. `W4-IS-03`: **los dos**, por la variante que sale del enumerado.
8. **`src/` no se toca desde el Planner.** Los esqueletos y los módulos de cada rama conservan la metadata
   anterior dentro de su valla hasta que el Coder pegue la nueva; `scripts/check_repo.py` no compara esos
   ficheros con el fragmento, así que la tanda no se rompe por el desfase y la huella nueva es la que viaja en
   su prompt.
9. **`sources/` no se toca:** ninguna redacción nueva y ninguna instantánea histórica; `MANIFEST.json` sigue
   igual. El Estatuto de los Trabajadores y el reglamento del art. 146.3 siguen sin fijar, y por eso §1.3 y
   §7.1 dejan el dato en el llamador.
10. **Glosario.** `docs/glossary_proposals/W4-SS.md` estrena la entrada nueva y anota el significado de
    `adjusted_rate` y de `chosen_contribution_base`; `docs/glossary_proposals/W4-PF.md` cambia el tipo de
    `payment_on_account_base`; `docs/glossary_proposals/W4-IS.md` retira `SeverancePayments` del catálogo de
    constructores y pasa de trece a doce.
11. **Hallazgo colateral, fuera del alcance de este ADR.** La huella que `docs/ADR/025-arbitraje-sociedades-
    is04-is05.md` §1 declara para `W4-IS-04` (`637171cf…`), para `W4-IS-05` (`9c9f53f8…`) y para la unión de
    `sociedades` (`ff91ea38…`) **no está en el fragmento**: el commit `1ec13d42` cambió las `notes` y las
    `rounding_notes` de los dos tickets, pero su `catala_metadata` y su `catala_metadata_sha256` siguen siendo
    los anteriores (`206f9c2e…`, `203586b7…` y `64dcccf7…`, que es el valor de partida de la unión de este
    ADR). El recongelado de `W4-IS-04` y `W4-IS-05` está, por tanto, pendiente, y no se ejecuta aquí porque
    este encargo no reabre esos dos tickets: se registra para que el Integrador lo cierre antes de la Wave
    Gate.
12. **Riesgo asumido.** §0.2, §1.3, §3.1, §3.2, §3.4, §5.3, §6.2 y §7.2 son lecturas y no texto literal. Las
    más discutibles son la del ajuste del art. 146.3 como máximo (§1.3) y la de la letra l) como deducción
    hasta el importe integrado (§7.2): si el Manual práctico del Impuesto sobre Sociedades, una consulta
    vinculante de la DGT o una instrucción de la Tesorería General fijan otro criterio, se enmienda este ADR
    y se recongelan los tickets afectados. La de §3.1 no es una lectura sino el texto («será la base mínima
    del tramo 1»), y la de §0.2 es la regla que ADR 003 §4.1 ya tenía escrita.
