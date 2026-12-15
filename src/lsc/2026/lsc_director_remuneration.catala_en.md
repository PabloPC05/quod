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

declaration enumeration LscExecutiveRemunerationStatus:
  # Art. 249.3 y 249.4: estado del reparto de la retribución ejecutiva. `RemunerationDetermined`
  # publica las dos cuantías; `InputOutOfDomain` declara que una magnitud del llamador está fuera
  # de dominio —importe negativo, conceptos no previstos mayores que lo devengado o cuantía
  # contractual negativa— y deja las dos salidas en `Absent`. Un dato inválido no se acota ni se
  # sustituye por `$0.00`: ese cero sería una cifra que nadie ha acreditado (ADR 049).
  -- RemunerationDetermined
  -- InputOutOfDomain

declaration scope LscExecutiveDirectorContract:
  # Art. 249.3 y 249.4: el consejero delegado o con funciones ejecutivas necesita un contrato
  # aprobado previamente por el consejo y conforme con la política de retribuciones, y no puede
  # percibir retribución alguna por funciones ejecutivas cuyas cantidades o conceptos no estén
  # previstos en ese contrato. Lo percibible es lo devengado por los conceptos previstos, sin el
  # importe de los no previstos y dentro de la cuantía del contrato; las dos salidas suman el
  # devengado. Sin contrato aprobado o no conforme, no hay previsión que ampare percepción alguna
  # (ADR 045 §1 y §3).
  # Las magnitudes se validan publicando su estado, no acotándolas (ADR 049): `remuneration_status`
  # separa el reparto determinado del dato fuera de dominio y, en ese caso, las dos salidas quedan
  # `Absent` para que el consumidor rechace la entrada.
  input contract_approved_by_the_board content boolean
  input contract_conforms_to_remuneration_policy content boolean
  input executive_functions_remuneration content money
  input amount_provided_in_contract content money
  input unforeseeable_concepts_remuneration content money
  internal accrued_executive_remuneration content money
  internal unforeseeable_concepts_applied content money
  internal foreseeable_executive_remuneration content money
  internal contractual_amount_applied content money
  internal remuneration_input_out_of_domain content boolean
  internal payable_determined content money
  output remuneration_status content LscExecutiveRemunerationStatus
  output payable_executive_remuneration content optional of money
  output non_contractual_remuneration content optional of money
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
- `contract_conforms_to_remuneration_policy`: el llamador acredita que el contrato es conforme con
  la política de retribuciones: «El contrato deberá ser conforme con la política de retribuciones
  aprobada, en su caso, por la junta general» (art. 249.4, párrafo último,
  `sources/lsc_1_2010/2026/BOE-A-2010-10544.md:2623`). Es un hecho acreditado y no un cómputo del
  módulo: el módulo no lee la política ni la compara con el contrato, solo publica la consecuencia
  que el precepto anuda a la conformidad (ADR 045 §3).
- `executive_functions_remuneration`: retribución devengada por el desempeño de funciones
  ejecutivas (art. 249.4).
- `amount_provided_in_contract`: la cuantía que el contrato del art. 249.4 prevé para esas funciones
  ejecutivas, es decir, la que el contrato cuantifica. La frase no es del BOE: el precepto habla de
  la retribución «cuyas cantidades o conceptos no estén previstos en ese contrato» y de que «En el
  contrato se detallarán todos los conceptos», y de ahí se sigue la lectura que fija el ADR 045 §2.
- `unforeseeable_concepts_remuneration`: el importe que el llamador ha devengado por los conceptos
  que el contrato no prevé (art. 249.4, párrafo primero, `:2621`). El precepto prohíbe percibir esa
  retribución, y por eso se entrega aparte de `amount_provided_in_contract` en lugar de exigir al
  llamador que reparta el devengado concepto a concepto: el módulo resta el importe que el llamador
  declara no previsto (ADR 045 §2). Un importe negativo, o mayor que lo devengado, es un dato fuera
  de dominio del llamador: no se acota ni se publica como cuantía, sino que deja el reparto en
  `InputOutOfDomain` con las dos salidas `Absent` (ADR 049).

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
  # el consejo y con un contrato conforme con la política de retribuciones (`:2623`). El art. 249.4
  # prohíbe la retribución «cuyas cantidades o conceptos no estén previstos en ese contrato»
  # (`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:2621`), partida por partida, y no la que el
  # contrato sí prevé: lo percibible es lo devengado por los conceptos previstos, sin el importe de
  # los no previstos, y dentro de la cuantía del contrato. Sin contrato aprobado no hay «ese
  # contrato» al que remite el párrafo cuarto, y sin contrato conforme con la política no hay
  # contrato que la ley reconozca: en los dos casos no hay previsión alguna (ADR 045 §1 y §3, y
  # ADR 020 §9).
  # Validación de magnitudes (ADR 049). Lo devengado no puede ser negativo; el importe de los
  # conceptos no previstos no puede exceder de lo devengado —una parte no excede el todo— ni ser
  # negativo; y la cuantía del contrato no puede ser negativa. Nada de eso se acota: un dato fuera
  # de dominio del llamador se publica en `remuneration_status` como `InputOutOfDomain` y las dos
  # cuantías quedan `Absent`, porque acotarlo en `$0` o en el devengado convertía un dato inválido
  # en una retribución válida —una cifra que nadie había acreditado— y el consumidor no podía
  # distinguirla de un reparto realmente determinado.
  definition accrued_executive_remuneration equals executive_functions_remuneration

  definition unforeseeable_concepts_applied equals unforeseeable_concepts_remuneration

  definition foreseeable_executive_remuneration equals
    accrued_executive_remuneration - unforeseeable_concepts_applied

  definition contractual_amount_applied equals amount_provided_in_contract

  definition remuneration_input_out_of_domain equals
    executive_functions_remuneration < $0 or
    unforeseeable_concepts_remuneration < $0 or
    amount_provided_in_contract < $0 or
    unforeseeable_concepts_remuneration > executive_functions_remuneration

  definition remuneration_status equals
    if remuneration_input_out_of_domain then InputOutOfDomain else RemunerationDetermined

  # Art. 249.3 y 249.4: sin contrato aprobado por el consejo, o sin contrato conforme con la
  # política de retribuciones, no hay previsión que ampare percepción alguna y lo percibible es
  # `$0.00`. Ese cero sí es una cifra legal: es la consecuencia que el precepto anuda a un hecho
  # acreditado por el llamador, no un dato corregido.
  definition payable_determined equals
    if contract_approved_by_the_board and contract_conforms_to_remuneration_policy then
      Money.min of foreseeable_executive_remuneration, contractual_amount_applied
    else $0.00

  definition payable_executive_remuneration equals
    if remuneration_input_out_of_domain then Absent else Present content payable_determined

  # Art. 249.4: las dos salidas reparten el devengado y suman siempre lo devengado cuando el reparto
  # está determinado. La no contractual es la resta exacta de lo percibible, de modo que ninguna
  # partida se pierde ni se cuenta dos veces; con `InputOutOfDomain` no hay resta que publicar y la
  # salida queda `Absent`, igual que la percibible (ADR 049).
  definition non_contractual_remuneration equals
    if remuneration_input_out_of_domain then Absent
    else Present content (accrued_executive_remuneration - payable_determined)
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
   prohibición a la retribución afectada. Por eso el devengado por un concepto no previsto llega
   como importe propio (`unforeseeable_concepts_remuneration`) y se resta de lo percibible: detallar
   el concepto en el contrato no anula la parte que el contrato sí prevé, y lo que el contrato no
   prevé no se percibe. Es la lectura que el ADR 045 §2 fija sobre la de ADR 030 §5.2.
8. **`unforeseeable_concepts_remuneration` es un importe del llamador, no un reparto por conceptos.**
   El art. 249.4, párrafo primero, manda detallar «todos los conceptos» en el contrato y el párrafo
   segundo prohíbe percibir la retribución cuyas cantidades o conceptos no estén previstos. El
   módulo no clasifica conceptos ni reparte el devengado: recibe el importe de lo no previsto y lo
   detrae. Un importe negativo es un dato fuera de dominio del llamador, y también lo es el importe
   de los conceptos no previstos que exceda de lo devengado —una parte no excede el todo—: los dos
   se publican como `InputOutOfDomain` con las dos salidas `Absent`, sin sustituirlos por `$0` ni por
   el devengado (ADR 049). Corregir el dato a un cero o al total era publicar como retribución una
   cifra que nadie había acreditado.
9. **`contract_conforms_to_remuneration_policy` es un hecho acreditado con consecuencia en la
   percepción.** El párrafo último del art. 249.4 es imperativo («deberá ser conforme») y habla de
   «ese contrato», el mismo al que el párrafo anterior anuda la percepción: un contrato que no es
   conforme con la política de retribuciones aprobada por la junta general no es el contrato que el
   precepto reconoce, y sin él lo percibible es `$0` (ADR 045 §3). El módulo no lee la política ni
   la compara con el contrato: el llamador acredita la conformidad.
10. **Las dos salidas del contrato reparten el devengado y suman siempre lo devengado cuando el
   reparto está determinado.** `payable` es la parte de los conceptos previstos dentro de la cuantía
   contractual y `non_contractual` la resta exacta, de modo que las dos suman el devengado sin perder
   ninguna partida (ADR 045 §1 y ADR 023 §2). Con `InputOutOfDomain` no hay reparto que publicar y
   las dos quedan `Absent` (ADR 049).
11. **Este módulo no califica el gasto.** Publica el importe y los hechos que el art. 15.a) y el
   art. 15.e), párrafo cuarto, de la LIS necesitan para decidir la deducibilidad y la calificación
   fiscal, que son de la Oleada 4B (ADR 020 §7).
12. **El carácter ejecutivo del contrato es una calificación previa del llamador.** Que el consejero
   sea «consejero delegado» o tenga «funciones ejecutivas» (art. 249.3) es un hecho mercantil
   acreditado, no algo que el módulo deduzca del nombre del cargo, del contenido del contrato ni de
   un porcentaje de dedicación.
13. **La validación de magnitudes no sustituye a la acreditación del llamador.** Publicar el estado
   del reparto no convierte un contrato en conforme ni una política en aplicable: la aprobación del
   consejo y la conformidad con la política de retribuciones siguen siendo hechos que el llamador
   acredita y el módulo solo recibe (ADR 049 §2).
14. **La calificación previa del llamador queda escrita, no supuesta.** El módulo no deduce de los
   importes que el consejero sea ejecutivo, que el contrato esté aprobado, que sea conforme con la
   política ni que los conceptos estén previstos: esas cuatro calificaciones llegan acreditadas y el
   módulo solo publica su consecuencia. Un `InputOutOfDomain` no las revisa ni las presume: dice que
   el reparto no se puede determinar con los datos recibidos (ADR 049 §2).
