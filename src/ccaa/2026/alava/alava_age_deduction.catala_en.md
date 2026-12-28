> Module Alava_age_deduction
> Using Fiscal_types

```catala-metadata
declaration scope AlavaAgeDeduction:
  # Art. 83.4. La reducción judicial solo afecta a la base para edad.
  input birth_date content date
  input accrual_date content date
  input general_tax_base content money
  input savings_tax_base content money
  input compensatory_pension_and_alimony_reduction content money
  input widow_or_widower content boolean
  input final_gender_violence_conviction content boolean
  input elect_widowhood_if_both content boolean
  output age_deduction_base content money
  output age_deduction content money
  output widowhood_deduction content money
```

## NF-33-2013 · 2563-2591

Artículo 82 bis. (35) Deducción para las personas contribuyentes viudas.

1. Las personas contribuyentes viudas tendrán derecho a aplicar una deducción de 200,00 euros.

La aplicación de lo dispuesto en este apartado 1 requerirá que la persona contribuyente tenga una base imponible igual o inferior a 20.000,00 euros.

2. Las personas contribuyentes viudas con una base imponible superior a 20.000,00 euros e inferior a 30.000,00 euros aplicarán una deducción de 200,00 euros menos el resultado de multiplicar por 0,0200 la cuantía resultante de minorar la base imponible en 20.000,00 euros.

3. A los efectos del presente artículo se considerará base imponible el importe resultante de sumar las bases imponibles general y del ahorro previstas en los artículos 65 y 66 de esta Norma Foral. Cuando la base imponible general arroje saldo negativo, se computará cero a efectos del sumatorio citado anteriormente.

4. No tendrán derecho a la aplicación de esta deducción las personas contribuyentes que hubieren sido condenadas, en virtud de sentencia firme, por delitos de violencia de género contra el cónyuge fallecido.

5. Esta deducción es incompatible con la deducción por edad establecida en el artículo 83 de esta Norma Foral.

Artículo 83. (9) (13) (16) Deducción por edad.

1. (24) (28) (29) (32) (37) Por cada contribuyente de edad superior a sesenta y cinco años se aplicará una deducción de 393,00 euros.

En el caso de que la o el contribuyente tenga una edad superior a setenta y cinco años, la deducción a que se refiere el párrafo anterior será de 714,00 euros.

La aplicación de lo dispuesto en este apartado 1 requerirá que la o el contribuyente tenga una base imponible igual o inferior a 20.000 euros..

2. (24) (28) (29) (32) (37) Las y los contribuyentes mayores de sesenta y cinco años con una base imponible superior a 20.000 euros e inferior a 30.000 euros aplicarán una deducción de 393,00 euros menos el resultado de multiplicar por 0,0393 la cuantía resultante de minorar la base imponible en 20.000 euros.

3. (24) (28) (29) (32) (37) Las y los contribuyentes mayores de setenta y cinco años con una base imponible superior a 20.000 euros e inferior a 30.000 euros aplicarán una deducción de 714,00 euros menos el resultado de multiplicar por 0,0714 la cuantía resultante de minorar la base imponible en 20.000 euros.

4. A los efectos del presente artículo se considerará base imponible el importe resultante de sumar las bases imponibles general y del ahorro previstas en los artículos 65 y 66 de esta Norma Foral. Cuando la base imponible general arroje saldo negativo, se computará cero a efectos del sumatorio citado anteriormente.

No obstante, en el supuesto en que se practique en la base imponible general y, en su caso, en la base imponible del ahorro, la reducción por pensiones compensatorias y anualidades por alimentos a que se refiere el artículo 69 de esta Norma Foral, ésta minorará la base imponible calculada de acuerdo con lo dispuesto en el párrafo anterior.

## NF-33-2013 · 2641-2647

Artículo 84. Determinación de la situación personal y familiar.

1. La determinación de las circunstancias personales y familiares que deban tenerse en cuenta a efectos de la aplicación de las deducciones previstas en este Capítulo se realizará atendiendo a la situación existente a la fecha de devengo del Impuesto.

Para el cómputo de dichas deducciones en ningún caso se efectuará el cálculo proporcional al número de días del año natural en que se hayan dado las circunstancias exigidas para la aplicación de las mismas.

2. No obstante lo dispuesto en el apartado anterior, cuando en el período impositivo haya fallecido la persona que genere el derecho a la deducción, la determinación de las circunstancias personales y familiares que deban tenerse en cuenta a efectos de la aplicación de las deducciones previstas en este Capítulo, se realizará atendiendo a la situación existente en la fecha de fallecimiento de dicha persona, sin que el importe de las deducciones se reduzca proporcionalmente hasta dicha fecha.

## W2-VI-11 · Edad y opción incompatible por viudedad

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

declaration deduction_by_income content decimal
  depends on tax_base content decimal, full_amount content decimal, coefficient content decimal
  equals
    if tax_base <= 20000.0 then full_amount
    else if tax_base < 30000.0 then full_amount - coefficient * (tax_base - 20000.0)
    else 0.0

declaration age_amount content decimal
  depends on age content integer, tax_base content money
  equals
    if age >= 75 then deduction_by_income of (decimal of tax_base), 714.0, 0.0714
    else if age >= 65 then deduction_by_income of (decimal of tax_base), 393.0, 0.0393
    else 0.0

scope AlavaAgeDeduction:
  definition age_deduction_base equals
    $1 * ((positive of general_tax_base) + (positive of savings_tax_base)
      - (positive of compensatory_pension_and_alimony_reduction))

  label widowhood
  definition widowhood_deduction equals
    if widow_or_widower then
      $1 * (deduction_by_income of
        ((positive of general_tax_base) + (positive of savings_tax_base)), 200.0, 0.0200)
    else $0
  exception widowhood
  definition widowhood_deduction
  under condition final_gender_violence_conviction
    or ((age_amount of (output of Fiscal_types.CompletedAge with {
        -- birth_date: birth_date -- reference_date: accrual_date
      }).completed_age, age_deduction_base) > 0.0
      and elect_widowhood_if_both = false)
  consequence equals $0

  label by_age
  definition age_deduction equals
    $1 * (age_amount of (output of Fiscal_types.CompletedAge with {
        -- birth_date: birth_date -- reference_date: accrual_date
      }).completed_age, age_deduction_base)
  exception by_age
  definition age_deduction
  under condition elect_widowhood_if_both and widow_or_widower
    and final_gender_violence_conviction = false
    and ((positive of general_tax_base) + (positive of savings_tax_base)) < 30000.0
  consequence equals $0
```
