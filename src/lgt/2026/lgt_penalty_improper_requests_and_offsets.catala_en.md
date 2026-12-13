> Module Lgt_penalty_improper_requests_and_offsets
> Using Fiscal_types

> Using Lgt_penalty_common_rules

# W6-SAN-05 — Solicitud indebida de devoluciones y beneficios fiscales y partidas improcedentes (arts. 194 y 195)

Modela los dos preceptos del título IV de la Ley 58/2003 que castigan la conducta previa a una
devolución indebida —solicitarla sin llegar a obtenerla— y la determinación o acreditación de
partidas y créditos aparentes que se van a compensar o deducir en declaraciones futuras: el tipo,
la clase y la base de la sanción del art. 194, en sus dos apartados, y los del art. 195, con el
porcentaje que este último hace depender de la naturaleza de la partida.

## Alcance del módulo

- `LgtPenaltyImproperRefundRequest` — art. 194.1: la infracción por solicitar indebidamente
  devoluciones sin haberlas obtenido, con la clase grave del apartado, la base de la cantidad
  indebidamente solicitada y el 15 por ciento.
- `LgtPenaltyImproperBenefitRequest` — art. 194.2: la infracción por solicitar indebidamente
  beneficios o incentivos fiscales, con la clase grave y la multa pecuniaria fija de 300 euros.
- `LgtPenaltyImproperItems` — arts. 195.1, 195.2 y 195.3: las partidas positivas o negativas y los
  créditos tributarios aparentes, con la base de las cantidades indebidamente determinadas o
  acreditadas, el 15 por ciento de las partidas que se compensan o deducen en la base y el 50 por
  ciento de las que se deducen en la cuota o son créditos aparentes, y la deducción del apartado 3
  en las sanciones ulteriores.

*Preceptos del bloque que **no** se modelan aquí:*

- Art. 194.1, «sin que las devoluciones se hayan obtenido»: la obtención efectiva de la devolución
  es el supuesto del art. 193 y del ticket `W6-SAN-04`; aquí entra como hecho positivo del llamador
  y el módulo no prorratea entre las dos ramas.
- Art. 194.2, la cláusula «siempre que … no proceda imponer al mismo sujeto sanción por alguna de
  las infracciones previstas en los artículos 191, 192 ó 195 de esta ley, o en el primer apartado
  de este artículo»: la concurrencia la resuelve el integrador con las salidas de los tickets
  `W6-SAN-03`, `W6-SAN-04` y de este mismo; entra como hecho positivo del llamador.
- Art. 195.1, párrafo segundo: el supuesto de declaración incorrecta de la renta neta, las cuotas
  repercutidas, las cantidades o cuotas a deducir o los incentivos fiscales no cambia la clase ni
  el porcentaje; solo cambia la magnitud que se toma como base, y el llamador la aporta ya
  cuantificada con esa lectura.
- Art. 195.3, el importe de la deducción: se publica la concurrencia del precepto, pero no se resta,
  porque la sanción ulterior no se ha impuesto todavía y el texto la limita a «la parte proporcional
  correspondiente» de esa sanción futura.
- Arts. 196 a 206 y el procedimiento sancionador: fuera del alcance de la oleada (ADR 019 §2).

## 1. Solicitar indebidamente devoluciones o beneficios fiscales (art. 194)

###### Artículo 194. Infracción tributaria por solicitar indebidamente devoluciones, beneficios o incentivos fiscales.

1\. Constituye infracción tributaria solicitar indebidamente devoluciones derivadas de la normativa de cada tributo mediante la omisión de datos relevantes o la inclusión de datos falsos en autoliquidaciones, comunicaciones de datos o solicitudes, sin que las devoluciones se hayan obtenido.

La infracción tributaria prevista en este apartado será grave.

La base de la sanción será la cantidad indebidamente solicitada.

La sanción consistirá en multa pecuniaria proporcional del 15 por ciento.

2\. Asimismo, constituye infracción tributaria solicitar indebidamente beneficios o incentivos fiscales mediante la omisión de datos relevantes o la inclusión de datos falsos siempre que, como consecuencia de dicha conducta, no proceda imponer al mismo sujeto sanción por alguna de las infracciones previstas en los artículos 191, 192 ó 195 de esta ley, o en el primer apartado de este artículo.

La infracción tributaria prevista en este apartado será grave y se sancionará con multa pecuniaria fija de 300 euros.

- **Modelado.** El apartado 1 se resuelve en `LgtPenaltyImproperRefundRequest`: la conducta típica
  es la conjunción de la omisión de datos relevantes o la inclusión de datos falsos con que la
  devolución no se haya obtenido, y esa conjunción es la salida `infringement_exists`. La base es la
  cantidad indebidamente solicitada y el tipo es el 15 por ciento del apartado, publicado como
  fracción `decimal` para que el importe lo obtenga el consumidor con un solo producto (ADR 003
  §3.d y §3.e.2).
- **Modelado.** El apartado 2 se resuelve en `LgtPenaltyImproperBenefitRequest`: la misma conducta
  típica, condicionada a que no proceda sanción por los arts. 191, 192, 195 ni por el art. 194.1.
  La condición entra como hecho positivo del llamador, no como negación de un hecho que el módulo no
  declara (AGENTS.md §1.2), y la sanción es la multa fija de 300 euros, sin base ni porcentaje que
  calcular.

## 2. Partidas improcedentes y créditos tributarios aparentes (art. 195)

###### Artículo 195. Infracción tributaria por determinar o acreditar improcedentemente partidas positivas o negativas o créditos tributarios aparentes.

1\. Constituye infracción tributaria determinar o acreditar improcedentemente partidas positivas o negativas o créditos tributarios a compensar o deducir en la base o en la cuota de declaraciones futuras, propias o de terceros.

También se incurre en esta infracción cuando se declare incorrectamente la renta neta, las cuotas repercutidas, las cantidades o cuotas a deducir o los incentivos fiscales de un período impositivo sin que se produzca falta de ingreso u obtención indebida de devoluciones por haberse compensado en un procedimiento de comprobación o investigación cantidades pendientes de compensación, deducción o aplicación.

La infracción tributaria prevista en este artículo será grave.

La base de la sanción será el importe de las cantidades indebidamente determinadas o acreditadas. En el supuesto previsto en el segundo párrafo de este apartado, se entenderá que la cantidad indebidamente determinada o acreditada es el incremento de la renta neta o de las cuotas repercutidas, o la minoración de las cantidades o cuotas a deducir o de los incentivos fiscales, del período impositivo.

2\. La sanción consistirá en multa pecuniaria proporcional del 15 por ciento si se trata de partidas a compensar o deducir en la base imponible, o del 50 por ciento si se trata de partidas a deducir en la cuota o de créditos tributarios aparentes.

3\. Las sanciones impuestas conforme a lo previsto en este artículo serán deducibles en la parte proporcional correspondiente de las que pudieran proceder por las infracciones cometidas ulteriormente por el mismo sujeto infractor como consecuencia de la compensación o deducción de los conceptos aludidos, sin que el importe a deducir pueda exceder de la sanción correspondiente a dichas infracciones.

- **Modelado.** El apartado 1, párrafo primero, y los dos párrafos del apartado 2 se resuelven en
  `LgtPenaltyImproperItems`: la clase es grave en todo caso, la base es el importe que entrega el
  llamador y el porcentaje se resuelve con la enumeración `LgtImproperItemKind`, que distingue las
  partidas a compensar o deducir en la base (15 por ciento) de las partidas a deducir en la cuota y
  de los créditos tributarios aparentes (50 por ciento). Los dos porcentajes se publican como
  fracción `decimal` y nunca se multiplican por la base aquí: el importe lo obtiene el consumidor con
  un solo producto (ADR 003 §3.d y §3.e.2).
- **Modelado.** El apartado 1, párrafo segundo, no añade un tipo distinto: el propio precepto dice
  que la cantidad indebidamente determinada o acreditada es el incremento de la renta neta o de las
  cuotas repercutidas, o la minoración de las cantidades o cuotas a deducir o de los incentivos
  fiscales, del período impositivo, y esa magnitud entra ya calculada por el contrato
  `improperly_determined_or_credited_amount`.
- **Modelado.** El apartado 3 se publica como la salida booleana
  `later_penalties_deduction_applies`: las sanciones de este artículo son deducibles en la parte
  proporcional de las que procedan por las infracciones ulteriores, pero el importe a deducir no se
  resta en este módulo porque depende de una sanción futura aún no impuesta. Restarlo aquí exigiría
  un importe que el texto no da.

## 3. Contrato de las entradas y de las salidas

Cada entrada lleva su contrato en el comentario `-- campo: valor` del bloque `catala`, junto a la
cita del precepto del que procede.

| Salida | Precepto | Significado |
| :--- | :--- | :--- |
| `infringement_exists` | art. 194.1 | concurre la infracción: datos omitidos o falseados y devolución no obtenida |
| `infringement_exists` | art. 194.2 | concurre la infracción: datos omitidos o falseados y ninguna sanción de los arts. 191, 192, 195 ni 194.1 |
| `infringement_class` | arts. 194.1, 194.2 y 195.1 | clase grave que los tres apartados fijan para su tipo |
| `sanction_base` | arts. 194.1 y 195.1 | cantidad indebidamente solicitada o importe de las cantidades indebidamente determinadas o acreditadas |
| `penalty_percentage` | arts. 194.1 y 195.2 | 15 por ciento del art. 194.1 y del art. 195.2 para las partidas de la base; 50 por ciento del art. 195.2 para las de la cuota y los créditos aparentes |
| `fixed_penalty_amount` | art. 194.2 | multa pecuniaria fija de 300 euros |
| `later_penalties_deduction_applies` | art. 195.3 | las sanciones del artículo son deducibles en la parte proporcional de las ulteriores |

El importe de la sanción no se calcula en este módulo: los dos tipos se publican como fracciones
`decimal` y la multa del art. 194.2 es el literal del texto. Ninguna salida de importe se acota en
`$0`: no hay aquí deducciones en cuota ni sumandos de una base, y un importe negativo del llamador
conserva su signo (ADR 023 §2).

```catala-metadata
declaration enumeration LgtImproperItemKind:
  # Art. 195.2 LGT: partidas a compensar o deducir en la base, partidas a deducir en la cuota y
  # créditos tributarios aparentes.
  -- TaxableBaseOffsetOrDeductionItem
  -- TaxDueDeductionItem
  -- ApparentTaxCredit

declaration scope LgtPenaltyImproperRefundRequest:
  # Art. 194.1 LGT: solicitar indebidamente devoluciones sin haberlas obtenido.
  input improperly_requested_refund_amount content money
  input relevant_data_omitted_or_false_data_included content boolean
  input refund_actually_obtained content boolean
  output infringement_exists content boolean
  output infringement_class content Lgt_penalty_common_rules.LgtInfringementClass
  output sanction_base content money
  output penalty_percentage content decimal

declaration scope LgtPenaltyImproperBenefitRequest:
  # Art. 194.2 LGT: solicitar indebidamente beneficios o incentivos fiscales.
  input relevant_data_omitted_or_false_data_included content boolean
  input other_penalty_under_articles_191_192_195_or_194_one content boolean
  output infringement_exists content boolean
  output infringement_class content Lgt_penalty_common_rules.LgtInfringementClass
  output fixed_penalty_amount content money

declaration scope LgtPenaltyImproperItems:
  # Arts. 195.1 y 195.2 LGT: determinar o acreditar improcedentemente partidas y créditos aparentes.
  input improper_item_kind content LgtImproperItemKind
  input improperly_determined_or_credited_amount content money
  output infringement_class content Lgt_penalty_common_rules.LgtInfringementClass
  output sanction_base content money
  output penalty_percentage content decimal
  output later_penalties_deduction_applies content boolean
```

```catala
scope LgtPenaltyImproperRefundRequest:
  # Contrato del llamador, art. 194.1: «solicitar indebidamente devoluciones derivadas de la
  # normativa de cada tributo … sin que las devoluciones se hayan obtenido».
  # -- improperly_requested_refund_amount: cantidad cuya devolución se solicita indebidamente; es
  #    «la cantidad indebidamente solicitada» que el precepto toma como base de la sanción.
  # -- relevant_data_omitted_or_false_data_included: la solicitud se hizo «mediante la omisión de
  #    datos relevantes o la inclusión de datos falsos en autoliquidaciones, comunicaciones de datos
  #    o solicitudes».
  # -- refund_actually_obtained: la devolución llegó a obtenerse, supuesto que el precepto excluye
  #    («sin que las devoluciones se hayan obtenido») y que regula el art. 193.

  # Art. 194.1: el tipo es la conjunción de la conducta de los datos y de la falta de obtención. La
  # segunda entra en negativo porque el precepto la exige así —no es una condición inventada para
  # silenciar un conflicto—, y el paréntesis aísla la negación.
  definition infringement_exists equals
    relevant_data_omitted_or_false_data_included
      and not (refund_actually_obtained)

  # Art. 194.1: «La infracción tributaria prevista en este apartado será grave.» Es la clase del
  # tipo, que el precepto no hace depender de ningún dato del llamador; `infringement_exists` dice
  # si la conducta concurre y esta salida, cuál sería su clase.
  definition infringement_class equals Serious

  # Art. 194.1: «La base de la sanción será la cantidad indebidamente solicitada», sin mínimo ni
  # acotación: se publica tal cual entra, sin ninguna operación que redondee (ADR 003 §3.d).
  definition sanction_base equals improperly_requested_refund_amount

  # Art. 194.1: «La sanción consistirá en multa pecuniaria proporcional del 15 por ciento.» En
  # fracción `decimal` de la unidad y sin multiplicar por la base: el importe lo obtiene el
  # consumidor con un único producto (ADR 003 §3.e.2).
  definition penalty_percentage equals 15%
```

```catala
scope LgtPenaltyImproperBenefitRequest:
  # Contrato del llamador, art. 194.2: «solicitar indebidamente beneficios o incentivos fiscales
  # mediante la omisión de datos relevantes o la inclusión de datos falsos».
  # -- relevant_data_omitted_or_false_data_included: concurre esa conducta.
  # Contrato del llamador, art. 194.2: «siempre que, como consecuencia de dicha conducta, no proceda
  # imponer al mismo sujeto sanción por alguna de las infracciones previstas en los artículos 191,
  # 192 ó 195 de esta ley, o en el primer apartado de este artículo».
  # -- other_penalty_under_articles_191_192_195_or_194_one: procede imponer al mismo sujeto una
  #    sanción de alguna de esas cuatro; la concurrencia la resuelve el integrador con las salidas
  #    de `W6-SAN-03`, `W6-SAN-04` y del art. 194.1 de este módulo.

  # Art. 194.2: el tipo exige la conducta de los datos y que no proceda la otra sanción. El segundo
  # requisito es el hecho positivo que el llamador declara —`other_penalty_…`—, así que la
  # condición se escribe como su negación explícita y no como un hecho negativo nuevo
  # (AGENTS.md §1.2).
  definition infringement_exists equals
    relevant_data_omitted_or_false_data_included
      and not (other_penalty_under_articles_191_192_195_or_194_one)

  # Art. 194.2: «La infracción tributaria prevista en este apartado será grave».
  definition infringement_class equals Serious

  # Art. 194.2: «se sancionará con multa pecuniaria fija de 300 euros». Es el literal del texto: no
  # se prorratea, no se multiplica por ningún porcentaje y no se convierte desde otra magnitud, así
  # que no hay redondeo que aplicar (ADR 003 §3.d).
  definition fixed_penalty_amount equals $300.00
```

```catala
scope LgtPenaltyImproperItems:
  # Contrato del llamador, art. 195.1: «determinar o acreditar improcedentemente partidas positivas
  # o negativas o créditos tributarios a compensar o deducir en la base o en la cuota de
  # declaraciones futuras, propias o de terceros».
  # -- improper_item_kind: naturaleza de la partida o del crédito, que el art. 195.2 usa para fijar
  #    el porcentaje.
  # Contrato del llamador, art. 195.1: «La base de la sanción será el importe de las cantidades
  # indebidamente determinadas o acreditadas. En el supuesto previsto en el segundo párrafo …, se
  # entenderá que la cantidad indebidamente determinada o acreditada es el incremento de la renta
  # neta o de las cuotas repercutidas, o la minoración de las cantidades o cuotas a deducir o de los
  # incentivos fiscales, del período impositivo».
  # -- improperly_determined_or_credited_amount: esa cantidad, ya cuantificada por el llamador con
  #    la lectura del párrafo segundo cuando concurra ese supuesto.

  # Art. 195.1: «La infracción tributaria prevista en este artículo será grave.» La clase no depende
  # de la naturaleza de la partida ni de su importe.
  definition infringement_class equals Serious

  # Art. 195.1: la base es el importe de las cantidades indebidamente determinadas o acreditadas,
  # sin mínimo ni acotación, y se publica tal cual entra, sin ninguna operación que redondee
  # (ADR 003 §3.d).
  definition sanction_base equals improperly_determined_or_credited_amount

  # Art. 195.2: «multa pecuniaria proporcional del 15 por ciento si se trata de partidas a
  # compensar o deducir en la base imponible, o del 50 por ciento si se trata de partidas a deducir
  # en la cuota o de créditos tributarios aparentes». En fracción `decimal` de la unidad y sin
  # multiplicar por la base (ADR 003 §3.e.2).
  definition penalty_percentage equals
    match improper_item_kind with pattern
    -- TaxableBaseOffsetOrDeductionItem: 15%
    -- TaxDueDeductionItem: 50%
    -- ApparentTaxCredit: 50%

  # Art. 195.3: «Las sanciones impuestas conforme a lo previsto en este artículo serán deducibles
  # en la parte proporcional correspondiente de las que pudieran proceder por las infracciones
  # cometidas ulteriormente por el mismo sujeto infractor como consecuencia de la compensación o
  # deducción de los conceptos aludidos, sin que el importe a deducir pueda exceder de la sanción
  # correspondiente a dichas infracciones.» El precepto no condiciona la deducción a ningún dato
  # del llamador; lo que no se publica es su importe, porque exige una sanción ulterior que aún no
  # se ha impuesto y el texto la limita a «la parte proporcional correspondiente» de esta.
  definition later_penalties_deduction_applies equals true
```
