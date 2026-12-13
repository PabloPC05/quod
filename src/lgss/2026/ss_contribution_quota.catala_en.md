> Module Ss_contribution_quota

# W4-SS-02 — Tipos de cotización y cuota del Régimen General: aportación empresarial y obrera por contingencia

Tipos de cotización del Régimen General (art. 145) y cotización por accidentes de trabajo y
enfermedades profesionales (art. 146): la cuota que resulta de aplicar a la base de cotización los
tipos de la Ley de Presupuestos Generales del Estado, separando la aportación empresarial de la del
trabajador, y el ajuste de la tarifa de primas por medios eficaces de prevención o por
incumplimiento de las obligaciones de seguridad y salud en el trabajo.

Texto literal copiado sin modificar de `sources/lgss_8_2015/2026/BOE-A-2015-11724.md`
(BOE-A-2015-11724, commit `0ad8e3af910bb20bcf78c74380661288b1ebd12b`) [LGSS_8_2015]. Del art. 147 y
del art. 19 se transcriben solo los párrafos que este módulo necesita para cerrar el contrato con
`W4-SS-01` y con el llamador; el resto de esos preceptos es de otros tickets. Las notas de
consolidación del BOE (`<small>`) se transcriben sin el `>` inicial, que en Catala es una directiva
de módulo.

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Ningún tipo de cotización es una cifra del módulo (art. 145.1).** El tipo «tendrá carácter
   único» y su establecimiento y su distribución entre empresario y trabajador «se efectuarán en la
   correspondiente Ley de Presupuestos Generales del Estado»; la tarifa de primas del art. 146.1 la
   fija la norma reglamentaria. Ni la Ley de Presupuestos de 2026 ni la tarifa de primas están en
   `sources/`, así que los tipos entran como la lista `contingency_rates` del llamador y el módulo
   no contiene ninguna cifra de tipo (ADR 003 §4.2). Por eso el modelo vale para cualquier
   ejercicio y lo que caduca es el llamador, no el módulo.
2. **Dos bases legales, no una con una excepción (ADR 016 §5).** El art. 147.2.e) excluye las horas
   extraordinarias de la base de cotización «salvo para la cotización por accidentes de trabajo y
   enfermedades profesionales», y el art. 19.4 extiende la base de esas contingencias a la de las
   demás que se recaudan con las cuotas de la Seguridad Social: a la de desempleo por el párrafo
   segundo, y a las aportaciones al Fondo de Garantía Salarial y para formación profesional por el
   párrafo tercero (ADR 028 §1.1). En vez de restar las horas extraordinarias del total con una
   condición negativa —el atajo que `AGENTS.md` §1.2 prohíbe—, cada tipo declara en
   `applies_to_overtime_remuneration` si su base las incluye, y el módulo compone la base por
   contingencia a partir de las dos magnitudes separadas que publica `W4-SS-01`.
3. **La base de los tipos que incluyen las horas extraordinarias es la suma de las dos entradas
   (art. 147.2.e) y art. 19.4, párrafos segundo y tercero).** El interno `rate_base` es esa suma; los
   tipos que no las incluyen se aplican sobre `contribution_base`. El llamador no aporta una tercera
   base ni tiene que decidir importes: solo marca el hecho.
4. **Un solo redondeo por cuota y por contingencia (ADR 003 §3.c.2 y §3.e.2).** La cuota de cada
   contingencia es un importe legal y un producto único `money * decimal`: el tipo nunca se
   convierte a `money` ni se encadena con otro producto. La aportación empresarial y la obrera son
   la suma de céntimos exactos de esos productos (`Money.sum`, sin redondeo) y la cuota total es su
   suma, de modo que ninguna magnitud se redondea dos veces (ADR 003 §3.c.1).
5. **La cuota conserva su signo: no hay suelo `$0` (ADR 028 §0 y §1.2).** Ni el art. 145.1 ni el
   art. 146.3 contienen cláusula de no negatividad —a diferencia del art. 85.1 RIRPF, que la escribe
   y por eso el módulo de retenciones sí acota—, y una cotización no es una deducción en cuota sino
   la deuda contraria: el tipo se aplica **sobre** la base y la cuota es el producto. La aportación
   empresarial y la obrera son por tanto la suma exacta de los productos, con el signo que resulte,
   y `total_contribution` su suma. Una base o una remuneración por horas extraordinarias negativa es
   un dato fuera de dominio del llamador, que responde de él (ADR 003 §4.4), y ahora recibe el mismo
   trato que la hora extraordinaria negativa que resta de la base de accidentes de trabajo y
   enfermedades profesionales: el `scope` no lo corrige ni inventa un resultado.
6. **Art. 146.3: reducción y aumento son alternativos, y se encadenan con `label` y `exception`.**
   La ley no prevé que concurran la distinción por medios eficaces de prevención y el
   incumplimiento, así que la concurrencia es un dato fuera de contrato del llamador. Cuando llega,
   prevalece el aumento, porque el incumplimiento excluye el hecho que sostiene la reducción: no
   puede distinguirse por el empleo de medios eficaces de prevención quien incumple sus obligaciones
   de seguridad y salud. La cadena de excepciones lo resuelve en el orden del precepto y sin ninguna
   condición negativa (`AGENTS.md` §1.2; ADR 003 §4.3). El aumento del 20 por ciento exige
   reiteración, que presupone incumplimiento: `repeated_breach` sin
   `breaches_occupational_safety_obligations` no ajusta nada.
7. **El ajuste del art. 146.3 se mide como fracción del tipo y se compone en `decimal`.** «No podrán
   exceder del 10 por ciento de los tipos de cotización, si bien el aumento podrá llegar hasta un 20
   por ciento» acota un tipo, no un importe: el interno `adjustment_rate` es la fracción con su signo
   (0, −0,10, +0,10 o +0,20) y el tipo ajustado es `tariff_rate + tariff_rate * adjustment_rate`,
   que no redondea porque es `decimal` (ADR 003 §3.a y §3.e.2). Los dos hechos del llamador son
   binarios, así que ninguna otra cuantía puede rebasar los dos topes: las constantes 0,10 y 0,20
   son los topes legales y no hace falta acotar nada más.
8. **`adjusted_rate` publica el máximo que el apartado permite, no el tipo que la empresa aplicará
   (ADR 028 §1.3).** El texto dice «**podrá** reducirse» y «**podrá** aumentarse»: acota un máximo,
   no ordena aplicarlo, y el ajuste efectivamente concedido —si se concede— lo fija el desarrollo
   reglamentario, que no está en `sources/`. Un llamador que lo conozca entrega el tipo ya ajustado
   en `tariff_rate` y deja los tres booleanos en `false`, con lo que `adjusted_rate` devuelve
   exactamente `tariff_rate`. No se añade una entrada con el ajuste concedido: dejaría los tres
   booleanos inertes y convertiría el `scope` en una multiplicación.
9. **Fuera de alcance, con motivo.** El apartado 4 del art. 146 (tipo más alto de la tarifa para los
   coeficientes reductores de la edad de jubilación, con sus dos excepciones) se resuelve en el
   llamador, que entrega el tipo ya elegido en `contingency_rates`: ni el Real Decreto 1539/2003 ni
   la lista de coeficientes están en `sources/`. El apartado 2 del art. 145 (reducción del tipo para
   los asimilados a trabajadores por cuenta ajena) lo aplica el llamador al construir los tipos, y el
   art. 155.2 al que remite pertenece a la acción protectora. Los tipos adicionales del art. 146.2 se
   determinan reglamentariamente y entran agregados en el tipo de AT y EP. La cotización adicional
   por horas extraordinarias (art. 149) y la de los contratos de duración determinada (art. 151) son
   de otros tickets.

```catala-metadata
declaration enumeration SsSocialSecurityContingency:
  # Art. 145.1 y 308.1.b): contingencias y conceptos cuya cotización financia el sistema.
  -- CommonContingencies
  -- ProfessionalContingencies
  -- Unemployment
  -- WageGuaranteeFund
  -- VocationalTraining
  -- CessationOfActivity

declaration structure SsContingencyRate:
  # Art. 145.1 y 146: tipo de cotización único por contingencia, con la distribución entre la
  # aportación empresarial y la del trabajador que fija la Ley de Presupuestos Generales del
  # Estado; `applies_to_overtime_remuneration` recoge la salvedad del art. 147.2.e) in fine y
  # la extensión del párrafo tercero del art. 19.4 a las aportaciones al Fondo de Garantía
  # Salarial y a formación profesional (ADR 028 §1.1).
  data contingency content SsSocialSecurityContingency
  data employer_rate content decimal
  data employee_rate content decimal
  data applies_to_overtime_remuneration content boolean

declaration scope SsGeneralRegimeContributionQuota:
  # Art. 145.1: cuota resultante de aplicar a la base de cotización los tipos de la Ley de
  # Presupuestos Generales del Estado, separando la aportación empresarial de la del trabajador.
  # Una cotización no es una deducción en cuota: ni el art. 145 ni el art. 146 acotan la cuota
  # en `$0`, así que ningún sumando de las dos aportaciones se acota y el signo se conserva
  # (ADR 003 §4.1 y ADR 023 §2; ADR 028 §0).
  input contribution_base content money
  input overtime_remuneration content money
  input contingency_rates content list of SsContingencyRate
  internal rate_base content money
  output employer_contribution content money
  output employee_contribution content money
  output total_contribution content money

declaration scope SsProfessionalContingenciesRateAdjustment:
  # Art. 146.3: la cuantía de los tipos de accidentes de trabajo y enfermedades profesionales puede
  # reducirse en las empresas que se distingan por el empleo de medios eficaces de prevención y
  # aumentarse en las que incumplan sus obligaciones, sin exceder del 10 por ciento, salvo el
  # reiterado incumplimiento, que puede llegar hasta el 20 por ciento. `adjusted_rate` publica
  # el tipo máximo que el apartado permite: la reducción o el aumento efectivamente concedidos
  # los fija el desarrollo reglamentario y llegan al módulo en `tariff_rate` (ADR 028 §1.3).
  input tariff_rate content decimal
  input uses_effective_prevention_means content boolean
  input breaches_occupational_safety_obligations content boolean
  input repeated_breach content boolean
  internal adjustment_rate content decimal
  output adjusted_rate content decimal
```

## Artículo 145. Tipo de cotización.

1\. El tipo de cotización tendrá carácter único para todo el ámbito de protección de este Régimen General. Su establecimiento y su distribución, para determinar las aportaciones respectivas del empresario y trabajador obligados a cotizar, se efectuarán en la correspondiente Ley de Presupuestos Generales del Estado.

2\. El tipo de cotización se reducirá en el porcentaje o porcentajes correspondientes a aquellas situaciones y contingencias que no queden comprendidas en la acción protectora que se determine de acuerdo con lo previsto en el artículo 155.2, para quienes sean asimilados a trabajadores por cuenta ajena, así como para otros supuestos establecidos legal o reglamentariamente.

El tipo es único para todo el ámbito de protección, pero su distribución entre empresario y
trabajador es por contingencia y la fija la Ley de Presupuestos Generales del Estado: por eso la
entrada es una lista de `SsContingencyRate` con las dos aportaciones de cada contingencia, y la
cuota se publica separada en la parte del empresario y la del trabajador (nota 1).

De la base de cada contingencia se ocupa el art. 147.2.e), que este módulo transcribe porque marca
la única diferencia de base entre contingencias:

e) Las horas extraordinarias, salvo para la cotización por accidentes de trabajo y enfermedades profesionales de la Seguridad Social.

Y el art. 19.4, párrafos primero a tercero, que extiende esa misma base a las demás contingencias
que se recaudan con las cuotas de la Seguridad Social:

4\. Sin perjuicio de lo indicado en el apartado 1, la cotización correspondiente a las contingencias de accidentes de trabajo y enfermedades profesionales se realizará mediante la aplicación de los tipos de cotización establecidos para cada actividad económica, ocupación o situación en la tarifa de primas establecidas legalmente. Las primas correspondientes tendrán a todos los efectos la condición de cuotas de la Seguridad Social.

La base de cotización para la contingencia de desempleo, en todos los regímenes de la Seguridad Social que tengan cubierta la misma, será la correspondiente a las contingencias de accidentes de trabajo y enfermedades profesionales.

De igual modo, la base de cotización para determinar las aportaciones al Fondo de Garantía Salarial y para formación profesional, en todos los regímenes de la Seguridad Social en los que exista la obligación de efectuarlas, será la correspondiente a las contingencias de accidentes de trabajo y enfermedades profesionales.

```catala
scope SsGeneralRegimeContributionQuota:
  # Contrato de entradas (las entrega el llamador):
  # -- contribution_base: base de cotización del art. 148 ya acotada entre sus dos topes, sin las
  #    horas extraordinarias; la publica `W4-SS-01` en
  #    `SsGeneralRegimeContributionBase.contribution_base`. El art. 145.1 no la fija: el tipo se
  #    aplica sobre ella, no sobre la remuneración.
  # -- overtime_remuneration: horas extraordinarias del mes que el art. 147.2.e) excluye de la base
  #    general; las publica `W4-SS-01` en
  #    `SsGeneralRegimeComputableRemuneration.overtime_remuneration`. Solo entran en la base de las
  #    contingencias cuyo tipo las declara incluidas (ADR 016 §5).
  # -- contingency_rates: los tipos de cotización de 2026 y su distribución entre empresario y
  #    trabajador (art. 145.1), con el tipo de la tarifa de primas de la actividad, ocupación o
  #    situación (art. 146.1 y art. 19.4, párrafo primero). Son una fracción en `[0, 1]` por
  #    contrato (ADR 003 §3.e.2) y no están en `sources/`: los fija la Ley de Presupuestos Generales
  #    del Estado y la tarifa de primas.

  # Art. 147.2.e), y art. 19.4, párrafos segundo y tercero: la base de la cotización por accidentes
  # de trabajo y enfermedades profesionales —y la de desempleo (párrafo segundo), y la de las
  # aportaciones al Fondo de Garantía Salarial y para formación profesional (párrafo tercero), que
  # es la misma— incluye las horas extraordinarias. La base general no.
  definition rate_base equals
    contribution_base + overtime_remuneration

  # Art. 145.1: la aportación del empresario es la suma, por contingencia, de su tipo sobre la base
  # que a esa contingencia corresponde. Es un producto único `money * decimal` por contingencia —un
  # solo redondeo, y la cuota de cada contingencia es un importe legal (ADR 003 §3.c.2)—, y la suma
  # de céntimos exactos no redondea. Ningún sumando se acota en `$0`: los arts. 145 y 146 no
  # contienen cláusula de no negatividad y la cuota conserva el signo del producto (ADR 028 §0.2 y
  # §1.2; ADR 003 §4.1 y ADR 023 §2). Sin tipos, `Money.sum` de una lista vacía es `$0`.
  definition employer_contribution equals
    Money.sum of (map each rate among contingency_rates to
      ((if rate.applies_to_overtime_remuneration then rate_base else contribution_base)
       * rate.employer_rate))

  # Art. 145.1: la aportación del trabajador se obtiene con sus propios tipos, en paralelo a la del
  # empresario y con su propio redondeo; no es el resto de la cuota total (nota 4). Tampoco se acota
  # en `$0`, por la misma razón que la del empresario (ADR 028 §1.2).
  definition employee_contribution equals
    Money.sum of (map each rate among contingency_rates to
      ((if rate.applies_to_overtime_remuneration then rate_base else contribution_base)
       * rate.employee_rate))

  # Art. 145.1: la cuota total es la suma de las dos aportaciones, que ya son importes al céntimo y
  # conservan el signo de cada producto.
  definition total_contribution equals
    employer_contribution + employee_contribution
```

## Artículo 146. Cotización por accidentes de trabajo y enfermedades profesionales.

1\. No obstante lo dispuesto en el artículo anterior, la cotización por las contingencias de accidentes de trabajo y enfermedades profesionales se realizará mediante la aplicación de los tipos de cotización establecidos para cada actividad económica, ocupación, o situación en la tarifa de primas establecida legalmente. Para el cálculo de dichos tipos de cotización se computará el coste de las prestaciones y las exigencias de los servicios preventivos y rehabilitadores.

2\. De igual forma se podrán establecer, para las empresas que ofrezcan riesgos de enfermedades profesionales, tipos adicionales a la cotización de accidentes de trabajo, en relación a la peligrosidad de la industria o clase de trabajo y a la eficacia de los medios de prevención empleados.

3\. La cuantía de los tipos de cotización a que se refieren los apartados anteriores podrá reducirse en el supuesto de empresas que se distingan por el empleo de medios eficaces de prevención. Asimismo, dicha cuantía podrá aumentarse en el caso de empresas que incumplan sus obligaciones en materia de seguridad y salud en el trabajo. La reducción y el aumento previstos en este apartado no podrán exceder del 10 por ciento de los tipos de cotización, si bien el aumento podrá llegar hasta un 20 por ciento en caso de reiterado incumplimiento de las aludidas obligaciones.

4\. Los empresarios que ocupen a trabajadores, a quienes en razón de su actividad les resulte de aplicación un coeficiente reductor de la edad de jubilación, deberán cotizar por el tipo de cotización por accidentes de trabajo y enfermedades profesionales más alto de los establecidos, siempre y cuando el establecimiento de ese coeficiente reductor no lleve aparejada una cotización adicional por tal concepto.

Lo previsto en este apartado no será de aplicación a los empresarios que ocupen a trabajadores incluidos en el ámbito de aplicación del Real Decreto 1539/2003, de 5 de diciembre, por el que se establecen coeficientes reductores de la edad de jubilación a favor de los trabajadores que acreditan un grado importante de discapacidad. Tampoco resultará de aplicación a los trabajadores embarcados en barcos de pesca hasta 10 Toneladas de Registro Bruto incluidos en el Régimen Especial de Trabajadores del Mar.

<!-- nota de consolidación del BOE transcrita sin el `>` inicial, que en Catala es una directiva -->
<small>Se añade el apartado 4 por la disposición final 2.3 del Real Decreto-ley 28/2018, de 28 de diciembre. [Ref. BOE-A-2018-17992#df-2](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-17992)</small>

El apartado 1 es el tipo de la tarifa de primas, que entra en `contingency_rates` como el tipo de la
contingencia de accidentes de trabajo y enfermedades profesionales (nota 1). El apartado 4 queda en
el llamador (nota 9). El apartado 3 es el único que este módulo calcula:

```catala
scope SsProfessionalContingenciesRateAdjustment:
  # Contrato de entradas (las entrega el llamador):
  # -- tariff_rate: tipo de la tarifa de primas de la actividad, ocupación o situación de la
  #    empresa (art. 146.1 y art. 19.4, párrafo primero), como fracción en `[0, 1]`. La tarifa de
  #    primas no está en `sources/`: la fija la norma reglamentaria. Si el llamador conoce el ajuste
  #    concedido, entrega aquí el tipo ya ajustado y deja los tres booleanos en `false` (ADR 028
  #    §1.3).
  # -- uses_effective_prevention_means: la empresa «se distingue por el empleo de medios eficaces de
  #    prevención» (art. 146.3, primer supuesto).
  # -- breaches_occupational_safety_obligations: la empresa «incumple sus obligaciones en materia de
  #    seguridad y salud en el trabajo» (art. 146.3, segundo supuesto).
  # -- repeated_breach: el incumplimiento es reiterado, que es lo que habilita el aumento del 20 por
  #    ciento (art. 146.3 in fine). Presupone el incumplimiento: `true` sin
  #    `breaches_occupational_safety_obligations` es un dato fuera de contrato y no ajusta nada.

  # Art. 146.3: sin reducción ni aumento, el tipo de la tarifa se aplica tal cual.
  label no_adjustment_art_146_3
  definition adjustment_rate equals 0.0

  # Art. 146.3, primer supuesto: «podrá reducirse en el supuesto de empresas que se distingan por el
  # empleo de medios eficaces de prevención», con el tope del 10 por ciento que el mismo apartado
  # fija para la reducción.
  label reduction_for_effective_prevention_art_146_3
  exception no_adjustment_art_146_3
  definition adjustment_rate
  under condition uses_effective_prevention_means
  consequence equals -0.10

  # Art. 146.3, segundo supuesto: «podrá aumentarse en el caso de empresas que incumplan sus
  # obligaciones en materia de seguridad y salud en el trabajo», con el tope del 10 por ciento. Es
  # excepción de la reducción porque el incumplimiento excluye el hecho que la sostiene: si los dos
  # hechos llegan a la vez, prevalece el aumento (nota 6).
  label breach_increase_art_146_3
  exception reduction_for_effective_prevention_art_146_3
  definition adjustment_rate
  under condition breaches_occupational_safety_obligations
  consequence equals 0.10

  # Art. 146.3 in fine: «el aumento podrá llegar hasta un 20 por ciento en caso de reiterado
  # incumplimiento». Es una excepción del aumento del 10 por ciento, no una hermana suya, porque el
  # supuesto presupone el incumplimiento y no puede concurrir con él sin `Conflict` (ADR 003 §4.3).
  label repeated_breach_increase_art_146_3
  exception breach_increase_art_146_3
  definition adjustment_rate
  under condition breaches_occupational_safety_obligations and repeated_breach
  consequence equals 0.20

  # Art. 146.3: el tipo ajustado es el de la tarifa más su propio ajuste, compuesto en `decimal`
  # porque lo que se acota es un tipo y no un importe (ADR 003 §3.a y §3.e.2). Un tipo de la tarifa
  # de 0,015 (1,50 por ciento) con la reducción máxima queda en 0,0135 (1,35 por ciento) y con el
  # aumento por reiteración en 0,018 (1,80 por ciento). La salida es el **máximo** que el apartado
  # permite dadas las circunstancias, no el tipo que la empresa aplicará: la reducción o el aumento
  # efectivamente concedidos los fija el desarrollo reglamentario y llegan al módulo ya incorporados
  # en `tariff_rate`, con los tres booleanos en `false` (ADR 028 §1.3; nota 8).
  definition adjusted_rate equals
    tariff_rate + (tariff_rate * adjustment_rate)
```
