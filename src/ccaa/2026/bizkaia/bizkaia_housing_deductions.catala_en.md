> Module Bizkaia_housing_deductions
> Using Fiscal_types

# W2-BI-23 — Deducción por adquisición de vivienda habitual y por rehabilitación protegida (arts. 87 y 87 bis)

Texto legal literal copiado sin modificar de `sources/ccaa/2026/bizkaia/NF-13-2013.md` (norma fijada `CCAA_BIZKAIA`, SHA-256 `0079e9ef0f2d882a8f90ec22b3b33e12fd23d22e8d893f80d5e4c1b3a9badabe`).

## Catala metadata congelada

```catala-metadata
declaration scope BizkaiaHousingAcquisitionDeduction:
  # Art. 87: 18 % (23 % si menor de 36 años) de la inversión y de los intereses, con 1.530
  # (1.955) euros de límite anual, 36.000 de límite global y base liquidable de 68.000.
  # Art. 87.7: el reparto por decisión judicial se aplica a las cantidades invertidas y a los
  # intereses, y cada contribuyente aplica después su porcentaje y su límite íntegro (duda D-15).
  input investment_amount content money
  input interest_amount content money
  input exempt_subsidies content money
  input taxpayer_age content integer
  # Art. 87.4: porcentaje y límite incrementados por edad o por los colectivos tasados del art. 86.2
  # (letras a), b), d) y e)); la letra b) del art. 87.5 excluye las cuentas vivienda.
  input belongs_to_an_increased_percentage_collective content boolean
  input housing_account_deposit content boolean
  # Art. 87.3: ganancia patrimonial exenta por reinversión o por art. 42.b)/c), que reduce el tope global.
  input exempt_reinvestment_gain content money
  input acquisition_year content boolean
  input prior_years_deductions content money
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 87.7: proporción de las cantidades invertidas que corresponde a cada contribuyente.
  input judicially_shared_proration_coefficient content decimal
  internal annual_deduction_limit content money
  internal applicable_percentage content decimal
  output housing_acquisition_deduction content money

declaration scope BizkaiaProtectedRehabilitationDeduction:
  # Art. 87 bis: 18 % de las cantidades satisfechas en la rehabilitación de la vivienda
  # arrendada, con el límite de 3.000 euros anuales, solo en los apartados 2 a 5 del art. 32.
  input rehabilitation_amount content money
  input exempt_subsidies content money
  input income_determined_under_article_32_sections_2_to_5 content boolean
  output rehabilitation_deduction content money
```

## Implementación

```catala
scope BizkaiaHousingAcquisitionDeduction:
  definition applicable_percentage equals
    if taxpayer_age < 36 then 23% else if belongs_to_an_increased_percentage_collective then if housing_account_deposit then 18% else 23% else 18%
  definition annual_deduction_limit equals
    if taxpayer_age < 36 and acquisition_year then $36000.00 else if taxpayer_age < 36 then $1,955.00 else if belongs_to_an_increased_percentage_collective then if housing_account_deposit then $1,530.00 else $1,955.00 else $1,530.00
  label no_right_to_housing_acquisition_deduction
  definition housing_acquisition_deduction equals $0
  label housing_acquisition_deduction
  exception no_right_to_housing_acquisition_deduction
  definition housing_acquisition_deduction under condition general_taxable_base + savings_taxable_base <= $68,000.00 consequence equals
    let eligible_amount equals
      (decimal of investment_amount + decimal of interest_amount - decimal of exempt_subsidies)
        * judicially_shared_proration_coefficient
    in let nonnegative_eligible_amount equals if eligible_amount < 0.0 then 0.0 else eligible_amount
    in let remaining_global_limit equals
      36000.0 - (18% * decimal of exempt_reinvestment_gain) - decimal of prior_years_deductions
    in let nonnegative_global_limit equals if remaining_global_limit < 0.0 then 0.0 else remaining_global_limit
    in let percentage_deduction equals applicable_percentage * nonnegative_eligible_amount
    in let capped_by_global_limit equals
      if nonnegative_global_limit < percentage_deduction then nonnegative_global_limit else percentage_deduction
    in let capped_by_annual_limit equals
      if decimal of annual_deduction_limit < capped_by_global_limit
      then decimal of annual_deduction_limit else capped_by_global_limit
    in $1.00 * capped_by_annual_limit

scope BizkaiaProtectedRehabilitationDeduction:
  label no_right_to_protected_rehabilitation_deduction
  definition rehabilitation_deduction equals $0
  label rehabilitation_deduction
  exception no_right_to_protected_rehabilitation_deduction
  definition rehabilitation_deduction under condition income_determined_under_article_32_sections_2_to_5 consequence equals
    Money.min of $3,000.00, ($1.00 * (18% * decimal of (Money.max of $0, rehabilitation_amount - exempt_subsidies)))
```

## Texto literal

Artículo 87. Deducción por adquisición de vivienda habitual.

1. Los contribuyentes podrán aplicar una deducción del 18 por 100 de las cantidades invertidas en la adquisición de vivienda habitual durante el período impositivo, incluidos los gastos originados por dicha adquisición que hayan corrido a su cargo.

Asimismo, podrán aplicar una deducción del 18 por 100 de los intereses satisfechos en el período impositivo por la utilización de capitales ajenos para la adquisición de dicha vivienda habitual, incluidos los gastos originados por la financiación ajena que hayan corrido a su cargo.

2. La deducción máxima anual, por la suma de los conceptos a que se refiere el apartado 1 anterior, será de 1.530 euros.

3. La suma de los importes deducidos por cada contribuyente por los conceptos a que se refiere el apartado 1 anterior, a lo largo de los sucesivos períodos impositivos, no podrá superar la cifra de 36.000 euros minorada, en su caso, en el resultado de aplicar el 18 por 100 al importe de la ganancia patrimonial exenta por reinversión en los términos previstos en el artículo 49 de esta Norma Foral o por aplicación de lo dispuesto en los artículos 42.b) o 42.c) de la misma.

4. En los supuestos en que el contribuyente tenga una edad inferior a 36 años se aplicarán las siguientes especialidades:

a) Los porcentajes establecidos en el apartado 1 anterior serán del 23 por 100.

b) La deducción máxima anual establecida en el apartado 2 anterior será de 1.955 euros. No obstante, no será de aplicación el límite de la deducción máxima anual en el periodo impositivo en que se formaliza la adquisición de la vivienda habitual.

Lo dispuesto en las letras anteriores, a excepción del último inciso de la letra b) será de aplicación por las y los contribuyentes a que se refieren las letras a), b), d) y e) del apartado 2 del artículo 86 de esta Norma Foral, salvo en los casos a que se refiere la letra b) del apartado 5 de este artículo.

En el supuesto de que se opte por la tributación conjunta y existan varias personas con derecho a aplicar esta deducción que cumplan los requisitos para la aplicación de porcentajes incrementados de deducción de acuerdo con lo previsto en este apartado y otras que no los cumplan, se aplicarán los porcentajes y el límite previstos en este apartado.

5. A los efectos previstos en el presente artículo, se asimilarán a la adquisición de vivienda habitual:

a) Las cantidades destinadas a la rehabilitación de la vivienda habitual.

b) Las cantidades que se depositen en entidades de crédito, en cuentas que cumplan los requisitos de formalización y disposición que se establezcan reglamentariamente y siempre que las cantidades que hayan generado el derecho a la deducción se destinen, a la adquisición o rehabilitación de la vivienda habitual.

Las cantidades depositadas en cada periodo impositivo que hayan sido objeto de deducción deberán destinarse a la finalidad prevista en el párrafo anterior antes de finalizar el periodo impositivo en el que se cumplan 6 años desde el devengo del impuesto correspondiente a los periodos impositivos en que se practicó la deducción.

No obstante, el plazo previsto en el párrafo anterior será de 10 años cuando a la fecha de devengo del impuesto del año de apertura de la cuenta la persona titular tenga una edad inferior a 36 años.

No darán derecho a deducción las cantidades que se depositen en la cuenta una vez transcurrido el plazo de 6 años, o 10 años en su caso, desde la fecha de devengo del impuesto correspondiente al periodo impositivo de apertura de la misma.

Se entenderá que no se incumple el requisito de disposición cuando las cantidades depositadas que hayan generado el derecho a la deducción se repongan o se aporten íntegramente a la misma o a otra entidad de crédito con anterioridad al devengo del Impuesto.

No se entenderá incumplido el requisito del destino del importe de la cuenta vivienda a la adquisición o rehabilitación de la vivienda habitual en el supuesto de fallecimiento de la persona contribuyente antes de la finalización de los plazos a que se refieren los párrafos segundo y tercero de esta letra.

Las cantidades depositadas en las cuentas a que se refiere la presente letra, que hayan generado el derecho a la deducción, no podrán volver a ser objeto de deducción cuando se destinen a la adquisición o rehabilitación de la vivienda habitual.

c) Los supuestos que se determinen reglamentariamente.

6. Se entenderá por rehabilitación, aquellas obras realizadas por el propietario en su vivienda habitual cuando haya sido dictada resolución calificando o declarando las mismas como actuación protegida en virtud de lo dispuesto en el Decreto del Gobierno Vasco 317/2002, de 30 de diciembre, sobre actuaciones protegidas de rehabilitación del patrimonio urbanizado y edificado, o en su caso, haya sido calificada como actuación protegible de conformidad con el Real Decreto 2.066/2008, de 12 de diciembre, o normas análogas que lo sustituyan.

7. En los supuestos en los que, por decisión judicial, se hubiera establecido la obligación de satisfacer por la vivienda familiar, alguna de las cantidades a que se refiere el apartado 1 anterior a cargo exclusivo del contribuyente, éste tendrá derecho a practicar en su autoliquidación la deducción a que se refiere este artículo. Si tal obligación correspondiera a ambos contribuyentes, la deducción se prorrateará entre ellos y se practicará en la autoliquidación de cada uno en la proporción que corresponda, con el porcentaje y límite establecidos en los apartados 1 y 2 anteriores, salvo que cumplan los requisitos establecidos en el apartado 4 de este artículo, en cuyo caso tendrán derecho a aplicar el porcentaje y límite indicados en dicho apartado.

8. A los efectos de este Impuesto, se entenderá por vivienda habitual, aquélla en la que el o la contribuyente resida durante un plazo continuado de tres años. No obstante, se entenderá que la vivienda tuvo aquel carácter cuando, a pesar de no haber transcurrido dicho plazo, se produzca el fallecimiento del o de la contribuyente o concurran circunstancias que necesariamente exijan el cambio de vivienda, tales como la inadecuación de la vivienda al grado de discapacidad del o de la contribuyente, o de un ascendiente, descendiente, cónyuge o pareja de hecho, que conviva con el o con la contribuyente, o de alguna persona que genere el derecho a practicar la deducción de la cuota íntegra de este impuesto, separación matrimonial o extinción de la pareja de hecho, traslado laboral, obtención de primer empleo o de otro empleo, circunstancias de carácter económico que impidan satisfacer el pago de la vivienda en el citado plazo, u otras circunstancias análogas.

La vivienda que haya tenido carácter de vivienda habitual perderá tal consideración a partir del momento en que el o la contribuyente deje de residir en la misma. Reglamentariamente se podrán establecer excepciones.

No formarán parte del concepto de vivienda habitual los jardines, parques, piscinas e instalaciones deportivas, los garajes y, en general, los anexos o cualquier otro elemento que no constituya la vivienda propiamente dicha, excepto en los casos en que los mismos formen con la vivienda una finca registral única.

En los supuestos en los que los miembros de la unidad familiar sean titulares de más de un bien inmueble urbano, se entenderá que sólo uno de ellos tiene la consideración de vivienda habitual. A tal efecto, tendrá esta consideración aquélla en la que la unidad familiar tenga su principal centro de intereses vitales, relaciones personales, sociales y económicas.

9. A los efectos de la deducción prevista en este artículo, de las cantidades citadas en los apartados anteriores se restará el importe de las subvenciones que el contribuyente hubiere, en su caso, recibido para la compra o rehabilitación de la vivienda que resulten exentas en aplicación de la normativa reguladora de este impuesto.

10. La aplicación de la deducción prevista en este artículo requerirá que el o la contribuyente tenga una base liquidable general y, en su caso, una base liquidable del ahorro, iguales o inferiores a 68.000 euros.

Artículo 87 bis. Deducción por rehabilitación protegida.

Las y los contribuyentes que determinen el rendimiento neto de capital inmobiliario conforme a lo dispuesto en los apartados 2, 3, 4 y 5 del artículo 32 de esta Norma Foral, podrán aplicar una deducción del 18 por 100 de las cantidades satisfechas destinadas a la rehabilitación de la vivienda objeto de arrendamiento, con un límite de deducción de 3.000 euros anuales.

A estos efectos se entenderá por rehabilitación aquellas obras realizadas por la persona propietaria en la vivienda arrendada cuando haya sido dictada resolución calificando o declarando las mismas como actuación protegida en virtud de lo dispuesto en el Decreto del Gobierno Vasco 317/2002, de 30 de diciembre, sobre actuaciones protegidas de rehabilitación del patrimonio urbanizado y edificado, o en su caso, haya sido calificada como actuación protegible de conformidad con el Real Decreto 2066/2008, de 12 de diciembre, o normas análogas que lo sustituyan.

Asimismo, se entenderá por rehabilitación las obras e instalaciones de adecuación que se efectúen en la vivienda habitual, así como las de modificación de los elementos comunes del edificio que sirvan de paso necesario entre la finca urbana y la vía pública, tales como escaleras, ascensores, pasillos, portales o cualquier otro elemento arquitectónico, o las necesarias para la aplicación de dispositivos electrónicos que sirvan para superar barreras de comunicación sensorial o de promoción de seguridad de los discapacitados o dependientes, en las condiciones previstas reglamentariamente.

A los efectos de la deducción prevista en este artículo, de las cantidades citadas en los párrafos anteriores se restará el importe de las subvenciones que el o la contribuyente hubiere, en su caso, recibido para la rehabilitación de la vivienda que resulten exentas en aplicación de la normativa reguladora de este impuesto.

CAPÍTULO V DEDUCCIONES PARA EL FOMENTO DE LAS ACTIVIDADES ECONÓMICAS
