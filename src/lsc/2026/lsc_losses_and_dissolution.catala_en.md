> Module Lsc_losses_and_dissolution
> Using Fiscal_types

# W4-LSC-08 — Reducción obligatoria y disolución por pérdidas

El artículo 327 de la Ley de Sociedades de Capital obliga a reducir el capital de la sociedad
anónima cuando las pérdidas dejan el patrimonio neto por debajo de las dos terceras partes de la
cifra del capital y pasa un ejercicio social sin que ese patrimonio neto se recupere. El artículo
363.1.e) convierte en causa de disolución que las pérdidas dejen el patrimonio neto por debajo de la
mitad del capital, salvo que el capital se ajuste en la medida suficiente y siempre que no proceda
solicitar la declaración de concurso; su letra f) añade la reducción del capital por debajo del
mínimo legal que no venga impuesta por una ley.

Este módulo publica las tres reglas en tres `scope` independientes: cada uno entrega el umbral que
el precepto nombra, calculado en `decimal` y convertido a `money` una sola vez (ADR 003 §3.a y
§3.c.1), y el booleano que dice si la reducción es obligatoria o si la causa de disolución
concurre. La comparación con la fracción del capital se hace siempre multiplicando en `decimal`,
nunca dividiendo `money`, para no desplazar el umbral ni un céntimo.

Texto literal copiado sin modificar de `sources/lsc_1_2010/2026/BOE-A-2010-10544.md` (Ley de
Sociedades de Capital, texto refundido aprobado por el Real Decreto Legislativo 1/2010, de 2 de
julio, BOE-A-2010-10544, texto consolidado fijado en `sources/MANIFEST.json` con el commit
`71d07b76177e89a689b272407a8a08ec108cd77c`).

## 1. Artículo 327. Carácter obligatorio de la reducción

###### Artículo 327. Carácter obligatorio de la reducción.

En la sociedad anónima, la reducción del capital tendrá carácter obligatorio cuando las pérdidas hayan disminuido su patrimonio neto por debajo de las dos terceras partes de la cifra del capital y hubiere transcurrido un ejercicio social sin haberse recuperado el patrimonio neto.

#### Sección 3.ª Reducción para dotar la reserva legal

El precepto reúne tres circunstancias que se cumplen a la vez: que la sociedad sea anónima, que el
patrimonio neto quede por debajo de las dos terceras partes de la cifra del capital y que haya
transcurrido un ejercicio social sin recuperación. Las dos últimas no se presumen: la primera la
calcula el `scope` con el balance que recibe, y la segunda es un hecho del llamador, porque el
cómputo del ejercicio social no está en el texto fijado de este ticket (ADR 003 §4.2).

## 2. Artículo 363. Causas de disolución

###### Artículo 363. Causas de disolución.

1\. La sociedad de capital deberá disolverse:

a) Por el cese en el ejercicio de la actividad o actividades que constituyan el objeto social. En particular, se entenderá que se ha producido el cese tras un período de inactividad superior a un año.

b) Por la conclusión de la empresa que constituya su objeto.

c) Por la imposibilidad manifiesta de conseguir el fin social.

d) Por la paralización de los órganos sociales de modo que resulte imposible su funcionamiento.

e) Por pérdidas que dejen reducido el patrimonio neto a una cantidad inferior a la mitad del capital social, a no ser que éste se aumente o se reduzca en la medida suficiente, y siempre que no sea procedente solicitar la declaración de concurso.

f) Por reducción del capital social por debajo del mínimo legal, que no sea consecuencia del cumplimiento de una ley.

g) Porque el valor nominal de las participaciones sociales sin voto o de las acciones sin voto excediera de la mitad del capital social desembolsado y no se restableciera la proporción en el plazo de dos años.

h) Por cualquier otra causa establecida en los estatutos.

2\. La sociedad comanditaria por acciones deberá disolverse también por fallecimiento, cese, incapacidad o apertura de la fase de liquidación en el concurso de acreedores de todos los socios colectivos, salvo que en el plazo de seis meses y mediante modificación de los estatutos se incorpore algún socio colectivo o se acuerde la transformación de la sociedad en otro tipo social.

<small>Se modifica por el art. 1.20 de la Ley 25/2011, de 1 de agosto. [Ref. BOE-A-2011-13240](https://www.boe.es/buscar/doc.php?id=BOE-A-2011-13240).</small>

Del apartado 1 entran en el módulo las dos letras que se resuelven con importes del balance: la
letra e), que compara el patrimonio neto con la mitad del capital, y la letra f), que compara el
capital con el mínimo legal. Las letras a) a d), g) y h) describen hechos o remisiones sin importe y
quedan fuera del `scope` (ADR 020 §1); el apartado 2 se refiere a la sociedad comanditaria por
acciones y a hechos de los socios colectivos, que tampoco se calculan aquí.

## 3. Contrato del módulo

| `scope` | Precepto | Entradas | Salidas |
| :--- | :--- | :--- | :--- |
| `LscMandatoryCapitalReduction` | art. 327 | `is_public_limited_company`, `share_capital`, `net_assets`, `financial_year_elapsed_without_recovery` | `mandatory_reduction_threshold`, `mandatory_capital_reduction_due` |
| `LscDissolutionByLosses` | art. 363.1.e) | `share_capital`, `net_assets`, `capital_modified_to_sufficient_amount`, `insolvency_proceedings_applicable` | `dissolution_threshold`, `dissolution_by_losses_due` |
| `LscDissolutionByCapitalBelowLegalMinimum` | art. 363.1.f) | `share_capital`, `minimum_share_capital`, `consequence_of_legal_compliance` | `dissolution_by_capital_below_minimum_due` |

Los dos umbrales publicados son el importe legal que el llamador necesita para leer el balance sin
recalcular la fracción: las dos terceras partes de la cifra del capital en el artículo 327 y la
mitad del capital social en el artículo 363.1.e). Ni la mitad ni las dos terceras partes son un
importe con dos decimales exactos en todos los casos, así que el `scope` hace la división en
`decimal` y la convierte a `money` una sola vez, con el redondeo al céntimo de `money` como último
paso (ADR 003 §3.d).

```catala-metadata
declaration scope LscMandatoryCapitalReduction:
  # Art. 327: en la sociedad anónima la reducción del capital es obligatoria cuando las pérdidas
  # han disminuido el patrimonio neto por debajo de las dos terceras partes de la cifra del
  # capital y ha transcurrido un ejercicio social sin haberse recuperado el patrimonio neto.
  input is_public_limited_company content boolean
  input share_capital content money
  input net_assets content money
  input financial_year_elapsed_without_recovery content boolean
  internal net_assets_below_two_thirds content boolean
  output mandatory_reduction_threshold content money
  output mandatory_capital_reduction_due content boolean

declaration scope LscDissolutionByLosses:
  # Art. 363.1.e): disolución por pérdidas que dejen reducido el patrimonio neto a una cantidad
  # inferior a la mitad del capital social, a no ser que este se aumente o se reduzca en la
  # medida suficiente, y siempre que no sea procedente solicitar la declaración de concurso.
  input share_capital content money
  input net_assets content money
  input capital_modified_to_sufficient_amount content boolean
  input insolvency_proceedings_applicable content boolean
  internal net_assets_below_half content boolean
  output dissolution_threshold content money
  output dissolution_by_losses_due content boolean

declaration scope LscDissolutionByCapitalBelowLegalMinimum:
  # Art. 363.1.f): disolución por reducción del capital social por debajo del mínimo legal que no
  # sea consecuencia del cumplimiento de una ley.
  input share_capital content money
  input minimum_share_capital content money
  input consequence_of_legal_compliance content boolean
  internal capital_below_legal_minimum content boolean
  output dissolution_by_capital_below_minimum_due content boolean
```

```catala
scope LscMandatoryCapitalReduction:
  # Contrato de las entradas: qué entrega el llamador y con qué cita.
  # -- is_public_limited_company: boolean. Si la sociedad es anónima, que es la forma a la que el
  #    art. 327 circunscribe la reducción obligatoria («En la sociedad anónima»).
  # -- share_capital: money. «La cifra del capital» del balance (art. 327), en positivo; un
  #    capital negativo es un dato fuera de dominio del llamador (ADR 003 §4.4).
  # -- net_assets: money. El «patrimonio neto» del balance; sus pérdidas lo dejan por debajo de
  #    la cifra del capital y puede llegar a ser negativo, signo que se conserva (ADR 023 §2).
  # -- financial_year_elapsed_without_recovery: boolean. Si «hubiere transcurrido un ejercicio
  #    social sin haberse recuperado el patrimonio neto» (art. 327). El cómputo del ejercicio
  #    social no está en el texto fijado de este ticket (ADR 003 §4.2).

  # Art. 327: «las pérdidas hayan disminuido su patrimonio neto por debajo de las dos terceras
  # partes de la cifra del capital». La comparación se hace en `decimal` multiplicando los dos
  # lados por tres y por dos — «por debajo de» es estricto, así que el valor exacto de las dos
  # terceras partes queda fuera (ADR 003 §1.1 y §3.a) — y no dividiendo un `money`, que
  # redondearía antes de comparar y desplazaría el umbral hasta un céntimo.
  definition net_assets_below_two_thirds equals
    (decimal of net_assets) * 3.0 < (decimal of share_capital) * 2.0

  # Art. 327: umbral del precepto, las dos terceras partes de la cifra del capital. El producto y
  # la división van en `decimal` y la conversión a `money` es única, en el último paso (ADR 003
  # §3.c.1 y §3.d).
  definition mandatory_reduction_threshold equals
    money of ((decimal of share_capital) * 2.0 / 3.0)

  # Art. 327: la reducción es obligatoria cuando concurren las tres circunstancias del precepto:
  # sociedad anónima, patrimonio neto por debajo de las dos terceras partes del capital y un
  # ejercicio social transcurrido sin recuperación. El precepto no exceptúa ningún supuesto, así
  # que la regla se escribe como conjunción y no como cadena de excepciones.
  definition mandatory_capital_reduction_due equals
    is_public_limited_company
    and net_assets_below_two_thirds
    and financial_year_elapsed_without_recovery

scope LscDissolutionByLosses:
  # Contrato de las entradas: qué entrega el llamador y con qué cita.
  # -- share_capital: money. «El capital social» del balance (art. 363.1.e)), en positivo; un
  #    capital negativo es un dato fuera de dominio del llamador (ADR 003 §4.4).
  # -- net_assets: money. El «patrimonio neto» del balance; puede ser negativo, signo que se
  #    conserva (ADR 023 §2).
  # -- capital_modified_to_sufficient_amount: boolean. Si el capital «se aumente o se reduzca en
  #    la medida suficiente» (art. 363.1.e)); la suficiencia la decide el llamador.
  # -- insolvency_proceedings_applicable: boolean. Si «sea procedente solicitar la declaración de
  #    concurso» (art. 363.1.e)).

  # Art. 363.1.e): «pérdidas que dejen reducido el patrimonio neto a una cantidad inferior a la
  # mitad del capital social». La comparación se hace en `decimal` multiplicando por dos el
  # patrimonio neto — «inferior a» es estricto (ADR 003 §1.1 y §3.a) — y no dividiendo el capital
  # en `money`, que redondearía antes de comparar.
  definition net_assets_below_half equals
    (decimal of net_assets) * 2.0 < (decimal of share_capital)

  # Art. 363.1.e): umbral del precepto, la mitad del capital social, en `decimal` y con una sola
  # conversión a `money` (ADR 003 §3.c.1 y §3.d).
  definition dissolution_threshold equals
    money of ((decimal of share_capital) / 2.0)

  # Art. 363.1.e): la causa de disolución es el patrimonio neto por debajo de la mitad del
  # capital, que es la regla general de la cadena.
  label dissolution_by_losses_due_general_art_363_1_e
  definition dissolution_by_losses_due equals net_assets_below_half

  # Art. 363.1.e): «a no ser que éste se aumente o se reduzca en la medida suficiente». Es la
  # primera excepción del precepto y se encadena como excepción de la regla general, no como
  # hermana (AGENTS.md §1.2; ADR 003 §4.3).
  label dissolution_by_losses_due_capital_modified_art_363_1_e
  exception dissolution_by_losses_due_general_art_363_1_e
  definition dissolution_by_losses_due
  under condition capital_modified_to_sufficient_amount
  consequence equals false

  # Art. 363.1.e): «y siempre que no sea procedente solicitar la declaración de concurso». Se
  # encadena a la excepción anterior, porque las dos pueden concurrir sobre el mismo balance y dos
  # excepciones hermanas harían saltar un `Conflict` (ADR 003 §4.3).
  label dissolution_by_losses_due_insolvency_art_363_1_e
  exception dissolution_by_losses_due_capital_modified_art_363_1_e
  definition dissolution_by_losses_due
  under condition insolvency_proceedings_applicable
  consequence equals false

scope LscDissolutionByCapitalBelowLegalMinimum:
  # Contrato de las entradas: qué entrega el llamador y con qué cita.
  # -- share_capital: money. «El capital social» resultante de la reducción (art. 363.1.f)); un
  #    capital negativo es un dato fuera de dominio del llamador (ADR 003 §4.4).
  # -- minimum_share_capital: money. El capital mínimo legal del art. 4, que publica
  #    `LscMinimumShareCapital.minimum_share_capital` (W4-LSC-01).
  # -- consequence_of_legal_compliance: boolean. Si la reducción «sea consecuencia del
  #    cumplimiento de una ley» (art. 363.1.f)).

  # Art. 363.1.f): «reducción del capital social por debajo del mínimo legal». «Por debajo de» es
  # estricto, así que el capital igual al mínimo legal no es causa de disolución (ADR 003 §1.1).
  # La comparación es `money` con `money`, exacta y sin conversión (ADR 003 §3.b).
  definition capital_below_legal_minimum equals
    share_capital < minimum_share_capital

  # Art. 363.1.f): la causa de disolución es el capital por debajo del mínimo legal, que es la
  # regla general de la cadena.
  label dissolution_by_capital_below_minimum_due_general_art_363_1_f
  definition dissolution_by_capital_below_minimum_due equals capital_below_legal_minimum

  # Art. 363.1.f): «que no sea consecuencia del cumplimiento de una ley». La excepción del
  # precepto se encadena a la regla general con su `label` (AGENTS.md §1.2; ADR 003 §4.3), en vez
  # de negar la condición en la regla general.
  label dissolution_by_capital_below_minimum_due_legal_compliance_art_363_1_f
  exception dissolution_by_capital_below_minimum_due_general_art_363_1_f
  definition dissolution_by_capital_below_minimum_due
  under condition consequence_of_legal_compliance
  consequence equals false
```

## 4. Decisiones de modelado

1. **Comparación por multiplicación, no por división.** Las dos fracciones del texto —la mitad y
   las dos terceras partes de la cifra del capital— no se dividen para compararlas: el patrimonio
   neto se multiplica por dos o por tres y el capital por dos, todo en `decimal`, de modo que la
   desigualdad es la del texto y no la de un cociente redondeado (ADR 003 §3.a). Así, un capital de
   `$90,000.00` sitúa el umbral del artículo 327 en `$60,000.00` exactos y `$60,000.00` de
   patrimonio neto todavía no es «por debajo».

2. **Un solo redondeo del umbral publicado.** El umbral es la única magnitud del módulo que se
   convierte a `money`: `(decimal of share_capital) * 2.0 / 3.0` y `(decimal of share_capital) /
   2.0` se componen en `decimal` y se convierten una sola vez, en el último paso (ADR 003 §3.c.1 y
   §3.d). No hay ningún `money` intermedio ni dos operaciones encadenadas sobre un importe ya
   redondeado. La mitad de un capital con dos decimales es exacta; las dos terceras partes no
   siempre lo son, y el redondeo al céntimo de `money` lo resuelve en el último paso.

3. **Las excepciones del artículo 363 son cadenas, no hermanas.** Las dos salvedades de la letra
   e) —capital ajustado en la medida suficiente y concurso no procedente— y la de la letra f)
   —reducción impuesta por una ley— se modelan con `label` y `exception` encadenadas a la regla
   general de su letra, en el orden en que el precepto las enumera (AGENTS.md §1.2; ADR 003 §4.3).
   Ninguna se silencia negando la condición en la regla general, y ninguna es hermana de otra.

4. **El artículo 327 no se escribe como excepción.** El precepto no salva ningún supuesto: exige
   que la sociedad sea anónima. Esa circunstancia entra como conjunción de la obligación y no como
   excepción de nada, porque no hay regla general previa a la que exceptuar.

5. **Hechos del llamador.** El ejercicio social transcurrido sin recuperación (art. 327), la
   suficiencia del ajuste de capital y la procedencia del concurso (art. 363.1.e) y el origen legal
   de la reducción (art. 363.1.f) viajan como entradas: el texto fijado no contiene la regla con la
   que se miden y el módulo no la inventa (ADR 003 §4.2).

6. **Fuera de alcance.** La obligación y la causa, no el acuerdo: el artículo 364 y siguientes
   regulan el acuerdo de disolución y el procedimiento, que no son cálculos de este módulo. La
   dotación de la reserva legal tras la reducción es de `Lsc_legal_reserve` (art. 326, W4-LSC-02) y
   el capital mínimo que consume la letra f) lo publica `LscMinimumShareCapital` (W4-LSC-01).
