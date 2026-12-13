> Module Lsc_dividend_distribution
> Using Fiscal_types

# W4-LSC-03 — Límites al reparto de dividendos (art. 273) y prorrata de la distribución (art. 275)

- Fuentes: `sources/lsc_1_2010/2026/BOE-A-2010-10544.md` (LSC; `BOE-A-2010-10544`, commit
  `71d07b76177e89a689b272407a8a08ec108cd77c`) [LSC_1_2010], fijada en `sources/MANIFEST.json`. El
  art. 273 se transcribe de las líneas 3125 a 3146 y el art. 275 de las líneas 3153 a 3158.
- Todo el texto en español de este módulo es copia literal del BOE: no se resume ni se parafrasea
  (`AGENTS.md` §1.1). Las notas de consolidación del BOE van como viñeta y sin la marca `>` del
  original, porque Catala lee cualquier `>` inicial como directiva de módulo.
- Scopes: `LscDividendDistributionLimit` (art. 273.2, con la atención de la reserva legal del
  art. 274.1), `LscResearchAndDevelopmentDistributionLimit` (art. 273.3) y
  `LscDividendDistribution` (art. 275.1 y 275.2).
- Umbrales con test de frontera: `$0` (holgura nula entre patrimonio neto y capital, reservas
  disponibles iguales a los gastos de investigación y desarrollo, y reparto nulo), `0 %`
  (socio sin participación ni capital desembolsado) y `100 %` (socio único o capital
  íntegramente desembolsado).
- Cada sumando de la base del reparto conserva su signo y el suelo `$0` recae sobre el total y
  sobre la salida, nunca sobre un sumando: así lo fija el `ADR 030 §0.3` para todo importe de la
  LSC, y con esa lectura el ejercicio en pérdidas resta de la base (ADR 030 §2.2).
- El art. 273.4 está **suprimido** por la disposición final 4.12 de la Ley 22/2015, con efectos
  17 de junio de 2016 y para los ejercicios que comiencen desde el 1 de enero de 2016: no hay
  reserva por fondo de comercio en el texto vigente y este módulo no la calcula (ADR 020 §2). La
  redacción anterior se cita abajo como nota excluida.
- El art. 275 no dice cómo se reparte el céntimo que sobra al prorratear: el módulo recibe la
  participación como fracción, la acota en `[0, 1]` y hace un único producto, con un solo
  redondeo al céntimo (ADR 003 §3.d y §3.e.2).

La `catala-metadata` de abajo es la congelada por el Planner (`docs/wave4_backlog/lsc.json`, ticket
`W4-LSC-03`, huella `ac582671f3eef07a7487c2428d94fc00f2c5f5c5e60ec8948fba0345fa8219d3`, recongelada
por el ADR 030 §8.3). No se modifica sin pasar por el Planner.

```catala-metadata
declaration scope LscDividendDistributionLimit:
  # Art. 273.2: sólo podrán repartirse dividendos con cargo al beneficio del ejercicio o a
  # reservas de libre disposición si el valor del patrimonio neto no es, ni resulta ser a
  # consecuencia del reparto, inferior al capital social; los beneficios imputados directamente
  # al patrimonio neto no son distribuibles y las pérdidas de ejercicios anteriores se
  # compensan con cargo al beneficio. El art. 274.1 entra en «las atenciones previstas por la
  # ley» que hay que cubrir antes de repartir. Cada sumando de la base —beneficio del ejercicio y
  # reservas de libre disposición— conserva su signo y el suelo `$0` recae sobre el total y sobre
  # la salida; la holgura del patrimonio neto es el menor de `patrimonio neto − capital` y
  # `patrimonio neto − beneficios imputados − capital` (ADR 030 §2.2 y §2.4).
  input profit_of_the_year content money
  input freely_disposable_reserves content money
  input legal_reserve_endowment content money
  input net_assets content money
  input share_capital content money
  input prior_years_losses content money
  input profit_directly_recognised_in_net_assets content money
  internal profit_after_legal_reserve content money
  internal distributable_reserves_and_profit content money
  internal net_assets_room_for_distribution content money
  output distributable_profit content money
  output profit_applied_to_prior_years_losses content money
  output net_assets_after_distribution content money

declaration scope LscResearchAndDevelopmentDistributionLimit:
  # Art. 273.3: se prohíbe toda distribución de beneficios a menos que el importe de las
  # reservas disponibles sea, como mínimo, igual al importe de los gastos de investigación y
  # desarrollo que figuren en el activo del balance. `available_reserves_required` es el importe
  # que las reservas deben alcanzar —ese saldo, con su signo—, no el déficit (ADR 030 §2.3).
  input research_and_development_assets content money
  input available_reserves content money
  output available_reserves_required content money
  output distribution_permitted content boolean

declaration scope LscDividendDistribution:
  # Art. 275.1 y 275.2: en la sociedad de responsabilidad limitada la distribución se hace en
  # proporción a la participación en el capital social y en la anónima en proporción al capital
  # desembolsado.
  input distributed_amount content money
  input is_limited_liability_company content boolean
  input partner_share_in_share_capital content decimal
  input partner_paid_in_share content decimal
  internal partner_share content decimal
  output partner_dividend content money
```

## 1. Aplicación del resultado (art. 273)

###### Artículo 273. Aplicación del resultado.

1\. La junta general resolverá sobre la aplicación del resultado del ejercicio de acuerdo con el balance aprobado.

2\. Una vez cubiertas las atenciones previstas por la ley o los estatutos, sólo podrán repartirse dividendos con cargo al beneficio del ejercicio, o a reservas de libre disposición, si el valor del patrimonio neto no es o, a consecuencia del reparto, no resulta ser inferior al capital social. A estos efectos, los beneficios imputados directamente al patrimonio neto no podrán ser objeto de distribución, directa ni indirecta.

Si existieran pérdidas de ejercicios anteriores que hicieran que ese valor del patrimonio neto de la sociedad fuera inferior a la cifra del capital social, el beneficio se destinará a la compensación de estas pérdidas.

3\. Se prohíbe igualmente toda distribución de beneficios a menos que el importe de las reservas disponibles sea, como mínimo, igual al importe de los gastos de investigación y desarrollo que figuren en el activo del balance.

4\. **(Suprimido)**

- Téngase en cuenta que el apartado 4 se suprime por la disposición final 4.12 de la Ley 22/2015, de 20 de julio. [Ref. BOE-A-2015-8147#dfcuaa](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-8147)., con efectos de 17 de junio de 2016 y esta modificación será de aplicación a los estados financieros que se correspondan con los ejercicios que comiencen a partir de 1 de enero de 2016, según establece la disposición final 14 de la citada ley.

- Redacción anterior:

- <small>"4. En cualquier caso, deberá dotarse una reserva indisponible equivalente al fondo de comercio que aparezca en el activo del balance, destinándose a tal efecto una cifra del beneficio que represente, al menos, un cinco por ciento del importe del citado fondo de comercio. Si no existiera beneficio, o éste fuera insuficiente, se emplearán reservas de libre disposición."</small>

- <small>Se suprime el apartado 4 por la disposición final 4.12 de la Ley 22/2015, de 20 de julio. [Ref. BOE-A-2015-8147#dfcuaa](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-8147).</small>

- <small>Téngase en cuenta que esta modificación será de aplicación a los estados financieros que se correspondan con los ejercicios que comiencen a partir de 1 de enero de 2016, como establece la disposición final 14.4 de la citada norma.</small>

## 2. Distribución de dividendos (art. 275)

###### Artículo 275. Distribución de dividendos.

1\. En la sociedad de responsabilidad limitada, salvo disposición contraria de los estatutos, la distribución de dividendos a los socios se realizará en proporción a su participación en el capital social.

2\. En la sociedad anónima la distribución de dividendos a las acciones ordinarias se realizará en proporción al capital que hubieran desembolsado.

## 3. Decisiones de modelado que el texto no cierra solo

1. **Las «atenciones previstas por la ley o los estatutos» son la dotación de la reserva legal**
   (ADR 020 §2). El módulo no recalcula el 10 por ciento del art. 274.1: recibe
   `legal_reserve_endowment` de `Lsc_legal_reserve.LscLegalReserveEndowment` (W4-LSC-02) y la
   resta del beneficio del ejercicio antes de mirar nada más, porque el precepto ordena repartir
   «una vez cubiertas». La dotación es un sustraendo de la base y conserva su signo: un importe
   negativo no se acota antes de operar (`ADR 030 §0.3`, regla 1).
2. **La base del reparto suma cada término con su signo y el suelo `$0` recae sobre el total y
   sobre la salida** (ADR 030 §0.3 y §2.2). La base es el beneficio del ejercicio, menos la
   dotación de la reserva legal, menos el beneficio aplicado a las pérdidas de ejercicios
   anteriores, más las reservas de libre disposición. Un resultado negativo resta: la pérdida del
   ejercicio se carga contra las reservas antes de repartir, que es lo que manda el apartado 1
   («aplicación del resultado»), y acotar ese sumando en `$0` dejaría repartir íntegras unas
   reservas que la pérdida se ha comido.
3. **La holgura del patrimonio neto es el menor de los dos límites del inciso final del párrafo
   primero** (ADR 030 §2.4): `patrimonio neto − capital social` —no repartir por debajo del
   capital— y `patrimonio neto − beneficios imputados directamente al patrimonio neto − capital
   social` —no distribuirlos «directa ni indirecta»—. Se publica acotada en `$0` porque es un tope
   del reparto y no un importe negativo; el acotado no es una cláusula de no negatividad sobre un
   sumando.
4. **Las pérdidas de ejercicios anteriores se compensan solo cuando dejan el patrimonio neto por
   debajo del capital.** El párrafo segundo del art. 273.2 lo condiciona con «si existieran
   pérdidas … que hicieran que ese valor del patrimonio neto … fuera inferior a la cifra del
   capital social». El importe es el beneficio disponible hasta donde alcancen las pérdidas: no se
   imputa más beneficio del que hay ni más pérdida de la que existe.
5. **El máximo distribuible es el menor de dos importes.** El fondo repartible del párrafo primero
   —la base del punto 2— y la holgura del patrimonio neto son dos límites que el precepto impone a
   la vez, y el reparto admisible es el que respeta los dos. La salida lleva suelo `$0`: el
   precepto prohíbe repartir, no publica un importe negativo.
6. **`available_reserves_required` del art. 273.3 es el importe exigido, no el déficit**
   (ADR 030 §2.3). Es el saldo de los gastos de investigación y desarrollo del activo, con su
   signo, el importe que las reservas disponibles deben alcanzar; el déficit frente a ese saldo es
   otra magnitud y no está en la interfaz. La prueba es `reservas disponibles >= gastos de
   investigación y desarrollo`, con `>=` porque el precepto admite la igualdad («como mínimo,
   igual»), y la comparación es entre dos importes legales en `money`, sin conversión (ADR 003
   §3.b).
7. **La prorrata del art. 275 se hace con la participación acotada en `[0, 1]` y en `decimal`**
   (ADR 003 §3.e.2). La sociedad limitada reparte por la participación en el capital social y la
   anónima por el capital desembolsado; las dos fracciones son del llamador y una participación
   fuera de `[0, 1]` es un dato fuera de dominio que el *scope* acota en vez de propagar (ADR 003
   §4.4).
8. **Un solo redondeo.** `distributed_amount * partner_share` es el único producto del reparto y
   la única conversión a `money`: no hay dos operaciones encadenadas sobre `money` (ADR 003 §3.d).

## 4. Cálculo

### 4.1 Art. 273.2 — máximo distribuible con el límite del patrimonio neto

```catala
scope LscDividendDistributionLimit:
  # Contrato del llamador (art. 273.1): «La junta general resolverá sobre la aplicación del
  # resultado del ejercicio de acuerdo con el balance aprobado». Es el resultado del ejercicio tal
  # como lo aprueba la junta, con su signo: una pérdida es un importe negativo.
  # -- profit_of_the_year: resultado del ejercicio del balance aprobado.
  # Contrato del llamador (art. 273.2, párrafo primero): «reservas de libre disposición» del
  # balance aprobado, sin incluir la reserva legal ni las reservas indisponibles.
  # -- freely_disposable_reserves: reservas de libre disposición del balance.
  # Contrato del llamador (art. 273.2 con el art. 274.1): «Una vez cubiertas las atenciones
  # previstas por la ley o los estatutos». Es la dotación de la reserva legal que publica
  # `Lsc_legal_reserve.LscLegalReserveEndowment.legal_reserve_endowment` (W4-LSC-02), no se
  # recalcula aquí.
  # -- legal_reserve_endowment: dotación obligatoria de la reserva legal del ejercicio.
  # Contrato del llamador (art. 273.2): «el valor del patrimonio neto», cifra del balance
  # aprobado. Ni el Código de Comercio ni el PGC están fijados en `sources/`, así que la magnitud
  # contable entra como dato (ADR 003 §4.2).
  # -- net_assets: valor del patrimonio neto según el balance aprobado.
  # Contrato del llamador (art. 273.2): «la cifra del capital social». El capital mínimo y sus
  # reglas viven en `Lsc_minimum_capital` (W4-LSC-01); aquí solo se compara.
  # -- share_capital: cifra del capital social.
  # Contrato del llamador (art. 273.2, párrafo segundo): «pérdidas de ejercicios anteriores»
  # pendientes de compensación a la fecha del reparto.
  # -- prior_years_losses: pérdidas de ejercicios anteriores pendientes de compensación.
  # Contrato del llamador (art. 273.2, párrafo primero, segunda frase): «los beneficios imputados
  # directamente al patrimonio neto no podrán ser objeto de distribución, directa ni indirecta».
  # Se entrega su importe neto: es la parte del patrimonio neto que no procede del resultado del
  # ejercicio ni de reservas.
  # -- profit_directly_recognised_in_net_assets: beneficios imputados directamente al patrimonio
  #    neto.
  #
  # Art. 273.2, primera frase: «Una vez cubiertas las atenciones previstas por la ley o los
  # estatutos». La dotación de la reserva legal se resta del beneficio del ejercicio con su
  # propio signo: es un sustraendo de la base y no una deducción en cuota, así que no se acota
  # antes de operar (`ADR 030 §0.3`, regla 1).
  definition profit_after_legal_reserve equals
    profit_of_the_year - legal_reserve_endowment

  # Art. 273.2, párrafo segundo: «Si existieran pérdidas de ejercicios anteriores que hicieran que
  # ese valor del patrimonio neto de la sociedad fuera inferior a la cifra del capital social, el
  # beneficio se destinará a la compensación de estas pérdidas». Solo procede con el patrimonio
  # neto por debajo del capital, y se destina el beneficio disponible hasta donde alcancen las
  # pérdidas (nota 4).
  definition profit_applied_to_prior_years_losses equals
    if net_assets < share_capital
    then Money.min of (Money.max of $0, profit_after_legal_reserve),
           (Money.max of $0, prior_years_losses)
    else $0

  # Art. 273.2, párrafo primero: «sólo podrán repartirse dividendos con cargo al beneficio del
  # ejercicio, o a reservas de libre disposición». La base del reparto suma cada término con su
  # signo —beneficio del ejercicio, menos la dotación de la reserva legal, menos el beneficio
  # aplicado a las pérdidas anteriores, más las reservas de libre disposición— y **no** se acota
  # antes de operar: el suelo `$0` recae sobre el total y sobre la salida (`ADR 030 §0.3`, reglas
  # 1 y 2, y ADR 030 §2.2). Con `-$50,000.00` de resultado y `$80,000.00` de reservas la base es
  # `$30,000.00`; acotar el sumando negativo en `$0` daría `$80,000.00` y repartiría unas reservas
  # que la pérdida se ha comido.
  definition distributable_reserves_and_profit equals
    profit_after_legal_reserve - profit_applied_to_prior_years_losses
      + freely_disposable_reserves

  # Art. 273.2, párrafo primero, inciso final: «si el valor del patrimonio neto no es o, a
  # consecuencia del reparto, no resulta ser inferior al capital social. A estos efectos, los
  # beneficios imputados directamente al patrimonio neto no podrán ser objeto de distribución,
  # directa ni indirecta». Los dos límites del inciso se respetan a la vez, así que la holgura es
  # el menor de `patrimonio neto − capital social` y `patrimonio neto − beneficios imputados
  # directamente al patrimonio neto − capital social` (ADR 030 §2.4), publicado en `$0` cuando no
  # queda holgura porque es un tope del reparto y no un importe negativo.
  definition net_assets_room_for_distribution equals
    Money.max of $0,
      (Money.min of
        (net_assets - share_capital,
         net_assets - profit_directly_recognised_in_net_assets - share_capital))

  # Art. 273.2: «sólo podrán repartirse … si». Los dos límites del precepto —la base del reparto
  # y la holgura del patrimonio neto— se respetan a la vez, y el máximo distribuible es el menor
  # de los dos, nunca negativo (nota 5).
  definition distributable_profit equals
    Money.max of $0,
      (Money.min of (distributable_reserves_and_profit, net_assets_room_for_distribution))

  # Art. 273.2: patrimonio neto que queda tras el reparto del máximo admisible. Es un cálculo y no
  # se acota al capital social.
  definition net_assets_after_distribution equals
    net_assets - distributable_profit
```

### 4.2 Art. 273.3 — reservas disponibles frente a los gastos de investigación y desarrollo

```catala
scope LscResearchAndDevelopmentDistributionLimit:
  # Contrato del llamador (art. 273.3): «el importe de los gastos de investigación y desarrollo que
  # figuren en el activo del balance». Magnitud contable del balance aprobado; conserva su signo.
  # -- research_and_development_assets: saldo activado de los gastos de investigación y desarrollo.
  # Contrato del llamador (art. 273.3): «el importe de las reservas disponibles».
  # -- available_reserves: reservas disponibles del balance.
  #
  # Art. 273.3: `available_reserves_required` es **el importe exigido**, es decir el saldo de los
  # gastos de investigación y desarrollo del activo con su signo —lo que las reservas disponibles
  # deben alcanzar—, y no el déficit frente a ese saldo (`max(gastos − reservas, 0)`), que es otra
  # magnitud y no está en la interfaz (ADR 030 §2.3). Con `$80,000.00` de reservas y `$50,000.00`
  # de gastos el importe exigido es `$50,000.00`.
  definition available_reserves_required equals
    research_and_development_assets

  # Art. 273.3: «a menos que el importe de las reservas disponibles sea, como mínimo, igual al
  # importe de los gastos …». Se compara con `>=` porque el precepto admite la igualdad, y la
  # comparación es entre dos importes legales en `money`, sin conversión (ADR 003 §3.b).
  definition distribution_permitted equals
    available_reserves >= research_and_development_assets
```

### 4.3 Art. 275 — prorrata de la distribución

```catala
scope LscDividendDistribution:
  # Contrato del llamador (art. 275): «la distribución de dividendos». Es el importe acordado por
  # la junta general, con su signo.
  # -- distributed_amount: importe acordado a repartir entre los socios o accionistas.
  # Contrato del llamador (art. 275.1 frente a 275.2): el tipo social decide la magnitud de la
  # prorrata y no el nombre del socio.
  # -- is_limited_liability_company: la sociedad es de responsabilidad limitada.
  # Contrato del llamador (art. 275.1): «su participación en el capital social», como fracción
  # (0.25 es el 25 por ciento, ADR 003 §3.e.2).
  # -- partner_share_in_share_capital: participación del socio en el capital social.
  # Contrato del llamador (art. 275.2): «el capital que hubieran desembolsado», como fracción del
  # capital suscrito por el accionista.
  # -- partner_paid_in_share: proporción del capital desembolsado por el accionista.
  #
  # Art. 275.1 y 275.2: participación en el capital social en la sociedad limitada y capital
  # desembolsado en la anónima (nota 7). La fracción se acota en `[0, 1]`: una participación
  # negativa o superior al capital entero es un dato fuera de dominio del llamador (ADR 003
  # §3.e.2 y §4.4).
  definition partner_share equals
    Decimal.max of (0.0,
      Decimal.min of (1.0,
        (if is_limited_liability_company
         then partner_share_in_share_capital
         else partner_paid_in_share)))

  # Art. 275: «la distribución de dividendos a los socios se realizará en proporción a su
  # participación». Un único producto y un único redondeo al céntimo sobre el importe ya legal
  # (nota 8 y ADR 003 §3.d).
  definition partner_dividend equals
    distributed_amount * partner_share
```
