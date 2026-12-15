> Module Lsc_director_remuneration
> Using Fiscal_types

# W4-LSC-05 — Carácter gratuito del cargo, límite de la remuneración anual y contrato del consejero ejecutivo

Carácter gratuito del cargo de administrador y sistema de remuneración estatutario con sus siete
conceptos retributivos (art. 217.1 y 217.2 de la LSC), tope anual del conjunto del consejo aprobado
por la junta general (art. 217.3) y regla del contrato del consejero delegado o con funciones
ejecutivas (art. 249.3 y 249.4).

Texto literal copiado sin modificar de `sources/lsc_1_2010/2026/BOE-A-2010-10544.md`, la norma
fijada en `sources/MANIFEST.json` para el ejercicio 2026. Las notas de consolidación del BOE se
copian sin el `>` inicial de la cita, que en Catala sería una directiva de módulo.

```catala-metadata
declaration enumeration LscDirectorRemunerationConcept:
  # Art. 217.2, letras a) a g): conceptos retributivos que puede fijar el sistema de
  # remuneración establecido en los estatutos.
  -- FixedAllowance
  -- AttendanceFees
  -- ProfitParticipation
  -- VariableRemunerationWithIndicators
  -- SharesOrShareLinkedRemuneration
  -- SeveranceIndemnities
  -- SavingsOrPensionSchemes

declaration structure LscDirectorRemunerationItem:
  # Art. 217.2: retribución percibida por un administrador en su condición de tal, con el
  # concepto del sistema de remuneración al que corresponde.
  data concept content LscDirectorRemunerationConcept
  data amount content money

declaration scope LscDirectorRemunerationRegime:
  # Art. 217.1: el cargo de administrador es gratuito, a menos que los estatutos sociales
  # establezcan lo contrario determinando el sistema de remuneración.
  input remuneration_system_set_in_bylaws content boolean
  output office_is_gratuitous content boolean

declaration scope LscDirectorRemunerationMaximum:
  # Art. 217.3: el importe máximo de la remuneración anual del conjunto de los administradores en
  # su condición de tales debe estar aprobado por la junta general y permanece vigente mientras
  # no se apruebe su modificación.
  input annual_maximum_approved_by_general_meeting content money
  input directors_remuneration content list of LscDirectorRemunerationItem
  internal total_remuneration_of_the_board content money
  internal excess_over_approved_maximum content money
  output total_annual_remuneration content money
  output excess_remuneration content money
  output remuneration_within_approved_maximum content boolean

declaration scope LscExecutiveDirectorContract:
  # Art. 249.3 y 249.4: el consejero delegado o con funciones ejecutivas necesita contrato
  # aprobado por el consejo, y no puede percibir retribución alguna por funciones ejecutivas
  # cuyas cantidades o conceptos no estén previstos en ese contrato. Lo percibible es lo devengado
  # hasta la cuantía que el contrato prevé y las dos salidas suman el devengado: un concepto
  # ausente no anula la parte que el contrato sí prevé, y sin contrato aprobado no hay previsión
  # alguna (ADR 030 §5.2).
  input contract_approved_by_the_board content boolean
  input executive_functions_remuneration content money
  input amount_provided_in_contract content money
  input all_concepts_provided_in_contract content boolean
  internal non_contractual_amount content money
  output payable_executive_remuneration content money
  output non_contractual_remuneration content money
```

Contrato de las entradas, con su cita:

- `remuneration_system_set_in_bylaws`: el llamador acredita que los estatutos sociales «establezcan
  lo contrario determinando el sistema de remuneración» (art. 217.1). Es un hecho estatutario, no un
  importe: el módulo no elige el sistema, solo comprueba que existe.
- `annual_maximum_approved_by_general_meeting`: el importe máximo anual que la junta general
  aprobó para el conjunto de los administradores (art. 217.3), vigente «en tanto no se apruebe su
  modificación». Llega ya aprobado por el órgano competente.
- `directors_remuneration`: las retribuciones devengadas por cada administrador en su condición de
  tal, cada una con el concepto del art. 217.2 al que corresponde. El llamador aporta la
  clasificación; este módulo solo agrega importes. Una indemnización por un cese motivado por el
  incumplimiento de las funciones de administrador no se clasifica como `SeveranceIndemnities`,
  porque el art. 217.2.f) exige que el cese «no estuviese motivado por el incumplimiento» y la
  enumeración congelada no tiene variante para la salvedad (ADR 030 §5.3.2).
- `contract_approved_by_the_board`: el llamador acredita que el consejo aprobó previamente el
  contrato del art. 249.3 «con el voto favorable de las dos terceras partes de sus miembros». El
  cómputo de la mayoría es procedimiento y no se modela (ADR 020 §9).
- `executive_functions_remuneration`: retribución devengada por el desempeño de funciones
  ejecutivas (art. 249.4).
- `amount_provided_in_contract`: la cuantía que el contrato del art. 249.4 detalla para esas
  funciones ejecutivas. El llamador acredita además que el contrato «deberá ser conforme con la
  política de retribuciones aprobada, en su caso, por la junta general» (art. 249.4, párrafo último,
  `sources/lsc_1_2010/2026/BOE-A-2010-10544.md:2623`): es una precondición suya y no un importe, así
  que no cambia ninguna cifra del módulo (ADR 030 §5.3.1).
- `all_concepts_provided_in_contract`: el llamador acredita que el contrato detalla «todos los
  conceptos por los que pueda obtener una retribución por el desempeño de funciones ejecutivas»
  (art. 249.4, párrafo primero). Es un hecho que califica el motivo de la parte no contractual y no
  altera el importe: la retribución del concepto ausente ya queda fuera de `amount_provided_in_contract`
  (ADR 030 §5.2.3).

## Artículo 217. Remuneración de los administradores.

1\. El cargo de administrador es gratuito, a menos que los estatutos sociales establezcan lo contrario determinando el sistema de remuneración.

2\. El sistema de remuneración establecido determinará el concepto o conceptos retributivos a percibir por los administradores en su condición de tales y que podrán consistir, entre otros, en uno o varios de los siguientes:

a) una asignación fija,

b) dietas de asistencia,

c) participación en beneficios,

d) retribución variable con indicadores o parámetros generales de referencia,

e) remuneración en acciones o vinculada a su evolución,

f) indemnizaciones por cese, siempre y cuando el cese no estuviese motivado por el incumplimiento de las funciones de administrador y

g) los sistemas de ahorro o previsión que se consideren oportunos.

3\. El importe máximo de la remuneración anual del conjunto de los administradores en su condición de tales deberá ser aprobado por la junta general y permanecerá vigente en tanto no se apruebe su modificación. Salvo que la junta general determine otra cosa, la distribución de la retribución entre los distintos administradores se establecerá por acuerdo de éstos y, en el caso del consejo de administración, por decisión del mismo, que deberá tomar en consideración las funciones y responsabilidades atribuidas a cada consejero.

4\. La remuneración de los administradores deberá en todo caso guardar una proporción razonable con la importancia de la sociedad, la situación económica que tuviera en cada momento y los estándares de mercado de empresas comparables. El sistema de remuneración establecido deberá estar orientado a promover la rentabilidad y sostenibilidad a largo plazo de la sociedad e incorporar las cautelas necesarias para evitar la asunción excesiva de riesgos y la recompensa de resultados desfavorables.

<small>Se modifica por el art. único.10 de la Ley 31/2014, de 3 de diciembre. [Ref. BOE-A-2014-12589](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12589).</small>

<small>Redactado el apartado 2 conforme a la corrección de errores publicada en BOE núm. 210, de 30 de agosto de 2010. [Ref. BOE-A-2010-13539](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-13539)</small>

## Artículo 249. Delegación de facultades del consejo de administración.

1\. Cuando los estatutos de la sociedad no dispusieran lo contrario y sin perjuicio de los apoderamientos que pueda conferir a cualquier persona, el consejo de administración podrá designar de entre sus miembros a uno o varios consejeros delegados o comisiones ejecutivas, estableciendo el contenido, los límites y las modalidades de delegación.

2\. La delegación permanente de alguna facultad del consejo de administración en la comisión ejecutiva o en el consejero delegado y la designación de los administradores que hayan de ocupar tales cargos requerirán para su validez el voto favorable de las dos terceras partes de los componentes del consejo y no producirán efecto alguno hasta su inscripción en el Registro Mercantil.

3\. Cuando un miembro del consejo de administración sea nombrado consejero delegado o se le atribuyan funciones ejecutivas en virtud de otro título, será necesario que se celebre un contrato entre este y la sociedad que deberá ser aprobado previamente por el consejo de administración con el voto favorable de las dos terceras partes de sus miembros. El consejero afectado deberá abstenerse de asistir a la deliberación y de participar en la votación. El contrato aprobado deberá incorporarse como anejo al acta de la sesión.

4\. En el contrato se detallarán todos los conceptos por los que pueda obtener una retribución por el desempeño de funciones ejecutivas, incluyendo, en su caso, la eventual indemnización por cese anticipado en dichas funciones y las cantidades a abonar por la sociedad en concepto de primas de seguro o de contribución a sistemas de ahorro. El consejero no podrá percibir retribución alguna por el desempeño de funciones ejecutivas cuyas cantidades o conceptos no estén previstos en ese contrato.

El contrato deberá ser conforme con la política de retribuciones aprobada, en su caso, por la junta general.

<small>Se modifica por el art. único.24 de la Ley 31/2014, de 3 de diciembre. [Ref. BOE-A-2014-12589](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12589).</small>

```catala
scope LscDirectorRemunerationRegime:
  # Art. 217.1: «El cargo de administrador es gratuito, a menos que los estatutos sociales
  # establezcan lo contrario determinando el sistema de remuneración». El sistema estatutario es la
  # única excepción que el precepto admite; sin él, el cargo no se retribuye.
  definition office_is_gratuitous equals
    not (remuneration_system_set_in_bylaws)
```

```catala
scope LscDirectorRemunerationMaximum:
  # Art. 217.3: la remuneración anual del conjunto de los administradores «en su condición de
  # tales» es la suma de lo devengado con cada uno de los conceptos del art. 217.2. Los sumandos
  # llegan como importes legales en `money`, de modo que la suma es exacta y no hay producto ni
  # división que redondear (ADR 003 §3.c.2).
  definition total_remuneration_of_the_board equals
    Money.sum of (map each item among directors_remuneration to item.amount)

  # Art. 217.3: el importe aprobado por la junta general es un techo, y lo que lo supera no cabe en
  # el acuerdo. El exceso es no negativo por construcción, y es eso —y no el total— lo que se acota
  # en `$0` (ADR 003 §4.1).
  definition excess_over_approved_maximum equals
    Money.max of $0, (total_remuneration_of_the_board - annual_maximum_approved_by_general_meeting)

  definition total_annual_remuneration equals total_remuneration_of_the_board

  definition excess_remuneration equals excess_over_approved_maximum

  # Art. 217.3: la remuneración cabe en el acuerdo de la junta, que «permanecerá vigente en tanto no
  # se apruebe su modificación», cuando no lo supera; el importe exactamente igual al máximo sigue
  # dentro (ADR 003 §3.b).
  definition remuneration_within_approved_maximum equals
    total_annual_remuneration <= annual_maximum_approved_by_general_meeting
```

```catala
scope LscExecutiveDirectorContract:
  # Art. 249.3 y 249.4: la retribución ejecutiva se percibe con el contrato aprobado previamente por
  # el consejo. El art. 249.4 prohíbe la retribución «cuyas cantidades o conceptos no estén previstos
  # en ese contrato» (`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:2621`), partida por partida, y no
  # la que el contrato sí prevé: lo percibible es lo devengado menos esa parte no prevista, que es la
  # lectura del ADR 030 §5.2 y no una frase del BOE. Sin contrato aprobado no hay «ese contrato» al
  # que el párrafo cuarto remite y no hay previsión alguna (ADR 020 §9).
  definition payable_executive_remuneration equals
    if contract_approved_by_the_board then
      Money.min of executive_functions_remuneration, amount_provided_in_contract
    else $0

  # Art. 249.4: la parte no amparada por el contrato es el exceso de lo devengado sobre la cuantía
  # que el contrato prevé. Se acota en `$0` porque un exceso negativo es una contradicción en los
  # términos: no hay retribución devengada al margen de un contrato que prevé más (ADR 003 §4.1).
  definition non_contractual_amount equals
    Money.max of $0, (executive_functions_remuneration - amount_provided_in_contract)

  # Art. 249.4: las dos salidas reparten el devengado y suman siempre la retribución ejecutiva. La no
  # contractual es la resta exacta de lo percibible, con el signo del devengado, de modo que ninguna
  # partida se pierde ni se cuenta dos veces y un devengo negativo se publica tal cual (ADR 030 §5.2
  # y ADR 023 §2). El `internal non_contractual_amount` conserva el exceso acotado en `$0`, que
  # coincide con esta resta cuando el contrato está aprobado.
  definition non_contractual_remuneration equals
    executive_functions_remuneration - payable_executive_remuneration
```

## Notas de modelado

1. **El cargo gratuito es la regla y el sistema estatutario la excepción (art. 217.1).** El precepto
   invierte el orden habitual —lo gratuito es lo que se presume— y así se publica: una sola salida
   booleana que dice si el cargo se retribuye, sin importe, porque el art. 217.1 no fija cuantía
   alguna.
2. **La enumeración del art. 217.2 es abierta y aquí se cierra en sus siete letras.** El texto dice
   «entre otros» y «uno o varios»; el módulo no elige el sistema de remuneración ni inventa conceptos
   nuevos, solo clasifica lo que el llamador aporta, y por eso cada partida lleva su concepto
   (ADR 020 §7).
3. **La suma de conceptos no redondea.** Son importes legales en `money` y la ley no describe más
   operación que agregarlos; el techo se aplica con una resta y un `Money.max`, no con un producto ni
   con una división (ADR 003 §3.b y §3.c.2).
4. **El máximo del art. 217.3 es del conjunto, no de cada administrador.** El precepto limita «la
   remuneración anual del conjunto de los administradores en su condición de tales» y deja la
   distribución interna al acuerdo de éstos o del consejo: el módulo no reparte nada entre consejeros
   y el exceso se mide sobre el agregado.
5. **El art. 217.4 queda fuera.** La «proporción razonable con la importancia de la sociedad» y los
   «estándares de mercado de empresas comparables» son un juicio, no una magnitud calculable
   (ADR 020 §1 y §7).
6. **Del art. 249 solo entran los apartados 3 y 4.** Los apartados 1 y 2 son procedimiento —designación
   de consejeros delegados, mayorías de dos tercios y eficacia registral— y no fijan importe; del
   apartado 4 se modela la regla de que no se percibe retribución por funciones ejecutivas cuyas
   cantidades o conceptos no estén en el contrato (ADR 020 §9).
7. **La prohibición del art. 249.4 es por partidas, no por el total.** El precepto no dice «el
   consejero no podrá percibir retribución alguna» a secas: dice «retribución alguna [...] cuyas
   cantidades o conceptos no estén previstos en ese contrato», y el relativo «cuyas» limita la
   prohibición a la retribución afectada. Con la interfaz congelada, lo percibible es lo devengado
   hasta la cuantía que el contrato prevé y lo no contractual es el exceso: aprobar el contrato sin
   detallar todos los conceptos no anula la parte que el contrato sí prevé, porque la cuantía
   prevista es la que el contrato detalla para los conceptos que cubre. Solo la falta de contrato
   aprobado deja lo percibible en `$0`, porque entonces no hay «ese contrato» al que el párrafo
   cuarto remite (ADR 030 §5.2).
8. **`all_concepts_provided_in_contract` califica el motivo y no altera el importe.** Es un hecho del
   llamador —el contrato detalla «todos los conceptos» del art. 249.4, párrafo primero, o no— y con
   este contrato de datos no hay cifra adicional que deducir de él: la parte correspondiente al
   concepto ausente ya queda fuera de la cuantía prevista, que es la que el contrato detalla para
   los conceptos que cubre. El *scope* no lo lee para publicar un importe distinto (ADR 030 §5.2.3).
9. **Las dos salidas del contrato reparten el devengado sin acotar por separado.** `payable` conserva
   el signo del importe devengado —es lo devengado hasta la cuantía prevista, sin `$0` de por
   medio— y `non_contractual` es la resta exacta de lo percibible, de modo que suman siempre la
   retribución ejecutiva (ADR 030 §5.2 y ADR 023 §2). El suelo `$0` recae solo sobre el exceso
   `non_contractual_amount`, que es no negativo porque un exceso negativo es una contradicción en
   los términos (ADR 003 §4.1). Un importe devengado negativo es un dato fuera de dominio del
   llamador y se publica con su signo (ADR 003 §4.4).
10. **Este módulo no califica el gasto.** Publica el importe y los hechos que el art. 15.a) y el
   art. 15.e), párrafo cuarto, de la LIS necesitan para decidir la deducibilidad y la calificación
   fiscal, que son de la Oleada 4B (ADR 020 §7).
11. **Lo que falta para cerrar el ticket es de la spec, no de la prosa.** Dos hechos del art. 249.4 no
   tienen consecuencia en este contrato de datos y no se pueden dar sin recongelar la
   `catala-metadata`, que es del Planner: (a) `all_concepts_provided_in_contract` es un `input` que
   ninguna definición lee —el aviso «Unused variable» de `clerk typecheck` es la prueba mecánica— y
   (b) el requisito de que el contrato «deberá ser conforme con la política de retribuciones» no tiene
   ni `input` ni salida: se acredita como precondición del llamador (ADR 030 §5.3.1) y el módulo no lo
   comprueba. Con una sola cuantía prevista y un solo importe devengado no hay forma de dar efecto al
   punto (a) sin inventar el reparto por conceptos, porque la prohibición del párrafo primero es por
   partidas (nota 7) y la cuantía del concepto ausente ya queda fuera de
   `amount_provided_in_contract`; y con la interfaz congelada no hay dónde publicar el punto (b). Por
   eso este módulo **no se declara `auditado`**: la reparación es del Planner —retirar el `input`
   inerte y el `internal non_contractual_amount`, que tampoco consume ninguna salida, o añadir el
   detalle por conceptos y el hecho de la conformidad—, no del Coder ni del auditor. El texto literal
   sí queda corregido en esta pasada: las dos citas del art. 249.4 que se habían apartado del BOE
   están ahora transcritas y fechadas por línea (`:2621` y `:2623`).
