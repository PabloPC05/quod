# ADR 073 — Fecha de pago en la ventana de gastos veterinarios de Andalucía

## Contexto

El artículo 22 ter.2 de la Ley 5/2021 fija el ámbito temporal de los gastos veterinarios deducibles. La congelación de W2-AN-11 comparaba la fecha de devengo (`accrual_date`) con la fecha de adquisición o adopción. El devengo identifica el período impositivo, pero no identifica cuándo se satisfizo cada gasto; por ello podía excluir gastos pagados dentro de la ventana legal cuando se declaraban en un período distinto del año de adquisición.

## Texto fijado

El art. 22 ter.1 dispone: «del 30% de las cantidades satisfechas en el periodo impositivo en concepto de gastos veterinarios derivados de la adquisición de animales de compañía o de la tenencia de perros de asistencia».

El art. 22 ter.2 dice que la deducción «será aplicable en relación con los gastos veterinarios satisfechos por el contribuyente desde el 1 de enero de 2025 y durante los periodos siguientes» y, para animales de compañía, «durante el año siguiente a la fecha de adquisición»; si la adquisición fue por adopción, «durante los tres años siguientes a la fecha de la adopción»; para perros de asistencia, «durante todo el periodo de tenencia del animal por parte del contribuyente».

## Decisión

La condición temporal se predica de la fecha en que cada gasto veterinario fue satisfecho. `accrual_date` solo selecciona el período impositivo al que se atribuye el gasto; no sustituye la fecha de pago para comprobar la ventana. La adquisición ordinaria abre una ventana de un año y la adopción una de tres años; conforme al cómputo civil de fecha a fecha del art. 5.1 del Código Civil, el plazo se cuenta desde el día siguiente al del hecho (día inicial excluido) y termina en su aniversario correspondiente (aniversario incluido). En animales adoptados que además sean perros de asistencia prevalece la letra c): el gasto es elegible mientras dure la tenencia, conforme a la regla específica de la letra c) y a la excepción expresa del art. 22 ter.6.

El llamador entrega a `AndaluciaVeterinaryExpensesDeduction` la suma de los gastos efectivamente pagados en el período impositivo y dentro de la ventana aplicable (`veterinary_expenses_paid_in_qualifying_period`). Si hay varios pagos, se agregan solo los importes elegibles. La ventana se evalúa por pago, no por el devengo ni por la fecha de presentación. La fecha inicial no entra en la ventana; el aniversario sí entra. Los perros de asistencia quedan sujetos al período de tenencia, sin límite temporal de adquisición del art. 22 ter.6.

## Consecuencias

- El Planner debe recongelar W2-AN-11 con el importe de gastos pagados dentro de la ventana como entrada del scope; elimina la deducción de la ventana a partir de comparar solo `accrual_date`.
- Coder y Oracle deben reflejar la regla de ventana del art. 5.1 del Código Civil (día inicial excluido, aniversario incluido) y que los gastos pagados dentro de la ventana siguen siendo deducibles aunque el período impositivo termine después del aniversario.
- El contrato no declara elegible un gasto pagado fuera de la ventana y no cambia los restantes límites, requisitos, porcentajes ni topes del art. 22 ter.
