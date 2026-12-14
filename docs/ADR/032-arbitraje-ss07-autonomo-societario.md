# ADR-032: Arbitraje de la Oleada 4 (`W4-SS-07`) — la tercera parte no se trunca, los sumandos del art. 308.1.c) conservan su signo y la presunción *iuris tantum* entra en el contrato

- **Fecha:** 2026-12-14
- **Estado:** Aceptado. El Planner de la Oleada 4 actúa como árbitro de la escalada de `W4-SS-07:oracle`
  (tres intentos y `last_error` «3 fallo(s): backend c: 53 fallidos de 53 (0 %); backend ocaml: 53 fallidos de
  53 (0 %); backend python: 53 fallidos de 53 (0 %)») y de las **diez** dudas que dejan abiertas los dos cierres
  del ticket —tres del Coder y siete del Oracle—, ninguna con `needs_adr` y una de severidad `alta`.
- **Ámbito:** LGSS 8/2015 arts. 305.1, 305.2.b) —párrafo primero, presunciones 1.º a 3.º y párrafo final—,
  305.2.e), 308.1.a) regla 4.ª y 308.1.c) regla 1.ª, párrafo quinto. Enmienda la congelación de
  `Ss_autonomo_societario` (`W4-SS-07`) y **no** la de los otros seis tickets de
  `docs/wave4_backlog/cotizaciones.json`.
- **Fuentes:**
  - LGSS (`legalize-es`) fijada en `sources/MANIFEST.json` como `LGSS_8_2015`: `BOE-A-2015-11724`, commit
    `0ad8e3af910bb20bcf78c74380661288b1ebd12b`, SHA-256
    `c2068c7751f7ed2fd03ea2b52a40e5d8fdf961f9a785dca56175b5f2d30b6c04`. Todas las citas están comprobadas
    contra `sources/lgss_8_2015/2026/BOE-A-2015-11724.md` y se dan por línea (`:NNNN`).
  - `docs/ADR/003-convenciones-de-modelado.md`: `money` frente a `decimal` y comparaciones con porcentajes
    (§3.a), un solo redondeo (§3.c), precondiciones y datos fuera de dominio del llamador (§4.2 y §4.4).
  - `docs/ADR/016-dudas-planner-cotizaciones.md`: los dos juegos de umbrales del socio (§8, enmendado en §1.1),
    los noventa días como regla de suficiencia (§7) y las tablas como parámetros del llamador (§1).
  - `docs/ADR/023-dudas-oracle-sociedades.md` §2, `docs/ADR/028-arbitraje-ss-pf-is.md` §0.2 y
    `docs/ADR/030-arbitraje-lsc.md` §0.3: el signo de un sumando de una base se conserva y el suelo `$0` solo
    recae donde el precepto lo manda.
  - `docs/ADR/025-arbitraje-sociedades-is04-is05.md`: forma y método (veredicto por caso, indicaciones separadas
    por rol y recongelación solo de los tickets afectados).
  - Los dos cierres del ticket (`docs/ticket_reports/W4-SS-07__coder.json` y `…__oracle.json`, en la rama de cada
    rol) y el cruce de las dos ramas con el intérprete de Catala 1.3.2 sobre `main` `521d59cf`, que es el único
    backend que no aborta el fichero entero en la primera aserción fallida.

## 0. Cómo se arbitró y qué dicen los números

### 0.1. El método

El árbitro **no** ha abierto el código del Coder al Oracle ni ha tocado `src/` ni los tests: ha fusionado las dos
ramas en un worktree desechable (`git worktree add --detach` sobre `main` y `git merge` de
`wave-2c/W4-SS-07/coder` y `wave-2c/W4-SS-07/oracle`), ha corrido los dos ficheros de tests con
`clerk test --backend interpret` detrás de `scripts/clerk_slot.sh` (la plaza `flock` compartida), ha recalculado
cada caso en disputa desde el texto fijado y ha comprobado con el intérprete que sus propias decisiones son
consistentes antes de escribirlas. El worktree se ha borrado al terminar; ningún fichero de `src/` cambia con
este ADR.

### 0.2. Los «53 de 53» son dos artefactos; los fallos reales son cuatro

| Medición | `test_ss_autonomo_societario_oracle.catala_en.md` | `test_ss_autonomo_societario.catala_en.md` |
| :--- | ---: | ---: |
| Servicio de verificación (`c`, `ocaml` y `python`) | **53 fallidos de 53 (0 %)** en los tres | no consta en el estado de la oleada |
| Intérprete sobre las dos ramas fusionadas | **4 fallidos, 49 pasados de 53 (92 %)** | **0 fallidos, 44 de 44 (100 %)** |

Los **53 de 53** se explican por dos causas que se suman, y ninguna es una divergencia de la norma:

1. **El servicio midió la rama del Oracle sola, contra el esqueleto.** El propio informe del Oracle lo dice: el
   módulo de `src/lgss/2026/ss_autonomo_societario.catala_en.md` en su rama es el **esqueleto de cableado** de
   `scripts/wire_wave2.py` (46 líneas, con la `catala-metadata` congelada y sin una sola definición), así que
   ninguna aserción podía sostenerse. La verificación de un Oracle tiene que correr sobre las dos ramas
   fusionadas —lo que hace `scripts/cross_check_wave2.py`— y no sobre su rama aislada.
2. **Los tres backends compilados abortan el fichero en la primera aserción fallida.** La primera del fichero es
   `:207` (`Share_Just_Below_Half`), de modo que los otros 52 escenarios se cuentan como fallidos sin haberse
   ejecutado: el artefacto que ya documentaron ADR 025 §2.6 y ADR 030 §3.2. El intérprete, que no aborta, deja el
   desacuerdo real en **cuatro** aserciones.

### 0.3. Las cuatro aserciones y quién tiene razón

| # | Caso del Oracle | Línea | Entrada | Espera el Oracle | Devuelve el módulo | Quién tiene razón | Se decide en |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- | :--- |
| 1 | `Share_Just_Below_Half` | `:207` | 49,99 % | `false` | `true` | **el módulo** | §1.2 |
| 2 | `Share_Just_Below_Third` | `:264` | 33,33 % | `false` | `true` | **el Oracle** | §1.1 |
| 3 | `Income_Negative_Equity_Positive_Work` | `:708` | 40 %; −$100,00 y $1.000,00 | $900,00 | $1.000,00 | **el Oracle** | §1.5 |
| 4 | `Income_Negative_Both` | `:722` | 40 %; −$500,00 y −$100,00 | −$600,00 | $0,00 | **el Oracle** | §1.5 |
| — | los otros 49 escenarios | — | — | = | = | los dos | — |

**Ninguna de las cuatro es una lectura nueva de la ley**: dos son un umbral truncado y dos son un suelo que el
precepto no manda, y las tres reglas implicadas ya estaban escritas (§0.4). Lo que faltaba era que estuvieran
escritas **en la spec del ticket**; de ahí que el Coder las leyera al revés sin contradecir ningún ADR que
tuviera delante.

### 0.4. La regla que ya estaba escrita y que este ticket no aplicó

`ADR 003` §4.1 («Bases e importes negativos: solo se acota a `$0` donde la ley lo dice»), `ADR 023` §2, `ADR 028`
§0.2 y `ADR 030` §0.3 dicen lo mismo con tres redacciones: **un sumando de una base o de una cadena aritmética
conserva su signo**; el suelo `$0` recae sobre el total y solo cuando el precepto lo manda. El art. 308.1.c)
regla 1.ª computa «la totalidad de los rendimientos íntegros» (`:5663`) y no contiene cláusula de no
negatividad. El módulo acota **cada sumando por separado**, que es justo la lectura que la chuleta de
`scripts/orchestrate_wave2.py` dejó de admitir en ADR 030 §0.2. No hay nada nuevo que decidir aquí, y por eso
§1.5 no es una interpretación: es la regla vigente.

## 1. `W4-SS-07` — cinco decisiones y cuatro dudas menores

### 1.1. «La tercera parte» es la fracción exacta, y el 33,33 por ciento es un tercio truncado

**La duda (severidad `media`, del Oracle y del Coder).** El módulo compara la participación con `33.33%` y lo
justifica con ADR 016 §8, que identifica «la tercera parte (1/3)» con «33,33 %». El Oracle compara con la
fracción exacta. La diferencia son 0,0033 puntos de capital y cuatro escenarios del fichero.

El texto, literal:

> «2.º Que su participación en el capital social sea **igual o superior a la tercera parte del mismo**.»
> (`:5571`)

**Decisión.** La tercera parte es la fracción exacta, 1/3 = 0,3333…, y el 33,33 por ciento **no** la alcanza:
0,3333 < 1/3. La comparación se escribe sin materializar la fracción —multiplicando por 3 en `decimal`,
`capital_share * 3.0 >= 100%`—, de modo que el umbral no se desplaza ni un dígito. Un literal `33.33%` es una
truncación del umbral hacia abajo, que es exactamente lo que ADR 003 §3.a prohíbe para los porcentajes.

**Fundamento.** (i) El precepto no escribe ningún porcentaje: escribe «la tercera parte», y una fracción de tres
no tiene expansión decimal finita; el único modo de compararla sin error es la multiplicación cruzada, que es
exacta en `decimal`. (ii) `33,33 %` no aparece en el BOE, así que no es texto: es una cifra de trabajo, y una
cifra de trabajo no puede desplazar un umbral legal. (iii) La prueba de que importa: con el literal, una
participación de 33,33 % —la que declara una sociedad con tres socios iguales— entra en el RETA por presunción
cuando el texto le exige llegar al tercio.

**Corrección al ADR 016 §8, que se enmienda en este punto.** Su ejemplo está invertido. Dice que «una
participación entre el 33,00 y el 33,33 por ciento […] está comprendido en el RETA por la presunción 2.ª pero no
reúne el umbral del art. 308.1.c) por sí solo». Es al revés: en la banda **[33,00 %, 1/3)** se cumple el umbral
del 33 por ciento del art. 308.1.c) (`:5663`) y **no** la presunción 2.º del art. 305.2.b) (`:5571`); la banda en
la que la presunción 2.º se cumple sin llegar al 33 por ciento **no existe**, porque 1/3 > 33 %. Lo que sí queda
de pie —y es lo que el §8 decidió— es que los dos umbrales son números distintos y no se unifican: el socio de
la banda está en el RETA si otra presunción lo alcanza (por ejemplo la 3.º, con funciones y ≥ 25 %) y, en ese
caso, computa sus rendimientos; si no, no está y el cómputo no se plantea.

**Quién tenía razón.** El **Oracle** en la comparación y el **Coder** en la constancia documental (el ADR 016 §8
decía lo que él escribió). La corrección es del módulo y de su test, y del ejemplo del §8, que este ADR enmienda.

### 1.2. El 49,99 por ciento del Oracle sí presume el control: el caso de `:207` estaba mal calculado

**La duda (severidad `alta` en el servicio: es la primera aserción del fichero).** El Oracle titula el caso
`Share_Just_Below_Half`, comenta que «no hay presunción de las letras 1.º a 3.º» y espera `false`. Su propio
fichero afirma lo contrario tres casos antes: a 33,34 % espera `true` por presunción 2.º.

**Decisión.** A 49,99 % el socio **está** comprendido: la mitad del capital no se alcanza —la regla «en todo
caso» del párrafo primero (`:5565`) no opera—, pero la presunción 2.º sí, porque 49,99 % > 1/3. El esperado pasa a
`true` y el comentario del caso a decir por qué. No hay ninguna lectura que sostenga el `false`: para que el
control no se presumiera haría falta una presunción destruida, que es el hecho nuevo de §1.3.

**Quién tenía razón.** El **módulo**. El caso no se retira: se recalcula, porque en la frontera de la mitad
discrimina justo lo que el ticket quiere distinguir —la mitad no es una presunción y las presunciones no llegan
solas a la mitad—.

### 1.3. «Salvo prueba en contrario»: la presunción es *iuris tantum* y necesita su propia entrada

**La duda (severidad `baja` del Oracle, con un razonamiento que sí es de fondo).** Las presunciones 1.º a 3.º
dicen «se presumirá, **salvo prueba en contrario**» (`:5567`), y el contrato congelado no tiene ninguna entrada
que exprese la prueba en contrario. El Oracle supone que «una presunción destruida llega como `false`»; no puede:
los hechos de la presunción 2.º y de la 3.º **no son entradas**, se derivan de `capital_share` (y de las
funciones), de modo que un llamador no puede entregarlos destruidos. El Coder, en el mismo punto, escribe que
«quien quiera desmentirlas no las activa», y eso no es cierto: las activa el módulo.

**Decisión.** Se añade **una** entrada al `scope`, `presumptions_rebutted content boolean`, con este contrato:

| Caso | `presumptions_rebutted` | Resultado |
| :--- | :---: | :--- |
| Participación ≥ 50 % (párrafo primero, «se entenderá, en todo caso») | `true` | **`true`**: no es presunción y no la alcanza la prueba en contrario |
| Presunción 1.º, 2.º o 3.º destruida por prueba en contrario | `true` | **`false`**, salvo que la Administración pruebe el control |
| Presunción destruida y Administración que prueba el control (`:5575`) | `true` | **`true`**: la prueba del párrafo final opera «en los supuestos en que no concurran las circunstancias anteriores» |

Formula con la que se lee el precepto entero (no es código; es la transcripción de `:5565` a `:5575`):

```
incluido ⇔  participación ≥ 50 %
         ∨ (¬ prueba_en_contrario ∧ ( mitad_familiar
                                    ∨ 3 × participación ≥ 100 %
                                    ∨ (4 × participación ≥ 100 % ∧ funciones ) ) )
         ∨ prueba_de_la_Administración
```

**Fundamento.** (i) El precepto distingue dos cosas que no son lo mismo: un hecho (la participación) y el efecto
que la ley le atribuye mientras no se destruya (la presunción). Sin la entrada, el módulo convierte una presunción
*iuris tantum* en *iuris et de iure* y da por comprendido a un socio de 34 % que ha probado que no controla la
sociedad, que es un supuesto real y frecuente en la práctica de la Tesorería General. (ii) La simetría con el
párrafo final lo confirma: el precepto admite un booleano para la prueba **a favor** del control
(`administration_proves_effective_control`, ya congelado) y no tendría sentido no admitir el de la prueba **en
contra**. (iii) No es una precondición del llamador como la de §1.4: con una participación ≥ 50 % el resultado es
`true` aunque la presunción esté destruida, de modo que el llamador **no puede** expresar el supuesto dejando de
invocar el `scope`.

**Alternativas descartadas.** (i) Dejarlo fuera de alcance: sería declarar fuera de alcance una cláusula que está
en el `source_lines` del ticket (`control_efectivo_art_305_2_b`, `:5561-5575`) y que cambia el resultado.
(ii) Leerlo como precondición: imposible por (iii). (iii) Un enumerado de motivos de exclusión: la ley no
enumera motivos, dice «prueba en contrario», y un enumerado inventaría taxonomía.

**Quién tenía razón.** Los dos: el **Oracle** al señalarlo y el **Coder** al no inventar una entrada que la spec
no tenía. El defecto es de la congelación, que este ADR enmienda.

### 1.4. La premisa subjetiva del párrafo primero es precondición del llamador, no entrada

**La duda (severidad `media` del Oracle).** El art. 305.2.b) no comprende a cualquier socio: «quienes ejerzan las
funciones de dirección y gerencia que conlleva el desempeño del cargo de consejero o administrador, o presten
otros servicios para una sociedad de capital, a título lucrativo y de forma habitual, personal y directa, siempre
que posean el control efectivo» (`:5565`). El `scope` no recibe ese hecho, y `Share_At_Half` afirma la inclusión
de un socio con el 50 % que no presta servicio ni función alguna.

**Decisión.** Sin cambio de interfaz: la premisa es **precondición del llamador** (ADR 003 §4.4), como la mayoría
de edad del art. 305.1, y `compulsorily_included_in_reta` publica la conclusión **supuesta la premisa**. El
comentario del `scope` pasa a decirlo, y la diferencia con §1.3 es la que justifica el trato distinto:

| Hecho | ¿Entrada? | Por qué |
| :--- | :---: | :--- |
| Premisa subjetiva (funciones u otros servicios, lucrativo, habitual, personal, directo) | no | **Puerta de acceso** al precepto: quien no la cumple no está en el art. 305.2.b) y el llamador no aplica la norma; documentarla como precondición no pierde ningún resultado |
| Prueba en contrario de la presunción | sí (§1.3) | **Opera dentro** del supuesto y convive con una participación ≥ 50 % que sigue dando `true`; sin entrada, el resultado se pierde |

**Fundamento.** Modelar la premisa exigiría varios booleanos (funciones u otros servicios, lucratividad,
habitualidad, personalidad y dirección) para un hecho que el precepto no hace calculable, y el propio ticket ya
declara del llamador la misma clase de hechos en su última nota —«el módulo no clasifica el régimen de
encuadramiento»—. No es una restricción del modelo: es el reparto que AGENTS.md §2 da al Planner y que el `scope`
hereda.

**Quién tenía razón.** El **Oracle** en que la spec no lo decía; el **Coder** en no añadir una entrada que nadie
había congelado. Se cierra escribiéndolo.

### 1.5. Los dos sumandos del art. 308.1.c) se acumulan con su signo

**La duda (severidad `media` del Oracle, con dos escenarios en rojo).** El módulo acota cada sumando con
`Money.max of $0, …`: −$100,00 y −$500,00 se convierten en cero y el cómputo sale $1.000,00 donde el texto manda
$900,00, y $0,00 donde manda −$600,00.

El texto, literal:

> «En el caso de los trabajadores por cuenta propia o autónomos a los que se refiere el artículo 305.2.b), se
> computarán en los términos que se determinen reglamentariamente, **la totalidad de los rendimientos íntegros,
> dinerarios o en especie, derivados de la participación en los fondos propios** de aquellas entidades en las que
> reúna […] una participación igual o superior al 33 % del capital social o teniendo la condición de
> administrador, una participación igual o superior al 25 %, **así como la totalidad de los rendimientos de
> trabajo derivados de su actividad en dichas entidades**.» (`:5663`)

**Decisión.** Se retiran los dos suelos: `computable_income` es la suma algebraica de los dos sumandos, con el
signo que resulte, y la `catala-metadata` lo escribe para que no vuelva a perderse. Cálculo a mano de los dos
casos:

| Caso | Participación | Fondos propios | Trabajo | Cómputo |
| :--- | ---: | ---: | ---: | ---: |
| negativo en un sumando | 40 % (≥ 33 %) | −$100,00 | $1.000,00 | **$900,00** |
| negativo en los dos | 40 % (≥ 33 %) | −$500,00 | −$100,00 | **−$600,00** |

**Fundamento.** El precepto computa «la totalidad de los rendimientos íntegros» y no contiene cláusula de no
negatividad; un rendimiento negativo de la participación existe —la entidad puede repartir con cargo a reservas o
devolver aportaciones— y el texto no lo excluye. Un suelo por sumando, además, no es una acotación del resultado:
cambia la operación que el texto manda hacer con esa cifra (ADR 030 §0.3.1). La clase de borde `negative_money`
que el ticket declara `edge_classes_strict: true` está pidiendo precisamente que el módulo **fije** qué devuelve
un importe negativo, y la respuesta es su signo.

**Quién tenía razón.** El **Oracle**. El módulo retira los dos suelos y sus dos casos de frontera negativa
(`Negative_Equity_Distribution` y `Negative_Work_Income`) pasan a esperar −$500,00 y $750,00: −$1.000,00 + $500,00
y $1.000,00 − $250,00.

### 1.6. `minimum_contribution_base` vale `$0` cuando la cota no opera, y el blindaje del grupo 7 se queda

**La duda (severidad `media` del Oracle y `baja` del Coder, la misma).** La spec congela la cota y la base ya
elevada pero no dice qué vale la cota cuando no se alcanzan los noventa días.

**Decisión.** Vale `$0`, y `$0` significa **«no hay cota que aplicar»**, no «base mínima de cero euros»: sin los
noventa días del párrafo segundo (`:5641`) la regla 4.ª no se aplica, la base definitiva se queda en la elegida y
el consumidor de `W4-SS-04` no tiene que repetir el umbral. Es la lectura de ADR 016 §7 —los noventa días son una
regla de suficiencia, no de permanencia— y la que los escenarios del fichero del Oracle ya asertaban; se escribe
en la spec en vez
de dejarla en el comentario de un fichero.

**El `Money.max of $0` sobre `general_regime_group_7_minimum_base` se queda.** No es un suelo de base en el
sentido de §0.4: la base mínima del grupo 7 la fija la Ley de Presupuestos y nunca es negativa, así que el
blindaje solo actúa sobre un dato fuera de dominio del llamador, es inerte en todo el dominio legal y es la misma
convención que ADR 028 §2.3 mantuvo para el divisor de la regla 3.ª. Ningún escenario del ticket lo distingue.

### 1.7. Las cuatro dudas menores

- **El cómputo del trabajo depende del umbral (duda `media` del Coder).** Sin cambio. «Las entidades en las que
  reúna […] una participación igual o superior al 33 % […] o […] igual o superior al 25 %» delimita el conjunto, y
  «la totalidad de los rendimientos de trabajo derivados de su actividad **en dichas entidades**» remite a él: sin
  umbral no hay entidad del precepto y no hay nada que computar. La lectura alternativa dejaría al socio de la
  presunción 1.º con un cómputo de cero, que es un resultado sin apoyo en el texto.
- **El art. 305.2.e) y su acreditación (duda `baja` del Oracle).** Sin cambio de interfaz: el ticket lo cita por
  su umbral del 50 por ciento, que es el que ya resuelve `SsCorporateAutonomoControlTest`, y la cláusula «salvo
  que acrediten que el ejercicio del control efectivo requiere el concurso de personas ajenas a las relaciones
  familiares» (`:5581`) queda como supuesto no modelado, escrito en la nota del fragmento. Añadir un booleano de
  sociedad laboral a un `scope` que no la distingue abriría un caso que ningún consumidor de la oleada pide.
- **Participaciones fuera de `[0, 1]` (120 % y −10 % en el fichero del Oracle).** Sin cambio: son datos fuera de
  dominio y el `scope` no los corrige (ADR 003 §4.4). Las dos aserciones del fichero valen lo mismo con y sin
  acotación —120 % supera la mitad y −10 % no alcanza la cuarta parte—, así que no hay nada que fijar.
- **Los umbrales del art. 308.1.c) (33 % y 25 % con la condición de administrador).** Sin cambio y sin
  unificación con los del art. 305.2.b): son preceptos distintos que miden funciones distintas, y §1.1 solo
  corrige la materialización de la tercera parte, no el 33 por ciento.

## 2. Indicaciones por rol

### 2.1. Indicaciones al Coder

1. **La tercera parte se compara sin truncar** (§1.1): la condición de la presunción 2.º pasa a
   `capital_share * 3.0 >= 100%`. No se escribe `33.33%` en ningún sitio, ni en la condición ni en un comentario
   como si fuera el umbral.
2. **Los dos sumandos del art. 308.1.c) pierden su suelo** (§1.5): `computable_income` es
   `equity_profit_distributions + work_income_from_the_entity`, sin `Money.max` por sumando, y el comentario de la
   salida cita `:5663` y ADR 032 §1.5.
3. **Entra la entrada nueva** `presumptions_rebutted content boolean` (§1.3) con la fórmula de §1.3, y el
   comentario del `scope` explica la diferencia entre la mitad «en todo caso», las presunciones *iuris tantum* y la
   prueba de la Administración.
4. **El comentario del `scope` documenta la precondición subjetiva** (§1.4) y qué significa el `$0` de la cota
   (§1.6).
5. **Tres esperados de su fichero de tests cambian**: `Third_At` (0,3333) espera `false` —no es la tercera parte—,
   `Negative_Equity_Distribution` espera −$500,00 y `Negative_Work_Income` espera $750,00. Y **una definición por
   caso**: `definition control.presumptions_rebutted equals false` en los escenarios del control (Catala exige
   definir toda entrada del `subscope`; sin ella el fichero no compila).
6. La `catala-metadata` se pega **completa y sin cambios** desde el fragmento, con su huella nueva
   `4d1f302d3e7f038179cb51e3a81a17a97a1e890a01c8824ed18e74f3a12edf6d`.

### 2.2. Indicaciones al Oracle

Esta sección se lee sola: no cita, describe ni deduce nada de la implementación del Coder, y sus casos se
recalculan desde el texto fijado.

1. **La tercera parte del art. 305.2.b) (presunción 2.º, `:5571`) es 1/3 = 0,3333…** y el 33,33 por ciento queda
   por debajo. Frontera: 32,33 % y 33,00 % no la alcanzan; 33,33 % tampoco; 33,34 % sí. Los tres primeros siguen
   fuera del RETA salvo que otra presunción los alcance (con funciones, ≥ 25 %, presunción 3.º).
2. **A 49,99 % el socio está comprendido** (`:5565` y `:5571`): 3 × 0,4999 = 1,4997 ≥ 1. El caso
   `Share_Just_Below_Half` espera `true`, y lo que discrimina en la frontera de la mitad es que la mitad no es una
   presunción: a 50,00 % basta por sí sola y a 49,99 % hace falta la tercera parte, que aquí se cumple.
3. **Las presunciones 1.º a 3.º son *iuris tantum*** (`:5567`), y su hecho negativo es la entrada nueva
   `presumptions_rebutted`. Pareja obligatoria: 34 % con funciones y `presumptions_rebutted = true` → `false`
   (3 × 0,34 = 1,02 ≥ 1 y 4 × 0,34 = 1,36 ≥ 1, pero las dos presunciones están destruidas); 60 % con
   `presumptions_rebutted = true` → `true` («se entenderá, en todo caso»). Y el cruce con el párrafo final
   (`:5575`): 34 % con las presunciones destruidas y la Administración probando el control → `true`.
4. **Los rendimientos del art. 308.1.c) (`:5663`) se suman con su signo**: 40 % de participación con −$100,00 de
   fondos propios y $1.000,00 de trabajo dan $900,00; con −$500,00 y −$100,00, −$600,00. Sin umbral de
   participación no se computa ninguno de los dos (`$0,00`).
5. **Todo caso nuevo define `presumptions_rebutted`** (y `false` cuando no se prueba nada en contrario): sin esa
   definición el fichero no compila, porque es una entrada obligatoria del `subscope`.

### 2.3. Indicaciones al Auditor

El suelo `$0` no se extiende a un sumando de base (§0.4 y §1.5) y la tercera parte no se escribe como porcentaje
truncado (§1.1). El `$0` de `minimum_contribution_base` es una cota que no opera, no una base de cero euros
(§1.6), y la entrada `presumptions_rebutted` no es una excepción de modelado: es la cláusula «salvo prueba en
contrario» del propio precepto (§1.3).

## 3. Consecuencias

1. **Recongelación de un solo ticket.** `docs/wave4_backlog/cotizaciones.json` actualiza la `catala_metadata` de
   `W4-SS-07`, su huella y la unión de `planner_freeze` de los siete módulos del fragmento. `frozen_at` sigue en
   `2026-12-12`, la fecha de la congelación original del fragmento (ADR 025 §1).

   | Objeto | Huella anterior | Huella nueva |
   | :--- | :--- | :--- |
   | `W4-SS-07` (`Ss_autonomo_societario`) | `2cdb405dc982c6127a6dfc87ac2a4ddd39b6c07062bd52a3586eff678c2a646d` | `4d1f302d3e7f038179cb51e3a81a17a97a1e890a01c8824ed18e74f3a12edf6d` |
   | `planner_freeze` de `cotizaciones` | `5a7365f6660307617486669c6644d82d0b79c4922913cbe2611b37d2b7fde7a8` | `f5c87084296151a90bf1d22ca597691f1c6f304c24834695743edc3b9964fc76` |

2. **Un cambio de interfaz, y solo uno:** `SsCorporateAutonomoControlTest` gana
   `input presumptions_rebutted content boolean` (§1.3). No cambia ningún nombre, tipo ni orden de las salidas, y
   `consumes`/`produces` del fragmento no se tocan: una entrada no es un producto, y `scripts/check_contracts.py`
   comprueba los `produces` contra el código, que no cambia en `src/` desde el Planner (AGENTS.md §5.8).
3. **Se relanzan los dos roles.** El Coder, por los tres esperados, la entrada nueva y los dos suelos; el Oracle,
   por el esperado de `Share_Just_Below_Half`, por la definición de la entrada nueva en sus 23 escenarios del
   control y por los tres casos de §2.2.3. El Auditor no reabre nada: sus cero hallazgos del cierre siguen valiendo.
4. **Verificación ejecutada por el árbitro, en un worktree desechable con las dos ramas fusionadas y
   `scripts/clerk_slot.sh` delante de `clerk`:**

   | Comprobación | Resultado |
   | :--- | :--- |
   | `clerk test --backend interpret` del fichero del Oracle, antes de arbitrar | 4 fallidos, 49 de 53 (92 %) |
   | `clerk test --backend interpret` del fichero del Coder, antes de arbitrar | 0 fallidos, 44 de 44 (100 %) |
   | Los mismos dos ficheros con las correcciones de §2.1 y §2.2.2 aplicadas en el worktree | **0 fallidos, 53 de 53** y **0 fallidos, 44 de 44** |
   | El fichero del Oracle con la entrada nueva (`presumptions_rebutted = false` en los 23 escenarios del control) y los tres casos de §2.2.3 | **0 fallidos, 56 de 56** |
   | `catala typecheck` de la `catala_metadata` nueva (Catala 1.3.2, `> Module Ss07_scratch` y `> Using Fiscal_types` fuera del repo) | «Typechecking successful!» |
   | `python3 scripts/check_repo.py` y `python3 scripts/check_contracts.py` | rc=0 los dos |
   | `python3 scripts/check_boundaries.py` | 234/240 con las tres fronteras y 296/296 con las clases de entrada en el árbol del Planner, donde `W4-SS-07` sale como «sin módulo implementado» porque la rama del Coder no está fusionada; en el worktree de las dos ramas fusionadas, 297/297 y `W4-SS-07` sin ningún aviso |
   | `python3 scripts/collect_reports.py --strict` | rc=0 |

   Los 56 escenarios de la cuarta fila son la prueba de que la entrada nueva no rompe ninguno de los 53 casos
   existentes y de que los tres casos de la prueba en contrario dan lo que dice el texto.

5. **`src/` no se toca desde el Planner.** El módulo de cada rama conserva la metadata anterior dentro de su valla
   hasta que el Coder pegue la nueva, y `check_repo.py` no compara esos ficheros con el fragmento (ADR 028 §8).
6. **La chuleta de reglas duras no cambia.** La regla del signo de un sumando y la del suelo `$0` ya están escritas
   desde ADR 030 §0.2, y el umbral de una fracción no es una regla nueva: es ADR 003 §3.a aplicada. Lo que faltaba
   era la spec del ticket, y eso es lo que este ADR escribe.
7. **Hallazgo colateral, fuera del alcance de este ADR.** La unión de `planner_freeze` de `cotizaciones` no es la
   concatenación de los bloques actuales de **`W4-SS-04`** y **`W4-SS-05`**: el texto congelado de esos dos tickets
   cambió en un recongelado anterior (ADR 028 §8) y la unión no se regeneró, de modo que la huella declarada sí es
   la del texto de la unión y `check_repo.py` está en verde, pero el prompt de esos dos tickets viaja con el texto
   viejo. La unión la mantiene el Integrador y este encargo no reabre esos tickets: se registra para que la Wave
   Gate lo arregle antes de cerrar la oleada.
8. **Riesgo asumido.** §1.1, §1.3 y §1.4 son lecturas y no texto literal: la tercera parte como fracción exacta
   (la alternativa sería sostener que el legislador quiso un tercio comercial del 33,33 %, que no está escrito en
   ninguna parte), la prueba en contrario como entrada (la alternativa sería dejar la presunción *iuris et de
   iure*, que el texto prohíbe) y la premisa subjetiva como precondición (la alternativa sería un booleano que no
   captura «a título lucrativo y de forma habitual, personal y directa»). §1.2, §1.5 y §1.6 no son lecturas: son el
   cálculo desde `:5565`, `:5663` y `:5641`. Si una consulta vinculante de la DGT o una instrucción de la Tesorería
   General fijan otro criterio, se enmienda este ADR y se recongela el ticket.
