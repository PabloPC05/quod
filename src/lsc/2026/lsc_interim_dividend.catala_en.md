> Module Lsc_interim_dividend
> Using Fiscal_types

# W4-LSC-04 — Cantidades a cuenta de dividendos (art. 277 LSC)

El artículo 277 de la Ley de Sociedades de Capital sujeta la distribución de cantidades a cuenta de
dividendos a tres condiciones: que la acuerde la junta general o los administradores, que exista un
estado contable que ponga de manifiesto liquidez suficiente para la distribución y que la cantidad a
distribuir no exceda de la cuantía de los resultados obtenidos desde el fin del último ejercicio
minorada por las pérdidas procedentes de ejercicios anteriores, las cantidades con las que deban
dotarse las reservas obligatorias y la estimación del impuesto a pagar sobre esos resultados.

El módulo publica dos *scope*. `LscInterimDividendMaximum` cuantifica el límite de la letra b).
`LscInterimDividendRequirement` decide con las tres condiciones del precepto y publica el importe del
exceso sobre ese límite.

La cuantía máxima se publica **con su signo**: el precepto no la acota en `$0` y el suelo recae solo
sobre el exceso de la cantidad a cuenta, que es la magnitud que el texto nombra como prohibición.
Con `$1,000.00` de resultados desde el cierre, `$600.00` de pérdidas anteriores, `$300.00` de
dotaciones obligatorias y `$200.00` de estimación del impuesto, la cuantía máxima es `-$100.00`, una
cantidad a cuenta de `$0.00` excede en `$100.00` y la distribución no es admisible (ADR 030 §4.2).
La entrada `mandatory_reserve_endowment` agrupa las reservas obligatorias por ley y por disposición
estatutaria: la reserva legal del art. 274.1 (`Lsc_legal_reserve`, W4-LSC-02) más las estatutarias,
que el texto no cuantifica (ADR 030 §4.3).

Texto literal copiado sin modificar de `sources/lsc_1_2010/2026/BOE-A-2010-10544.md` (Ley de
Sociedades de Capital, texto refundido aprobado por el Real Decreto Legislativo 1/2010, de 2 de
julio, BOE-A-2010-10544, texto consolidado fijado en `sources/MANIFEST.json` con el commit
`71d07b76177e89a689b272407a8a08ec108cd77c`).

La `catala-metadata` es la que congeló el Planner tras el arbitraje de `ADR 030` (huella
`6f312802e09db4023c08972c7d66a26cc072842bc554832644fa00d4a49ad458`, `docs/wave4_backlog/lsc.json`);
no lleva sub-scopes y se reproduce completa y sin cambios.

## 1. Artículo 277. Cantidades a cuenta de dividendos

###### Artículo 277. Cantidades a cuenta de dividendos.

La distribución entre los socios de cantidades a cuenta de dividendos sólo podrá acordarse por la junta general o por los administradores bajo las siguientes condiciones:

a) Los administradores formularán un estado contable en el que se ponga de manifiesto que existe liquidez suficiente para la distribución. Dicho estado se incluirá posteriormente en la memoria.

b) La cantidad a distribuir no podrá exceder de la cuantía de los resultados obtenidos desde el fin del último ejercicio, deducidas las pérdidas procedentes de ejercicios anteriores y las cantidades con las que deban dotarse las reservas obligatorias por ley o por disposición estatutaria, así como la estimación del impuesto a pagar sobre dichos resultados.

El párrafo introductorio y la letra a) fijan las condiciones del acuerdo y la letra b) el límite del
importe; las tres se exigen a la vez. Las dos primeras son hechos del llamador —el módulo no las
presume ni las sustituye por una prueba de tesorería (ADR 003 §4.4)— y la tercera la cuantifica el
otro *scope* de este ticket. La letra b) es, además, una resta encadenada de cuatro importes
legales: una suma de las tres deducciones y una sola resta sobre `money`, sin producto ni división,
de modo que no hay ningún redondeo que hacer ni ningún intermedio que arrastrar en `decimal`
(ADR 003 §3.d).

## 2. Metadatos congelados por el Planner

```catala-metadata
declaration scope LscInterimDividendMaximum:
  # Art. 277.b): la cantidad a distribuir a cuenta no podrá exceder de la cuantía de los
  # resultados obtenidos desde el fin del último ejercicio, deducidas las pérdidas procedentes de
  # ejercicios anteriores, las cantidades con las que deban dotarse las reservas obligatorias por
  # ley o por disposición estatutaria y la estimación del impuesto a pagar sobre dichos
  # resultados. La cuantía no se acota en `$0`: se publica con su signo y el suelo recae solo
  # sobre el exceso de la cantidad a cuenta. `mandatory_reserve_endowment` es la suma de la
  # reserva legal del art. 274.1 y las estatutarias (ADR 030 §4.2 y §4.3).
  input results_since_last_financial_year_end content money
  input prior_years_losses content money
  input mandatory_reserve_endowment content money
  input estimated_tax_payable content money
  internal amounts_deductible_from_results content money
  output interim_dividend_maximum content money

declaration scope LscInterimDividendRequirement:
  # Art. 277.a) y 277.b): la distribución a cuenta exige acuerdo de la junta general o de los
  # administradores, estado contable de liquidez suficiente y no exceder el máximo del art. 277.b).
  input interim_dividend_amount content money
  input interim_dividend_maximum content money
  input agreed_by_general_meeting_or_directors content boolean
  input sufficient_liquidity_statement content boolean
  internal excess_over_maximum content money
  output interim_dividend_admissible content boolean
  output interim_dividend_excess content money
```

## 3. Implementación

```catala
scope LscInterimDividendMaximum:
  # Contrato de las entradas: qué entrega el llamador y con qué cita.
  # -- results_since_last_financial_year_end: money. «La cuantía de los resultados obtenidos desde
  #    el fin del último ejercicio» (art. 277.b)): el resultado del período en curso a la fecha del
  #    acuerdo, no el del ejercicio cerrado. Conserva su signo, porque el precepto no acota un
  #    resultado negativo (ADR 023 §2).
  # -- prior_years_losses: money. «Las pérdidas procedentes de ejercicios anteriores» del
  #    art. 277.b), con su signo: una reversión negativa minora la deducción (ADR 023 §2).
  # -- mandatory_reserve_endowment: money. «Las cantidades con las que deban dotarse las reservas
  #    obligatorias por ley o por disposición estatutaria» del art. 277.b): la reserva legal del
  #    art. 274.1 más las estatutarias, ya sumadas por el llamador (ADR 030 §4.3).
  # -- estimated_tax_payable: money. «La estimación del impuesto a pagar sobre dichos resultados»
  #    del art. 277.b): la cuota del período, que el llamador obtiene con la base imponible y el
  #    tipo de la LIS. Este módulo no la recalcula ni la presume (ADR 020 §1).

  # Art. 277.b): «deducidas las pérdidas procedentes de ejercicios anteriores y las cantidades con
  # las que deban dotarse las reservas obligatorias por ley o por disposición estatutaria, así como
  # la estimación del impuesto a pagar sobre dichos resultados». Es la suma de las tres
  # deducciones, cada una con su signo: el precepto no acota ninguna en `$0` y una pérdida de
  # ejercicios anteriores negativa es una reversión que minora la deducción, no un importe que haya
  # que llevar a cero (ADR 023 §2 y ADR 030 §0.3). La suma es exacta sobre `money`: no hay producto
  # ni división que redondear.
  definition amounts_deductible_from_results equals
    prior_years_losses + mandatory_reserve_endowment + estimated_tax_payable

  # Art. 277.b): «La cantidad a distribuir no podrá exceder de la cuantía de los resultados
  # obtenidos desde el fin del último ejercicio, deducidas ...». Una sola resta sobre `money`, sin
  # producto ni división (ADR 003 §3.d). No lleva suelo `$0`: el precepto no contiene cláusula de
  # no negatividad, la cuantía se publica con su signo y el suelo recae solo sobre el exceso de la
  # cantidad a cuenta. Un máximo negativo dice al llamador cuánto falta, y acotarlo en `$0`
  # convertiría un límite prohibitivo en un permiso de reparto (ADR 030 §4.2).
  definition interim_dividend_maximum equals
    results_since_last_financial_year_end - amounts_deductible_from_results
```
```catala
scope LscInterimDividendRequirement:
  # Contrato de las entradas: qué entrega el llamador y con qué cita.
  # -- interim_dividend_amount: money. La cantidad a cuenta que se propone distribuir (art. 277).
  # -- interim_dividend_maximum: money. El límite del art. 277.b), que publica
  #    `LscInterimDividendMaximum.interim_dividend_maximum` en este mismo ticket, con su signo.
  # -- agreed_by_general_meeting_or_directors: boolean. Si la distribución la han acordado la junta
  #    general o los administradores (art. 277, párrafo introductorio: «sólo podrá acordarse por la
  #    junta general o por los administradores»).
  # -- sufficient_liquidity_statement: boolean. Si existe el estado contable que pone de manifiesto
  #    liquidez suficiente para la distribución (art. 277.a)). Su inclusión posterior en la memoria
  #    es un trámite documental que no publica ningún importe (ADR 030 §4.3).

  # Art. 277.b): «La cantidad a distribuir no podrá exceder de la cuantía...». «No podrá exceder» es
  # `<=`: la cantidad igual al máximo se admite y el exceso empieza en el céntimo siguiente
  # (ADR 003 §1.1). El suelo `$0` recae sobre este exceso y no sobre la cuantía máxima, que
  # conserva su signo: un exceso negativo es una contradicción en los términos (ADR 030 §0.3 y
  # §4.2).
  definition excess_over_maximum equals
    Money.max of $0, (interim_dividend_amount - interim_dividend_maximum)

  # Art. 277: las tres condiciones del precepto se exigen a la vez y ninguna se presume. El párrafo
  # introductorio y la letra a) son hechos del llamador; la letra b) se cumple cuando la cantidad no
  # excede el máximo. Con una cuantía máxima negativa incluso una cantidad de `$0.00` resulta
  # inadmisible, que es la aritmética literal de una cifra que no puede excederse (ADR 030 §4.3).
  definition interim_dividend_admissible equals
    agreed_by_general_meeting_or_directors
    and sufficient_liquidity_statement
    and (excess_over_maximum = $0)

  definition interim_dividend_excess equals excess_over_maximum
```

## 4. Notas de modelado

1. **La cuantía máxima no tiene suelo (art. 277.b)).** El precepto es una resta de importes legales
   y no contiene cláusula de no negatividad; el `ADR 003 §4.1` solo autoriza el recorte donde la ley
   lo dice. Acotarla en `$0` haría admisible un reparto en un ejercicio en el que las cargas ya
   consumieron el resultado, y el `ADR 030 §4.2` fija la lectura contraria: se publica con su signo
   y el suelo recae solo sobre el exceso. Los tests de `-$15,000.00` y `-$100.00` lo fijan.

2. **Las reservas obligatorias son la legal y las estatutarias (art. 277.b)).** El texto dice «por
   ley o por disposición estatutaria» y la entrada las agrupa: la reserva legal del art. 274.1, que
   publica `Lsc_legal_reserve` (W4-LSC-02), y las estatutarias, que el texto no cuantifica. Se fija
   en el comentario de la spec para que ningún llamador omita la legal (ADR 030 §4.3).

3. **«No podrá exceder» es `<=` (art. 277.b)).** La cantidad igual al máximo se admite y el exceso
   empieza en el céntimo siguiente (ADR 003 §1.1). El exceso se acota en `$0` porque es la magnitud
   que el precepto nombra como prohibición, no la cuantía máxima.

4. **Cada deducción conserva su signo (art. 277.b)).** Una pérdida de ejercicios anteriores negativa
   es una reversión y minora la deducción; ni ella ni la estimación del impuesto se acotan antes de
   operar. Acotar un sumando negativo no es una cláusula de no negatividad, es cambiar el resultado
   de una operación que el texto manda hacer con esa cifra (ADR 023 §2 y ADR 030 §0.3).

5. **Ningún importe se redondea (art. 277.b)).** La cadena tiene una suma de las tres deducciones y
   una resta, todas exactas sobre `money`, y termina en una comparación y un `Money.max`: no hay
   producto ni división, ni conversión intermedia de `decimal` a `money` (ADR 003 §3.d).

6. **Lo que el texto no manda no se modela.** La inclusión del estado contable en la memoria
   (art. 277.a), segunda frase) es un trámite documental posterior que no cambia ningún importe, y
   la restitución de lo percibido contra lo dispuesto en la ley (art. 278) no es un cálculo de este
   ticket: el módulo publica el exceso y no la devolución.
