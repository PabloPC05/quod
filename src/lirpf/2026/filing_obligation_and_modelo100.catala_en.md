> Module Filing_obligation_and_modelo100
> Using Fiscal_types
> Using Joint_filing
> Using Tax_bases_integration
> Using Tax_base_reductions
> Using State_gross_tax
> Using State_deductions
> Using Differential_deductions

# Ley 35/2006 (LIRPF) — Arts. 79, 96 y 97; Real Decreto 439/2007 (RIRPF) — Art. 61; AEAT — Modelo 100

El artículo 96 de la LIRPF fija quién está obligado a presentar la declaración del Impuesto y el artículo 61 del RIRPF la desarrolla; el artículo 79 define la cuota diferencial y el 97 la autoliquidación. Este módulo cierra la Oleada 1 con dos *scope*: `FilingObligation`, que decide si hay obligación de declarar, y `Modelo100StateReturn`, que encadena los módulos de rentas, bases, cuota íntegra y cuota líquida con los de la cuota diferencial y traslada las magnitudes resultantes a las casillas del Modelo 100.

Texto literal copiado sin modificar de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (LIRPF) y `sources/lirpf_35_2006/2026/BOE-A-2007-6820.md` (RIRPF). Ninguno de los preceptos usados tiene reformas con efectos 2027-01-01 (`sources/README.md`), así que la versión fijada en `2026/` es la redacción vigente durante 2026 y no se recurre a `pre2027/`. Se omiten las notas `<small>` de consolidación, que son historial de reformas y no texto articulado. El artículo 96.3 conserva la cifra de 15.876 euros: la modificación del apartado 3 por el Real Decreto-ley 9/2024 quedó sin efecto por la Resolución de 22 de enero de 2025, y el texto fijado es el que resulta de ella.

Los números de casilla del Modelo 100 **no están en `sources/`**: se toman de la sede de la AEAT y cada uno lleva su fuente y su ejercicio en §6. El de la cuota líquida estatal no se ha podido confirmar y queda en la tabla de «casilla pendiente de confirmar» (§6.2).

## 1. Artículo 96 LIRPF. Obligación de declarar

###### Artículo 96. Obligación de declarar.

1\. Los contribuyentes estarán obligados a presentar y suscribir declaración por este Impuesto, con los límites y condiciones que reglamentariamente se establezcan.

2\. No obstante, no tendrán que declarar los contribuyentes que obtengan rentas procedentes exclusivamente de las siguientes fuentes, en tributación individual o conjunta:

a) Rendimientos íntegros del trabajo, con el límite de 22.000 euros anuales.

b) Rendimientos íntegros del capital mobiliario y ganancias patrimoniales sometidos a retención o ingreso a cuenta, con el límite conjunto de 1.600 euros anuales.

Lo dispuesto en esta letra no será de aplicación respecto de las ganancias patrimoniales procedentes de transmisiones o reembolsos de acciones o participaciones de instituciones de inversión colectiva en las que la base de retención, conforme a lo que se establezca reglamentariamente, no proceda determinarla por la cuantía a integrar en la base imponible.

c) Rentas inmobiliarias imputadas en virtud del artículo 85 de esta Ley, rendimientos íntegros del capital mobiliario no sujetos a retención derivados de letras del Tesoro y subvenciones para la adquisición de viviendas de protección oficial o de precio tasado y demás ganancias patrimoniales derivadas de ayudas públicas, con el límite conjunto de 1.000 euros anuales.

En ningún caso tendrán que declarar los contribuyentes que obtengan exclusivamente rendimientos íntegros del trabajo, de capital o de actividades económicas, así como ganancias patrimoniales, con el límite conjunto de 1.000 euros anuales y pérdidas patrimoniales de cuantía inferior a 500 euros.

No obstante lo anterior, estarán en cualquier caso obligadas a declarar todas aquellas personas físicas que en cualquier momento del período impositivo hubieran estado de alta, como trabajadores por cuenta propia, en el Régimen Especial de Trabajadores por Cuenta Propia o Autónomos, o en el Régimen Especial de la Seguridad Social de los Trabajadores del Mar.

3\. El límite a que se refiere la letra a) del apartado 2 anterior será de 15.876 euros para los contribuyentes que perciban rendimientos íntegros del trabajo en los siguientes supuestos:

a) Cuando procedan de más de un pagador. No obstante, el límite será de 22.000 euros anuales en los siguientes supuestos:

1.º Si la suma de las cantidades percibidas del segundo y restantes pagadores, por orden de cuantía, no supera en su conjunto la cantidad de 1.500 euros anuales.

2.º Cuando se trate de contribuyentes cuyos únicos rendimientos del trabajo consistan en las prestaciones pasivas a que se refiere el artículo 17.2.a) de esta Ley y la determinación del tipo de retención aplicable se hubiera realizado de acuerdo con el procedimiento especial que reglamentariamente se establezca.

b) Cuando se perciban pensiones compensatorias del cónyuge o anualidades por alimentos diferentes de las previstas en el artículo 7 de esta ley.

c) Cuando el pagador de los rendimientos del trabajo no esté obligado a retener de acuerdo con lo previsto reglamentariamente.

d) Cuando se perciban rendimientos íntegros del trabajo sujetos a tipo fijo de retención.

4\. Estarán obligados a declarar en todo caso los contribuyentes que tengan derecho a deducción por doble imposición internacional o que realicen aportaciones a patrimonios protegidos de las personas con discapacidad, planes de pensiones, planes de previsión asegurados o mutualidades de previsión social, planes de previsión social empresarial y seguros de dependencia que reduzcan la base imponible, en las condiciones que se establezcan reglamentariamente.

5\. Los modelos de declaración se aprobarán por la persona titular del Ministerio de Hacienda y Función Pública, que establecerá la forma y plazos de su presentación.

## 2. Artículo 61 RIRPF. Obligación de declarar

###### Artículo 61. Obligación de declarar.

1\. Los contribuyentes estarán obligados a presentar y suscribir declaración por este Impuesto en los términos previstos en el artículo 96 de la Ley del Impuesto. A efectos de lo dispuesto en el apartado 4 de dicho artículo, estarán obligados a declarar en todo caso los contribuyentes que tengan derecho a deducción por doble imposición internacional o que realicen aportaciones a patrimonios protegidos de las personas con discapacidad, planes de pensiones, planes de previsión asegurados, planes de previsión social empresarial, seguros de dependencia o mutualidades de previsión social que reduzcan la base imponible, cuando ejerciten tal derecho.

2\. No tendrán que declarar, sin perjuicio de lo dispuesto en el apartado anterior, los contribuyentes que obtengan exclusivamente rendimientos del trabajo, del capital, de actividades económicas y ganancias patrimoniales, hasta un importe máximo conjunto de 1.000 euros anuales, y pérdidas patrimoniales de cuantía inferior a 500 euros, en tributación individual o conjunta

No obstante lo anterior, estarán en cualquier caso obligadas a declarar todas aquellas personas físicas que en cualquier momento del período impositivo hubieran estado de alta, como trabajadores por cuenta propia, en el Régimen Especial de Trabajadores por Cuenta Propia o Autónomos, o en el Régimen Especial de la Seguridad Social de los Trabajadores del Mar.

3\. Tampoco tendrán que declarar, sin perjuicio de lo dispuesto en los apartados anteriores, los contribuyentes que obtengan rentas procedentes exclusivamente de las siguientes fuentes, en tributación individual o conjunta:

A) Rendimientos íntegros del trabajo, con los siguientes límites:

1.º Con carácter general, 22.000 euros anuales, cuando procedan de un solo pagador. Este límite también se aplicará cuando se trate de contribuyentes que perciban rendimientos procedentes de más de un pagador y concurra cualquiera de las dos situaciones siguientes:

a) Que la suma de las cantidades percibidas del segundo y restantes pagadores, por orden de cuantía, no supere en su conjunto la cantidad de 1.500 euros anuales.

b) Que sus únicos rendimientos del trabajo consistan en las prestaciones pasivas a que se refiere el artículo 17.2.a) de la Ley del Impuesto y la determinación del tipo de retención aplicable se hubiera realizado de acuerdo con el procedimiento especial regulado en el artículo 89.A) de este reglamento.

2.º 15.000 euros anuales, cuando:

a) Procedan de más de un pagador, siempre que la suma de las cantidades percibidas del segundo y restantes pagadores, por orden de cuantía, superen en su conjunto la cantidad de 1.500 euros anuales.

b) Se perciban pensiones compensatorias del cónyuge o anualidades por alimentos diferentes de las previstas en el artículo 7, letra k), de la Ley del Impuesto.

c) El pagador de los rendimientos del trabajo no esté obligado a retener de acuerdo con lo previsto en el artículo 76 de este reglamento.

d) Cuando se perciban rendimientos íntegros del trabajo sujetos a los tipos fijos de retención previstos en los números 3.º y 4.º del artículo 80.1 de este reglamento.

B) Rendimientos íntegros del capital mobiliario y ganancias patrimoniales sometidos a retención o ingreso a cuenta, con el límite conjunto de 1.600 euros anuales. Lo dispuesto en esta letra no será de aplicación respecto de las ganancias patrimoniales procedentes de transmisiones o reembolsos de acciones o participaciones de instituciones de inversión colectiva en las que la base de retención, conforme a lo establecido en el apartado 2 del artículo 97 de este reglamento, no proceda determinarla por la cuantía a integrar en la base imponible.

C) Rentas inmobiliarias imputadas a las que se refiere el artículo 85 de la Ley del Impuesto, rendimientos íntegros del capital mobiliario no sujetos a retención derivados de Letras del Tesoro y subvenciones para la adquisición de viviendas de protección oficial o de precio tasado y demás ganancias patrimoniales derivadas de ayudas públicas, con el límite conjunto de 1.000 euros anuales.

4\. La presentación de la declaración, en los supuestos en que exista obligación de efectuarla, será necesaria para solicitar devoluciones por razón de los pagos a cuenta efectuados.

## 3. `FilingObligation` — umbrales del artículo 96

La estructura del artículo 96 es una regla general de obligación (apartado 1) con dos excepciones del apartado 2 y dos excepciones a esas excepciones que vuelven a obligar: el alta en el RETA o el REM (apartado 2, párrafo «No obstante lo anterior», reproducido en el artículo 61.2 RIRPF) y el apartado 4. Los cuatro supuestos se encadenan con `label` y `exception` en el orden de prelación del texto, sin condiciones negativas, para que ningún par de supuestos concurrentes produzca un conflicto (`docs/CATALA_1X_SPEC.md` §6).

Umbrales del texto y su uso: 22.000 euros (96.2.a y 96.3 in fine), 15.876 euros (96.3), 1.500 euros (96.3.a.1.º), 1.600 euros (96.2.b), 1.000 euros (96.2.c y 96.2, párrafo «En ningún caso») y 500 euros (96.2, párrafo «En ningún caso»). El artículo 61.3.A).2.º RIRPF mantiene la cifra de 15.000 euros porque el reglamento no se adaptó a la subida a 15.876 euros de la ley; prevalece el texto legal (ver §7.1). El umbral de 500 euros no figura en la lista orientativa del *backlog* y sí en el texto, así que se añade.

```catala-metadata
declaration scope FilingObligation:
  # Art. 96.2.a) y 96.3 LIRPF y art. 61.3.A) RIRPF: hechos de los rendimientos
  # íntegros del trabajo.
  input gross_employment_income content money
  input employment_from_more_than_one_payer content boolean
  input second_and_rest_payers_amount content money
  input only_passive_benefits_with_special_withholding_procedure content boolean
  input compensatory_pension_or_food_annuities_received content boolean
  input employment_payer_not_obliged_to_withhold content boolean
  input employment_income_subject_to_fixed_withholding_rate content boolean
  # Art. 96.2.b) LIRPF y art. 61.3.B) RIRPF: «con el límite conjunto».
  input movable_capital_and_withheld_gains_amount content money
  # Art. 96.2.c) LIRPF y art. 61.3.C) RIRPF: «con el límite conjunto».
  input imputed_real_estate_and_non_withheld_income_amount content money
  # Art. 96.2 LIRPF y art. 61.3 RIRPF: «exclusivamente» de las fuentes listadas.
  input obtains_income_outside_art_96_2_letters content boolean
  # Art. 96.2, párrafo «En ningún caso», LIRPF y art. 61.2 RIRPF: «importe máximo conjunto de
  # 1.000 euros anuales, y pérdidas patrimoniales de cuantía inferior a 500 euros».
  input total_gross_income content money
  input net_capital_loss_amount content money
  # Art. 6.2 LIRPF: las imputaciones de renta no son rendimientos ni ganancias
  # patrimoniales, así que rompen el «exclusivamente» del párrafo «En ningún caso».
  input obtains_imputed_income content boolean
  # Art. 96.2, párrafo «No obstante lo anterior», LIRPF y art. 61.2 RIRPF, párrafo segundo.
  input registered_in_reta_or_rem content boolean
  # Art. 96.4 LIRPF y art. 61.1 RIRPF.
  input entitled_to_international_double_taxation_deduction content boolean
  input base_reducing_contributions_made content boolean
  # Art. 61.4 RIRPF: devoluciones por razón de los pagos a cuenta efectuados.
  input requests_refund_of_payments_on_account content boolean
  internal reduced_employment_income_limit_applies content boolean
  internal income_within_art_96_2_letter_limits content boolean
  internal income_and_losses_within_joint_limits content boolean
  internal always_obliged_case_met content boolean
  output applicable_employment_income_limit content money
  output filing_obligation content boolean
  output filing_required_to_request_refund content boolean
  output must_file content boolean
```

```catala
scope FilingObligation:
  # Art. 96.3.a).1.º y 2.º: con más de un pagador el límite general solo se
  # mantiene si la suma del segundo y restantes pagadores no supera 1.500 euros
  # anuales, y en las prestaciones pasivas del art. 17.2.a) con el procedimiento
  # especial de retención.
  definition reduced_employment_income_limit_applies equals
    (employment_from_more_than_one_payer
      and not (second_and_rest_payers_amount <= $1,500.00)
      and not only_passive_benefits_with_special_withholding_procedure)
    or compensatory_pension_or_food_annuities_received
    or employment_payer_not_obliged_to_withhold
    or employment_income_subject_to_fixed_withholding_rate

  # Art. 96.2.a) y 96.3: «con el límite de 22.000 euros anuales», que pasa a
  # 15.876 euros en los supuestos del apartado 3.
  definition applicable_employment_income_limit equals
    if reduced_employment_income_limit_applies then $15,876.00 else $22,000.00

  # Art. 96.2: las rentas han de proceder «exclusivamente» de las fuentes de las
  # letras a), b) y c), cada una dentro de su límite conjunto.
  definition income_within_art_96_2_letter_limits equals
    not obtains_income_outside_art_96_2_letters
    and gross_employment_income <= applicable_employment_income_limit
    and movable_capital_and_withheld_gains_amount <= $1,600.00
    and imputed_real_estate_and_non_withheld_income_amount <= $1,000.00

  # Art. 96.2, párrafo «En ningún caso», y art. 61.2 RIRPF: «en ningún caso tendrán que
  # declarar» con el límite conjunto de 1.000 euros y pérdidas patrimoniales de
  # cuantía inferior a 500 euros.
  definition income_and_losses_within_joint_limits equals
    not obtains_imputed_income
    and total_gross_income <= $1,000.00
    and net_capital_loss_amount < $500.00

  definition always_obliged_case_met equals
    entitled_to_international_double_taxation_deduction
    or base_reducing_contributions_made

  # Art. 96.1: «Los contribuyentes estarán obligados a presentar y suscribir
  # declaración por este Impuesto».
  label filing_obligation_rule_art_96_1
  definition filing_obligation equals true

  # Art. 96.2: «no tendrán que declarar» quienes obtengan rentas exclusivamente de
  # las fuentes de las letras a), b) y c) dentro de sus límites.
  label art_96_2_letter_limits_exception
  exception filing_obligation_rule_art_96_1
  definition filing_obligation
  under condition income_within_art_96_2_letter_limits
  consequence equals false

  # Art. 96.2, párrafo «En ningún caso», y art. 61.2 RIRPF: el límite conjunto de 1.000 euros
  # y las pérdidas inferiores a 500 euros excluyen la obligación en todo caso.
  label art_96_2_joint_limits_exception
  exception art_96_2_letter_limits_exception
  definition filing_obligation
  under condition income_and_losses_within_joint_limits
  consequence equals false

  # Art. 96.2, párrafo «No obstante lo anterior», y art. 61.2 RIRPF, párrafo segundo: «estarán en
  # cualquier caso obligadas a declarar» las personas de alta en el RETA o el REM.
  label art_96_2_self_employment_override
  exception art_96_2_joint_limits_exception
  definition filing_obligation
  under condition registered_in_reta_or_rem
  consequence equals true

  # Art. 96.4 y art. 61.1 RIRPF: «en todo caso» quienes tengan derecho a la
  # deducción por doble imposición internacional o aporten a patrimonios
  # protegidos y sistemas de previsión social que reduzcan la base imponible.
  label art_96_4_always_obliged
  exception art_96_2_self_employment_override
  definition filing_obligation
  under condition always_obliged_case_met
  consequence equals true

  # Art. 61.4 RIRPF: la declaración «será necesaria para solicitar devoluciones
  # por razón de los pagos a cuenta efectuados».
  definition filing_required_to_request_refund equals
    requests_refund_of_payments_on_account

  definition must_file equals
    filing_obligation or filing_required_to_request_refund
```

## 4. Artículo 79 LIRPF. Cuota diferencial

###### Artículo 79. Cuota diferencial.

La cuota diferencial será el resultado de minorar la cuota líquida total del impuesto, que será la suma de las cuotas líquidas, estatal y autonómica, en los siguientes importes:

a) La deducción por doble imposición internacional prevista en el artículo 80 de esta Ley.

b) Las deducciones a que se refieren el artículo 91.10 y el artículo 92.4 de esta Ley.

c) Las retenciones a que se refiere el apartado 11 del artículo 99 de esta Ley.

d) Cuando el contribuyente adquiera su condición por cambio de residencia, las retenciones e ingresos a cuenta a que se refiere el apartado 8 del artículo 99 de esta Ley, así como las cuotas satisfechas del Impuesto sobre la Renta de no Residentes y devengadas durante el período impositivo en que se produzca el cambio de residencia.

e) Las retenciones, los ingresos a cuenta y los pagos fraccionados previstos en esta Ley y en sus normas reglamentarias de desarrollo.

###### Artículo 97. Autoliquidación.

1\. Los contribuyentes, al tiempo de presentar su declaración, deberán determinar la deuda tributaria correspondiente e ingresarla en el lugar, forma y plazos determinados por el Ministro de Economía y Hacienda.

## 5. `Modelo100StateReturn` — de las rentas a la cuota diferencial

El *scope* encadena, en el orden del Impuesto, las salidas de los módulos ya fusionados en `main`: `Tax_bases_integration` (arts. 44 a 49) → `Tax_base_reductions` (arts. 50 a 55 y DA 11.ª) → `State_gross_tax` (arts. 62 a 66) → `State_deductions` (arts. 67 a 70, DA 50.ª y 58.ª) → la agregación de la cuota diferencial del artículo 79 con `Differential_deductions` (art. 80) y los importes de retenciones, ingresos a cuenta y pagos fraccionados de sus letras c) a e). La cuota íntegra autonómica —diferenciada por tipo de renta, porque el art. 80.2 la necesita así—, la cuota líquida autonómica y el resto de la parte autonómica (escala del artículo 73, deducciones autonómicas y modulación del mínimo del artículo 56.3) son materia de la Oleada 2 y entran como `input`.

Los importes que ya calculan los *scope* de detalle de esos mismos módulos (las reducciones de los artículos 51 a 55 en `Tax_base_reductions.PensionPlanReductionLimit`, las deducciones del artículo 68 en `State_deductions`, el mínimo personal y familiar en `Minimo_personal` y las deducciones de los artículos 81 y 81 bis en `Differential_deductions`) entran también como `input`: encadenarlos aquí obligaría a reproducir en este *scope* todos sus hechos, que son materia de sus propios tickets, y no añadiría ninguna regla legal (ver §7.4).

```catala-metadata
declaration scope Modelo100StateReturn:
  # Bases imponibles (arts. 45 a 49): rentas de cada fuente, ya calculadas.
  input net_employment_income content money
  input net_real_estate_income content money
  input net_general_movable_capital_income content money
  input business_net_income_after_reductions content money
  input imputed_real_estate_income content money
  input cfc_imputed_income content money
  input image_rights_imputed_income content money
  input tax_haven_iic_imputed_income content money
  input corporate_transparency_imputed_income content money
  input excess_related_party_income content money
  input general_capital_gain_or_loss content money
  input pending_capital_losses_from_prior_years content money
  input net_movable_capital_income content money
  input savings_capital_gain_or_loss content money
  input pending_movable_capital_income_loss_from_prior_years content money
  input pending_savings_capital_loss_from_prior_years content money
  # Base liquidable (arts. 50 a 55 y DA 11.ª): reducciones ya calculadas.
  input filing_mode content Fiscal_types.FilingMode
  input family_unit_modality content Joint_filing.FamilyUnitModality
  input lives_with_parent_of_a_member_child content boolean
  input prevision_social_reduction content money
  input disability_plan_reduction content money
  input protected_patrimony_reduction content money
  input compensatory_pension_and_alimony_reduction content money
  input professional_athletes_mutuality_reduction content money
  # Cuota íntegra estatal (arts. 62 a 66).
  input state_personal_and_family_allowance content money
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # Cuota líquida estatal (arts. 67 a 70, DA 50.ª y 58.ª): deducciones ya calculadas.
  input article_68_1_and_68_6_deductions content money
  input article_68_2_to_68_5_deductions content money
  input energy_efficiency_housing_deduction content money
  input electric_vehicle_and_charging_point_deduction content money
  # Cuota íntegra y cuota líquida autonómicas (arts. 73 a 77): Oleada 2. La cuota
  # íntegra entra diferenciada por tipo de renta porque el art. 80.2 reparte la
  # cuota líquida total en proporción a la cuota íntegra de cada tipo (nota 7).
  input regional_general_gross_tax content money
  input regional_savings_gross_tax content money
  input regional_net_tax_liability content money
  # Art. 79 a) y art. 80: deducción por doble imposición internacional, por tipo de
  # renta. Cada terna de importes es la de las rentas de ese tipo: el art. 80 se
  # aplica por separado a las rentas generales y a las del ahorro y el *scope* suma
  # las dos deducciones (nota 7).
  input foreign_tax_paid_general content money
  input foreign_tax_paid_savings content money
  input foreign_income_general content money
  input foreign_income_savings content money
  input positive_income_components_general content money
  input positive_income_components_savings content money
  # Art. 79 b): deducciones de los arts. 91 y 92.
  input article_91_and_92_deductions content money
  # Art. 79 c) a e): retenciones, ingresos a cuenta y pagos fraccionados.
  input withholdings_art_99_11 content money
  input prior_regime_payments_on_residence_change content money
  input withholdings_and_payments_on_account content money
  # Arts. 81.1 y 81 bis.1: importes que minoran la cuota diferencial.
  input maternity_deduction_against_final_tax_due content money
  input large_family_and_disability_deduction_against_final_tax_due content money
  general_base_scope scope Tax_bases_integration.GeneralTaxBase
  savings_base_scope scope Tax_bases_integration.SavingsTaxBase
  taxable_bases_scope scope Tax_base_reductions.TaxableBases
  state_gross_tax_scope scope State_gross_tax.StateGrossTax
  state_net_tax_scope scope State_deductions.StateNetTaxLiability
  general_double_taxation_scope scope Differential_deductions.InternationalDoubleTaxation
  savings_double_taxation_scope scope Differential_deductions.InternationalDoubleTaxation
  # Salidas con su casilla del Modelo 100 cuando está confirmada (§6.1).
  output general_tax_base content money
  output savings_tax_base content money
  output general_taxable_base content money
  output savings_taxable_base content money
  output general_gross_tax content money
  output savings_gross_tax content money
  output state_gross_tax content money
  # Art. 79: los dos sumandos de la cuota líquida total, además del total. La
  # estatal es la de después de las deducciones de la DA 50.ª y de la DA 58.ª, que
  # es la que el art. 79 suma; la del art. 67 se publica aparte (nota 6).
  output state_net_tax_liability_art_67 content money
  output state_net_tax_liability content money
  output total_gross_tax content money
  output total_taxable_base content money
  output total_net_tax_liability content money
  output international_double_taxation_deduction content money
  output general_income_double_taxation_deduction content money
  output savings_income_double_taxation_deduction content money
  # Casilla pendiente de confirmar (§6.2).
  output payments_on_account content money
  output final_tax_due content money
  output self_assessment_result content money
```

```catala
scope Modelo100StateReturn:
  # Art. 45, 47 y 48: base imponible general.
  definition general_base_scope.net_employment_income equals net_employment_income
  definition general_base_scope.net_real_estate_income equals net_real_estate_income
  definition general_base_scope.net_general_movable_capital_income equals
    net_general_movable_capital_income
  definition general_base_scope.business_net_income_after_reductions equals
    business_net_income_after_reductions
  definition general_base_scope.imputed_real_estate_income equals
    imputed_real_estate_income
  definition general_base_scope.cfc_imputed_income equals cfc_imputed_income
  definition general_base_scope.image_rights_imputed_income equals
    image_rights_imputed_income
  definition general_base_scope.tax_haven_iic_imputed_income equals
    tax_haven_iic_imputed_income
  definition general_base_scope.corporate_transparency_imputed_income equals
    corporate_transparency_imputed_income
  definition general_base_scope.excess_related_party_income equals
    excess_related_party_income
  definition general_base_scope.general_capital_gain_or_loss equals
    general_capital_gain_or_loss
  definition general_base_scope.pending_capital_losses_from_prior_years equals
    pending_capital_losses_from_prior_years

  # Art. 46 y 49: base imponible del ahorro.
  definition savings_base_scope.net_movable_capital_income equals
    net_movable_capital_income
  definition savings_base_scope.excess_related_party_income equals
    excess_related_party_income
  definition savings_base_scope.savings_capital_gain_or_loss equals
    savings_capital_gain_or_loss
  definition savings_base_scope.pending_movable_capital_income_loss_from_prior_years equals
    pending_movable_capital_income_loss_from_prior_years
  definition savings_base_scope.pending_savings_capital_loss_from_prior_years equals
    pending_savings_capital_loss_from_prior_years

  # Art. 48 y 49: bases imponibles.
  definition general_tax_base equals general_base_scope.general_tax_base
  definition savings_tax_base equals savings_base_scope.savings_tax_base

  # Art. 50 a 55 y DA 11.ª: base liquidable general y del ahorro.
  definition taxable_bases_scope.general_tax_base equals general_tax_base
  definition taxable_bases_scope.savings_tax_base equals savings_tax_base
  definition taxable_bases_scope.filing_mode equals filing_mode
  definition taxable_bases_scope.family_unit_modality equals family_unit_modality
  definition taxable_bases_scope.lives_with_parent_of_a_member_child equals
    lives_with_parent_of_a_member_child
  definition taxable_bases_scope.prevision_social_reduction equals
    prevision_social_reduction
  definition taxable_bases_scope.disability_plan_reduction equals
    disability_plan_reduction
  definition taxable_bases_scope.protected_patrimony_reduction equals
    protected_patrimony_reduction
  definition taxable_bases_scope.compensatory_pension_and_alimony_reduction equals
    compensatory_pension_and_alimony_reduction
  definition taxable_bases_scope.professional_athletes_mutuality_reduction equals
    professional_athletes_mutuality_reduction

  definition general_taxable_base equals taxable_bases_scope.general_taxable_base
  definition savings_taxable_base equals taxable_bases_scope.savings_taxable_base

  # Art. 62 a 66: cuota íntegra estatal.
  definition state_gross_tax_scope.general_taxable_base equals general_taxable_base
  definition state_gross_tax_scope.savings_taxable_base equals savings_taxable_base
  definition state_gross_tax_scope.state_personal_and_family_allowance equals
    state_personal_and_family_allowance
  definition state_gross_tax_scope.food_annuities_to_children equals
    food_annuities_to_children
  definition state_gross_tax_scope.children_entitled_to_descendants_allowance equals
    children_entitled_to_descendants_allowance

  definition state_gross_tax equals state_gross_tax_scope.state_gross_tax

  # Art. 67 a 70, DA 50.ª y 58.ª: cuota líquida estatal.
  definition state_net_tax_scope.state_gross_tax equals state_gross_tax
  definition state_net_tax_scope.article_68_1_and_68_6_deductions equals
    article_68_1_and_68_6_deductions
  definition state_net_tax_scope.article_68_2_to_68_5_deductions equals
    article_68_2_to_68_5_deductions
  definition state_net_tax_scope.energy_efficiency_housing_deduction equals
    energy_efficiency_housing_deduction
  definition state_net_tax_scope.electric_vehicle_and_charging_point_deduction equals
    electric_vehicle_and_charging_point_deduction

  definition state_net_tax_liability_art_67 equals
    state_net_tax_scope.state_net_tax_liability

  # Art. 79: la cuota líquida estatal es la que se obtiene después de las
  # deducciones de las DA 50.ª.6 y 58.ª.5, que restan de la cuota íntegra estatal
  # una vez restadas las del art. 67 (nota 6).
  definition state_net_tax_liability equals
    state_net_tax_scope.state_net_tax_liability_after_additional_state_deductions

  # Art. 79: «la cuota líquida total del impuesto [...] será la suma de las cuotas
  # líquidas, estatal y autonómica».
  definition total_net_tax_liability equals
    state_net_tax_liability + regional_net_tax_liability

  # Art. 62: la cuota íntegra de cada tipo de renta es la estatal que publica
  # `State_gross_tax` más la autonómica, que entra como `input` porque es materia
  # de la Oleada 2. El art. 80.2 necesita la del tipo de renta, no solo el total.
  definition general_gross_tax equals
    state_gross_tax_scope.general_base_gross_tax + regional_general_gross_tax

  definition savings_gross_tax equals
    state_gross_tax_scope.savings_base_gross_tax + regional_savings_gross_tax

  # Art. 79: la cuota íntegra total es la suma de las cuotas íntegras general y del
  # ahorro, estatal y autonómica.
  definition total_gross_tax equals general_gross_tax + savings_gross_tax

  # Art. 80.1.b): «la base liquidable del artículo 50» del tipo de renta de que se
  # trate, y art. 80.2: «la cuota líquida total del impuesto».
  definition total_taxable_base equals general_taxable_base + savings_taxable_base

  # Art. 80.2: «se deberá diferenciar el tipo de gravamen que corresponda a las
  # rentas generales y del ahorro». Se invoca el *scope* una vez por tipo de renta,
  # con la cuota líquida total, la cuota íntegra total, la cuota íntegra del tipo y
  # su base liquidable, y las rentas extranjeras y los componentes positivos de ese
  # mismo tipo (Manual práctico de Renta 2025, cap. 18, B.1 a B.4; nota 7). La
  # cuota líquida total se reparte así en proporción a las cuotas íntegras de cada
  # tipo y cada tipo tiene su propio tipo medio efectivo.
  definition general_double_taxation_scope.foreign_tax_paid equals
    foreign_tax_paid_general
  definition general_double_taxation_scope.net_tax_liability equals
    total_net_tax_liability
  definition general_double_taxation_scope.total_gross_tax equals total_gross_tax
  definition general_double_taxation_scope.income_type_gross_tax equals
    general_gross_tax
  definition general_double_taxation_scope.taxable_base equals general_taxable_base
  definition general_double_taxation_scope.positive_income_components equals
    positive_income_components_general
  definition general_double_taxation_scope.foreign_income equals
    foreign_income_general

  definition savings_double_taxation_scope.foreign_tax_paid equals
    foreign_tax_paid_savings
  definition savings_double_taxation_scope.net_tax_liability equals
    total_net_tax_liability
  definition savings_double_taxation_scope.total_gross_tax equals total_gross_tax
  definition savings_double_taxation_scope.income_type_gross_tax equals
    savings_gross_tax
  definition savings_double_taxation_scope.taxable_base equals savings_taxable_base
  definition savings_double_taxation_scope.positive_income_components equals
    positive_income_components_savings
  definition savings_double_taxation_scope.foreign_income equals
    foreign_income_savings

  # Art. 80.1: la deducción de cada tipo de renta y su suma, que es el importe de la
  # letra a) del art. 79 (Manual, cap. 18, B.5: «Por rendimientos (889,20) + Por
  # ganancia patrimonial (996) = 1.885,20»).
  definition general_income_double_taxation_deduction equals
    general_double_taxation_scope.international_double_taxation_deduction

  definition savings_income_double_taxation_deduction equals
    savings_double_taxation_scope.international_double_taxation_deduction

  definition international_double_taxation_deduction equals
    general_income_double_taxation_deduction
    + savings_income_double_taxation_deduction

  # Art. 79, letras a) a e): «los siguientes importes» que minoran la cuota líquida
  # total del impuesto.
  definition payments_on_account equals
    international_double_taxation_deduction
    + article_91_and_92_deductions
    + withholdings_art_99_11
    + prior_regime_payments_on_residence_change
    + withholdings_and_payments_on_account

  label final_tax_due_rule_art_79
  definition final_tax_due equals total_net_tax_liability - payments_on_account

  # Arts. 81.1 y 81 bis.1: ambas deducciones «podrán minorar la cuota diferencial».
  # Art. 97.1: el resultado puede ser a ingresar (positivo) o a devolver (negativo);
  # el signo se conserva tal cual y no se acota a cero.
  definition self_assessment_result equals
    final_tax_due
    - maternity_deduction_against_final_tax_due
    - large_family_and_disability_deduction_against_final_tax_due
```

## 6. Mapeo a casillas del Modelo 100

Los números de casilla no están en `sources/` y no se deducen de la ley: se toman de la sede de la AEAT. Cada fila lleva la fuente y el ejercicio al que corresponde la confirmación. El modelo del ejercicio 2026 se aprueba por orden ministerial todavía no publicada, así que la numeración debe revalidarse contra ella en la Oleada 2; lo que no se ha podido confirmar queda en §6.2 con nombre descriptivo.

### 6.1. Casillas confirmadas

| Salida del *scope* | Concepto | Casilla | Fuente y ejercicio |
| :--- | :--- | :--- | :--- |
| `general_tax_base` | Base imponible general | 0435 | AEAT, diseño de registro de suministro CESII «NIVEL DE RENTA» (ejercicio 2021): `https://sede.agenciatributaria.gob.es/static_files/Sede/Disenyo_registro/AA_PP/No_Tributarias/CSII_Renta/2021/DR_Niv_Renta_Gral_2021.pdf` |
| `savings_tax_base` | Base imponible del ahorro | 0460 | Ídem de la casilla 0435 (ejercicio 2021) |
| `general_taxable_base` | Base liquidable general | 0500 | Ídem de la casilla 0435 (ejercicio 2021) |
| `savings_taxable_base` | Base liquidable del ahorro | 0510 | Ídem de la casilla 0435 (ejercicio 2021) |
| `state_gross_tax` | Cuota íntegra estatal | 0545 | AEAT, Manual práctico de Renta 2025, «Otras cuestiones» (ejercicio 2025): «por cuota íntegra del IRPF la formada por la suma de la cuota íntegra estatal y de la cuota íntegra autonómica, casillas [0545] y [0546], respectivamente», `https://www3.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c01-campana-declaracion-renta/confirmacion-borrador-presentacion-declaraciones/otras-cuestiones.html` |
| `total_net_tax_liability` | Cuota líquida total (suma de las cuotas líquidas estatal y autonómica) | 0595 | AEAT, ayuda del Modelo 100, «Cuota diferencial y resultado de la declaración» (ejercicio 2018): «La cuota diferencial será la diferencia entre el importe consignado en las casillas 0595 y 0609», `https://sede.agenciatributaria.gob.es/Sede/Ayuda/18Presentacion/100/8_10.shtml` |
| `payments_on_account` | Total pagos a cuenta | 0609 | AEAT, Manual práctico de Renta 2025, «Resultado de la declaración. Introducción» (ejercicio 2025): «la cantidad reflejada en la casilla [0609] en concepto de pagos a cuenta», `https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c18-cuota-liquida-resultante-autoliquidacion/resultado-declaracion/introduccion.html` |
| `final_tax_due` | Cuota diferencial | 0610 | Ídem de la casilla 0595 (ejercicio 2018). La misma página del Manual práctico de Renta 2025 numera las deducciones que minoran la cuota diferencial: 0611, 0612 y 0613 (maternidad), 0623 y 0624, 0636 y 0637, 0660 y 0661 y 0662 y 0663 (arts. 81 y 81 bis) |
| `self_assessment_result` | Resultado de la declaración (a ingresar o a devolver) | 0670 | AEAT, ayuda del Modelo 100, «Cuota diferencial y resultado de la declaración» (ejercicio 2021): «De obtenerse una cantidad negativa, el importe de la casilla 0670 aparecerá precedido del signo menos (-)», `https://sede.agenciatributaria.gob.es/Sede/Ayuda/21Presentacion/100/8_10.html` |

### 6.2. Casillas pendientes de confirmar

Estas magnitudes se publican con nombre descriptivo y sin número: no se ha localizado el número en una fuente oficial de la AEAT para el ejercicio que se modela, y `AGENTS.md` §1.1 prohíbe inventar un dato que no está en una fuente.

| Salida del *scope* | Concepto | Motivo |
| :--- | :--- | :--- |
| `state_net_tax_liability` | Cuota líquida estatal: la del art. 67 después de las deducciones de la DA 50.ª y de la DA 58.ª | El epígrafe de la cuota líquida por partes (estatal y autonómica) no aparece numerado en las páginas consultadas de la ayuda del Modelo 100 para los ejercicios 2025 y 2026; solo se ha confirmado su suma (0595) |
| `state_net_tax_liability_art_67` | Cuota líquida estatal del art. 67, antes de las deducciones de la DA 50.ª y de la DA 58.ª | Es una magnitud intermedia de la anterior y no tiene casilla propia confirmada |
| `general_gross_tax` y `savings_gross_tax` | Cuota íntegra de la base general y de la base del ahorro (estatal más autonómica) | El Manual práctico de Renta 2025, capítulo 18, B.1 y B.2, las usa como paso intermedio del art. 80.2, pero no se ha confirmado casilla propia para ninguna de las dos |
| `international_double_taxation_deduction` | Deducción por doble imposición internacional (suma de sus dos tipos de renta) | El Manual práctico de Renta 2025, capítulo 18, B.5, publica el importe sin número de casilla; los sumandos por tipo de renta tampoco se han confirmado |
| `total_gross_tax` | Cuota íntegra total (suma de las cuotas íntegras general y del ahorro, estatal y autonómica) | El Manual práctico de Renta 2025 la nombra como «cuota íntegra del IRPF» al explicar las deducciones del art. 80 y las casillas 0545 y 0546, pero no se ha localizado su número propio de casilla para los ejercicios 2025 y 2026; solo se han confirmado los dos sumandos estatales |
| — (entrada de la Oleada 2) | Cuota íntegra y cuota líquida autonómicas | Se confirman como sumandos de la cuota íntegra total y de 0595, no sus casillas propias |
| — (entrada de la Oleada 2) | Mínimo personal y familiar | El mínimo se desglosa en varias casillas del modelo y no se ha confirmado la del importe total, que es la que este *scope* consume (`state_personal_and_family_allowance`) |

## 7. Notas de modelado

1. **Art. 96.3 LIRPF frente al art. 61.3.A).2.º RIRPF.** La ley fija 15.876 euros y el reglamento 15.000 euros para los mismos supuestos: el reglamento no se adaptó a la elevación de la cifra legal por el Real Decreto-ley 4/2024, de 26 de junio. Prevalece el texto legal y el *scope* usa 15.876 euros; la cifra del reglamento se cita en §2 para dejar constancia del desajuste y no se usa. No se resuelve en silencio: es la única divergencia entre los dos textos de este ticket.
2. **Alcance del «exclusivamente».** El artículo 96.2 exige que las rentas procedan «exclusivamente» de las fuentes que lista. El dato que lo decide es `obtains_income_outside_art_96_2_letters`, que incluye las ganancias patrimoniales que el párrafo segundo de la letra b) excluye de su límite. Las tres magnitudes de las letras a), b) y c) entran por separado porque cada una tiene su propio límite conjunto.
3. **Párrafo cuarto del artículo 96.2: las imputaciones de renta.** El precepto enumera «rendimientos íntegros del trabajo, de capital o de actividades económicas, así como ganancias patrimoniales», y el artículo 6.2 añade a esa lista las imputaciones de renta. Se modela el hecho con `obtains_imputed_income` en lugar de dar por supuesto que la enumeración las comprende: es la lectura literal y no amplía una exención de declarar.
4. **Cadena completa y frontera de cada tanda.** El *scope* invoca los seis *scope* de cierre de la Oleada 1 (`GeneralTaxBase`, `SavingsTaxBase`, `TaxableBases`, `StateGrossTax`, `StateNetTaxLiability` e `InternationalDoubleTaxation`, este último dos veces, una por tipo de renta) y recibe como `input` los importes que sus *scope* de detalle ya calculan. Cada eslabón conserva así su ticket y sus tests, y esta frontera es la que hace que `Modelo100StateReturn` no redefina ninguna regla: solo suma, ordena y rotula casillas.
5. **`net_general_movable_capital_income`.** `Movable_capital_income.NetMovableCapitalIncome` ya lo publica como `output`, de modo que el hueco que se anotó al encadenar la Oleada 1 está cerrado (§8.3). Aquí entra como `input` igual que las demás rentas ya calculadas: este *scope* no redecide ninguna regla y no reproduce los hechos de otro ticket (§7.4).
6. **Cuota líquida total y DA 50.ª y 58.ª.** El artículo 79 suma «las cuotas líquidas, estatal y autonómica», y la estatal es la del artículo 67. Las deducciones de la DA 50.ª.6 y de la DA 58.ª.5 se restan después de la cuota íntegra estatal, según su propio texto, de modo que siguen minorando la cuota líquida que el art. 79 suma: `state_net_tax_liability` es la salida que ya las ha restado y `state_net_tax_liability_art_67` la cuota del artículo 67 antes de ellas, que se publica aparte para que la resta sea comprobable. Con esa frontera la identidad del artículo 79 se cumple siempre —`total_net_tax_liability = state_net_tax_liability + regional_net_tax_liability`—, también cuando hay una deducción de alguna de las dos disposiciones adicionales (test `Test_Modelo100_Total_Net_Tax_Liability_Sums_After_DA_58`). La parte autonómica llega como `input` de la Oleada 2.
7. **Deducción por doble imposición internacional, por tipo de renta.** El artículo 80.2 ordena «diferenciar el tipo de gravamen que corresponda a las rentas generales y del ahorro, según proceda», y el Manual práctico de Renta 2025, capítulo 18, B.1 a B.5, lo ejecuta repartiendo la cuota líquida total entre los dos tipos de renta en proporción a sus cuotas íntegras (nota 4 de `Differential_deductions`). Por eso `InternationalDoubleTaxation` se invoca dos veces, una por tipo de renta, cada una con la cuota íntegra del tipo —la estatal que publica `StateGrossTax` más la autonómica, que entra como `input` de la Oleada 2— y con su base liquidable, sus rentas obtenidas y gravadas en el extranjero, sus componentes positivos de la base imponible y el impuesto satisfecho en el extranjero por esas rentas. La cuota líquida total y la cuota íntegra total son las mismas en las dos invocaciones, porque el art. 80.2 reparte la primera en proporción a la segunda. El *scope* suma las dos deducciones y publica el importe de cada tipo y el total, que es el de la letra a) del artículo 79 («Por rendimientos (889,20) + Por ganancia patrimonial (996) = 1.885,20» en el ejemplo del Manual). La diferenciación no se resuelve ya en el llamador con una invocación única: una sola invocación con los totales haría que la proporción del reparto valiera la unidad y aplicaría el mismo tipo a las rentas generales y a las del ahorro, que es justo lo que el precepto prohíbe. Si un tipo de renta no tiene rentas gravadas en el extranjero se le pasan a `$0` su `foreign_tax_paid` y su `foreign_income`, y su deducción es `$0`.
8. **Retenciones de las letras c) a e).** Entran como importes ya practicados (`withholdings_art_99_11`, `prior_regime_payments_on_residence_change` y `withholdings_and_payments_on_account`). El módulo `Withholdings` calcula tipos y cuotas de retención por pagador (arts. 82 a 89 y 93 a 101 RIRPF), no la agregación de lo efectivamente retenido que la declaración consigna.
9. **Redondeos.** No hay regla de redondeo del BOE para estos preceptos: rige el redondeo nativo de `money` de `src/core/fiscal_types.catala_en.md` §4, que redondea a céntimos en cada operación. La cuota diferencial y el resultado pueden ser negativos y se conservan con su signo, porque el artículo 97.1 distingue ingresar de devolver.
10. **Unidad y redondeo de los tipos medios de gravamen (ADR 003 §3.e.2, §3.e.6 y divergencias D-4 y D-5).** Los tipos que publican los *scope* que este integrador encadena —`State_gross_tax.StateGeneralScale.general_average_tax_rate` (art. 63.2, `optional of decimal`) y `Differential_deductions.InternationalDoubleTaxation.effective_average_tax_rate` (art. 80.2, `optional of decimal`)— son fracciones en `[0, 1]` con cuatro decimales, no porcentajes en escala 0–100: es la única representación del proyecto, la misma que el tipo del art. 86.1 RIRPF de `Withholdings`. Al rotular una casilla de tipo medio no se multiplica otra vez por 100, y con base liquidable cero el tipo llega como `Absent` (divergencia D-5), no como `0.0`: un tipo cero afirmaría un gravamen que la ley no establece. La unidad es la misma para los dos, pero el criterio para alcanzar los dos decimales depende del precepto: el art. 80.2 trunca, porque el ejemplo del Manual Práctico de Renta 2025 publica 17,10 % donde el cociente exacto es 17,1087… % (ADR 003 §3.e.1 y §3.e.6), mientras que el art. 63.2 mantiene el redondeo. Este *scope* consume la cuota íntegra y la deducción del art. 80 y no el tipo, así que la nota fija la unidad y el criterio para quien lea sus casillas y para el integrador de la Oleada 2.

## 8. Fuera de alcance y huecos detectados al encadenar

1. **Parte autonómica (Oleada 2).** La escala autonómica del artículo 73, la cuota íntegra y líquida autonómica, la modulación del mínimo del artículo 56.3 y las deducciones autonómicas entran como `regional_general_gross_tax`, `regional_savings_gross_tax` y `regional_net_tax_liability`: el art. 80.2 necesita la cuota íntegra de cada tipo de renta para repartir la cuota líquida total y el art. 79 la cuota líquida para la cuota líquida total. El artículo 96.5 encomienda el modelo al ministro y no fija su contenido, así que este módulo no imprime la declaración ni añade ningún campo de gestión.
2. **Residentes en el extranjero (arts. 8.2, 10 y 65).** Para el régimen de `Fiscal_types.AbroadRegime` las escalas son la del artículo 63.1 y la del artículo 65, sin escala autonómica, y en el ahorro las de los artículos 66.1 y 66.2; `State_gross_tax.AbroadTaxScales` publica las tablas de los artículos 65 y 66.2, pero la combinación de las cuatro tablas no está cerrada en `State_gross_tax` (su nota 6) y la decide quien llama. Aquí entra como `input` de la cuota líquida, y no es materia del régimen de trabajadores desplazados (`Beckham_regime`, W1-19), que este *scope* no usa.
3. **`Movable_capital_income.NetMovableCapitalIncome.net_general_movable_capital_income` ya es `output`.** Su ticket lo ha publicado como salida, de modo que el hueco que se anotó al encadenar la Oleada 1 está cerrado: no hay nada que corregir en este *scope*, que sigue recibiéndolo como `input` por la misma razón por la que recibe las demás rentas ya calculadas (§7.4). Encadenar el módulo entero obligaría a reproducir aquí sus hechos —arrendamientos, dividendos, intereses y la base del ahorro—, que son materia de su propio ticket y de la frontera de la Oleada 2; el integrador que los tenga los pasa ya resueltos.
4. **Retenciones de las letras c) a e) del artículo 79.** `Withholdings` (W1-18) no publica la suma de retenciones e ingresos a cuenta soportados por el contribuyente: sus salidas son tipos y cuotas por pagador. La agregación entra como `input` (§7.8).
5. **Deducciones de los artículos 91 y 92 (letra b) del artículo 79).** `Imputed_income` publica las rentas imputadas de los artículos 91 y 92, no las deducciones por el impuesto satisfecho en el extranjero sobre ellas. La remisión del artículo 79 b) al «artículo 91.10» está desfasada en la redacción fijada, que la sitúa en el artículo 91.9 y en el 92.4.1.º (nota de `docs/GLOSSARY.md`). Entra como `input`.
6. **Importes de los artículos 81 y 81 bis.** `Differential_deductions` los calcula con sus propios hechos mensuales y su límite de cotizaciones; aquí solo se restan los dos importes que ya minoran la cuota diferencial, que es lo que el artículo 79 y el resultado de la declaración necesitan.
7. **Casillas no confirmadas.** Ver §6.2: la cuota líquida estatal y el total del mínimo personal y familiar se publican sin número.
