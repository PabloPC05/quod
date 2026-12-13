# ADR-029: Arbitraje de la Oleada 6 — el día de devengo del art. 67.1, el reinicio del art. 68.7, el domingo del RGR 11.2 y la regularización del art. 27 en el art. 192.1

- **Fecha:** 2026-12-13
- **Estado:** Aceptado (el Planner de la Oleada 6 actúa como árbitro; cierra las tres dudas con `needs_adr` del
  cierre del Oracle de `W6-LGT-06` —que bloquean también el cierre del Coder de ese ticket—, las dos del cierre
  del Oracle de `W6-LGT-07`, la del cierre del Auditor de `W6-LGT-04` —severidad `alta`— y la del cierre del
  Oracle de `W6-SAN-04` —severidad `alta`—, que el Coder escaló con el mismo contenido en severidad `media`)
- **Ámbito:** LGT 58/2003 arts. 27.1 y 27.2, 62.1, 62.2, 62.4, 66, 67.1, 67.2, 68.1 a 68.9 y 192.1 a 193.4; RGR
  939/2005 art. 11.2. Enmienda la congelación de `Lgt_voluntary_period_deadlines` (`W6-LGT-04`),
  `Lgt_prescription_computation` (`W6-LGT-06`), `Lgt_prescription_interruption` (`W6-LGT-07`) y
  `Lgt_penalty_assessment_and_refunds` (`W6-SAN-04`), no la de los otros tres tickets de `lgt_deuda.json` ni la
  de los otros seis de `lgt_sanciones.json`
- **Fuentes:**
  - LGT (`legalize-es`) fijada en `sources/MANIFEST.json` como `LGT_58_2003`: `BOE-A-2003-23186`, commit
    `7ad7cc62dd7292a0c49ec52c6a468db4306112ec`, SHA-256
    `c88cd022a6c1670e65682172918f0916fa5a6c3d2292a722367ed4e21cdeebb3`, 867.565 bytes, `source_updated_at`
    2026-11-26. Todas las citas están comprobadas contra `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` y se dan
    por línea (`:NNNN`).
  - RGR 939/2005 fijado como `RGR_939_2005`: `BOE-A-2005-14803`, commit
    `29f6c742991b269ffbfb6d301a3172d0ed9f8a10`, SHA-256
    `f3ac80ee270baf8c68f620e9340517457f55fae273bf19520d404f367b869ddc`; las citas se dan contra
    `sources/lgt_58_2003/2026/BOE-A-2005-14803.md`.
  - `docs/ADR/003-convenciones-de-modelado.md`: §2.1 (día inicial excluido), §2.5 (días naturales frente a días
    hábiles y la regla 3 de delegar el calendario), §3.d (redondeo único) y §4.1 (suelo `$0`, conservación del
    signo y la excepción de las deducciones en cuota).
  - `docs/ADR/018-dudas-planner-lgt-deuda.md`: la congelación de los siete módulos de deuda; §11.3 (el sábado lo
    detecta el módulo y «el resto» lo aporta el llamador), §13 (el día inicial de cada derecho del art. 67) y
    §14 (la interrupción como lista de fechas y el día del reinicio).
  - `docs/ADR/019-dudas-planner-lgt-sanciones.md` §7.5 (un hecho publicado por un solo módulo) y
    `docs/ADR/023-dudas-oracle-sociedades.md` §2 (una base conserva su signo; el suelo `$0` solo donde el texto
    lo manda).
  - `docs/ADR/025-arbitraje-sociedades-is04-is05.md`: el precedente de método —decidir desde el BOE, recongelar
    solo los tickets afectados, verificar la metadata nueva con `catala typecheck` y no tocar `src/`—.
  - Informes de los cuatro tickets, leídos de sus ramas: `docs/ticket_reports/W6-LGT-06__coder.json` y
    `__oracle.json`; `W6-LGT-07__oracle.json` y `__coder.json`; `W6-LGT-04__auditor.json`; `W6-SAN-04__coder.json`
    y `__oracle.json`. Para los tres cruces ciegos, las dos ramas y el informe
    `python3 scripts/cross_check_wave2.py <ticket> --coder-branch … --oracle-branch …` (`AGENTS.md` §5.13).
  - `docs/wave6_backlog/lgt_deuda.json` y `docs/wave6_backlog/lgt_sanciones.json`: la spec congelada que este
    ADR enmienda, y `docs/GLOSSARY.md`.

## Contexto

Cuatro encargos con la misma raíz: **el texto de la LGT fija un hecho o un día que la spec congelada no fija**,
y los tres roles reaccionaron de tres maneras distintas —el Coder siguió la spec, el Oracle escaló y el Auditor
rechazó—. Ninguno de los cuatro tickets tiene un fallo de aritmética de importes: son días, hechos y una
exclusión de la infracción.

| Ticket | Módulo | Lo que se atasca |
| :--- | :--- | :--- |
| `W6-LGT-06` | `Lgt_prescription_computation` | La cabecera congelada dice que el plazo «empieza a contarse el día siguiente al hecho» y el art. 67.1, párrafo segundo, dice que en los tributos de cobro periódico por recibo empieza «el día de devengo»; además, la fecha de los hechos del art. 67.2 no tiene campo propio |
| `W6-LGT-07` | `Lgt_prescription_interruption` | El art. 68.7 aplaza el reinicio a la resolución firme y la spec no dice si el cómputo nuevo empieza el día de la notificación o el siguiente; y el párrafo tercero del 68.7 excluye el apartado para el derecho a exigir el pago sin suspensión acordada, hecho que la interfaz no recibe |
| `W6-LGT-04` | `Lgt_voluntary_period_deadlines` | El módulo detecta el sábado y delega el resto de días inhábiles en el llamador; el Auditor demuestra que el domingo no es «el resto»: se deduce de la fecha y el texto no admite un domingo como vencimiento |
| `W6-SAN-04` | `Lgt_penalty_assessment_and_refunds` | El art. 192.1 tipifica «salvo que se regularice con arreglo al artículo 27», las notas del fragmento prometen un booleano del llamador y la `catala-metadata` no lo declara |

Los cruces ciegos de esta tanda se han corrido con el script del §5.13 y `--backends python`, que es el backend
que compila el intérprete de la máquina sin esperar una plaza de compilación por cada uno de los tres; el recuento
se ha comprobado además leyendo las aserciones una a una en los dos ficheros de cada ticket, porque el backend
compilado aborta en la primera aserción fallida de cada escenario y el resumen cuenta escenarios enteros: la cifra
del resumen y el número de divergencias reales no coinciden, y este ADR usa la segunda.

## Parte 1 — W6-LGT-06: el día de devengo y la fecha de los hechos (art. 67)

### 1.1. En los tributos de cobro periódico por recibo el cómputo empieza **el día de devengo**, no el siguiente

**La duda (severidad `alta`, `needs_adr: true`, escalada por el Oracle).** La cabecera congelada del scope
`LgtPrescriptionStartDate` dice: «Arts. 67.1 y 67.2: el plazo empieza a contarse **el día siguiente** al hecho
que el precepto señala para cada derecho». El artículo tiene una excepción que la cabecera no recoge y el Oracle
la escribió en su fichero: los cinco casos `Test_W6LGT06_Oracle_B_Devengo_Fin_De_Anio_2026_12_31`,
`..._29_Febrero_2024_02_29`, `..._Fin_De_Mes_2026_01_31`, `..._Fin_De_Junio_2026_06_30` y
`Test_W6LGT06_Oracle_Par_Misma_Terna_Regla_Devengo` esperan el propio día de devengo, y un módulo que siga la
cabecera al pie de la letra devuelve en esos cinco casos un día de más.

El texto fijado dice, literalmente:

> «En los tributos de cobro periódico por recibo, cuando para determinar la deuda tributaria mediante la oportuna
> liquidación no sea necesaria la presentación de declaración o autoliquidación, el plazo de prescripción
> **comenzará el día de devengo del tributo**.» (`sources/lgt_58_2003/2026/BOE-A-2003-23186.md:1348`)

y las reglas de las letras a) a d) y las del apartado 2 llevan todas el inciso «desde el día siguiente a aquel en
que…» (`:1346`, `:1350`, `:1352`, `:1356`, `:1358` y `:1362`).

**Decisión.** El día inicial es **el de devengo, sin sumar** (`prescription_start_date = accrual_date`), en la
regla `AssessmentFromAccrualForPeriodicReceiptTaxes`, y **el siguiente** en las otras siete. Lo que se recongela
es la cabecera del scope, que hoy contradice al párrafo que ella misma resume: la excepción se escribe donde se
lee antes de implementar, no en la memoria del que leyó el BOE.

**Fundamento.** (i) El precepto no dice «desde el día siguiente» en ese párrafo: dice «comenzará **el día de
devengo** del tributo», que es una de las dos formas con que la LGT escribe el *dies a quo* en el mismo artículo,
y la diferencia entre las dos redacciones solo puede ser deliberada. (ii) El ADR 018 §13 ya lo decidió con esas
mismas palabras —«salvo en los tributos de cobro periódico por recibo, que es el único caso en que el día inicial
es el de devengo»—, de modo que la cabecera del fragmento se escribió contra el ADR vigente. (iii) El art. 5.1
del Código Civil («quedará éste excluido del cómputo») es la regla supletoria del ADR 003 §2.1, pero no puede
derrotar a la letra del precepto que fija el día: donde el texto nombra el día, no hay plazo «a contar» que
excluir. (iv) La asimetría es la prueba de que no es un descuido: en el art. 67 la fórmula «el día siguiente»
aparece en todas las letras del apartado 1 salvo en el devengo —en el caso c) hasta cinco veces— y en el párrafo
primero del apartado 2, mientras que «el día de devengo» aparece una sola vez en todo el artículo, y los otros dos
párrafos del apartado 2 usan dos fórmulas más («a partir del momento en que» y «desde la notificación»), que este
ADR resuelve por separado (§1.2 y §2.3).

**Quién tiene razón.** El **Oracle**, en los cinco casos y en la duda. Los cinco casos pasan ya: el cruce ciego
de este ticket está **en verde** —37 escenarios del Oracle y 15 tests del Coder, los dos al 100 %, con
`clerk typecheck` global en verde y ninguna aserción fallida, §1.5—, y el Coder documentó que el devengo «es la
única regla que no suma el día» (`docs/ticket_reports/W6-LGT-06__coder.json`). Es decir: **la divergencia no era
de cifras, era de la spec**, y lo que estaba mal es la cabecera que el siguiente reintento habría leído. El
Auditor no llegó a este ticket.

**Qué cambia.** La cabecera del scope en los dos sitios (nuevo `catala_metadata` del fragmento y la huella), y
las `notes` del ticket, que hoy dicen «que es el día siguiente al hecho que la letra señala» como regla general.
**Ninguna cifra de ningún test cambia**: los cinco casos del Oracle se quedan como están y el Coder no toca su
módulo salvo para pegar la metadata nueva.

### 1.2. La fecha de los hechos del art. 67.2 tiene campo propio: `responsibility_facts_date`

**La duda (severidad `alta`, `needs_adr: true`, escalada por el Oracle).** El art. 67.2, párrafo segundo, aplaza
el inicio del cómputo de los responsables solidarios al momento en que se producen «los hechos que constituyan
el presupuesto de la responsabilidad», y la interfaz congelada no tiene ninguna fecha con ese nombre: las únicas
disponibles son `filing_deadline_date`, `voluntary_period_end_date` y las tres opcionales, y `accrual_date` está
documentada para el devengo del párrafo segundo del apartado 1. El Oracle hizo que sus casos `G_*` la entregaran
por `accrual_date` y pidió que el Planner nombre el campo; el Coder hizo lo mismo y avisó de que «un campo propio
(`responsibility_facts_date`) sería más legible» (`W6-LGT-06__coder.json`, duda de severidad `baja`).

El texto fijado dice:

> «No obstante, en el caso de que **los hechos que constituyan el presupuesto de la responsabilidad** se
> produzcan con posterioridad al plazo fijado en el párrafo anterior, dicho plazo de prescripción se iniciará a
> partir del momento en que tales hechos hubieran tenido lugar.» (`:1360`)

**Decisión.** Se añade `input responsibility_facts_date content optional of date` al scope
`LgtPrescriptionStartDate` y la regla `SecondaryLiabilityFromResponsibilityFacts` lo consume; `accrual_date` se
queda **solo** para el devengo del art. 67.1, párrafo segundo. El día inicial es **el siguiente** al de los
hechos: «a partir del momento en que tales hechos hubieran tenido lugar» nombra el hecho del que se cuenta y no
el día del cómputo, y por eso rige el art. 5.1 del Código Civil y el ADR 003 §2.1, igual que en el párrafo
tercero del mismo apartado (`:1362`) y en el 68.7.

**Fundamento.** (i) Son dos hechos jurídicos distintos y el texto los nombra con dos nombres distintos: el
devengo del tributo es la fecha en que nace la obligación (ADR 003 §2.4, `Fiscal_types.TaxPeriod.accrual_date`)
y el presupuesto de la responsabilidad es el hecho del que responde el responsable solidario. (ii) El campo
único funcionaba solo porque ninguna regla usa las dos fechas a la vez, que es una coincidencia del texto y no
una propiedad del contrato: el día que un consumidor pida las dos, el `optional` tendría que valer dos cosas.
(iii) La regla 2 del ADR 003 §4 («nada que no esté en `sources/` se modela: entra como `input`») ya obligaba a
que la fecha entrara por su nombre. (iv) El «día siguiente» es el del ADR 018 §13, que el propio Oracle aplicó
al recalcular: `2026-05-15 → 2026-05-16`, `2024-02-29 → 2024-03-01`.

**Quién tiene razón.** **Ambos**, y por eso el recongelado: el Oracle por escalarlo como hueco de la spec y el
Coder por no inventar un campo fuera de contrato. La divergencia no era de cálculo sino de contrato, y se cierra
en el contrato.

### 1.3. El caso c) del art. 67.1 tiene cuatro días iniciales alternativos y se modelan con **una** entrada

**La duda (severidad `media`, `needs_adr: true`, escalada por el Oracle).** El caso c) del BOE
(`:1352`) enumera cuatro *dies a quo* alternativos: «desde el día siguiente a aquel en que finalice el plazo para
solicitar la correspondiente devolución derivada de la normativa de cada tributo **o, en defecto de plazo**, desde
el día siguiente a aquel en que dicha devolución pudo solicitarse; desde el día siguiente a aquel en que se
realizó el ingreso indebido o desde el día siguiente a la finalización del plazo para presentar la autoliquidación
si el ingreso indebido se realizó dentro de dicho plazo; o desde el día siguiente a aquel en que adquiera firmeza
la sentencia o resolución administrativa que declare total o parcialmente improcedente el acto impugnado». La
enumeración congelada tiene una sola variante, `RequestRefundFromRefundDeadline`, y los tests cubren solo la
primera rama.

**Decisión.** Se mantiene **una** variante y **una** fecha, `refund_deadline_date`, y la `notes` del ticket
enumeran las cuatro ramas con su cita: el llamador entrega **la fecha que corresponda a la rama aplicable**, ya
calificada. No se añaden tres variantes de enumeración ni tres campos.

**Fundamento.** (i) Las cuatro ramas son excluyentes entre sí y producen **el mismo cálculo** —sumar un día a una
fecha—; lo único que cambia es de dónde sale la fecha, que es exactamente el reparto del ADR 003 §4.2 (lo que el
texto no fija entra como dato del llamador). (ii) Un campo por rama convertiría cuatro alternativas excluyentes
en cuatro `optional` de los que tres siempre estarían vacíos, y la rama `Absent` de esos campos no tendría
lectura legal (la duda de severidad `baja` del mismo cierre). (iii) La enumeración de reglas del art. 67 es la
del **derecho** que prescribe (art. 66), no la de las ramas de cada letra: el Coder y el Oracle ya la usan así en
las otras siete reglas. (iv) La rama de la firmeza de la sentencia y la del ingreso indebido son fechas de un
procedimiento y de un ingreso, no de un plazo tributario: el módulo no las calcula, las recibe.

**Quién tiene razón.** **Ambos**: el Oracle por señalar que el contrato no dice cuál de las cuatro fechas
entrega el llamador, y el Coder por no haber inventado campos. Lo que faltaba era la `note`, y se escribe.

### 1.4. El caso d) tiene dos ramas y se resuelven igual

La duda de severidad `media` del cierre del Oracle (sin `needs_adr`) señala que el caso d) admite dos fechas
—«los plazos establecidos para efectuar las devoluciones» o «la fecha de notificación del acuerdo donde se
reconozca el derecho a percibir la devolución o el reembolso del coste de las garantías» (`:1356`)— y que la
spec las colapsa en `ObtainRefundFromRefundDeadline` con `refund_deadline_date`. **Decisión.** Se mantiene igual y
se documenta en la `note` del campo, junto con las cuatro ramas del caso c): el llamador entrega la fecha de la
rama aplicable y el módulo suma un día. Vale el fundamento de §1.3, y la ventaja es que c) y d) comparten campo
porque comparten cálculo.

### 1.5. El estado medido: el cruce de `W6-LGT-06` está en verde

`python3 scripts/cross_check_wave2.py W6-LGT-06 --coder-branch wave-2c/W6-LGT-06/coder --oracle-branch
wave-2c/W6-LGT-06/oracle --backends python` devuelve **37 escenarios del Oracle pasados de 37** y **15 tests del
Coder pasados de 15**, con `clerk typecheck` global en verde, `boundaries.problems` vacío y el worktree temporal
borrado. No hay ninguna divergencia de cálculo que arbitrar en este ticket: lo que se arbitra son §1.1 y §1.2, y
las dos son de contrato. Por eso el recongelado no mueve ninguna cifra y el Coder no tiene que corregir ningún
valor esperado.

### 1.6. Las tres dudas menores del mismo cierre

1. **La rama `Absent` de las cuatro fechas opcionales** (severidad `baja`): la cabecera dice que «no se usa» y no
   fija qué hacer si se usa. **Decisión:** es una **precondición del llamador** (ADR 003 §4.4), no un supuesto
   regulado; la cabecera nueva lo dice —«su rama `Absent` no se usa: la regla que consume la fecha la exige»— y
   ningún test la ejercita. Un valor de relleno silencioso sería una fecha que la ley no fija.
2. **`filing_deadline_date` y `voluntary_period_end_date` son obligatorias** aunque seis de las ocho reglas no
   las usen (severidad `baja`). **Decisión:** se mantienen obligatorias. Son las dos únicas fechas que el
   llamador siempre conoce —el plazo de presentación lo fija la normativa de cada tributo y el del período
   voluntario lo publica `W6-LGT-04`—, y hacerlas opcionales multiplicaría por cuatro las combinaciones de los
   tests sin cambiar ninguna cifra.
3. **El párrafo de los tributos incompatibles** (`:1354`): sigue fuera de alcance, como fijó el ADR 018 §13. La
   fecha es la de la resolución del órgano que dirime y el módulo no la aproxima a ninguna de las ocho reglas.

### 1.7. Indicaciones al Coder (`W6-LGT-06`)

1. Pega el bloque `catala-metadata` **nuevo y completo** del fragmento (huella nueva, la del §«Consecuencias»).
   La diferencia con el que llevas: la cabecera del scope con la excepción del devengo y el `input
   responsibility_facts_date content optional of date` al final de las entradas.
2. `AssessmentFromAccrualForPeriodicReceiptTaxes` devuelve `accrual_date` **sin sumar** un día: es el único de
   los ocho casos. Las otras siete reglas siguen sumando un día con `Date.add_round_down of …, 1 day`. Tu
   implementación ya lo hace; lo que cambia es que ahora la spec lo dice.
3. `SecondaryLiabilityFromResponsibilityFacts` deja de leer `accrual_date` y lee `responsibility_facts_date`
   (+1 día). `accrual_date` queda reservado al devengo.
4. El comentario del módulo que hoy cita la cabecera vieja se sustituye por la cita literal de `:1348`, y el que
   describe el «día siguiente» general cita `:1346`, `:1350`, `:1352`, `:1356`, `:1358` y `:1362`.
5. Tus 15 tests no cambian de valor esperado; si alguno ejercita `SecondaryLiabilityFromResponsibilityFacts`,
   cambia el nombre del campo que define. `clerk typecheck` global y `clerk test` de tu módulo en verde.

### 1.8. Indicaciones al Oracle (`W6-LGT-06`)

1. Tus cinco casos del devengo **se quedan como están** y son los que fijan la decisión §1.1: el día inicial es
   el de devengo, no el siguiente. No los adaptes al módulo.
2. En los casos de `SecondaryLiabilityFromResponsibilityFacts` la fecha de los hechos entra por el campo nuevo
   `responsibility_facts_date` (no por `accrual_date`), y el día inicial esperado es **el siguiente** al de los
   hechos: `2026-05-15 → 2026-05-16`, `2024-02-29 → 2024-03-01`, `2026-12-31 → 2027-01-01`. El fundamento es el
   art. 67.2, párrafo segundo (`:1360`), «a partir del momento en que tales hechos hubieran tenido lugar», más el
   art. 5.1 CC y el ADR 003 §2.1.
3. En los casos c) y d) sigue entregando la fecha del plazo de devolución por `refund_deadline_date`; el
   contrato admite una sola fecha por regla y la rama aplicable la elige el llamador (§1.3 y §1.4). No hace falta
   ningún caso nuevo: los que tienes cubren `2026-06-30`, `2026-12-31` y `2024-02-29`.
4. Añade la evidencia de `boundary_dates` que el ticket exige en el caso del devengo con el 29 de febrero
   bisiesto y en el del 31 de diciembre; ya la tienes en la serie `B_Devengo_*` y en `Par_Misma_Terna_Regla_Devengo`,
   y esa terna —misma fecha de entrada en cinco reglas, un solo resultado distinto— es la que distingue un error
   de un día de un error de fecha.

### 1.9. Indicaciones al Auditor (`W6-LGT-06`)

El único riesgo que este ADR deja abierto es el de siempre en un `optional`: que la rama `Absent` se resuelva con
un valor de relleno en lugar de como precondición incumplida. Vigílalo en el diff, y comprueba que el módulo no
suma un día en la regla del devengo —el error de un día es invisible en los casos de fin de mes que no cruzan año,
y por eso el caso del 31 de diciembre es el que hay que mirar—.

## Parte 2 — W6-LGT-07: el día del reinicio del art. 68.7 y la exclusión de su párrafo tercero

### 2.0. El cruce ciego: qué miden los «20 fallidos de 36» y qué no

El cruce de la tanda informó de **20 fallidos de 36** en los tres backends (`c`, `ocaml`, `python`). Este ADR lo
reprodujo con `--backends python`: **16 pasados, 20 fallidos de 36**, una sola aserción fallida declarada
—`src/lgt/tests/test_lgt_prescription_interruption_oracle.catala_en.md:785.3-785.60`— y el fichero del Coder
**23/23 en verde**, con `clerk typecheck` global en verde. Las tres cifras encajan porque **el intérprete aborta en
la primera aserción que falla y los escenarios que quedan por ejecutar se cuentan como fallidos**: la aserción del
`:785` está en el escenario 17 de los 36, de donde salen los 16 pasados (1 a 16) y los 20 fallidos (17 a 36). El
recuento real, que es el que este ADR usa, está en §2.5: **cuatro escenarios**, los cuatro del bloque
`Restart_Waits_*`, y en los cuatro la aserción que falla es `prescription_restart_date`. Es un solo eje —el día del
reinicio de los supuestos del art. 68.7— y una sola línea de la definición, más la elección de la fecha por la
causa que interrumpió.

### 2.1. El cómputo nuevo del art. 68.7 empieza **el día siguiente** a la notificación de la resolución firme

**La duda (severidad `alta`, `needs_adr: true`).** El Oracle mantiene su aserción
`result.prescription_restart_date = |2026-06-01|` para un tanto de culpa del `2026-02-28` con resolución firme
notificada el `2026-05-31`, y pide que el ADR escriba para el art. 68.7 la misma regla del día siguiente que ya
escribió para el 68.6 (ADR 018 §14, decisión 2).

El texto fijado dice:

> «Cuando el plazo de prescripción se hubiera interrumpido por la interposición del recurso ante la jurisdicción
> contencioso-administrativa, por el ejercicio de acciones civiles o penales, por la remisión del tanto de culpa a
> la jurisdicción competente o la presentación de denuncia ante el Ministerio Fiscal o por la recepción de una
> comunicación judicial de paralización del procedimiento, **el cómputo del plazo de prescripción se iniciará de
> nuevo cuando la Administración tributaria reciba la notificación de la resolución firme** que ponga fin al
> proceso judicial o que levante la paralización, o cuando se reciba la notificación del Ministerio Fiscal
> devolviendo el expediente.» (`:1404`)
>
> «Producida la interrupción, se iniciará de nuevo el cómputo del plazo de prescripción, salvo lo establecido en el
> apartado siguiente.» (`:1402`)

**Decisión.** El día inicial del cómputo nuevo es **el siguiente** a la fecha que el precepto señala (la recepción
de la notificación de la resolución firme, la firmeza de la conclusión del concurso, la aprobación del convenio o
la exigibilidad de las deudas del convenio). Con los datos del escenario del Oracle: `2026-05-31 → 2026-06-01`.

**Fundamento.** (i) El art. 68.7 no crea un plazo nuevo: **reinicia el mismo** plazo del art. 67, y ese plazo
empieza «desde el día siguiente a aquel en que…» en todas sus letras (`:1346`, `:1350`, `:1352`, `:1356`,
`:1358`, `:1362`). (ii) Donde la LGT quiere incluir el día lo dice: «comenzará **el día de devengo**» (`:1348`),
y el 68.7 no lo dice. (iii) Concurre el art. 5.1 del Código Civil, que excluye del cómputo el día de partida
(ADR 003 §2.1). (iv) El propio módulo suma un día en el 68.6 y no lo sumaba en el 68.7: la incoherencia interna
es la señal de que la decisión no estaba escrita, y es justo lo que el Oracle pedía al Planner.

**Quién tiene razón.** El **Oracle**, y su aserción no se toca. El Coder corrige una línea. El Auditor no llegó a
este ticket.

### 2.2. El párrafo tercero del art. 68.7 entra como hecho del llamador, y solo para el derecho a exigir el pago

**La duda (severidad `alta`, `needs_adr: true`).** El párrafo tercero del apartado 7 dice:

> «Lo dispuesto en este apartado no será aplicable al plazo de prescripción del derecho de la Administración
> tributaria **para exigir el pago cuando no se hubiera acordado la suspensión en vía contencioso-administrativa**.»
> (`:1408`)

El derecho b) del art. 66 es exactamente ese plazo (`:1320`) y la `catala-metadata` congelada no tiene ninguna
entrada para la suspensión en vía contencioso-administrativa, de modo que el módulo no puede representar el
supuesto: o aplica siempre el diferimiento del 68.7 o no lo aplica nunca al derecho b).

**Decisión.** Se añade `input administrative_court_suspension_agreed content boolean` al scope
`LgtPrescriptionInterruption` y el párrafo tercero se modela así:

| Derecho que se computa | `administrative_court_suspension_agreed` | Reinicio |
| :--- | :---: | :--- |
| a) determinar la deuda mediante liquidación | cualquiera | **Diferido** al día siguiente de la resolución firme, de la firmeza de la conclusión del concurso o de la notificación del Ministerio Fiscal |
| b) exigir el pago | `true` | **Diferido** igual que el derecho a) |
| b) exigir el pago | `false` | **No diferido**: el día siguiente al acto interruptivo, por el art. 68.6 (`:1402`), y `restart_waits_for_firm_resolution = false` |

**Fundamento.** (i) Es la lectura literal del párrafo: «Lo dispuesto en **este apartado** no será aplicable al
plazo … para exigir el pago cuando no se hubiera acordado la suspensión», es decir, la excepción alcanza a los
tres párrafos del apartado 7 y su sujeto es el derecho b). (ii) La condición se enuncia en negativo en el BOE
(«cuando no se hubiera acordado»), y el ADR 003 §1.2 y la nota del ticket W6-SAN-02 prohíben escribir la
condición negativa sobre un hecho que no se declara: el hecho entra como booleano **positivo**
(`administrative_court_suspension_agreed`) y el módulo lo niega al aplicarlo. (iii) El hecho no se deduce del
tipo de acto: el recurso contencioso-administrativo puede interrumpir con o sin suspensión acordada, y por eso
es un dato del llamador (ADR 003 §4.4) y no una propiedad de `ClaimOrAppealFiled`. (iv) El concurso del párrafo
segundo no se toca: su reinicio diferido sigue rigiendo para el derecho b) cuando el llamador declara la
suspensión, que es lo que el concurso produce de hecho sobre las acciones de cobro.

**Quién tiene razón.** El **Oracle** al escalarlo; el Coder acertó al no cablear un hecho que la spec no
declaraba. La decisión obliga a los dos, y por eso el recongelado.

### 2.3. El día del reinicio del art. 68.6 (sin diferimiento) es **el siguiente** al acto, y aquí no hay divergencia

Ambos ficheros coinciden en las 22 fechas del 68.6 —el día siguiente al último acto interruptivo— y este ADR lo
confirma con la cita del art. 67.1 que ellos mismos incorporaron: el reinicio reabre el mismo plazo y su día
inicial es el siguiente (ADR 018 §14, decisión 2; ADR 003 §2.1). Dos precisiones que el arbitraje fija:

1. **El acto que fija el reinicio es el último de los que interrumpen**, no el último de los recibidos: el filtro
   por derecho se aplica antes de tomar el último elemento. Es lo que el texto manda —cada listado del 68.1 a
   68.4 interrumpe «el plazo de prescripción del derecho» de esa letra— y es lo que ambos ficheros ya esperan.
2. **La lista vacía no interrumpe y no desplaza la fecha**: publica cero actos, `interruption_occurred = false` y
   la fecha del art. 67 sin tocar. No se inventa una interrupción que no consta.

### 2.4. Las cuatro dudas menores del mismo cierre

1. **`ClaimOrAppealFiled` cubre el recurso judicial y la reclamación económico-administrativa** (severidad
   `media`, sin `needs_adr`). **Decisión:** se mantiene una sola clase. El art. 68.1.b) dice «la interposición de
   reclamaciones o recursos **de cualquier clase**» (`:1374`) y el 68.7 no distingue por la clase de recurso sino
   por el hecho de que se haya acordado o no la suspensión, que es el booleano de §2.2. Añadir una clase «recurso
   judicial» obligaría a recongelar la enumeración de los cuatro derechos sin cambiar ninguna fecha.
2. **`TaxpayerRefundRequest` sirve al 68.3.a) y al 68.4.b)** (severidad `baja`). **Decisión:** se mantiene. Las
   dos letras describen actuaciones del obligado con la misma eficacia interruptiva —una «pretenda la devolución,
   el reembolso o la rectificación» (`:1388`) y otra «exija el pago de la devolución o el reembolso» (`:1396`)— y
   la enumeración de clases de acto no es la de los derechos: el filtro por derecho ya separa una de otra.
3. **El 68.8, párrafos segundo y tercero, no se modelan** (severidad `baja`): el primero limita la interrupción a
   «la deuda a la que se refiera» y el tercero extiende el efecto de la **suspensión** por litigio, concurso u
   otras causas legales (`:1412`, `:1414`). El segundo es una limitación por deuda que exige la lista de deudas
   del mismo obligado; el tercero regula una **suspensión**, que es un efecto distinto de la interrupción. Se
   transcriben y se quedan fuera, como el ADR 018 §14 ya hizo con el resto del apartado.
4. **La salida es total con entradas opcionales en `Absent`** (severidad `baja`): cuando el reinicio espera a una
   resolución firme y las dos fechas opcionales faltan, el módulo publica la fecha del 68.6 y
   `restart_waits_for_firm_resolution = true`. **Decisión:** se mantiene la conducta y se documenta como
   precondición incumplida —un llamador que declara el diferimiento y no entrega la fecha procesal está fuera de
   contrato (ADR 003 §4.4)—; es la única salida total posible con un `output … content date` y no se inventa una
   fecha.

### 2.5. Tabla del cruce: qué caso falla, quién tiene razón y qué hay que corregir

Los cuatro escenarios, con su cálculo a mano desde el texto fijado y lo que publica el módulo del Coder en el
cruce:

| # | Escenario del fichero del Oracle | Acto interruptivo y fecha del hecho del 68.7 | Esperado (día siguiente a la fecha del apartado) | Publicado | Fallo |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 17 | `Test_W6LGT07_Restart_Waits_Criminal_Referral_Firm_Resolution` | tanto de culpa `2026-02-28`; resolución firme `2026-05-31` | `2026-06-01` | `2026-05-31` | no suma el día |
| 18 | `Test_W6LGT07_Restart_Waits_Judicial_Stay_Leap_Day_Resolution` | paralización judicial `2024-01-31`; resolución firme `2024-02-29` (bisiesto) | `2024-03-01` | `2024-02-29` | no suma el día |
| 19 | `Test_W6LGT07_Restart_Waits_Civil_Criminal_Collection_Firm_Resolution` | acciones civiles o penales `2026-04-30`; resolución firme `2026-06-30` | `2026-07-01` | `2026-06-30` | no suma el día |
| 20 | `Test_W6LGT07_Restart_Waits_Insolvency_Conclusion_Firmness` | declaración de concurso `2026-01-31`; firmeza de la conclusión `2026-03-31` | `2026-04-01` | `2026-09-30` | elige la fecha por la presencia del campo y no por la causa, y además no suma el día |

Los otros 32 escenarios coinciden en las seis salidas y son la parte del fichero que ya estaba en verde: el
recuento de actos del 68.1 a 68.4 (6, 7, 4 y 4 en las listas completas y 1 en los filtros por clase ajena), las 22
fechas del 68.6, la matriz del 68.8 y las cinco deudas conexas del 68.9.

**Quién tiene razón, caso por caso.** En los cuatro, **el Oracle**: el art. 68.7 (`:1404` y `:1406`) reinicia el
mismo plazo del art. 67 y ese plazo empieza el día siguiente (art. 5.1 CC, ADR 003 §2.1 y ADR 018 §13). En el 20
hay además una segunda corrección que el cruce esconde detrás del primer fallo: el concurso se reinicia con la
firmeza de la conclusión del concurso (`:1406`), no con la notificación de una resolución firme que en ese
escenario es un señuelo deliberado. **No hay ningún escenario en que tenga razón el Coder.** El quinto eje, el
párrafo tercero del 68.7, no está en el fichero del Oracle porque la spec no lo permitía: se cierra con el
recongelado de §2.2 y con los casos que el Oracle añade.

### 2.6. Indicaciones al Coder (`W6-LGT-07`)

1. Pega el bloque `catala-metadata` **nuevo y completo** (huella nueva del §«Consecuencias»): la diferencia es el
   `input administrative_court_suspension_agreed content boolean`, después de `insolvency_conclusion_firm_date`,
   y la cabecera del scope con las dos reglas del art. 68.7.
2. En `prescription_restart_date`, cuando `restart_waits_for_firm_resolution` es verdadero, la fecha se elige
   **por la causa que interrumpió**, no por cuál de las dos opcionales venga rellena: la declaración de concurso
   (`InsolvencyDeclaration`) usa `insolvency_conclusion_firm_date` (art. 68.7, párrafo segundo, `:1406`) y los
   demás supuestos del apartado —`CriminalReferralOrProsecutorComplaint`, `CivilOrCriminalCollectionAction` y
   `JudicialStayOrder`— usan `firm_resolution_notice_date` (párrafo primero, `:1404`). Después, **suma un día** a
   la fecha elegida con `Date.add_round_down of …, 1 day`: hoy publicas la fecha tal cual y, cuando las dos
   opcionales vienen rellenas, eliges por presencia; de ahí los cuatro escenarios del §2.5.
3. Aplica el párrafo tercero del art. 68.7: el diferimiento solo rige para el derecho b) si
   `administrative_court_suspension_agreed` es verdadero. Con `false` y derecho b), el reinicio es el día siguiente
   al acto interruptivo (art. 68.6) y `restart_waits_for_firm_resolution` es `false`. Para el derecho a) el
   booleano es irrelevante.
4. El comentario del módulo que explica el 68.7 cita `:1404` a `:1408`, incluido el párrafo tercero, que hoy no
   se menciona.
5. Tus 23 tests no cambian de forma salvo los que ejerciten el 68.7 sobre el derecho b), que pasan a definir el
   booleano nuevo. `clerk typecheck` global y `clerk test` de tu módulo en verde.

### 2.7. Indicaciones al Oracle (`W6-LGT-07`)

1. Tu aserción del tanto de culpa (`2026-02-28`, resolución firme `2026-05-31`, reinicio `2026-06-01`) **se queda
   como está**: es la decisión §2.1. Lo mismo la del 29 de febrero bisiesto (`2024-02-29 → 2024-03-01`).
2. Esas dos fechas se calculan desde el texto: el art. 68.7 (`:1404` y `:1406`) señala el hecho y el art. 67.1
   (`:1346`, `:1350`, `:1352`, `:1356`) da el día inicial de ese mismo plazo, que es el siguiente; el art. 5.1 CC
   y el ADR 003 §2.1 lo confirman. **No adaptes ninguna fecha al resultado del módulo.**
3. Añade los casos del párrafo tercero del art. 68.7 (§2.2) con sus valores calculados a mano: derecho b) con
   acciones civiles o penales el `2026-04-30` y sin suspensión acordada → reinicio `2026-05-01` y
   `restart_waits_for_firm_resolution = false`; el mismo acto con suspensión acordada y resolución firme el
   `2026-09-30` → reinicio `2026-10-01`; derecho b) con declaración de concurso el `2026-01-31` sin suspensión →
   `2026-02-01`; y el control cruzado: la misma terna de fechas en el derecho a) siempre se difiere, se acuerde o
   no la suspensión.
4. Mantén la matriz del 68.8 (dos hechos, cuatro celdas) y la terna de cinco reglas con la misma fecha de
   entrada: son las dos baterías que distinguen un error de un día de un error de campo, y no dependen de este
   ADR.

### 2.8. Indicaciones al Auditor (`W6-LGT-07`)

Vigila tres cosas en el diff: que el módulo **no** sume el día dos veces en el 68.6 (donde ya lo sumaba), que el
booleano nuevo no se use como excusa para no diferir en el derecho a), y que el diferimiento del concurso no
pierda la fecha de firmeza. El error de un día es invisible en los casos que no cruzan mes; el escenario del 31
de diciembre y el del 29 de febrero son los que lo delatan.

## Parte 3 — W6-LGT-04: el domingo es un día inhábil que el módulo sí puede detectar

### 3.1. El vencimiento en domingo se traslada: el módulo detecta sábado **y** domingo

**La duda (severidad `alta`, `needs_adr: true`, escalada por el Auditor).** Un vencimiento en domingo sale del
módulo como domingo si el llamador no marca `deadline_is_statutory_holiday`, y los tres escenarios que lo
ejercen lo dan por bueno: `assertion result.voluntary_period_end_date = |2026-04-05|` en
`src/lgt/tests/test_lgt_voluntary_period_deadlines.catala_en.md:228` (5 de abril de 2026, domingo),
`= |2026-09-20|` en `src/lgt/tests/test_lgt_voluntary_period_deadlines_oracle.catala_en.md:482` y
`= |2026-04-19|` en `:183`, también domingos. El comentario del módulo justifica la delegación en que «el sábado
es el único día inhábil que el calendario de la biblioteca resuelve sin datos externos», y el Auditor señala que
eso es falso: el domingo se resuelve con `Date.day_of_week`, igual que el sábado, sin ningún calendario.

El texto fijado dice:

> «Si el vencimiento de cualquier plazo coincide con un sábado **o un día inhábil**, quedará trasladado al primer
> día hábil siguiente.» (`sources/lgt_58_2003/2026/BOE-A-2005-14803.md:334`, RGR 11.2)
>
> «… hasta el día 20 del mes posterior o, **si éste no fuera hábil, hasta el inmediato hábil siguiente**.»
> (`sources/lgt_58_2003/2026/BOE-A-2003-23186.md:1218`; el mismo inciso en `:1220`)

**Decisión.** El módulo detecta **sábado y domingo** y traslada en los dos casos; `deadline_is_statutory_holiday`
queda para el resto de días inhábiles —los festivos— y `next_business_day_date` sigue siendo la fecha que aporta
el llamador. El interno congelado `deadline_falls_on_saturday` pasa a llamarse `deadline_falls_on_weekend` en los
dos scopes, porque su significado cambia y un nombre que dice «sábado» sobre un cálculo que también mira el
domingo es exactamente la divergencia que produjo esta escalada.

**Fundamento.** (i) El RGR 11.2 nombra dos supuestos y el segundo es «un día inhábil», del que el domingo es el
caso más elemental; el módulo los trata con la misma primitiva y sin ningún dato externo. (ii) La razón con que
el ADR 018 §11.3 delegó el calendario —«el calendario de fiestas no está en `sources/`»— **no alcanza al
domingo**: la regla 3 del ADR 003 §2.5 delega los cálculos que dependen de un calendario, y la posición del
domingo en la semana no depende de ninguno; es aritmética de fechas, como el 31 de enero. (iii) La delegación
parcial es incoherente consigo misma: un módulo que deduce el sábado de `Date.day_of_week` y no deduce el domingo
imputa al llamador un dato que ya tiene, y el resultado es un vencimiento en día inhábil que el texto prohíbe.
(iv) El nombre del campo del llamador agrava la ambigüedad —describe un festivo, no un día inhábil— y con esta
decisión pasa a ser exacto: es el festivo, el inhábil que no es fin de semana.

**Enmienda a los ADR anteriores.** Este apartado **enmienda** el ADR 018 §11.3 y la lectura del ADR 003 §2.5.3
que aquel hizo: donde decían que el sábado es lo único que el módulo detecta, dicen ahora sábado y domingo, y
«el resto de días inhábiles» significa los festivos. No cambia ninguna otra decisión de aquellos dos ADR.

**Quién tiene razón.** El **Auditor**, en la duda y en el rechazo. El **Coder** corrige el módulo y el nombre del
interno; el **Oracle** corrige los tres escenarios del domingo, que hoy esperan la fecha inhábil y pasan a ser
casos de traslado. Los dos habían dado el domingo por bueno, así que la corrección es de los dos y de la spec que
les dio la razón.

### 3.2. El art. 62.4 se cita entero, no se parafrasea (duda `baja` del Auditor)

El módulo resume: «Art. 62.4: los efectos timbrados se pagan en el momento de realizarse el hecho imponible», y el
BOE dice: «Las deudas que deban abonarse mediante efectos timbrados se pagarán en el momento de la realización del
hecho imponible, si no se dispone otro plazo en su normativa específica» (`:1226`). **Decisión.** El Coder
transcribe el párrafo completo en la lista de preceptos no modelados, como ya hace con el art. 62.3: el resumen
cambia el sujeto —«los efectos timbrados» por «las deudas que deban abonarse mediante efectos timbrados»— y omite
la salvedad que hace del precepto una regla con excepción (`AGENTS.md` §1.1). No afecta a ninguna salida.

### 3.3. La frase del Oracle sobre los días 19 y 21 no describe su fichero (duda `baja` del Auditor)

El fichero del Oracle afirma que las fronteras se probaron con «15 antes y después del 16; 19 y 21 alrededor del
20», y no hay ningún escenario con el vencimiento en un 19 ni en un 21: el 20 y el 5 los fija la ley y lo que
varía es si caen en día hábil. **Decisión.** El Oracle reescribe la frase; la frontera está cubierta igual —la
partición real es 15/16 y los dos extremos están probados— y ningún valor cambia.

### 3.4. Indicaciones al Coder (`W6-LGT-04`)

1. Pega el bloque `catala-metadata` **nuevo y completo** (huella nueva del §«Consecuencias»): el interno
   `deadline_falls_on_saturday` pasa a `deadline_falls_on_weekend` en los dos scopes y la cabecera de cada uno
   dice que se detectan sábado y domingo.
2. `deadline_falls_on_weekend` vale verdadero con `Date.day_of_week` en `Saturday` **o** en `Sunday`, en los dos
   scopes (`LgtSelfAssessmentDeadline` sobre `tax_deadline_date` y `LgtAssessmentLiquidationDeadline` sobre
   `calendar_deadline_date`).
3. `voluntary_period_end_date` traslada a `next_business_day_date` cuando
   `deadline_falls_on_weekend or deadline_is_statutory_holiday`. El comentario del módulo deja de decir que el
   sábado es el único día inhábil detectable y cita el RGR 11.2 (`BOE-A-2005-14803.md:334`) y el art. 62.2
   (`:1218` y `:1220`).
4. Sustituye el resumen del art. 62.4 por su transcripción literal.
5. Recalcula los tres escenarios del domingo: el 5 de abril de 2026, el 20 de septiembre de 2026 y el 19 de abril
   de 2026 dejan de ser fechas finales válidas y pasan a ser vencimientos trasladados; el esperado es el que
   entregue `next_business_day_date`, que en tus casos debe ser el lunes siguiente. `clerk typecheck` global y
   `clerk test` de tu módulo en verde.

### 3.5. Indicaciones al Oracle (`W6-LGT-04`)

1. El RGR 11.2 (`BOE-A-2005-14803.md:334`) dice «un sábado **o un día inhábil**», y el art. 62.2 (`:1218` y
   `:1220`) «si éste no fuera hábil, hasta el inmediato hábil siguiente». El domingo es inhábil y no necesita
   ningún calendario externo: se deduce de la fecha, como el sábado. Por eso un vencimiento que cae en domingo
   **no** puede ser la fecha final del período voluntario.
2. Reescribe los tres escenarios del domingo (`2026-04-05`, `2026-09-20`, `2026-04-19`) para que el esperado sea
   el primer día hábil siguiente que entregue el llamador, y añade, si no lo tienes, el par que fija la frontera
   de la semana completa: un vencimiento en sábado y otro en domingo con el **mismo** `next_business_day_date`
   esperado, y un vencimiento en viernes que **no** se traslada.
3. Añade un caso con `deadline_is_statutory_holiday = true` y un vencimiento en martes: el traslado por festivo
   sigue siendo del llamador y el módulo no lo deduce. Es la evidencia de que el campo no ha quedado vacío de
   sentido al quedarse sin el domingo.
4. Corrige la frase que atribuye a tu fichero escenarios con el 19 y el 21 (§3.3). El reparto real de la frontera
   es 15/16 y el 20/5, y los dos extremos ya están probados.

### 3.6. Indicaciones al Auditor (`W6-LGT-04`)

El punto delicado es que el traslado ahora depende de un cálculo y no solo de un booleano: comprueba que el
domingo se detecta también en el segundo scope, donde la fecha de vencimiento se compone con
`Date.of_year_month_day` antes de mirar la semana, y que el comentario del módulo ya no afirma que el sábado es
el único día inhábil detectable. Si el módulo siguiera publicando un domingo con
`deadline_is_statutory_holiday = false`, el hallazgo vuelve al Coder en el acto.

## Parte 4 — W6-SAN-04: la regularización del art. 27 en el art. 192.1

### 4.1. El art. 192.1 excluye la infracción cuando la situación se regulariza con arreglo al art. 27: entra como booleano del llamador y se publica

**La duda (severidad `alta`, `needs_adr: true` en el cierre del Oracle y `media` con el mismo contenido en el del
Coder).** El art. 192.1 tipifica la infracción «salvo que se regularice con arreglo al artículo 27 de esta ley», y
la `catala-metadata` congelada no declara ningún booleano para ese hecho, aunque la `note` del fragmento dice
literalmente que «el hecho entra como booleano del llamador y se documenta en el módulo». El Oracle no escribió
ningún caso de regularización; el Coder documentó la remisión y no pudo excluir la infracción.

El texto fijado dice:

> «1. Constituye infracción tributaria incumplir la obligación de presentar de forma completa y correcta las
> declaraciones o documentos necesarios, incluidos los relacionados con las obligaciones aduaneras, para que la
> Administración tributaria pueda practicar la adecuada liquidación de aquellos tributos que no se exigen por el
> procedimiento de autoliquidación, **salvo que se regularice con arreglo al artículo 27 de esta ley**.»
> (`sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3868`)
>
> «1. Los recargos por declaración extemporánea son prestaciones accesorias que deben satisfacer los obligados
> tributarios como consecuencia de la presentación de autoliquidaciones o declaraciones fuera de plazo sin
> requerimiento previo de la Administración tributaria.» (`:542`); «Dicho recargo … **excluirá las sanciones que
> hubieran podido exigirse**» (`:548`).

**Decisión.** Se añaden al scope `LgtPenaltyIncompleteDeclaration`:

- `input regularisation_under_article_27 content boolean` — el llamador declara si la situación se ha regularizado
  con arreglo al art. 27;
- `output infringement_exists content boolean` — `false` cuando la regularización del art. 27 concurre, `true` en
  otro caso.

`infringement_class`, `sanction_base` y los dos porcentajes siguen publicándose tal cual: la escala del art. 192
describe la clase que la infracción tiene **si se comete**, y quien lee la sanción lee `infringement_exists`
primero. El art. 193 **no** cambia: su apartado 1 no tiene la cláusula («Constituye infracción tributaria obtener
indebidamente devoluciones derivadas de la normativa de cada tributo», `:3902`, sin «salvo que»).

**Fundamento.** (i) Es una exclusión del tipo, no una reducción ni una graduación: el precepto dice «salvo que» y
el art. 27.2 lo confirma por el otro lado —el recargo del art. 27 «excluirá las sanciones que hubieran podido
exigirse» (`:548`)—, de modo que regularizar y sancionar son alternativas y no coexisten. (ii) El hecho es un
dato del llamador y no un cálculo: el módulo no modela el art. 27 (lo modela `W6-LGT-02`), y el reparto ya está
escrito en la `note` del fragmento y en el ADR 019 §7.5 («un hecho publicado por un solo módulo»). (iii) La forma
—booleano positivo de entrada más booleano de existencia de salida— es la que la oleada ya usa para las
exclusiones: `penalty_applies_over_whole_sanction_base` del art. 184.1 (`W6-SAN-02`),
`article_193_penalty_excluded` del art. 191.5 (`W6-SAN-03`) e `infringement_exists` del art. 194 (`W6-SAN-05`).
(iv) No se toca la enumeración `LgtInfringementClass` (`Minor`, `Serious`, `VerySerious`, arts. 183.2 y 184.1,
`:3634` y `:3644`): sus tres valores califican una infracción existente y añadir un cuarto valor obligaría a
recongelar `W6-SAN-02` y a tocar los siete módulos de sanciones, que es justo lo que la oleada evita al declarar
la enumeración una sola vez.

**Quién tiene razón.** **Ambos**, y la culpa es del Planner: la `note` prometía un campo que la spec no declaraba.
El Oracle acertó al escalarlo como hueco del contrato, el Coder al no inventar un campo fuera de contrato.

### 4.2. La zona residual de la incidencia superior al 50 por ciento no tiene clase en el texto, y el módulo no la inventa

La duda de severidad `media` del cierre del Oracle y la equivalente del Coder coinciden en el diagnóstico, y este
ADR lo fija: con `incorrect_bookkeeping_incidence_share > 50%` y `fraudulent_means_used = false` las entradas son
incoherentes entre sí —la letra b) del apartado 2 saca la conducta del tramo leve «cualquiera que sea la cuantía»
(`:3880`) y la letra b) del apartado 3 solo alcanza hasta el 50 por ciento (`:3890`), de modo que el texto no le
da clase—. El cierre legal existe y vive fuera del art. 192: el art. 184.3.a) 3.º hace anomalía sustancial —y por
tanto medio fraudulento— la llevanza incorrecta con incidencia superior al 50 por ciento, y entonces la clase es
muy grave por el apartado 4 (`:3896`). **Decisión.** El módulo **no** inventa una clase para esa combinación y los
tests **no** aseveran ninguna clase en ella: los casos del 50,01 por ciento afirman solo la base, y el caso con
`fraudulent_means_used = true` fija el resultado coherente (`VerySerious`). Es una precondición del llamador
(ADR 003 §4.4) y se documenta en las `notes` del ticket.

### 4.3. Las tres dudas menores del mismo cierre

1. **Art. 191.5 y art. 193** (severidad `baja`): la exclusión de la sanción del art. 193 cuando el art. 191.5 ya
   sanciona la devolución la publica `W6-SAN-03` como `article_193_penalty_excluded` y **no** este módulo, para no
   declarar dos veces el mismo hecho (ADR 019 §7.5). Ninguna cifra del art. 193 cambia.
2. **`incorrect_bookkeeping_incidence_share` como fracción en `[0, 1]`**: se confirma; es lo que produce
   `Lgt_penalty_common_rules` al dividir el importe mal llevado entre la base de la sanción, y el umbral se
   compara en `decimal` (ADR 003 §3.a), nunca con un producto sobre `money`.
3. **`check_boundaries.py` ignora `oracle_test_file`**: el script construye la lista con `test_file` y
   `test_files`, y deja fuera el fichero del Oracle, de modo que la puerta de fronteras de esta tanda no lo
   mira. **Decisión:** es un hueco de herramienta, no de este ticket; se aplaza a `scripts/check_boundaries.py`
   (añadir `oracle_test_file` a `ticket_test_files`) y mientras tanto el Oracle conserva la evidencia en su
   fichero —los tres literales `$2,999.99`, `$3,000.00` y `$3,000.01`, `-$0.01`, `-$500.00` y el divisor cero—,
   que es lo que `AGENTS.md` §2 exige.

### 4.4. El suelo `$0` y el signo de la base: criterio único para las dos sanciones

El encargo pide aplicar de forma coherente la regla del ADR 023 §2 y resolver la posible contradicción con el
ADR 003 §4.1. **No hay contradicción, y conviene dejarlo escrito** porque es la duda que volverá en cada ticket
con importes:

| Magnitud | ¿Suelo `$0`? | Fundamento |
| :--- | :---: | :--- |
| `sanction_base` del art. 192.1 (diferencia entre la liquidación adecuada y la que procedería de los datos declarados) | **No**: conserva su signo | El precepto no acota la diferencia (`:3872`) y el ADR 023 §2 manda que un sumando de base conserve su signo; una diferencia negativa es un dato fuera de dominio que el llamador no debe entregar (ADR 003 §4.4), no un supuesto que el módulo recorte |
| `sanction_base` del art. 193.1 (cantidad devuelta indebidamente) | **No** | Es el importe legal que nombra el precepto (`:3906`), sin operación alguna |
| Porcentajes de multa (`0.5`, `0.5`/`1.0`, `1.0`/`1.5`) | No aplica | Son fracciones `decimal` en `[0, 1]`; el importe lo obtiene el consumidor con un solo producto (ADR 003 §3.d y §3.e.2) |

El suelo `$0` del ADR 003 §4.1 rige «en toda deducción **en cuota**» y donde el texto lo manda; una base de
sanción no es una deducción en cuota ni el texto la acota en ningún artículo de esta oleada. Las dos reglas
conviven sin excepción que añadir.

### 4.5. Indicaciones al Coder (`W6-SAN-04`)

1. Pega el bloque `catala-metadata` **nuevo y completo** (huella nueva del §«Consecuencias»): el
   `input regularisation_under_article_27 content boolean` y el `output infringement_exists content boolean` en
   `LgtPenaltyIncompleteDeclaration`. `LgtPenaltyImproperRefunds` no cambia.
2. `infringement_exists` es falso cuando `regularisation_under_article_27` es verdadero, y verdadero en otro
   caso. Escríbelo como booleano positivo sobre el hecho del llamador, sin condición negativa sobre un hecho que
   no se declara (`AGENTS.md` §1.2).
3. La clase, la base y los porcentajes no cambian de fórmula: la exclusión es del tipo, no de la escala.
4. Documenta en el comentario del scope la cita literal de `:3868` y la del art. 27 (`:542` y `:548`), y deja
   escrito en la `note` del campo que el hecho del art. 27 lo calcula `W6-LGT-02`.
5. Añade los casos de regularización a tus tests: la misma base y los mismos hechos con
   `regularisation_under_article_27 = true` dan `infringement_exists = false`, y con `false` dan `true` con la
   clase que ya esperabas. Conserva intactos los tres literales de la escala y las dos clases de entrada
   (`zero_divisor` y `negative_money`).

### 4.6. Indicaciones al Oracle (`W6-SAN-04`)

1. El art. 192.1 (`:3868`) excluye la infracción «salvo que se regularice con arreglo al artículo 27»; el art. 27
   es el de los recargos por declaración extemporánea sin requerimiento previo (`:540` y `:542`) y su recargo
   «excluirá las sanciones que hubieran podido exigirse» (`:548`). Por eso el contrato recibe el hecho y publica
   `infringement_exists`; ya puedes escribir los casos de regularización que no escribiste.
2. Casos que faltan, calculados a mano: (a) base de `$5,000.00` con ocultación y `regularisation_under_article_27
   = true` → `infringement_exists = false`; (b) los mismos hechos con `false` → `true` y la clase que el texto da
   (grave, `$5,000.00 > $3,000.00` con ocultación); (c) el control cruzado en el art. 193: la misma situación
   regularizada por el art. 27 **no** excluye nada, porque el art. 193.1 (`:3902`) no tiene la cláusula, y
   `LgtPenaltyImproperRefunds` sigue publicando la clase. Ese contraste es el que prueba que la exclusión es del
   art. 192 y no del bloque.
3. En la zona de incidencia superior al 50 por ciento con `fraudulent_means_used = false` no aseveres clase
   (§4.2): la base es lo único que el texto fija, y el caso coherente es el de `fraudulent_means_used = true`
   (`VerySerious` por el art. 192.4, `:3896`).
4. Recuerda que tu fichero es el que hoy lleva la evidencia de fronteras del ticket, porque
   `scripts/check_boundaries.py` no lee `oracle_test_file` (§4.3.3): no la quites.

### 4.7. Indicaciones al Auditor (`W6-SAN-04`)

Vigila dos cosas: que `infringement_exists` no se use para recortar la base ni para cambiar la clase (la
exclusión es del tipo), y que el módulo no escriba la condición del art. 27 en negativo sobre
`fraudulent_means_used` o sobre la incidencia —el hecho que el texto nombra es la regularización y es el único que
entra—. Los dos casos de `negative_money` del fichero son la prueba de que la base conserva el signo.

## Dudas del mismo lote que este ADR no reabre

- **`W6-LGT-01` a `W6-LGT-03` y `W6-LGT-05`, `W6-SAN-01` a `W6-SAN-03` y `W6-SAN-05` a `W6-SAN-07`:** cerrados en
  el ADR 018 y el ADR 019 y sin duda abierta en esta tanda. Este ADR no toca su congelación ni sus módulos.
- **El art. 62.3 y el 62.5 a 62.9** (deudas de notificación colectiva y período ejecutivo): siguen fuera del
  alcance de `W6-LGT-04` por decisión del ADR 018 §11.5, y este ADR no los reabre.
- **El art. 69 del RGR y el calendario de fiestas:** no están en `sources/`, y por eso `deadline_is_statutory_holiday`
  y `next_business_day_date` siguen siendo entradas del llamador. El domingo no es un caso de esta deuda (§3.1).

## Resumen de veredictos

| Ticket | Duda | Veredicto | ¿Recongelado? | Relanzar |
| :--- | :--- | :--- | :--- | :--- |
| `W6-LGT-06` | El día inicial del devengo (§1.1) | **Oracle** | Sí: cabecera del scope | Coder (pegar metadata; su módulo ya calcula bien) y Oracle (nada que cambiar) |
| `W6-LGT-06` | La fecha de los hechos del art. 67.2 (§1.2) | **Ambos** | Sí: campo nuevo | Coder y Oracle (renombrar el campo en los casos `G_*`) |
| `W6-LGT-06` | Las ramas del caso c) y del caso d) (§1.3 y §1.4) | **Ambos** | Sí, por las `notes` | Nadie por esta duda |
| `W6-LGT-07` | El día del reinicio del art. 68.7 (§2.1) | **Oracle** | Sí: cabecera del scope | Coder (cuatro escenarios del §2.5) |
| `W6-LGT-07` | El párrafo tercero del art. 68.7 (§2.2) | **Oracle** | Sí: campo nuevo | Coder y Oracle (cuatro casos nuevos) |
| `W6-LGT-04` | El vencimiento en domingo (§3.1) | **Auditor** | Sí: interno renombrado | Coder (domingo y nombre) y Oracle (tres escenarios) |
| `W6-LGT-04` | El art. 62.4 y la frase del 19/21 (§3.2 y §3.3) | **Auditor** | No | Coder (transcripción) y Oracle (frase) |
| `W6-SAN-04` | La regularización del art. 27 (§4.1) | **Ambos** (fallo del Planner) | Sí: campo y salida nuevos | Coder y Oracle |
| `W6-SAN-04` | La zona residual del 50,01 % (§4.2) | **Ambos** | Sí, por las `notes` | Nadie por esta duda |

## Consecuencias

1. **Recongelación de cuatro tickets.** `docs/wave6_backlog/lgt_deuda.json` y
   `docs/wave6_backlog/lgt_sanciones.json` actualizan la `catala_metadata` de sus tickets y su huella, y la unión
   de cada fragmento en `planner_freeze`:

   | Ticket | Huella anterior | Huella nueva |
   | :--- | :--- | :--- |
   | `W6-LGT-04` (`Lgt_voluntary_period_deadlines`) | `3767c1d0147207b2445ac30c8651804c2599b655283d4c7f5efbe420a5243bcd` | `c3b5bc69ecbe91093f6adf90a82ee4194b542537399bd282b62bd4c821e868a1` |
   | `W6-LGT-06` (`Lgt_prescription_computation`) | `292afb7367bf4d885f15be40f55f2851d0994852696fc646ee4e1248a37ec9c4` | `c5a507895818ad9588920c190861851b3a147a1fd8cb7aa746c6c63dd3f3eba9` |
   | `W6-LGT-07` (`Lgt_prescription_interruption`) | `3c1034fe01c80dc7fc6e20a5846732baae914126fcf90562edd77813df945262` | `58b60903a75c6ca1d8e4879727f0ba6787d259a1b773a8480fd87e566b2ca8c6` |
   | `W6-SAN-04` (`Lgt_penalty_assessment_and_refunds`) | `02bc355b62ae52b54d127320a60745d8f373b54aec2291b61e1bde2272b9aa5a` | `d77ce6a18c09999dde402b65b8c2ec4fe3fe8c635165e42be09c92e18b74c3fe` |
   | `planner_freeze` de `lgt_deuda.json` (unión de los siete) | `e9885a5c24b43a33d702e2fa6a1ec048b9b892c97bf1b9becb1424e62d9f8fb8` | `8ddceefc593b59c7aea0db8413e7e9598bb1519bf774139998495d96d077e15a` |
   | `planner_freeze` de `lgt_sanciones.json` (unión de los siete) | `fd7982fb48664a171794606f1fcb07391f3895b321ee124fb32615790733f8e8` | `8280505ea7477cd5a94285b45f2372acce4cd72155f8356a0cc03606fb0696b3` |

   `frozen_at` sigue en `2026-12-12`. Los otros ocho tickets de los dos fragmentos no cambian: sus módulos están
   en implementación y ni su interfaz ni su huella se tocan.

2. **La unión de `lgt_deuda.json` estaba desfasada y se rehace.** Al reconstruirla según la regla declarada en
   `planner_freeze.rule` —los bloques de `module_order` unidos por una línea en blanco, sin normalizar— aparece
   una diferencia con la que había: la unión decía `input prescribed_right content LgtPrescribedRight` y el
   ticket `W6-LGT-07` congela `Lgt_prescription_periods.LgtPrescribedRight`, que es la forma correcta (el módulo
   lo importa con `> Using Lgt_prescription_periods`). La unión nueva la recoge. El desfase no había roto
   `check_repo.py`, que solo compara cada huella con su texto, pero es el tipo de errata que el siguiente Lector
   copiaría al módulo.

3. **Notas y redondeos.** Las `notes` de `W6-LGT-06` fijan el día de devengo como excepción, las cuatro ramas del
   caso c) y las dos del caso d), y el campo de los hechos de la responsabilidad. Las de `W6-LGT-07` fijan el día
   del reinicio en el 68.6 **y** en el 68.7 y la exclusión del párrafo tercero. Las de `W6-LGT-04` fijan que el
   módulo detecta sábado y domingo. Las de `W6-SAN-04` fijan la exclusión del art. 27 y la zona residual del 50,01
   por ciento. Ningún `rounding_notes` cambia: los cuatro módulos no calculan importes salvo los dos de sanción, y
   sus redondeos ya estaban fijados.

4. **La metadata nueva tipa.** Los catorce bloques de los dos fragmentos —los cuatro recongelados y los diez que
   no cambian— se han pasado por `LD_LIBRARY_PATH= nix develop --command catala typecheck -I src/core -I
   src/lgt/2026 --stdlib=…` (Catala 1.3.2) desde la raíz del repo, como ficheros temporales fuera del repo
   (`/tmp/p029/all/`), con `> Module Scratch_<módulo>`, los `> Using` de su `module_header` y el bloque dentro de
   una valla ```` ```catala-metadata ````. **Los catorce terminan en «Typechecking successful!»**, incluidos los
   campos nuevos (`responsibility_facts_date`, `administrative_court_suspension_agreed`,
   `regularisation_under_article_27` e `infringement_exists`). Lo que no se tipa como un solo fichero es la unión
   de cada fragmento: al concatenar los siete bloques, los tipos que los consumidores nombran cualificados
   (`Lgt_prescription_periods.LgtPrescribedRight`, `Lgt_penalty_common_rules.LgtInfringementClass`) quedan
   declarados en el mismo fichero y Catala los lee como un nombre sin resolver; la unión es un artefacto del
   Planner que no se pega en ningún módulo, su huella la verifica `scripts/check_repo.py` y el tipado de su
   contenido queda cubierto bloque a bloque. La comprobación no es un verde en vacío: el mismo comando con un
   tipo inventado falla con «Unknown built-in type».

5. **A quién se relanza.** `W6-LGT-06`: el Coder (pegar la metadata nueva y leer el campo de los hechos) y el
   Oracle (renombrar el campo en sus casos `G_*`; los cinco del devengo no cambian). `W6-LGT-07`: el Coder (sumar
   el día del 68.7 y aplicar el párrafo tercero) y el Oracle (los dos casos nuevos del 68.7 y los dos escenarios
   del derecho b) reactivados). `W6-LGT-04`: el Coder (domingo, nombre del interno y art. 62.4 literal) y el
   Oracle (los tres escenarios del domingo y la frase del 19 y el 21). `W6-SAN-04`: el Coder (el campo y la
   salida nuevos) y el Oracle (los tres casos de regularización). El Auditor vuelve a auditar los cuatro en
   *streaming* (§5.7 de `AGENTS.md`).

6. **`src/` no se toca desde el Planner.** Los esqueletos de `src/lgt/2026/` conservan la metadata anterior dentro
   de su valla hasta que el Coder pegue la nueva, y su línea de huella queda desfasada a propósito; el contrato
   del fragmento viaja en el prompt del ticket. Las cuatro entradas nuevas de `consumes` van marcadas `pending` con
   su `note`, y `check_repo.py` y `check_contracts.py` quedan en verde con el desfase (registradas, no bloqueando).

   La salida nueva `infringement_exists` de `W6-SAN-04` se declara en la `catala-metadata` del ticket y en sus
   `notes`, pero **no** se añade a su lista `produces`: el esquema del fragmento estatal no admite los campos
   `status` y `note` en una entrada de `produces`, y una entrada sin marca apuntaría a un esqueleto que todavía no
   declara la salida, lo que dejaría `check_contracts.py` en rojo por un desfase que resuelve el propio Coder al
   pegar la metadata. La entrada viaja con el cambio del módulo; ningún otro ticket consume ese campo.

7. **`sources/` no se toca:** ninguna redacción nueva y ninguna instantánea histórica; `MANIFEST.json` sigue
   igual. El Código Civil se sigue citando por el ADR 001 y su instantánea `CODIGO_CIVIL` (§«Deuda documental» del
   ADR 003).

8. **Glosario.** No hay constructores ni entradas nuevas que proponer: los tres campos añadidos
   (`responsibility_facts_date`, `administrative_court_suspension_agreed` y `regularisation_under_article_27`) y la
   salida nueva (`infringement_exists`) son términos del propio articulado, y `docs/glossary_proposals/W6-LGT.md`
   no cambia.

9. **Las dos puertas, en verde después del recongelado.** `python3 scripts/check_repo.py` termina en
   `check_repo.py OK` con rc=0 (49 avisos, ninguno de este ADR: los de fronteras del bloque 0 y de las
   comunidades son anteriores) y `python3 scripts/check_contracts.py` termina en `check_contracts.py OK` con
   rc=0 (105 `mismatch`, 706 `pending` y 28 avisos registrados, que son la deuda de interfaz ya declarada más las
   cuatro entradas nuevas de este ADR). La primera pasada de `check_repo.py` **sí** falló: el esquema del
   fragmento estatal no admite `status` ni `note` en una entrada de `produces`, y esa es la razón por la que la
   salida nueva de `W6-SAN-04` no viaja en la lista `produces` (§6).

10. **Riesgo asumido.** §1.3, §1.4, §2.2, §2.4 y §4.2 son lecturas y no texto literal. La de §2.2 es la que más
   se aparta de la práctica administrativa —el párrafo tercero del art. 68.7 se aplica aquí a todo el apartado,
   incluido el concurso del párrafo segundo— y si una consulta vinculante de la DGT o el TEAC fijan otra cosa, se
   enmienda este ADR y se recongelan `W6-LGT-07` y su unión. La de §4.2 deja una combinación de entradas sin
   clase en el texto en lugar de inventarla; el precio es que un llamador incoherente recibe la base y ninguna
   clase, que es información y no un error silencioso.
