> Module Bizkaia_age_deduction
> Using Fiscal_types

Artículo 83. Deducción por edad.

1. Por cada contribuyente de edad superior a 65 años se aplicará una deducción de 393 euros.

En el caso de que el contribuyente tenga una edad superior a 75 años, la deducción a que se refiere el párrafo anterior será de 714 euros. La aplicación de lo dispuesto en este apartado requerirá que el o la contribuyente tenga una base imponible igual o inferior a 20.000 euros.

2. Los y las contribuyentes mayores de 65 años con una base imponible superior a 20.000 euros e inferior a 30.000 euros aplicarán una deducción de 393 euros menos el resultado de multiplicar por 0,0393 la cuantía resultante de minorar la base imponible en 20.000 euros.

3. Los y las contribuyentes mayores de 75 años con una base imponible superior a 20.000 euros e inferior a 30.000 euros aplicarán una deducción de 714 euros menos el resultado de multiplicar por 0,0714 la cuantía resultante de minorar la base imponible en 20.000 euros.

4. A los efectos del presente artículo se considerará base imponible el importe resultante de sumar las bases imponibles general y del ahorro previstas en los artículos 65 y 66 de esta Norma Foral. Cuando la base imponible general arroje saldo negativo, se computará cero a efectos del sumatorio citado anteriormente.

No obstante, en el supuesto en que se practique en la base imponible general y, en su caso, en la base imponible del ahorro, la reducción por pensiones compensatorias y anualidades por alimentos a que se refiere el artículo 69 de esta Norma Foral, ésta minorará la base imponible calculada de acuerdo con lo dispuesto en el párrafo anterior.

Artículo 83 quinquies. Deducción por viudedad.

1. Por cada contribuyente que sea viuda o viudo se aplicará una deducción de 200 euros.

La aplicación de esta deducción requerirá que el o la contribuyente tenga una base imponible igual o inferior a 20.000 euros.

2. Los y las contribuyentes con una base imponible superior a 20.000 euros e inferior a 30.000 euros aplicarán una deducción de 200 euros menos el resultado de multiplicar por 0,0200 la cuantía resultante de minorar la base imponible en 20.000 euros.

3. A los efectos del presente artículo se considerará base imponible el importe resultante de sumar las bases imponibles general y del ahorro previstas en los artículos 65 y 66 de esta Norma Foral. Cuando la base imponible general arroje saldo negativo, se computará cero a efectos del sumatorio citado anteriormente.

4. Esta deducción es incompatible con la deducción prevista en el artículo 83 de esta Norma Foral.
```catala-metadata
declaration scope BizkaiaAgeDeduction:
  # Art. 83.1 a 83.3 y 83.4: 393 euros desde 65 años y 714 desde 75, con la minoración lineal
  # entre 20.000 y 30.000 euros de base imponible del art. 83.4.
  # Art. 84.1: la edad se determina atendiendo a la situación existente «a la fecha de devengo del
  # Impuesto».
  input taxpayer_age content integer
  input tax_base content money
  # Art. 99.2.d): «la base imponible en tributación conjunta, calculada conforme al apartado 4 del
  # citado artículo, deberá ser igual o inferior a 35.000 euros», y en la conjunta la deducción es
  # la íntegra, sin la minoración lineal de los apartados 2 y 3.
  input joint_filing_elected content boolean
  output age_deduction content money

declaration scope BizkaiaWidowhoodDeduction:
  # Art. 83 quinquies: 200 euros con la misma minoración lineal, base imponible del apartado 3.
  input widow_or_widower content boolean
  input tax_base content money
  output widowhood_deduction content money
```

```catala
scope BizkaiaAgeDeduction:
  # The law's base is an input already resolved under art. 83.4.
  label no_age_deduction_art_83
  definition age_deduction equals $0

  label age_deduction_up_to_20000_art_83_1
  exception no_age_deduction_art_83
  definition age_deduction
  under condition taxpayer_age >= 65 and tax_base <= $20,000.00
  consequence equals
    Money.max of $0,
      (if taxpayer_age >= 75 then $714.00 else $393.00)

  label age_deduction_linear_phase_art_83_2_3
  exception age_deduction_up_to_20000_art_83_1
  definition age_deduction
  under condition taxpayer_age >= 65 and tax_base > $20,000.00 and tax_base < $30,000.00
  consequence equals
    Money.max of $0,
      ($1.00 *
        ((if taxpayer_age >= 75 then 714.00 else 393.00)
         - ((if taxpayer_age >= 75 then 0.0714 else 0.0393)
            * (decimal of (tax_base - $20,000.00)))))

  label joint_filing_age_deduction_art_99_2_d
  exception age_deduction_linear_phase_art_83_2_3
  definition age_deduction
  under condition joint_filing_elected and taxpayer_age >= 65 and tax_base > $20,000.00 and tax_base <= $35,000.00
  consequence equals Money.max of $0, (if taxpayer_age >= 75 then $714.00 else $393.00)

scope BizkaiaWidowhoodDeduction:
  label no_widowhood_deduction_art_83_quinquies
  definition widowhood_deduction equals $0

  label widowhood_deduction_up_to_20000_art_83_quinquies_1
  exception no_widowhood_deduction_art_83_quinquies
  definition widowhood_deduction under condition widow_or_widower and tax_base <= $20,000.00
  consequence equals $200.00

  label widowhood_deduction_linear_phase_art_83_quinquies_2
  exception widowhood_deduction_up_to_20000_art_83_quinquies_1
  definition widowhood_deduction
  under condition widow_or_widower and tax_base > $20,000.00 and tax_base < $30,000.00
  consequence equals
    Money.max of $0,
      ($1.00 * (200.00 - 0.0200 * (decimal of (tax_base - $20,000.00))))
```
