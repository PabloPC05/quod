> Using Filing_obligation_and_modelo100
> Using Madrid_regional_settlement
> Using Madrid_regional_gross_tax
> Using Madrid_taxpayer_and_ascendants_minimum
> Using Madrid_descendants_minimum
> Using Madrid_disability_minimum
> Using Minimo_personal
> Using Tax_bases_integration
> Using Tax_base_reductions
> Using State_gross_tax
> Using Fiscal_types
> Using Joint_filing

# Golden test — Wave Gate 2A: la cadena completa de un residente en Madrid, de las rentas al Modelo 100

Segundo caso autonómico de extremo a extremo. Arranca de las rentas, pasa por la cadena estatal
(arts. 45 a 49, 50 a 55, 62, 63.1, 66.1, 67 y 79 LIRPF) y por la autonómica cerrada en la Oleada 2
(arts. 56.3, 73, 74, 75, 76 y 77 LIRPF con el Decreto Legislativo 1/2010 de la Comunidad de Madrid) y
termina en `Filing_obligation_and_modelo100.Modelo100StateReturn`. Ninguna cuota ni ningún mínimo se
teclea: el mínimo autonómico se compone en `Madrid_regional_gross_tax.MadridGrossTax` desde sus cuatro
tickets (`Madrid_taxpayer_and_ascendants_minimum`, `Madrid_descendants_minimum`,
`Madrid_disability_minimum`) y las tres magnitudes que el integrador recibe de la comunidad entran
encadenadas desde `Madrid_regional_settlement.MadridRegionalSettlement` (W2-M-18) con sub-*scopes*.

Las dos rentas del supuesto se declaran **una sola vez**, como salidas de este *scope*, y de ellas
comen las dos cadenas: la que `Modelo100StateReturn` resuelve por dentro y la que este fichero
construye con `Tax_bases_integration` y `Tax_base_reductions` para alimentar la comunidad. El reparto
del trabajo es el del integrador: el *scope* autonómico no recalcula bases ni mínimos estatales, y el
estatal no recalcula la cuota autonómica. Las dos cadenas se declaran por separado porque un
sub-*scope* de Catala solo deja leer sus salidas, y encadenar `declaracion → liquidacion` y
`liquidacion → declaracion` sería una dependencia cíclica; los dos caminos parten de las mismas
rentas y el test comprueba que llegan a las mismas bases y a las mismas cuotas.

## 1. Fuente de las cifras

El Manual práctico de Renta 2025 publica las tablas de la Comunidad de Madrid y **no publica un ejemplo
completo de liquidación para esa Comunidad**: el único ejemplo de cuota íntegra con las dos escalas es
el de don A.B.C., residente en Aragón (capítulo 15, «Ejemplo práctico: cálculo de las cuotas íntegras
estatal y autonómica»), los seis ejemplos del capítulo 14 son de Cantabria, Comunitat Valenciana,
Aragón, Andalucía, Illes Balears y La Rioja, y los dos ejemplos del capítulo 18 con contribuyentes
madrileños (doña LMP y doña CRM) cuantifican la deducción por obtención de rendimientos del trabajo de
la disposición adicional 61.ª, que es una deducción de la cuota diferencial y no publica ninguna cuota
de la cadena. El caso se construye por tanto con las tablas publicadas: **cada cifra de este fichero
es o una celda impresa del Manual o una operación aritmética de celdas impresas, y se indica cuál en el
comentario de la aserción**. Las únicas magnitudes que no salen de una tabla son las rentas de partida
y las bases liquidables, que son los datos del supuesto (apartado 2).

Manual práctico de Renta 2025, Parte 1 (ejercicio de la fuente: 2025), fijado en el PDF
<https://sede.agenciatributaria.gob.es/static_files/Sede/Biblioteca/Manual/Practicos/IRPF/IRPF-2025/ManualRenta2025Parte1_es_es.pdf>
y en las páginas de los capítulos:

- Capítulo 14, «Mínimo del contribuyente», cuantía aplicable: 5.550 euros, pág. 1068 —
  <https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c14-adecuacion-impuesto-circunstancias-personales.html>.
- Capítulo 14, «Comunidad de Madrid: Importes del mínimo personal y familiar», arts. 2, 2 bis, 2 ter y
  2 quater del Decreto Legislativo 1/2010 (mínimo del contribuyente, 5.956,65 euros), págs. 1089-1090.
- Capítulo 15, «Gravamen de la base liquidable general → Gravamen estatal», escala del art. 63.1
  aplicable con independencia del lugar de residencia, pág. 1120.
- Capítulo 15, «Gravamen de la base liquidable general → Gravamen autonómico → Comunidad de Madrid»,
  escala del art. 1 del Decreto Legislativo 1/2010, pág. 1128.
- Capítulo 15, «Gravamen de la base liquidable del ahorro», escalas de los arts. 66.1 y 76 LIRPF,
  pág. 1131 —
  <https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c15-calculo-impuesto-determinacion-cuotas-integras.html>.
- Capítulo 15, «Introducción», fases 1.ª a 4.ª del gravamen de la base liquidable general
  (arts. 63.1.2.º y 74.1.2.º), pág. 1119.

El fichero JSON gemelo es
`tests/golden_aeat/aeat_manual_madrid_cuota_liquida_autonomica.json`.

El ejercicio modelado es **2026** y el Manual es de 2025. Antes de usar las tablas se ha comprobado,
parámetro a parámetro, que los tramos del art. 63.1 y del art. 66.1 LIRPF, la escala madrileña del
art. 1 del Decreto Legislativo 1/2010 y los importes del mínimo de los arts. 2, 2 bis, 2 ter y 2 quater
son idénticos en el texto fijado en `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` y en
`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, que es el que ejecuta el motor: la escala madrileña
del módulo tiene los mismos cinco tramos (13.362,22 / 19.004,63 / 35.425,68 / 57.320,40 y 20,50 por
100 en adelante) y el mínimo general madrileño son los mismos 5.956,65 euros. Ninguno de los
artículos usados figura entre los ocho preceptos con redacción de efectos 1 de enero de 2027 que
enumera `sources/README.md`.

## 2. El supuesto y las cifras que se comprueban

Don A.M.R., residente en la Comunidad de Madrid, 41 años a la fecha de devengo (15-06-1985),
declaración individual, sin descendientes, ascendientes ni discapacidad. Sus rentas son **35.425,68**
euros de rendimiento neto del trabajo —única renta de la base general, sin reducciones de los arts. 50
a 55— y **6.000,00** euros de rendimiento neto del capital mobiliario. Las dos bases liquidables son
esas dos cifras.

35.425,68 es el límite del cuarto tramo de la escala madrileña del art. 1, cuya cuota íntegra publica
el Manual: 3.841,42. Esa base **no** es un límite de la escala estatal (cuyo cuarto tramo cierra en
35.200,00), de modo que la cuota estatal de la base es la única aritmética de tabla del caso:
4.362,75 de la celda de 35.200,00 más 225,68 × 18,50 % = 41,75 del exceso. La base del ahorro, 6.000,00,
es el límite del primer tramo de la escala del ahorro, con cuota publicada de 570.

| Magnitud | Origen de la cifra | Manual |
| :--- | :--- | :--- |
| Mínimo del contribuyente (estatal) | celda | 5.550,00, cap. 14, pág. 1068 |
| Mínimo del contribuyente (Madrid) | celda | 5.956,65, cap. 14, pág. 1089 |
| Ajuste del art. 56.3 | diferencia de dos celdas | 5.956,65 − 5.550,00 = 406,65 |
| Escala estatal del art. 63.1 sobre 35.425,68 | celda de 35.200,00 + exceso | 4.362,75 + 225,68 × 18,50 % = 4.404,50 |
| Escala estatal del art. 63.1 sobre 5.550,00 | operación de una celda | 5.550 × 9,50 % = 527,25 |
| Cuota íntegra general estatal | diferencia | 4.404,50 − 527,25 = 3.877,25 |
| Escala madrileña del art. 1 sobre 35.425,68 | celda | 3.841,42, cap. 15, pág. 1128 |
| Escala madrileña del art. 1 sobre 5.956,65 | operación de una celda | 5.956,65 × 8,50 % = 506,32 |
| Cuota íntegra general autonómica | diferencia | 3.841,42 − 506,32 = 3.335,10 |
| Gravamen del ahorro sobre 6.000,00, estatal y autonómico | celda | 570,00 en los dos, cap. 15, pág. 1131 |
| Cuota íntegra estatal | suma | 3.877,25 + 570,00 = 4.447,25 |
| Cuota íntegra autonómica | suma | 3.335,10 + 570,00 = 3.905,10 |
| Cuota íntegra general (art. 62) | suma | 3.877,25 + 3.335,10 = 7.212,35 |
| Cuota íntegra del ahorro (art. 62) | suma | 570,00 + 570,00 = 1.140,00 |
| Cuota íntegra total | suma | 8.352,35 |
| Cuota líquida estatal | art. 67.1 sin deducciones | 4.447,25 |
| Cuota líquida autonómica | art. 77.1 sin deducciones | 3.905,10 |
| Cuota líquida total | suma de las dos (art. 79) | 8.352,35 |

**Decisión de modelado declarada.** El caso no aplica ninguna deducción de la cuota: ni de los
apartados 1 y 6 del art. 68, ni de los apartados 2 a 5 —cuyo 50 por ciento resta el art. 67.1.b) a la
cuota estatal y el otro 50 por ciento el art. 77.1.a) a la autonómica—, ni de las disposiciones
adicionales 50.ª y 58.ª, ni autonómicas. Por eso la cuota líquida de cada nivel coincide con su cuota
íntegra y la identidad del art. 79 se comprueba sin restas. No se añaden deducciones porque las
deducciones autonómicas madrileñas exigen hechos (nacimiento, acogimiento, escolarización, vivienda)
que el Manual no documenta para un supuesto completo y **ningún importe de este fichero puede quedar
inventado**; la estructura del art. 77.1 y el reparto del 50 por ciento están fijados en las fronteras
de `test_madrid_regional_settlement.catala_en.md` (W2-M-18). Los ceros del caso son los del art. 80.1
(no hay rentas extranjeras) y los del art. 79.b) a e) (no hay retenciones ni pagos a cuenta).

```catala
#[test]
declaration scope Test_Golden_Madrid_Modelo100_Cuota_Liquida_Autonomica:
  # Rentas del supuesto, declaradas una sola vez: de ellas comen las dos cadenas.
  output renta_neta_trabajo content money
  output renta_neta_capital_mobiliario content money
  output minimo_estatal scope Minimo_personal.TaxpayerPersonalAllowance
  output minimo_madrid_contribuyente scope
    Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
  output minimo_madrid_descendientes scope
    Madrid_descendants_minimum.MadridDescendantsAllowance
  output minimo_madrid_ascendientes scope
    Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
  output minimo_madrid_discapacidad scope
    Madrid_disability_minimum.MadridDisabilityAllowance
  output cuota_integra_madrid scope Madrid_regional_gross_tax.MadridGrossTax
  output minimo scope Minimo_personal.TotalPersonalAndFamilyAllowance
  output base_general scope Tax_bases_integration.GeneralTaxBase
  output base_ahorro scope Tax_bases_integration.SavingsTaxBase
  output bases scope Tax_base_reductions.TaxableBases
  output cuota_integra_estatal scope State_gross_tax.StateGrossTax
  output liquidacion scope Madrid_regional_settlement.MadridRegionalSettlement
  output declaracion scope Filing_obligation_and_modelo100.Modelo100StateReturn

scope Test_Golden_Madrid_Modelo100_Cuota_Liquida_Autonomica:
  # Rentas del supuesto: 35.425,68 de rendimiento neto del trabajo y 6.000,00 de rendimiento neto del
  # capital mobiliario. Las dos se declaran aquí y en ningún otro sitio.
  definition renta_neta_trabajo equals $35,425.68
  definition renta_neta_capital_mobiliario equals $6,000.00

  # Art. 57.1 y art. 61.3.ª LIRPF: 5.550 euros con carácter general, determinados a la fecha de
  # devengo. Don A.M.R. tiene 41 años el 31-12-2026, así que no procede el incremento por edad.
  definition minimo_estatal.taxpayer_birth_date equals |1985-06-15|
  definition minimo_estatal.accrual_date equals |2026-12-31|

  # Art. 2 a) y b) del Decreto Legislativo 1/2010: 5.956,65 euros anuales con carácter general, sin los
  # aumentos por edad (1.234,26 euros) ni por 75 años (1.502,58 euros), que no concurren.
  definition minimo_madrid_contribuyente.taxpayer_birth_date equals |1985-06-15|
  definition minimo_madrid_contribuyente.accrual_date equals |2026-12-31|

  # Art. 2 bis: el caso no tiene descendientes, así que la lista del art. 58 llega vacía.
  definition minimo_madrid_descendientes.accrual_date equals |2026-12-31|
  definition minimo_madrid_descendientes.allowance_generating_descendants equals []

  # Art. 2 ter: el caso no tiene ascendientes.
  definition minimo_madrid_ascendientes.accrual_date equals |2026-12-31|
  definition minimo_madrid_ascendientes.allowance_generating_ascendants equals []

  # Art. 2 quater: sin discapacidad del contribuyente ni de ascendientes o descendientes, y sin
  # necesidad de ayuda de terceras personas.
  definition minimo_madrid_discapacidad.taxpayer_disability_level equals None
  definition minimo_madrid_discapacidad.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition minimo_madrid_discapacidad.allowance_generating_descendants equals []
  definition minimo_madrid_discapacidad.allowance_generating_ascendants equals []

  # Arts. 45 y 46 LIRPF: base imponible general de 35.425,68, con el rendimiento neto del trabajo como
  # única renta y todos los demás sumandos a cero.
  definition base_general.net_employment_income equals renta_neta_trabajo
  definition base_general.net_real_estate_income equals $0.00
  definition base_general.net_general_movable_capital_income equals $0.00
  definition base_general.business_net_income_after_reductions equals $0.00
  definition base_general.imputed_real_estate_income equals $0.00
  definition base_general.cfc_imputed_income equals $0.00
  definition base_general.image_rights_imputed_income equals $0.00
  definition base_general.tax_haven_iic_imputed_income equals $0.00
  definition base_general.corporate_transparency_imputed_income equals $0.00
  definition base_general.excess_related_party_income equals $0.00
  definition base_general.general_capital_gain_or_loss equals $0.00
  definition base_general.pending_capital_losses_from_prior_years equals $0.00

  # Art. 49 LIRPF: base imponible del ahorro de 6.000,00, el rendimiento neto del capital mobiliario.
  definition base_ahorro.net_movable_capital_income equals renta_neta_capital_mobiliario
  definition base_ahorro.excess_related_party_income equals $0.00
  definition base_ahorro.savings_capital_gain_or_loss equals $0.00
  definition base_ahorro.pending_movable_capital_income_loss_from_prior_years equals $0.00
  definition base_ahorro.pending_savings_capital_loss_from_prior_years equals $0.00

  # Arts. 50 a 55 y 84: tributación individual y sin reducciones de la base imponible, de modo que las
  # bases liquidables son las bases imponibles.
  definition bases.general_tax_base equals base_general.general_tax_base
  definition bases.savings_tax_base equals base_ahorro.savings_tax_base
  definition bases.filing_mode equals Individual
  definition bases.family_unit_modality equals NotInFamilyUnit
  definition bases.lives_with_parent_of_a_member_child equals false
  definition bases.prevision_social_reduction equals $0.00
  definition bases.disability_plan_reduction equals $0.00
  definition bases.protected_patrimony_reduction equals $0.00
  definition bases.compensatory_pension_and_alimony_reduction equals $0.00
  definition bases.professional_athletes_mutuality_reduction equals $0.00

  # Arts. 73 a 76 LIRPF y arts. 1, 2, 2 bis, 2 ter y 2 quater: la cuota íntegra autonómica de cada tipo
  # de renta, con los cuatro mínimos madrileños encadenados desde sus tickets.
  definition cuota_integra_madrid.general_taxable_base equals bases.general_taxable_base
  definition cuota_integra_madrid.savings_taxable_base equals bases.savings_taxable_base
  definition cuota_integra_madrid.regional_taxpayer_personal_allowance equals
    minimo_madrid_contribuyente.regional_taxpayer_personal_allowance
  definition cuota_integra_madrid.regional_descendants_allowance equals
    minimo_madrid_descendientes.regional_descendants_allowance
  definition cuota_integra_madrid.regional_ascendants_allowance equals
    minimo_madrid_ascendientes.regional_ascendants_allowance
  definition cuota_integra_madrid.regional_disability_allowance equals
    minimo_madrid_discapacidad.regional_disability_allowance
  definition cuota_integra_madrid.food_annuities_to_children equals $0.00
  definition cuota_integra_madrid.children_entitled_to_descendants_allowance equals false

  # Arts. 57 a 60 LIRPF: los cuatro mínimos estatales del caso, con el mismo contribuyente y sin
  # descendientes, ascendientes ni discapacidad.
  definition minimo.taxpayer_personal_allowance equals
    minimo_estatal.taxpayer_personal_allowance
  definition minimo.descendants_allowance equals $0.00
  definition minimo.ascendants_allowance equals $0.00
  definition minimo.disability_allowance equals $0.00
  # Art. 56.3 LIRPF: el ajuste que publica el cierre autonómico, encadenado y no tecleado.
  definition minimo.regional_allowance_adjustment equals
    liquidacion.regional_allowance_adjustment

  # Arts. 73 y 77 LIRPF: el cierre autonómico recibe la cuota íntegra de cada tipo de renta y el mínimo
  # que compone `MadridGrossTax`; el 50 por ciento de las deducciones de los apartados 2 a 5 del
  # art. 68 y el agregado de deducciones autonómicas están en cero, como se declara en el apartado 2.
  definition liquidacion.general_base_regional_gross_tax equals
    cuota_integra_madrid.regional_general_gross_tax
  definition liquidacion.savings_base_regional_gross_tax equals
    cuota_integra_madrid.regional_savings_gross_tax
  definition liquidacion.regional_personal_and_family_allowance equals
    cuota_integra_madrid.regional_personal_and_family_allowance
  definition liquidacion.state_personal_and_family_allowance equals
    minimo_estatal.taxpayer_personal_allowance
  definition liquidacion.article_68_2_to_68_5_deductions equals $0.00
  definition liquidacion.total_regional_deductions equals $0.00

  # Arts. 45 a 79 LIRPF: la cadena completa del integrador, alimentada con las mismas dos rentas.
  definition declaracion.net_employment_income equals renta_neta_trabajo
  definition declaracion.net_real_estate_income equals $0.00
  definition declaracion.net_general_movable_capital_income equals $0.00
  definition declaracion.business_net_income_after_reductions equals $0.00
  definition declaracion.imputed_real_estate_income equals $0.00
  definition declaracion.cfc_imputed_income equals $0.00
  definition declaracion.image_rights_imputed_income equals $0.00
  definition declaracion.tax_haven_iic_imputed_income equals $0.00
  definition declaracion.corporate_transparency_imputed_income equals $0.00
  definition declaracion.excess_related_party_income equals $0.00
  definition declaracion.general_capital_gain_or_loss equals $0.00
  definition declaracion.pending_capital_losses_from_prior_years equals $0.00
  definition declaracion.net_movable_capital_income equals renta_neta_capital_mobiliario
  definition declaracion.savings_capital_gain_or_loss equals $0.00
  definition declaracion.pending_movable_capital_income_loss_from_prior_years equals $0.00
  definition declaracion.pending_savings_capital_loss_from_prior_years equals $0.00
  definition declaracion.filing_mode equals Individual
  definition declaracion.family_unit_modality equals NotInFamilyUnit
  definition declaracion.lives_with_parent_of_a_member_child equals false
  definition declaracion.prevision_social_reduction equals $0.00
  definition declaracion.disability_plan_reduction equals $0.00
  definition declaracion.protected_patrimony_reduction equals $0.00
  definition declaracion.compensatory_pension_and_alimony_reduction equals $0.00
  definition declaracion.professional_athletes_mutuality_reduction equals $0.00

  # Art. 56.2 LIRPF: el mínimo estatal antes de la modulación del art. 56.3, encadenado desde
  # Minimo_personal. El total del mínimo personal y familiar es el mínimo madrileño de los arts. 2 a
  # 2 quater.
  definition declaracion.state_personal_and_family_allowance equals
    minimo.state_personal_and_family_allowance
  definition declaracion.food_annuities_to_children equals $0.00
  definition declaracion.children_entitled_to_descendants_allowance equals false

  # Arts. 67.1, 77.1, DA 50.ª y DA 58.ª: ninguna deducción de la cuota, como se explica en el
  # apartado 2.
  definition declaracion.article_68_1_and_68_6_deductions equals $0.00
  definition declaracion.article_68_2_to_68_5_deductions equals $0.00
  definition declaracion.energy_efficiency_housing_deduction equals $0.00
  definition declaracion.electric_vehicle_and_charging_point_deduction equals $0.00

  # Arts. 62, 76 y 79 LIRPF: las tres magnitudes autonómicas que el integrador recibe, tomadas de su
  # productor y no tecleadas.
  definition declaracion.regional_general_gross_tax equals
    liquidacion.regional_general_gross_tax
  definition declaracion.regional_savings_gross_tax equals
    liquidacion.regional_savings_gross_tax
  definition declaracion.regional_net_tax_liability equals
    liquidacion.regional_net_tax_liability

  # Arts. 62, 63.1 y 66.1 LIRPF: la cuota íntegra estatal por tipo de renta, con la misma base
  # liquidable y el mismo mínimo que recibe el integrador.
  definition cuota_integra_estatal.general_taxable_base equals
    declaracion.general_taxable_base
  definition cuota_integra_estatal.savings_taxable_base equals
    declaracion.savings_taxable_base
  definition cuota_integra_estatal.state_personal_and_family_allowance equals
    minimo.state_personal_and_family_allowance
  definition cuota_integra_estatal.food_annuities_to_children equals $0.00
  definition cuota_integra_estatal.children_entitled_to_descendants_allowance equals false

  # Art. 80.1 LIRPF: sin rentas obtenidas ni gravadas en el extranjero, no hay deducción por doble
  # imposición internacional en ninguno de los dos tipos de renta.
  definition declaracion.foreign_tax_paid_general equals $0.00
  definition declaracion.foreign_tax_paid_savings equals $0.00
  definition declaracion.foreign_income_general equals $0.00
  definition declaracion.foreign_income_savings equals $0.00
  # Art. 80.1.b) y 80.2: componentes positivos de la base imponible de cada tipo, que son las dos
  # bases imponibles del caso porque todos sus componentes son positivos.
  definition declaracion.positive_income_components_general equals renta_neta_trabajo
  definition declaracion.positive_income_components_savings equals
    renta_neta_capital_mobiliario

  # Art. 79.b) a e) LIRPF: sin deducciones de los arts. 91 y 92 ni retenciones, ingresos a cuenta o
  # pagos fraccionados en el supuesto. Arts. 81 y 81 bis: sin deducciones que minoren la cuota
  # diferencial.
  definition declaracion.article_91_and_92_deductions equals $0.00
  definition declaracion.withholdings_art_99_11 equals $0.00
  definition declaracion.prior_regime_payments_on_residence_change equals $0.00
  definition declaracion.withholdings_and_payments_on_account equals $0.00
  definition declaracion.maternity_deduction_against_final_tax_due equals $0.00
  definition declaracion.large_family_and_disability_deduction_against_final_tax_due equals $0.00

  # Cap. 14, «Mínimo del contribuyente», pág. 1068: 5.550 euros con carácter general (art. 57.1).
  assertion minimo_estatal.taxpayer_personal_allowance = $5,550.00

  # Cap. 14, «Comunidad de Madrid: Importes del mínimo personal y familiar», pág. 1089: «5.956,65 euros
  # anuales con carácter general» (art. 2 del Decreto Legislativo 1/2010). Sin descendientes,
  # ascendientes ni discapacidad, los otros tres mínimos son cero y el total coincide con el del
  # contribuyente.
  assertion minimo_madrid_contribuyente.regional_taxpayer_personal_allowance = $5,956.65
  assertion minimo_madrid_descendientes.regional_descendants_allowance = $0.00
  assertion minimo_madrid_ascendientes.regional_ascendants_allowance = $0.00
  assertion minimo_madrid_discapacidad.regional_disability_allowance = $0.00
  assertion cuota_integra_madrid.regional_personal_and_family_allowance = $5,956.65

  # Art. 56.3 LIRPF y cap. 15, «Introducción», fase 3.ª, pág. 1119: el mínimo del gravamen autonómico
  # sustituye al estatal y el ajuste es la diferencia de las dos celdas, 5.956,65 − 5.550,00.
  assertion minimo.state_personal_and_family_allowance = $5,550.00
  assertion minimo.total_personal_and_family_allowance = $5,956.65
  assertion liquidacion.regional_allowance_adjustment = $406.65

  # Arts. 45, 46, 49 y 50: las dos bases imponibles y las dos bases liquidables, por las dos cadenas
  # (la del integrador y la que alimenta a la comunidad), que tienen que coincidir.
  assertion base_general.general_tax_base = $35,425.68
  assertion base_ahorro.savings_tax_base = $6,000.00
  assertion bases.general_taxable_base = $35,425.68
  assertion bases.savings_taxable_base = $6,000.00
  assertion declaracion.general_tax_base = $35,425.68
  assertion declaracion.savings_tax_base = $6,000.00
  assertion declaracion.general_taxable_base = $35,425.68
  assertion declaracion.savings_taxable_base = $6,000.00
  assertion declaracion.total_taxable_base = $41,425.68

  # Art. 56.2 LIRPF: la base liquidable general (35.425,68) supera el mínimo autonómico (5.956,65) y el
  # estatal (5.550,00), así que los dos mínimos forman parte de ella en su integridad y no queda
  # remanente en el ahorro.
  assertion cuota_integra_madrid.minimum_in_general_base = $5,956.65
  assertion cuota_integra_madrid.minimum_in_savings_base = $0.00
  assertion cuota_integra_estatal.minimum_in_general_base = $5,550.00
  assertion cuota_integra_estatal.minimum_in_savings_base = $0.00

  # Art. 63.1 LIRPF, cap. 15, pág. 1120: la base 35.425,68 excede en 225,68 euros el cierre del cuarto
  # tramo (35.200,00), cuya cuota íntegra publicada es 4.362,75; el exceso se grava al 18,50 por 100 y
  # da 41,75. El mínimo 5.550,00 cae en el primer tramo, al 9,50 por 100, y da 527,25. Cuota íntegra
  # general estatal = 4.404,50 − 527,25.
  assertion cuota_integra_estatal.general_base_gross_tax = $3,877.25

  # Arts. 66.1 y 76 LIRPF, cap. 15, pág. 1131: 6.000,00 es el cierre del primer tramo de la escala del
  # ahorro, cuya cuota publicada es 570, y no hay remanente del mínimo en esa base, así que la cuota
  # del ahorro es la celda.
  assertion cuota_integra_estatal.savings_base_gross_tax = $570.00
  assertion cuota_integra_estatal.state_gross_tax = $4,447.25
  assertion declaracion.state_gross_tax = $4,447.25

  # Art. 1 del Decreto Legislativo 1/2010, cap. 15, pág. 1128: 35.425,68 es el cierre del cuarto tramo
  # de la tabla madrileña, con cuota íntegra publicada de 3.841,42. El mínimo autonómico 5.956,65 cae
  # en el primer tramo, al 8,50 por 100: 5.956,65 × 8,50 % = 506,31525 -> 506,32. Cuota íntegra general
  # autonómica = 3.841,42 − 506,32.
  assertion cuota_integra_madrid.regional_general_gross_tax = $3,335.10
  # Art. 76 LIRPF: la escala del ahorro no está cedida, así que la cuota autonómica del ahorro es la
  # misma celda de 570,00.
  assertion cuota_integra_madrid.regional_savings_gross_tax = $570.00
  assertion cuota_integra_madrid.regional_gross_tax = $3,905.10

  # Art. 62 LIRPF: cuota íntegra de cada tipo de renta, estatal de un lado y autonómica del otro, y la
  # suma de las dos mitades del art. 73.
  assertion declaracion.general_gross_tax = $7,212.35
  assertion declaracion.savings_gross_tax = $1,140.00
  assertion declaracion.total_gross_tax = $8,352.35

  # Arts. 67.1 y 77.1: cuota líquida estatal y autonómica, ambas iguales a su cuota íntegra porque el
  # caso no aplica deducciones de la cuota.
  assertion declaracion.state_net_tax_liability_art_67 = $4,447.25
  assertion declaracion.state_net_tax_liability = $4,447.25
  assertion liquidacion.regional_net_tax_liability = $3,905.10

  # Art. 79 LIRPF: cuota líquida total = cuota líquida estatal + cuota líquida autonómica.
  assertion declaracion.state_net_tax_liability
    + liquidacion.regional_net_tax_liability = $8,352.35
  assertion declaracion.total_net_tax_liability = $8,352.35

  # Arts. 62 y 79: la cuota íntegra de cada tipo de renta es la estatal más la autonómica y la íntegra
  # total es la suma de las dos, de modo que las dos descomposiciones cuadran con la misma cifra.
  assertion cuota_integra_estatal.general_base_gross_tax
    + cuota_integra_madrid.regional_general_gross_tax = $7,212.35
  assertion cuota_integra_estatal.savings_base_gross_tax
    + cuota_integra_madrid.regional_savings_gross_tax = $1,140.00
  assertion cuota_integra_estatal.state_gross_tax
    + cuota_integra_madrid.regional_gross_tax = $8,352.35

  # Arts. 79 y 97.1 LIRPF: sin rentas en el extranjero, sin otras deducciones y sin pagos a cuenta, la
  # cuota diferencial y el resultado de la declaración coinciden con la cuota líquida total.
  assertion declaracion.international_double_taxation_deduction = $0.00
  assertion declaracion.payments_on_account = $0.00
  assertion declaracion.final_tax_due = $8,352.35
  assertion declaracion.self_assessment_result = $8,352.35
```
