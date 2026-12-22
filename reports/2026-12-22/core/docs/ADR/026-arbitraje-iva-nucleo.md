# ADR-026: Arbitraje de la Oleada 4C — la base imponible del art. 78, las tres vías del art. 93, el suelo de la deducción del art. 96, el derecho del art. 97, los dos términos del art. 104.tres y el porcentaje del art. 105.tres

- **Fecha:** 2026-12-13
- **Estado:** Aceptado (el Planner de la Oleada 4C actúa como árbitro; cierra las nueve escaladas de la cola de
  `W4-IVA-01`, `W4-IVA-05`, `W4-IVA-06`, `W4-IVA-07`, `W4-IVA-09` y `W4-IVA-10` —seis dudas con `needs_adr` y
  tres cruces ciegos con «N fallidos de M»—)
- **Ámbito:** LIVA 37/1992 arts. 5.uno.e), 78.uno a 78.cuatro, 93.uno a 93.cinco, 94.uno y 94.dos, 96.uno a
  96.tres, 97.dos a 97.cuatro, 104.dos a 104.cuatro, 105.uno a 105.seis, 106.uno y 106.dos, 111.dos. Enmienda
  la congelación de `Iva_taxable_base` (`W4-IVA-01`), `Iva_deduction_right` (`W4-IVA-05`), `Iva_deduction_limits`
  (`W4-IVA-06`), `Iva_deduction_requirements` (`W4-IVA-07`), `Iva_prorrata_general` (`W4-IVA-09`) e
  `Iva_prorrata_special` (`W4-IVA-10`), y no la de los otros ocho tickets de la oleada
- **Fuentes:**
  - LIVA (`legalize-es`) fijada en `sources/MANIFEST.json` como `LIVA_37_1992`: `BOE-A-1992-28740`, commit
    `0867881142a53c353d9a33b19995bfa3eec1d349`, SHA-256
    `3bdbda4a0303edf10f8a9c4d5d6288fafacbe1deeef64412e1995d7bfc7b3b10`, 985.119 bytes, `last_updated`
    `2027-01-01`. Todas las citas están comprobadas contra ese fichero,
    `sources/liva_37_1992/2026/BOE-A-1992-28740.md`, y se dan por línea (`:NNNN`).
  - `docs/ADR/003-convenciones-de-modelado.md` §3 (redondeo único) y §4 (conservación del signo, suelo de las
    deducciones y precondiciones del llamador). §4.1 fija las dos reglas que este ADR aplica en la Parte 7: el
    signo se conserva salvo donde la ley lo manda, y **toda deducción en cuota** se acota en `$0`.
  - `docs/ADR/023-dudas-oracle-sociedades.md` §2: un sumando de base conserva su signo; el suelo `$0` no es una
    convención general de las salidas de tipo `money`.
  - `docs/ADR/014-dudas-planner-iva-nucleo.md`: la congelación de los catorce módulos y las decisiones
    transversales de la oleada (§2 redondeo del porcentaje, §6 los cinco agregados de la fracción del
    art. 104.dos, §10 los apartados no modelados). Este ADR no la reabre salvo donde la spec no fijaba un
    resultado.
  - `docs/ADR/022-dudas-oracle-iva-nucleo.md`: el precedente de método y, en lo que toca a esta tanda, §3.1 (la
    porción del art. 97.cuatro se aplica sobre la cuota repercutida), §3.3 (`deduction_period_is_open` solo se
    lee con documento rectificativo) y §3.4 (el booleano de requisitos documentales).
  - `docs/wave4_backlog/iva_nucleo.json`: el fragmento congelado, antes y después de este ADR.
  - Cierres de los seis tickets (`docs/ticket_reports/<ticket>__<rol>.json` en las ramas
    `wave-2c/<ticket>/<rol>`), leídos según el rol: el del Oracle **sin abrir** el código del Coder
    (`AGENTS.md` §5.2), y los del Coder, del Auditor y los dos lados del cruce en los tickets con escalada de
    recuento (`AGENTS.md` §5.13).

## Contexto

La cola de la Oleada 4C escaló nueve entregas de seis tickets del núcleo del IVA. Tres son recuentos del cruce
ciego (`W4-IVA-01`, `W4-IVA-06`, `W4-IVA-07`), una es un rechazo del Auditor (`W4-IVA-09`) y cinco son cierres
que piden ADR por una duda con `needs_adr` (`W4-IVA-05` y `W4-IVA-10`, cada uno en las dos ramas del ticket).
Detrás de las nueve hay seis preguntas de contrato y una regla de proceso:

1. **Qué entrega el llamador en cada campo del art. 78** y cuál de los dos lados leyó bien el reparto del
   interés por aplazamiento, la cuota del 78.cuatro y el nombre del booleano de la repercusión obligatoria
   (`W4-IVA-01`).
2. **Si el art. 93.dos es una vía autónoma del derecho a deducir** (`W4-IVA-05`).
3. **Si la deducción en cuota del art. 96 se acota en `$0`** y cómo se modela la concurrencia de dos vías de
   rescate (`W4-IVA-06`).
4. **Cómo se compone el derecho del art. 97.dos** cuando el documento cumple los requisitos y además es
   rectificativo (`W4-IVA-07`).
5. **De qué términos se resta el agregado no computable del art. 104.tres** (`W4-IVA-09`).
6. **Si el art. 105.tres, párrafo segundo, exige entradas nuevas** para el porcentaje del art. 111.dos
   (`W4-IVA-10`).
7. **Cómo se cuenta un cruce ciego** cuando el backend compilado aborta en la primera aserción fallida
   (`W4-IVA-10`, duda de proceso).

**Cómo se arbitró.** El árbitro lee los dos lados, que es justo lo que ninguno de los dos puede hacer
(`AGENTS.md` §5.2 limita al Oracle, no al árbitro). Para los tres tickets con escalada de recuento se ha rehecho
el cruce ciego a mano —`git worktree add --detach` sobre `main`, `git merge` de las dos ramas y
`clerk test --backend interpret` sobre los dos ficheros de tests—, porque el recuento que publica la cola sale de
los backends `ocaml`, `python` y `c` y **no es el número de divergencias**: esos tres abortan el programa de tests
en la primera aserción que falla y todas las que vienen detrás se cuentan como fallidas sin haberse ejecutado. El
recuento real está en la tabla de la Parte 8.1.

## Parte 1 — W4-IVA-01: el reparto del art. 78 entre la contraprestación, el interés y la cuota

El artículo tiene tres piezas que este ticket combina: el importe total de la contraprestación (`:3091`), las
partidas que se incluyen y las que no (`:3093-3133`) y la cuota no repercutida expresamente (`:3135-3141`).

### 1.1. El exceso del interés sobre el tipo usual de mercado ya está dentro de la contraprestación y no se suma

El art. 78.dos.1.º, párrafo segundo, excluye de la contraprestación «los intereses por el aplazamiento en el pago
del precio en la parte en que dicho aplazamiento corresponda a un período posterior a la entrega» (`:3097`); el
párrafo tercero acota qué es interés —«sólo tendrán la consideración de intereses las retribuciones de las
operaciones financieras de aplazamiento o demora en el pago del precio, exentas del impuesto en virtud de lo
dispuesto en el artículo 20, apartado uno, número 18., letra c) […] que se haga constar separadamente en la
factura» (`:3099`)— y el párrafo cuarto cierra el círculo:

> «En ningún caso se considerará interés la parte de la contraprestación que exceda del usualmente aplicado en el
> mercado para similares operaciones.» (`:3101`)

**Decisión.** `consideration_amount` es «el importe total de la contraprestación» del art. 78.uno (`:3091`), **con
el interés por aplazamiento y su exceso dentro**: es lo que el destinatario paga. `price_deferral_interest_amount`
es solo la parte que el precepto excluye —la que es retribución de una operación financiera de aplazamiento
exenta por el art. 20.uno.18.ª.c) y consta separadamente en factura— y es lo único que se resta.
`interest_excess_over_usual_market_amount` **no entra en la aritmética**: ni se suma ni se resta. La base es, con
los datos del caso más simple, 1.000,00 − 70,00 = 930,00.

**Fundamento.** El párrafo cuarto dice literalmente que el exceso es «parte de la contraprestación» y que «en
ningún caso» es interés. Si la contraprestación que el llamador entrega es el importe total del 78.uno, el exceso
ya está dentro de ella: sumarlo lo cuenta dos veces y restarlo lo excluiría cuando el precepto manda lo
contrario. La nota congelada del ticket ya lo decía —«por eso hay dos entradas, el interés y su exceso sobre el
tipo usual de mercado, y **solo la primera se resta**»—; el campo del exceso existe para que el llamador publique
el reparto y para que ninguna lectura posterior pueda restarlo, no para mover la base.

**Consecuencia.** El lado que sumaba el exceso devolvía 960,00 donde el texto da 930,00, y 1.030,00 donde da
1.000,00. El Oracle tenía razón en los dos casos.

### 1.2. La cuota del art. 78.cuatro no se suma nunca y se resta una sola vez cuando concurre una excepción

> «Cuando las cuotas del impuesto sobre el Valor Añadido que graven las operaciones sujetas a dicho tributo no se
> hubiesen repercutido expresamente en factura, se entenderá que la contraprestación no incluyó dichas cuotas.»
> (`:3135`)
>
> «Se exceptúan de lo dispuesto en el párrafo anterior: 1.º Los casos en que la repercusión expresa del impuesto no
> fuese obligatoria. 2.º Los supuestos a que se refiere el apartado dos, número 5.º de este artículo.»
> (`:3137-3141`)

**Decisión.** Hay tres estados y un solo ajuste:

| Situación | Ajuste sobre la base |
| :--- | :--- |
| No se repercutió expresamente y no concurre ninguna excepción | Ninguno: la cuota queda fuera de la base porque la contraprestación no la incluyó |
| Concurre la excepción 1.ª | Se resta `vat_quota_not_expressly_charged_amount` |
| Concurre la excepción 2.ª | Se resta `vat_quota_not_expressly_charged_amount` |
| Concurren las dos | Se resta **una sola vez** el mismo importe |

La cuota **no se suma nunca a la base**.

**Fundamento.** (i) El párrafo primero es una presunción que juega a favor de que la base sea la contraprestación
sin la cuota; sus excepciones solo dicen que **no se aplica esa presunción**, y entonces la cuota se entiende
comprendida en el importe pactado. (ii) Como el propio Impuesto está excluido del concepto de contraprestación
por el número 4.º del apartado dos —«excepto el propio Impuesto sobre el Valor Añadido» (`:3115`)—, la cuota que
la contraprestación comprende se aparta de la base: se resta. (iii) Las dos excepciones son dos caminos a la
misma exclusión y el importe a apartar es el mismo; sumar dos restas del mismo importe lo deduciría dos veces. El
caso en que concurren las dos lo prueba sin ambigüedad: con una contraprestación de 605,00 y una cuota de 210,00
la base es 395,00, no 290,00.

**Consecuencia.** El lado que sumaba la cuota devolvía 1.420,00 donde el texto da 1.210,00 y 605,00 donde da
395,00. El Oracle tenía razón en los seis casos del apartado cuatro.

### 1.3. `express_vat_repercussion_is_mandatory` publica el hecho del que depende la excepción, no su consecuencia

La duda del Oracle es de nombre: el campo se llama «la repercusión expresa del impuesto **es obligatoria**» y la
excepción 1.ª concurre «en los casos en que la repercusión expresa del impuesto **no fuese obligatoria**»
(`:3139`), de modo que el nombre y la excepción son negaciones la una de la otra.

**Decisión.** El nombre manda y **no cambia**: el campo es el hecho —si la repercusión expresa es obligatoria— y la
excepción 1.ª concurre cuando vale **falso**. La consecuencia es la de §1.2: con `verdadero` la presunción juega y
no hay resta; con `falso` la cuota se resta.

**Fundamento.** (i) Es la lectura que sobrevive a leer el código sin la nota: el booleano describe una
circunstancia de la operación, no una conclusión jurídica, y por eso se puede acreditar con los arts. 84, 86 y 88.
(ii) La nota del `consumes` decía lo contrario —«concurrencia de la excepción 1.ª»— y era la nota la que estaba
mal: con esa lectura, un campo llamado «es obligatoria» significaba «no es obligatoria». (iii) No se renombra el
campo porque renombrar un `input` congelado obliga a reescribir el `consumes` y los dos lados del cruce por un
problema que se arregla fijando el significado en la `catala-metadata`.

**Consecuencia.** Los seis casos del apartado cuatro del fichero del Oracle dan por buena la lectura de la nota del
`consumes` y deben invertir el booleano —el valor esperado de cada caso **no cambia**: 1.210,00 / 1.000,00 /
1.000,00 / 1.000,00 / 1.210,00 / 395,00—. La nota del `consumes` del fragmento se ha reescrito para que fije el
nombre y no la consecuencia.

### 1.4. La base del art. 78 conserva el signo

La duda baja del Oracle pregunta si la base debe acotarse en `$0` cuando las partidas excluidas superan la
contraprestación.

**Decisión.** **No se acota.** La base conserva el signo y una contraprestación que no cubre las exclusiones es un
error del llamador (ADR 003 §4.4), no un resultado que el módulo deba corregir. El art. 78 no contiene ninguna
frase que impida el resultado negativo, y ADR 003 §4.1 y ADR 023 §2 solo acotan donde el texto lo manda o en las
deducciones en cuota; la base imponible no es una deducción (Parte 7). Los tres casos de la clase `negative_money`
del fichero del Oracle —1.100,00, 750,00 y −550,00— son correctos y no se tocan.

### 1.5. Tabla del cruce del art. 78

`clerk test --backend interpret` sobre las dos ramas fusionadas da **9 fallos de 48 aserciones** (los 26 casos del
Oracle y los 22 del Coder) y los nueve están en el fichero del Oracle. En los nueve **el Oracle tiene razón**:

| # | Caso del Oracle | Módulo | Oracle | Cita | Corrección |
| :--- | :--- | ---: | ---: | :--- | :--- |
| 1 | `Art78Dos_Uno_Interest_Excess_Stays` | 960,00 | **930,00** | art. 78.dos.1.º, párrafo cuarto (`:3101`) | Coder: no sumar el exceso (§1.1) |
| 2 | `Art78Dos_Uno_Excess_Alone_Stays` | 1.030,00 | **1.000,00** | ídem | Coder: ídem |
| 3 | `Art78Cuatro_Quota_Not_Deducted_By_Default` | 1.420,00 | **1.210,00** | art. 78.cuatro, párrafo primero (`:3135`) | Coder: leer el booleano como §1.3 y no sumar la cuota (§1.2) |
| 4 | `Art78Cuatro_Exception_Uno_Quota_Deducted` | 1.210,00 | **1.000,00** | art. 78.cuatro, excepción 1.ª (`:3139`) | Coder: ídem, y restar la cuota |
| 5 | `Art78Cuatro_Exception_Dos_Resolution` | 1.420,00 | **1.000,00** | art. 78.cuatro, excepción 2.ª (`:3141`) | Coder: ídem |
| 6 | `Art78Cuatro_Exception_Dos_Only_Quota_Deducted` | 1.420,00 | **1.000,00** | ídem | Coder: ídem |
| 7 | `Art78Cuatro_Resolution_False_Same_Data` | 1.420,00 | **1.210,00** | art. 78.cuatro, párrafo primero (`:3135`) | Coder: ídem |
| 8 | `Art78Cuatro_Both_Exceptions_One_Deduction` | 605,00 | **395,00** | art. 78.cuatro, excepciones 1.ª y 2.ª (`:3139`, `:3141`) | Coder: restar una sola vez |
| 9 | `Full_Mix` | 6.325,51 | **6.305,51** | arts. 78.dos.1.º y 78.cuatro | Coder: ídem |

El «18 fallidos de 26» de la cola son **9 divergencias y 9 artefactos del aborto**: la primera aserción que falla es
la del noveno caso del fichero —`Art78Dos_Uno_Interest_Excess_Stays`, `oracle:370`—, de modo que ocho casos pasan y
los diecisiete que vienen detrás nunca se ejecutaron (8 + 1 + 17 = 26, y 1 + 17 = 18 «fallidos»). El intérprete, que
no aborta, da 9 fallos sobre 48 aserciones.

### 1.6. Qué cambia en `W4-IVA-01` y qué no

| Declaración | Cambio | ¿Interfaz? |
| :--- | :--- | :--- |
| `IvaTaxableBase` | Comentarios que fijan el contrato de `consideration_amount`, del par interés/exceso (§1.1), de la cuota del 78.cuatro y su resta única (§1.2), del booleano de la repercusión obligatoria (§1.3) y del signo de la base (§1.4) | No: ningún puerto cambia de nombre, tipo ni número |
| `consumes[express_vat_repercussion_is_mandatory].note` | Reescrita para fijar el nombre y no la consecuencia | No |

**Indicaciones al Coder.**
1. Quitar `interest_excess_over_usual_market_amount` de los importes que se incluyen: el exceso no se suma (§1.1).
   La base se compone de `consideration_amount`, más las partidas del 78.dos, menos el interés del 78.dos.1.º y las
   tres exclusiones del 78.tres.
2. Convertir la cuota del 78.cuatro en una **resta** y hacerla única: un solo sumando negativo que vale
   `vat_quota_not_expressly_charged_amount` cuando `express_vat_repercussion_is_mandatory` es falso o
   `transaction_is_resolved_with_retained_perceptions` es verdadero, y `$0` en el resto (§1.2). Dos `label`
   encadenados siguen siendo la forma correcta de expresarlo (ADR 003 §4.3); lo que cambia es el signo del
   resultado.
3. Leer el booleano como §1.3: `verdadero` = la repercusión es obligatoria = la presunción juega. No invertirlo.
4. No acotar la base en `$0` (§1.4) y no tocar los tres casos de `negative_money`.
5. Pegar en el módulo la `catala-metadata` nueva del fragmento, con su huella
   `eabbca6092595a35cdb3105970f7280e5133f60739c67276a7f5064cbfc73790`.

**Indicaciones al Oracle.**
1. El exceso sobre el tipo usual de mercado entra en `consideration_amount` y no se suma: los valores 930,00,
   1.000,00 y 6.305,51 son los del texto (§1.1).
2. La cuota del art. 78.cuatro no se suma nunca; cuando concurre una de las dos excepciones se resta, y con las
   dos concurrentes se resta una sola vez: 1.210,00 / 1.000,00 / 1.000,00 / 1.000,00 / 1.210,00 / 395,00 (§1.2).
3. El booleano `express_vat_repercussion_is_mandatory` significa lo que su nombre dice —la repercusión expresa es
   obligatoria—, de modo que **son sus seis escenarios del apartado cuatro los que deben invertir el valor del
   campo**: `verdadero` en el escenario sin excepción y en los de la excepción 2.ª, `falso` en el de la excepción
   1.ª y en el de las dos. Los importes esperados no cambian (§1.3).
4. La base no se acota en `$0`: los tres casos negativos son correctos y conviene añadir uno en que la
   contraprestación sea nula y las exclusiones positivas, para dejar fijado que el resultado es negativo y no un
   cero (§1.4).

**Indicaciones al Auditor.**
1. La base del art. 78 no lleva suelo `$0`: si el diff acota la salida, es un hallazgo (§1.4 y Parte 7).
2. La cuota del 78.cuatro no puede aparecer sumada en ninguna rama del módulo, y no puede haber dos sumandos
   negativos de la misma cuota cuando concurren las dos excepciones (§1.2).
3. El booleano de la repercusión obligatoria se lee como su nombre, no como el complementario (§1.3); la
   `catala-metadata` nueva lo dice en el comentario del `input`.

## Parte 2 — W4-IVA-05: el art. 93.dos es una vía autónoma y la vía de los arts. 111 a 113 no cesa al iniciarse la actividad

> «Uno. Podrán hacer uso del derecho a deducir los sujetos pasivos del Impuesto que tengan la condición de
> empresarios o profesionales de conformidad con lo dispuesto en el artículo 5 de esta Ley y hayan iniciado la
> realización habitual de entregas de bienes o prestaciones de servicios correspondientes a sus actividades
> empresariales o profesionales.
>
> No obstante lo dispuesto en el párrafo anterior, las cuotas soportadas o satisfechas con anterioridad al inicio de
> la realización habitual de entregas de bienes o prestaciones de servicios correspondientes a sus actividades
> empresariales o profesionales podrán deducirse con arreglo a lo dispuesto en los artículos 111, 112 y 113 de esta
> Ley.
>
> Dos. También podrán hacer uso del derecho a deducir los sujetos pasivos del Impuesto que realicen con carácter
> ocasional las entregas de los medios de transporte nuevos a que se refiere el artículo 25, apartados uno y dos de
> esta Ley.» (`:4055`, `:4057`, `:4059`)

### 2.1. El art. 93.dos es una vía autónoma: no exige el inicio de la actividad habitual

**Decisión.** `may_exercise_deduction_right` es verdadero cuando concurre **cualquiera** de las tres vías:
empresario o profesional con la actividad habitual iniciada; cuotas soportadas antes del inicio, por los arts. 111
a 113; o entrega ocasional de los medios de transporte nuevos de los arts. 25.uno y dos. La tercera **basta por sí
sola**.

**Fundamento.** (i) El precepto abre el apartado con «También podrán hacer uso del derecho a deducir», que añade un
sujeto a los del apartado anterior en lugar de matizarlos; el apartado dos del art. 94 lo confirma al decir que
«los sujetos pasivos comprendidos en el apartado dos del artículo anterior **únicamente** podrán deducir el impuesto
soportado o satisfecho por la adquisición de los medios de transporte que sean objeto de la entrega» (`:4103`): si
la vía del 93.dos no existiera como clase propia, ese límite no tendría sujeto. (ii) El entregante ocasional es
empresario o profesional por el art. 5.uno.e) —«Quienes realicen a título ocasional las entregas de medios de
transporte nuevos exentas del Impuesto en virtud de lo dispuesto en el artículo 25, apartados uno y dos de esta
Ley»—, con el límite del párrafo siguiente: «sólo tendrán dicha condición a los efectos de las entregas de los
medios de transporte que en ella se comprenden» (`:365`, `:367`). Por eso el llamador entrega
`is_business_or_professional` **verdadero** en ese supuesto y la combinación «entrega ocasional sin ser empresario»
no es un caso de la Ley.

**Quién tenía razón.** El Oracle: su escenario —empresario reputado por el art. 5.uno.e), actividad habitual no
iniciada, entrega ocasional— da derecho y así lo afirma. El módulo ya lo cumple; la spec era la que no lo declaraba
y ahora lo declara.

### 2.2. La vía de los arts. 111 a 113 rige desde que existen cuotas anteriores al inicio, y no cesa al iniciarse la actividad

El párrafo segundo del art. 93.uno dice que las cuotas soportadas «con anterioridad al inicio […] podrán deducirse
con arreglo a lo dispuesto en los artículos 111, 112 y 113» (`:4057`) y el art. 112 ordena «regularizar» esas
deducciones con el porcentaje definitivo de los cuatro primeros años (`:4569-4571`).

**Decisión.** `deduction_under_articles_111_to_113_applies` publica si la cuota se rige por esa vía: verdadero
cuando el sujeto es empresario o profesional **y existen cuotas anteriores al inicio**, sin leer si la actividad
habitual se ha iniciado ya. El párrafo segundo no condiciona la vía a que el inicio no se haya producido: lo que
caracteriza la cuota es el momento en que se soportó, y su regularización posterior es justamente el objeto del
art. 112.

**Quién tenía razón.** El Oracle tenía razón al pedir que la marca no dependiera de un hecho posterior; el módulo la
condicionaba además a que la actividad no estuviera iniciada. La corrección es quitar esa condición y no toca
ningún importe: el caso mixto del fichero del Oracle solo asevera `may_exercise_deduction_right`.

### 2.3. `quotas_without_intention_of_business_use` es la cuota prorrateable del art. 93.cinco, no la exclusión del art. 93.cuatro

El art. 93.cuatro niega la deducción, «en ninguna medida ni cuantía», de las cuotas soportadas «sin la intención de
utilizarlos en la realización de actividades empresariales o profesionales, aunque ulteriormente dichos bienes o
servicios se afecten total o parcialmente a las citadas actividades» (`:4063`); el art. 93.cinco regula la
imputación de las cuotas de bienes destinados **simultáneamente** a operaciones sujetas y no sujetas
(`:4065-4075`).

**Decisión.** El importe del scope es la cuota a la que se aplica la proporción del art. 93.cinco. Las cuotas del
art. 93.cuatro no entran en el scope: no son deducibles en ninguna medida y su exclusión es una precondición del
llamador, que no las entrega. El nombre del campo no cambia —renombrarlo obligaría a reescribir el `consumes` y el
contrato de los dos lados— y su significado queda fijado en el comentario del `input` del fragmento.

**Quién tenía razón.** El Coder al preguntarlo y el Oracle al no aseverar la exclusión absoluta por esta vía: la
spec no lo decía y ahora lo dice.

### 2.4. Las otras dudas del mismo lote

1. **Art. 93.uno, párrafo primero** (el requisito es empresario **y** actividad iniciada): el módulo y el Oracle
   coinciden y la lectura es literal (`:4055`). Sin cambio.
2. **Art. 93.uno, párrafo segundo como excepción que concede** (y no como prohibición): el texto dice «podrán
   deducirse» (`:4057`) y el art. 111.uno lo repite (`:4541`). Sin cambio; el escenario de cuotas previas sin
   actividad iniciada espera `(true, true)` y está bien.
3. **Art. 93.cinco, cálculo provisional con los datos del año precedente** (duda `baja` del Coder): la proporción
   «podrá determinarse provisionalmente atendiendo a los datos del año natural precedente, sin perjuicio de la
   regularización» (`:4069`). La interfaz no lleva interruptor de ejercicio ni de regularización, de modo que los
   tres importes entran ya referidos al año que se liquida y la vía provisional no se modela. Sin cambio.
4. **Art. 94.uno.1.º, letras b), c) y d)** (duda media del Oracle): la enumeración `IvaDestinationOperationClass`
   solo distingue los tres números del apartado uno y una exportación exenta del art. 21 no tiene clase propia. El
   derecho se resuelve igual en las dos lecturas, así que la duda no cambia ningún importe y no se amplía la
   enumeración: hacerlo obligaría a relanzar los dos lados por un nombre. La clase
   `TaxableAndNotExemptOperationInTheTerritory` se lee como «operación del número 1.º», que es lo que su comentario
   dice.
5. **Art. 94.tres, frontera `$0`** (duda `baja` del Oracle): admitir una deducción de cero es una convención y no
   texto legal; el escenario solo asevera `admissible_amount = $0.00` y no la bandera. Sin cambio.

### 2.5. Qué cambia en `W4-IVA-05` y qué no

| Declaración | Cambio | ¿Interfaz? |
| :--- | :--- | :--- |
| `IvaDeductionTaxpayerRequirement` | Comentarios: las tres vías autónomas (§2.1), la reputación del art. 5.uno.e) y el alcance no caducable de la vía de los arts. 111 a 113 (§2.2) | No |
| `IvaActivityAllocationDeduction` | Comentario: el importe es la cuota prorrateable del art. 93.cinco, no la exclusión del 93.cuatro (§2.3) | No |

**Indicaciones al Coder.**
1. `may_exercise_deduction_right` = `is_business_or_professional and (has_started_habitual_activity or
   delivers_new_transport_means_occasionally or quotas_supported_before_start_of_activity)`: la entrega ocasional es
   vía propia y no exige el inicio habitual (§2.1).
2. `deduction_under_articles_111_to_113_applies` = `is_business_or_professional and
   quotas_supported_before_start_of_activity`: sin leer si la actividad se ha iniciado (§2.2).
3. El importe de `IvaActivityAllocationDeduction` es la cuota a la que se aplica la proporción del art. 93.cinco; el
   comentario del fragmento ya lo dice y conviene que el del módulo lo repita (§2.3).
4. Pegar en el módulo la `catala-metadata` nueva, huella
   `2dc431d17e7436ff37f27596b4171d3574acff8963dc006827d49937fa4383de`.

**Indicaciones al Oracle.**
1. El art. 93.dos concede el derecho por sí solo: en el año de entrega ocasional de medios de transporte nuevos, con
   la actividad habitual no iniciada y el sujeto reputado empresario por el art. 5.uno.e), el derecho se ejerce y
   así debe aseverarse (§2.1). Los dos literales son del texto: el «También podrán hacer uso del derecho a deducir»
   del apartado dos y el «sólo tendrán dicha condición a los efectos de las entregas de los medios de transporte que
   en ella se comprenden» del art. 5.uno.e).
2. La marca de la vía de los arts. 111 a 113 no depende del inicio de la actividad: lo que la abre es haber soportado
   la cuota antes del inicio, y el art. 112 regulariza después esas deducciones. Puede aseverarse `verdadero`
   también en el escenario en que la actividad ya está iniciada y existen cuotas previas (§2.2).
3. El importe del scope del art. 93.cinco es la cuota de los bienes utilizados conjuntamente en operaciones sujetas y
   no sujetas: no se prueba la exclusión absoluta del art. 93.cuatro por esta entrada, porque esa cuota no se deduce
   en ninguna medida y no se entrega al scope (§2.3).

**Indicaciones al Auditor.**
1. Una condición `not has_started_habitual_activity` en la marca de los arts. 111 a 113 es un hallazgo (§2.2).
2. Si el módulo aplica la proporción del art. 93.cinco a una cuota que el llamador declara «sin intención de
   afectación», el comentario del contrato debe remitir a §2.3 y no a una exclusión que el módulo no practica.
3. Ninguna condición negativa artificial puede usarse para silenciar la concurrencia de las tres vías
   (`AGENTS.md` §1.2): se suman con `or`.

## Parte 3 — W4-IVA-06: la deducción en cuota se acota en `$0` y las vías de rescate del art. 96 no son excluyentes

### 3.1. `deductible_amount` con cuota soportada negativa vale `$0.00`

El art. 96.uno excluye «en ninguna proporción» las cuotas de las cinco clases que enumera (`:4169`) y sus apartados
dos y tres exceptúan y remiten a la prorrata (`:4191-4199`). Ninguna de sus letras se ocupa de una cuota soportada
negativa, que es un dato fuera de dominio —una rectificación de compra—.

**Decisión.** `deductible_amount` se acota en `$0.00`: una cuota soportada de −1.000,00 con la deducción reconocida
devuelve `$0.00`.

**Fundamento.** Es la regla transversal ya decidida y no una lectura nueva: ADR 003 §4.1 —«toda deducción en cuota
[…] es una minoración y su importe nunca es negativo: si una entrada fuera de dominio […] diera un resultado
negativo, la salida se acota en `$0`»— y la chuleta de `scripts/orchestrate_wave2.py`, que la resume en «suelo `$0`
en toda deducción **en cuota**». El importe deducible de este scope es exactamente eso, y la misma decisión ya la
aplica la prorrata general del mismo bloque de IVA. No hay contradicción con ADR 023 §2: esa regla protege los
**sumandos de base**, que aquí no existen (Parte 7).

**Quién tenía razón.** El Oracle. El módulo devolvía −1.000,00.

### 3.2. Dos vías de rescate concurrentes no levantan `Conflict`: son la disyunción que la Ley enuncia

Las excepciones del art. 96 son hechos independientes que pueden concurrir sobre la misma cuota: las letras a) y b)
del número 5.º (`:4185`, `:4187`), el número 6.º (`:4189`) y los tres números del apartado dos (`:4193-4197`). El
art. 96.dos, además, empieza «Se exceptúan de lo dispuesto en el apartado anterior» (`:4191`), de modo que su
concurrencia con una excepción del apartado uno no es una prelación sino una acumulación de causas de deducibilidad.

**Decisión.** La regla se escribe de forma que **no pueda levantar `Conflict`** y sin condiciones negativas: una
cadena de `exception` con la misma consecuencia —`deduction_allowed = true`— resuelve la disyunción que la Ley
enuncia, porque cada eslabón es más específico que el anterior y todos llevan al mismo valor. Prohibido modelar dos
de esas causas como `exception` hermanas del mismo `label` y prohibido silenciar la concurrencia con `not condición`
(`AGENTS.md` §1.2 y ADR 003 §4.3). La consecuencia es que la concurrencia de dos vías nunca es un error de
ejecución: es verdadero.

**Quién tenía razón.** Los dos, y por eso no hay nada que corregir en este punto: el diseño encadenado ya no levanta
la excepción que el cruce anterior devolvía sin localización de aserción. El ADR lo fija para que no vuelva a
plantearse.

### 3.3. `destined_to_be_delivered_for_consideration` cubre los números 2.º y 3.º del art. 96.dos

Los dos números describen el mismo hecho —que el bien o el servicio se destine a una entrega o prestación a título
oneroso— aplicado a bienes en el número 2.º y a servicios en el 3.º (`:4195`, `:4197`). La interfaz tiene un solo
booleano.

**Decisión.** El campo cubre los dos números del apartado dos. No se añade una entrada para los servicios: el hecho
que decide la deducibilidad es el mismo y separarlo obligaría a relanzar los dos lados por un nombre, cuando el
texto no distingue la consecuencia.

### 3.4. Las dudas del mismo cierre

1. **Art. 96.tres** (`prorrata_rule_applies`): se lee como «se reconoce una deducción de los arts. 95 y 96» (ADR
   022, dudas del mismo lote, punto 3) y no como constante verdadera. Sin cambio.
2. **Art. 95.tres, reglas 2.ª y 3.ª, con grado efectivo superior a 1**: un grado de utilización del 101 por 100 es un
   dato fuera de dominio; la fracción aplicada se acota en `[0, 1]` (ADR 003 §3.e.2) y el grado efectivo se compara
   con ella tal como llega, sin acotarlo, porque el llamador no puede acreditar más uso que el total (ADR 003 §4.4).
   El Oracle no asevera ese caso y hace bien. Sin cambio.
3. **Art. 7, números 2.º y 4.º, y art. 95.cuatro**: el art. 7 no está fijado en el ticket y los accesorios del
   art. 95.cuatro entran ya calificados por el llamador (ADR 003 §4.2). Sin entrada nueva: fijar el art. 7 y sus
   umbrales es otra tanda.

### 3.5. Qué cambia en `W4-IVA-06` y qué no

| Declaración | Cambio | ¿Interfaz? |
| :--- | :--- | :--- |
| `IvaNonDeductibleExpenses` | Comentarios: suelo `$0` de la deducción (§3.1), concurrencia sin `Conflict` de las excepciones (§3.2) y alcance del booleano de entrega onerosa (§3.3) | No |
| `IvaAffectationDeduction`, `IvaInvestmentGoodsAffectationDeduction` | Sin cambios | No |

**Indicaciones al Coder.**
1. Acotar `deductible_amount` en `$0.00` con `Money.max of $0, (…)` y citar en el comentario la regla que lo manda,
   como exige ADR 003 §4.1: aquí es la regla de las deducciones en cuota, no una cita del art. 96 (§3.1).
2. No convertir en hermanas dos causas del art. 96: la cadena de `exception` con la misma consecuencia es la forma
   correcta y no levanta `Conflict` (§3.2).
3. Pegar en el módulo la `catala-metadata` nueva, huella
   `597a1183476f8bc09e9cc7ce49538318a7c7c5087cfdb22e2439c0641afffa72`.

**Indicaciones al Oracle.**
1. La cuota soportada negativa con la deducción reconocida devuelve `$0.00`: la deducción en cuota nunca es negativa
   (ADR 003 §4.1; §3.1). La frontera `$0` de la clase `negative_money` se prueba con ese caso y con el de la cuota
   negativa excluida, que ya da `$0.00`.
2. La concurrencia de dos causas de deducibilidad del art. 96 —una letra del número 5.º con el número 6.º, o
   cualquiera de ellas con el apartado dos— no es un error: la consecuencia es que la cuota se deduce, y conviene un
   caso que lo asevere con los dos booleanos a la vez (§3.2).
3. Los bienes del número 2.º del apartado dos y los servicios del número 3.º comparten el campo
   `destined_to_be_delivered_for_consideration`; los dos se prueban con él (§3.3).

**Indicaciones al Auditor.**
1. Un `Money.max of $0` ausente en `deductible_amount` es un hallazgo (§3.1); uno presente en las otras salidas, sin
   precepto que lo mande, también (Parte 7).
2. Dos `exception` hermanas del mismo `label` en el art. 96, o una condición `not` que evite la concurrencia, es un
   hallazgo (`AGENTS.md` §1.2 y §3.2).

## Parte 4 — W4-IVA-07: el derecho del art. 97.dos se compone con una disyunción, no con un condicional doble

> «Los documentos anteriores que no cumplan todos y cada uno de los requisitos establecidos legal y reglamentariamente
> no justificarán el derecho a la deducción, salvo que se produzca la correspondiente rectificación de los mismos. El
> derecho a la deducción de las cuotas cuyo ejercicio se justifique mediante un documento rectificativo sólo podrá
> efectuarse en el período impositivo en el que el empresario o profesional reciba dicho documento o en los siguientes,
> siempre que no haya transcurrido el plazo al que hace referencia el artículo 100 de esta Ley […]» (`:4225`)

### 4.1. La composición del derecho

**Decisión.**

```
deduction_exercisable =
    document_meets_legal_and_regulatory_requirements
    or (document_is_rectified and deduction_period_is_open)
```

El plazo no se lee cuando el documento cumple los requisitos, aunque el llamador afirme además que hay
rectificación.

**Fundamento.** El plazo del segundo inciso se predica de «las cuotas **cuyo ejercicio se justifique mediante un
documento rectificativo**» (`:4225`): si el documento original ya cumple todos los requisitos, su ejercicio no se
justifica mediante un documento rectificativo y la condición no le alcanza. Es la lectura que ADR 022 §3.3 ya fijó
y este ADR la repite porque la composición del módulo volvía a encadenarla como un condicional.

**Quién tenía razón.** El Oracle. El módulo devolvía `false` en el caso del documento conforme y rectificado con el
período cerrado, donde el texto da `true`.

### 4.2. `deductible_amount` no se condiciona al derecho

**Decisión.** `deductible_amount` es el techo del art. 97.tres sobre lo reclamado —`Money.min` de
`requested_deduction_amount` y el límite del 97.cuatro, con suelo `$0`— y no se condiciona a
`deduction_exercisable`. El llamador que compone las dos salidas no deduce nada cuando el derecho no se ejerce.

**Fundamento.** El art. 97.tres limita la **cuantía** —«En ningún caso será admisible el derecho a deducir en
cuantía superior a la cuota tributaria expresa y separadamente consignada» (`:4227`)— y el 97.uno y el 97.dos
gobiernan el **ejercicio**. Son dos magnitudes distintas y ADR 022 §3.1 ya fijó el techo; el condicional que la
duda del Oracle describe haría que la misma salida significara dos cosas. Sin cambio en el contrato: la duda se
cierra como lectura, no como enmienda.

### 4.3. Qué cambia en `W4-IVA-07` y qué no

| Declaración | Cambio | ¿Interfaz? |
| :--- | :--- | :--- |
| `IvaDeductionFormalRequirements` | Comentario con la fórmula del derecho y con el alcance del techo (§4.1 y §4.2) | No |
| `IvaDeductionAccrual` | Sin cambios (ADR 022 §3.2) | No |

**Indicaciones al Coder.**
1. Escribir el derecho como la disyunción de §4.1: `(document_meets_legal_and_regulatory_requirements or
   document_is_rectified) and (if document_is_rectified then deduction_period_is_open else true)` **no** es la fórmula
   del precepto, porque hace depender del plazo a un documento que ya cumple los requisitos.
2. Mantener el techo del art. 97.tres sin condicionarlo al derecho y con el suelo `$0` de la deducción en cuota
   (§4.2 y Parte 7).
3. Pegar en el módulo la `catala-metadata` nueva, huella
   `de497a6203dce4d4bba7081d7afbd0f3241497890eca0dfa30cb2bc324e4fa98`.

**Indicaciones al Oracle.**
1. El caso del documento que cumple todos los requisitos y además es rectificativo con el período cerrado da derecho:
   el plazo del art. 97.dos solo alcanza a la cuota cuyo ejercicio se justifica mediante documento rectificativo
   (§4.1). Conviene conservar los dos casos que lo distinguen del documento defectuoso rectificado con el período
   cerrado, que no da derecho.
2. `deductible_amount` es el techo del art. 97.tres y se asevera aunque el derecho no se ejerza; la composición de
   las dos salidas es del llamador (§4.2).

**Indicaciones al Auditor.**
1. Una composición del derecho que haga intervenir `deduction_period_is_open` con el documento conforme es un
   hallazgo (§4.1).
2. Condicionar `deductible_amount` al derecho también lo es: el precepto limita la cuantía, no el ejercicio (§4.2).

## Parte 5 — W4-IVA-09: el agregado del art. 104.tres se resta de los dos términos y la entrada se parte

> «Tres. Para la determinación del porcentaje de deducción no se computarán en ninguno de los términos de la
> relación: […] 4.º El importe de las operaciones inmobiliarias o financieras que no constituyan actividad
> empresarial o profesional habitual del sujeto pasivo. […] Tendrán la consideración de operaciones financieras a
> estos efectos las descritas en el artículo 20, apartado uno, número 18.º de esta Ley, incluidas las que no gocen
> de exención.» (`:4383`, `:4391`, `:4395`)

### 5.1. La premisa de la spec es falsa y el agregado tiene dos términos

La nota congelada del ticket dice que las seis clases del art. 104.tres entran como «un único importe no
computable, porque el precepto las excluye con el mismo efecto», y el módulo lo resta una sola vez y solo del
denominador. Esa premisa se apoya en que esas operaciones «tampoco originan derecho», y el texto la desmiente: las
operaciones financieras del número 4.º incluyen «las que no gocen de exención» (`:4395`), que por el art. 94.uno.1.º
a) son entregas «sujetas y no exentas del Impuesto» (`:4089`) y por tanto **sí** originan el derecho a deducir; y
las entregas de bienes de inversión del número 3.º (`:4389`) también figurarían en el numerador cuando se hubieran
utilizado en la actividad. El agregado no es un subconjunto del término de las operaciones sin derecho.

**Decisión.** Se mantiene un único agregado —`operations_not_computable_amount`, que se **resta de los dos
términos**— y se añade **un campo** que declara la parte del agregado que figuraba en el numerador:

```
numerator   = max($0, operations_granting_deduction_amount
                       + consideration_to_taxable_base_adjustment_granting
                       - operations_not_computable_granting_amount)
denominator = max($0, operations_granting_deduction_amount
                       + operations_not_granting_deduction_amount
                       + consideration_to_taxable_base_adjustment_granting
                       + consideration_to_taxable_base_adjustment_not_granting
                       - operations_not_computable_amount)
```

`operations_not_computable_granting_amount` es un dato del llamador, comprendido entre `$0` y
`operations_not_computable_amount`; el resto del agregado es la parte que solo figuraba en el denominador.

**Fundamento.** (i) «Ninguno de los términos» es literal: el importe excluido sale del numerador y del denominador.
(ii) Un solo importe **no basta** para aplicar el precepto, porque el mismo importe excluido cambia la fracción
según de qué término salga: con 1.000,00 de operaciones con derecho de las que 200,00 son no computables y 1.000,00
sin derecho, la fracción es 100 × 800,00 ÷ 1.800,00 = 44,44 → **45**, mientras que si el agregado se restara solo
del denominador saldría 100 × 1.000,00 ÷ 1.800,00 = 55,56 → **56**. Sin el reparto, el módulo no puede saber cuál de
las dos cifras es la del texto. (iii) El reparto es una entrada nueva y no un renombre: sustituir
`operations_not_computable_amount` por dos campos habría roto el `consumes` del ticket y la comprobación de
contratos, mientras que añadir el desglose deja el agregado donde estaba y hace explícita la parte que el precepto
obliga a distinguir.

**Quién tenía razón.** El Auditor. Su rechazo describe el defecto exacto —«el numerador se queda con importes que el
precepto excluye»— y su corrección es la que este ADR adopta, con la precisión de que el reparto se declara y no se
deduce.

### 5.2. Los casos del Oracle que hoy no distinguen

El caso `Test_Oracle_IVA_W4IVA09_104_Not_Computable_From_Denominator` (numerador 900,00, sin derecho 200,00, no
computable 100,00 → 90) fija el resultado correcto **solo** porque supone que el importe no computable está en el
término de las operaciones sin derecho. Con el reparto, se declara con `operations_not_computable_granting_amount =
$0.00` y sigue dando 90; el caso que el precepto exige y hoy no existe es el simétrico, con el importe en el
numerador, que da 45.

### 5.3. `full_deduction_applies` publica la dispensa, no la deducción íntegra

Duda `baja` del Auditor: el booleano exige la concurrencia de `prorrata_rule_applies` y del destino a los
autoconsumos del art. 9.1.º c) y d) (`:4343`), de modo que vale `false` cuando no hay actividad mixta.

**Decisión.** Se mantiene y se precisa en el comentario de la salida: lo que se afirma es que opera la dispensa del
apartado dos —que presupone el límite del apartado uno—, no que la deducción resultante sea íntegra. Sin prorrata la
deducción ya es íntegra por el régimen general (el art. 104.uno solo limita «en los casos de aplicación de la regla
de prorrata general», `:4365`).

### 5.4. Qué cambia en `W4-IVA-09` y qué no

| Declaración | Cambio | ¿Interfaz? |
| :--- | :--- | :--- |
| `IvaGeneralProrrataPercentage` | **Se añade** `operations_not_computable_granting_amount` (`money`); comentarios que fijan que el agregado se resta de los dos términos (§5.1) | **Sí**: un `input` nuevo |
| `IvaProrrataApplicability` | Comentario de `full_deduction_applies` (§5.3) | No |

**Indicaciones al Coder.**
1. Numerador: `max($0, operations_granting_deduction_amount + adjustment_granting −
   operations_not_computable_granting_amount)`. Denominador: los cuatro agregados menos
   `operations_not_computable_amount`, acotado en `$0`. La nota de modelado que afirma que el agregado no computable
   «se resta del denominador y no del numerador: son operaciones que tampoco originan derecho» debe reescribirse: es
   falsa para el número 4.º del art. 104.tres (§5.1).
2. El agregado no computable deja de ser un sustraendo único del denominador y pasa a serlo de los dos términos, con
   la parte del numerador declarada por el llamador.
3. La acotación de la fracción en `[0, 1]` puede quedarse como cota defensiva, pero deja de ser necesaria: con el
   reparto, el numerador no supera al denominador por construcción. Si se queda, su comentario no puede justificarla
   ya con un agregado no computable mayor que el término de las operaciones sin derecho.
4. Pegar en el módulo la `catala-metadata` nueva, huella
   `a41beb59bcd52c816c7b7757feb6432f379e08b9f2358b31cebee05ef77b3f69`.

**Indicaciones al Oracle.**
1. El agregado del art. 104.tres se resta de los dos términos de la relación («no se computarán en ninguno de los
   términos», art. 104.tres). El caso del importe no computable que figura en el término de las operaciones sin
   derecho sigue dando 90; debe declararse con `operations_not_computable_granting_amount = $0.00` (§5.1 y §5.2).
2. Falta el caso simétrico, que es el que el precepto obliga a distinguir: 1.000,00 de operaciones con derecho de las
   que 200,00 son no computables, 1.000,00 sin derecho y el agregado de 200,00 declarado íntegramente en el numerador
   → 100 × 800,00 ÷ 1.800,00 = 44,44… → **45** (§5.1).
3. El número 4.º del art. 104.tres excluye también las operaciones financieras «que no gocen de exención», que sí
   originan el derecho por el art. 94.uno.1.º a): conviene un caso con una operación financiera no exenta que no
   compute en ninguno de los dos términos (§5.1).
4. `full_deduction_applies` publica la dispensa del art. 102.dos y exige la regla del apartado uno (§5.3).

**Indicaciones al Auditor.**
1. El numerador no puede quedarse con importes del agregado del art. 104.tres: si el diff resta el agregado solo del
   denominador, es el hallazgo que ya se rechazó (§5.1).
2. La nota de modelado que justifique la resta unilateral con «son operaciones que tampoco originan derecho» es un
   hallazgo: el número 4.º incluye las financieras no exentas, que sí lo originan (§5.1).
3. La `catala-metadata` del módulo debe traer el `input` nuevo; si no lo trae, el contrato no es el congelado (§5.4).

## Parte 6 — W4-IVA-10: el porcentaje del art. 111.dos es un dato del llamador y no se calcula desde las operaciones del año

> «Tres. En los supuestos de inicio de actividades empresariales o profesionales […] el porcentaje provisional de
> deducción aplicable durante el año en que se comience la realización de las entregas de bienes y prestaciones de
> servicios correspondientes a la actividad de que se trate será el que se hubiese determinado según lo previsto en el
> apartado dos del artículo 111 de esta Ley.
>
> En los casos en que no se hubiese determinado un porcentaje provisional de deducción según lo dispuesto en el
> apartado dos del artículo 111 de esta Ley, el porcentaje provisional a que se refiere el párrafo anterior se fijará
> de forma análoga a lo previsto en dicho precepto.» (`:4435`, `:4437`)

> «Dos. Las deducciones a las que se refiere el apartado anterior se practicarán aplicando el porcentaje que proponga
> el empresario o profesional a la Administración, salvo en el caso de que esta última fije uno diferente en atención
> a las características de las correspondientes actividades empresariales o profesionales.» (`:4545`)

### 6.1. No hace falta ninguna entrada nueva: «de forma análoga» remite a la misma propuesta, no a un cálculo

**Decisión.** `activity_start_provisional_percentage` es el porcentaje del art. 111.dos —el que propone el sujeto
pasivo o el que fija la Administración— y su ausencia significa que ese porcentaje no se ha determinado. Que el año
sea de inicio y el porcentaje no esté determinado es un **error del llamador** (ADR 003 §4.4): el módulo no lo
inventa ni lo estima desde las operaciones del año, y no gana entradas nuevas.

**Fundamento.** El art. 111.dos **no contiene ninguna regla de cálculo**: la magnitud es «el porcentaje que proponga
el empresario o profesional a la Administración», o el que esta fije en su lugar. «De forma análoga a lo previsto en
dicho precepto» remite, por tanto, a la misma fuente —la propuesta del sujeto pasivo— y no a una estimación con las
operaciones del año, que el precepto no autoriza en ningún momento. El art. 111.dos está además sujeto a las
regularizaciones de los arts. 112 y 113 (`:4547`), que es lo que la marca de provisional del apartado dos significa.
Pedir «las operaciones del año» habría sido inventar una regla de cálculo que la Ley no contiene y que además la
haría depender de datos que en el año de inicio todavía no existen.

**Quién tenía razón.** El Coder. El Oracle pedía una entrada nueva para un cálculo que el precepto no manda hacer.

### 6.2. El año de inicio manda sobre la solicitud del art. 105.dos

Duda `baja` del Coder: cuando concurren el inicio de actividad y la solicitud de un porcentaje distinto por
circunstancias significativas, ¿cuál gana?

**Decisión.** El año de inicio. `previous_year_definitive_percentage` es el porcentaje que el art. 105.dos
desplaza —«un porcentaje provisional distinto **del establecido en el apartado anterior**» (`:4433`)—, y en el año
de inicio no hay porcentaje del año precedente que desplazar: el que rige es el del art. 111.dos por el apartado
tres (`:4435`). La solicitud del apartado dos conserva su efecto en los años siguientes.

**Quién tenía razón.** El Coder, con una razón mejor que la que su cierre daba: no es una prelación por orden de
apartados, sino que el apartado dos solo desplaza el porcentaje del apartado uno.

### 6.3. La regularización del art. 105.cuatro es la diferencia con lo provisionalmente practicado

Duda `baja` del Coder: sin porcentaje provisional aplicado, el módulo publica como regularización la deducción
definitiva entera.

**Decisión.** Se mantiene: la regularización es la diferencia entre la deducción definitiva y la provisionalmente
practicada, con su signo, y cuando no se practicó ninguna —supuesto que el régimen no prevé, porque los apartados uno
a tres del art. 105 siempre determinan un porcentaje— es la deducción definitiva entera. El apartado cuatro manda
«practicará la consiguiente regularización de las deducciones provisionales» (`:4439`) y la diferencia contra cero es
el importe entero.

### 6.4. Las cuotas de los arts. 95 y 96 van comprendidas en las tres clases del art. 106.uno

Duda media del Coder: si el llamador ya las excluyera de los tres agregados, la resta sería doble.

**Decisión.** Las tres magnitudes del art. 106.uno reparten las cuotas **por destino** —íntegramente deducibles, no
deducibles, y en parte— y la exclusión de los arts. 95 y 96 es un corte transversal que no coincide con ese reparto:
por eso el art. 106.dos las saca aparte, «en ningún caso podrán ser objeto de deducción las cuotas no deducibles en
virtud de lo dispuesto en los artículos 95 y 96» (`:4459`), y por eso el importe se resta una sola vez del conjunto
antes de aplicar el porcentaje. El llamador no las excluye de los tres agregados. La nota congelada del ticket ya lo
decía así y se mantiene.

### 6.5. La ventana de los tres años del art. 105.cinco la elige el llamador

Duda `baja` del Coder: el módulo recibe los dos agregados de los tres últimos años con operaciones y no los importes
año a año.

**Decisión.** Sin cambio. El art. 105.cinco (`:4441`) no añade ninguna magnitud nueva: el porcentaje es «el que
globalmente corresponda al conjunto de los tres últimos años naturales en que se hubiesen realizado operaciones», y
la selección de esos años y la exclusión de los años sin operaciones son hechos del llamador (ADR 003 §4.2).
Recibir los importes año a año sería una entrada que el módulo no necesita para nada más.

**Indicaciones al Coder.**
1. Pegar en el módulo la `catala-metadata` nueva, huella
   `a2377a41a1d77baf065d01040e34d30515cd4ee4776851d370b78d1a316dbd95`, y no añadir ninguna entrada para las
   operaciones del año ni para el porcentaje del art. 111.dos (§6.1).
2. Mantener la prioridad del año de inicio sobre la solicitud del art. 105.dos (§6.2) y la regularización como
   diferencia con lo provisionalmente practicado (§6.3), y restar las cuotas de los arts. 95 y 96 una sola vez del
   conjunto de las tres clases del art. 106.uno (§6.4). Los cinco apartados del art. 105 y los dos del 106 no cambian
   de cifra; lo que cambia es lo que el contrato declara.

**Indicaciones al Oracle.**
1. El porcentaje del art. 111.dos no se calcula desde las operaciones del año: entra como dato del llamador en
   `activity_start_provisional_percentage`, y su ausencia en un año de inicio no es un supuesto que el módulo deba
   resolver, sino un dato que falta (§6.1). Puede aseverarse el año de inicio con el porcentaje presente y la marca
   de provisional, y no hace falta un escenario con el porcentaje ausente.
2. La regularización del art. 105.cuatro se asevera como la diferencia entre la deducción definitiva y la
   provisionalmente practicada, con su signo en los dos sentidos (§6.3).
3. En el art. 106, las cuotas no deducibles por los arts. 95 y 96 se declaran **además** de las tres clases del
   apartado uno, y el importe deducible las descuenta una sola vez (§6.4).

**Indicaciones al Auditor.**
1. Un redondeo o un porcentaje inventado donde el texto manda leer el del art. 111.dos es un hallazgo: el módulo no
   calcula ese porcentaje (§6.1).
2. La regularización del art. 105.cuatro conserva el signo; el importe deducible del art. 106 se acota en `$0`
   (Parte 7).

### 6.6. Regla de proceso: un cruce ciego se cuenta con el intérprete

La segunda duda con `needs_adr` del Oracle no es legal: los backends `ocaml`, `python` y `c` **abortan el programa de
tests en la primera aserción que falla** y las restantes se cuentan como fallidas sin haberse ejecutado, de modo que
«N fallidos de M» no es el número de divergencias. §8.1 lo comprueba en los tres tickets de esta tanda. **Decisión de
proceso:** el recuento de un cruce ciego se toma de `clerk test --backend interpret` —que no aborta y da el número
exacto de aserciones y de casos en rojo— o de la lectura de las aserciones fallidas, y la cifra de los backends
compilados solo sirve para localizar la primera. `scripts/cross_check_wave2.py` no acepta hoy `--backends interpret`;
hasta que lo acepte, el cruce real se rehace a mano con un `git worktree` temporal, como en §8.1. La regla se aplica
a toda la cola, no solo a este ticket.

## Parte 7 — El suelo `$0` y la conservación del signo, sin contradicción entre ADR 003 §4.1 y ADR 023 §2

Varias escaladas preguntan por suelos `$0` y el encargo pide resolver la posible contradicción entre ADR 003 §4.1
(«bases e importes negativos: solo se acota a `$0` donde la ley lo dice») y la regla de las deducciones del mismo
apartado («toda deducción en cuota […] su importe nunca es negativo»).

**No hay contradicción, y la regla es única.** ADR 003 §4.1 tiene dos mitades que se aplican a objetos distintos: los
**importes de base** conservan su signo salvo que el precepto mande lo contrario —lo que ADR 023 §2 repite para los
sumandos de base del Impuesto sobre Sociedades—, y las **deducciones en cuota** se acotan siempre en `$0`, porque una
minoración no puede aumentar la cuota a ingresar. La aplicación a esta tanda:

| Magnitud | Naturaleza | Suelo `$0` | Dónde |
| :--- | :--- | :---: | :--- |
| `IvaTaxableBase.taxable_base` | Base imponible | **No** | §1.4 |
| `IvaNonDeductibleExpenses.deductible_amount` | Deducción en cuota | **Sí** | §3.1 |
| `IvaDeductionFormalRequirements.deductible_amount` | Deducción en cuota | **Sí** | §4.2 |
| `IvaGeneralProrrataPercentage.numerator_amount` y `denominator_amount` | Sumandos de la fracción (agregados de operaciones) | **Sí**, en cada uno: es la regla de la chuleta para cada sumando, no un suelo legal nuevo | §5.1 |
| `IvaProrrataDeductionAmount.deductible_amount` | Deducción en cuota | **Sí** | ya congelado |
| `IvaSpecialProrrataDeduction`, `IvaDeductionCap`, `IvaActivityAllocationDeduction`, `IvaOccasionalTransportDeduction` | Deducciones en cuota | **Sí** | ya congelado |

La regla llega a esta oleada desde `scripts/orchestrate_wave2.py` (chuleta: «suelo `$0` en toda deducción **en
cuota** y en **cada sumando** por separado; un gasto, una base o un sumando de la base negativos **conservan su
signo**») y no se enmienda ADR 003 §4.1: se declara que la regla de las deducciones es parte de ese mismo apartado y
que la conservación del signo no la alcanza.

## Parte 8 — Recuentos, recongelación y a quién se relanza

### 8.1. Los recuentos reales del cruce ciego

| Ticket | Lo que publica la cola | Recuento con el intérprete | Divergencias reales | Reparto |
| :--- | :--- | :--- | :--- | :--- |
| `W4-IVA-01` | 18 fallidos de 26 (30 %) en `c`, `ocaml` y `python` | 9 fallidas de 48 aserciones (26 casos del Oracle + 22 del Coder) | **9** | 9 del Coder; 0 del Oracle |
| `W4-IVA-06` | 2 fallidos de 56 (96 %) en los tres backends | 1 fallida de 94 aserciones | **1** | 1 del Coder; 0 del Oracle |
| `W4-IVA-07` | 24 fallidos de 34 (29 %) en los tres backends | 1 fallida de 57 aserciones | **1** | 1 del Coder; 0 del Oracle |

Los tres recuentos de la cola son **la divergencia más los casos que el aborto deja sin ejecutar**: en `W4-IVA-01` la
primera aserción que falla es la del noveno caso del fichero —pasan ocho— y quedan diecisiete detrás (1 + 17 = 18);
en `W4-IVA-06` falla el quincuagésimo quinto de cincuenta y seis (1 + 1 = 2); en `W4-IVA-07` falla el undécimo de
treinta y cuatro, con diez pasados (1 + 23 = 24). Es el mismo artefacto que documentó el Oracle de `W2-AS-09` y que
ADR 025 §2.6 ya corrigió para `W4-IS-05`. Las localizaciones exactas: `test_iva_taxable_base_oracle.catala_en.md:370`,
`:424`, `:587`, `:613`, `:639`, `:667`, `:692`, `:716` y `:836` para `W4-IVA-01`; `test_iva_deduction_limits_oracle.catala_en.md:1222` para
`W4-IVA-06`; y `test_iva_deduction_requirements_oracle.catala_en.md:401` para `W4-IVA-07`.

`W4-IVA-05` y `W4-IVA-10` no son escaladas de recuento: el cierre de las dos ramas se bloqueó por una duda con
`needs_adr`, y su cruce se hará cuando las dos ramas vuelvan con la spec nueva.

### 8.2. Qué se recongela

`docs/wave4_backlog/iva_nucleo.json` actualiza la `catala_metadata` de seis tickets, la huella de cada uno, la unión
de los catorce módulos en `planner_freeze.catala_metadata` y su SHA-256. `frozen_at` sigue en `2026-12-12`: la
enmienda es del día siguiente al de la congelación y no cambia ni las fuentes ni el año del impuesto.

| Objeto | Huella anterior | Huella nueva |
| :--- | :--- | :--- |
| `W4-IVA-01` (`Iva_taxable_base`) | `99bf7254322e8905fb6156991e24e204148ff7e0e315cda8294c6e9ed8fa9ca0` | `eabbca6092595a35cdb3105970f7280e5133f60739c67276a7f5064cbfc73790` |
| `W4-IVA-05` (`Iva_deduction_right`) | `0a3a801955a310735893cc0ed3f3a80be80137cded23580c4187fadad6ce8116` | `2dc431d17e7436ff37f27596b4171d3574acff8963dc006827d49937fa4383de` |
| `W4-IVA-06` (`Iva_deduction_limits`) | `9c53706414a44980c379cee284be9ac070fcec7e6bc044419b525c015bb02523` | `597a1183476f8bc09e9cc7ce49538318a7c7c5087cfdb22e2439c0641afffa72` |
| `W4-IVA-07` (`Iva_deduction_requirements`) | `5f64c413b3c898b1d2c1c2a6ebebcad687e0ae7718fd5c2914ca1457eabaad28` | `de497a6203dce4d4bba7081d7afbd0f3241497890eca0dfa30cb2bc324e4fa98` |
| `W4-IVA-09` (`Iva_prorrata_general`) | `7e9bbd2edd0748a5c0ad3f3752f5a7c83cd85d94c5f71fcd1afd8251426a11c1` | `a41beb59bcd52c816c7b7757feb6432f379e08b9f2358b31cebee05ef77b3f69` |
| `W4-IVA-10` (`Iva_prorrata_special`) | `68857143928fc85540503d29db8edfc16507fc34678a0b72f05f7f00a7df74ce` | `a2377a41a1d77baf065d01040e34d30515cd4ee4776851d370b78d1a316dbd95` |
| `planner_freeze.catala_metadata` (unión de los catorce) | `f3bc8e3e52e7b3d71fff654d8838449515034a40544496eeac0ffe7c64e7f931` | `8cabd2cac57f62d9829ca015baa46a3560ca8ab92a6b197280d1c0d8bf6951be` |

Los otros ocho tickets no cambian: ni su interfaz ni su huella se tocan. **Solo `W4-IVA-09` cambia de interfaz** —un
`input` nuevo—; los otros cinco recongelan comentarios que fijan el contrato, sin mover ningún puerto, que es lo que
hace que el Coder no tenga que rehacer su módulo por la firma y el Oracle pueda seguir trabajando con los mismos
casos.

La enmienda de la `catala_metadata` es la que viaja en el prompt de cada rol: la huella nueva es la que el Coder pega
en la valla `catala-metadata` de su módulo y la que el Oracle recibe con la spec.

### 8.3. Las notas del fragmento

Además de los comentarios de la `catala_metadata`, cada uno de los seis tickets gana una `note` que resume el
contrato fijado y remite al apartado de este ADR, y la `note` del `consumes` de
`express_vat_repercussion_is_mandatory` se ha reescrito para fijar el nombre y no la consecuencia (§1.3).

### 8.4. A quién se relanza

| Ticket | Coder | Oracle | Auditor |
| :--- | :--- | :--- | :--- |
| `W4-IVA-01` | Sí: quitar el exceso del interés y restar la cuota del 78.cuatro (§1.1 y §1.2) | Sí: invertir el booleano en sus seis casos del apartado cuatro; los importes no cambian (§1.3) | Sí: suelo `$0` y signo de la base (§1.5) |
| `W4-IVA-05` | Sí: quitar la condición del inicio en la marca de los arts. 111 a 113 (§2.2) | Sí: aseverar la vía del art. 93.dos y la marca de los arts. 111 a 113 (§2.1 y §2.2) | Sí |
| `W4-IVA-06` | Sí: acotar `deductible_amount` en `$0` (§3.1) | Sí: añadir el caso de concurrencia de causas (§3.2) | Sí |
| `W4-IVA-07` | Sí: rehacer la composición del derecho (§4.1) | No: sus 34 casos son correctos | Sí |
| `W4-IVA-09` | Sí: el reparto del agregado y la resta en los dos términos (§5.1) | Sí: partir el caso y añadir el simétrico (§5.2) | **Sí, y su rechazo queda confirmado** |
| `W4-IVA-10` | Sí: pegar la metadata nueva; su aritmética no cambia (§6.1 a §6.5) | Sí: reescribir la duda de §6.1 como contrato, sin entrada nueva | Sí: que no aparezca un porcentaje calculado ni un redondeo nuevos (§6.1 y Parte 7) |

### 8.5. Riesgo asumido

§1.2, §1.3, §2.3, §5.1 y §6.1 son decisiones de contrato y no texto literal, aunque §1.2 y §5.1 se apoyan en frases
del precepto que no admiten la contraria sin contradicción («se entenderá que la contraprestación no incluyó dichas
cuotas» y «ninguno de los términos»). Si el Manual práctico de IVA de la AEAT o una consulta vinculante fija otro
criterio —en particular sobre el reparto del agregado del art. 104.tres entre los dos términos de la fracción (§5.1),
sobre el significado del booleano de la repercusión obligatoria (§1.3) o sobre la fuente del porcentaje del
art. 111.dos (§6.1)—, se enmienda este ADR y se recongelan los tickets afectados. §1.1, §1.4, §2.1, §2.2, §3.1,
§4.1 y §6.6, en cambio, son lectura directa del precepto o regla ya decidida en otro ADR.

## Dudas del mismo lote que este ADR no reabre

- **`W4-IVA-01`, arts. 79.uno y 80** (reglas especiales y reducciones de la base): son de `W4-IVA-02` y `W4-IVA-03`,
  y este ADR no los toca.
- **`W4-IVA-01`, art. 78.dos, número 2.º**: está **derogado** (`:3103`) y no genera campo ni caso.
- **`W4-IVA-05`, arts. 111 a 113 modelados**: la regularización de las cuotas anteriores al inicio es del ticket
  siguiente de la línea de IVA; aquí solo se publica la marca de la vía (§2.2).
- **`W4-IVA-06`, art. 95.tres.5.ª y el alcance del art. 95.cuatro**: ya decididos en ADR 022 §2 y en las notas del
  ticket; no se reabren.
- **`W4-IVA-07`, art. 100**: la caducidad se calcula en `W4-IVA-08`; aquí solo se cita para el segundo inciso del
  art. 97.dos.
- **`W4-IVA-09`, arts. 104.cinco y 104.seis**: el prorrateo por costes de las ejecuciones de obra fuera del territorio
  y la imputación temporal no se modelan (ADR 014 §10). Sin cambio.
- **`W4-IVA-10`, art. 106.uno.3.ª y 106.dos**: la remisión al art. 104 y la exclusión de las cuotas de los arts. 95 y
  96 ya están congeladas; §6.4 solo precisa dónde van las cuotas en los tres agregados.
- **`scripts/cross_check_wave2.py`**: la regla de proceso de §6.6 no se implementa aquí porque el Planner no escribe
  fuera de su fragmento y de `docs/`; queda como acción para el Integrador (aceptar `--backends interpret`).

## Consecuencias

1. **Recongelación real de seis tickets** y de la unión de los catorce módulos (§8.2), verificada con
   `python3 scripts/check_repo.py` en verde y `python3 scripts/check_contracts.py` en verde.
2. **La metadata nueva tipa.** Los seis bloques y la unión de los catorce se han pasado por
   `catala typecheck --stdlib=<libcatala del repo> -I src/core` (Catala 1.3.2) desde la raíz del repo, como
   ficheros temporales fuera del repo (`/tmp/…`), con `> Module Iva_scratch_N` —uno por bloque, con el nombre de
   fichero igual al del módulo, o Catala rechaza la directiva— y `> Using Fiscal_types` (más `> Using Fiscal_math`
   en la unión), y el bloque dentro de una valla ```` ```catala-metadata ````. Los siete terminan en
   «Typechecking successful!»; las únicas trazas son los avisos de miembro declarado y no definido, esperables en
   un bloque sin cuerpo. La comprobación no es un verde en vacío: el mismo comando sobre un bloque con un tipo
   inventado falla con «Unknown built-in type».
3. **Una sola interfaz cambia**: `IvaGeneralProrrataPercentage` gana `operations_not_computable_granting_amount`
   (§5.1). Los otros cinco tickets recongelan comentarios de contrato y ninguna firma se mueve.
4. **Los tres cruces de la tanda, rehechos con el intérprete** (§8.1): 9, 1 y 1 divergencias reales, todas del Coder,
   frente a los 18, 2 y 24 que publicaba la cola.
5. **`src/` no se toca desde el Planner.** El módulo de cada ticket conserva la `catala-metadata` anterior en su valla
   hasta que el Coder pegue la nueva; `scripts/check_repo.py` no compara esos ficheros con el fragmento y
   `scripts/check_contracts.py` solo comprueba las entradas que el ticket declara en `consumes` —donde el `input`
   nuevo de §5.1 no está—, así que la tanda no queda en rojo por el desfase y la huella nueva es la que viaja en el
   prompt de cada rol.
6. **`sources/` no se toca:** ninguna redacción nueva y ninguna instantánea histórica; `MANIFEST.json` sigue igual. El
   art. 7 —al que remite el art. 96.uno.5.º a)— sigue sin fijar y por eso §3.4.3 lo deja en el llamador.
7. **Glosario.** No hay constructores ni términos nuevos: `docs/glossary_proposals/` no cambia. El campo nuevo de
   §5.1 es un `input` local de un módulo y no lo consume ningún otro ticket.
8. **`docs/COVERAGE.md`** citaba en su nota del núcleo del IVA la huella anterior del `planner_freeze`; se actualiza
   esa huella y se añade este ADR a las decisiones de modelado de la nota (ADR 022 §6 hizo lo mismo con la suya). El
   resto de la nota —«Todavía no hay fichero en `src/` ni entrada en `clerk.toml`»— es de la congelación y lo
   refresca el Integrador al cerrar la tanda.
9. **Cierres.** Este ADR no redacta cierres JSON de otros roles: cada rol repone el suyo al cerrar su reintento.
