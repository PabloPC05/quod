> Module Navarre_assisted_relative_deduction
Catala-metadata congelada por el Planner en `docs/wave2_backlog/navarra.json` (huella `d643dc7e8f0a985094c8cdabcdd1f99beb7e2222b4a5b2e216f6ef4da1d83da2`):

```catala-metadata
declaration scope NavarreAssistedRelativeDeduction:
  # Disposición transitoria decimotercera: 550 euros anuales por cada familiar que conviva con
  # el sujeto pasivo y tenga reconocida la consideración de persona asistida antes del 10 de
  # febrero de 2009.
  input relative_considered_assisted content boolean
  input relative_income content money
  # Párrafo segundo: se practica por el cónyuge o pareja estable y, en su defecto, por el
  # familiar de grado más próximo con rentas superiores al IPREM.
  input taxpayer_is_spouse_or_stable_partner content boolean
  input taxpayer_is_closest_degree_holder content boolean
  input iprem content money
  # Párrafo tercero: no procede si otro familiar practica el mínimo familiar del art. 62.9.b.c’).
  input other_relative_applies_disability_minimum content boolean
  # Párrafo cuarto: en caso de fallecimiento, la deducción se minora conforme al art. 77.6.
  input prorating_share content decimal
  internal deduction_amount content decimal
  output assisted_relative_deduction content money
```

## Disposición transitoria decimotercera. Deducción por familiares que tengan la consideración de personas asistidas.

El sujeto pasivo tendrá derecho a una deducción en la cuota de 550 euros anuales por cada familiar que conviva con él y tenga reconocida la consideración de persona asistida con anterioridad al 10 de febrero de 2009, según certificación expedida por el departamento competente en materia de servicios sociales, de acuerdo con los criterios de valoración establecidos en el derogado Decreto Foral 126/1998, de 6 de abril, por el que se aprueba el método oficial de valoración del nivel de dependencia de personas de la tercera edad.

La deducción se practicará por el cónyuge o pareja estable de la persona asistida y, en su defecto, por el familiar de grado más próximo, salvo que no tenga rentas superiores al indicador público de renta de efectos múltiples (IPREM), excluidas las exentas, en cuyo caso corresponderá al del siguiente grado.

No procederá esta deducción cuando algún familiar de la persona asistida practique, por la citada persona asistida, la deducción por mínimo familiar prevista en el artículo 62.9.b.c’).

En caso de fallecimiento del sujeto pasivo en un día distinto al 31 de diciembre, la deducción se minorará conforme a lo establecido en el artículo 77.6.

## Implementación

```catala
scope NavarreAssistedRelativeDeduction:
  label no_assisted_relative_deduction
  definition deduction_amount equals 0.0

  label assisted_relative_deduction_eligibility
  exception no_assisted_relative_deduction
  definition deduction_amount
  under condition
    relative_considered_assisted
    and (taxpayer_is_spouse_or_stable_partner or
      (taxpayer_is_closest_degree_holder and relative_income > iprem))
  consequence equals
    if other_relative_applies_disability_minimum
    then 0.0
    else 550.0 * prorating_share

  definition assisted_relative_deduction equals $1.00 * deduction_amount
```
