> Module Galicia_isd_ordinary_liquidation
> Using Isd_donation_taxpayer
> Using Isd_donation_taxable_base
> Using Isd_donation_reductions
> Using Isd_state_tariff_and_tax
> Using Galicia_isd_tariff
> Using Galicia_isd_multiplier_coefficient

# Adaptador de la liquidación ordinaria de la donación: calificación, base imponible, base
# liquidable y cuota con **una sola** tarifa y **un solo** coeficiente

Este módulo no transcribe ningún precepto nuevo: encadena los *scope* ya congelados y auditados de
la donación para que el integrador tenga un punto único de liquidación ordinaria y no pueda sumar dos
tarifas por error. No es un ticket del Planner ni sustituye a los módulos que invoca; no declara nada
ante la AEAT y no eleva a `auditado` ninguno de los tickets que compone.

Cadena que publica, en el orden del articulado:

| Paso | Precepto | Módulo invocado |
| :--- | :--- | :--- |
| Calificación y sujeción | ISD arts. 3.2, 4 y 5.b) | `Isd_donation_taxpayer` (W5-ISD-02) |
| Base imponible | ISD art. 9.1.b), 16 y 17 | `Isd_donation_taxable_base` (W5-ISD-03) |
| Base liquidable | ISD art. 20; Ley 22/2009 art. 48.1.a) | `Isd_donation_reductions` (W5-ISD-04) |
| Cuota íntegra | ISD arts. 21 y 22; Galicia arts. 8 y 9 | `Isd_state_tariff_and_tax` (W5-ISD-05), `Galicia_isd_tariff` (W5-ISD-GA-05) |
| Cuota tributaria | ISD art. 22; Galicia art. 10 | `Isd_state_tariff_and_tax`, `Galicia_isd_multiplier_coefficient` (W5-ISD-GA-06) |

El adaptador está **acotado**: no recalcula el valor del bien (art. 9.2 y 9.3), ni el importe de las
cargas y deudas deducibles, ni el importe de cada reducción. Esos hechos entran ya determinados por
el llamador con los módulos de su ticket, igual que en el cierre autonómico de IRPF
(`Galicia_tax_liability`, W2-GA-15). Lo que sí decide aquí es lo que ningún módulo parcial decide:
qué tarifa rige y qué coeficiente se aplica, con una sola cuota como resultado.

```catala-metadata
# Adaptador de liquidación ordinaria de la donación (ISD arts. 3.2, 4, 5.b), 9.1.b), 20, 21 y 22;
# Decreto Legislativo 1/2011 de Galicia, arts. 8, 9 y 10; Ley 22/2009, art. 48.1). No crea
# preceptos: compone los scopes ya congelados y publica un resultado opcional, para que una
# adquisición no sujeta no entregue importes consumibles.
declaration enumeration IsdOrdinaryTariffOrigin:
  -- StateTariff
  -- GaliciaRegionalTariff

declaration scope GaliciaIsdOrdinaryLiquidation:
  # Calificación y sujeción (W5-ISD-02): los siete hechos del art. 5.b) y de las presunciones del
  # art. 4, tal como los declara `Isd_donation_taxpayer`.
  input recipient_is_physical_person content boolean
  input wealth_decrease_recorded_by_administration content boolean
  input related_party_wealth_increase_within_prescription content boolean
  input onerous_acquisition_by_ascendant_as_minor_representative content boolean
  input minor_had_sufficient_prior_means_and_applied_them content boolean
  input presumption_communicated_before_liquidation content boolean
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
  # patrimonio preexistente del art. 22 y los hechos que deciden qué normativa rige.
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input preexisting_wealth content money
  input regional_scale_approved content boolean
  input regional_coefficients_approved content boolean
  input real_obligation_to_contribute content boolean
  input real_estate_located_abroad content boolean
  input taxpayer_or_donor_not_resident content boolean
  input donation_formalized_in_public_deed content boolean
  taxpayer_scope scope Isd_donation_taxpayer.IsdDonationTaxpayer
  base_scope scope Isd_donation_taxable_base.IsdDonationTaxableBase
  reductions_scope scope Isd_donation_reductions.IsdDonationTaxableBaseReductions
  state_tariff_scope scope Isd_state_tariff_and_tax.IsdStateTariff
  state_coefficient_scope scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient
  regional_tariff_scope scope Galicia_isd_tariff.GaliciaIsdTariff
  regional_tax_scope scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability
  internal regional_tariff_applies content boolean
  internal regional_coefficient_applies content boolean
  internal applicable_gross_tax content money
  internal applicable_coefficient content decimal
  internal applicable_tax_liability content money
  # ISD arts. 3.2 y 5.b): la no sujeción del adquirente persona jurídica y la clase del sujeto, que
  # publica el scope de la calificación. `subject_to_tax` es la puerta del resultado.
  output taxpayer_kind content Isd_donation_taxpayer.IsdDonationTaxpayerKind
  output subject_to_tax content boolean
  # ISD arts. 21.1, 21.2 y 21.3: la cuota íntegra es la de la escala que rige, estatal o gallega,
  # nunca la suma de las dos. Las seis magnitudes son `optional` y valen `Absent` cuando no hay
  # sujeto: sin contribuyente no hay liquidación que consumir (ADR 042 §1.3).
  output taxable_base content optional of money
  output taxable_base_after_reductions content optional of money
  output tariff_origin content optional of IsdOrdinaryTariffOrigin
  output gross_tax content optional of money
  output multiplier_coefficient content optional of decimal
  output tax_liability content optional of money
```

## 1. Qué decide el adaptador y qué no

1. **Una sola tarifa.** La cuota íntegra sale de `IsdStateTariff` cuando rige la escala estatal
   (art. 21.2 y 21.3 ISD) y de `GaliciaIsdTariff` cuando rige la escala gallega (art. 21.1 ISD y
   art. 9 del Decreto Legislativo 1/2011). Las dos escalas se calculan, pero solo una entra en
   `applicable_gross_tax`: sumarlas gravaría dos veces la misma base liquidable.
2. **Un solo coeficiente.** El coeficiente sale de `GaliciaIsdMultiplierCoefficient` cuando la
   Comunidad aprobó el suyo y su normativa rige (art. 10 del texto gallego y art. 22.1 ISD) y de
   `IsdMultiplierCoefficient` en los demás casos (art. 22.2 ISD). La cuota tributaria es la del
   coeficiente aplicable sobre la cuota íntegra aplicable, no la de cada tabla por separado.
3. **La puerta de la sujeción es la del art. 3.2.** Con un adquirente persona jurídica,
   `taxpayer_kind` publica `LegalEntityNotSubjectArticle3Two` y las seis magnitudes de la
   liquidación quedan en `Absent`: el
   adaptador no entrega una cuota cero ni una base consumible de un incremento que la ley declara no
   sujeto (`ADR 042` §1.3). Los hechos del llamador no se ocultan: la presunción del art. 4 sigue
   publicándose en el *scope* de la calificación, que este adaptador no duplica.
4. **Los importes de entrada son legales y llegan ya determinados.** El valor del bien (art. 9.2 y
   9.3), las cargas y deudas (arts. 16 y 17) y cada reducción (art. 20) entran calculados por los
   *scope* de su ticket. El adaptador no infla ni recorta ninguno: los pasa tal cual, y un importe
   fuera de dominio es un error de quien llama (`ADR 003` §4.4).
5. **Un único redondeo por magnitud compuesta.** El adaptador no practica ninguna operación
   aritmética propia: suma lo que ya viene redondeado al céntimo y elige entre dos magnitudes ya
   calculadas, de modo que no introduce un segundo redondeo (`ADR 003` §3.d, `AGENTS.md` §5.4).

## 2. Contrato para el integrador

- **Entradas**: los siete hechos de `IsdDonationTaxpayer`, los tres importes de
  `IsdDonationTaxableBase`, las dos listas de reducciones con sus dos banderas del art. 20.5, el
  grupo del art. 20.2, el patrimonio preexistente del art. 22 y los cinco hechos de tarifa (escala
  autonómica aprobada, normativa autonómica aplicable, coeficientes aprobados, obligación real,
  inmueble en el extranjero, no residente) más la forma de la donación del art. 9.b) gallego.
- **Salidas**: `taxpayer_kind` y `subject_to_tax` (siempre) y las seis magnitudes de la
  liquidación (`taxable_base`, `taxable_base_after_reductions`, `tariff_origin`, `gross_tax`,
  `multiplier_coefficient` y `tax_liability`), que son `Absent` cuando no hay sujeto. El integrador
  consume las seis solo si `subject_to_tax` es verdadero.
- **No consume `engine/`**: el adaptador no importa, no escribe y no depende de los módulos de
  carga fiscal total; su contrato es el de este fichero y el de los *scope* que invoca. Un cambio en
  `engine/` no lo afecta, y un cambio en sus entradas es un cambio de contrato que el integrador
  tiene que versionar.
- **Límites heredados**: las reducciones llegan con las incompatibilidades resueltas por el
  llamador (`ADR 004` §2); el patrimonio preexistente se valora con las reglas del Impuesto sobre el
  Patrimonio y entra ya valorado (art. 22.3 ISD); los pactos sucesorios y las adquisiciones `mortis
  causa` quedan fuera de la Oleada 5B.

```catala
scope GaliciaIsdOrdinaryLiquidation:
  # ISD arts. 3.2, 4 y 5.b): la calificación y la sujeción las publica el scope de su ticket; el
  # adaptador no las recalcula (ADR 042 §1).
  definition taxpayer_scope.recipient_is_physical_person equals
    recipient_is_physical_person
  definition taxpayer_scope.wealth_decrease_recorded_by_administration equals
    wealth_decrease_recorded_by_administration
  definition taxpayer_scope.related_party_wealth_increase_within_prescription equals
    related_party_wealth_increase_within_prescription
  definition taxpayer_scope.onerous_acquisition_by_ascendant_as_minor_representative equals
    onerous_acquisition_by_ascendant_as_minor_representative
  definition taxpayer_scope.minor_had_sufficient_prior_means_and_applied_them equals
    minor_had_sufficient_prior_means_and_applied_them
  definition taxpayer_scope.presumption_communicated_before_liquidation equals
    presumption_communicated_before_liquidation
  definition taxpayer_scope.transferred_assets_and_rights_value equals
    asset_value
  definition taxpayer_kind equals taxpayer_scope.taxpayer_kind
  definition subject_to_tax equals
    not (taxpayer_kind = LegalEntityNotSubjectArticle3Two)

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

  # ISD arts. 21.1, 21.2 y 21.3: la escala autonómica rige cuando la Comunidad la ha aprobado, su
  # normativa resulta aplicable y no concurre ninguno de los supuestos del art. 21.3 —obligación
  # real, inmueble situado en el extranjero o sujeto no residente—. Es la lectura inversa de
  # `state_tariff_applies` de W5-ISD-05, que este adaptador no puede leer porque es `internal` de
  # su scope; la fórmula se repite aquí para que la decisión quede en un solo sitio visible.
  definition regional_tariff_applies equals
    regional_scale_approved
    and regional_regulation_applicable
    and not real_obligation_to_contribute
    and not real_estate_located_abroad
    and not taxpayer_or_donor_not_resident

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

  # ISD art. 22.1 y 22.2 y Galicia art. 10: el coeficiente autonómico rige cuando la Comunidad lo
  # aprobó y su normativa resulta aplicable a la donación; en los demás casos rige la tabla estatal.
  definition regional_coefficient_applies equals
    regional_tariff_applies and regional_coefficients_approved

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

  # ISD arts. 3.2 y 5.b): sin sujeto no hay liquidación que publicar. Cada magnitud es `Absent` y
  # no un importe, para que el integrador no pueda consumir una base ni una cuota de un incremento
  # no sujeto (ADR 042 §1.3).
  definition taxable_base equals
    if subject_to_tax then Present content base_scope.taxable_base else Absent

  definition taxable_base_after_reductions equals
    if subject_to_tax then Present content reductions_scope.taxable_base else Absent

  definition tariff_origin equals
    if subject_to_tax then
      Present content
        (if regional_tariff_applies then GaliciaRegionalTariff else StateTariff)
    else Absent

  definition gross_tax equals
    if subject_to_tax then Present content applicable_gross_tax else Absent

  definition multiplier_coefficient equals
    if subject_to_tax then Present content applicable_coefficient else Absent

  definition tax_liability equals
    if subject_to_tax then Present content applicable_tax_liability else Absent
```

## 3. Casos sintéticos con los que se verifica la cadena

Todos los casos son inventados y sin datos personales; no son liquidaciones reales ni se presentan
ante la AEAT. Se prueban en `src/ccaa/tests/test_galicia_isd_ordinary_liquidation.catala_en.md`:

1. **Donación sujeta con tarifa gallega.** Persona física, grupo II, donación en escritura pública,
   base imponible 100.000,00 y sin reducciones: escala del art. 9.b) gallega (5 % hasta 200.000) y
   coeficiente 1 del art. 10 → cuota igual a la de la escala.
2. **Donación sujeta con tarifa estatal.** Los mismos hechos con `regional_scale_approved` falso:
   rige la escala del art. 21.2 y la cuota es la estatal, no la gallega; una sola tarifa.
3. **Donación sujeta con coeficiente estatal.** Escala gallega aprobada y coeficientes no aprobados:
   la cuota íntegra es la gallega y el coeficiente, el estatal del art. 22.2.
4. **Adquirente persona jurídica.** Las seis magnitudes quedan en `Absent` y `subject_to_tax =
   false`, con los hechos del art. 4.2 afirmados: la no sujeción no se convierte en una donación
   gratuita ni en una cuota cero.
5. **Fronteras de la base liquidable.** La base imponible de partida se prueba en `$0`, `$0.01` y un
   importe negativo fuera de dominio, y la base liquidable en el mismo punto para fijar que el
   adaptador no recorta ninguna de las dos (`ADR 003` §4.1 y §4.4).
