> Using Lsc_own_shares

# Tests (Oracle) — W4-LSC-07 Autocartera: supuestos de la sociedad limitada, límite del veinte por
# ciento, plazo de la autorización y reserva indisponible

Oracle ciego del ticket `W4-LSC-07` (arts. 140, 146 y 148 de la Ley de Sociedades de Capital,
texto refundido aprobado por el Real Decreto Legislativo 1/2010, de 2 de julio). Los valores
esperados de este fichero están deducidos **a mano** del texto legal fijado, con la aritmética
escrita junto a cada caso, y no proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2). Si un
caso falla, el hallazgo es que el módulo o la spec están mal: se escala con el cierre JSON, no se
ajusta el caso.

Texto fijado: `sources/lsc_1_2010/2026/BOE-A-2010-10544.md` (BOE-A-2010-10544, commit
71d07b76177e89a689b272407a8a08ec108cd77c) [LSC_1_2010]. La interfaz que se prueba es la
`catala-metadata` congelada en `docs/wave4_backlog/lsc.json`, con huella
`1013962e8f5fd69c125662a50a2ac31f2e07134d75c33b7ac3afe98f6c37ccc8`.

## 0. Convenciones que fijan los valores esperados

- **«No podrá ser superior al veinte por ciento» es `<= 20 %` y se compara en `decimal`**
  (ADR 003 §1.1, fila «no supere U», y §3.a). El valor exactamente igual al veinte por ciento está
  dentro; un céntimo por encima está fuera. La comparación se hace sobre la fracción
  `(adquiridas + previas + del grupo) / capital`, no sobre el importe ya redondeado a `money`: en el
  caso §2.10 los dos caminos dan resultados distintos y el texto legal decide por el porcentaje.
- **«No produzca el efecto de que el patrimonio neto resulte inferior al importe del capital social
  más las reservas legal o estatutariamente indisponibles» es `>=`** (ADR 003 §1.1, fila «igual o
  superior a U»). La igualdad exacta **cumple** la condición del art. 146.1.b): la adquisición no
  deja el patrimonio neto por debajo del mínimo, y el precepto prohíbe el defecto, no la igualdad.
- **El patrimonio neto del art. 146.1.b), párrafo segundo, tiene una sola composición y es
  exacta al céntimo**, sin producto ni división que redondear (ADR 003 §3.b):
  `patrimonio neto = patrimonio neto contable − beneficios imputados directamente a él
  + capital social suscrito no exigido + nominal y primas de emisión registrados como pasivo`.
  Los cuatro sumandos conservan su signo (ADR 023 §2): un beneficio imputado directo negativo
  **incrementa** el patrimonio neto del precepto y un patrimonio neto contable negativo **no** se
  acota a `$0`, porque el art. 146.1.b) no acota ningún término.
- **El límite del art. 146.2 es un solo producto** `capital × 20 %` sobre `money`, con un redondeo
  al céntimo (ADR 003 §3.c.1). Con `capital = $1,000.03` da `$200.006`, que redondea a `$200.01`.
- **Los cinco años del art. 146.1.a) se computan con `Date.add_round_down` desde la fecha de la
  autorización** (ADR 020 §6 y ADR 003 §2.2), y la adquisición está dentro de la autorización cuando
  su fecha no es posterior al vencimiento ni anterior al acuerdo que la autoriza.
- **La reserva del art. 148.c) es el importe computado en el activo, sin operación alguna**: se
  mantiene mientras las participaciones o acciones no se enajenen (ADR 020 §11) y vale `$0.00` una
  vez enajenadas.
- **Suelo `$0` en cuota y en sumandos de base, no en bases negativas** (ADR 003 §4.1 y ADR 023 §2):
  ninguno de los cuatro *scopes* de este ticket es una deducción en cuota, así que el único `$0`
  legal es el del importe nulo del art. 148.c) y el de la holgura nula del art. 146.1.b).

## 1. Texto fijado, copiado literalmente de `sources/`

### Artículo 140 LSC — `sources/lsc_1_2010/2026/BOE-A-2010-10544.md:1497-1512`

```text
###### Artículo 140. Adquisiciones derivativas permitidas.

1\. La sociedad de responsabilidad limitada sólo podrá adquirir sus propias participaciones, o participaciones o acciones de su sociedad dominante, en los siguientes casos:

a) Cuando formen parte de un patrimonio adquirido a título universal, o sean adquiridas a título gratuito, o como consecuencia de una adjudicación judicial para satisfacer un crédito de la sociedad contra el titular de las mismas.

b) Cuando las participaciones propias se adquieran en ejecución de un acuerdo de reducción del capital adoptado por la junta general.

c) Cuando las participaciones propias se adquieran en el caso previsto en el artículo 109.3.

d) Cuando la adquisición haya sido autorizada por la junta general, se efectúe con cargo a beneficios o reservas de libre disposición y tenga por objeto participaciones de un socio separado o excluido de la sociedad, participaciones que se adquieran como consecuencia de la aplicación de una cláusula restrictiva de la transmisión de las mismas, o participaciones transmitidas mortis causa.

2\. Las adquisiciones realizadas fuera de estos casos serán nulas de pleno derecho.

<small>Redactado el apartado 1 conforme a la corrección de errores publicada en BOE núm. 210, de 30 de agosto de 2010. [Ref. BOE-A-2010-13539](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-13539)</small>

```

### Artículo 146 LSC — `sources/lsc_1_2010/2026/BOE-A-2010-10544.md:1561-1580`

```text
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

```

### Artículo 148 LSC — `sources/lsc_1_2010/2026/BOE-A-2010-10544.md:1585-1608`

```text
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
```

## 2. `LscLimitedLiabilityOwnSharesAcquisition` — los cuatro supuestos del art. 140.1 y la nulidad del 140.2

El art. 140.1 abre la adquisición en cuatro casos cerrados. Las letras a), b) y c) **no** llevan
condición añadida: cumplido el supuesto, la adquisición está permitida y los tres hechos de la letra
d) son irrelevantes. La letra d) exige los tres hechos a la vez —autorización de la junta general,
cargo a beneficios o reservas de libre disposición y objeto limitado a las participaciones que
describe—, de modo que basta que falle uno para que el supuesto no se cumpla. Y el art. 140.2 es una
consecuencia, no una segunda regla: `acquisition_null` es exactamente la negación de
`acquisition_permitted`, «las adquisiciones realizadas fuera de estos casos serán nulas de pleno
derecho».

```catala
#[test]
declaration scope Test_Lsc_Llc_Case_Universal_Patrimony_Ignores_Letter_D_Facts:
  output result scope Lsc_own_shares.LscLimitedLiabilityOwnSharesAcquisition

scope Test_Lsc_Llc_Case_Universal_Patrimony_Ignores_Letter_D_Facts:
  # acquisition_case: patrimonio adquirido a título universal, a título gratuito o por adjudicación
  # judicial para satisfacer un crédito de la sociedad (art. 140.1.a). Los tres hechos de la letra
  # d) se dejan en false a propósito: la letra a) no los exige.
  definition result.acquisition_case equals UniversalPatrimonyGratuitousTitleOrJudicialAward
  definition result.authorised_by_general_meeting equals false
  definition result.charged_to_profits_or_freely_disposable_reserves equals false
  definition result.separated_excluded_or_restricted_shareholding equals false
  assertion result.acquisition_permitted = true
  assertion result.acquisition_null = false
```

```catala
#[test]
declaration scope Test_Lsc_Llc_Case_Capital_Reduction_Ignores_Letter_D_Facts:
  output result scope Lsc_own_shares.LscLimitedLiabilityOwnSharesAcquisition

scope Test_Lsc_Llc_Case_Capital_Reduction_Ignores_Letter_D_Facts:
  # acquisition_case: ejecución de un acuerdo de reducción de capital adoptado por la junta general
  # (art. 140.1.b). Sin condiciones añadidas en la letra, los hechos de la d) son irrelevantes.
  definition result.acquisition_case equals CapitalReductionAgreementExecution
  definition result.authorised_by_general_meeting equals false
  definition result.charged_to_profits_or_freely_disposable_reserves equals false
  definition result.separated_excluded_or_restricted_shareholding equals false
  assertion result.acquisition_permitted = true
  assertion result.acquisition_null = false
```

```catala
#[test]
declaration scope Test_Lsc_Llc_Case_Article_109_3_Ignores_Letter_D_Facts:
  output result scope Lsc_own_shares.LscLimitedLiabilityOwnSharesAcquisition

scope Test_Lsc_Llc_Case_Article_109_3_Ignores_Letter_D_Facts:
  # acquisition_case: el supuesto del art. 109.3 (art. 140.1.c), que remite a otro precepto y no
  # añade condiciones propias. Los hechos de la letra d) siguen en false.
  definition result.acquisition_case equals AcquisitionUnderArticle109_3
  definition result.authorised_by_general_meeting equals false
  definition result.charged_to_profits_or_freely_disposable_reserves equals false
  definition result.separated_excluded_or_restricted_shareholding equals false
  assertion result.acquisition_permitted = true
  assertion result.acquisition_null = false
```

```catala
#[test]
declaration scope Test_Lsc_Llc_Case_Letter_D_All_Three_Facts_Met:
  output result scope Lsc_own_shares.LscLimitedLiabilityOwnSharesAcquisition

scope Test_Lsc_Llc_Case_Letter_D_All_Three_Facts_Met:
  # acquisition_case: letra d) del art. 140.1. Con los tres hechos concurrentes —autorización de la
  # junta general, cargo a beneficios o reservas de libre disposición y objeto limitado a las
  # participaciones del socio separado o excluido, restringidas o adquiridas mortis causa— la
  # adquisición está permitida.
  definition result.acquisition_case equals AuthorisedByGeneralMeetingAgainstProfitsOrFreeReserves
  definition result.authorised_by_general_meeting equals true
  definition result.charged_to_profits_or_freely_disposable_reserves equals true
  definition result.separated_excluded_or_restricted_shareholding equals true
  assertion result.acquisition_permitted = true
  assertion result.acquisition_null = false
```

```catala
#[test]
declaration scope Test_Lsc_Llc_Letter_D_Without_General_Meeting_Authorisation:
  output result scope Lsc_own_shares.LscLimitedLiabilityOwnSharesAcquisition

scope Test_Lsc_Llc_Letter_D_Without_General_Meeting_Authorisation:
  # acquisition_case: letra d) con el primer hecho en false. «Cuando la adquisición haya sido
  # autorizada por la junta general» es copulativo: sin autorización el supuesto no se cumple y cae
  # en el art. 140.2, nulo de pleno derecho.
  definition result.acquisition_case equals AuthorisedByGeneralMeetingAgainstProfitsOrFreeReserves
  definition result.authorised_by_general_meeting equals false
  definition result.charged_to_profits_or_freely_disposable_reserves equals true
  definition result.separated_excluded_or_restricted_shareholding equals true
  assertion result.acquisition_permitted = false
  assertion result.acquisition_null = true
```

```catala
#[test]
declaration scope Test_Lsc_Llc_Letter_D_Without_Free_Reserves_Charge:
  output result scope Lsc_own_shares.LscLimitedLiabilityOwnSharesAcquisition

scope Test_Lsc_Llc_Letter_D_Without_Free_Reserves_Charge:
  # acquisition_case: letra d) con el segundo hecho en false. «Se efectúe con cargo a beneficios o
  # reservas de libre disposición» es condición de la propia letra: una adquisición con cargo a
  # reservas indisponibles no cabe y el art. 140.2 la declara nula.
  definition result.acquisition_case equals AuthorisedByGeneralMeetingAgainstProfitsOrFreeReserves
  definition result.authorised_by_general_meeting equals true
  definition result.charged_to_profits_or_freely_disposable_reserves equals false
  definition result.separated_excluded_or_restricted_shareholding equals true
  assertion result.acquisition_permitted = false
  assertion result.acquisition_null = true
```

```catala
#[test]
declaration scope Test_Lsc_Llc_Letter_D_Outside_Its_Object:
  output result scope Lsc_own_shares.LscLimitedLiabilityOwnSharesAcquisition

scope Test_Lsc_Llc_Letter_D_Outside_Its_Object:
  # acquisition_case: letra d) con el tercer hecho en false. El objeto de la letra está tasado
  # —participaciones de un socio separado o excluido, afectadas por una cláusula restrictiva de la
  # transmisión o transmitidas mortis causa—: una adquisición de cualquier otro socio no encaja.
  definition result.acquisition_case equals AuthorisedByGeneralMeetingAgainstProfitsOrFreeReserves
  definition result.authorised_by_general_meeting equals true
  definition result.charged_to_profits_or_freely_disposable_reserves equals true
  definition result.separated_excluded_or_restricted_shareholding equals false
  assertion result.acquisition_permitted = false
  assertion result.acquisition_null = true
```

```catala
#[test]
declaration scope Test_Lsc_Llc_Letter_D_Asserted_With_No_Fact:
  output result scope Lsc_own_shares.LscLimitedLiabilityOwnSharesAcquisition

scope Test_Lsc_Llc_Letter_D_Asserted_With_No_Fact:
  # acquisition_case: letra d) invocada sin ninguno de sus tres hechos. El art. 140.2 no admite la
  # invocación del supuesto sin sus condiciones: la adquisición es nula de pleno derecho.
  definition result.acquisition_case equals AuthorisedByGeneralMeetingAgainstProfitsOrFreeReserves
  definition result.authorised_by_general_meeting equals false
  definition result.charged_to_profits_or_freely_disposable_reserves equals false
  definition result.separated_excluded_or_restricted_shareholding equals false
  assertion result.acquisition_permitted = false
  assertion result.acquisition_null = true
```

## 3. `LscPublicLimitedOwnSharesLimit` — el patrimonio neto del art. 146.1.b) y el veinte por ciento del 146.2

La condición del art. 146.1.b) se mide contra `capital social + reservas legal o estatutariamente
indisponibles`. En §3.1 a §3.3 el capital es `$1,000.00` y las reservas `$500.00`, de modo que el
mínimo es `$1,500.00`; los tres casos mueven solo la **holgura** `patrimonio neto − $1,500.00` en
`$0.00`, `$0.01` y `−$0.01`, que es la frontera del umbral `$0` del ticket.

```catala
#[test]
declaration scope Test_Lsc_Plc_Net_Assets_And_Limit_Both_Met:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_Lsc_Plc_Net_Assets_And_Limit_Both_Met:
  # patrimonio neto del art. 146.1.b), párrafo segundo:
  # 2.000,00 − 100,00 + 50,00 + 50,00 = 2.000,00. Mínimo del precepto:
  # 1.000,00 + 500,00 = 1.500,00; 2.000,00 >= 1.500,00, hay holgura de 500,00.
  # Límite del art. 146.2: 1.000,00 × 20 % = 200,00. Suma de valores nominales:
  # 80,00 + 70,00 + 30,00 = 180,00 <= 200,00 (fracción 0,18 <= 0,20).
  definition result.equity_recognised_in_annual_accounts equals $2,000.00
  definition result.profit_directly_recognised_in_equity equals $100.00
  definition result.uncalled_subscribed_capital equals $50.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $50.00
  definition result.share_capital equals $1,000.00
  definition result.legal_and_statutory_indisposable_reserves equals $500.00
  definition result.acquired_own_shares_nominal_value equals $80.00
  definition result.prior_own_shares_nominal_value equals $70.00
  definition result.group_own_shares_nominal_value equals $30.00
  assertion result.net_assets_for_acquisition = $2,000.00
  assertion result.own_shares_nominal_limit = $200.00
  assertion result.net_assets_condition_met_for_acquisition = true
  assertion result.own_shares_acquisition_permitted = true
```

```catala
#[test]
declaration scope Test_Lsc_Plc_Net_Assets_Holdup_Zero_Equality_Meets_Condition:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_Lsc_Plc_Net_Assets_Holdup_Zero_Equality_Meets_Condition:
  # Frontera del umbral $0 de la holgura del art. 146.1.b): 1.600,00 − 200,00 + 60,00 + 40,00 =
  # 1.500,00, exactamente el mínimo 1.000,00 + 500,00. El precepto prohíbe que el patrimonio neto
  # «resulte inferior» al mínimo, no que sea igual: la condición se cumple (ADR 003 §1.1).
  definition result.equity_recognised_in_annual_accounts equals $1,600.00
  definition result.profit_directly_recognised_in_equity equals $200.00
  definition result.uncalled_subscribed_capital equals $60.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $40.00
  definition result.share_capital equals $1,000.00
  definition result.legal_and_statutory_indisposable_reserves equals $500.00
  definition result.acquired_own_shares_nominal_value equals $80.00
  definition result.prior_own_shares_nominal_value equals $70.00
  definition result.group_own_shares_nominal_value equals $30.00
  assertion result.net_assets_for_acquisition = $1,500.00
  assertion result.own_shares_nominal_limit = $200.00
  assertion result.net_assets_condition_met_for_acquisition = true
  assertion result.own_shares_acquisition_permitted = true
```

```catala
#[test]
declaration scope Test_Lsc_Plc_Net_Assets_Holdup_One_Cent_Meets_Condition:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_Lsc_Plc_Net_Assets_Holdup_One_Cent_Meets_Condition:
  # Holgura de $0.01 sobre el umbral $0: 1.600,01 − 200,00 + 60,00 + 40,00 = 1.500,01, un céntimo
  # por encima del mínimo de 1.500,00. La condición del art. 146.1.b) se cumple.
  definition result.equity_recognised_in_annual_accounts equals $1,600.01
  definition result.profit_directly_recognised_in_equity equals $200.00
  definition result.uncalled_subscribed_capital equals $60.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $40.00
  definition result.share_capital equals $1,000.00
  definition result.legal_and_statutory_indisposable_reserves equals $500.00
  definition result.acquired_own_shares_nominal_value equals $80.00
  definition result.prior_own_shares_nominal_value equals $70.00
  definition result.group_own_shares_nominal_value equals $30.00
  assertion result.net_assets_for_acquisition = $1,500.01
  assertion result.net_assets_condition_met_for_acquisition = true
  assertion result.own_shares_acquisition_permitted = true
```

```catala
#[test]
declaration scope Test_Lsc_Plc_Net_Assets_One_Cent_Below_Minimum_Fails:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_Lsc_Plc_Net_Assets_One_Cent_Below_Minimum_Fails:
  # Holgura de −$0.01: 1.599,99 − 200,00 + 60,00 + 40,00 = 1.499,99, un céntimo por debajo del
  # mínimo de 1.500,00 del art. 146.1.b). El patrimonio neto «resulta inferior» y la adquisición no
  # cabe aunque el valor nominal (180,00) esté muy por debajo del límite del 146.2.
  definition result.equity_recognised_in_annual_accounts equals $1,599.99
  definition result.profit_directly_recognised_in_equity equals $200.00
  definition result.uncalled_subscribed_capital equals $60.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $40.00
  definition result.share_capital equals $1,000.00
  definition result.legal_and_statutory_indisposable_reserves equals $500.00
  definition result.acquired_own_shares_nominal_value equals $80.00
  definition result.prior_own_shares_nominal_value equals $70.00
  definition result.group_own_shares_nominal_value equals $30.00
  assertion result.net_assets_for_acquisition = $1,499.99
  assertion result.net_assets_condition_met_for_acquisition = false
  assertion result.own_shares_acquisition_permitted = false
```

```catala
#[test]
declaration scope Test_Lsc_Plc_Negative_Equity_Keeps_Its_Sign:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_Lsc_Plc_Negative_Equity_Keeps_Its_Sign:
  # negative_money: patrimonio neto contable −1.000,00, sin minoraciones ni incrementos, da
  # −1.000,00. El art. 146.1.b) no acota ningún término a cero, así que el patrimonio neto del
  # precepto conserva el signo (ADR 023 §2) y la condición falla por −2.500,00 de diferencia
  # frente al mínimo de 1.500,00. El límite del 146.2 sigue siendo 1.000,00 × 20 % = 200,00.
  definition result.equity_recognised_in_annual_accounts equals -$1,000.00
  definition result.profit_directly_recognised_in_equity equals $0.00
  definition result.uncalled_subscribed_capital equals $0.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $0.00
  definition result.share_capital equals $1,000.00
  definition result.legal_and_statutory_indisposable_reserves equals $500.00
  definition result.acquired_own_shares_nominal_value equals $140.00
  definition result.prior_own_shares_nominal_value equals $40.00
  definition result.group_own_shares_nominal_value equals $20.00
  assertion result.net_assets_for_acquisition = -$1,000.00
  assertion result.own_shares_nominal_limit = $200.00
  assertion result.net_assets_condition_met_for_acquisition = false
  assertion result.own_shares_acquisition_permitted = false
```

```catala
#[test]
declaration scope Test_Lsc_Plc_Negative_Profit_Minoration_Increases_Net_Assets:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_Lsc_Plc_Negative_Profit_Minoration_Increases_Net_Assets:
  # negative_money: los beneficios imputados directamente al patrimonio neto valen −100,00. La
  # minoración del art. 146.1.b), párrafo segundo, «minorado en el importe de los beneficios
  # imputados directamente» conserva el signo del sumando (ADR 023 §2), de modo que
  # 1.400,00 − (−100,00) = 1.500,00 y la condición se cumple en el mínimo exacto.
  definition result.equity_recognised_in_annual_accounts equals $1,400.00
  definition result.profit_directly_recognised_in_equity equals -$100.00
  definition result.uncalled_subscribed_capital equals $0.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $0.00
  definition result.share_capital equals $1,000.00
  definition result.legal_and_statutory_indisposable_reserves equals $500.00
  definition result.acquired_own_shares_nominal_value equals $80.00
  definition result.prior_own_shares_nominal_value equals $70.00
  definition result.group_own_shares_nominal_value equals $30.00
  assertion result.net_assets_for_acquisition = $1,500.00
  assertion result.net_assets_condition_met_for_acquisition = true
  assertion result.own_shares_acquisition_permitted = true
```

```catala
#[test]
declaration scope Test_Lsc_Plc_Uncalled_Capital_Alone_Meets_The_Condition:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_Lsc_Plc_Uncalled_Capital_Alone_Meets_The_Condition:
  # El incremento del «capital social suscrito no exigido» es el que salva la condición:
  # 1.400,00 + 100,00 = 1.500,00, exactamente el mínimo. Sin el incremento el patrimonio neto
  # contable (1.400,00) sería inferior al mínimo y la adquisición no cabría.
  definition result.equity_recognised_in_annual_accounts equals $1,400.00
  definition result.profit_directly_recognised_in_equity equals $0.00
  definition result.uncalled_subscribed_capital equals $100.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $0.00
  definition result.share_capital equals $1,000.00
  definition result.legal_and_statutory_indisposable_reserves equals $500.00
  definition result.acquired_own_shares_nominal_value equals $80.00
  definition result.prior_own_shares_nominal_value equals $70.00
  definition result.group_own_shares_nominal_value equals $30.00
  assertion result.net_assets_for_acquisition = $1,500.00
  assertion result.net_assets_condition_met_for_acquisition = true
  assertion result.own_shares_acquisition_permitted = true
```

La frontera del **veinte por ciento** (umbral del ticket) se prueba en §3.8 a §3.10 con el límite en
`$200.00` exactos y los valores nominales sumados en `$199.99`, `$200.00` y `$200.01`: la fracción es
`0,19999`, `0,20000` y `0,20001`, y el art. 146.2 solo prohíbe **superar** el veinte por ciento.

```catala
#[test]
declaration scope Test_Lsc_Plc_Twenty_Percent_Below_One_Cent:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_Lsc_Plc_Twenty_Percent_Below_One_Cent:
  # u − $0.01 del umbral del 20 %: 80,00 + 70,00 + 49,99 = 199,99, fracción
  # 199,99 / 1.000,00 = 0,19999 <= 0,20. Dentro del límite del art. 146.2.
  definition result.equity_recognised_in_annual_accounts equals $2,000.00
  definition result.profit_directly_recognised_in_equity equals $0.00
  definition result.uncalled_subscribed_capital equals $0.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $0.00
  definition result.share_capital equals $1,000.00
  definition result.legal_and_statutory_indisposable_reserves equals $500.00
  definition result.acquired_own_shares_nominal_value equals $80.00
  definition result.prior_own_shares_nominal_value equals $70.00
  definition result.group_own_shares_nominal_value equals $49.99
  assertion result.net_assets_for_acquisition = $2,000.00
  assertion result.own_shares_nominal_limit = $200.00
  assertion result.net_assets_condition_met_for_acquisition = true
  assertion result.own_shares_acquisition_permitted = true
```

```catala
#[test]
declaration scope Test_Lsc_Plc_Twenty_Percent_Exactly:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_Lsc_Plc_Twenty_Percent_Exactly:
  # u del umbral del 20 %: 80,00 + 70,00 + 50,00 = 200,00, fracción 200,00 / 1.000,00 = 0,20. El
  # art. 146.2 dice «no podrá ser superior al veinte por ciento»: la igualdad está dentro y la
  # adquisición se permite.
  definition result.equity_recognised_in_annual_accounts equals $2,000.00
  definition result.profit_directly_recognised_in_equity equals $0.00
  definition result.uncalled_subscribed_capital equals $0.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $0.00
  definition result.share_capital equals $1,000.00
  definition result.legal_and_statutory_indisposable_reserves equals $500.00
  definition result.acquired_own_shares_nominal_value equals $80.00
  definition result.prior_own_shares_nominal_value equals $70.00
  definition result.group_own_shares_nominal_value equals $50.00
  assertion result.net_assets_for_acquisition = $2,000.00
  assertion result.own_shares_nominal_limit = $200.00
  assertion result.net_assets_condition_met_for_acquisition = true
  assertion result.own_shares_acquisition_permitted = true
```

```catala
#[test]
declaration scope Test_Lsc_Plc_Twenty_Percent_Above_One_Cent:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_Lsc_Plc_Twenty_Percent_Above_One_Cent:
  # u + $0.01 del umbral del 20 %: 80,00 + 70,00 + 50,01 = 200,01, fracción
  # 200,01 / 1.000,00 = 0,20001, superior al veinte por ciento. El art. 146.2 la prohíbe aunque el
  # patrimonio neto del art. 146.1.b) esté holgado: las dos condiciones del precepto son
  # acumulativas y basta que falle una.
  definition result.equity_recognised_in_annual_accounts equals $2,000.00
  definition result.profit_directly_recognised_in_equity equals $0.00
  definition result.uncalled_subscribed_capital equals $0.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $0.00
  definition result.share_capital equals $1,000.00
  definition result.legal_and_statutory_indisposable_reserves equals $500.00
  definition result.acquired_own_shares_nominal_value equals $80.00
  definition result.prior_own_shares_nominal_value equals $70.00
  definition result.group_own_shares_nominal_value equals $50.01
  assertion result.net_assets_for_acquisition = $2,000.00
  assertion result.own_shares_nominal_limit = $200.00
  assertion result.net_assets_condition_met_for_acquisition = true
  assertion result.own_shares_acquisition_permitted = false
```

```catala
#[test]
declaration scope Test_Lsc_Plc_Twenty_Percent_Compared_In_Decimal_Not_In_Money:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_Lsc_Plc_Twenty_Percent_Compared_In_Decimal_Not_In_Money:
  # Un céntimo de superación del veinte por ciento que la comparación en `money` dejaría pasar
  # (ADR 003 §3.a). Capital 1.000,03: el veinte por ciento exacto es 1.000,03 × 0,20 = 200,006, y
  # el límite redondeado a céntimos es 200,01. Con valores nominales 100,00 + 70,01 + 30,00 =
  # 200,01 la fracción es 200,01 / 1.000,03 = 0,200004000… , superior a 0,20: el art. 146.2 la
  # prohíbe. Comparar los 200,01 con el límite ya redondeado (200,01 <= 200,01) la permitiría, y
  # ese es exactamente el error que la regla del decimal evita.
  definition result.equity_recognised_in_annual_accounts equals $2,000.00
  definition result.profit_directly_recognised_in_equity equals $0.00
  definition result.uncalled_subscribed_capital equals $0.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $0.00
  definition result.share_capital equals $1,000.03
  definition result.legal_and_statutory_indisposable_reserves equals $0.00
  definition result.acquired_own_shares_nominal_value equals $100.00
  definition result.prior_own_shares_nominal_value equals $70.01
  definition result.group_own_shares_nominal_value equals $30.00
  assertion result.net_assets_for_acquisition = $2,000.00
  assertion result.own_shares_nominal_limit = $200.01
  assertion result.net_assets_condition_met_for_acquisition = true
  assertion result.own_shares_acquisition_permitted = false
```

```catala
#[test]
declaration scope Test_Lsc_Plc_Zero_Share_Capital_Guards_The_Quotient:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_Lsc_Plc_Zero_Share_Capital_Guards_The_Quotient:
  # zero_divisor: capital social a $0.00, el divisor de la fracción del art. 146.2. El mínimo del
  # art. 146.1.b) es 0,00 + 0,00 = 0,00 y el patrimonio neto también es 0,00, así que la holgura es
  # nula y la condición se cumple (igualdad). El límite del 20 % vale 0,00 × 20 % = 0,00 y los tres
  # valores nominales son nulos: 0,00 <= 0,00. La fracción queda blindada en 0 (ADR 003 §3.e.2) y
  # la adquisición está permitida.
  definition result.equity_recognised_in_annual_accounts equals $0.00
  definition result.profit_directly_recognised_in_equity equals $0.00
  definition result.uncalled_subscribed_capital equals $0.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $0.00
  definition result.share_capital equals $0.00
  definition result.legal_and_statutory_indisposable_reserves equals $0.00
  definition result.acquired_own_shares_nominal_value equals $0.00
  definition result.prior_own_shares_nominal_value equals $0.00
  definition result.group_own_shares_nominal_value equals $0.00
  assertion result.net_assets_for_acquisition = $0.00
  assertion result.own_shares_nominal_limit = $0.00
  assertion result.net_assets_condition_met_for_acquisition = true
  assertion result.own_shares_acquisition_permitted = true
```

## 4. `LscOwnSharesAuthorisationDuration` — los cinco años del art. 146.1.a)

«La duración de la autorización, que no podrá exceder de cinco años»: el vencimiento es la fecha del
acuerdo más cinco años, computada de fecha a fecha con `Date.add_round_down` (ADR 020 §6 y ADR 003
§2.2), y la adquisición está dentro de la autorización hasta el vencimiento incluido. Los casos §4.1
a §4.3 mueven la fecha de adquisición en `u − 1 día`, `u` y `u + 1 día` sobre el vencimiento; §4.4 y
§4.5 prueban el 29 de febrero bisiesto, donde el aniversario no existe; §4.6 y §4.7 el 31 de
diciembre, y §4.8 y §4.9 el 31 de enero con una adquisición anterior al acuerdo.

```catala
#[test]
declaration scope Test_Lsc_Duration_Five_Years_End_Date:
  output result scope Lsc_own_shares.LscOwnSharesAuthorisationDuration

scope Test_Lsc_Duration_Five_Years_End_Date:
  # authorisation_date: |2021-06-30|, acuerdo de la junta general. Cinco años después, de fecha a
  # fecha, es |2026-06-30| (ADR 020 §6). acquisition_date: |2026-06-30|, el propio vencimiento,
  # incluido: «no podrá exceder de cinco años» no se supera en el día exacto.
  definition result.authorisation_date equals |2021-06-30|
  definition result.acquisition_date equals |2026-06-30|
  assertion result.authorisation_end_date = |2026-06-30|
  assertion result.acquisition_within_authorisation = true
```

```catala
#[test]
declaration scope Test_Lsc_Duration_Acquisition_One_Day_Before_End:
  output result scope Lsc_own_shares.LscOwnSharesAuthorisationDuration

scope Test_Lsc_Duration_Acquisition_One_Day_Before_End:
  # authorisation_date: |2021-06-30|, vencimiento |2026-06-30|. acquisition_date: |2026-06-29|,
  # u − 1 día: dentro de la autorización.
  definition result.authorisation_date equals |2021-06-30|
  definition result.acquisition_date equals |2026-06-29|
  assertion result.authorisation_end_date = |2026-06-30|
  assertion result.acquisition_within_authorisation = true
```

```catala
#[test]
declaration scope Test_Lsc_Duration_Acquisition_One_Day_After_End:
  output result scope Lsc_own_shares.LscOwnSharesAuthorisationDuration

scope Test_Lsc_Duration_Acquisition_One_Day_After_End:
  # authorisation_date: |2021-06-30|, vencimiento |2026-06-30|. acquisition_date: |2026-07-01|,
  # u + 1 día: la autorización habría durado más de cinco años, lo que el art. 146.1.a) prohíbe,
  # así que la adquisición queda fuera.
  definition result.authorisation_date equals |2021-06-30|
  definition result.acquisition_date equals |2026-07-01|
  assertion result.authorisation_end_date = |2026-06-30|
  assertion result.acquisition_within_authorisation = false
```

```catala
#[test]
declaration scope Test_Lsc_Duration_Leap_Day_Rounds_Down_To_February_28th:
  output result scope Lsc_own_shares.LscOwnSharesAuthorisationDuration

scope Test_Lsc_Duration_Leap_Day_Rounds_Down_To_February_28th:
  # boundary_dates: authorisation_date |2024-02-29|, 29 de febrero de año bisiesto. Cinco años
  # después sería |2029-02-29|, que no existe (2029 no es bisiesto); el art. 5.1 del Código Civil y
  # el ADR 003 §2.2 —con `Date.add_round_down`— vencen el último día del mes, |2029-02-28|.
  # acquisition_date: |2029-02-28|, dentro.
  definition result.authorisation_date equals |2024-02-29|
  definition result.acquisition_date equals |2029-02-28|
  assertion result.authorisation_end_date = |2029-02-28|
  assertion result.acquisition_within_authorisation = true
```

```catala
#[test]
declaration scope Test_Lsc_Duration_Leap_Day_One_Day_After_Rounded_End:
  output result scope Lsc_own_shares.LscOwnSharesAuthorisationDuration

scope Test_Lsc_Duration_Leap_Day_One_Day_After_Rounded_End:
  # boundary_dates: mismo acuerdo de |2024-02-29|, vencimiento |2029-02-28|; acquisition_date
  # |2029-03-01|, un día después del vencimiento recortado, queda fuera.
  definition result.authorisation_date equals |2024-02-29|
  definition result.acquisition_date equals |2029-03-01|
  assertion result.authorisation_end_date = |2029-02-28|
  assertion result.acquisition_within_authorisation = false
```

```catala
#[test]
declaration scope Test_Lsc_Duration_Year_End_Authorisation:
  output result scope Lsc_own_shares.LscOwnSharesAuthorisationDuration

scope Test_Lsc_Duration_Year_End_Authorisation:
  # boundary_dates: authorisation_date |2021-12-31|, fin de año. Cinco años de fecha a fecha dan
  # |2026-12-31|; acquisition_date |2026-12-31|, el último día incluido.
  definition result.authorisation_date equals |2021-12-31|
  definition result.acquisition_date equals |2026-12-31|
  assertion result.authorisation_end_date = |2026-12-31|
  assertion result.acquisition_within_authorisation = true
```

```catala
#[test]
declaration scope Test_Lsc_Duration_Year_End_One_Day_After:
  output result scope Lsc_own_shares.LscOwnSharesAuthorisationDuration

scope Test_Lsc_Duration_Year_End_One_Day_After:
  # boundary_dates: authorisation_date |2021-12-31|, vencimiento |2026-12-31|; acquisition_date
  # |2027-01-01|, u + 1 día, fuera de la autorización.
  definition result.authorisation_date equals |2021-12-31|
  definition result.acquisition_date equals |2027-01-01|
  assertion result.authorisation_end_date = |2026-12-31|
  assertion result.acquisition_within_authorisation = false
```

```catala
#[test]
declaration scope Test_Lsc_Duration_Month_End_End_Date:
  output result scope Lsc_own_shares.LscOwnSharesAuthorisationDuration

scope Test_Lsc_Duration_Month_End_End_Date:
  # boundary_dates: authorisation_date |2021-01-31|, fin de mes. Cinco años después existe el
  # |2026-01-31| (2026 no es bisiesto pero enero tiene 31 días), así que no hay recorte;
  # acquisition_date |2026-01-31|, último día incluido.
  definition result.authorisation_date equals |2021-01-31|
  definition result.acquisition_date equals |2026-01-31|
  assertion result.authorisation_end_date = |2026-01-31|
  assertion result.acquisition_within_authorisation = true
```

```catala
#[test]
declaration scope Test_Lsc_Duration_Acquisition_Before_Authorisation:
  output result scope Lsc_own_shares.LscOwnSharesAuthorisationDuration

scope Test_Lsc_Duration_Acquisition_Before_Authorisation:
  # boundary_dates: authorisation_date |2026-01-31|; acquisition_date |2025-12-31|, anterior al
  # propio acuerdo. El art. 146.1.a) exige que la adquisición «haya sido autorizada mediante
  # acuerdo de la junta general», es decir que el acuerdo sea previo: una adquisición anterior al
  # acuerdo no está autorizada por él y no está dentro de la autorización.
  definition result.authorisation_date equals |2026-01-31|
  definition result.acquisition_date equals |2025-12-31|
  assertion result.authorisation_end_date = |2031-01-31|
  assertion result.acquisition_within_authorisation = false
```

## 5. `LscOwnSharesIndisposableReserve` — la reserva del art. 148.c)

«Se establecerá en el patrimonio neto una reserva indisponible equivalente al importe de las
participaciones o acciones de la sociedad dominante computado en el activo. Esta reserva deberá
mantenerse en tanto las participaciones o acciones no sean enajenadas». La reserva es el importe
computado en el activo, sin operación que redondear; se dota mientras las participaciones o acciones
siguen en cartera y se extingue con la enajenación.

```catala
#[test]
declaration scope Test_Lsc_Reserve_Equivalence_As_Computed_In_Assets:
  output result scope Lsc_own_shares.LscOwnSharesIndisposableReserve

scope Test_Lsc_Reserve_Equivalence_As_Computed_In_Assets:
  # parent_shares_amount_in_assets: $12,500.00. La reserva es «equivalente al importe ... computado
  # en el activo», sin producto ni división. shares_still_held: true, porque las participaciones no
  # se han enajenado: la reserva se mantiene.
  definition result.parent_shares_amount_in_assets equals $12,500.00
  definition result.shares_still_held equals true
  assertion result.indisposable_reserve_amount = $12,500.00
```

```catala
#[test]
declaration scope Test_Lsc_Reserve_Zero_Amount:
  output result scope Lsc_own_shares.LscOwnSharesIndisposableReserve

scope Test_Lsc_Reserve_Zero_Amount:
  # Frontera $0 del umbral: importe computado en el activo de $0.00. La reserva equivalente es
  # $0.00 y no hay nada que mantener, aunque las participaciones sigan formalmente en cartera.
  definition result.parent_shares_amount_in_assets equals $0.00
  definition result.shares_still_held equals true
  assertion result.indisposable_reserve_amount = $0.00
```

```catala
#[test]
declaration scope Test_Lsc_Reserve_One_Cent:
  output result scope Lsc_own_shares.LscOwnSharesIndisposableReserve

scope Test_Lsc_Reserve_One_Cent:
  # Frontera $0 del umbral, punto superior: importe de $0.01 en el activo. La reserva es $0.01, sin
  # redondeo que la lleve a cero.
  definition result.parent_shares_amount_in_assets equals $0.01
  definition result.shares_still_held equals true
  assertion result.indisposable_reserve_amount = $0.01
```

```catala
#[test]
declaration scope Test_Lsc_Reserve_Charged_Once_Shares_Are_Sold:
  output result scope Lsc_own_shares.LscOwnSharesIndisposableReserve

scope Test_Lsc_Reserve_Charged_Once_Shares_Are_Sold:
  # shares_still_held: false. «Esta reserva deberá mantenerse en tanto las participaciones o
  # acciones no sean enajenadas»: enajenadas, la reserva se extingue y el importe es $0.00 aunque
  # en el activo hubiera $12,500.00 antes de la venta.
  definition result.parent_shares_amount_in_assets equals $12,500.00
  definition result.shares_still_held equals false
  assertion result.indisposable_reserve_amount = $0.00
```

```catala
#[test]
declaration scope Test_Lsc_Reserve_Zero_Amount_And_Sold:
  output result scope Lsc_own_shares.LscOwnSharesIndisposableReserve

scope Test_Lsc_Reserve_Zero_Amount_And_Sold:
  # La combinación nula: importe de $0.00 en el activo y participaciones ya enajenadas. Las dos
  # vías del art. 148.c) llevan al mismo $0.00, sin importe negativo.
  definition result.parent_shares_amount_in_assets equals $0.00
  definition result.shares_still_held equals false
  assertion result.indisposable_reserve_amount = $0.00
```

## 6. Cierre de fronteras y clases de borde

| Umbral del ticket | Casos que lo prueban |
| :--- | :--- |
| `$0` (holgura del art. 146.1.b) y reserva del 148.c) | §3.2 (`$0.00`, cumple), §3.3 (`$0.01`, cumple), §3.4 (`−$0.01`, no cumple), §5.2 (`$0.00`), §5.3 (`$0.01`) |
| `20 %` (art. 146.2) | §3.8 (`$199.99`), §3.9 (`$200.00`, el veinte por ciento exacto, permitido), §3.10 (`$200.01`, prohibido), §3.11 (fracción `0,200004` frente al límite redondeado `$200.01`) |
| `5 años` (art. 146.1.a) | §4.1 (vencimiento exacto `\|2026-06-30\|`, dentro), §4.2 (`−1 día`), §4.3 (`+1 día`, fuera), §4.4 y §4.5 (29 de febrero bisiesto), §4.6 y §4.7 (31 de diciembre), §4.8 y §4.9 (31 de enero) |

| Clase de borde | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` | §3.5 (`equity_recognised_in_annual_accounts = -$1,000.00`, conserva el signo) y §3.6 (`profit_directly_recognised_in_equity = -$100.00`, la minoración negativa incrementa el patrimonio neto) |
| `zero_divisor` | §3.12 (`share_capital = $0.00`, divisor de la fracción del art. 146.2, blindado en `0`) |
| `boundary_dates` | §4.4 y §4.5 (`\|2024-02-29\|` y `\|2029-02-28\|`), §4.6 y §4.7 (`\|2026-12-31\|`), §4.8 y §4.9 (`\|2026-01-31\|`) |

El ticket no declara `empty_and_singleton_list`: ninguno de los cuatro *scopes* del art. 140, 146 y
148 recibe una lista en la `catala-metadata` congelada, así que no hay recorrido que probar en sus
dos extremos.
