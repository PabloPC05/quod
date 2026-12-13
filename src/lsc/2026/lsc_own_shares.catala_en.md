> Module Lsc_own_shares
> Using Fiscal_types

# Real Decreto Legislativo 1/2010 (LSC), artículos 140, 146 y 148 — adquisición de participaciones propias y régimen de la autocartera

*Módulo W4-LSC-07. Modela los supuestos en que la sociedad de responsabilidad limitada puede adquirir sus propias participaciones o las de su sociedad dominante (art. 140), las condiciones y el límite del veinte por ciento de la adquisición por la sociedad anónima (art. 146) y la reserva indisponible del art. 148.c) mientras las participaciones o acciones de la sociedad dominante no se enajenen.*

Texto literal copiado sin modificar de `sources/lsc_1_2010/2026/BOE-A-2010-10544.md` (LSC, BOE-A-2010-10544, commit `71d07b76177e89a689b272407a8a08ec108cd77c`), líneas 1497 a 1511, 1561 a 1579 y 1585 a 1607. Las notas `<small>` de consolidación se copian como viñeta, sin la marca `>` del original, que Catala leería como directiva de módulo.

La `catala-metadata` que sigue es la spec congelada por el Planner (`docs/wave4_backlog/lsc.json`, huella `1013962e8f5fd69c125662a50a2ac31f2e07134d75c33b7ac3afe98f6c37ccc8`) y se transcribe completa y sin cambios.

## Alcance del módulo

- `LscLimitedLiabilityOwnSharesAcquisition` — art. 140: los cuatro supuestos de la letra del apartado 1 en que la sociedad de responsabilidad limitada puede adquirir sus propias participaciones o las de su sociedad dominante, los hechos adicionales que exige la letra d) y la nulidad de pleno derecho de las adquisiciones realizadas fuera de ellos (apartado 2).
- `LscPublicLimitedOwnSharesLimit` — art. 146.1.b), párrafo segundo, y 146.2: el patrimonio neto del precepto, la condición de que no resulte inferior al capital social más las reservas legal o estatutariamente indisponibles y el límite del veinte por ciento del valor nominal.
- `LscOwnSharesAuthorisationDuration` — art. 146.1.a): la duración de la autorización de la junta general, que no puede exceder de cinco años.
- `LscOwnSharesIndisposableReserve` — art. 148.c): la reserva indisponible equivalente al importe de las participaciones o acciones de la sociedad dominante computado en el activo, mientras no se enajenen.

*Párrafos de los artículos 140, 146 y 148 que no se modelan en este ticket:*

- Art. 140.1, la primera parte de la letra a) y el resto de su contenido se recogen como un solo supuesto de la enumeración: el módulo no descompone el patrimonio adquirido a título universal, la adquisición gratuita y la adjudicación judicial, que son hechos del llamador.
- Art. 146.1.a), párrafos segundo y tercero: la autorización de la junta de la sociedad dominante y la finalidad de entrega a trabajadores o administradores son requisitos cuya concurrencia declara el llamador; el *scope* del plazo solo comprueba la duración.
- Art. 146.3 y 146.4: el deber de control de los administradores y la nulidad de la adquisición de acciones parcialmente desembolsadas o con prestaciones accesorias son obligaciones y prohibiciones que se traducen en hechos del llamador, no en un cálculo.
- Art. 148.a), b) y d): la suspensión del voto y de los demás derechos políticos, la atribución proporcional de los derechos económicos, el cómputo de las acciones propias en el capital y el contenido del informe de gestión son consecuencias organizativas y documentales sin magnitud que modelar.

```catala-metadata
declaration enumeration LscOwnSharesAcquisitionCase:
  # Art. 140.1, letras a) a d): casos en que la sociedad de responsabilidad limitada puede
  # adquirir sus propias participaciones o las participaciones o acciones de su sociedad
  # dominante.
  -- UniversalPatrimonyGratuitousTitleOrJudicialAward
  -- CapitalReductionAgreementExecution
  -- AcquisitionUnderArticle109_3
  -- AuthorisedByGeneralMeetingAgainstProfitsOrFreeReserves

declaration scope LscLimitedLiabilityOwnSharesAcquisition:
  # Art. 140.1 y 140.2: fuera de los casos del precepto la adquisición es nula de pleno derecho;
  # la letra d) exige además autorización de la junta, cargo a beneficios o reservas de libre
  # disposición y que la adquisición tenga por objeto participaciones de un socio separado o
  # excluido, afectadas por una cláusula restrictiva de la transmisión o adquiridas mortis causa.
  input acquisition_case content LscOwnSharesAcquisitionCase
  input authorised_by_general_meeting content boolean
  input charged_to_profits_or_freely_disposable_reserves content boolean
  input separated_excluded_or_restricted_shareholding content boolean
  internal case_requirements_met content boolean
  output acquisition_permitted content boolean
  output acquisition_null content boolean

declaration scope LscPublicLimitedOwnSharesLimit:
  # Art. 146.1.b), párrafo segundo, y 146.2: el patrimonio neto, tal como lo define el precepto,
  # no puede resultar inferior al capital social más las reservas legal o estatutariamente
  # indisponibles, y el valor nominal de las acciones propias, sumado al de las que ya posea la
  # sociedad y su grupo, no puede ser superior al veinte por ciento.
  input equity_recognised_in_annual_accounts content money
  input profit_directly_recognised_in_equity content money
  input uncalled_subscribed_capital content money
  input nominal_and_share_premium_recorded_as_liability content money
  input share_capital content money
  input legal_and_statutory_indisposable_reserves content money
  input acquired_own_shares_nominal_value content money
  input prior_own_shares_nominal_value content money
  input group_own_shares_nominal_value content money
  internal own_shares_percentage content decimal
  internal net_assets_condition_met content boolean
  output net_assets_for_acquisition content money
  output own_shares_nominal_limit content money
  output net_assets_condition_met_for_acquisition content boolean
  output own_shares_acquisition_permitted content boolean

declaration scope LscOwnSharesAuthorisationDuration:
  # Art. 146.1.a): la autorización de la junta general debe fijar la duración y esta no podrá
  # exceder de cinco años.
  input authorisation_date content date
  input acquisition_date content date
  output authorisation_end_date content date
  output acquisition_within_authorisation content boolean

declaration scope LscOwnSharesIndisposableReserve:
  # Art. 148.c): se establecerá en el patrimonio neto una reserva indisponible equivalente al
  # importe de las participaciones o acciones de la sociedad dominante computado en el activo,
  # que se mantiene en tanto no sean enajenadas.
  input parent_shares_amount_in_assets content money
  input shares_still_held content boolean
  output indisposable_reserve_amount content money
```

## 1. Adquisiciones derivativas permitidas en la sociedad de responsabilidad limitada (art. 140)

###### Artículo 140. Adquisiciones derivativas permitidas.

1\. La sociedad de responsabilidad limitada sólo podrá adquirir sus propias participaciones, o participaciones o acciones de su sociedad dominante, en los siguientes casos:

a) Cuando formen parte de un patrimonio adquirido a título universal, o sean adquiridas a título gratuito, o como consecuencia de una adjudicación judicial para satisfacer un crédito de la sociedad contra el titular de las mismas.

b) Cuando las participaciones propias se adquieran en ejecución de un acuerdo de reducción del capital adoptado por la junta general.

c) Cuando las participaciones propias se adquieran en el caso previsto en el artículo 109.3.

d) Cuando la adquisición haya sido autorizada por la junta general, se efectúe con cargo a beneficios o reservas de libre disposición y tenga por objeto participaciones de un socio separado o excluido de la sociedad, participaciones que se adquieran como consecuencia de la aplicación de una cláusula restrictiva de la transmisión de las mismas, o participaciones transmitidas mortis causa.

2\. Las adquisiciones realizadas fuera de estos casos serán nulas de pleno derecho.

- <small>Redactado el apartado 1 conforme a la corrección de errores publicada en BOE núm. 210, de 30 de agosto de 2010. [Ref. BOE-A-2010-13539](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-13539)</small>

- **Modelado.** `LscLimitedLiabilityOwnSharesAcquisition` recibe el supuesto de la enumeración `LscOwnSharesAcquisitionCase` y, para la letra d), tres hechos del llamador: la autorización de la junta general, el cargo a beneficios o reservas de libre disposición y la condición de la participación adquirida (socio separado o excluido, cláusula restrictiva de la transmisión o adquisición mortis causa). Las letras a), b) y c) no añaden condición alguna: el supuesto probado basta.
- **Art. 140.2.** La nulidad no es un cálculo: es la negación de la permisión, y por eso `acquisition_null` es el complemento exacto de `acquisition_permitted`. No hay aquí conflicto de definiciones que esconder y el módulo no encadena excepciones: la enumeración y los hechos de la letra d) se resuelven en una sola condición (`case_requirements_met`).

```catala
scope LscLimitedLiabilityOwnSharesAcquisition:
  # Contrato del llamador (art. 140.1, letras a) a d)): el supuesto concreto en que se
  # pretende la adquisición, con los constructores de la enumeración del ticket.
  # -- acquisition_case: supuesto de los cuatro del apartado 1.
  # Contrato del llamador (art. 140.1.d)): «la adquisición haya sido autorizada por la junta
  # general».
  # -- authorised_by_general_meeting: hay acuerdo de la junta que autoriza la adquisición.
  # Contrato del llamador (art. 140.1.d)): «se efectúe con cargo a beneficios o reservas de
  # libre disposición».
  # -- charged_to_profits_or_freely_disposable_reserves: hay beneficio o reserva de libre
  #    disposición que soporte el cargo.
  # Contrato del llamador (art. 140.1.d)): «tenga por objeto participaciones de un socio
  # separado o excluido de la sociedad, participaciones que se adquieran como consecuencia de la
  # aplicación de una cláusula restrictiva de la transmisión de las mismas, o participaciones
  # transmitidas mortis causa».
  # -- separated_excluded_or_restricted_shareholding: la participación adquirida es de un socio
  #    separado o excluido, está afectada por una cláusula restrictiva de la transmisión o se
  #    adquirió mortis causa.

  # Art. 140.1: las letras a), b) y c) se agotan en el supuesto; la letra d) exige además los
  # tres hechos que el precepto enumera, que se acumulan con `and`.
  definition case_requirements_met equals
    match acquisition_case with pattern
    -- UniversalPatrimonyGratuitousTitleOrJudicialAward: true
    -- CapitalReductionAgreementExecution: true
    -- AcquisitionUnderArticle109_3: true
    -- AuthorisedByGeneralMeetingAgainstProfitsOrFreeReserves: authorised_by_general_meeting and charged_to_profits_or_freely_disposable_reserves and separated_excluded_or_restricted_shareholding

  # Art. 140.1: la adquisición está permitida cuando concurre el supuesto con sus requisitos.
  definition acquisition_permitted equals case_requirements_met

  # Art. 140.2: «Las adquisiciones realizadas fuera de estos casos serán nulas de pleno
  # derecho». El complemento de la permisión es la nulidad, sin margen intermedio.
  definition acquisition_null equals not (case_requirements_met)
```

## 2. Adquisiciones derivativas condicionadas en la sociedad anónima (art. 146)

###### Artículo 146. Adquisiciones derivativas condicionadas.

1\. La sociedad anónima también podrá adquirir sus propias acciones y las participaciones creadas o las acciones emitidas por su sociedad dominante, cuando concurran las siguientes condiciones:

a) Que la adquisición haya sido autorizada mediante acuerdo de la junta general, que deberá establecer las modalidades de la adquisición, el número máximo de participaciones o de acciones a adquirir, el contravalor mínimo y máximo cuando la adquisición sea onerosa, y la duración de la autorización, que no podrá exceder de cinco años.

Cuando la adquisición tenga por objeto participaciones o acciones de la sociedad dominante, la autorización deberá proceder también de la junta general de esta sociedad.

Cuando la adquisición tenga por objeto acciones que hayan de ser entregadas directamente a los trabajadores o administradores de la sociedad, o como consecuencia del ejercicio de derechos de opción de que aquéllos sean titulares, el acuerdo de la junta deberá expresar que la autorización se concede con esta finalidad.

b) Que la adquisición, comprendidas las acciones que la sociedad o persona que actuase en nombre propio pero por cuenta de aquélla hubiese adquirido con anterioridad y tuviese en cartera, no produzca el efecto de que el patrimonio neto resulte inferior al importe del capital social más las reservas legal o estatutariamente indisponibles.

A estos efectos, se considerará patrimonio neto el importe que se califique como tal conforme a los criterios para confeccionar las cuentas anuales, minorado en el importe de los beneficios imputados directamente al mismo, e incrementado en el importe del capital social suscrito no exigido, así como en el importe del nominal y de las primas de emisión del capital social suscrito que esté registrado contablemente como pasivo.

2\. El valor nominal de las acciones adquiridas directa o indirectamente, sumándose al de las que ya posean la sociedad adquirente y sus filiales, y, en su caso, la sociedad dominante y sus filiales, no podrá ser superior al veinte por ciento.

3\. Los administradores deberán controlar especialmente que, en el momento de cualquier adquisición autorizada, se respeten las condiciones establecidas en este artículo.

4\. Será nula la adquisición por la sociedad de acciones propias parcialmente desembolsadas, salvo que la adquisición sea a título gratuito, y de las que lleven aparejada la obligación de realizar prestaciones accesorias.

- **Modelado.** El patrimonio neto no entra ya calculado: el párrafo segundo del art. 146.1.b) lo define con una minoración (los beneficios imputados directamente) y dos incrementos (el capital social suscrito no exigido y el nominal y las primas de emisión registrados como pasivo), y el *scope* los aplica. Las cuatro magnitudes son importes legales que aporta el llamador, de modo que la cadena es una suma de `money` sin producto ni división: **no hay redondeo intermedio que corregir** (ADR 003 §3.c.2 y §3.d).
- **Art. 146.1.b), segundo inciso.** «No produzca el efecto de que el patrimonio neto resulte inferior al importe del capital social más las reservas legal o estatutariamente indisponibles»: la condición se cumple con patrimonio neto **igual o superior** a esa suma, porque el precepto rechaza solo el resultado inferior. El umbral `$0` es la diferencia nula entre patrimonio neto y la suma, y se prueba en `$0.00`, `-$0.01` y `$0.01`.
- **Ningún importe se acota en `$0`.** El patrimonio neto es una base contable: un importe negativo conserva su signo, y el módulo lo publica con él (ADR 023 §2 y ADR 003 §4.1, que limita el suelo a las deducciones en cuota). Acotarlo escondería al llamador un patrimonio neto negativo.
- **Art. 146.2 con el capital como base.** «El valor nominal de las acciones adquiridas directa o indirectamente, sumándose al de las que ya posean la sociedad adquirente y sus filiales, y, en su caso, la sociedad dominante y sus filiales, no podrá ser superior al veinte por ciento»: la fracción se compone y se compara en `decimal` (ADR 003 §3.a), y la condición exige además un capital social positivo, porque el veinte por ciento se mide sobre el capital y sin capital no hay porcentaje que comparar. El veinte por ciento de un capital de `$0.00` es `$0.00`, de modo que un nominal agregado positivo lo supera y la adquisición no cabe. El límite del veinte por ciento se publica en `money` porque es un importe legal, y se obtiene con un solo producto y una sola conversión (ADR 003 §3.d).
- **La fracción del ticket no puede convertir el incumplimiento en permiso.** La spec congelada declara `internal own_shares_percentage content decimal`, de modo que con capital nulo —donde el cociente no existe— no se puede devolver `Absent` (ADR 003 §3.e.4). La fracción se acota en `[0, 1]` (ADR 003 §3.e.2) y se entrega como `0.0` cuando el capital no es positivo, pero la condición del art. 146.2 pide un capital positivo, así que ese `0.0` —ausencia de cociente, no una fracción nula— nunca decide y no fabrica un permiso (ADR 003 §3.e.4 y §4.4). Sin el requisito, un capital de `$0.00` con un nominal agregado de `$10,000.00` daría por cumplido el art. 146.2; así no lo da.

```catala
scope LscPublicLimitedOwnSharesLimit:
  # Contrato del llamador (art. 146.1.b), párrafo segundo): «el importe que se califique como
  # tal conforme a los criterios para confeccionar las cuentas anuales».
  # -- equity_recognised_in_annual_accounts: patrimonio neto contable del llamador.
  # Contrato del llamador (art. 146.1.b), párrafo segundo): «minorado en el importe de los
  # beneficios imputados directamente al mismo».
  # -- profit_directly_recognised_in_equity: beneficios imputados directamente al patrimonio
  #    neto, que se minoran.
  # Contrato del llamador (art. 146.1.b), párrafo segundo): «incrementado en el importe del
  # capital social suscrito no exigido».
  # -- uncalled_subscribed_capital: capital social suscrito y no exigido.
  # Contrato del llamador (art. 146.1.b), párrafo segundo): «así como en el importe del nominal y
  # de las primas de emisión del capital social suscrito que esté registrado contablemente como
  # pasivo».
  # -- nominal_and_share_premium_recorded_as_liability: nominal y primas de emisión registrados
  #    como pasivo.
  # Contrato del llamador (art. 146.1.b) y 146.2): cifra de capital social.
  # -- share_capital: capital social.
  # Contrato del llamador (art. 146.1.b)): «las reservas legal o estatutariamente
  # indisponibles».
  # -- legal_and_statutory_indisposable_reserves: reservas legal o estatutariamente
  #    indisponibles.
  # Contrato del llamador (art. 146.2): «el valor nominal de las acciones adquiridas».
  # -- acquired_own_shares_nominal_value: nominal de las acciones o participaciones que se
  #    pretende adquirir.
  # Contrato del llamador (art. 146.2): «las que ya posean la sociedad adquirente y sus filiales».
  # -- prior_own_shares_nominal_value: nominal de las propias que ya posee la sociedad y sus
  #    filiales.
  # Contrato del llamador (art. 146.2): «y, en su caso, la sociedad dominante y sus filiales».
  # -- group_own_shares_nominal_value: nominal de las que poseen la sociedad dominante y sus
  #    filiales.

  # Art. 146.1.b), párrafo segundo: la definición legal del patrimonio neto, una minoración y dos
  # incrementos sobre importes legales. Ni un importe ni el resultado se acotan en `$0`: la base
  # conserva su signo (ADR 023 §2 y ADR 003 §4.1).
  definition net_assets_for_acquisition equals
    equity_recognised_in_annual_accounts
      - profit_directly_recognised_in_equity
      + uncalled_subscribed_capital
      + nominal_and_share_premium_recorded_as_liability

  # Art. 146.1.b): «no produzca el efecto de que el patrimonio neto resulte inferior al importe
  # del capital social más las reservas legal o estatutariamente indisponibles». El precepto
  # prohíbe el resultado inferior, de modo que la igualdad cumple la condición.
  definition net_assets_condition_met equals
    net_assets_for_acquisition >= (share_capital + legal_and_statutory_indisposable_reserves)

  # Art. 146.2: «no podrá ser superior al veinte por ciento» del capital. El importe es un
  # límite legal y se obtiene con un solo producto sobre `decimal` y una sola conversión a
  # `money` (ADR 003 §3.d).
  definition own_shares_nominal_limit equals
    $1.00 * (0.2 * (decimal of share_capital))

  # Art. 146.2: la fracción informativa que representa el nominal adquirido, más el ya poseído
  # por la sociedad y su grupo, sobre el capital social. Se compone en `decimal` y se acota en
  # `[0, 1]` (ADR 003 §3.e.2). Con capital no positivo el cociente no existe y no se divide por
  # cero: el `0.0` es la ausencia de fracción, no una fracción nula, y la condición del art. 146.2
  # no lo toma por cumplimiento (ADR 003 §3.e.4 y §4.4).
  definition own_shares_percentage equals
    if share_capital <= $0 then 0.0
    else
      Decimal.max of
        (0.0, Decimal.min of
                (1.0, (decimal of (acquired_own_shares_nominal_value + prior_own_shares_nominal_value + group_own_shares_nominal_value)) / (decimal of share_capital)))

  # Art. 146.1.b): la condición del patrimonio neto que publica el *scope* es la del precepto.
  definition net_assets_condition_met_for_acquisition equals net_assets_condition_met

  # Arts. 146.1.b) y 146.2: la adquisición cabe cuando se cumplen las dos condiciones que el
  # ticket modela. La del art. 146.2 —«no podrá ser superior al veinte por ciento»— se mide sobre
  # el capital social, de modo que con un capital no positivo solo se cumple si no hay nominal
  # alguno que adquirir: el veinte por ciento de un capital de `$0.00` es `$0.00` y cualquier
  # nominal agregado positivo lo supera. Sin esa comprobación la fracción informativa, que con
  # capital nulo vale `0.0` por ausencia de cociente (ADR 003 §3.e.4), convertiría el
  # incumplimiento en permiso (ADR 003 §3.a y §4.4).
  definition own_shares_acquisition_permitted equals
    net_assets_condition_met
      and (share_capital > $0 or (acquired_own_shares_nominal_value + prior_own_shares_nominal_value + group_own_shares_nominal_value) <= $0)
      and own_shares_percentage <= 0.2
```

## 3. Duración de la autorización de la junta general (art. 146.1.a)

- **Texto aplicable.** La letra a) del apartado 1 del art. 146, transcrita en el apartado anterior, es la que fija el plazo: la autorización de la junta general debe establecer la duración y esta no puede exceder de cinco años. Las demás menciones de la letra (modalidades, número máximo, contravalor mínimo y máximo) son extremos del acuerdo que el llamador declara y este *scope* no comprueba.
- **Modelado.** El art. 146.1.a) fija el término máximo de la autorización en cinco años. El vencimiento se calcula con `Date.add_round_down` y no con una suma de años del calendario (ADR 003 §2.2): si el día equivalente no existe en el año de vencimiento, el plazo vence el último día de ese mes, que es el criterio del art. 5.1 del Código Civil ya fijado en el ADR 001.
- **Los dos extremos del intervalo.** La autorización nace con el acuerdo de la junta y muere, como muy tarde, a los cinco años: una adquisición anterior al acuerdo no está autorizada por él (el art. 146.1.a) exige que la adquisición «haya sido autorizada mediante acuerdo de la junta general») y una posterior al vencimiento queda fuera del plazo. `acquisition_within_authorisation` comprueba el intervalo cerrado entre las dos fechas.

```catala
scope LscOwnSharesAuthorisationDuration:
  # Contrato del llamador (art. 146.1.a)): fecha del acuerdo de la junta general que autoriza la
  # adquisición.
  # -- authorisation_date: fecha del acuerdo de autorización.
  # Contrato del llamador (art. 146.1.a)): fecha de la adquisición proyectada.
  # -- acquisition_date: fecha en que se pretende adquirir.

  # Art. 146.1.a): «la duración de la autorización, que no podrá exceder de cinco años». El
  # vencimiento se redondea al último día del mes cuando el día equivalente no existe
  # (ADR 003 §2.2 y ADR 001, art. 5.1 del Código Civil).
  definition authorisation_end_date equals
    Date.add_round_down of authorisation_date, 5 year

  # Art. 146.1.a): la adquisición está dentro de la autorización si no es anterior al acuerdo que
  # la autoriza ni posterior a su vencimiento.
  definition acquisition_within_authorisation equals
    acquisition_date >= authorisation_date and acquisition_date <= authorisation_end_date
```

## 4. Régimen de las acciones propias y de la reserva por las participaciones de la sociedad dominante (art. 148)

###### Artículo 148. Régimen de las acciones propias y de las participaciones o acciones de la sociedad dominante.

Cuando una sociedad hubiere adquirido acciones propias o participaciones o acciones de su sociedad dominante se aplicarán las siguientes normas:

a) Quedará en suspenso el ejercicio del derecho de voto y de los demás derechos políticos incorporados a las acciones propias y a las participaciones o acciones de la sociedad dominante.

Los derechos económicos inherentes a las acciones propias, excepción hecha del derecho a la asignación gratuita de nuevas acciones, serán atribuidos proporcionalmente al resto de las acciones.

b) Las acciones propias se computarán en el capital a efectos de calcular las cuotas necesarias para la constitución y adopción de acuerdos en la junta.

c) Se establecerá en el patrimonio neto una reserva indisponible equivalente al importe de las participaciones o acciones de la sociedad dominante computado en el activo. Esta reserva deberá mantenerse en tanto las participaciones o acciones no sean enajenadas.

d) El informe de gestión de la sociedad adquirente y, en su caso, el de la sociedad dominante, deberán mencionar como mínimo:

1.º Los motivos de las adquisiciones y enajenaciones realizadas durante el ejercicio.

2.º El número y valor nominal de las participaciones o acciones adquiridas y enajenadas durante el ejercicio y la fracción del capital social que representan.

3.º En caso de adquisición o enajenación a título oneroso, la contraprestación por las participaciones o acciones.

4.º El número y valor nominal del total de las participaciones o acciones adquiridas y conservadas en cartera por la propia sociedad o por persona interpuesta y la fracción del capital social que representan.

#### Sección 3.ª Aceptación en garantía y asistencia financiera en la sociedad anónima

- **Modelado.** La reserva es exactamente «el importe de las participaciones o acciones de la sociedad dominante computado en el activo»: no hay producto ni división que redondear (ADR 003 §3.c.2), y el importe conserva su signo porque es un componente del patrimonio neto y no una deducción en cuota (ADR 023 §2 y ADR 003 §4.1).
- **Art. 148.c), segundo inciso.** «Esta reserva deberá mantenerse en tanto las participaciones o acciones no sean enajenadas»: la enajenación extingue la reserva, y por eso el *scope* la deja en `$0` cuando el llamador declara que ya no se poseen.
- **Art. 148.a) y b), fuera del ticket.** La suspensión del voto y de los derechos políticos, la atribución de los derechos económicos al resto de las acciones y el cómputo de las acciones propias en el capital no producen un importe y no se publican aquí.

```catala
scope LscOwnSharesIndisposableReserve:
  # Contrato del llamador (art. 148.c)): «el importe de las participaciones o acciones de la
  # sociedad dominante computado en el activo».
  # -- parent_shares_amount_in_assets: importe computado en el activo.
  # Contrato del llamador (art. 148.c)): la reserva «deberá mantenerse en tanto las
  # participaciones o acciones no sean enajenadas».
  # -- shares_still_held: la sociedad sigue siendo titular de las participaciones o acciones.

  # Art. 148.c): la reserva indisponible es el importe computado en el activo mientras no se
  # enajenen las participaciones o acciones; enajenadas, no hay reserva que mantener.
  definition indisposable_reserve_amount equals
    if shares_still_held then parent_shares_amount_in_assets else $0
```
