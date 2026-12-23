> Module Filing_obligation_and_modelo100_2025
> Using Fiscal_types

# Ley 35/2006 (LIRPF) — Arts. 79, 96 y 97; Real Decreto 439/2007 (RIRPF) — Art. 61; AEAT — Modelo 100

El artículo 96 de la LIRPF fija quién está obligado a presentar la declaración del Impuesto y el artículo 61 del RIRPF la desarrolla; el artículo 79 define la cuota diferencial y el 97 la autoliquidación. Este módulo cierra la Oleada 1 con dos *scope*: `FilingObligation`, que decide si hay obligación de declarar, y `Modelo100StateReturn`, que encadena los módulos de rentas, bases, cuota íntegra y cuota líquida con los de la cuota diferencial y traslada las magnitudes resultantes a las casillas del Modelo 100.

Texto literal transcrito de las versiones fijadas para 2025 en `sources/lirpf_35_2006/2025/BOE-A-2006-20764.md` (LIRPF) y `sources/lirpf_35_2006/2025/BOE-A-2007-6820.md` (RIRPF). El art. 96 vigente en 2025 mantiene el umbral reducido de 15.876 euros, el retorno a 22.000 euros si el resto de pagadores no supera 1.500 euros y no contiene una obligación específica por percibir desempleo. Se omiten notas de consolidación porque no forman parte del articulado.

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

A estos efectos, podrá establecerse la obligación de presentación por medios electrónicos siempre que la Administración tributaria asegure la atención personalizada a los contribuyentes que precisen de asistencia para el cumplimiento de la obligación.

6\. La persona titular del Ministerio de Hacienda y Función Pública podrá aprobar la utilización de modalidades simplificadas o especiales de declaración.

La declaración se efectuará en la forma y plazos que establezca la persona titular del Ministerio de Hacienda y Función Pública.

Los contribuyentes deberán cumplimentar la totalidad de los datos que les afecten contenidos en las declaraciones y acompañar los documentos y justificantes que se establezcan.

7\. Los sucesores del causante quedarán obligados a cumplir las obligaciones tributarias pendientes por este Impuesto, con exclusión de las sanciones, de conformidad con el artículo 39.1 de la Ley 58/2003, de 17 de diciembre, General Tributaria.

8\. Cuando los contribuyentes no tuvieran obligación de declarar, las Administraciones públicas no podrán exigir la aportación de declaraciones por este Impuesto al objeto de obtener subvenciones o cualesquiera prestaciones públicas, o en modo alguno condicionar éstas a la presentación de dichas declaraciones.

9\. La Ley de Presupuestos Generales del Estado podrá modificar lo previsto en los apartados anteriores.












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
declaration scope FilingObligation2025:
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
scope FilingObligation2025:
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

## 5. `Modelo100StateReturn` — agregación de casillas estatales

El integrador consume las bases, cuotas y deducciones ya calculadas por la cadena anual del ejercicio 2025. No importa módulos legales de otro ejercicio: su responsabilidad es sumar las casillas estatales, restar pagos a cuenta y separar ingreso y devolución.

```catala-metadata
declaration scope Modelo100StateReturn2025:
  input state_net_tax_liability content money
  input regional_net_tax_liability content money
  input international_double_taxation_deduction content money
  input other_differential_deductions content money
  input withholdings content money
  input payments_on_account content money
  internal total_net_tax_liability content money
  internal total_differential_deductions content money
  internal total_payments_on_account content money
  output total_liquid_tax content money
  output differential_tax content money
  output amount_due content money
  output refund_amount content money
```

```catala
scope Modelo100StateReturn2025:
  label article_79_total_liquid_tax
  definition total_net_tax_liability equals
    state_net_tax_liability + regional_net_tax_liability

  label article_79_differential_deductions
  definition total_differential_deductions equals
    international_double_taxation_deduction + other_differential_deductions

  label article_79_payments_on_account
  definition total_payments_on_account equals withholdings + payments_on_account

  definition total_liquid_tax equals
    total_net_tax_liability - total_differential_deductions

  definition differential_tax equals
    total_liquid_tax - total_payments_on_account

  definition amount_due equals Money.max of differential_tax, $0
  definition refund_amount equals Money.max of ($0 - differential_tax), $0
```

## 6. Notas de modelado

- El Modelo 100 recibe importes intermedios ya calculados y los agrega siguiendo el artículo 79 LIRPF. El contrato conserva por separado la cuota líquida estatal y autonómica, las deducciones diferenciales y los pagos a cuenta.
- Las magnitudes compuestas se calculan en `decimal` cuando hay más de una operación y se convierten a `money` una sola vez al final, conforme al ADR 003 §3.d.
- Las casillas oficiales dependen del modelo aprobado para el ejercicio 2025. Este scope expone importes agregados y no asigna números de casilla sin la tabla oficial fijada para ese modelo.
