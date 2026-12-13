> Module Lsc_minimum_capital
> Using Fiscal_types

# W4-LSC-01 — Capital social mínimo y reglas del capital inferior a tres mil euros

Texto literal copiado sin modificar de `sources/lsc_1_2010/2026/BOE-A-2010-10544.md` (Real Decreto
Legislativo 1/2010, de 2 de julio, por el que se aprueba el texto refundido de la Ley de Sociedades
de Capital, `BOE-A-2010-10544`, texto consolidado fijado en `sources/MANIFEST.json` con el commit
`71d07b76177e89a689b272407a8a08ec108cd77c`): líneas 163 a 177 para el art. 4 y líneas 189 a 199
para el art. 5.

Los dos artículos fijan el capital mínimo de cada tipo social y las reglas que acompañan a la
sociedad de responsabilidad limitada mientras su capital no llega a tres mil euros. El módulo los
reparte en tres `scope`s que comparten el mismo mínimo legal: `LscMinimumShareCapital` publica la
cifra mínima del tipo social (un euro o sesenta mil euros), `LscCapitalBelowLegalMinimum` dice si
una escritura deja el capital por debajo de esa cifra (art. 5) y `LscSubMinimumCapitalRules`
publica las dos consecuencias de los párrafos tercero y cuarto del art. 4.1 —la reserva del veinte
por ciento del beneficio y la responsabilidad solidaria de los socios en la liquidación—.

Decisiones de modelado que la letra de los artículos no cierra sola y que se aplican aquí:

1. **El mínimo legal es la cifra del texto, sin margen.** El art. 4.1 y el art. 4.2 dicen que el
   capital «no podrá ser inferior a» un euro y a sesenta mil euros, así que el mínimo que publica
   `minimum_share_capital` es exactamente `$1.00` para la sociedad de responsabilidad limitada y
   `$60,000.00` para la anónima. La frontera se prueba en el `scope` del art. 5, que es donde la
   cifra se compara con un capital suscrito: `$0.99` queda por debajo y `$1.00` ya no.
2. **«Inferior a» es una comparación estricta.** El art. 5 prohíbe la escritura cuya cifra «tenga
   un capital social inferior al legalmente establecido» y la que «lo dejen reducido por debajo de
   dicha cifra»: un capital igual al mínimo no está por debajo, de modo que
   `capital_below_legal_minimum` es `subscribed_capital < minimum_share_capital` y no una
   comparación con igualdad.
3. **La excepción del art. 5 es un hecho del llamador y no se califica.** La norma exceptúa la
   reducción que «sea consecuencia del cumplimiento de una ley»; el módulo no decide si una
   escritura cumple una ley, solo dice si la cifra queda por debajo del mínimo, y la salida es
   `false` cuando el llamador acredita esa circunstancia.
4. **Las reglas del art. 4.1 solo alcanzan a la sociedad de responsabilidad limitada cuyo capital
   no alcanza tres mil euros.** El párrafo segundo se refiere a «las sociedades de
   responsabilidad limitada» y a que su capital «no alcance la cifra de tres mil euros»: con
   `$3,000.00` exactos las reglas ya no se aplican, porque la cifra se alcanza y no se supera.
   `rules_apply` reúne las dos condiciones y alimenta las tres salidas del `scope`.
5. **La reserva es el veinte por ciento del beneficio, con el tope del umbral.** «Una cifra al
   menos igual al 20 por ciento del beneficio hasta que dicha reserva junto con el capital social
   alcance el importe de tres mil euros»: la dotación obligatoria es el menor de los dos importes
   —el veinte por ciento del beneficio y lo que falta para que reserva y capital sumen tres mil
   euros—, porque la obligación cesa justo al alcanzar el umbral y dotar más sería obligar por
   encima del precepto. La distancia al umbral es `$3,000.00` menos el capital social menos la
   reserva legal ya dotada: los dos sustraendos conservan su signo y el suelo `$0` recae sobre el
   resultado, porque la obligación de dar cesa al alcanzar la cifra (ADR 030 §1.3).
6. **Un beneficio negativo no genera dotación.** «El 20 por ciento del beneficio» supone un
   beneficio: en un ejercicio con pérdida el veinte por ciento sería una cifra negativa y no una
   cantidad que «deba destinarse», así que el beneficio se acota en `$0` antes de aplicar el
   porcentaje y la dotación se acota en `$0` después (ADR 003 §4.1).
7. **La responsabilidad del párrafo cuarto es la diferencia hasta tres mil euros del capital
   suscrito.** «Los socios responderán solidariamente de la diferencia entre el importe de tres mil
   euros y la cifra del capital suscrito»: es una resta exacta entre dos importes legales, sin
   producto ni división. El capital suscrito entra con su signo, sin acotar, porque acotar un
   sustraendo cambia el resultado de la resta que el precepto manda hacer con esa cifra (ADR 030
   §1.2); el suelo `$0` recae sobre la diferencia, que además nunca es negativa cuando las reglas
   se aplican. La obligación solo nace «en caso de liquidación, voluntaria o forzosa» y cuando «el
   patrimonio de la sociedad fuera insuficiente para atender el pago de las obligaciones sociales»;
   el módulo no califica esos dos hechos, que entran del llamador.
8. **Un solo redondeo.** El único producto es el veinte por ciento del beneficio, aplicado una sola
   vez sobre `money` (ADR 003 §3.c.3); la distancia al umbral y la responsabilidad del párrafo
   cuarto son restas de importes legales, sin cadena de operaciones que redondee dos veces.
9. **El art. 4 bis no se modela.** El régimen de formación sucesiva está suprimido desde la
   Ley 18/2022 (ADR 020 §4) y de él solo sobreviven las reglas de los párrafos tercero y cuarto
   del art. 4.1, que son las que este módulo calcula; el artículo suprimido se cita y no se copia.

Esta es la `catala-metadata` congelada por el Planner (`docs/wave4_backlog/lsc.json`, ticket
`W4-LSC-01`, huella `0b561ff218a62f263d36014743d707efedf3320561204ab8a5a7d08192565e85`). No se
modifica sin pasar por el Planner.

```catala-metadata
declaration scope LscMinimumShareCapital:
  # Art. 4.1 y 4.2: el capital social no podrá ser inferior a un euro en la sociedad de
  # responsabilidad limitada ni a sesenta mil euros en la sociedad anónima.
  input is_limited_liability_company content boolean
  output minimum_share_capital content money

declaration scope LscCapitalBelowLegalMinimum:
  # Art. 5: no se autorizan escrituras de constitución ni de modificación del capital que lo
  # dejen por debajo del mínimo legal, salvo que sea consecuencia del cumplimiento de una ley.
  input subscribed_capital content money
  input minimum_share_capital content money
  input consequence_of_legal_compliance content boolean
  output capital_below_legal_minimum content boolean

declaration scope LscSubMinimumCapitalRules:
  # Art. 4.1, párrafos segundo a cuarto (el texto consolidado no los numera con letras): reglas
  # aplicables mientras el capital de la sociedad de responsabilidad limitada no alcance la cifra
  # de tres mil euros (reserva del veinte por ciento del beneficio hasta que reserva y capital
  # sumen tres mil euros, y responsabilidad solidaria de los socios por la diferencia en caso de
  # liquidación). Los dos importes legales que se restan —capital suscrito y saldo de la reserva—
  # conservan su signo y el suelo `$0` recae sobre el resultado (ADR 030 §1.2 y §1.3).
  input is_limited_liability_company content boolean
  input share_capital content money
  input profit_of_the_year content money
  input legal_reserve_balance content money
  input equity_insufficient_to_meet_social_obligations content boolean
  internal sub_minimum_capital_threshold content money
  internal rules_apply content boolean
  internal reserve_amount_missing_from_threshold content money
  output sub_minimum_capital_rules_apply content boolean
  output mandatory_reserve_endowment content money
  output partners_solidary_liability_amount content money
```

## Artículo 4. Capital social mínimo

El apartado 1 fija el mínimo de la sociedad de responsabilidad limitada y, en sus párrafos tercero
y cuarto, las dos reglas que se aplican mientras el capital no llega a tres mil euros; el apartado 2
fija el mínimo de la anónima.

###### Artículo 4. Capital social mínimo.

1\. El capital de la sociedad de responsabilidad limitada no podrá ser inferior a un euro y se expresará precisamente en esa moneda.

Mientras el capital de las sociedades de responsabilidad limitada no alcance la cifra de tres mil euros, se aplicarán las siguientes reglas:

Deberá destinarse a la reserva legal una cifra al menos igual al 20 por ciento del beneficio hasta que dicha reserva junto con el capital social alcance el importe de tres mil euros.

En caso de liquidación, voluntaria o forzosa, si el patrimonio de la sociedad fuera insuficiente para atender el pago de las obligaciones sociales, los socios responderán solidariamente de la diferencia entre el importe de tres mil euros y la cifra del capital suscrito.

2\. El capital social de la sociedad anónima no podrá ser inferior a sesenta mil euros y se expresará precisamente en esa moneda.

<small>Se modifica por el art. 2.1 de la Ley 18/2022, de 28 de septiembre. [Ref. BOE-A-2022-15818#a2](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-15818)</small>

<small>Se modifica por el art. 12.1 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

## Artículo 5. Prohibición de capital inferior al mínimo legal

El artículo no distingue entre la escritura de constitución y la de modificación: en las dos la
cifra de capital no puede quedar por debajo del mínimo legal, y la única excepción es la reducción
que impone una ley.

###### Artículo 5. Prohibición de capital inferior al mínimo legal.

No se autorizarán escrituras de constitución de sociedad de capital que tengan una cifra de capital social inferior al legalmente establecido, ni escrituras de modificación del capital social que lo dejen reducido por debajo de dicha cifra, salvo que sea consecuencia del cumplimiento de una ley.

<small>Se modifica por el art. 2.3 de la Ley 18/2022, de 28 de septiembre. [Ref. BOE-A-2022-15818#a2](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-15818)</small>

<small>Se modifica por el art. 12.3 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

### CAPÍTULO II. Denominación, nacionalidad y domicilio

#### Sección 1.ª Denominación

## Implementación

```catala
scope LscMinimumShareCapital:
  # Contrato del llamador (art. 4.1 y 4.2): el tipo social. «El capital de la sociedad de
  # responsabilidad limitada» se rige por el apartado 1 y «El capital social de la sociedad
  # anónima» por el apartado 2; la Ley no deduce el tipo social de ningún dato económico, así que
  # lo declara el llamador. `false` alcanza a la anónima y a la comanditaria por acciones, que el
  # art. 3.2 (`:161`) somete a las normas de la anónima (nota 1).
  # -- is_limited_liability_company: la sociedad es de responsabilidad limitada (art. 4.1).

  # Art. 4.1 y 4.2: «no podrá ser inferior a un euro» y «no podrá ser inferior a sesenta mil
  # euros». El mínimo legal es la cifra del texto, sin margen (nota 1).
  definition minimum_share_capital equals
    if is_limited_liability_company then $1.00 else $60,000.00

scope LscCapitalBelowLegalMinimum:
  # Contrato del llamador (art. 5): «una cifra de capital social» de la escritura de constitución
  # o de modificación. Es la cifra que la escritura declara, con su signo: un capital negativo
  # queda por debajo del mínimo como cualquier otra cifra menor que él.
  # -- subscribed_capital: cifra de capital social que la escritura declara.
  # Contrato del llamador (art. 4 con el art. 5): el mínimo legal del tipo social, que publica
  # `LscMinimumShareCapital.minimum_share_capital`.
  # -- minimum_share_capital: mínimo legal aplicable a la sociedad ($1.00 o $60,000.00).
  # Contrato del llamador (art. 5): la excepción «salvo que sea consecuencia del cumplimiento de
  # una ley». El módulo no califica la escritura: recibe el hecho ya resuelto (nota 3).
  # -- consequence_of_legal_compliance: la cifra queda por debajo del mínimo por mandato de una ley.

  # Art. 5: la escritura está prohibida cuando el capital es «inferior al legalmente establecido»
  # —comparación estricta, la igualdad con el mínimo no está por debajo (nota 2)— y no concurre
  # la excepción del cumplimiento de una ley (nota 3).
  definition capital_below_legal_minimum equals
    subscribed_capital < minimum_share_capital
      and not (consequence_of_legal_compliance)

scope LscSubMinimumCapitalRules:
  # Contrato del llamador (art. 4.1, párrafo segundo): el tipo social de las «sociedades de
  # responsabilidad limitada» a las que se refiere el párrafo (nota 4).
  # -- is_limited_liability_company: la sociedad es de responsabilidad limitada.
  # Contrato del llamador (art. 4.1, párrafos tercero y cuarto): la cifra de capital social del
  # balance, que es la misma cifra que el párrafo cuarto llama «capital suscrito» al calcular la
  # responsabilidad de los socios (nota 7).
  # -- share_capital: cifra de capital social a la fecha del acuerdo.
  # Contrato del llamador (art. 4.1, párrafo tercero): el beneficio del ejercicio cuya aplicación
  # se acuerda, antes de dotar la reserva legal (nota 6).
  # -- profit_of_the_year: beneficio del ejercicio, con su signo; una pérdida entra negativa.
  # Contrato del llamador (art. 4.1, párrafo tercero): el saldo de la reserva legal, porque la
  # obligación de dotar cesa cuando «dicha reserva junto con el capital social» llega al umbral.
  # -- legal_reserve_balance: saldo de la reserva legal a la fecha del acuerdo.
  # Contrato del llamador (art. 4.1, párrafo cuarto): la liquidación, voluntaria o forzosa, en la que «el
  # patrimonio de la sociedad fuera insuficiente para atender el pago de las obligaciones
  # sociales». El módulo no califica la insuficiencia ni la liquidación (nota 7).
  # -- equity_insufficient_to_meet_social_obligations: en la liquidación el patrimonio no alcanza
  #    a pagar las obligaciones sociales.

  # Art. 4.1, párrafo segundo: «la cifra de tres mil euros» que abre el párrafo y que el párrafo
  # cuarto vuelve a nombrar (nota 4).
  definition sub_minimum_capital_threshold equals $3,000.00

  # Art. 4.1, párrafo segundo: las reglas se aplican a la sociedad de responsabilidad limitada
  # «mientras … no alcance la cifra de tres mil euros». «No alcance» es estricto: en `$3,000.00`
  # exactos la cifra ya se alcanza y las reglas no proceden (nota 4).
  definition rules_apply equals
    is_limited_liability_company and share_capital < sub_minimum_capital_threshold

  # Art. 4.1, párrafo tercero: lo que falta para que «dicha reserva junto con el capital social
  # alcance el importe de tres mil euros». El capital y la reserva son sustraendos y entran con su
  # signo, sin acotar: acotarlos cambiaría el resultado de la resta que el precepto manda hacer con
  # esas cifras. El suelo `$0` recae sobre la distancia, porque la obligación de dar cesa al
  # alcanzar la cifra (nota 5 y ADR 030 §1.3).
  definition reserve_amount_missing_from_threshold equals
    Money.max of
      $0, (sub_minimum_capital_threshold - share_capital - legal_reserve_balance)

  # Art. 4.1, párrafo tercero: «una cifra al menos igual al 20 por ciento del beneficio hasta que
  # dicha reserva junto con el capital social alcance el importe de tres mil euros». La dotación es
  # el menor de los dos importes legales —el veinte por ciento del beneficio y la distancia al
  # umbral—; el porcentaje se aplica con un único producto sobre `money` (nota 5 y nota 8).
  definition mandatory_reserve_endowment equals
    if rules_apply then
      Money.min of
        (reserve_amount_missing_from_threshold,
          ((Money.max of $0, profit_of_the_year) * 20%))
    else $0

  # Art. 4.1, párrafo cuarto: «los socios responderán solidariamente de la diferencia entre el
  # importe de tres mil euros y la cifra del capital suscrito», solo «en caso de liquidación» y con
  # patrimonio insuficiente. Es la resta exacta de dos importes legales con el capital suscrito en
  # su signo; el suelo `$0` recae sobre la diferencia (nota 7 y ADR 030 §1.2).
  definition partners_solidary_liability_amount equals
    if rules_apply and equity_insufficient_to_meet_social_obligations then
      Money.max of $0, (sub_minimum_capital_threshold - share_capital)
    else $0

  # Art. 4.1, párrafo segundo: la salida publica la condición que abre las reglas de los párrafos
  # tercero y cuarto (nota 4).
  definition sub_minimum_capital_rules_apply equals rules_apply
```
