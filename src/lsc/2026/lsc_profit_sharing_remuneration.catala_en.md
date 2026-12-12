> Module Lsc_profit_sharing_remuneration
> Using Fiscal_types

# W4-LSC-06 — Remuneración de los administradores mediante participación en beneficios y en acciones

Texto literal copiado sin modificar de `sources/lsc_1_2010/2026/BOE-A-2010-10544.md` (Real Decreto
Legislativo 1/2010, de 2 de julio, por el que se aprueba el texto refundido de la Ley de Sociedades
de Capital, texto consolidado fijado en `sources/MANIFEST.json`, commit
`71d07b76177e89a689b272407a8a08ec108cd77c`). Los arts. 218 y 219 figuran en la redacción que les dio
la Ley 31/2014, de 3 de diciembre, y no entre los preceptos con reforma de efectos 1-1-2027 que
enumera `sources/README.md`, así que la del fichero de `2026/` es la vigente durante el ejercicio 2026.

Tres *scope* cubren los dos artículos, con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/lsc.json`, huella
`9f42eb13f494415d4b9d4d2b6dd9e6c34c777b88fc29f8ca6be83cc928f9609a`): `LscDirectorProfitSharingPercentage`
(art. 218.1 y 218.2: el porcentaje de participación que fijan los estatutos y concreta la junta
general, y el tope del diez por ciento de la sociedad de responsabilidad limitada),
`LscDirectorProfitSharingAmount` (art. 218.2 y 218.3: el importe de la participación a partir de los
beneficios repartibles y, en la anónima, del dividendo preferente del cuatro por ciento y de las
atenciones de las reservas legal y estatutaria) y `LscShareBasedDirectorRemuneration` (art. 219: la
retribución en acciones u opciones sobre acciones y su número máximo acordado por la junta general).

```catala-metadata
declaration scope LscDirectorProfitSharingPercentage:
  # Art. 218.1 y 218.2: los estatutos determinan la participación o el porcentaje máximo; en la
  # sociedad de responsabilidad limitada el porcentaje máximo de participación en ningún caso
  # podrá ser superior al diez por ciento de los beneficios repartibles entre los socios.
  input is_limited_liability_company content boolean
  input statutory_maximum_percentage content decimal
  input general_meeting_percentage content decimal
  internal applicable_percentage content decimal
  output percentage_applicable content decimal
  output statutory_maximum_exceeded content boolean

declaration scope LscDirectorProfitSharingAmount:
  # Art. 218.2 y 218.3: la participación se detrae de los beneficios repartibles entre los socios
  # y, en la sociedad anónima, de los beneficios líquidos una vez cubiertas las atenciones de la
  # reserva legal y de la estatutaria y reconocido a los accionistas un dividendo del cuatro por
  # ciento del valor nominal de las acciones o el tipo más alto que los estatutos hayan
  # establecido.
  input is_limited_liability_company content boolean
  input distributable_profit content money
  input percentage_applicable content decimal
  input legal_reserve_endowment content money
  input statutory_reserve_endowment content money
  input nominal_share_value content money
  input statutory_preferential_dividend_percentage content decimal
  internal priority_dividend_percentage content decimal
  internal profit_available_for_sharing content money
  output priority_dividend_amount content money
  output profit_sharing_amount content money

declaration scope LscShareBasedDirectorRemuneration:
  # Art. 219: la entrega de acciones u opciones sobre acciones o la retribución referenciada al
  # valor de las acciones debe preverse expresamente en los estatutos y su aplicación requiere
  # acuerdo de la junta general, con el número máximo de acciones asignable en cada ejercicio.
  input share_based_remuneration_set_in_bylaws content boolean
  input general_meeting_agreement content boolean
  input maximum_shares_agreed content integer
  input shares_assigned_in_the_year content integer
  internal shares_exceeding_agreed_maximum content integer
  output share_based_remuneration_applicable content boolean
  output shares_exceeding_agreement content integer
```

## 1. Texto literal del BOE

###### Artículo 218. Remuneración mediante participación en beneficios.

1\. Cuando el sistema de retribución incluya una participación en los beneficios, los estatutos sociales determinarán concretamente la participación o el porcentaje máximo de la misma. En este último caso, la junta general determinará el porcentaje aplicable dentro del máximo establecido en los estatutos sociales.

2\. En la sociedad de responsabilidad limitada, el porcentaje máximo de participación en ningún caso podrá ser superior al diez por ciento de los beneficios repartibles entre los socios.

3\. En la sociedad anónima, la participación solo podrá ser detraída de los beneficios líquidos y después de estar cubiertas las atenciones de la reserva legal y de la estatutaria y de haberse reconocido a los accionistas un dividendo del cuatro por ciento del valor nominal de las acciones o el tipo más alto que los estatutos hayan establecido.

<small>Se modifica por el art. único.11 de la Ley 31/2014, de 3 de diciembre. [Ref. BOE-A-2014-12589](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12589).</small>

###### Artículo 219. Remuneración vinculada a las acciones de la sociedad.

1\. En la sociedad anónima, cuando el sistema de remuneración de los administradores incluya la entrega de acciones o de opciones sobre acciones, o retribuciones referenciadas al valor de las acciones deberá preverse expresamente en los estatutos sociales y su aplicación requerirá un acuerdo de la junta general de accionistas.

2\. El acuerdo de la junta general de accionistas deberá incluir el número máximo de acciones que se podrán asignar en cada ejercicio a este sistema de remuneración, el precio de ejercicio o el sistema de cálculo del precio de ejercicio de las opciones sobre acciones, el valor de las acciones que, en su caso, se tome como referencia y el plazo de duración del plan.

<small>Se modifica por el art. único.12 de la Ley 31/2014, de 3 de diciembre. [Ref. BOE-A-2014-12589](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12589).</small>

## 2. El porcentaje de participación (art. 218.1 y 218.2)

El art. 218.1 deja dos vías a los estatutos: determinar «concretamente la participación» o fijar «el
porcentaje máximo de la misma». En la segunda, «la junta general determinará el porcentaje aplicable
dentro del máximo establecido en los estatutos sociales». El *scope* recibe las dos magnitudes
(`statutory_maximum_percentage` y `general_meeting_percentage`) y publica el porcentaje aplicable, que
es el que la junta ha determinado y que nunca puede exceder el máximo estatutario: si lo excede, la
consecuencia que el propio precepto impone es quedarse en ese máximo («dentro del máximo»), no anular
el acuerdo.

El art. 218.2 pone encima de la autonomía estatutaria un tope legal para la sociedad de
responsabilidad limitada: el porcentaje máximo de participación «en ningún caso podrá ser superior al
diez por ciento» de los beneficios repartibles entre los socios. Ese «en ningún caso» es lo que
convierte el diez por ciento en un techo indisponible también para el porcentaje aplicable, y por eso
`statutory_maximum_exceeded` publica el hecho de que el máximo estatutario lo supere: la cláusula es
ineficaz en ese exceso y el llamador tiene que conocerlo.

Las dos comparaciones se hacen en `decimal` sobre fracciones en `[0, 1]`, sin convertir a `money`: es
la regla del ADR 003 §3.a, y aquí es además la única lectura posible, porque el porcentaje del art.
218 no es un importe. `10%` es `0.10` y `4%` es `0.04` (`src/core/fiscal_types.catala_en.md` §4).

## 3. El importe de la participación (art. 218.2 y 218.3)

Los dos apartados detraen la participación de bases distintas, y el *scope* las separa:

- **Sociedad de responsabilidad limitada (art. 218.2).** La base es «los beneficios repartibles entre
  los socios», que es el máximo distribuible del art. 273.2 y que el llamador entrega ya calculado en
  `distributable_profit` (W4-LSC-03). El art. 218.2 no impone aquí atenciones previas de reservas ni
  dividendo preferente: se limita a acotar el porcentaje. Por eso en la limitada no se detrae nada
  más, ni siquiera cuando el llamador informe de dotaciones de reservas.
- **Sociedad anónima (art. 218.3).** La participación «solo podrá ser detraída de los beneficios
  líquidos y después de estar cubiertas las atenciones de la reserva legal y de la estatutaria y de
  haberse reconocido a los accionistas un dividendo» del cuatro por ciento del valor nominal «o el
  tipo más alto que los estatutos hayan establecido». La base es, por tanto, los beneficios líquidos
  menos las dos atenciones y menos ese dividendo preferente.

El dividendo preferente es el mayor entre el cuatro por ciento legal y el tipo estatutario
(`priority_dividend_percentage`), y su importe es un solo producto del valor nominal de las acciones
por esa fracción. El contrato de `nominal_share_value` es el valor nominal de las acciones sobre el que
se reconoce el dividendo, ya agregado por el llamador si el reparto se hace título a título; el módulo
no recibe el número de acciones, porque el art. 218.3 fija el dividendo en un porcentaje del valor
nominal y no en un importe por acción. El «tipo más alto» puede ser cero si los estatutos no
establecen ninguno: el suelo legal es el cuatro por ciento, y por eso `Decimal.max` lo impone sin
ninguna rama especial.

`profit_available_for_sharing` es un importe legal —el remanente que el art. 218.3 nombra antes de
detraer la participación— y por eso se declara en `money` y no en `decimal` (ADR 003 §3.c.2). Conserva
su signo: si las atenciones previas superan los beneficios líquidos, el remanente es negativo y se ve
(ADR 023 §2). Lo que no puede ser negativo es la participación: el art. 218.3 la detrae de un
remanente, y una detracción de importe negativo sería una aportación que la ley no prevé, así que
`profit_sharing_amount` se acota en `$0.00` (ADR 003 §4.1).

## 4. La retribución en acciones (art. 219)

El art. 219.1 exige dos requisitos acumulativos para que el sistema de retribución «en acciones u
opciones sobre acciones, o retribuciones referenciadas al valor de las acciones» funcione: previsión
expresa en los estatutos y acuerdo de la junta general de accionistas. `share_based_remuneration_applicable`
publica la concurrencia de los dos hechos, que son datos del llamador.

El art. 219.2 obliga al acuerdo a incluir «el número máximo de acciones que se podrán asignar en cada
ejercicio». El *scope* compara ese máximo con las acciones efectivamente asignadas en el ejercicio:

- `shares_exceeding_agreed_maximum` es el exceso sobre el máximo acordado, con suelo en `0` porque un
  número negativo de acciones no es un exceso (ADR 003 §4.1).
- `shares_exceeding_agreement` es el exceso imputable al acuerdo. Si el sistema no es aplicable —falta
  la previsión estatutaria o falta el acuerdo de la junta— no hay máximo acordado que respetar y todas
  las acciones asignadas en el ejercicio exceden del acuerdo: es la lectura literal de un precepto que
  hace depender «su aplicación» del acuerdo y que no admite asignación alguna sin él. Publicar `0` en
  ese caso escondería una asignación sin cobertura, que es justo lo que el precepto prohíbe.

El art. 219.2 nombra además el precio de ejercicio de las opciones, el valor de las acciones de
referencia y el plazo del plan: son contenido obligatorio del acuerdo, no magnitudes que este módulo
calcule, y su ausencia no cambia el número máximo de acciones. Quedan fuera de alcance (§6).

## 5. Redondeo

Se aplica el ADR 003 sin excepciones nuevas:

1. El porcentaje aplicable y el dividendo preferente se componen en `decimal`, con las comparaciones
   también en `decimal` (ADR 003 §3.a), y se acotan en `[0, 1]` (ADR 003 §3.e.2).
2. El dividendo preferente y la participación son dos productos independientes sobre bases legales
   distintas —el valor nominal de las acciones y el remanente del art. 218.3—, cada uno con un único
   redondeo al céntimo. No hay ningún producto ni división encadenados sobre `money` (§3.c.3).
3. `profit_available_for_sharing` solo usa restas de importes legales, que no redondean nada nuevo.
4. No se trunca ningún tipo: el cuatro por ciento es un tipo legal con dos decimales de porcentaje y
   el tipo estatutario se toma tal como lo entrega el llamador.

## 6. Fuera de alcance

- El cálculo de «los beneficios repartibles entre los socios» del art. 218.2: es el máximo
  distribuible del art. 273.2, que publica `LscDividendDistributionLimit.distributable_profit`
  (W4-LSC-03), y el de «los beneficios líquidos» del art. 218.3, que es el resultado del ejercicio
  una vez dotadas las reservas que el llamador informa.
- La determinación de las atenciones de la reserva legal (art. 274.1, W4-LSC-02) y de la reserva
  estatutaria: entran ya cuantificadas como `legal_reserve_endowment` y `statutory_reserve_endowment`
  (ADR 003 §4.2).
- El contenido del acuerdo del art. 219.2 distinto del número máximo de acciones: precio de ejercicio
  o su sistema de cálculo, valor de las acciones de referencia y plazo del plan.
- El valor de mercado de las acciones entregadas y su retención: el módulo publica si el sistema es
  aplicable y cuántas acciones exceden del acuerdo, no su valoración.
- Las retribuciones referenciadas al valor de las acciones del art. 219.1 que no consistan en entrega
  de acciones u opciones: el precepto las somete al mismo requisito estatutario y de acuerdo, que es
  lo que publica `share_based_remuneration_applicable`.

## 7. Implementación

```catala
scope LscDirectorProfitSharingPercentage:
  # Art. 218.1: «la junta general determinará el porcentaje aplicable dentro del máximo establecido
  # en los estatutos sociales». El porcentaje aplicable es el que concreta la junta y no puede
  # exceder el máximo estatutario; art. 218.2: en la sociedad de responsabilidad limitada ese
  # porcentaje «en ningún caso podrá ser superior al diez por ciento de los beneficios repartibles
  # entre los socios», que es un techo indisponible. Se compone en `decimal` y se acota en `[0, 1]`
  # (ADR 003 §3.a y §3.e.2): `10%` es `0.10` y `100%` es `1.0`.
  definition applicable_percentage equals
    Decimal.max of 0.0,
      (Decimal.min of
        (Decimal.min of general_meeting_percentage, statutory_maximum_percentage),
        (if is_limited_liability_company then 10% else 100%))

  # Art. 218.1: el porcentaje aplicable es el que la junta general ha determinado dentro del máximo,
  # o ese máximo si el acuerdo lo excede.
  definition percentage_applicable equals applicable_percentage

  # Art. 218.2: el máximo estatutario «en ningún caso podrá ser superior al diez por ciento de los
  # beneficios repartibles entre los socios» en la sociedad de responsabilidad limitada. La
  # comparación se hace en `decimal` sobre fracciones (ADR 003 §3.a).
  definition statutory_maximum_exceeded equals
    is_limited_liability_company and statutory_maximum_percentage > 10%

scope LscDirectorProfitSharingAmount:
  # Art. 218.3: «un dividendo del cuatro por ciento del valor nominal de las acciones o el tipo más
  # alto que los estatutos hayan establecido». El cuatro por ciento es el suelo legal y el tipo
  # estatutario se acota en `[0, 1]` (ADR 003 §3.e.2).
  definition priority_dividend_percentage equals
    Decimal.max of 4%, (Decimal.min of statutory_preferential_dividend_percentage, 100%)

  # Art. 218.3: el dividendo preferente se reconoce sobre el valor nominal de las acciones y solo en
  # la sociedad anónima; en la limitada rige el art. 218.2, sin atención previa de dividendo. Un
  # único producto `money * decimal`, con un solo redondeo al céntimo (ADR 003 §3.c.1).
  definition priority_dividend_amount equals
    if is_limited_liability_company then $0.00
    else nominal_share_value * priority_dividend_percentage

  # Art. 218.2: en la sociedad de responsabilidad limitada la participación se detrae de «los
  # beneficios repartibles entre los socios», sin atenciones previas. Art. 218.3: en la anónima se
  # detrae de «los beneficios líquidos» una vez cubiertas las atenciones de la reserva legal y de la
  # estatutaria y reconocido el dividendo preferente. Es el remanente que la ley nombra, así que se
  # declara en `money` (ADR 003 §3.c.2) y conserva su signo (ADR 023 §2).
  definition profit_available_for_sharing equals
    if is_limited_liability_company then distributable_profit
    else distributable_profit - legal_reserve_endowment - statutory_reserve_endowment - priority_dividend_amount

  # Art. 218.2 y 218.3: la participación es el porcentaje aplicable del remanente. Un único producto
  # `money * decimal`, con un solo redondeo al céntimo; el porcentaje viene acotado en `[0, 1]` del
  # scope del art. 218.1 y el suelo `$0` impide que una detracción sea negativa (ADR 003 §4.1).
  definition profit_sharing_amount equals
    Money.max of $0, (profit_available_for_sharing * percentage_applicable)

scope LscShareBasedDirectorRemuneration:
  # Art. 219.1: «deberá preverse expresamente en los estatutos sociales y su aplicación requerirá un
  # acuerdo de la junta general de accionistas». Los dos requisitos son acumulativos.
  definition share_based_remuneration_applicable equals
    share_based_remuneration_set_in_bylaws and general_meeting_agreement

  # Art. 219.2: «el número máximo de acciones que se podrán asignar en cada ejercicio a este sistema
  # de remuneración». El exceso sobre ese máximo, con suelo en `0` porque un número negativo de
  # acciones no es un exceso (ADR 003 §4.1).
  definition shares_exceeding_agreed_maximum equals
    Integer.max of ((shares_assigned_in_the_year - maximum_shares_agreed), 0)

  # Art. 219.1 y 219.2: sin previsión estatutaria o sin acuerdo de la junta no hay máximo acordado
  # que respetar, de modo que todas las acciones asignadas en el ejercicio exceden del acuerdo; con
  # el sistema aplicable, el exceso es el que supera el máximo acordado.
  definition shares_exceeding_agreement equals
    if share_based_remuneration_applicable then shares_exceeding_agreed_maximum
    else Integer.max of (shares_assigned_in_the_year, 0)
```
