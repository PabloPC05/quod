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
modo que los importes legales redondean una única vez al céntimo y ningún intermedio monetario se
arrastra entre operaciones (ADR 003 §3.c.2 y §3.d). El importe del techo y el de la reserva exigida se
publican además en `money` con un solo redondeo, para que el llamador vea la cifra legal sin
recalcularla (ADR 020 §5).

Las tres comparaciones que el precepto hace contra un porcentaje del capital —«alcance, al menos, el
veinte por ciento», «mientras no supere el límite indicado» y «alcance el diez por ciento del nuevo
capital»— se evalúan en `decimal` sobre los importes y la fracción del capital, nunca contra el importe
ya redondeado en `money` (ADR 003 §3.a y ADR 020 §5): así el umbral es exacto y no depende de que un
porcentaje con fracción de céntimo redondee a un lado o a otro. Un capital cuyo veinte o diez por
ciento cae entre dos céntimos discrimina las dos lecturas, y el importe publicado en `money` sigue
siendo la cifra legal con su único redondeo. La cuantía de la dotación se mide, en cambio, contra el
importe alcanzable más pequeño que ya cumple el umbral exacto (ADR 038 §1): si el veinte por ciento
redondea a la baja, la distancia al techo es la del importe publicado más un céntimo, para que la
dotación y el booleano hablen del mismo umbral y la obligación de dotar se pueda extinguir.

La `catala-metadata` es la que congeló el Planner en la recongelación del `ADR 030 §8.2` (huella
`c6b11fad8e666e0bc3d07b8e87559ed824557774dc85118cfa12bd23e8eb2b3e`, `docs/wave4_backlog/lsc.json`);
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
  # `legal_reserve_reaches_ceiling` mira la reserva después de la dotación del ejercicio y la
  # comparación se decide en `decimal` contra el veinte por ciento exacto del capital, mientras el
  # importe legal se publica en `money` con un solo redondeo (ADR 030 §3.2 y §3.3).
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
  # reservas disponibles suficientes para ese fin. `available_reserves_required` es el importe que
  # las demás reservas deben cubrir —las pérdidas, con su signo— y `legal_reserve_usable_for_losses`
  # el mínimo del saldo y de lo que falta, en los dos tramos del límite; el techo se compara en
  # `decimal` (ADR 030 §3.3).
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
  # preciso que la reserva legal alcance el diez por ciento del nuevo capital. La condición se
  # decide en `decimal` contra el diez por ciento exacto y el importe exigido se publica en
  # `money` con un solo redondeo (ADR 030 §3.2).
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
  # céntimo (ADR 003 §3.c.2), que es la cifra que el llamador ve publicada en
  # `legal_reserve_ceiling` sin recalcularla (ADR 020 §5).
  definition reserve_ceiling equals share_capital * 20%

  # Art. 274.1 LSC: lo que le falta a la reserva legal para llegar al techo. Se acota en $0 porque
  # una reserva ya situada por encima del veinte por ciento no deja hueco negativo que devolver:
  # sin el suelo, la dotación del ejercicio saldría con signo contrario (ADR 003 §4.1). El techo que
  # mide la distancia es el importe **alcanzable** más pequeño que ya cumple el umbral exacto del
  # precepto (ADR 038 §1): si el veinte por ciento exacto tiene fracción de céntimo y redondea a la
  # baja, el importe publicado se queda un céntimo corto y el techo que mide la distancia es ese
  # importe publicado más un céntimo. Sin ese ajuste, un saldo igual al importe publicado dejaría
  # `legal_reserve_endowment` en $0.00 y `legal_reserve_reaches_ceiling` en `false` a la vez —una
  # obligación de dotar que ninguna entrada puede extinguir—, que es el estado que el ADR 038 §1
  # prohíbe.
  definition reserve_amount_missing_from_ceiling equals
    Money.max of $0,
      ((if (decimal of reserve_ceiling) >= 20% * (decimal of share_capital)
        then reserve_ceiling
        else reserve_ceiling + $0.01) - legal_reserve_balance)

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
  # si necesita seguir dotando en ejercicios siguientes. La comparación se hace en `decimal` contra
  # la fracción del capital, porque `money * decimal` redondea a céntimos antes de comparar y con un
  # capital cuyo veinte por ciento cae entre dos céntimos desplazaría el umbral (ADR 003 §3.a y
  # ADR 020 §5). La suma es exacta —los dos sumandos son importes en céntimos—, de modo que no
  # introduce ningún redondeo (ADR 003 §3.d). La lectura de «después de la dotación» es la que fijó
  # el ADR 030 §3.3: un llamador que quiera el estado anterior a la dotación compara
  # `legal_reserve_balance` con `legal_reserve_ceiling`, que son dos salidas del mismo *scope*.
  definition legal_reserve_reaches_ceiling equals
    (decimal of (legal_reserve_balance + legal_reserve_endowment))
    >= 20% * (decimal of share_capital)
```
```catala
scope LscLegalReserveAvailability:
  # Art. 274.2 LSC, en relación con el 274.1: «el límite indicado» es el veinte por ciento del
  # capital social. Se publica como importe legal del techo con su único redondeo (ADR 020 §5).
  definition reserve_ceiling equals share_capital * 20%

  # Art. 274.2 LSC: «mientras no supere el límite indicado». La restricción de destino alcanza a la
  # reserva legal que todavía no ha superado el veinte por ciento del capital; por encima de ese
  # techo la sociedad tiene un exceso de libre disposición y el precepto ya no lo limita. El
  # booleano publica ese estado y no recorta el importe que después se calcula. La comparación se
  # hace en `decimal` contra la fracción del capital, no contra el techo redondeado, para no
  # desplazar el umbral hasta un céntimo cuando el veinte por ciento tiene fracción de céntimo
  # (ADR 003 §3.a y ADR 020 §5): con un techo que redondea al alza, el saldo igual al importe
  # redondeado sí ha superado ya el límite legal.
  definition legal_reserve_within_ceiling equals
    (decimal of legal_reserve_balance) <= 20% * (decimal of share_capital)

  # Art. 274.2 LSC: «no existan otras reservas disponibles suficientes para este fin». Este fin es
  # la compensación de las pérdidas que el acuerdo manda cubrir, de modo que el importe que las
  # demás reservas deben cubrir es el de las pérdidas, sin más: no es el déficit, que es el
  # `internal available_reserves_shortfall` de más abajo (ADR 030 §3.3). El importe conserva su
  # signo —el art. 274.2 no tiene cláusula de no negatividad— y por eso una pérdida a compensar
  # negativa no se convierte en un requerimiento de reservas (ADR 003 §4.1 y ADR 023 §2).
  definition available_reserves_required equals losses_to_be_offset

  # Art. 274.2 LSC: lo que a las demás reservas disponibles les falta para cubrir las pérdidas. El
  # suelo de $0 marca el hecho legal del precepto —que no existen reservas suficientes—, sin el cual
  # la reserva legal no puede destinarse a la compensación (ADR 003 §4.1).
  definition available_reserves_shortfall equals
    Money.max of $0, (available_reserves_required - available_reserves)

  # Art. 274.2 LSC: la reserva legal compensa pérdidas solo en la medida en que las otras reservas
  # no bastan, y nunca más allá de su propio saldo. El suelo de $0 del saldo se aplica por separado
  # al sumando y antes de acotarlo con lo que falta (ADR 003 §4.1). El importe no depende de que el
  # saldo esté por debajo del techo: por debajo lo es porque el precepto la hace el último recurso
  # —solo entra si las demás reservas no bastan—, y por encima porque la restricción de destino ya
  # no opera y la reserva se aplica como cualquier otra. El tramo lo publica la salida
  # `legal_reserve_within_ceiling` (ADR 030 §3.3).
  definition legal_reserve_usable_for_losses equals
    Money.min of
      (Money.max of $0, legal_reserve_balance),
      available_reserves_shortfall
```
```catala
scope LscLegalReserveAfterCapitalReduction:
  # Art. 326 LSC: «la reserva legal alcance el diez por ciento del nuevo capital». Un solo producto
  # sobre `money`, con un único redondeo al céntimo (ADR 003 §3.c.2), que es la cifra legal que el
  # llamador ve publicada (ADR 020 §5).
  definition required_legal_reserve equals new_share_capital * 10%

  # Art. 326 LSC: el importe que la reserva legal debe alcanzar sobre el capital ya reducido.
  definition legal_reserve_required_after_reduction equals required_legal_reserve

  # Art. 326 LSC: la condición habilitante del reparto, «la reserva legal alcance» ese diez por
  # ciento. La comparación se hace en `decimal` contra la fracción del nuevo capital, porque el
  # importe redondeado desplaza el umbral un céntimo cuando el diez por ciento de la cifra de
  # capital tiene fracción de céntimo (ADR 003 §3.a y ADR 020 §5): con un importe que redondea a la
  # baja, el saldo igual a ese importe todavía no alcanza el diez por ciento exacto, y con un
  # importe que redondea al alza el saldo que queda justo por debajo del redondeo sí lo alcanza.
  definition legal_reserve_condition_met equals
    (decimal of legal_reserve_balance) >= 10% * (decimal of new_share_capital)
```

## Notas de modelado

1. **El techo del veinte por ciento se publica como importe legal y se compara en `decimal`
   (art. 274.1).** El módulo calcula el techo con un solo producto sobre `money` y lo publica en
   `legal_reserve_ceiling` para que el llamador vea la cifra legal con su único redondeo (ADR 020
   §5). La dotación se acota, en cambio, con el importe **alcanzable** más pequeño que ya cumple el
   umbral exacto —el importe publicado si lo cumple y, si redondea a la baja, ese importe más un
   céntimo (ADR 038 §1)—, y el booleano no compara contra el importe redondeado sino contra la
   fracción del capital en `decimal` (ADR 003 §3.a): con un capital cuyo veinte por ciento cae entre
   dos céntimos, la comparación en `money` desplazaría el umbral hasta un céntimo. Las dos reglas
   hablan así del mismo umbral: sin el ajuste de un céntimo, un saldo igual al importe publicado
   dejaría la dotación en `$0.00` y el booleano en `false` a la vez, y esa obligación no se podría
   extinguir con ninguna entrada. Por eso el fichero de tests lleva los casos discriminantes de los
   dos lados del redondeo —capital `$12,345.67`, cuyo veinte por ciento exacto es `$2,469.134` y
   redondea a la baja, y capital `$12,345.68`, cuyo veinte por ciento exacto es `$2,469.136` y
   redondea al alza—, con el saldo justo en el importe redondeado en cada uno. En la microescala el
   mismo criterio decide los casos de capital inferior a cinco céntimos, en los que el porcentaje
   exacto del capital no llega a un céntimo: con `$0.02` el techo publicado es `$0.00` pero el umbral
   exacto es `$0.004`, así que un saldo nulo no alcanza el techo y el importe alcanzable es `$0.01`;
   con `$0.03` el techo publicado es `$0.01` y el umbral exacto `$0.006`, así que un saldo de `$0.01`
   ya supera el límite del art. 274.2.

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
   §4.1). El tope es la distancia al importe alcanzable, no al importe publicado (ADR 038 §1): es la
   diferencia entre una obligación que se extingue al llegar al veinte por ciento y una que no se
   extingue nunca. Queda un caso en que la dotación es nula y el techo no está alcanzado —el diez
   por ciento del beneficio inferior a un céntimo—; no es un estado sin salida, porque lo extingue
   un beneficio mayor del llamador, y el fichero de tests lo conserva con esa lectura.

4. **La reserva legal solo cubre lo que las otras reservas no cubren (art. 274.2).** El precepto no
   autoriza a la reserva legal a sustituir a las demás reservas disponibles: si estas alcanzan para
   la compensación, el importe usable es nulo. `available_reserves_required` publica el importe que
   las demás reservas deben cubrir —las pérdidas, con su signo; no el déficit, que es el `internal
   available_reserves_shortfall`—, y `legal_reserve_usable_for_losses` el tramo que la reserva legal
   aporta: el mínimo entre su saldo y lo que falta. Ese importe no depende de que el saldo esté por
   debajo del techo: por debajo lo es porque el precepto la hace el último recurso, y por encima
   porque la restricción de destino ya no opera y la reserva se aplica como cualquier otra.
   `legal_reserve_within_ceiling` es la salida que dice en qué tramo está (ADR 030 §3.3).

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

7. **La condición del art. 326 se decide en `decimal` sobre el saldo y la fracción del capital.** El
   importe exigido se publica en `money` con un solo redondeo (`legal_reserve_required_after_reduction`,
   ADR 020 §5), pero el booleano `legal_reserve_condition_met` no compara contra ese importe sino
   contra el diez por ciento exacto del nuevo capital (ADR 003 §3.a). La diferencia se ve en las dos
   orillas del redondeo: con un nuevo capital de `$12,345.64` el diez por ciento exacto es `$1,234.564`
   y el importe publicado `$1,234.56`, de modo que un saldo de `$1,234.56` **no** alcanza el diez por
   ciento y la condición no se cumple; con un nuevo capital de `$12,345.65` el diez por ciento exacto
   es `$1,234.565`, el importe publicado `$1,234.57` y un saldo de `$1,234.57` sí lo alcanza. En la
   microescala, un capital de `$0.01` exige una reserva legal de `$0.001`, que no existe en céntimos,
   así que un saldo de `$0.00` no cumple la condición; con el capital en `$0.00` la condición sí se
   cumple con saldo nulo.

8. **`LscLegalReserveAvailability.reserve_ceiling` queda declarado y sin uso directo, con el aviso
   «Unused variable» de `clerk typecheck`.** La spec congelada lo incluye como `internal`, pero la
   comparación del art. 274.2 ya no se hace contra ese importe sino contra la fracción del capital en
   `decimal` (ADR 003 §3.a y ADR 020 §5), de modo que ninguna salida lo consume. El *scope* lo sigue
   definiendo —es el importe legal del techo del veinte por ciento, con su único redondeo— para no
   alterar la interfaz congelada, y el aviso es la consecuencia prevista de la congelación, no un
   descuido: cablearlo a una salida para silenciarlo reintroduciría la comparación en `money` que este
   arreglo elimina. Retirarlo de la interfaz exige que el Planner recongele la `catala-metadata`.
