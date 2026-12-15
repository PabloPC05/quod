> Using LaRioja_childcare_deductions

# Tests (Coder) — W2-LR-06. Deducciones por hijos de 0 a 3 años: escuelas infantiles en pequeños municipios, 100 euros mensuales y escuelas infantiles de cualquier municipio (art. 32.3, 32.5 y 32.6)

Los dos umbrales en dinero del ticket se prueban en sus tres puntos de frontera (`u - 0,01`, `u` y
`u + 0,01`) y las dos bases se prueban además en `$0` y en `$0.01`. El tercer umbral del backlog
—«tres años»— es una frontera de edad, no un importe: se prueba en el espacio de los meses
computables del art. 32.5, que es donde el último día de mes separa al hijo que ya ha cumplido los
tres años del que todavía no.

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `$600.00` | arts. 32.3 y 32.6 | tope por menor | 599,99 € con 1.999,98 € (30 %) y con 2.999,95 € (20 %); 600,00 € en 2.000,00 € y en 3.000,00 €; y el tope absorbe el exceso (600,03 € en 32.3, 600,01 € en 32.6) |
| `$100.00` | art. 32.5 | cuantía mensual por hijo | 100,00 € con un mes y 1.200,00 € con doce; la frontera discreta es 0, 1 y 2 meses (0,00 €, 100,00 € y 200,00 €) |
| `$0` y `$0.01` | arts. 32.3 y 32.6 | gasto de escolarización | `$0.00` en los dos: el 30 % y el 20 % de un céntimo no llegan al céntimo de deducción |
| tres años | art. 32.5 | meses computables del hijo | 12 meses si los cumple después del devengo, 11 si los cumple el mismo |2026-12-31| y 5 si los cumple en junio |

Los importes esperados están calculados a mano desde los tres apartados y el ADR 006 §13, con una
sola conversión a `money` por declaración (ADR 003 §3.d.1):

- art. 32.3: `Σ max(0; min(30 % × gasto; 600,00) ÷ n)`.
- art. 32.5: `Σ max(0; 100,00 × meses ÷ n)`, sin anualizar.
- art. 32.6: `Σ max(0; min(20 % × gasto; 600,00) ÷ n)`.

Las cuatro clases de entrada del ticket se cubren así:

- `negative_money`: un gasto de escolarización negativo en los dos *scope* del gasto. Es un dato fuera
  de dominio del llamador: el sumando se acota en cero y no resta de la deducción de otro hijo
  (ADR 003 §4.1).
- `zero_divisor`: `taxpayers_sharing_deduction` vale 0 en los tres *scope*, fuera de la precondición
  «>= 1» de la spec congelada. El divisor se acota a 1 antes de dividir y el importe entero recae
  sobre el contribuyente en lugar de llevar el cero al denominador (ADR 003 §3.e.2 y §4.4).
- `empty_and_singleton_list`: la lista vacía y la lista de un solo elemento en los tres *scope*.
- `boundary_dates`: hijos que cumplen los tres años el |2023-12-31| —el mismo último día del mes que
  la fecha de devengo |2026-12-31|— o el |2023-06-15|, y el que los cumple fuera del ejercicio
  (|2024-01-01|).

**Aviso sobre la frontera de los tres años y la clase `boundary_dates`.** Las tres fechas del punto
anterior viven en los comentarios de los casos `Test_W2LR06_325_Tres_Anos_*` y
`Test_W2LR06_326_Tres_Anos_Gasto_Hasta_El_Mes_Anterior`, no en una entrada del *scope*: la
`catala-metadata` congelada de este ticket no declara ninguna fecha, solo `qualifying_months` y
`deductible_childcare_expenses`, porque el precepto pide que el último día de cada mes concurran la
residencia y la edad, y la edad la acredita el llamador. Esos tres casos prueban la **consecuencia**
del cómputo (12, 11 y 5 meses sobre la cuantía de 100,00 euros mensuales) y no la frontera de edad,
que no es ejercitable dentro del módulo. `scripts/check_boundaries.py` da la clase `boundary_dates`
por cubierta con cualquier fecha literal del fichero, así que su verde **no** acredita que la frontera
de los tres años esté probada. Cerrarla de verdad exige una entrada de fecha en la interfaz (fecha de
nacimiento del hijo y fecha de devengo, con `Fiscal_types.CompletedAge`), que es cambio de espec del
Planner y no del Coder: queda documentado como duda abierta del ticket `W2-LR-06`.

## 1. Artículo 32.3 — el 30 % y el tope de 600 euros por menor

```catala
#[test]
declaration scope Test_W2LR06_323_Treinta_Por_Ciento:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction

scope Test_W2LR06_323_Treinta_Por_Ciento:
  # Art. 32.3: «podrán deducir un 30% de las cantidades abonadas ... con el límite máximo de 600
  # euros por menor». Un solo menor con 1.000,00 euros de gasto y un único progenitor con derecho:
  # 30 % × 1.000,00 = 300,00, muy por debajo del tope.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $1,000.00
     }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR06_323_Tope_Frontera_Inferior:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction

scope Test_W2LR06_323_Tope_Frontera_Inferior:
  # Frontera `u - 0,01` del tope por menor: 30 % × 1.999,98 = 599,994, que no alcanza los 600,00 y
  # se redondea al céntimo una sola vez al convertir la suma a `money` → $599.99.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $1,999.98
     }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $599.99
```

```catala
#[test]
declaration scope Test_W2LR06_323_Tope_Exacto:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction

scope Test_W2LR06_323_Tope_Exacto:
  # Frontera `u` del tope por menor: 30 % × 2.000,00 = 600,00 exactos, que es justo el límite del
  # precepto y no lo supera.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $2,000.00
     }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2LR06_323_Tope_Absorbe_El_Exceso:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction

scope Test_W2LR06_323_Tope_Absorbe_El_Exceso:
  # Frontera `u + 0,01` del tope, probada en el espacio de la entrada: 30 % × 2.000,10 = 600,03, un
  # céntimo por encima y dos por encima de 600,01, que el límite de 600,00 absorbe.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $2,000.10
     }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2LR06_323_Tope_Por_Menor:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction

scope Test_W2LR06_323_Tope_Por_Menor:
  # El tope es «por menor», no por declaración: dos hijos con 2.000,00 y 3.000,00 euros agotan cada
  # uno sus 600,00 euros (30 % → 600,00 y 900,00 recortados) → 1.200,00.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $2,000.00
     };
     LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $3,000.00
     }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2LR06_323_Gasto_Cero:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction

scope Test_W2LR06_323_Gasto_Cero:
  # Base en `$0`: el 30 % de cero es cero.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $0.00
     }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR06_323_Gasto_De_Un_Centimo:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction

scope Test_W2LR06_323_Gasto_De_Un_Centimo:
  # Base en `$0.01`: 30 % × 0,01 = 0,003, que no llega al céntimo de deducción.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $0.01
     }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR06_323_Gasto_Negativo:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction

scope Test_W2LR06_323_Gasto_Negativo:
  # `negative_money`: un gasto negativo está fuera de contrato (ADR 003 §4.4) y el sumando se acota en
  # cero; la deducción no puede restar de la de otro hijo (ADR 003 §4.1).
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: -$1,000.00
     };
     LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $2,000.00
     }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2LR06_323_Sin_Hijos:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction

scope Test_W2LR06_323_Sin_Hijos:
  # `empty_and_singleton_list`, extremo inferior: ningún menor que genere gasto → $0.00 sin regla
  # aparte.
  definition result.children equals []
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR06_323_Un_Solo_Hijo:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction

scope Test_W2LR06_323_Un_Solo_Hijo:
  # `empty_and_singleton_list`, extremo superior: la lista de un solo elemento, con el caso del
  # art. 32.3 que recoge el ADR 006 §13 para el menor de 2 años con 2.500,00 euros de gasto:
  # 30 % × 2.500,00 = 750,00 → tope 600,00 → $600.00.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $2,500.00
     }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2LR06_323_Prorrateo_Con_Tope:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction

scope Test_W2LR06_323_Prorrateo_Con_Tope:
  # «En caso de declaraciones individuales, el importe de las cantidades abonadas y el límite máximo a
  # deducir se prorratearán por partes iguales entre los progenitores con derecho a su aplicación»:
  # el mínimo se forma antes del reparto y 600,00 ÷ 2 = 300,00, que es el mismo resultado que
  # prorratear el tope (300,00) y el gasto (1.250,00 → 375,00).
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $2,500.00
     }]
  definition result.taxpayers_sharing_deduction equals 2
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR06_323_Prorrateo_Sin_Tope:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction

scope Test_W2LR06_323_Prorrateo_Sin_Tope:
  # Sin que muerda el tope: 30 % × 1.000,00 = 300,00 entre dos progenitores con derecho → 150,00.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $1,000.00
     }]
  definition result.taxpayers_sharing_deduction equals 2
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2LR06_323_Divisor_Cero:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction

scope Test_W2LR06_323_Divisor_Cero:
  # `zero_divisor`: `taxpayers_sharing_deduction` vale 0, fuera de la precondición «>= 1» de la spec.
  # El divisor se acota a 1 y el importe entero recae en el contribuyente (ADR 003 §3.e.2 y §4.4).
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $1,000.00
     }]
  definition result.taxpayers_sharing_deduction equals 0
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR06_323_Limite_De_Renta_No_Cumplido:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction

scope Test_W2LR06_323_Limite_De_Renta_No_Cumplido:
  # Art. 32.3, párrafo quinto: sin el límite de base liquidable que resuelve W2-LR-03 no hay
  # deducción, aunque el gasto sea de 2.500,00 euros.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $2,500.00
     }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals false
  assertion result.small_municipality_childcare_deduction = $0.00
```

## 2. Artículo 32.5 — 100 euros mensuales por cada hijo de 0 a 3 años

```catala
#[test]
declaration scope Test_W2LR06_325_Doce_Meses:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction

scope Test_W2LR06_325_Doce_Meses:
  # Art. 32.5: «La deducción será de 100 euros al mes por cada hijo de 0 a 3 años». Los doce últimos
  # días de mes del ejercicio concurren las dos circunstancias: 100,00 × 12 = 1.200,00, sin dividir
  # por 12 porque la cuantía es mensual y no anual.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths {
       -- qualifying_months: 12
     }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2LR06_325_Un_Mes:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction

scope Test_W2LR06_325_Un_Mes:
  # Frontera `u` de la cuantía mensual: un solo mes computable → 100,00.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths {
       -- qualifying_months: 1
     }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2LR06_325_Cero_Meses:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction

scope Test_W2LR06_325_Cero_Meses:
  # Frontera inferior de la cuantía mensual: el mes en que no concurren las dos circunstancias no
  # computa → $0.00.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths {
       -- qualifying_months: 0
     }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR06_325_Dos_Meses:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction

scope Test_W2LR06_325_Dos_Meses:
  # La frontera `u + 0,01` de una cuantía mensual es el mes siguiente: dos meses computables →
  # 200,00.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths {
       -- qualifying_months: 2
     }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2LR06_325_Tres_Anos_Los_Cumple_Despues_Del_Devengo:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction

scope Test_W2LR06_325_Tres_Anos_Los_Cumple_Despues_Del_Devengo:
  # Frontera de los tres años por el lado que conserva el derecho: nacido el |2024-01-01|, a la fecha
  # de devengo |2026-12-31| todavía no ha cumplido los tres años —los cumple el |2027-01-01|—, así
  # que los doce últimos días de mes del ejercicio lo cuentan → 1.200,00.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths {
       -- qualifying_months: 12
     }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2LR06_325_Tres_Anos_Los_Cumple_El_Devengo:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction

scope Test_W2LR06_325_Tres_Anos_Los_Cumple_El_Devengo:
  # Frontera de los tres años en el mismo día: nacido el |2023-12-31|, cumple los tres años el último
  # día de mes de la fecha de devengo |2026-12-31|, así que ese diciembre ya no computa y quedan once
  # meses → 1.100,00.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths {
       -- qualifying_months: 11
     }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_W2LR06_325_Tres_Anos_Los_Cumple_En_Junio:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction

scope Test_W2LR06_325_Tres_Anos_Los_Cumple_En_Junio:
  # Nacido el |2023-06-15|: cumple los tres años en junio de 2026, de modo que cuentan los cinco
  # últimos días de mes anteriores (enero a mayo) → 500,00.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths {
       -- qualifying_months: 5
     }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2LR06_325_Dos_Hijos:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction

scope Test_W2LR06_325_Dos_Hijos:
  # La cuantía es «por cada hijo»: doce meses del primero y seis del segundo → 1.200,00 + 600,00.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths {
       -- qualifying_months: 12
     };
     LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths {
       -- qualifying_months: 6
     }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2LR06_325_Un_Solo_Hijo:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction

scope Test_W2LR06_325_Un_Solo_Hijo:
  # `empty_and_singleton_list`, extremo superior: la lista de un solo elemento, tres meses → 300,00.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths {
       -- qualifying_months: 3
     }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR06_325_Sin_Hijos:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction

scope Test_W2LR06_325_Sin_Hijos:
  # `empty_and_singleton_list`, extremo inferior: ningún hijo de 0 a 3 años → $0.00.
  definition result.children equals []
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR06_325_Prorrateo:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction

scope Test_W2LR06_325_Prorrateo:
  # «En el caso de presentación de declaraciones individuales, el importe de 100 euros mensuales se
  # prorrateará por partes iguales entre los progenitores que cumplan los requisitos»: 1.200,00 ÷ 2.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths {
       -- qualifying_months: 12
     }]
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.under_three_monthly_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2LR06_325_Prorrateo_No_Entero:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction

scope Test_W2LR06_325_Prorrateo_No_Entero:
  # El reparto se arrastra en `decimal` y se redondea una sola vez: 100,00 ÷ 3 = 33,3333… → 33,33.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths {
       -- qualifying_months: 1
     }]
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.under_three_monthly_deduction = $33.33
```

```catala
#[test]
declaration scope Test_W2LR06_325_Divisor_Cero:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction

scope Test_W2LR06_325_Divisor_Cero:
  # `zero_divisor`: el número de progenitores vale 0, fuera de la precondición «>= 1». Se acota a 1 y
  # el importe recae entero en el contribuyente (ADR 003 §3.e.2 y §4.4): 100,00 × 3.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths {
       -- qualifying_months: 3
     }]
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.under_three_monthly_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR06_325_Meses_Negativos:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction

scope Test_W2LR06_325_Meses_Negativos:
  # Un número de meses negativo queda fuera de la precondición «de 0 a 12» de la spec congelada: el
  # sumando se acota en cero y la deducción no se convierte en un aumento de la cuota diferencial
  # (ADR 003 §4.1).
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths {
       -- qualifying_months: -3
     }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $0.00
```

## 3. Artículo 32.6 — el 20 % y el tope de 600 euros por hijo

```catala
#[test]
declaration scope Test_W2LR06_326_Veinte_Por_Ciento:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction

scope Test_W2LR06_326_Veinte_Por_Ciento:
  # Caso de control del ADR 006 §13 para el art. 32.6: un menor de 2 años con 2.500,00 euros de
  # gasto no subvencionado → 20 % × 2.500,00 = 500,00, por debajo del tope de 600,00.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $2,500.00
     }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2LR06_326_Tope_Frontera_Inferior:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction

scope Test_W2LR06_326_Tope_Frontera_Inferior:
  # Frontera `u - 0,01` del tope por hijo en el espacio de la salida: 20 % × 2.999,95 = 599,99
  # exactos, un céntimo por debajo del límite.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $2,999.95
     }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $599.99
```

```catala
#[test]
declaration scope Test_W2LR06_326_Tope_Exacto:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction

scope Test_W2LR06_326_Tope_Exacto:
  # Frontera `u`: 20 % × 3.000,00 = 600,00 exactos, que es el límite y no lo supera.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $3,000.00
     }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2LR06_326_Tope_Frontera_Superior:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction

scope Test_W2LR06_326_Tope_Frontera_Superior:
  # Frontera `u + 0,01` del tope en el espacio de la entrada: 20 % × 3.000,05 = 600,01, que el límite
  # de 600,00 absorbe.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $3,000.05
     }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2LR06_326_Tope_Por_Hijo:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction

scope Test_W2LR06_326_Tope_Por_Hijo:
  # «con el límite máximo de 600 euros por hijo»: el tope se agota hijo a hijo. 20 % × 1.000,00 =
  # 200,00 y 20 % × 3.000,00 = 600,00 → 800,00.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $1,000.00
     };
     LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $3,000.00
     }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $800.00
```

```catala
#[test]
declaration scope Test_W2LR06_326_Tres_Anos_Gasto_Hasta_El_Mes_Anterior:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction

scope Test_W2LR06_326_Tres_Anos_Gasto_Hasta_El_Mes_Anterior:
  # Frontera de los tres años en el art. 32.6: el Manual de Renta 2025 admite la deducción «por los
  # gastos de escolarización satisfechos hasta el mes anterior al cumplimiento de esa edad», así que
  # el hijo nacido el |2023-06-15| llega con 1.500,00 euros de gasto depurado → 20 % × 1.500,00 =
  # 300,00.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $1,500.00
     }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR06_326_Gasto_Cero:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction

scope Test_W2LR06_326_Gasto_Cero:
  # Base en `$0`: no hay gasto de escolarización que deducir.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $0.00
     }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR06_326_Gasto_De_Un_Centimo:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction

scope Test_W2LR06_326_Gasto_De_Un_Centimo:
  # Base en `$0.01`: 20 % × 0,01 = 0,002, que no llega al céntimo de deducción.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $0.01
     }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR06_326_Gasto_Negativo:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction

scope Test_W2LR06_326_Gasto_Negativo:
  # `negative_money`: un gasto negativo está fuera de contrato (ADR 003 §4.4) y el sumando se acota en
  # cero, sin restar de la deducción del otro hijo (ADR 003 §4.1).
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: -$1,000.00
     };
     LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $1,500.00
     }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR06_326_Sin_Hijos:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction

scope Test_W2LR06_326_Sin_Hijos:
  # `empty_and_singleton_list`, extremo inferior: ninguna escuela ni centro para ningún hijo → $0.00.
  definition result.children equals []
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR06_326_Un_Solo_Hijo:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction

scope Test_W2LR06_326_Un_Solo_Hijo:
  # `empty_and_singleton_list`, extremo superior: un solo hijo con 1.000,00 euros → 20 % → 200,00.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $1,000.00
     }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2LR06_326_Prorrateo:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction

scope Test_W2LR06_326_Prorrateo:
  # «En el caso de progenitores con derecho a deducción por el mismo descendiente y que presenten
  # declaraciones individuales, el importe se prorrateará por partes iguales entre ambos»: el mínimo
  # se forma antes del reparto y 500,00 ÷ 2 = 250,00.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $2,500.00
     }]
  definition result.taxpayers_sharing_deduction equals 2
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2LR06_326_Divisor_Cero:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction

scope Test_W2LR06_326_Divisor_Cero:
  # `zero_divisor`: `taxpayers_sharing_deduction` vale 0, fuera de la precondición «>= 1». Se acota a
  # 1 y el importe recae entero en el contribuyente (ADR 003 §3.e.2 y §4.4): 20 % × 1.000,00 = 200,00.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $1,000.00
     }]
  definition result.taxpayers_sharing_deduction equals 0
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2LR06_326_Limite_De_Renta_No_Cumplido:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction

scope Test_W2LR06_326_Limite_De_Renta_No_Cumplido:
  # Art. 32.6, párrafo quinto: sin el límite de base liquidable que resuelve W2-LR-03 no hay
  # deducción, aunque el gasto sea de 2.500,00 euros.
  definition result.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $2,500.00
     }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals false
  assertion result.childcare_deduction = $0.00
```

## 4. Artículos 32.3 y 32.6 — compatibilidad (ADR 006 §13)

```catala
#[test]
declaration scope Test_W2LR06_323_326_Compatibles:
  output pequenos scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
  output cualquier scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction

scope Test_W2LR06_323_326_Compatibles:
  # Caso de control del ADR 006 §13: un menor de 2 años con 2.500,00 euros de gasto no subvencionado,
  # residencia en un municipio del anexo I a fecha de devengo y un solo progenitor con derecho. Las
  # dos deducciones recaen sobre los mismos gastos y ninguno de los dos apartados declara la
  # incompatibilidad, así que se suman: 30 % × 2.500,00 = 750,00 → tope 600,00 para el art. 32.3 y
  # 20 % × 2.500,00 = 500,00 para el art. 32.6 → 1.100,00 entre las dos.
  definition pequenos.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $2,500.00
     }]
  definition pequenos.taxpayers_sharing_deduction equals 1
  definition pequenos.income_limit_met equals true
  definition cualquier.children equals
    [LaRioja_childcare_deductions.LaRiojaChildcareExpense {
       -- deductible_childcare_expenses: $2,500.00
     }]
  definition cualquier.taxpayers_sharing_deduction equals 1
  definition cualquier.income_limit_met equals true
  assertion pequenos.small_municipality_childcare_deduction = $600.00
  assertion cualquier.childcare_deduction = $500.00
```
