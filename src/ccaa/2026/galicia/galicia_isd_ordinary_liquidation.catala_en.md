> Module Galicia_isd_ordinary_liquidation
> Using Isd_transfer_and_taxable_event
> Using Isd_donation_taxable_base
> Using Isd_donation_reductions
> Using Isd_state_tariff_and_tax
> Using Galicia_isd_tariff
> Using Galicia_isd_multiplier_coefficient

# Adaptador de la liquidación ordinaria de la donación: calificación, base imponible, base
# liquidable y cuota con **una sola** tarifa y **un solo** coeficiente

Este módulo no transcribe ningún precepto nuevo: encadena los *scope* ya congelados y auditados de
la donación para que el integrador tenga un punto único de liquidación ordinaria y no pueda sumar dos
tarifas ni dos coeficientes por error. No es un ticket del Planner ni sustituye a los módulos que
invoca; no declara nada ante la AEAT y no eleva a `auditado` ninguno de los tickets que compone.

Cadena que publica, en el orden del articulado:

| Paso | Precepto | Módulo invocado |
| :--- | :--- | :--- |
| Calificación y hecho imponible | ISD arts. 3.1 y 3.2; CC arts. 618, 619 y 623 | `Isd_transfer_and_taxable_event` (W5-ISD-01) |
| Base imponible | ISD art. 9.1.b), 16 y 17 | `Isd_donation_taxable_base` (W5-ISD-03) |
| Base liquidable | ISD art. 20; Ley 22/2009 art. 48.1.a) | `Isd_donation_reductions` (W5-ISD-04) |
| Cuota íntegra | ISD arts. 21 y 22; Galicia arts. 9 y 10 | `Isd_state_tariff_and_tax` (W5-ISD-05), `Galicia_isd_tariff` (W5-ISD-GA-05) |
| Cuota tributaria | ISD art. 22; Galicia art. 10 | `Isd_state_tariff_and_tax`, `Galicia_isd_multiplier_coefficient` (W5-ISD-GA-06) |

El adaptador está **acotado**: no recalcula el valor del bien (art. 9.2 y 9.3), ni el importe de las
cargas y deudas deducibles, ni el importe de cada reducción. Esos hechos entran ya determinados por
el llamador con los módulos de su ticket, igual que en el cierre autonómico de IRPF
(`Galicia_tax_liability`, W2-GA-15). Lo que sí decide aquí es lo que ningún módulo parcial decide:
si hay una liquidación que publicar, qué tarifa rige y qué coeficiente se aplica, con una sola cuota
como resultado.

## Contrato de la calificación: se calcula, no se recibe como etiqueta

La revisión 6356627577 del PR #56 señaló que el contrato anterior publicaba una liquidación cuando
`subject_to_tax` solo miraba «no persona jurídica»: una venta onerosa a una persona física podía
obtener una cuota de donación, y un ente sin personalidad jurídica se trataba como sociedad. El
contrato cambia en cinco puntos y ninguno añade un precepto:

1. **La calificación se calcula con `IsdTransferClassification`.** El adaptador recibe los hechos de
   los arts. 618 y 619 CC y del art. 3.1 ISD —liberalidad, aceptación, méritos o servicios, deuda
   exigible, gravamen inferior, contraprestación onerosa, título sucesorio y bienes del art. 20.6— y
   el *scope* auditado publica la naturaleza. No hay una entrada `transfer_nature`: el llamador no
   puede afirmar «donación» y, a la vez, una contraprestación onerosa; la clasificación resuelve la
   contradicción con el orden del art. 3.1 y de los arts. 618 y 619 CC.
2. **Persona jurídica explícita.** El hecho del art. 3.2 entra como `recipient_is_legal_person`, no
   como el reverso de «persona física». Un ente sin personalidad jurídica (comunidad de bienes,
   herencia yacente) no es una persona jurídica y el modelo no lo trata como sociedad: con las dos
   condiciones en falso no hay desenlace y el estado es `Indeterminate`.
3. **Tri-estado del desenlace.** `liquidation_status` publica uno de tres valores:
   `Determined` (hay hecho imponible lucrativo acreditado y sujeto pasivo persona física),
   `NotSubjectArticle3Two` (el incremento lo obtiene una persona jurídica y el art. 3.2 cierra el
   hecho imponible) o `Indeterminate` (las entradas no acreditan un hecho imponible lucrativo de
   esta liquidación, son contradictorias o están fuera del dominio del adaptador). Las seis
   magnitudes de la liquidación son `Absent` en los dos últimos estados.
4. **Una sola fuente para el desenlace.** No se publica un `subject_to_tax` derivado de un tipo de
   contribuyente: ese booleano no podía distinguir «no sujeto» de «no determinado». El adaptador no
   publica el sujeto pasivo del art. 5.b): el estado determina si hay liquidación y el módulo
   `Isd_donation_taxpayer` (W5-ISD-02) sigue siendo el contrato del sujeto pasivo y de las
   presunciones del art. 4.
5. **Las presunciones del art. 4 no se convierten en donación por el adaptador.** El art. 4.2
   presume una transmisión lucrativa en una adquisición «a título oneroso» de un ascendiente por un
   menor. `IsdTransferClassification` no recibe los hechos del art. 4 y clasifica esa adquisición
   como `OnerousTransmission`, que este adaptador no liquida: devuelve `Indeterminate` y la
   presunción queda en el contrato de `W5-ISD-02`, que sigue `pendiente`. No es una donación
   deducida de una venta: es una presunción que el adaptador no modela y declara fuera de su
   alcance.

## Dominio: Galicia, obligación personal y competencia acreditada

El adaptador liquida la donación ordinaria de un contribuyente residente en España con competencia
normativa gallega acreditada. No es un adaptador de la obligación real ni de las donaciones con
inmueble en el extranjero, y no inventa la residencia:

- `regional_regulation_applicable` debe ser verdadero. Si la normativa gallega no resulta aplicable
  al sujeto pasivo (art. 21.2 ISD), el adaptador no sabe qué tarifa autonómica rige y devuelve
  `Indeterminate`; no aplica la estatal por defecto.
- `real_obligation_to_contribute`, `real_estate_located_abroad` y
  `taxpayer_or_donor_not_resident` deben ser falsos. Los tres supuestos del art. 21.3 y del art. 22.4
  ISD fuerzan la tarifa y el coeficiente estatales y quedan fuera del dominio de este adaptador.
- `recipient_is_legal_person` y `recipient_is_physical_person` no pueden ser verdaderos a la vez. Una
  combinación contradictoria devuelve `Indeterminate` en vez de elegir un desenlace por precedencia.

La puerta no es una condición negativa para silenciar un `Conflict` (`AGENTS.md` §1.2): es el
supuesto de los preceptos que el adaptador no modela, declarado como estado propio.

## Escala y coeficiente: dos decisiones separadas (arts. 21 y 22)

El texto separa la tarifa (art. 21) de la cuota tributaria por coeficiente (art. 22), y el adaptador
las decide por separado:

- `regional_tariff_applies` depende de `regional_scale_approved` y del dominio ordinario residente.
- `regional_coefficient_applies` depende de `regional_coefficients_approved` y del mismo dominio, y
  **no** de `regional_tariff_applies`. Una Comunidad puede haber aprobado la escala y no el
  coeficiente, o al contrario: son dos aprobaciones distintas (arts. 21.1 y 22.1 ISD) y el adaptador
  no propaga una a la otra.
- Si la escala autonómica no rige, la cuota íntegra es la estatal del art. 21.2; si los coeficientes
  autonómicos no rigen, el coeficiente es el estatal del art. 22.2. En los dos casos se calculan las
  dos magnitudes y se elige una sola: no hay suma de tarifas ni doble coeficiente.
- El adaptador pasa a `IsdStateTariff` los mismos cinco hechos que usa para su propia decisión, de
  modo que la cuota estatal solo se consume cuando la tarifa estatal rige, y lo mismo con
  `IsdMultiplierCoefficient`. No hay un coeficiente «por defecto» sin evidencia: el estatal es el
  que la ley manda cuando falta la aprobación autonómica (art. 22.2).

```catala-metadata
# Adaptador de liquidación ordinaria de la donación (ISD arts. 3.1, 3.2, 9.1.b), 20, 21 y 22;
# Decreto Legislativo 1/2011 de Galicia, arts. 9 y 10; Ley 22/2009, art. 48.1). No crea preceptos:
# compone los scopes ya congelados y publica un desenlace de tres valores, para que una adquisición
# no sujeta o no determinada no entregue importes consumibles.
declaration enumeration IsdOrdinaryLiquidationStatus:
  # Hay hecho imponible lucrativo «inter vivos» acreditado (art. 3.1.b ISD), el perceptor es persona
  # física (art. 5.b) y la liquidación se publica.
  -- Determined
  # El incremento de patrimonio del art. 3.1 lo obtiene una persona jurídica: el art. 3.2 lo declara
  # no sujeto al ISD. No hay contribuyente del art. 5.b) y no se publica importe.
  -- NotSubjectArticle3Two
  # Las entradas no acreditan un hecho imponible lucrativo de esta liquidación, se contradicen o
  # caen fuera del dominio de la calificación o del dominio territorial del adaptador. No se
  # presume ni la donación ni la sujeción. Un importe de entrada fuera de dominio (por ejemplo, una
  # base negativa) no cambia el estado: es un error del llamador que se publica con su signo y no se
  # corrige (ADR 003 §4.4).
  -- Indeterminate

declaration enumeration IsdOrdinaryTariffOrigin:
  -- StateTariff
  -- GaliciaRegionalTariff

declaration scope GaliciaIsdOrdinaryLiquidation:
  # Calificación (W5-ISD-01): los hechos de los arts. 618, 619 y 623 CC y del art. 3.1 ISD. La
  # naturaleza no entra como etiqueta: la calcula `IsdTransferClassification` con estos hechos y el
  # adaptador publica el resultado en `transfer_nature`.
  input liberality_proven content boolean
  input donee_acceptance_proven content boolean
  input merit_or_service_rendered_to_donor content boolean
  input service_constitutes_payable_debt content boolean
  input donee_bears_charge_below_value content boolean
  input onerous_consideration_paid content boolean
  input title_is_succession_or_life_insurance content boolean
  # Art. 33.3.c) LIRPF y art. 20.6 ISD: no altera la naturaleza de la entrega ni la base de este
  # adaptador; se declara porque es una entrada del scope de calificación que se invoca.
  input assets_covered_by_article_20_6 content boolean
  # Art. 3.2 ISD: «Los incrementos de patrimonio a que se refiere el número anterior, obtenidos por
  # personas jurídicas, no están sujetos a este impuesto». Es un hecho explícito del llamador y no
  # el reverso de «persona física»: un ente sin personalidad jurídica no es una persona jurídica.
  input recipient_is_legal_person content boolean
  # Art. 5.b) ISD: «cuando sean personas físicas», el donatario o el favorecido. Es la condición
  # subjetiva del contribuyente y no una presunción de la naturaleza de la entrega.
  input recipient_is_physical_person content boolean
  # Base imponible (W5-ISD-03): el valor del art. 9 y las dos minoraciones de los arts. 16 y 17,
  # ya determinados por los scopes de su ticket.
  input asset_value content money
  input deductible_charges content money
  input deductible_debts content money
  # Base liquidable (W5-ISD-04): las reducciones del art. 20 ya calculadas por el scope de cada
  # una, con las incompatibilidades resueltas por el llamador (ADR 004 §2).
  input regional_reductions_regulated content boolean
  input regional_regulation_applicable content boolean
  input state_reductions content list of Isd_donation_reductions.IsdDonationReduction
  input regional_reductions content list of Isd_donation_reductions.IsdDonationReduction
  # Tarifa y coeficiente (W5-ISD-05, W5-ISD-GA-05 y W5-ISD-GA-06): el grupo del art. 20.2, el
  # patrimonio preexistente del art. 22 y los hechos que deciden qué normativa rige. Las dos
  # aprobaciones autonómicas —escala y coeficiente— son hechos distintos (arts. 21.1 y 22.1) y no
  # se propagan la una a la otra.
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input preexisting_wealth content money
  input regional_scale_approved content boolean
  input regional_coefficients_approved content boolean
  input real_obligation_to_contribute content boolean
  input real_estate_located_abroad content boolean
  input taxpayer_or_donor_not_resident content boolean
  # Art. 9.b) gallego: «la donación se formalice en escritura pública». Es un hecho formal del
  # llamador; el adaptador no lo presume.
  input donation_formalized_in_public_deed content boolean
  classification_scope scope Isd_transfer_and_taxable_event.IsdTransferClassification
  taxable_event_scope scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent
  base_scope scope Isd_donation_taxable_base.IsdDonationTaxableBase
  reductions_scope scope Isd_donation_reductions.IsdDonationTaxableBaseReductions
  state_tariff_scope scope Isd_state_tariff_and_tax.IsdStateTariff
  state_coefficient_scope scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient
  regional_tariff_scope scope Galicia_isd_tariff.GaliciaIsdTariff
  regional_tax_scope scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability
  internal lucrative_inter_vivos_transfer content boolean
  internal donation_transfer content boolean
  internal recipient_facts_coherent content boolean
  internal ordinary_galicia_resident_scope content boolean
  internal regional_tariff_applies content boolean
  internal regional_coefficient_applies content boolean
  internal applicable_gross_tax content money
  internal applicable_coefficient content decimal
  internal applicable_tax_liability content money
  # ISD art. 3.1.b), CC arts. 618, 619 y 623: la naturaleza que publica la clasificación con los
  # hechos del llamador. Es un resultado discriminado, no una etiqueta de entrada.
  output transfer_nature content Isd_transfer_and_taxable_event.IsdTransferNature
  # ISD arts. 3.1, 3.2 y 5.b): el desenlace único de la calificación. Los dos últimos estados no
  # entregan importes consumibles.
  output liquidation_status content IsdOrdinaryLiquidationStatus
  # ISD arts. 21.1, 21.2 y 21.3: la cuota íntegra es la de la escala que rige, estatal o gallega,
  # nunca la suma de las dos. Las seis magnitudes son `optional` y valen `Absent` cuando el estado
  # no es `Determined`: no hay liquidación que consumir (ADR 042 §2.4).
  output taxable_base content optional of money
  output taxable_base_after_reductions content optional of money
  output tariff_origin content optional of IsdOrdinaryTariffOrigin
  output gross_tax content optional of money
  output multiplier_coefficient content optional of decimal
  output tax_liability content optional of money
```

## 1. Qué decide el adaptador y qué no

1. **La calificación se calcula con el *scope* del hecho imponible.** `IsdTransferClassification`
   recibe los hechos del llamador y publica `transfer_nature` con el orden del art. 3.1 y de los
   arts. 618 y 619 CC; `IsdDonationTaxableEvent` recibe esa naturaleza y la condición de persona
   jurídica y publica la sujeción del art. 3.1 y la exclusión del art. 3.2. El adaptador no
   reclasifica y no recibe una naturaleza ya etiquetada: una venta onerosa o el pago de una deuda
   exigible devuelven `Indeterminate` aunque el perceptor sea persona física.
2. **Una sola tarifa.** La cuota íntegra sale de `IsdStateTariff` cuando rige la escala estatal
   (art. 21.2 y 21.3 ISD) y de `GaliciaIsdTariff` cuando rige la escala gallega (art. 21.1 ISD y
   art. 9 del Decreto Legislativo 1/2011). Las dos escalas se calculan, pero solo una entra en
   `applicable_gross_tax`: sumarlas gravaría dos veces la misma base liquidable.
3. **Un solo coeficiente, decidido aparte de la escala.** El coeficiente sale de
   `GaliciaIsdMultiplierCoefficient` cuando la Comunidad aprobó el suyo y su normativa rige (art. 10
   del texto gallego y art. 22.1 ISD) y de `IsdMultiplierCoefficient` en los demás casos (art. 22.2
   ISD). `regional_coefficient_applies` no depende de `regional_tariff_applies`: son dos
   aprobaciones distintas y el adaptador prueba las dos combinaciones cruzadas.
4. **La puerta del art. 3.2 es explícita.** Con `recipient_is_legal_person` verdadero y una
   naturaleza lucrativa, el estado es `NotSubjectArticle3Two` y las seis magnitudes quedan en
   `Absent`: el adaptador no entrega una cuota cero ni una base consumible de un incremento que la
   ley declara no sujeto (`ADR 042` §1.3). Los hechos del llamador no se ocultan: la presunción del
   art. 4 y el sujeto pasivo del art. 5.b) son el contrato de `Isd_donation_taxpayer` (W5-ISD-02),
   que este adaptador no duplica.
5. **Los importes de entrada son legales y llegan ya determinados.** El valor del bien (art. 9.2 y
   9.3), las cargas y deudas (arts. 16 y 17) y cada reducción (art. 20) entran calculados por los
   *scope* de su ticket. El adaptador no infla ni recorta ninguno: los pasa tal cual, y un importe
   fuera de dominio es un error de quien llama (`ADR 003` §4.4).
6. **Un único redondeo por magnitud compuesta.** El adaptador no practica ninguna operación
   aritmética propia: elige entre magnitudes ya calculadas y no introduce un segundo redondeo
   (`ADR 003` §3.d, `AGENTS.md` §5.4).

## 2. Contrato para el integrador

- **Entradas**: los ocho hechos de la calificación del art. 3.1 y de los arts. 618, 619 y 623 CC;
  las dos condiciones del perceptor (persona jurídica del art. 3.2 y persona física del art. 5.b);
  los tres importes de `IsdDonationTaxableBase`; las dos listas de reducciones con sus dos banderas
  del art. 20.5; el grupo del art. 20.2; el patrimonio preexistente del art. 22; los cinco hechos de
  tarifa (escala autonómica aprobada, normativa autonómica aplicable, coeficientes aprobados,
  obligación real, inmueble en el extranjero, no residente) y la forma de la donación del art. 9.b)
  gallego.
- **Salidas**: `transfer_nature` y `liquidation_status` (siempre) y, solo con `Determined`, las seis
  magnitudes de la liquidación (`taxable_base`, `taxable_base_after_reductions`, `tariff_origin`,
  `gross_tax`, `multiplier_coefficient` y `tax_liability`). Con `NotSubjectArticle3Two` o
  `Indeterminate` las seis son `Absent`; el integrador no consume un importe si el estado no es
  `Determined`.
- **No consume `engine/`**: el adaptador no importa, no escribe y no depende de los módulos de
  carga fiscal total; su contrato es el de este fichero y el de los *scope* que invoca. Un cambio en
  `engine/` no lo afecta, y un cambio en sus entradas es un cambio de contrato que el integrador
  tiene que versionar.
- **Límites heredados**: las reducciones llegan con las incompatibilidades resueltas por el
  llamador (`ADR 004` §2); el patrimonio preexistente se valora con las reglas del Impuesto sobre el
  Patrimonio y entra ya valorado (art. 22.3 ISD); los pactos sucesorios y las adquisiciones `mortis
  causa` quedan fuera de la Oleada 5B y también fuera de este adaptador, que devuelve
  `Indeterminate` si la naturaleza es `SuccessionOrLifeInsurance`. Las presunciones del art. 4 y el
  sujeto pasivo del art. 5.b) son el contrato de `W5-ISD-02`: el adaptador no las modela y, en
  particular, no convierte en donación la adquisición onerosa del art. 4.2.

```catala
scope GaliciaIsdOrdinaryLiquidation:
  # ISD art. 3.1.b) y CC arts. 618, 619 y 623: la naturaleza se calcula con los hechos del
  # llamador y el orden de calificación del módulo auditado. El adaptador no recibe una etiqueta.
  definition classification_scope.liberality_proven equals liberality_proven
  definition classification_scope.donee_acceptance_proven equals donee_acceptance_proven
  definition classification_scope.merit_or_service_rendered_to_donor equals
    merit_or_service_rendered_to_donor
  definition classification_scope.service_constitutes_payable_debt equals
    service_constitutes_payable_debt
  definition classification_scope.donee_bears_charge_below_value equals
    donee_bears_charge_below_value
  definition classification_scope.onerous_consideration_paid equals onerous_consideration_paid
  definition classification_scope.title_is_succession_or_life_insurance equals
    title_is_succession_or_life_insurance
  definition classification_scope.assets_covered_by_article_20_6 equals
    assets_covered_by_article_20_6

  # ISD arts. 3.1 y 3.2: el scope del hecho imponible recibe la naturaleza calculada y la
  # condición de persona jurídica, y publica la sujeción y la exclusión del art. 3.2.
  definition taxable_event_scope.transfer_nature equals classification_scope.transfer_nature
  definition taxable_event_scope.recipient_is_legal_person equals recipient_is_legal_person

  # ISD art. 3.1.b) y CC arts. 618 y 619: el resultado discriminado de la calificación.
  definition transfer_nature equals classification_scope.transfer_nature

  # ISD art. 9.1.b): la base imponible es el valor neto de los bienes y derechos adquiridos,
  # minorado por las cargas y deudas deducibles de los arts. 16 y 17.
  definition base_scope.asset_value equals asset_value
  definition base_scope.deductible_charges equals deductible_charges
  definition base_scope.deductible_debts equals deductible_debts

  # ISD art. 20: las reducciones del Estado y de la Comunidad se practican en ese orden sobre la
  # base imponible, y la base liquidable es el resultado.
  definition reductions_scope.regional_reductions_regulated equals
    regional_reductions_regulated
  definition reductions_scope.regional_regulation_applicable equals
    regional_regulation_applicable
  definition reductions_scope.taxable_base_before_reductions equals
    base_scope.taxable_base
  definition reductions_scope.state_reductions equals state_reductions
  definition reductions_scope.regional_reductions equals regional_reductions

  # ISD art. 3.1.b): las naturalezas que el precepto grava son las gratuitas «inter vivos»: la
  # donación de los arts. 618 y 619 CC y «cualquier otro negocio jurídico a título gratuito». La
  # entrega onerosa y el pago de una deuda exigible no son este hecho imponible y no se convierten
  # en donación por la condición del perceptor (ADR 024 §1 y §4).
  definition lucrative_inter_vivos_transfer equals
    match classification_scope.transfer_nature with pattern
    -- LucrativeInterVivos: true
    -- RemuneratoryInterVivos: true
    -- OtherGratuitousInterVivos: true
    -- PayableServicePayment: false
    -- OnerousTransmission: false
    -- SuccessionOrLifeInsurance: false

  # Galicia art. 9.b): la tarifa de la letra b) exige que «la donación se formalice en escritura
  # pública». Las donaciones de los arts. 618 y 619 CC son el supuesto propio. La cláusula residual
  # del art. 3.1.b) —el negocio gratuito que no llega a donación— está sujeta al impuesto, pero su
  # tarifa en Galicia depende de si «la donación» se lee como el hecho imponible del párrafo b) o
  # como la donación civil: con base $100,000.00, la letra b) da $5,000.00 y la letra a) $6,000.00.
  # El adaptador no elige esa lectura por su cuenta y devuelve `Indeterminate` (ADR 042 §2.4).
  definition donation_transfer equals
    match classification_scope.transfer_nature with pattern
    -- LucrativeInterVivos: true
    -- RemuneratoryInterVivos: true
    -- OtherGratuitousInterVivos: false
    -- PayableServicePayment: false
    -- OnerousTransmission: false
    -- SuccessionOrLifeInsurance: false

  # Art. 3.2 y art. 5.b): las dos condiciones del perceptor son excluyentes. Un ente sin
  # personalidad jurídica no cumple ninguna y el modelo no lo convierte en sociedad. La
  # contradicción no se resuelve por precedencia: se declara fuera de dominio.
  definition recipient_facts_coherent equals
    not (recipient_is_legal_person and recipient_is_physical_person)

  # Arts. 21.2, 21.3 y 22.4 ISD: el adaptador solo liquida la obligación personal de un
  # contribuyente residente con competencia normativa gallega acreditada. La obligación real, el
  # inmueble situado en el extranjero y el sujeto pasivo o causante no residente fuerzan la tarifa y
  # el coeficiente estatales y son otro contrato. Si la normativa propia de la Comunidad no resulta
  # aplicable, no hay tarifa autonómica que elegir.
  definition ordinary_galicia_resident_scope equals
    regional_regulation_applicable
    and not real_obligation_to_contribute
    and not real_estate_located_abroad
    and not taxpayer_or_donor_not_resident

  # ISD arts. 3.1, 3.2 y 5.b): un solo desenlace, sin categorías falsas. La naturaleza se
  # comprueba antes que la persona jurídica porque el art. 3.2 solo alcanza a los incrementos del
  # art. 3.1. La no sujeción del art. 3.2 se comprueba antes que el dominio territorial porque no
  # depende de qué tarifa autonómica rija: una persona jurídica no está sujeta aunque su expediente
  # caiga fuera del dominio de este adaptador. La condición del art. 5.b) —«cuando sean personas
  # físicas»— se exige sobre el hecho imponible ya declarado por `IsdDonationTaxableEvent`, no sobre
  # una etiqueta del llamador.
  definition liquidation_status equals
    if not recipient_facts_coherent then Indeterminate
    else if not lucrative_inter_vivos_transfer then Indeterminate
    else if recipient_is_legal_person
            and not taxable_event_scope.subject_to_inheritance_and_gift_tax then
      NotSubjectArticle3Two
    else if not ordinary_galicia_resident_scope then Indeterminate
    else if donation_transfer
            and taxable_event_scope.subject_to_inheritance_and_gift_tax
            and recipient_is_physical_person then Determined
    else Indeterminate

  # ISD arts. 21.1, 21.2 y 21.3: la escala autonómica rige cuando la Comunidad la ha aprobado, su
  # normativa resulta aplicable y no concurre ninguno de los supuestos del art. 21.3 —obligación
  # real, inmueble situado en el extranjero o sujeto no residente—. El adaptador pasa al scope
  # estatal los mismos cinco hechos, de modo que su `state_tariff_applies` coincide con la negación
  # de esta decisión dentro del dominio admitido.
  definition regional_tariff_applies equals
    regional_scale_approved and ordinary_galicia_resident_scope

  # ISD art. 21.1 y 21.2 y Galicia art. 9: la base liquidable se grava con la escala que rige.
  definition state_tariff_scope.taxable_base equals
    reductions_scope.taxable_base
  definition state_tariff_scope.regional_scale_approved equals regional_scale_approved
  definition state_tariff_scope.regional_regulation_applicable equals
    regional_regulation_applicable
  definition state_tariff_scope.real_obligation_to_contribute equals
    real_obligation_to_contribute
  definition state_tariff_scope.real_estate_located_abroad equals
    real_estate_located_abroad
  definition state_tariff_scope.taxpayer_or_donor_not_resident equals
    taxpayer_or_donor_not_resident

  definition regional_tariff_scope.taxable_base equals reductions_scope.taxable_base
  definition regional_tariff_scope.relationship_group equals relationship_group
  definition regional_tariff_scope.donation_formalized_in_public_deed equals
    donation_formalized_in_public_deed

  # ISD art. 21: una sola cuota íntegra, la de la escala que rige. Las dos escalas se calculan,
  # pero la suma de las dos gravaría dos veces la misma base liquidable.
  definition applicable_gross_tax equals
    if regional_tariff_applies then regional_tariff_scope.gross_tax
    else state_tariff_scope.gross_tax

  # ISD arts. 21.1 y 22.1: la aprobación de la escala y la del coeficiente son dos hechos
  # distintos. El coeficiente autonómico rige cuando la Comunidad lo aprobó y su normativa resulta
  # aplicable, con independencia de que haya aprobado o no la escala.
  definition regional_coefficient_applies equals
    regional_coefficients_approved and ordinary_galicia_resident_scope

  # El coeficiente se aplica a la cuota íntegra aplicable, no a la de cada tabla (art. 22.1).
  definition state_coefficient_scope.relationship_group equals relationship_group
  definition state_coefficient_scope.preexisting_wealth equals preexisting_wealth
  definition state_coefficient_scope.regional_coefficients_approved equals
    regional_coefficients_approved
  definition state_coefficient_scope.regional_regulation_applicable equals
    regional_regulation_applicable
  definition state_coefficient_scope.gross_tax equals applicable_gross_tax

  definition regional_tax_scope.gross_tax equals applicable_gross_tax
  definition regional_tax_scope.relationship_group equals relationship_group
  definition regional_tax_scope.preexisting_wealth equals preexisting_wealth

  # ISD art. 22.1: un solo coeficiente y una sola cuota tributaria.
  definition applicable_coefficient equals
    if regional_coefficient_applies then regional_tax_scope.multiplier_coefficient
    else state_coefficient_scope.multiplier_coefficient

  definition applicable_tax_liability equals
    if regional_coefficient_applies then regional_tax_scope.tax_liability
    else state_coefficient_scope.tax_liability

  # ISD arts. 3.2 y 5.b): sin liquidación determinada no hay importe que publicar. Cada magnitud es
  # `Absent` y no un importe, para que el integrador no pueda consumir una base ni una cuota de un
  # incremento no sujeto o no acreditado (ADR 042 §1.3 y §2.4).
  definition taxable_base equals
    if liquidation_status = Determined then Present content base_scope.taxable_base else Absent

  definition taxable_base_after_reductions equals
    if liquidation_status = Determined then
      Present content reductions_scope.taxable_base
    else Absent

  definition tariff_origin equals
    if liquidation_status = Determined then
      Present content
        (if regional_tariff_applies then GaliciaRegionalTariff else StateTariff)
    else Absent

  definition gross_tax equals
    if liquidation_status = Determined then Present content applicable_gross_tax else Absent

  definition multiplier_coefficient equals
    if liquidation_status = Determined then Present content applicable_coefficient else Absent

  definition tax_liability equals
    if liquidation_status = Determined then Present content applicable_tax_liability else Absent
```

## 3. Casos sintéticos con los que se verifica la cadena

Todos los casos son inventados y sin datos personales; no son liquidaciones reales ni se presentan
ante la AEAT. Se prueban en `src/ccaa/tests/test_galicia_isd_ordinary_liquidation.catala_en.md`:

1. **Donación sujeta con escala y coeficiente gallegos.** Persona física, liberalidad y aceptación
   acreditadas, donación en escritura pública, grupo II, base imponible 100.000,00 y sin
   reducciones: escala del art. 9.b) gallega (5 % hasta 200.000) y coeficiente 1 del art. 10.
2. **Escala estatal y coeficiente estatal.** Los mismos hechos con `regional_scale_approved` y
   `regional_coefficients_approved` falsos: rige la escala del art. 21.2 y el coeficiente del art.
   22.2; una sola tarifa y un solo coeficiente.
3. **Escala gallega con coeficiente estatal.** Escala aprobada y coeficientes no aprobados: la
   cuota íntegra es la gallega y el coeficiente, el estatal del art. 22.2.
4. **Escala estatal con coeficiente autonómico.** Escala no aprobada y coeficientes aprobados: la
   cuota íntegra es la estatal y el coeficiente, el gallego del art. 10. El caso discrimina porque
   el coeficiente gallego del grupo II es 1 y el estatal con patrimonio de 500.000,00 es 1,0500.
5. **Venta onerosa a persona física.** `onerous_consideration_paid`: la clasificación publica
   `OnerousTransmission`, el estado es `Indeterminate` y las seis magnitudes `Absent`; no se deduce
   una donación de la condición del perceptor.
6. **Pago de una deuda exigible o retribución.** Méritos o servicios con deuda exigible: la
   clasificación publica `PayableServicePayment`, el estado es `Indeterminate` y no hay importes.
7. **Donación remuneratoria del art. 619 CC.** Méritos o servicios sin deuda exigible y con
   aceptación: la clasificación publica `RemuneratoryInterVivos` y la liquidación se determina como
   la del caso 1.
8. **Adquirente persona jurídica.** Hechos de donación y `recipient_is_legal_person` verdadero:
   `NotSubjectArticle3Two`, sin importes.
9. **Ente sin personalidad jurídica.** Ninguna de las dos condiciones del perceptor: el modelo no
   lo trata como sociedad y publica `Indeterminate` sin importes.
10. **Hechos contradictorios.** Persona jurídica y persona física a la vez: `Indeterminate`, sin
    elegir un desenlace por precedencia.
11. **Fuera del dominio territorial.** Obligación real, inmueble en el extranjero, no residente o
    normativa autonómica no aplicable: `Indeterminate`, sin aplicar la tarifa estatal por defecto.
12. **Negocio gratuito residual.** Sin liberalidad ni aceptación acreditadas la clasificación
    publica `OtherGratuitousInterVivos`: la tarifa gallega no tiene una lectura cerrada y el estado
    es `Indeterminate` (ADR 042 §2.4).
13. **`mortis causa` y seguro sobre la vida.** La clasificación publica
    `SuccessionOrLifeInsurance`: está sujeto al ISD, pero no es la donación «inter vivos» que este
    adaptador liquida.
14. **Fronteras de la base liquidable.** La base imponible se prueba en `$0`, `$0.01` y un importe
    negativo fuera de dominio, y la base liquidable en el mismo punto para fijar que el adaptador no
    recorta ninguna de las dos (`ADR 003` §4.1 y §4.4).
