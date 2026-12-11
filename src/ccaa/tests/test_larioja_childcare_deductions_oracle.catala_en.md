> Using LaRioja_childcare_deductions

# Tests (Oracle) — W2-LR-06 Deducciones por hijos de 0 a 3 años: escuelas infantiles en pequeños
# municipios, 100 euros mensuales y escuelas infantiles de cualquier municipio (art. 32.3, 32.5 y 32.6)

**Oracle ciego.** Todos los valores esperados de este fichero están deducidos a mano desde el texto
legal fijado y desde la `catala-metadata` congelada por el Planner, con la aritmética escrita al lado
de cada caso, y no proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2). No se ha leído el
módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo o la especificación no
reproducen el BOE y se escala con el cierre JSON del ticket, **sin ajustar el caso**.

Norma fijada: `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (BOE-A-2017-13750, commit
`6342b51e829deabc0e0147bf848b84ec08e7c152`). Artículos **32.3** (líneas 475-488), **32.5**
(líneas 499-508) y **32.6** (líneas 509-520). La interfaz que se prueba es la `catala-metadata`
congelada en `docs/wave2_backlog/la_rioja.json`, con huella
`ddabfa9945cebd26e63e29bd9bee6c27fcc58295827d5d3893f65471a569636e`.

La puerta de este fichero es `clerk typecheck`, que prueba que los casos encajan con la spec
congelada; el cruce contra la implementación lo hace la auditoría *streaming* al juntar las ramas.

## 1. Lo que dicen los preceptos, en corto

**Art. 32.3** (`:475`, `:477`): «Deducción del 30% de los gastos en escuelas infantiles, centros de
educación infantil o personal contratado para el cuidado de hijos de 0 a 3 años, aplicable a
contribuyentes que fijen su residencia habitual en pequeños municipios de La Rioja dentro del periodo
impositivo, con el límite máximo de 600 euros por menor»; y «En caso de declaraciones individuales, el
importe de las cantidades abonadas y el límite máximo a deducir se prorratearán por partes iguales
entre los progenitores con derecho a su aplicación». El párrafo de renta (`:483`) llega ya resuelto en
`income_limit_met` (W2-LR-03). El párrafo de la base (`:487`): «La base de esta deducción tendrá como
límite para cada hijo el importe total del gasto efectivo no subvencionado satisfecho en el ejercicio»,
que el llamador entrega acotado en `deductible_childcare_expenses`.

**Art. 32.5** (`:505`): «La deducción será de 100 euros al mes por cada hijo de 0 a 3 años, siempre que
el contribuyente tuviera derecho al mínimo por descendientes […] Para aplicar la presente deducción,
el último día de cada mes deberán concurrir estas dos circunstancias: residir en uno de los municipios
mencionados y tener un hijo de 0 a 3 años con derecho a mínimo por descendientes. En el caso de
presentación de declaraciones individuales, el importe de 100 euros mensuales se prorrateará por
partes iguales entre los progenitores que cumplan los requisitos para tener derecho a ello». Este
apartado **no** tiene límite de base liquidable: por eso su *scope* no consume `income_limit_met`.

**Art. 32.6** (`:509`, `:511`, `:519`): «Deducción por cada hijo de 0 a 3 años del 20% de los gastos en
escuelas infantiles o centros de educación infantil de cualquier municipio de La Rioja, con el límite
máximo de 600 euros por menor»; y «En el caso de progenitores con derecho a deducción por el mismo
descendiente y que presenten declaraciones individuales, el importe se prorrateará por partes iguales
entre ambos».

**Compatibilidad con el art. 32.3.** Ninguno de los dos apartados declara incompatibilidad y el Manual
de la AEAT no la publica en ninguna de sus dos páginas; ADR 006 §13 resuelve que son compatibles y que
el llamador entrega los mismos gastos a los dos *scopes*. El caso de control de ese ADR (un menor de 2
años, 2.500,00 de gastos y un solo progenitor: 600,00 del art. 32.3 y 500,00 del art. 32.6) se
reproduce en `…_C_ADR006_S13_Compatibilidad_Con_32_3`, que asevera las dos salidas a la vez.

## 2. Contrato congelado: qué entrada sostiene cada magnitud

| Magnitud del BOE | Texto | Entrada / salida | Operador |
| :--- | :--- | :--- | :--- |
| «un 30% de las cantidades abonadas» | `:477` | `children[].deductible_childcare_expenses` | × 0,30 |
| «con el límite máximo de 600 euros por menor» | `:475`, `:477` | tope por sumando | `min(porcentaje × base, 600,00)` |
| «el importe […] y el límite máximo […] se prorratearán por partes iguales» | `:477` | `taxpayers_sharing_deduction` (≥ 1) | ÷ n de la base **y** del tope |
| «Solo podrán aplicarse esta deducción los contribuyentes cuya base liquidable general […]» | `:483` | `income_limit_met` | booleano ya resuelto |
| «La base de esta deducción tendrá como límite para cada hijo el importe total del gasto efectivo no subvencionado» | `:487` | `deductible_childcare_expenses` | precondición del llamador |
| «100 euros al mes por cada hijo de 0 a 3 años» | `:505` | `children[].qualifying_months` (0-12) | 100,00 × meses |
| «de 0 a 3 años» | `:499`, `:505`, `:509` | `qualifying_months` | edad cumplida < 3 |
| «un 20% de los gastos de escolarización no subvencionados» | `:509`, `:511` | `children[].deductible_childcare_expenses` | × 0,20 |
| «con el límite máximo de 600 euros por hijo» | `:509` | tope por sumando | `min(porcentaje × base, 600,00)` |
| «el importe se prorrateará por partes iguales entre ambos» | `:519` | `taxpayers_sharing_deduction` (≥ 1) | ÷ n de la base **y** del tope |

Consecuencia que fija esta tabla: los tres *scopes* son **sumas sobre la lista de menores**, con el
tope aplicado **por menor** y no por declaración, y con el prorrateo dividiendo el importe y el tope a
la vez. Ninguno de los tres tiene `label` ni `exception`: la metadata congelada no declara excepciones
legales en este bloque, así que no hay cadena de prelación que probar (ver §7).

## 3. Aritmética y convenciones con las que se fijan los valores esperados

1. **Una sola conversión a `money` por declaración** (ADR 003 §3.d.1, `AGENTS.md` §5.4). La cadena se
   arrastra en `decimal` —porcentaje × base, tope por menor, división entre los progenitores— y solo
   el total se convierte a `money`, al céntimo más próximo y **mitad al alza**. Los casos
   `…_A_Redondeo_Una_Sola_Vez_Sobre_La_Suma` (0,015 + 0,015 = 0,03 y no 0,04),
   `…_A_Redondeo_Mitad_Al_Alza` (0,015 → 0,02) y `…_B_Prorrateo_Seis_Progenitores_Redondeo_Al_Alza`
   (16,6666… → 16,67) están elegidos para que truncar o redondear dos veces dé otro importe.
2. **Suelo en `$0` en cada sumando, por separado** (ADR 003 §4.1).
   `…_A_Importe_Negativo_No_Resta_Al_Positivo` distingue la lectura correcta (300,00) de acotar la
   suma después de sumar (150,00) y de acotar el total (0,00).
3. **El tope de 600,00 es por menor, no por declaración**: `…_A_Tope_Por_Menor_Y_No_Por_Declaracion` y
   `…_C_Tope_Por_Menor_Y_No_Por_Declaracion` dan 1.200,00 con dos menores, y
   `…_A_Resultado_600_01_Tope_Por_Menor` da 600,01 porque el tope se aplica a cada sumando.
4. **El tope se aplica al producto y el prorrateo alcanza al tope**: dividir solo la base daría otra
   cifra (`…_A_Prorrateo_Dos_Progenitores_Sobre_El_Tope`: 300,00 frente a 375,00;
   `…_C_Prorrateo_Sobre_El_Tope`: 300,00 frente a 500,00), porque el texto prorratea «el importe de las
   cantidades abonadas **y** el límite máximo».
5. **Divisores blindados:** `taxpayers_sharing_deduction` a 0 se comporta como 1 (`Integer.max of (n, 1)`,
   ADR 003 §3.e), que es la precondición `>= 1` del llamador vista desde fuera de contrato. La
   precondición congelada es solo `>= 1`, de modo que 3 y 6 son entradas legales del contrato aunque un
   hogar real no las alcance; los casos con n = 3 y n = 6 existen para ver la dirección del redondeo.
6. **El umbral de «0 a 3 años» es la edad cumplida < 3** (ADR 003 §1.3, fila «menor de N años») y lo
   ejerce el llamador al contar `qualifying_months`: el menor deja de computar el día que cumple 3 años
   y el mes cuyo último día ya lo encuentra con 3 años no cuenta. Por eso un menor que cumple 3 años el
   31 de diciembre aporta 11 meses y uno que los cumple el 1 de enero del año siguiente aporta 12.
7. **`qualifying_months` es un recuento depurado**, no una fecha: el último día de cada mes deben
   concurrir la residencia en el municipio del anexo I y el derecho al mínimo por descendientes
   (`:505`), y el Manual de Renta 2025 excluye el mes del fallecimiento del hijo o del progenitor.

## 4. Cálculo a mano — art. 32.3, `LaRiojaSmallMunicipalityChildcareDeduction`

Tope por menor: 600,00 €, que el 30 % alcanza con una base de 2.000,00 € (2.000,00 × 0,30 = 600,00).

| Caso | Menores (base) | Progen. | Renta | Cálculo a mano | Esperado |
| :--- | :--- | ---: | :---: | :--- | ---: |
| `A_Tope_600_Base_Justo_Debajo` | 1.999,99 | 1 | sí | 0,30 × 1.999,99 = 599,997 → 600,00 | `$600.00` |
| `A_Tope_600_Base_Exacta` | 2.000,00 | 1 | sí | 0,30 × 2.000,00 = 600,00 exacto | `$600.00` |
| `A_Tope_600_Base_Justo_Encima` | 2.000,01 | 1 | sí | 0,30 × 2.000,01 = 600,003 → tope 600,00 | `$600.00` |
| `A_Tope_600_Base_Claramente_Debajo` | 1.999,90 | 1 | sí | 0,30 × 1.999,90 = 599,97, sin tocar el límite | `$599.97` |
| `A_Tope_600_Con_Holgura` | 2.500,00 | 1 | sí | 0,30 × 2.500,00 = 750,00 → tope 600,00 | `$600.00` |
| `A_Resultado_599_99_Justo_Debajo_Del_Tope` | 1.000,00 + 999,97 | 1 | sí | 300,00 + 299,991 = 599,991 → 599,99 | `$599.99` |
| `A_Resultado_600_00_Tope_Alcanzado` | 1.000,00 + 1.000,00 | 1 | sí | 300,00 + 300,00 = 600,00 | `$600.00` |
| `A_Resultado_600_01_Tope_Por_Menor` | 2.000,00 + 0,03 | 1 | sí | 600,00 + 0,009 = 600,009 → 600,01 | `$600.01` |
| `A_Tope_Por_Menor_Y_No_Por_Declaracion` | 2.500,00 + 2.500,00 | 1 | sí | 600,00 + 600,00 = 1.200,00 | `$1,200.00` |
| `A_Prorrateo_Dos_Progenitores_Sobre_El_Tope` | 2.500,00 | 2 | sí | min(750,00; 600,00) / 2 = 300,00 | `$300.00` |
| `A_Prorrateo_Tres_Progenitores` | 2.000,00 | 3 | sí | 600,00 / 3 = 200,00 | `$200.00` |
| `A_Prorrateo_Mitad_Al_Alza` | 0,10 | 2 | sí | 0,03 / 2 = 0,015 → 0,02 | `$0.02` |
| `A_Redondeo_Mitad_Al_Alza` | 0,05 | 1 | sí | 0,30 × 0,05 = 0,015 → 0,02 | `$0.02` |
| `A_Redondeo_Una_Sola_Vez_Sobre_La_Suma` | 0,05 + 0,05 | 1 | sí | 0,015 + 0,015 = 0,03 (un solo redondeo) | `$0.03` |
| `A_Importe_Cero` | 0,00 | 1 | sí | 0,30 × 0,00 = 0,00 | `$0.00` |
| `A_Importe_Un_Centimo` | 0,01 | 1 | sí | 0,30 × 0,01 = 0,003 → 0,00 (no 0,01) | `$0.00` |
| `A_Importe_Negativo` | -1.000,00 | 1 | sí | 0,30 × (-1.000,00) = -300,00 → suelo 0,00 | `$0.00` |
| `A_Importe_Negativo_No_Resta_Al_Positivo` | 1.000,00 + (-500,00) | 1 | sí | 300,00 + suelo(-150,00) = 300,00 | `$300.00` |
| `A_Lista_Vacia` | — | 1 | sí | sin menores no hay sumandos → 0,00 | `$0.00` |
| `A_Lista_Un_Solo_Menor` | 1.000,00 | 1 | sí | 0,30 × 1.000,00 = 300,00 | `$300.00` |
| `A_Divisor_Cero_Progenitores` | 2.000,00 | 0 | sí | 600,00 / max(0; 1) = 600,00 | `$600.00` |
| `A_Limite_Renta_No_Cumplido` | 2.500,00 | 1 | no | el párrafo `:483` excluye la deducción → 0,00 | `$0.00` |
| `A_Limite_Renta_No_Cumplido_Varios_Menores` | 2.500,00 + 1.000,00 | 1 | no | excluida: 0,00 aunque el tope quede sin usar | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Tope_600_Base_Justo_Debajo:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Tope_600_Base_Justo_Debajo:
  # Art. 32.3 (`:477`): «con el límite máximo de 600 euros por menor». Base u - 0,01 = 1.999,99:
  # 0,30 × 1.999,99 = 599,997, que al céntimo más próximo y mitad al alza es 600,00 y no 599,99.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $1,999.99 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Tope_600_Base_Exacta:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Tope_600_Base_Exacta:
  # Base u = 2.000,00: 0,30 × 2.000,00 = 600,00 exactos, que es el punto en que el tope empieza a
  # morder (ADR 003 §1.2: el límite pertenece al lado que concede, aquí «límite máximo de 600 euros»).
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $2,000.00 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Tope_600_Base_Justo_Encima:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Tope_600_Base_Justo_Encima:
  # Base u + 0,01 = 2.000,01: 0,30 × 2.000,01 = 600,003 y el tope lo deja en 600,00. La deducción
  # deja de crecer en este punto aunque la base siga subiendo.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $2,000.01 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Tope_600_Base_Claramente_Debajo:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Tope_600_Base_Claramente_Debajo:
  # Base 1.999,90: 0,30 × 1.999,90 = 599,97 exactos, por debajo del tope y sin redondeo que lo
  # alcance. Es el punto en que el tope todavía no muerde.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $1,999.90 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $599.97
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Tope_600_Con_Holgura:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Tope_600_Con_Holgura:
  # Caso de control de ADR 006 §13, mitad del art. 32.3: 2.500,00 de gastos y un solo progenitor con
  # derecho. Cálculo: 0,30 × 2.500,00 = 750,00 → tope 600,00 por menor.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $2,500.00 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Resultado_599_99_Justo_Debajo_Del_Tope:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Resultado_599_99_Justo_Debajo_Del_Tope:
  # Frontera del tope en el dominio del resultado, lado inferior: un menor de 1.000,00 aporta 300,00
  # y otro de 999,97 aporta 299,991; la suma 599,991 redondea a 599,99, un céntimo bajo 600,00.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $1,000.00 }; LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $999.97 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $599.99
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Resultado_600_00_Tope_Alcanzado:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Resultado_600_00_Tope_Alcanzado:
  # Frontera del tope en el dominio del resultado, punto exacto: dos menores de 1.000,00 aportan
  # 300,00 cada uno y la suma es 600,00, justo el importe máximo por menor sin que ningún sumando
  # llegue a morder el límite.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $1,000.00 }; LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $1,000.00 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Resultado_600_01_Tope_Por_Menor:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Resultado_600_01_Tope_Por_Menor:
  # Frontera del tope en el dominio del resultado, lado superior: el tope es por menor, así que dos
  # menores pueden superar los 600,00. Un menor de 2.000,00 aporta 600,00 y otro de 0,03 aporta
  # 0,009; la suma 600,009 redondea a 600,01. Con un tope por declaración el resultado sería 600,00.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $2,000.00 }; LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $0.03 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $600.01
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Tope_Por_Menor_Y_No_Por_Declaracion:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Tope_Por_Menor_Y_No_Por_Declaracion:
  # «con el límite máximo de 600 euros por menor» (`:475`): dos menores con 2.500,00 de gastos cada
  # uno dan 600,00 + 600,00 = 1.200,00. Un tope único por declaración daría 600,00.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $2,500.00 }; LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $2,500.00 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Prorrateo_Dos_Progenitores_Sobre_El_Tope:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Prorrateo_Dos_Progenitores_Sobre_El_Tope:
  # `:477`: «el importe de las cantidades abonadas y el límite máximo a deducir se prorratearán por
  # partes iguales». min(0,30 × 2.500,00; 600,00) = 600,00 y 600,00 / 2 = 300,00. Si solo se
  # prorrateara la base saldría 0,30 × 1.250,00 = 375,00 (sin llegar al tope), que es otra cifra.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $2,500.00 }]
  definition result.taxpayers_sharing_deduction equals 2
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Prorrateo_Tres_Progenitores:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Prorrateo_Tres_Progenitores:
  # La precondición congelada es «>= 1», así que 3 es un divisor legal del contrato: el tope de
  # 600,00 entre 3 partes iguales da 200,00 exactos, sin redondeo.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $2,000.00 }]
  definition result.taxpayers_sharing_deduction equals 3
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Prorrateo_Mitad_Al_Alza:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Prorrateo_Mitad_Al_Alza:
  # 0,30 × 0,10 = 0,03 y 0,03 / 2 = 0,015 exactos: la mitad se va al alza → 0,02. Truncar daría
  # 0,01, y la conversión a money es única y final (ADR 003 §3.d.1).
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $0.10 }]
  definition result.taxpayers_sharing_deduction equals 2
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Redondeo_Mitad_Al_Alza:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Redondeo_Mitad_Al_Alza:
  # 0,30 × 0,05 = 0,0150 exactos → 0,02 (truncar daría 0,01). Es el céntimo en que se ve el criterio
  # de redondeo de ADR 003 §3.d.1 sin que el tope intervenga.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $0.05 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Redondeo_Una_Sola_Vez_Sobre_La_Suma:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Redondeo_Una_Sola_Vez_Sobre_La_Suma:
  # Dos menores de 0,05 aportan 0,015 cada uno. La cadena se arrastra en decimal y se convierte una
  # sola vez: 0,015 + 0,015 = 0,03. Redondear por sumando daría 0,02 + 0,02 = 0,04.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $0.05 }; LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $0.05 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $0.03
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Importe_Cero:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Importe_Cero:
  # Punto $0 del umbral: 0,30 × 0,00 = 0,00 y el suelo de ADR 003 §4.1 lo deja en $0.00.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $0.00 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Importe_Un_Centimo:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Importe_Un_Centimo:
  # Punto $0,01 del umbral: 0,30 × 0,01 = 0,003, por debajo de medio céntimo → $0.00 y no $0.01.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $0.01 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Importe_Negativo:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Importe_Negativo:
  # Un gasto negativo literal es un dato fuera de dominio: 0,30 × (-1.000,00) = -300,00 y una
  # deducción en cuota nunca es negativa → suelo $0.00 (ADR 003 §4.1).
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: -$1,000.00 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Importe_Negativo_No_Resta_Al_Positivo:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Importe_Negativo_No_Resta_Al_Positivo:
  # Suelo por sumando: 0,30 × 1.000,00 = 300,00 y el segundo menor aporta suelo(-150,00) = 0,00, así
  # que el total es 300,00. Acotar la suma después de sumar daría 150,00 y acotar el total, 0,00.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $1,000.00 }; LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: -$500.00 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Lista_Vacia:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Lista_Vacia:
  # Extremo inferior del recorrido de la lista: sin menores no hay sumandos y la deducción es 0,00.
  definition result.children equals []
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Lista_Un_Solo_Menor:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Lista_Un_Solo_Menor:
  # Lista de un solo elemento: 0,30 × 1.000,00 = 300,00, muy por debajo del tope de 600,00, así que
  # la cifra es solo el porcentaje.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $1,000.00 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Divisor_Cero_Progenitores:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Divisor_Cero_Progenitores:
  # Divisor a 0: fuera de la precondición «>= 1», el cociente se blinda con Integer.max of (n, 1)
  # (ADR 003 §3.e), así que se comporta como un solo progenitor y el tope queda entero: 600,00.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $2,000.00 }]
  definition result.taxpayers_sharing_deduction equals 0
  definition result.income_limit_met equals true
  assertion result.small_municipality_childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Limite_Renta_No_Cumplido:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Limite_Renta_No_Cumplido:
  # `:483`: «Solo podrán aplicarse esta deducción los contribuyentes cuya base liquidable general
  # […] no exceda de 18.030 euros […] siempre que la base liquidable del ahorro […] no supere los
  # 1.800 euros». Con el límite incumplido, los 750,00 de base no producen deducción.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $2,500.00 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals false
  assertion result.small_municipality_childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_A_Limite_Renta_No_Cumplido_Varios_Menores:
  output result scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
scope Test_Oracle_LaRioja_LR06_A_Limite_Renta_No_Cumplido_Varios_Menores:
  # El límite de renta es una condición de la deducción, no un recorte proporcional: con dos menores
  # y el límite incumplido no se aplica ninguno de los dos, aunque el tope quede sin usar.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $2,500.00 }; LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $1,000.00 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals false
  assertion result.small_municipality_childcare_deduction = $0.00
```

## 5. Cálculo a mano — art. 32.5, `LaRiojaUnderThreeMonthlyDeduction`

La deducción es de 100,00 € al mes y por hijo, sin tope y sin límite de renta: su valor solo depende
del recuento de meses que entrega el llamador y del número de progenitores con derecho. El umbral de
edad es el de «de 0 a 3 años», que se ejerce al contar los meses: el menor deja de computar el día en
que cumple 3 años y el mes cuyo último día ya lo encuentra con 3 años no cuenta (ADR 003 §1.3, fila
«menor de N años»). La columna «Fecha» fija la fecha de nacimiento de la que sale el recuento.

| Caso | Menores (meses) | Progen. | Fecha del menor | Cálculo a mano | Esperado |
| :--- | :--- | ---: | :--- | :--- | ---: |
| `B_Doce_Meses_Un_Menor` | 12 | 1 | `2025-06-15` | 100,00 × 12 = 1.200,00 | `$1,200.00` |
| `B_Un_Mes` | 1 | 1 | — | 100,00 × 1 = 100,00 | `$100.00` |
| `B_Cero_Meses` | 0 | 1 | — | 100,00 × 0 = 0,00 | `$0.00` |
| `B_Dos_Hijos_Doce_Meses` | 12 + 12 | 1 | — | 1.200,00 + 1.200,00 = 2.400,00 | `$2,400.00` |
| `B_Mes_Suelo_Y_Mes_Techo` | 0 + 12 | 1 | — | 0,00 + 1.200,00 = 1.200,00 | `$1,200.00` |
| `B_Prorrateo_Dos_Progenitores` | 12 | 2 | — | 1.200,00 / 2 = 600,00 | `$600.00` |
| `B_Prorrateo_Tres_Progenitores` | 1 | 3 | — | 100,00 / 3 = 33,3333… → 33,33 | `$33.33` |
| `B_Prorrateo_Cinco_Meses_Tres_Progenitores` | 5 | 3 | — | 500,00 / 3 = 166,6666… → 166,67 | `$166.67` |
| `B_Prorrateo_Seis_Progenitores_Redondeo_Al_Alza` | 1 | 6 | — | 100,00 / 6 = 16,6666… → 16,67 (truncar 16,66) | `$16.67` |
| `B_Divisor_Cero_Progenitores` | 12 | 0 | — | 1.200,00 / max(0; 1) = 1.200,00 | `$1,200.00` |
| `B_Lista_Vacia` | — | 1 | — | sin menores no hay sumandos → 0,00 | `$0.00` |
| `B_Umbral_Tres_Anos_Exactos_Al_31_De_Diciembre` | 11 | 1 | `2023-12-31` | cumple 3 años el 31-12: ese mes no cuenta → 1.100,00 | `$1,100.00` |
| `B_Umbral_Tres_Anos_Un_Dia_Despues` | 12 | 1 | `2024-01-01` | cumple 3 años el 1-1-2027: cuentan los 12 meses → 1.200,00 | `$1,200.00` |
| `B_Umbral_Tres_Anos_Cumplidos_En_Enero` | 0 | 1 | `2023-01-01` | cumple 3 años el 1-1: ningún mes del ejercicio lo encuentra con menos de 3 años | `$0.00` |
| `B_Umbral_Tres_Anos_Cumplidos_En_Marzo` | 2 | 1 | `2023-03-15` | cuentan enero y febrero; el 31-03 ya tiene 3 → 200,00 | `$200.00` |
| `B_Nacido_En_29_De_Febrero_Bisiesto` | 12 | 1 | `2024-02-29` | todo el ejercicio con menos de 3 años → 1.200,00 | `$1,200.00` |
| `B_Meses_Negativos_Suelo` | -1 | 1 | — | 100,00 × (-1) = -100,00 → suelo 0,00 | `$0.00` |
| `B_Fallecimiento_Del_Hijo_En_Diciembre` | 11 | 1 | — | el mes del fallecimiento no computa: 11 meses → 1.100,00 | `$1,100.00` |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_B_Doce_Meses_Un_Menor:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction
scope Test_Oracle_LaRioja_LR06_B_Doce_Meses_Un_Menor:
  # Art. 32.5 (`:505`): «La deducción será de 100 euros al mes por cada hijo de 0 a 3 años». Un menor
  # nacido el |2025-06-15| cumple los doce últimos días de mes del ejercicio con menos de 3 años.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths { -- qualifying_months: 12 }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_B_Un_Mes:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction
scope Test_Oracle_LaRioja_LR06_B_Un_Mes:
  # Un solo mes computable: 100,00 × 1 = 100,00. Es el importe fijo mensual del `:505`, sin tope y
  # sin límite de base liquidable (el apartado 5 no lleva el párrafo de renta del 32.3 y del 32.6).
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths { -- qualifying_months: 1 }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_B_Cero_Meses:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction
scope Test_Oracle_LaRioja_LR06_B_Cero_Meses:
  # Punto $0 del umbral mensual: ningún mes cumple las dos circunstancias → 100,00 × 0 = 0,00.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths { -- qualifying_months: 0 }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_B_Dos_Hijos_Doce_Meses:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction
scope Test_Oracle_LaRioja_LR06_B_Dos_Hijos_Doce_Meses:
  # «por cada hijo de 0 a 3 años»: dos hijos con los doce meses dan 1.200,00 + 1.200,00 = 2.400,00.
  # Este apartado no tiene el tope de 600 euros por menor de los apartados 3 y 6.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths { -- qualifying_months: 12 }; LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths { -- qualifying_months: 12 }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $2,400.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_B_Mes_Suelo_Y_Mes_Techo:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction
scope Test_Oracle_LaRioja_LR06_B_Mes_Suelo_Y_Mes_Techo:
  # Los dos extremos del recuento en la misma lista: un hijo sin meses (0,00) y otro con los doce
  # (1.200,00), suma 1.200,00.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths { -- qualifying_months: 0 }; LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths { -- qualifying_months: 12 }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_B_Prorrateo_Dos_Progenitores:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction
scope Test_Oracle_LaRioja_LR06_B_Prorrateo_Dos_Progenitores:
  # `:505`: «el importe de 100 euros mensuales se prorrateará por partes iguales entre los
  # progenitores que cumplan los requisitos». 1.200,00 / 2 = 600,00.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths { -- qualifying_months: 12 }]
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.under_three_monthly_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_B_Prorrateo_Tres_Progenitores:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction
scope Test_Oracle_LaRioja_LR06_B_Prorrateo_Tres_Progenitores:
  # 100,00 / 3 = 33,3333… y la conversión a money al céntimo más próximo da 33,33.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths { -- qualifying_months: 1 }]
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.under_three_monthly_deduction = $33.33
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_B_Prorrateo_Cinco_Meses_Tres_Progenitores:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction
scope Test_Oracle_LaRioja_LR06_B_Prorrateo_Cinco_Meses_Tres_Progenitores:
  # 100,00 × 5 = 500,00 y 500,00 / 3 = 166,6666…, que al céntimo más próximo es 166,67 (truncar
  # daría 166,66). La suma se arrastra en decimal y la conversión es única.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths { -- qualifying_months: 5 }]
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.under_three_monthly_deduction = $166.67
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_B_Prorrateo_Seis_Progenitores_Redondeo_Al_Alza:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction
scope Test_Oracle_LaRioja_LR06_B_Prorrateo_Seis_Progenitores_Redondeo_Al_Alza:
  # 100,00 / 6 = 16,6666… → 16,67 y no 16,66: la precondición congelada del divisor es solo «>= 1» y
  # este caso existe para ver la dirección del redondeo (ADR 003 §3.d.1).
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths { -- qualifying_months: 1 }]
  definition result.taxpayers_sharing_deduction equals 6
  assertion result.under_three_monthly_deduction = $16.67
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_B_Divisor_Cero_Progenitores:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction
scope Test_Oracle_LaRioja_LR06_B_Divisor_Cero_Progenitores:
  # Divisor a 0: Integer.max of (n, 1) lo trata como un progenitor (ADR 003 §3.e) y la deducción
  # queda en los 1.200,00 anuales íntegros.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths { -- qualifying_months: 12 }]
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.under_three_monthly_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_B_Lista_Vacia:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction
scope Test_Oracle_LaRioja_LR06_B_Lista_Vacia:
  # Lista vacía: no hay hijos de 0 a 3 años con derecho a mínimo por descendientes → 0,00.
  definition result.children equals []
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_B_Umbral_Tres_Anos_Exactos_Al_31_De_Diciembre:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction
scope Test_Oracle_LaRioja_LR06_B_Umbral_Tres_Anos_Exactos_Al_31_De_Diciembre:
  # Umbral de los tres años en su valor exacto. Menor nacido el |2023-12-31|: el último día de
  # diciembre de 2026 (|2026-12-31|, fin de mes) ya tiene 3 años cumplidos, así que ese mes no
  # cumple «tener un hijo de 0 a 3 años» (`:505`) y computan los once anteriores: 100,00 × 11.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths { -- qualifying_months: 11 }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_B_Umbral_Tres_Anos_Un_Dia_Despues:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction
scope Test_Oracle_LaRioja_LR06_B_Umbral_Tres_Anos_Un_Dia_Despues:
  # El lado que concede del mismo umbral: menor nacido el |2024-01-01|, que cumple 3 años el 1 de
  # enero de 2027. El |2026-12-31| todavía tiene 2 años, así que computan los doce meses.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths { -- qualifying_months: 12 }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_B_Umbral_Tres_Anos_Cumplidos_En_Enero:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction
scope Test_Oracle_LaRioja_LR06_B_Umbral_Tres_Anos_Cumplidos_En_Enero:
  # Menor nacido el |2023-01-01|: cumple 3 años el 1 de enero de 2026, así que el último día de
  # enero (|2026-01-31|) ya lo encuentra con 3 años y ningún mes del ejercicio computa: 0 → 0,00.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths { -- qualifying_months: 0 }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_B_Umbral_Tres_Anos_Cumplidos_En_Marzo:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction
scope Test_Oracle_LaRioja_LR06_B_Umbral_Tres_Anos_Cumplidos_En_Marzo:
  # Menor nacido el |2023-03-15|: cumple 3 años el 15 de marzo de 2026. El |2026-01-31| y el
  # |2026-02-28| lo encuentran con menos de 3 años (fin de mes los dos) y el 31 de marzo ya no:
  # 2 meses → 200,00. Coincide con la regla del Manual de Renta 2025 para el art. 32.6, que admite
  # los gastos «hasta el mes anterior al cumplimiento de esa edad».
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths { -- qualifying_months: 2 }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_B_Nacido_En_29_De_Febrero_Bisiesto:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction
scope Test_Oracle_LaRioja_LR06_B_Nacido_En_29_De_Febrero_Bisiesto:
  # Fecha del 29 de febrero de un año bisiesto: menor nacido el |2024-02-29|. Ningún último día de
  # mes de 2026 lo encuentra con 3 años (los cumple en 2027), así que computan los doce meses.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths { -- qualifying_months: 12 }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_B_Meses_Negativos_Suelo:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction
scope Test_Oracle_LaRioja_LR06_B_Meses_Negativos_Suelo:
  # Recuento fuera de la precondición 0-12: 100,00 × (-1) = -100,00 y la deducción en cuota nunca es
  # negativa → suelo $0.00 por sumando (ADR 003 §4.1).
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths { -- qualifying_months: -1 }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_B_Fallecimiento_Del_Hijo_En_Diciembre:
  output result scope LaRioja_childcare_deductions.LaRiojaUnderThreeMonthlyDeduction
scope Test_Oracle_LaRioja_LR06_B_Fallecimiento_Del_Hijo_En_Diciembre:
  # El Manual de Renta 2025 precisa que «en caso de fallecimiento del hijo o del progenitor, la
  # deducción no resulta aplicable por el mes en el que haya tenido lugar el fallecimiento, incluso
  # si se ha producido el último día del mes»; el recuento llega depurado y computa 11 meses.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaUnderThreeChildMonths { -- qualifying_months: 11 }]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.under_three_monthly_deduction = $1,100.00
```

## 6. Cálculo a mano — art. 32.6, `LaRiojaChildcareDeduction`

Tope por menor: 600,00 €, que el 20 % alcanza con una base de 3.000,00 € (3.000,00 × 0,20 = 600,00).

| Caso | Menores (base) | Progen. | Renta | Cálculo a mano | Esperado |
| :--- | :--- | ---: | :---: | :--- | ---: |
| `C_Tope_600_Base_Justo_Debajo` | 2.999,95 | 1 | sí | 0,20 × 2.999,95 = 599,99 exactos | `$599.99` |
| `C_Tope_600_Base_Exacta` | 3.000,00 | 1 | sí | 0,20 × 3.000,00 = 600,00 exacto | `$600.00` |
| `C_Tope_600_Base_Justo_Encima` | 3.000,01 | 1 | sí | 0,20 × 3.000,01 = 600,002 → tope 600,00 | `$600.00` |
| `C_Tope_600_Con_Holgura` | 5.000,00 | 1 | sí | 0,20 × 5.000,00 = 1.000,00 → tope 600,00 | `$600.00` |
| `C_Resultado_600_01_Tope_Por_Menor` | 3.000,00 + 0,05 | 1 | sí | 600,00 + 0,01 = 600,01 (tope por menor) | `$600.01` |
| `C_Tope_Por_Menor_Y_No_Por_Declaracion` | 5.000,00 + 3.000,00 | 1 | sí | 600,00 + 600,00 = 1.200,00 | `$1,200.00` |
| `C_ADR006_S13_Control_Un_Menor` | 2.500,00 | 1 | sí | 0,20 × 2.500,00 = 500,00 ≤ 600,00 | `$500.00` |
| `C_ADR006_S13_Compatibilidad_Con_32_3` | 2.500,00 | 1 | sí | 32.3 → 600,00 y 32.6 → 500,00 (1.100,00 en total) | `$600.00` y `$500.00` |
| `C_Prorrateo_Dos_Progenitores` | 3.000,00 | 2 | sí | min(600,00; 600,00) / 2 = 300,00 | `$300.00` |
| `C_Prorrateo_Sobre_El_Tope` | 5.000,00 | 2 | sí | min(1.000,00; 600,00) / 2 = 300,00 | `$300.00` |
| `C_Prorrateo_Mitad_Al_Alza` | 0,05 | 2 | sí | 0,20 × 0,05 = 0,01; 0,01 / 2 = 0,005 → 0,01 | `$0.01` |
| `C_Redondeo_Una_Sola_Vez_Sobre_La_Suma` | 0,03 + 0,03 | 1 | sí | 0,006 + 0,006 = 0,012 → 0,01 (un solo redondeo) | `$0.01` |
| `C_Importe_Cero` | 0,00 | 1 | sí | 0,20 × 0,00 = 0,00 | `$0.00` |
| `C_Importe_Un_Centimo` | 0,01 | 1 | sí | 0,20 × 0,01 = 0,002 → 0,00 | `$0.00` |
| `C_Importe_Negativo` | -1.000,00 | 1 | sí | 0,20 × (-1.000,00) = -200,00 → suelo 0,00 | `$0.00` |
| `C_Importe_Negativo_No_Resta_Al_Positivo` | 3.000,00 + (-1.000,00) | 1 | sí | 600,00 + suelo(-200,00) = 600,00 | `$600.00` |
| `C_Lista_Vacia` | — | 1 | sí | sin menores no hay sumandos → 0,00 | `$0.00` |
| `C_Lista_Un_Solo_Menor` | 1.000,00 | 1 | sí | 0,20 × 1.000,00 = 200,00 | `$200.00` |
| `C_Divisor_Cero_Progenitores` | 3.000,00 | 0 | sí | 600,00 / max(0; 1) = 600,00 | `$600.00` |
| `C_Limite_Renta_No_Cumplido` | 2.500,00 | 1 | no | el párrafo `:517` excluye la deducción → 0,00 | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_C_Tope_600_Base_Justo_Debajo:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction
scope Test_Oracle_LaRioja_LR06_C_Tope_600_Base_Justo_Debajo:
  # Art. 32.6 (`:509`): «con el límite máximo de 600 euros por menor». Base u - 0,01 = 2.999,95:
  # 0,20 × 2.999,95 = 599,99 exactos, un céntimo por debajo del tope.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $2,999.95 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $599.99
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_C_Tope_600_Base_Exacta:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction
scope Test_Oracle_LaRioja_LR06_C_Tope_600_Base_Exacta:
  # Base u = 3.000,00: 0,20 × 3.000,00 = 600,00 exactos, el punto en que el tope empieza a morder.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $3,000.00 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_C_Tope_600_Base_Justo_Encima:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction
scope Test_Oracle_LaRioja_LR06_C_Tope_600_Base_Justo_Encima:
  # Base u + 0,01 = 3.000,01: 0,20 × 3.000,01 = 600,002 y el tope lo deja en 600,00.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $3,000.01 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_C_Tope_600_Con_Holgura:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction
scope Test_Oracle_LaRioja_LR06_C_Tope_600_Con_Holgura:
  # 0,20 × 5.000,00 = 1.000,00, acotado en los 600,00 por menor del `:509`.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $5,000.00 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_C_Resultado_600_01_Tope_Por_Menor:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction
scope Test_Oracle_LaRioja_LR06_C_Resultado_600_01_Tope_Por_Menor:
  # El tope es por menor: 3.000,00 aportan 600,00 y 0,05 aportan 0,01, de modo que la suma 600,01
  # supera los 600,00. Con un tope único por declaración el resultado sería 600,00.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $3,000.00 }; LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $0.05 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $600.01
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_C_Tope_Por_Menor_Y_No_Por_Declaracion:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction
scope Test_Oracle_LaRioja_LR06_C_Tope_Por_Menor_Y_No_Por_Declaracion:
  # «con el límite máximo de 600 euros por hijo» (`:509`): dos hijos con 5.000,00 y 3.000,00 de
  # gasto dan 600,00 + 600,00 = 1.200,00.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $5,000.00 }; LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $3,000.00 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_C_ADR006_S13_Control_Un_Menor:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction
scope Test_Oracle_LaRioja_LR06_C_ADR006_S13_Control_Un_Menor:
  # Caso de control de ADR 006 §13, mitad del art. 32.6: un menor de 2 años con 2.500,00 de gastos
  # no subvencionados, residencia en un municipio del anexo I y un solo progenitor con derecho.
  # Cálculo: 0,20 × 2.500,00 = 500,00, por debajo del tope de 600,00.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $2,500.00 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_C_ADR006_S13_Compatibilidad_Con_32_3:
  output small scope LaRioja_childcare_deductions.LaRiojaSmallMunicipalityChildcareDeduction
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction
scope Test_Oracle_LaRioja_LR06_C_ADR006_S13_Compatibilidad_Con_32_3:
  # ADR 006 §13: los arts. 32.3 y 32.6 son compatibles y el llamador entrega los mismos gastos a los
  # dos scopes porque ninguno declara incompatibilidad. Con 2.500,00 y un solo progenitor con
  # derecho: 0,30 × 2.500,00 = 750,00 → tope 600,00 en el 32.3 y 0,20 × 2.500,00 = 500,00 en el
  # 32.6; el contribuyente aplica 1.100,00. Con la lectura incompatible aplicaría solo 600,00.
  definition small.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $2,500.00 }]
  definition small.taxpayers_sharing_deduction equals 1
  definition small.income_limit_met equals true
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $2,500.00 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion small.small_municipality_childcare_deduction = $600.00
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_C_Prorrateo_Dos_Progenitores:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction
scope Test_Oracle_LaRioja_LR06_C_Prorrateo_Dos_Progenitores:
  # `:519`: «el importe se prorrateará por partes iguales entre ambos». 0,20 × 3.000,00 = 600,00 y
  # 600,00 / 2 = 300,00 exactos.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $3,000.00 }]
  definition result.taxpayers_sharing_deduction equals 2
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_C_Prorrateo_Sobre_El_Tope:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction
scope Test_Oracle_LaRioja_LR06_C_Prorrateo_Sobre_El_Tope:
  # El prorrateo alcanza al tope: min(0,20 × 5.000,00; 600,00) = 600,00 y 600,00 / 2 = 300,00. Si
  # solo se prorrateara la base saldría 0,20 × 2.500,00 = 500,00, que es otra cifra.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $5,000.00 }]
  definition result.taxpayers_sharing_deduction equals 2
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_C_Prorrateo_Mitad_Al_Alza:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction
scope Test_Oracle_LaRioja_LR06_C_Prorrateo_Mitad_Al_Alza:
  # 0,20 × 0,05 = 0,01 exactos y 0,01 / 2 = 0,005, que es la mitad exacta de un céntimo: se va al
  # alza → 0,01 (truncar daría 0,00).
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $0.05 }]
  definition result.taxpayers_sharing_deduction equals 2
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_C_Redondeo_Una_Sola_Vez_Sobre_La_Suma:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction
scope Test_Oracle_LaRioja_LR06_C_Redondeo_Una_Sola_Vez_Sobre_La_Suma:
  # Dos menores de 0,03 aportan 0,006 cada uno; la cadena se arrastra en decimal y se convierte una
  # sola vez: 0,012 → 0,01. Redondear por sumando daría 0,01 + 0,01 = 0,02.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $0.03 }; LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $0.03 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_C_Importe_Cero:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction
scope Test_Oracle_LaRioja_LR06_C_Importe_Cero:
  # Punto $0 del umbral: 0,20 × 0,00 = 0,00, con el suelo de ADR 003 §4.1.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $0.00 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_C_Importe_Un_Centimo:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction
scope Test_Oracle_LaRioja_LR06_C_Importe_Un_Centimo:
  # Punto $0,01 del umbral: 0,20 × 0,01 = 0,002, por debajo de medio céntimo → $0.00.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $0.01 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_C_Importe_Negativo:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction
scope Test_Oracle_LaRioja_LR06_C_Importe_Negativo:
  # Gasto negativo literal: 0,20 × (-1.000,00) = -200,00 y una deducción en cuota nunca es negativa
  # → suelo $0.00 (ADR 003 §4.1).
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: -$1,000.00 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_C_Importe_Negativo_No_Resta_Al_Positivo:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction
scope Test_Oracle_LaRioja_LR06_C_Importe_Negativo_No_Resta_Al_Positivo:
  # Suelo por sumando: 0,20 × 3.000,00 = 600,00 y el segundo menor aporta suelo(-200,00) = 0,00, así
  # que el total es 600,00 y no 400,00 ni 0,00.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $3,000.00 }; LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: -$1,000.00 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_C_Lista_Vacia:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction
scope Test_Oracle_LaRioja_LR06_C_Lista_Vacia:
  # Lista vacía: ningún hijo matriculado de 0 a 3 años → 0,00.
  definition result.children equals []
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_C_Lista_Un_Solo_Menor:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction
scope Test_Oracle_LaRioja_LR06_C_Lista_Un_Solo_Menor:
  # Lista de un solo elemento: 0,20 × 1.000,00 = 200,00, por debajo del tope de 600,00.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $1,000.00 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_C_Divisor_Cero_Progenitores:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction
scope Test_Oracle_LaRioja_LR06_C_Divisor_Cero_Progenitores:
  # Divisor a 0: Integer.max of (n, 1) lo trata como un progenitor (ADR 003 §3.e) y el tope queda
  # entero: 600,00.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $3,000.00 }]
  definition result.taxpayers_sharing_deduction equals 0
  definition result.income_limit_met equals true
  assertion result.childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_LR06_C_Limite_Renta_No_Cumplido:
  output result scope LaRioja_childcare_deductions.LaRiojaChildcareDeduction
scope Test_Oracle_LaRioja_LR06_C_Limite_Renta_No_Cumplido:
  # `:517`, el mismo párrafo del art. 32.3: con el límite de base liquidable incumplido no se aplica
  # la deducción aunque los 2.500,00 de gasto den 500,00, por debajo del tope.
  definition result.children equals [LaRioja_childcare_deductions.LaRiojaChildcareExpense { -- deductible_childcare_expenses: $2,500.00 }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals false
  assertion result.childcare_deduction = $0.00
```

## 7. Lo que este ticket no ejerce, y por qué

- **Escala autonómica y columna «cuota íntegra» (ADR 003 §1.2).** Este ticket no toca ninguna escala:
  los tres artículos son deducciones en cuota, no tramos de base liquidable. Los tres *scopes* no
  reciben ni devuelven una base, así que no hay tramo cuyo límite haya que atribuir al inferior ni
  cuadro del BOE que cuadrar; esa parte del protocolo la cubre `test_larioja_scale_oracle.catala_en.md`.
- **Cadena de excepciones `label`/`exception`.** La `catala-metadata` congelada no declara ninguna
  excepción legal en este bloque, así que no hay prelación entre excepciones que probar. La única
  condición excluyente, el límite de base liquidable de los arts. 32.3 y 32.6, llega resuelta como
  booleano `income_limit_met` y se prueba con su rama cierta y su rama falsa; no se modela con una
  condición negativa del estilo `not cond` (`AGENTS.md` §1.2), porque la deducción excluida vale
  simplemente `$0.00`.
- **Requisitos que el llamador resuelve y por eso no son entradas** (ADR 003 §4.2): la residencia en un
  municipio del anexo I y su mantenimiento a fecha de devengo, la actividad laboral fuera del domicilio
  familiar, la matriculación al menos la mitad de la jornada o el contrato de empleada del hogar, el
  derecho al mínimo por descendientes, la convivencia con el menor y las circunstancias de los
  arts. 42.3.b) y d) LIRPF que excluyen rendimientos en especie exentos.
- **La permanencia de tres años del art. 32.5** no entra en el cálculo de la deducción del ejercicio:
  el apartado 5 la configura como obligación de devolver lo indebidamente practicado con intereses de
  demora en la declaración del año del incumplimiento, no como un recorte del importe de este año.

## 8. Resumen de fronteras y clases de entrada cubiertas

**Umbral de 600,00 € (arts. 32.3 y 32.6), por menor.** Los tres puntos en el dominio de la base son
`u - 0,01` = 1.999,99 y 2.999,95 (los dos porcentajes), `u` = 2.000,00 y 3.000,00 (el punto exacto) y
`u + 0,01` = 2.000,01 y 3.000,01 (el tope mordiendo). En el dominio del resultado los tres puntos son
599,99, 600,00 y 600,01, con los casos `…_A_Resultado_*` y `…_C_Resultado_600_01_Tope_Por_Menor`.

**Umbral de 100,00 € (art. 32.5), por mes y por hijo.** El importe es una cuantía fija, no un
porcentaje de una base continua, así que sus vecinos 99,99 y 100,01 no son alcanzables: el resultado es
`100,00 × meses / progenitores` y con los divisores del contrato no produce esos dos importes. La
frontera observable es el recuento mensual (0 meses = `$0.00`, 1 mes = `$100.00`, 12 meses =
`$1,200.00`) y el divisor, cubiertos por `…_B_Cero_Meses`, `…_B_Un_Mes` y `…_B_Doce_Meses_Un_Menor`.

**Umbral de tres años (edad).** Se ejerce al contar `qualifying_months` y se prueba en su valor exacto
con `…_B_Umbral_Tres_Anos_Exactos_Al_31_De_Diciembre` (11 meses, `$1,100.00`), en el lado que concede
con `…_B_Umbral_Tres_Anos_Un_Dia_Despues` (12 meses, `$1,200.00`) y en los dos extremos del
cumplimiento dentro del ejercicio con `…_B_Umbral_Tres_Anos_Cumplidos_En_Enero` (`$0.00`) y
`…_B_Umbral_Tres_Anos_Cumplidos_En_Marzo` (`$200.00`).

**Clases de entrada.** `negative_money`: `…_A_Importe_Negativo` y `…_C_Importe_Negativo` con el literal
`-$1,000.00`. `zero_divisor`: `…_A_Divisor_Cero_Progenitores`, `…_B_Divisor_Cero_Progenitores` y
`…_C_Divisor_Cero_Progenitores`, con `taxpayers_sharing_deduction` a `0`. `empty_and_singleton_list`:
`…_A_Lista_Vacia` / `…_A_Lista_Un_Solo_Menor`, y lo mismo en los otros dos *scopes*. `boundary_dates`:
el 31 de diciembre de devengo y los fines de mes del art. 32.5 (`|2026-12-31|`, `|2026-01-31|`,
`|2026-02-28|`) y el 29 de febrero bisiesto (`|2024-02-29|`) en `…_B_Nacido_En_29_De_Febrero_Bisiesto`.

**Suelo `$0` y `$0,01`.** `…_A_Importe_Cero` y `…_A_Importe_Un_Centimo` (y sus equivalentes del
art. 32.6) fijan los dos puntos del extremo inferior del importe.
