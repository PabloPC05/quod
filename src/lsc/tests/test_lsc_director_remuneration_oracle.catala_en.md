> Using Lsc_director_remuneration
> Using Fiscal_types

# Tests (Oracle) — W4-LSC-05 Carácter gratuito del cargo, límite de la remuneración anual y contrato del consejero ejecutivo

Oracle ciego: cada valor esperado de este fichero está deducido a mano del texto legal fijado, sin
ejecutar el módulo y sin haber leído el código del Coder ni sus tests (`AGENTS.md` §2 y §5.2).
Fuente única: `sources/lsc_1_2010/2026/BOE-A-2010-10544.md` (BOE-A-2010-10544, commit
`71d07b76177e89a689b272407a8a08ec108cd77c`), art. 217 (líneas 2275-2302) y art. 249 (líneas
2613-2626).

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`413ff6531e3cbb6711ba3a876765687c5af7b3e1d7377c08b1f93cb1ed6d8fc2`, la que fijan `ADR 030 §5.2`
(la prohibición del art. 249.4 es por partidas y las dos salidas suman el devengado) y `ADR 045`
para `LscExecutiveDirectorContract`: lo percibible es lo devengado por los conceptos previstos, sin
el importe de los no previstos y dentro de la cuantía del contrato, y solo con un contrato aprobado
por el consejo **y** conforme con la política de retribuciones; sin contrato aprobado o no conforme
no hay previsión alguna. Los tres *scopes* del ticket son
`LscDirectorRemunerationRegime`, `LscDirectorRemunerationMaximum` y
`LscExecutiveDirectorContract`, y todos los escenarios de este fichero se declaran con el prefijo
`Test_W4LSC05_`.

El ticket declara un solo umbral en dinero (`boundary_thresholds`: `$0`) y dos clases de entrada
(`negative_money` y `empty_and_singleton_list`). Este fichero cubre el umbral en `$0.00`, `$0.01` y
en la resta acotada del art. 249.4, y las dos clases con literales negativos (`-$1,200.00`,
`-$500.00`, `-$2,000.00`), una lista vacía y varias listas de un solo elemento. No hay ninguna escala
del impuesto en estos artículos: la escala y la «cuota íntegra» del cuadro del BOE son de otros
tickets de la oleada.

## 0. Texto fijado que se aplica

```text
###### Artículo 217. Remuneración de los administradores.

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
```

```text
###### Artículo 249. Delegación de facultades del consejo de administración.

3\. Cuando un miembro del consejo de administración sea nombrado consejero delegado o se le atribuyan funciones ejecutivas en virtud de otro título, será necesario que se celebre un contrato entre este y la sociedad que deberá ser aprobado previamente por el consejo de administración con el voto favorable de las dos terceras partes de sus miembros. El consejero afectado deberá abstenerse de asistir a la deliberación y de participar en la votación. El contrato aprobado deberá incorporarse como anejo al acta de la sesión.

4\. En el contrato se detallarán todos los conceptos por los que pueda obtener una retribución por el desempeño de funciones ejecutivas, incluyendo, en su caso, la eventual indemnización por cese anticipado en dichas funciones y las cantidades a abonar por la sociedad en concepto de primas de seguro o de contribución a sistemas de ahorro. El consejero no podrá percibir retribución alguna por el desempeño de funciones ejecutivas cuyas cantidades o conceptos no estén previstos en ese contrato.

El contrato deberá ser conforme con la política de retribuciones aprobada, en su caso, por la junta general.
```

Las dos notas de consolidación del art. 217 se citan sin el `>` inicial, que en un `.catala_en.md`
sería una directiva de módulo:

```text
<small>Se modifica por el art. único.10 de la Ley 31/2014, de 3 de diciembre. [Ref. BOE-A-2014-12589](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12589).</small>

<small>Redactado el apartado 2 conforme a la corrección de errores publicada en BOE núm. 210, de 30 de agosto de 2010. [Ref. BOE-A-2010-13539](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-13539)</small>
```

## 1. Cómo se deduce cada salida, a mano

### 1.1 `office_is_gratuitous` (art. 217.1)

El apartado 1 tiene una regla general y una excepción, en ese orden: «El cargo de administrador es
**gratuito**, a menos que los estatutos sociales establezcan lo contrario determinando el sistema de
remuneración». El hecho que publica el llamador es exactamente la excepción
(`remuneration_system_set_in_bylaws`), así que la salida es su negación literal:

| `remuneration_system_set_in_bylaws` | `office_is_gratuitous` | Precepto |
| :--- | :--- | :--- |
| `false` | `true` | art. 217.1, regla general: el cargo es gratuito |
| `true` | `false` | art. 217.1, excepción: los estatutos fijan un sistema de remuneración |

No hay importe, ni plazo, ni escala: la única frontera del *scope* es el valor del booleano, y por eso
solo tiene dos escenarios.

### 1.2 Las tres salidas del art. 217.3

El apartado 3 pone un techo global —«el importe máximo de la remuneración anual del **conjunto** de los
administradores en su condición de tales»— aprobado por la junta y vigente mientras no se modifique.
El llamador entrega el techo (`annual_maximum_approved_by_general_meeting`) y las retribuciones
devengadas por cada administrador con su concepto del art. 217.2 (`directors_remuneration`). De ahí:

- `total_annual_remuneration` = suma exacta de los `amount` de la lista. Es una suma de `money`, sin
  producto ni división, así que no hay redondeo que fijar (ADR 003 §3.d): la suma de dos importes con
  dos decimales tiene dos decimales.
- `excess_remuneration` = `Money.max of $0, (total - techo)`. Es una resta acotada en `$0`
  (ADR 003 §4.1): el exceso no puede ser negativo, pero el total **sí** puede serlo, porque un
  sumando negativo conserva su signo (ADR 023 §2) y el total no es una cuota.
- `remuneration_within_approved_maximum` = `total <= techo`. El texto dice «importe máximo», y el
  máximo se cumple cuando el total no lo **excede**: el caso igual (`total = techo`) está dentro. Es
  la frontera del umbral, y se prueba en `$u`, `$u - 0.01` y `$u + 0.01` del total.

La distribución entre administradores que menciona la segunda frase del apartado 3 es un acuerdo, no
un cálculo: el módulo no reparte nada y este fichero no lo prueba.

### 1.3 Las dos salidas del art. 249.3 y 249.4

El apartado 3 exige, para validez, «un contrato entre este y la sociedad que deberá ser aprobado
previamente por el consejo». El apartado 4 remata: «El consejero no podrá percibir retribución alguna
por el desempeño de funciones ejecutivas cuyas cantidades o conceptos no estén previstos en ese
contrato». La regla se lee en tres pasos, del más general al más concreto:

1. **Sin contrato aprobado no hay retribución ejecutiva.** El presupuesto del apartado 3 es la
   aprobación previa del consejo; sin ella el contrato no vale y nada de lo devengado por funciones
   ejecutivas es percibible. `payable_executive_remuneration = $0.00` y todo lo devengado es no
   contractual (ADR 030 §5.2: «sin contrato aprobado no hay previsión alguna»).
2. **Con contrato aprobado, solo es percibible lo que el contrato prevé.** La cuantía prevista en el
   contrato (`amount_provided_in_contract`) es el techo de lo percibible; si el contrato prevé más de
   lo devengado no se paga lo no devengado. La prohibición del párrafo primero del apartado 4 alcanza
   a la retribución «cuyas cantidades **o** conceptos no estén previstos», de modo que la base
   percibible es lo devengado menos el importe de los conceptos no previstos.
3. **El importe no previsto se detrae y no se percibe.** El llamador entrega el importe devengado por
   los conceptos que el contrato no prevé (`unforeseeable_concepts_remuneration`, art. 249.4, párrafo
   primero). Lo percibible es
   `payable = Money.min of (devengado − importe no previsto, cuantía del contrato)`: si el contrato no
   detalla un concepto, el importe de ese concepto no queda amparado ni por la cuantía global del
   contrato, porque la prohibición es por partidas (ADR 030 §5.2 y ADR 045 §2). Lo no contractual es
   `non_contractual = devengado − payable`, con el signo del devengado.
4. **Un contrato no conforme con la política de retribuciones no sostiene percepción alguna.** El
   párrafo último del apartado 4 es imperativo —«El contrato deberá ser conforme con la política de
   retribuciones aprobada, en su caso, por la junta general»— y se refiere a «ese contrato», el mismo
   al que el párrafo anterior anuda la percepción: si el llamador acredita que no es conforme, el
   precepto no ampara la retribución ejecutiva y lo percibible es `$0.00` (ADR 045 §3).

Las dos salidas son complementarias: `payable + non_contractual = devengado` en todos los casos
(ADR 030 §5.2: «las dos salidas suman el devengado»). Por eso un devengo negativo conserva su signo en
`payable` (ADR 023 §2: es un importe devengado, no una cuota) y no hay ningún importe acotado en `$0`
dentro del cálculo (ADR 045 §1).

### 1.4 Lo que queda fuera

El art. 217.4 («proporción razonable con la importancia de la sociedad … y los estándares de mercado»)
es un juicio sin importe calculable, y el art. 249.1 y 249.2 son procedimiento (delegación y mayorías
de dos tercios): ninguno de los tres se prueba aquí, y este fichero no los echa de menos porque no
tienen salida en la `catala-metadata` congelada. Las indemnizaciones por cese del art. 217.2.f) sí
entran, pero solo como un concepto más de la lista, con la salvedad del texto —«siempre y cuando el
cese no estuviese motivado por el incumplimiento de las funciones de administrador»— como hecho del
llamador que el módulo no recibe: la enumeración congelada no tiene variante para esa salvedad y este
fichero no la prueba.

## 2. Art. 217.1: el cargo gratuito y su excepción

`Test_W4LSC05_Art217_1_Cargo_Gratuito` es la regla general: los estatutos no establecen un sistema de
remuneración, así que el cargo es gratuito.

```catala
#[test]
declaration scope Test_W4LSC05_Art217_1_Cargo_Gratuito:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationRegime

scope Test_W4LSC05_Art217_1_Cargo_Gratuito:
  # Art. 217.1: el llamador no afirma que los estatutos fijen un sistema de remuneración.
  definition result.remuneration_system_set_in_bylaws equals false
  assertion result.office_is_gratuitous = true
```

La excepción del mismo apartado: los estatutos «establezcan lo contrario determinando el sistema de
remuneración», y el cargo deja de ser gratuito.

```catala
#[test]
declaration scope Test_W4LSC05_Art217_1_Sistema_En_Estatutos:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationRegime

scope Test_W4LSC05_Art217_1_Sistema_En_Estatutos:
  # Art. 217.1: los estatutos determinan el sistema de remuneración, que desplaza la gratuidad.
  definition result.remuneration_system_set_in_bylaws equals true
  assertion result.office_is_gratuitous = false
```

## 3. Art. 217.3: el techo anual del conjunto de administradores

### 3.1 El umbral `$0` y las dos formas de la lista

Sin administradores retribuidos —lista vacía— el conjunto devenga `$0.00`, que no excede un techo de
`$0.00`: el exceso es `$0.00` y el techo se cumple. Es a la vez la evidencia de la lista vacía y el
punto `$0.00` del umbral.

```catala
#[test]
declaration scope Test_W4LSC05_Art217_3_Lista_Vacia_Con_Techo_Cero:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_W4LSC05_Art217_3_Lista_Vacia_Con_Techo_Cero:
  # Art. 217.3: sin retribuciones devengadas, el conjunto devenga $0.00 y no excede el techo $0.00.
  definition result.annual_maximum_approved_by_general_meeting equals $0.00
  definition result.directors_remuneration equals []
  assertion result.total_annual_remuneration = $0.00
  assertion result.excess_remuneration = $0.00
  assertion result.remuneration_within_approved_maximum = true
```

Un solo administrador que devenga exactamente `$0.00` (art. 217.2.a: una asignación fija nula): misma
frontera, pero con la lista de un solo elemento.

```catala
#[test]
declaration scope Test_W4LSC05_Art217_3_Asignacion_Fija_Cero:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_W4LSC05_Art217_3_Asignacion_Fija_Cero:
  # Art. 217.2.a) y 217.3: una asignación fija de $0.00 no excede un techo de $0.00.
  definition result.annual_maximum_approved_by_general_meeting equals $0.00
  definition result.directors_remuneration equals [Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.FixedAllowance -- amount: $0.00 }]
  assertion result.total_annual_remuneration = $0.00
  assertion result.excess_remuneration = $0.00
  assertion result.remuneration_within_approved_maximum = true
```

Un céntimo de retribución con techo `$0.00` es el punto `$0 + 0.01` del umbral: exceso `$0.01` y
techo incumplido.

```catala
#[test]
declaration scope Test_W4LSC05_Art217_3_Un_Centimo_Con_Techo_Cero:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_W4LSC05_Art217_3_Un_Centimo_Con_Techo_Cero:
  # Art. 217.3: $0.01 devengado con techo $0.00 deja $0.01 de exceso y el techo incumplido.
  definition result.annual_maximum_approved_by_general_meeting equals $0.00
  definition result.directors_remuneration equals [Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.FixedAllowance -- amount: $0.01 }]
  assertion result.total_annual_remuneration = $0.01
  assertion result.excess_remuneration = $0.01
  assertion result.remuneration_within_approved_maximum = false
```

### 3.2 La frontera del techo: `u - 0.01`, `u` y `u + 0.01`

Techo de `$60,000.00` (asignación fija de un administrador y dietas del otro). El total es exactamente
el techo: `30,000.00 + 30,000.00 = 60,000.00`. El exceso es `$0.00` y el techo **se cumple**, porque
«importe máximo» admite el igual.

```catala
#[test]
declaration scope Test_W4LSC05_Art217_3_Total_Igual_Al_Techo:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_W4LSC05_Art217_3_Total_Igual_Al_Techo:
  # Art. 217.3: $30,000.00 de asignación fija más $30,000.00 de dietas es exactamente el techo.
  definition result.annual_maximum_approved_by_general_meeting equals $60,000.00
  definition result.directors_remuneration equals [Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.FixedAllowance -- amount: $30,000.00 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.AttendanceFees -- amount: $30,000.00 }]
  assertion result.total_annual_remuneration = $60,000.00
  assertion result.excess_remuneration = $0.00
  assertion result.remuneration_within_approved_maximum = true
```

Un céntimo más de dietas (`$30,000.01`) lleva el total a `$60,000.01`: exceso `$0.01` y techo
incumplido. Es el punto `u + 0.01` del umbral.

```catala
#[test]
declaration scope Test_W4LSC05_Art217_3_Un_Centimo_Sobre_El_Techo:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_W4LSC05_Art217_3_Un_Centimo_Sobre_El_Techo:
  # Art. 217.3: $60,000.01 devengados exceden el techo de $60,000.00 en $0.01.
  definition result.annual_maximum_approved_by_general_meeting equals $60,000.00
  definition result.directors_remuneration equals [Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.FixedAllowance -- amount: $30,000.00 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.AttendanceFees -- amount: $30,000.01 }]
  assertion result.total_annual_remuneration = $60,000.01
  assertion result.excess_remuneration = $0.01
  assertion result.remuneration_within_approved_maximum = false
```

Un céntimo menos (`$29,999.99`) da un total de `$59,999.99`: sin exceso, dentro del techo. Es el punto
`u - 0.01`.

```catala
#[test]
declaration scope Test_W4LSC05_Art217_3_Un_Centimo_Bajo_El_Techo:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_W4LSC05_Art217_3_Un_Centimo_Bajo_El_Techo:
  # Art. 217.3: $59,999.99 devengados no exceden el techo de $60,000.00.
  definition result.annual_maximum_approved_by_general_meeting equals $60,000.00
  definition result.directors_remuneration equals [Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.FixedAllowance -- amount: $30,000.00 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.AttendanceFees -- amount: $29,999.99 }]
  assertion result.total_annual_remuneration = $59,999.99
  assertion result.excess_remuneration = $0.00
  assertion result.remuneration_within_approved_maximum = true
```

### 3.3 Los siete conceptos del art. 217.2

Una lista con un importe por cada una de las siete letras del art. 217.2. La suma a mano, céntimo a
céntimo:

```
12,000.00 (a, asignación fija)
+ 2,500.50 (b, dietas de asistencia)      = 14,500.50
+ 8,000.25 (c, participación en beneficios) = 22,500.75
+ 3,000.15 (d, retribución variable)       = 25,500.90
+ 1,200.10 (e, remuneración en acciones)   = 26,701.00
+     0.00 (f, indemnizaciones por cese)   = 26,701.00
+   750.00 (g, sistemas de ahorro)         = 27,451.00
```

Con un techo de `$27,451.00` el total es exactamente el techo: `$0.00` de exceso y techo cumplido.

```catala
#[test]
declaration scope Test_W4LSC05_Art217_2_Siete_Conceptos_En_El_Techo:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_W4LSC05_Art217_2_Siete_Conceptos_En_El_Techo:
  # Art. 217.2 letras a) a g) y 217.3: la lista suma $27,451.00 y el techo es ese mismo importe.
  definition result.annual_maximum_approved_by_general_meeting equals $27,451.00
  definition result.directors_remuneration equals [Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.FixedAllowance -- amount: $12,000.00 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.AttendanceFees -- amount: $2,500.50 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.ProfitParticipation -- amount: $8,000.25 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.VariableRemunerationWithIndicators -- amount: $3,000.15 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.SharesOrShareLinkedRemuneration -- amount: $1,200.10 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.SeveranceIndemnities -- amount: $0.00 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.SavingsOrPensionSchemes -- amount: $750.00 }]
  assertion result.total_annual_remuneration = $27,451.00
  assertion result.excess_remuneration = $0.00
  assertion result.remuneration_within_approved_maximum = true
```

La misma lista con el techo un céntimo por debajo (`$27,450.99`): exceso `$0.01` y techo incumplido
(punto `u + 0.01` del total, que es la frontera del techo).

```catala
#[test]
declaration scope Test_W4LSC05_Art217_2_Siete_Conceptos_Sobre_El_Techo:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_W4LSC05_Art217_2_Siete_Conceptos_Sobre_El_Techo:
  # Art. 217.3: la misma lista de $27,451.00 excede en $0.01 un techo de $27,450.99.
  definition result.annual_maximum_approved_by_general_meeting equals $27,450.99
  definition result.directors_remuneration equals [Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.FixedAllowance -- amount: $12,000.00 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.AttendanceFees -- amount: $2,500.50 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.ProfitParticipation -- amount: $8,000.25 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.VariableRemunerationWithIndicators -- amount: $3,000.15 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.SharesOrShareLinkedRemuneration -- amount: $1,200.10 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.SeveranceIndemnities -- amount: $0.00 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.SavingsOrPensionSchemes -- amount: $750.00 }]
  assertion result.total_annual_remuneration = $27,451.00
  assertion result.excess_remuneration = $0.01
  assertion result.remuneration_within_approved_maximum = false
```

Y con el techo un céntimo por encima (`$27,451.01`): sin exceso y techo cumplido (punto `u - 0.01`).

```catala
#[test]
declaration scope Test_W4LSC05_Art217_2_Siete_Conceptos_Bajo_El_Techo:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_W4LSC05_Art217_2_Siete_Conceptos_Bajo_El_Techo:
  # Art. 217.3: la misma lista de $27,451.00 cabe en un techo de $27,451.01.
  definition result.annual_maximum_approved_by_general_meeting equals $27,451.01
  definition result.directors_remuneration equals [Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.FixedAllowance -- amount: $12,000.00 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.AttendanceFees -- amount: $2,500.50 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.ProfitParticipation -- amount: $8,000.25 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.VariableRemunerationWithIndicators -- amount: $3,000.15 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.SharesOrShareLinkedRemuneration -- amount: $1,200.10 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.SeveranceIndemnities -- amount: $0.00 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.SavingsOrPensionSchemes -- amount: $750.00 }]
  assertion result.total_annual_remuneration = $27,451.00
  assertion result.excess_remuneration = $0.00
  assertion result.remuneration_within_approved_maximum = true
```

### 3.4 Sumandos negativos: el signo se conserva, el exceso se acota

Una indemnización por cese negativa (`-$1,200.00`, por ejemplo la devolución de un pago indebido de un
ejercicio anterior) resta de la asignación fija: `5,000.00 - 1,200.00 = 3,800.00`. El total conserva
el signo de sus sumandos (ADR 023 §2) y el techo de `$3,800.00` se cumple exactamente.

```catala
#[test]
declaration scope Test_W4LSC05_Art217_3_Sumando_Negativo_En_El_Techo:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_W4LSC05_Art217_3_Sumando_Negativo_En_El_Techo:
  # Art. 217.2.f) y 217.3: $5,000.00 menos una indemnización de -$1,200.00 dan un total de $3,800.00.
  definition result.annual_maximum_approved_by_general_meeting equals $3,800.00
  definition result.directors_remuneration equals [Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.FixedAllowance -- amount: $5,000.00 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.SeveranceIndemnities -- amount: -$1,200.00 }]
  assertion result.total_annual_remuneration = $3,800.00
  assertion result.excess_remuneration = $0.00
  assertion result.remuneration_within_approved_maximum = true
```

El mismo total contra un techo de `$3,799.99`: exceso de `$0.01` y techo incumplido.

```catala
#[test]
declaration scope Test_W4LSC05_Art217_3_Sumando_Negativo_Sobre_El_Techo:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_W4LSC05_Art217_3_Sumando_Negativo_Sobre_El_Techo:
  # Art. 217.3: el total de $3,800.00 excede en $0.01 el techo de $3,799.99.
  definition result.annual_maximum_approved_by_general_meeting equals $3,799.99
  definition result.directors_remuneration equals [Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.FixedAllowance -- amount: $5,000.00 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.SeveranceIndemnities -- amount: -$1,200.00 }]
  assertion result.total_annual_remuneration = $3,800.00
  assertion result.excess_remuneration = $0.01
  assertion result.remuneration_within_approved_maximum = false
```

Un total negativo de `-$500.00` contra un techo de `$0.00`: el total conserva su signo —es una suma,
no una cuota—, el exceso se acota en `$0.00` porque es una resta acotada (ADR 003 §4.1) y el techo se
cumple, porque no hay nada que exceda.

```catala
#[test]
declaration scope Test_W4LSC05_Art217_3_Total_Negativo_Con_Techo_Cero:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_W4LSC05_Art217_3_Total_Negativo_Con_Techo_Cero:
  # Art. 217.3 con ADR 003 §4.1: total de -$500.00, exceso acotado en $0.00 y techo cumplido.
  definition result.annual_maximum_approved_by_general_meeting equals $0.00
  definition result.directors_remuneration equals [Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.FixedAllowance -- amount: -$500.00 }]
  assertion result.total_annual_remuneration = -$500.00
  assertion result.excess_remuneration = $0.00
  assertion result.remuneration_within_approved_maximum = true
```

### 3.5 Varios administradores y céntimos

Cinco administradores que agotan exactamente un techo de `$100,000.00`:
`25,000.00 + 25,000.00 + 20,000.00 + 15,000.00 + 15,000.00 = 100,000.00`.

```catala
#[test]
declaration scope Test_W4LSC05_Art217_3_Cinco_Administradores_En_El_Techo:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_W4LSC05_Art217_3_Cinco_Administradores_En_El_Techo:
  # Art. 217.3: cinco administradores que suman exactamente $100,000.00 con ese techo.
  definition result.annual_maximum_approved_by_general_meeting equals $100,000.00
  definition result.directors_remuneration equals [Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.FixedAllowance -- amount: $25,000.00 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.FixedAllowance -- amount: $25,000.00 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.VariableRemunerationWithIndicators -- amount: $20,000.00 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.ProfitParticipation -- amount: $15,000.00 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.SavingsOrPensionSchemes -- amount: $15,000.00 }]
  assertion result.total_annual_remuneration = $100,000.00
  assertion result.excess_remuneration = $0.00
  assertion result.remuneration_within_approved_maximum = true
```

El sexto administrador con `$5,000.00` de retribución variable lleva el total a `$105,000.00`: exceso
de `$5,000.00` sobre el mismo techo y techo incumplido.

```catala
#[test]
declaration scope Test_W4LSC05_Art217_3_Seis_Administradores_Sobre_El_Techo:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_W4LSC05_Art217_3_Seis_Administradores_Sobre_El_Techo:
  # Art. 217.3: $105,000.00 devengados exceden en $5,000.00 el techo de $100,000.00.
  definition result.annual_maximum_approved_by_general_meeting equals $100,000.00
  definition result.directors_remuneration equals [Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.FixedAllowance -- amount: $25,000.00 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.FixedAllowance -- amount: $25,000.00 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.VariableRemunerationWithIndicators -- amount: $20,000.00 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.ProfitParticipation -- amount: $15,000.00 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.SavingsOrPensionSchemes -- amount: $15,000.00 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.VariableRemunerationWithIndicators -- amount: $5,000.00 }]
  assertion result.total_annual_remuneration = $105,000.00
  assertion result.excess_remuneration = $5,000.00
  assertion result.remuneration_within_approved_maximum = false
```

Dos importes con céntimos, que es donde una suma en `money` podría redondear si el módulo convirtiera
antes de sumar: `12,345.67 + 9,876.54 = 22,222.21`. Contra un techo de `$20,000.00` el exceso es
`22,222.21 - 20,000.00 = 2,222.21`.

```catala
#[test]
declaration scope Test_W4LSC05_Art217_3_Suma_Con_Centimos:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_W4LSC05_Art217_3_Suma_Con_Centimos:
  # Art. 217.3: $12,345.67 + $9,876.54 = $22,222.21, exceso de $2,222.21 sobre $20,000.00.
  definition result.annual_maximum_approved_by_general_meeting equals $20,000.00
  definition result.directors_remuneration equals [Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.FixedAllowance -- amount: $12,345.67 }; Lsc_director_remuneration.LscDirectorRemunerationItem { -- concept: Lsc_director_remuneration.LscDirectorRemunerationConcept.ProfitParticipation -- amount: $9,876.54 }]
  assertion result.total_annual_remuneration = $22,222.21
  assertion result.excess_remuneration = $2,222.21
  assertion result.remuneration_within_approved_maximum = false
```

## 4. Art. 249.3 y 249.4: el contrato del consejero con funciones ejecutivas

### 4.1 Contrato aprobado, conforme con la política y sin conceptos no previstos

El caso base: contrato aprobado por el consejo (art. 249.3), conforme con la política de retribuciones
(art. 249.4, párrafo último), sin conceptos no previstos y `$120,000.00` devengados que el contrato
prevé por el mismo importe. Todo es percibible y nada es no contractual.

```catala
#[test]
declaration scope Test_W4LSC05_Art249_4_Contrato_Que_Cubre_Lo_Devengado:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_W4LSC05_Art249_4_Contrato_Que_Cubre_Lo_Devengado:
  # Art. 249.3 y 249.4: contrato aprobado y cuantía devengada igual a la prevista en él.
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $120,000.00
  definition result.amount_provided_in_contract equals $120,000.00
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $120,000.00
  assertion result.non_contractual_remuneration = Present content $0.00
```

El contrato detalla `$150,000.00` y lo devengado es `$120,000.00`: solo se percibe lo devengado, así que
el importe percibible baja a `$120,000.00` y no hay retribución no contractual. El art. 249.4 prohíbe
percibir lo no previsto, no obliga a pagar lo previsto y no devengado.

```catala
#[test]
declaration scope Test_W4LSC05_Art249_4_Contrato_Con_Cuantia_Superior:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_W4LSC05_Art249_4_Contrato_Con_Cuantia_Superior:
  # Art. 249.4: previsto $150,000.00 y devengado $120,000.00; lo percibible es lo devengado.
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $120,000.00
  definition result.amount_provided_in_contract equals $150,000.00
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $120,000.00
  assertion result.non_contractual_remuneration = Present content $0.00
```

Al revés: lo devengado es `$120,000.00` y el contrato solo detalla `$100,000.00`. Los `$20,000.00` que
el contrato no prevé no son percibibles (art. 249.4) y son retribución no contractual.

```catala
#[test]
declaration scope Test_W4LSC05_Art249_4_Contrato_Con_Cuantia_Inferior:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_W4LSC05_Art249_4_Contrato_Con_Cuantia_Inferior:
  # Art. 249.4: devengado $120,000.00 y previsto $100,000.00; $20,000.00 no son percibibles.
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $120,000.00
  definition result.amount_provided_in_contract equals $100,000.00
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $100,000.00
  assertion result.non_contractual_remuneration = Present content $20,000.00
```

La frontera del céntimo en la resta: previsto `$99,999.99`, devengado `$120,000.00`, y el importe no
contractual es `120,000.00 - 99,999.99 = 20,000.01`.

```catala
#[test]
declaration scope Test_W4LSC05_Art249_4_Cuantia_Prevista_Un_Centimo_Menos:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_W4LSC05_Art249_4_Cuantia_Prevista_Un_Centimo_Menos:
  # Art. 249.4: $120,000.00 menos $99,999.99 dejan $20,000.01 no contractuales.
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $120,000.00
  definition result.amount_provided_in_contract equals $99,999.99
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $99,999.99
  assertion result.non_contractual_remuneration = Present content $20,000.01
```

### 4.2 El umbral `$0` en la cuantía prevista por el contrato

Un contrato aprobado y con todos los conceptos previstos pero que no detalla cuantía alguna
(`$0.00`): nada es percibible y los `$120,000.00` devengados son retribución no contractual. Es el
punto `$0.00` del umbral en la entrada de importe del art. 249.4.

```catala
#[test]
declaration scope Test_W4LSC05_Art249_4_Cuantia_Prevista_Cero:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_W4LSC05_Art249_4_Cuantia_Prevista_Cero:
  # Art. 249.4: sin cuantía prevista en el contrato, los $120,000.00 devengados no son percibibles.
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $120,000.00
  definition result.amount_provided_in_contract equals $0.00
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $0.00
  assertion result.non_contractual_remuneration = Present content $120,000.00
```

Sin devengo y sin cuantía prevista: `$0.00` percibible y `$0.00` no contractual. Es el caso nulo del
umbral.

```catala
#[test]
declaration scope Test_W4LSC05_Art249_4_Sin_Devengo_Ni_Cuantia:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_W4LSC05_Art249_4_Sin_Devengo_Ni_Cuantia:
  # Art. 249.4: contrato aprobado sin cuantía y sin devengo; los dos importes son $0.00.
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $0.00
  definition result.amount_provided_in_contract equals $0.00
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $0.00
  assertion result.non_contractual_remuneration = Present content $0.00
```

Un céntimo devengado que el contrato no prevé (previsto `$0.00`) es el punto `$0 + 0.01` del umbral:
no es percibible y engrosa la retribución no contractual en `$0.01`.

```catala
#[test]
declaration scope Test_W4LSC05_Art249_4_Un_Centimo_Devengado_Sin_Prevision:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_W4LSC05_Art249_4_Un_Centimo_Devengado_Sin_Prevision:
  # Art. 249.4: $0.01 devengado y no previsto no es percibible; es retribución no contractual.
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $0.01
  definition result.amount_provided_in_contract equals $0.00
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $0.00
  assertion result.non_contractual_remuneration = Present content $0.01
```

El mismo céntimo, pero previsto en el contrato: es percibible y no hay retribución no contractual.

```catala
#[test]
declaration scope Test_W4LSC05_Art249_4_Un_Centimo_Devengado_Y_Previsto:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_W4LSC05_Art249_4_Un_Centimo_Devengado_Y_Previsto:
  # Art. 249.4: $0.01 devengado y previsto en el contrato es percibible en su totalidad.
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $0.01
  definition result.amount_provided_in_contract equals $0.01
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $0.01
  assertion result.non_contractual_remuneration = Present content $0.00
```

### 4.3 El concepto no previsto (art. 249.4, «cantidades o conceptos»)

El llamador declara un importe devengado por conceptos que el contrato no prevé. El párrafo primero
del apartado 4 prohíbe percibir retribución por funciones ejecutivas «cuyas **cantidades o
conceptos** no estén previstos en ese contrato»: la prohibición alcanza a la parte no prevista, no a
todo el devengado. Con `$120,000.00` devengados, `$20,000.00` de ellos por conceptos no previstos y
`$100,000.00` de cuantía contractual, lo percibible es
`Money.min of ($120,000.00 − $20,000.00, $100,000.00) = $100,000.00` y los `$20,000.00` restantes son
retribución no contractual. Los dos importes suman el devengado (ADR 030 §5.2 y ADR 045 §2).

```catala
#[test]
declaration scope Test_W4LSC05_Art249_4_Concepto_No_Previsto:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_W4LSC05_Art249_4_Concepto_No_Previsto:
  # Art. 249.4: devengado $120,000.00, de ellos $20,000.00 por un concepto no previsto, y $100,000.00
  # de cuantía contractual; se percibe lo previsto: min($100,000.00, $100,000.00) = $100,000.00.
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $120,000.00
  definition result.amount_provided_in_contract equals $100,000.00
  definition result.unforeseeable_concepts_remuneration equals $20,000.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $100,000.00
  assertion result.non_contractual_remuneration = Present content $20,000.00
```

El mismo concepto ausente con lo devengado **dentro** de la cuantía prevista: `$100,000.00`
devengados y `$120,000.00` previstos en el contrato. Lo percibible es todo lo devengado
—`Money.min of ($100,000.00, $120,000.00) = $100,000.00`— y no hay importe no contractual, porque
nada de lo devengado queda fuera de la previsión. El concepto ausente no recorta lo que el contrato
cubre (ADR 030 §5.2).

```catala
#[test]
declaration scope Test_W4LSC05_Art249_4_Concepto_No_Previsto_Devengo_Dentro_De_La_Cuantia:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_W4LSC05_Art249_4_Concepto_No_Previsto_Devengo_Dentro_De_La_Cuantia:
  # Art. 249.4 con ADR 045 §2: $120,000.00 devengados, $120,000.00 de cuantía contractual y
  # $20,000.00 por un concepto no previsto. La cuantía global cubre lo devengado, pero el concepto no
  # previsto no se percibe: min($120,000.00 − $20,000.00, $120,000.00) = $100,000.00.
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $120,000.00
  definition result.amount_provided_in_contract equals $120,000.00
  definition result.unforeseeable_concepts_remuneration equals $20,000.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $100,000.00
  assertion result.non_contractual_remuneration = Present content $20,000.00
```

### 4.4 El contrato no conforme con la política de retribuciones (art. 249.4, párrafo último)

«El contrato deberá ser conforme con la política de retribuciones aprobada, en su caso, por la junta
general» (`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:2623`). El párrafo es imperativo y se refiere a
«ese contrato», el mismo al que el párrafo anterior anuda la percepción: si el llamador acredita que
el contrato no es conforme con la política, la retribución ejecutiva no queda amparada y lo percibible
es `$0.00`, con todo lo devengado no contractual (ADR 045 §3). La conformidad la acredita el llamador:
el módulo no lee la política ni la compara con el contrato.

```catala
#[test]
declaration scope Test_W4LSC05_Art249_4_Contrato_No_Conforme_Con_La_Politica:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_W4LSC05_Art249_4_Contrato_No_Conforme_Con_La_Politica:
  # Art. 249.4, párrafo último: contrato aprobado por el consejo y con la cuantía detallada, pero no
  # conforme con la política de retribuciones; nada de lo devengado es percibible.
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals false
  definition result.executive_functions_remuneration equals $90,000.00
  definition result.amount_provided_in_contract equals $90,000.00
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $0.00
  assertion result.non_contractual_remuneration = Present content $90,000.00
```

### 4.5 Sin contrato aprobado por el consejo (art. 249.3)

El art. 249.3 exige la aprobación previa del consejo «para su validez». Sin ella el contrato no vale y
nada de lo devengado por funciones ejecutivas es percibible, aunque la cuantía esté detallada y no
haya conceptos no previstos.

```catala
#[test]
declaration scope Test_W4LSC05_Art249_3_Contrato_Sin_Aprobar:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_W4LSC05_Art249_3_Contrato_Sin_Aprobar:
  # Art. 249.3: sin aprobación previa del consejo el contrato no vale; nada es percibible.
  definition result.contract_approved_by_the_board equals false
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $120,000.00
  definition result.amount_provided_in_contract equals $120,000.00
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $0.00
  assertion result.non_contractual_remuneration = Present content $120,000.00
```

El mismo defecto sin devengo: los dos importes son `$0.00`, que es el suelo del umbral en la rama del
art. 249.3.

```catala
#[test]
declaration scope Test_W4LSC05_Art249_3_Sin_Aprobar_Y_Sin_Devengo:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_W4LSC05_Art249_3_Sin_Aprobar_Y_Sin_Devengo:
  # Art. 249.3 sin devengo: contrato no aprobado y ningún importe devengado; todo $0.00.
  definition result.contract_approved_by_the_board equals false
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $0.00
  definition result.amount_provided_in_contract equals $0.00
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $0.00
  assertion result.non_contractual_remuneration = Present content $0.00
```

### 4.6 Retribución devengada negativa

Un devengo negativo de `-$2,000.00` (la reversión de una retribución ejecutiva devengada de más) con
`$0.00` de cuantía prevista no es una retribución: es un dato fuera de dominio del llamador. El
reparto se publica como `InputOutOfDomain` y las dos cuantías quedan `Absent`, sin acotar el devengo
en `$0.00` ni publicar un par que sume lo devengado sobre un importe que no existe (ADR 049).

```catala
#[test]
declaration scope Test_W4LSC05_Art249_4_Devengo_Negativo:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_W4LSC05_Art249_4_Devengo_Negativo:
  # Art. 249.4 con ADR 049: devengo de -$2,000.00 y previsto $0.00. Un devengo negativo es un dato
  # fuera de dominio del llamador: el estado es `InputOutOfDomain` y las dos salidas quedan
  # `Absent`, sin sustituirlas por $0.00 ni publicar el signo.
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals -$2,000.00
  definition result.amount_provided_in_contract equals $0.00
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = InputOutOfDomain
  assertion result.payable_executive_remuneration = Absent
  assertion result.non_contractual_remuneration = Absent
```

## 5. Fronteras y clases de entrada cubiertas

| Umbral o clase | Escenario(s) | Valor probado |
| :--- | :--- | :--- |
| `$0` en `$0.00` | `Art217_3_Lista_Vacia_Con_Techo_Cero`, `Art217_3_Asignacion_Fija_Cero`, `Art217_3_Total_Negativo_Con_Techo_Cero`, `Art249_4_Cuantia_Prevista_Cero`, `Art249_4_Sin_Devengo_Ni_Cuantia`, `Art249_3_Sin_Aprobar_Y_Sin_Devengo` | techo `$0.00` y cuantía prevista `$0.00` |
| `$0` en `$0.01` | `Art217_3_Un_Centimo_Con_Techo_Cero`, `Art249_4_Un_Centimo_Devengado_Sin_Prevision`, `Art249_4_Un_Centimo_Devengado_Y_Previsto` | exceso `$0.01` y no contractual `$0.01` |
| `negative_money` | `Art217_3_Sumando_Negativo_En_El_Techo`, `Art217_3_Sumando_Negativo_Sobre_El_Techo`, `Art217_3_Total_Negativo_Con_Techo_Cero`, `Art249_4_Devengo_Negativo` | `-$1,200.00`, `-$500.00`, `-$2,000.00` literales; el devengo negativo del art. 249.4 queda `Absent` |
| `empty_and_singleton_list` | `Art217_3_Lista_Vacia_Con_Techo_Cero` (lista vacía) y `Art217_3_Asignacion_Fija_Cero` (un solo administrador) | `[]` y una lista de un elemento |
| Frontera del techo `u`, `u - 0.01`, `u + 0.01` | `Art217_3_Total_Igual_Al_Techo`, `Art217_3_Un_Centimo_Sobre_El_Techo`, `Art217_3_Un_Centimo_Bajo_El_Techo` | `$60,000.00`, `$60,000.01`, `$59,999.99` |
| Frontera de la cuantía prevista | `Art249_4_Contrato_Con_Cuantia_Inferior`, `Art249_4_Cuantia_Prevista_Un_Centimo_Menos`, `Art249_4_Un_Centimo_Devengado_Y_Previsto` | `$99,999.99`, `$0.01` |
| Concepto no previsto (art. 249.4) | `Art249_4_Concepto_No_Previsto`, `Art249_4_Concepto_No_Previsto_Devengo_Dentro_De_La_Cuantia` | `$120,000.00`/`$100,000.00` → `$100,000.00` + `$20,000.00`; `$100,000.00`/`$120,000.00` → `$100,000.00` + `$0.00` |

No hay `boundary_dates` ni `zero_divisor` en este ticket: el backlog no los declara y estos artículos
no tienen fechas ni divisores.

## 6. Resumen de lo deducido

| Salida | Fórmula deducida del BOE | Respaldo |
| :--- | :--- | :--- |
| `office_is_gratuitous` | `not (remuneration_system_set_in_bylaws)` | art. 217.1 |
| `total_annual_remuneration` | suma de `amount` de la lista (sin redondeo) | art. 217.2 y 217.3 |
| `excess_remuneration` | `Money.max of $0, (total - techo)` | art. 217.3 y ADR 003 §4.1 |
| `remuneration_within_approved_maximum` | `total <= techo` | art. 217.3 |
| `remuneration_status` | `InputOutOfDomain` si alguna magnitud está fuera de dominio; si no, `RemunerationDetermined` | art. 249.3 y 249.4; ADR 049 |
| `non_contractual_remuneration` | `devengado − payable`, exacta; `Absent` con `InputOutOfDomain` | art. 249.4; ADR 045 §1 |
| `payable_executive_remuneration` | `$0.00` sin contrato aprobado o no conforme con la política; si no, `Money.min of (devengado − importe no previsto, previsto)`; `Absent` con `InputOutOfDomain` | art. 249.3, 249.4 y 249.4 párrafo último; ADR 045 §2 y §3 |

Las dos salidas suman siempre el devengado, y el importe de los conceptos no previstos se detrae de lo
percibible sin anular la parte que el contrato sí prevé (ADR 030 §5.2 y ADR 045 §2). Las dudas de
lectura que este fichero deja abiertas (la salvedad del art. 217.2.f), la proporción razonable del
art. 217.4 y la falta de hecho de aprobación del techo) van al informe de cierre
`docs/ticket_reports/W4-LSC-05__oracle.json`.
