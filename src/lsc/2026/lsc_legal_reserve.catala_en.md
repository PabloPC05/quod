> Module Lsc_legal_reserve
> Using Fiscal_types

# W4-LSC-02 — Reserva legal: dotación, disponibilidad y condición tras la reducción de capital

Texto literal copiado de `sources/lsc_1_2010/2026/BOE-A-2010-10544.md` (Ley de Sociedades de Capital,
texto refundido aprobado por el Real Decreto Legislativo 1/2010, de 2 de julio; commit
`71d07b76177e89a689b272407a8a08ec108cd77c`), fijado en `sources/MANIFEST.json`. Los dos preceptos del
ticket no figuran entre las reformas con efectos 1 de enero de 2027 que recoge `sources/README.md`, de
modo que la redacción transcrita es la vigente en el ejercicio 2026 y no hace falta ninguna instantánea
`pre2027/`.

El módulo publica tres *scope* de la reserva legal. `LscLegalReserveEndowment` (art. 274.1) cuantifica
la dotación del ejercicio y el techo del veinte por ciento del capital social. `LscLegalReserveAvailability`
(art. 274.2) decide cuánta reserva legal puede destinarse a compensar pérdidas cuando las demás reservas
disponibles no bastan. `LscLegalReserveAfterCapitalReduction` (art. 326) mide la reserva legal exigida
sobre el capital ya reducido para poder repartir dividendos.

Las tres cifras porcentuales del precepto —el diez por ciento del beneficio, el veinte por ciento del
capital social y el diez por ciento del nuevo capital— son un solo producto sobre `money` cada una, de
modo que redondean una única vez al céntimo y no hace falta arrastrar ningún intermedio en `decimal`
(ADR 003 §3.c.2 y §3.d).

La `catala-metadata` es la que congeló el Planner (huella
`db474e4e1e1883a4de7d134e08ca531336d1ac43c20ec9f2cdcfc9d9e83aff6f`, `docs/wave4_backlog/lsc.json`);
no lleva sub-scopes y se reproduce completa y sin cambios.

## Artículo 274. Reserva legal.

1\. En todo caso, una cifra igual al diez por ciento del beneficio del ejercicio se destinará a la reserva legal hasta que esta alcance, al menos, el veinte por ciento del capital social.

2\. La reserva legal, mientras no supere el límite indicado, solo podrá destinarse a la compensación de pérdidas en el caso de que no existan otras reservas disponibles suficientes para este fin.

El apartado 1 fija a la vez la cuantía de la dotación y su tope: el diez por ciento del beneficio del
ejercicio se destina a la reserva legal, pero solo mientras la reserva no haya alcanzado el veinte por
ciento del capital social. El apartado 2 restringe el destino de la reserva legal mientras no supere ese
límite: la compensación de pérdidas le está abierta únicamente cuando las otras reservas disponibles no
alcanzan para ese fin.

## Artículo 326. Condición para el reparto de dividendos.

Para que la sociedad pueda repartir dividendos una vez reducido el capital será preciso que la reserva legal alcance el diez por ciento del nuevo capital.

El precepto no cuantifica ninguna dotación: mide la reserva legal ya existente contra el diez por ciento
del capital reducido y de esa comparación sale la condición habilitante del reparto, que el módulo
publica como booleano para que el *scope* que ordena la distribución —`LscDividendDistributionLimit`,
W4-LSC-03— pueda exigirla antes de repartir.

## Metadatos congelados por el Planner

```catala-metadata
declaration scope LscLegalReserveEndowment:
  # Art. 274.1: una cifra igual al diez por ciento del beneficio del ejercicio se destinará a la
  # reserva legal hasta que esta alcance, al menos, el veinte por ciento del capital social.
  input profit_of_the_year content money
  input share_capital content money
  input legal_reserve_balance content money
  internal reserve_ceiling content money
  internal reserve_amount_missing_from_ceiling content money
  output legal_reserve_endowment content money
  output legal_reserve_ceiling content money
  output legal_reserve_reaches_ceiling content boolean

declaration scope LscLegalReserveAvailability:
  # Art. 274.2: la reserva legal, mientras no supere el límite del veinte por ciento del
  # capital, solo podrá destinarse a la compensación de pérdidas cuando no existan otras
  # reservas disponibles suficientes para ese fin.
  input share_capital content money
  input legal_reserve_balance content money
  input available_reserves content money
  input losses_to_be_offset content money
  internal reserve_ceiling content money
  internal available_reserves_shortfall content money
  output legal_reserve_within_ceiling content boolean
  output available_reserves_required content money
  output legal_reserve_usable_for_losses content money

declaration scope LscLegalReserveAfterCapitalReduction:
  # Art. 326: para que la sociedad pueda repartir dividendos una vez reducido el capital será
  # preciso que la reserva legal alcance el diez por ciento del nuevo capital.
  input new_share_capital content money
  input legal_reserve_balance content money
  internal required_legal_reserve content money
  output legal_reserve_required_after_reduction content money
  output legal_reserve_condition_met content boolean
```

## Implementación

```catala
scope LscLegalReserveEndowment:
  # Art. 274.1 LSC: «hasta que esta alcance, al menos, el veinte por ciento del capital social».
  # Es un solo producto sobre `money` —el importe legal del techo— y redondea una única vez al
  # céntimo (ADR 003 §3.c.2). El contrato pide que el 20 % del capital sea un importe exacto en
  # céntimos: un capital cuyo veinte por ciento tenga fracción de céntimo no tiene techo legal
  # posible y es un dato fuera de dominio del llamador (ADR 003 §4.4).
  definition reserve_ceiling equals share_capital * 20%

  # Art. 274.1 LSC: lo que le falta a la reserva legal para llegar al techo. Se acota en $0 porque
  # una reserva ya situada por encima del veinte por ciento no deja hueco negativo que devolver:
  # sin el suelo, la dotación del ejercicio saldría con signo contrario (ADR 003 §4.1).
  definition reserve_amount_missing_from_ceiling equals
    Money.max of $0, (reserve_ceiling - legal_reserve_balance)

  # Art. 274.1 LSC: «una cifra igual al diez por ciento del beneficio del ejercicio». Un solo
  # producto sobre `money`, con el suelo de $0 para que un beneficio negativo del ejercicio no
  # convierta la dotación en una minoración de la reserva (ADR 003 §4.1), y acotada por lo que
  # falta para el techo, que es el otro extremo temporal del mismo precepto.
  definition legal_reserve_endowment equals
    Money.min of
      (Money.max of $0, (profit_of_the_year * 10%)),
      reserve_amount_missing_from_ceiling

  # Art. 274.1 LSC: el techo es el veinte por ciento del capital social y se publica como importe
  # para que el llamador pueda fechar la reserva legal sin recalcularlo.
  definition legal_reserve_ceiling equals reserve_ceiling

  # Art. 274.1 LSC: «hasta que esta alcance, al menos, el veinte por ciento del capital social».
  # El precepto describe el efecto de la dotación, y por eso el booleano mira la reserva legal
  # *después* de la dotación del ejercicio: dice si con ella la sociedad ya ha llegado al techo, o
  # si necesita seguir dotando en ejercicios siguientes. La comparación es `money` contra el importe
  # legal del techo, exacta y sin conversión (ADR 003 §3.b).
  definition legal_reserve_reaches_ceiling equals
    (legal_reserve_balance + legal_reserve_endowment) >= legal_reserve_ceiling
```
```catala
scope LscLegalReserveAvailability:
  # Art. 274.2 LSC, en relación con el 274.1: «el límite indicado» es el veinte por ciento del
  # capital social.
  definition reserve_ceiling equals share_capital * 20%

  # Art. 274.2 LSC: «mientras no supere el límite indicado». La restricción de destino alcanza a la
  # reserva legal que todavía no ha superado el veinte por ciento del capital; por encima de ese
  # techo la sociedad tiene un exceso de libre disposición y el precepto ya no lo limita. El
  # booleano publica ese estado y no recorta el importe que después se calcula.
  definition legal_reserve_within_ceiling equals
    legal_reserve_balance <= reserve_ceiling

  # Art. 274.2 LSC: «no existan otras reservas disponibles suficientes para este fin». Este fin es
  # la compensación de las pérdidas que el acuerdo manda cubrir, de modo que la cantidad que las
  # demás reservas deberían cubrir es el importe de las pérdidas, sin más. El importe conserva su
  # signo: una pérdida a compensar negativa no es un supuesto regulado y el módulo no la convierte
  # en un requerimiento de reservas (ADR 003 §4.1 y ADR 023 §2).
  definition available_reserves_required equals losses_to_be_offset

  # Art. 274.2 LSC: lo que a las demás reservas disponibles les falta para cubrir las pérdidas. El
  # suelo de $0 marca el hecho legal del precepto —que no existen reservas suficientes—, sin el cual
  # la reserva legal no puede destinarse a la compensación (ADR 003 §4.1).
  definition available_reserves_shortfall equals
    Money.max of $0, (available_reserves_required - available_reserves)

  # Art. 274.2 LSC: la reserva legal compensa pérdidas solo en la medida en que las otras reservas
  # no bastan, y nunca más allá de su propio saldo. El suelo de $0 del saldo se aplica por separado
  # al sumando y antes de acotarlo con lo que falta (ADR 003 §4.1).
  definition legal_reserve_usable_for_losses equals
    Money.min of
      (Money.max of $0, legal_reserve_balance),
      available_reserves_shortfall
```
```catala
scope LscLegalReserveAfterCapitalReduction:
  # Art. 326 LSC: «la reserva legal alcance el diez por ciento del nuevo capital». Un solo producto
  # sobre `money`, con un único redondeo al céntimo (ADR 003 §3.c.2).
  definition required_legal_reserve equals new_share_capital * 10%

  # Art. 326 LSC: el importe que la reserva legal debe alcanzar sobre el capital ya reducido.
  definition legal_reserve_required_after_reduction equals required_legal_reserve

  # Art. 326 LSC: la condición habilitante del reparto, «la reserva legal alcance» ese diez por
  # ciento. Es una comparación `money` contra `money`, exacta y sin conversión (ADR 003 §3.b).
  definition legal_reserve_condition_met equals
    legal_reserve_balance >= required_legal_reserve
```

## Notas de modelado

1. **El techo del veinte por ciento es un importe legal, no un tipo aplicado al vuelo (art. 274.1).**
   El módulo calcula el techo con un solo producto sobre `money` y lo publica en
   `legal_reserve_ceiling`; las comparaciones del art. 274.2 se hacen contra ese importe ya
   redondeado al céntimo, que es `money` contra `money` y por tanto exacta (ADR 003 §3.b). No se
   compara contra el producto sin redondear porque el propio texto hace del techo una cifra del
   balance y porque la dotación se acota con el mismo importe: dos lecturas distintas del mismo
   techo dentro del mismo *scope* dejarían la dotación agotada y el booleano sin cumplir.

2. **`legal_reserve_reaches_ceiling` mira la reserva después de la dotación del ejercicio.** El
   art. 274.1 ordena destinar «hasta que esta alcance» el veinte por ciento, de modo que la pregunta
   que el precepto hace es si la reserva legal, una vez hecha la dotación del ejercicio, ya ha
   llegado al techo. Un llamador que quiera saber si el techo estaba alcanzado *antes* de dotar
   compara `legal_reserve_balance` con `legal_reserve_ceiling`; ambos importes son salidas del
   *scope*.

3. **La dotación tiene suelo y techo por separado (art. 274.1).** El suelo de `$0` sobre el diez por
   ciento del beneficio evita que un resultado negativo del ejercicio se convierta en una minoración
   de la reserva legal, y el tope por `reserve_amount_missing_from_ceiling` aplica el «hasta que
   esta alcance» del precepto. Los dos acotados van por separado y antes de mezclarse (ADR 003
   §4.1).

4. **La reserva legal solo cubre lo que las otras reservas no cubren (art. 274.2).** El precepto no
   autoriza a la reserva legal a sustituir a las demás reservas disponibles: si estas alcanzan para
   la compensación, el importe usable es nulo. `available_reserves_required` publica el importe de
   las pérdidas que hay que cubrir, y `legal_reserve_usable_for_losses` el tramo que la reserva legal
   aporta: el mínimo entre su saldo y lo que falta.

5. **El exceso sobre el veinte por ciento no se recorta (art. 274.2).** `legal_reserve_within_ceiling`
   informa de si la reserva legal ha superado el límite, que es el supuesto en el que el precepto ya
   no restringe su destino. El *scope* no separa el exceso en una reserva distinta —la ley no lo
   ordena— ni deja de computarlo en el saldo con el que se compensan pérdidas.

6. **Lo que el texto no dice no se modela.** Ni el art. 274 ni el art. 326 fijan un plazo, una
   mayoría de acuerdo ni un orden de prelación entre la reserva legal y la estatutaria: el módulo
   recibe los saldos ya aprobados por el llamador (ADR 020 §8, que sitúa la dotación del art. 274.1
   como primer eslabón de la cadena del art. 218.3). El art. 274.2 no dice hasta dónde puede bajar la
   reserva legal al compensar pérdidas, de modo que el importe usable se acota por el saldo y por lo
   que falta, sin suelo adicional inventado.
