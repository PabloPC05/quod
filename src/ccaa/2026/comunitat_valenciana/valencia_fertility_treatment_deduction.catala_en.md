> Module Valencia_fertility_treatment_deduction
> Using Fiscal_types

ab) Por las cantidades satisfechas en el periodo impositivo por mujeres con una edad comprendida entre 40 y 45 años en tratamientos de fertilidad realizados en clínicas o centros autorizados: 100 euros.

La suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no será superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.

```catala-metadata
declaration scope ValenciaFertilityTreatmentDeduction:
  # Art. 4.Uno.ab): «Por las cantidades satisfechas en el periodo impositivo por mujeres con una
  # edad comprendida entre 40 y 45 años en tratamientos de fertilidad realizados en clínicas o
  # centros autorizados: 100 euros».
  input treatment_amount content money
  input taxpayer_age content integer
  # «La suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no
  # será superior a los límites establecidos en el párrafo primero del apartado cuatro de este
  # artículo».
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  output fertility_treatment_deduction content money

```

```catala
scope ValenciaFertilityTreatmentDeduction:
  definition fertility_treatment_deduction equals
    if general_income_limit_met and (treatment_amount > $0)
       and (taxpayer_age >= 40) and (taxpayer_age <= 45)
    then $100.00 * deduction_amount_coefficient else $0
```
