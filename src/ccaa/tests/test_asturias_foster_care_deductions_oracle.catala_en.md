> Using Asturias_foster_care_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AS-05 Acogimiento no remunerado de mayores de 65 años (art. 3) y acogimiento familiar de menores (art. 13)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que la implementación (o la `catala-metadata` congelada) no reproduce el BOE, y se escala con el
cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (norma `BOE-A-2015-945`, commit
`f5bc52e42410dd553485148208fe2b952c8d15cc`), artículo 3 (líneas 257-273) y artículo 13 (líneas
417-423), 24 líneas exactas. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/asturias.json`, ticket `W2-AS-05`, con huella
`f8321e809ca74b0ee6b38e229e271ee943700133a2f0e769e65403c282e4b426`.

## 1. El texto que fija las dos deducciones

Artículo 3, copiado literalmente del texto fijado:

###### Artículo 3. Deducción por acogimiento no remunerado de mayores de 65 años.

1\. El contribuyente podrá deducir 500 euros por cada persona mayor de 65 años que conviva con él durante más de 183 días al año en régimen de acogimiento sin contraprestación.

2\. La presente deducción no será de aplicación cuando:

a) El acogedor o acogido perciban ayudas o subvenciones del Principado de Asturias por causa del acogimiento.

b) El acogido esté ligado al contribuyente por un vínculo de parentesco de consanguinidad o de afinidad de grado igual o inferior al tercero.

3\. Sólo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 26.000 euros en tributación individual ni a 37.000 euros en tributación conjunta.

4\. Cuando el sujeto acogido conviva con más de un contribuyente, el importe de la deducción se prorrateará por partes iguales entre los contribuyentes que convivan con el acogido y se aplicará únicamente en la declaración de aquéllos que cumplan las condiciones establecidas para ser beneficiarios de la misma.

5\. El contribuyente que desee gozar de la deducción deberá estar en posesión del documento acreditativo del correspondiente acogimiento no remunerado, expedido por la Consejería competente en materia de asuntos sociales.

Artículo 13, copiado literalmente del texto fijado:

###### Artículo 13. Deducción por acogimiento familiar de menores.

1\. El contribuyente podrá aplicar una deducción de 500 euros por cada menor en régimen de acogimiento familiar, con exclusión de aquéllos que tengan finalidad preadoptiva, siempre que conviva con el menor 183 días durante el período impositivo. Si el tiempo de convivencia durante el período impositivo fuera superior a 90 e inferior a 183 días, el importe de la deducción por cada menor acogido será de 250 euros.

2\. Cuando exista más de un contribuyente con derecho a la aplicación de la deducción y éstos realicen declaración individual del impuesto, la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos.

## 2. Lo que se deduce de ese texto

### Scope `AsturiasNonRemuneratedFosterCareDeduction` (art. 3)

La deducción es una cuantía fija de 500 euros **por persona acogida** que cumpla el umbral de días,
reducida por el límite de base imponible y prorrateada por partes iguales:

`D_A = money( 500,00 × P ÷ max(N, 1) )` si `B ≤ L` y `0,00` si `B > L`

con `P` = número de elementos de `fostered_elderly_cohabitation_days` que superan 183 días,
`N` = `taxpayers_sharing_deduction`, `B` = `general_tax_base + savings_tax_base` y `L` = 26.000,00 en
`Individual` o 37.000,00 en `Joint`.

### Scope `AsturiasFamilyFosterCareDeduction` (art. 13)

`D_B = money( Σ_i m(días_i) ÷ max(N, 1) )` con

| Días de convivencia | `m` | Precepto |
| :--- | ---: | :--- |
| `< 0` o de `0` a `90` | 0,00 | art. 13.1: el tramo de 250 exige «superior a 90» |
| de `91` a `182` | 250,00 | art. 13.1: «superior a 90 e inferior a 183» |
| `≥ 183` | 500,00 | art. 13.1: la convivencia «183 días» se nombra como condición del derecho |

El art. 13 no tiene límite de base imponible: el precepto no lo fija y `AGENTS.md` §1.1 prohíbe
añadirlo (`docs/wave2_backlog/asturias.json`, nota del ticket). El alcance de los días de convivencia
—ya lo dice la nota del backlog— es `> 183` para el art. 3 («más de 183 días») y `>= 183` para el
art. 13 (que nombra los 183 días como condición, sin «más de»).

### Fórmulas del BOE y operador aplicado

| Fórmula del BOE | Operador | Fuente |
| :--- | :--- | :--- |
| «durante más de 183 días al año» (art. 3.1) | `días > 183` | ADR 003 §1.1, fila «más de U»: el valor exacto queda fuera |
| «conviva con el menor 183 días» (art. 13.1) | `días >= 183` | el precepto nombra 183 como condición; nota del backlog |
| «superior a 90 e inferior a 183 días» (art. 13.1) | `días > 90 and días < 183` | ADR 003 §1.1, dos fronteras abiertas |
| «no resulte superior a 26.000 euros … 37.000 euros» (art. 3.3) | `B <= L` | ADR 003 §1.1, fila «no superior a»: el valor exacto queda dentro |
| «por cada persona mayor de 65 años» (art. 3.1) | hecho del llamador | `fostered_elderly_cohabitation_days` no lleva la edad: la lista trae solo personas que la cumplen |
| «con exclusión de aquéllos que tengan finalidad preadoptiva» (art. 13.1) | hecho del llamador | `fostered_minors_cohabitation_days` trae solo menores sin esa finalidad |
| exclusiones del art. 3.2 (ayudas del Principado y parentesco ≤ 3.er grado) | hecho del llamador | la `catala-metadata` congelada no las recibe: llegan filtradas en la lista |
| «se prorrateará por partes iguales» (arts. 3.4 y 13.2) | `÷ max(N, 1)`, una sola conversión a `money` | ADR 003 §3.d.1 y ADR 003 §3.e.2 |
| suelo de la deducción y de cada sumando (ADR 003 §4.1) | la cuantía nunca es negativa | ADR 003 §4.1 |

Consecuencias que se usan en las cuentas:

1. **183 días exactos no dan derecho en el art. 3** («más de») y **sí en el art. 13** (condición
   nombrada). Los 184 días dan derecho en los dos.
2. **90 días exactos no dan derecho a los 250 euros** («superior a 90»); 91 sí. **183 días exactos**
   no entran en el tramo de 250 («inferior a 183»): entran en el de 500.
3. **26.000,00 y 37.000,00 exactos sí dan derecho** («no resulte superior a»); un céntimo más, no.
   Los umbrales son exclusivos por modo: 30.000,00 en individual no da derecho y en conjunta sí, y
   37.000,00 en individual no da derecho.
4. **La base imponible es la suma de la general y la del ahorro**: `savings_tax_base` es una entrada
   del scope sin otro uso posible, y el ADR 007 §7 fija para Asturias esa misma lectura de «base
   imponible» (suma de las casillas [0435] y [0460] de la declaración).
5. **Un solo redondeo por resultado**: la cadena se compone en `decimal` y se convierte a `money` una
   única vez, al final (ADR 003 §3.d.1). Redondear cada cuota antes de sumarlas es la alternativa
   prohibida, y los casos `Test_..._Single_Rounding_*` la discriminan (500,00 frente a 500,01 y
   250,00 frente a 249,99). La mitad de céntimo va al alza: 250,00 ÷ 16 = 15,625 → 15,63.
6. **Escala autonómica: no aplica.** Este ticket no modela ningún tipo de gravamen ni tramo de
   escala; la escala del art. 2 y la coherencia de su columna «Cuota íntegra» son el objeto de
   `W2-AS-01` (y el ADR 007 §5 fija que manda el cálculo por tramos, no la columna publicada). Aquí
   solo se usan bases imponibles como dato de entrada del límite del art. 3.3.
7. **Fechas: no hay ninguna.** El ticket no declara `date` en la `catala-metadata` ni la clase
   `boundary_dates` en su `edge_classes` (que son `negative_money`, `zero_divisor` y
   `empty_and_singleton_list`); los días de convivencia son enteros. Por eso no hay caso de fin de
   mes ni de 29 de febrero, y las fronteras de los umbrales en días se prueban en `u-1`, `u` y `u+1`.
8. **Cadena de excepciones: no hay `label` en esta spec.** Las dos exclusiones del art. 3.2 y la del
   acogimiento preadoptivo del art. 13.1 son hechos que el llamador acredita y que llegan filtrados
   en las listas, de modo que el modelo no puede (ni debe) reevaluarlos. El caso que recoge el
   efecto es el de la lista vacía: la lista trae exactamente las personas con derecho.

## 3. Cuentas a mano — art. 3 (acogimiento no remunerado de mayores de 65 años)

### Cuantías antes del prorrateo

| Personas con derecho `P` | Cadena en `decimal` | `money` |
| ---: | :--- | ---: |
| 0 | 0 | $0.00 |
| 1 | 500,00 | $500.00 |
| 2 | 1.000,00 | $1,000.00 |
| 3 | 1.500,00 | $1,500.00 |

### Prorrateo del art. 3.4

| Personas `P` | `N` | Cadena exacta | Un solo redondeo (correcto) | Redondeo por persona (prohibido) |
| ---: | ---: | :--- | ---: | ---: |
| 1 | 1 | 500,00 ÷ 1 = 500,00 | $500.00 | $500.00 |
| 1 | 2 | 500,00 ÷ 2 = 250,00 | $250.00 | $250.00 |
| 1 | 3 | 500,00 ÷ 3 = 166,666… | $166.67 | $166.67 |
| 2 | 3 | 1.000,00 ÷ 3 = 333,333… | $333.33 | $333.33 |
| 1 | 7 | 500,00 ÷ 7 = 71,42857… | $71.43 | $71.43 |
| 3 | 2 | 1.500,00 ÷ 2 = 750,00 | $750.00 | $750.00 |
| **3** | **3** | **1.500,00 ÷ 3 = 500,00** | **$500.00** | **$500.01** |

La última fila es la que discrimina el redondeo único: 500,00 ÷ 3 = 166,666… → 166,67 por persona,
166,67 × 3 = 500,01 frente a los 500,00 del cociente exacto. Se espera **$500.00** (ADR 003 §3.d.1).

### Límite de base imponible del art. 3.3

| Caso | Modo | General | Ahorro | Suma `B` | Límite `L` | ¿`B <= L`? | `P` | `N` | Esperado |
| :-- | :--- | ---: | ---: | ---: | ---: | :--- | ---: | ---: | ---: |
| `Ind_25999_99` | Individual | 20.000,00 | 5.999,99 | 25.999,99 | 26.000,00 | sí | 1 | 1 | $500.00 |
| `Ind_26000_00` | Individual | 20.000,00 | 6.000,00 | 26.000,00 | 26.000,00 | sí | 1 | 1 | $500.00 |
| `Ind_26000_01` | Individual | 20.000,00 | 6.000,01 | 26.000,01 | 26.000,00 | no | 1 | 1 | $0.00 |
| `Joint_36999_99` | Joint | 30.000,00 | 6.999,99 | 36.999,99 | 37.000,00 | sí | 1 | 1 | $500.00 |
| `Joint_37000_00` | Joint | 30.000,00 | 7.000,00 | 37.000,00 | 37.000,00 | sí | 1 | 1 | $500.00 |
| `Joint_37000_01` | Joint | 30.000,00 | 7.000,01 | 37.000,01 | 37.000,00 | no | 1 | 1 | $0.00 |
| `Ind_30000_00` | Individual | 30.000,00 | 0,00 | 30.000,00 | 26.000,00 | no | 1 | 1 | $0.00 |
| `Joint_30000_00` | Joint | 30.000,00 | 0,00 | 30.000,00 | 37.000,00 | sí | 1 | 1 | $500.00 |
| `Ind_Sum_26000_01_3P` | Individual | 20.000,00 | 6.000,01 | 26.000,01 | 26.000,00 | no | 3 | 1 | $0.00 |
| `Ind_Negative` | Individual | −1.000,00 | 0,00 | −1.000,00 | 26.000,00 | sí | 1 | 1 | $500.00 |
| `Ind_Both_Negative` | Individual | −1.000,00 | −1.000,00 | −2.000,00 | 26.000,00 | sí | 1 | 1 | $500.00 |
| `Ind_Savings_Negative` | Individual | 30.000,00 | −4.000,00 | 26.000,00 | 26.000,00 | sí | 1 | 1 | $500.00 |
| `Joint_3P_2N` | Joint | 30.000,00 | 7.000,00 | 37.000,00 | 37.000,00 | sí | 3 | 2 | $750.00 |

Una base imponible negativa no es superior al límite (0,00 tampoco lo es), así que el requisito del
art. 3.3 se cumple y la deducción no se anula: es la misma lectura que el ADR 003 §4.4 y la que el
Oracle de `W2-AR-09` fijó para los umbrales de «no superior a». El caso `Ind_Sum_26000_01_3P` prueba
que el límite manda sobre el número de personas: tres acogidos no rescatan la deducción si la base
supera el umbral.

## 4. Cuentas a mano — art. 13 (acogimiento familiar de menores)

| Días del menor | `m` exacto | Precepto |
| ---: | ---: | :--- |
| −5 | 0,00 | fuera de dominio, sin tramo |
| 0 | 0,00 | art. 13.1, ni 500 ni 250 |
| 89 | 0,00 | `u-1` de los 90 |
| 90 | 0,00 | `u` de los 90: el precepto exige «superior a 90» |
| 91 | 250,00 | `u+1` de los 90 |
| 182 | 250,00 | `u-1` de los 183 |
| 183 | 500,00 | `u` de los 183: condición nombrada, `>= 183` |
| 184 | 500,00 | `u+1` de los 183 |
| 365 | 500,00 | muy por encima |

Prorrateo del art. 13.2:

| Menores | Cadena en `decimal` | `N` | Cadena exacta | Un solo redondeo | Redondeo por menor (prohibido) |
| :--- | :--- | ---: | :--- | ---: | ---: |
| 1 × 250 | 250,00 | 2 | 125,00 | $125.00 | $125.00 |
| 1 × 250 | 250,00 | 3 | 83,333… | $83.33 | $83.33 |
| 1 × 250 | 250,00 | 4 | 62,50 | $62.50 | $62.50 |
| 1 × 250 | 250,00 | 16 | 15,625 | $15.63 | $15.63 |
| 1 × 500 y 1 × 250 | 750,00 | 2 | 375,00 | $375.00 | $375.00 |
| 2 × 500 | 1.000,00 | 7 | 142,857… | $142.86 | $142.86 |
| **3 × 500** | **1.500,00** | **3** | **500,00** | **$500.00** | **$500.01** |
| **3 × 250** | **750,00** | **3** | **250,00** | **$250.00** | **$249.99** |

Las dos últimas filas discriminan el redondeo único (ADR 003 §3.d.1): 166,67 × 3 = 500,01 y
83,33 × 3 = 249,99 frente a los cocientes exactos 500,00 y 250,00.

## 5. Art. 3 — casos del scope `AsturiasNonRemuneratedFosterCareDeduction`

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A01_Empty_List:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A01_Empty_List:
  # Clase `empty_and_singleton_list`, extremo vacío: la lista trae exactamente las personas
  # acogidas con derecho (art. 3.2 y 3.5 los acredita el llamador), así que una lista vacía
  # significa que no hay ninguna y la deducción es 0,00 aunque el límite del art. 3.3 se cumpla.
  definition result.fostered_elderly_cohabitation_days equals []
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A02_Singleton_184_Days:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A02_Singleton_184_Days:
  # Clase `empty_and_singleton_list`, extremo de un solo elemento, y `u+1` del umbral de 183
  # días del art. 3.1: 184 > 183, una persona con derecho, 500,00 × 1 ÷ 1 = 500,00.
  definition result.fostered_elderly_cohabitation_days equals [184]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A03_183_Days_Exact:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A03_183_Days_Exact:
  # `u` del umbral de 183 días del art. 3.1: el precepto exige «más de 183 días», así que los
  # 183 exactos no llegan al umbral (ADR 003 §1.1, fila «más de U») y no hay deducción.
  definition result.fostered_elderly_cohabitation_days equals [183]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A04_182_Days:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A04_182_Days:
  # `u-1` del umbral de 183 días del art. 3.1: por debajo del umbral tampoco hay deducción
  # (el art. 3 no tiene tramo intermedio, a diferencia del art. 13.1).
  definition result.fostered_elderly_cohabitation_days equals [182]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A05_Two_Persons:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A05_Two_Persons:
  # Art. 3.1: 500,00 × 2 = 1.000,00 con dos personas por encima del umbral de días
  # (184 y 365, el año completo).
  definition result.fostered_elderly_cohabitation_days equals [184; 365]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A06_183_Does_Not_Count:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A06_183_Does_Not_Count:
  # Art. 3.1 con tres personas, una de ellas con 183 días exactos: solo computan las dos que
  # superan el umbral, 500,00 × 2 = 1.000,00. El elemento de 183 no se suma ni resta.
  definition result.fostered_elderly_cohabitation_days equals [183; 184; 200]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A07_Zero_Days:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A07_Zero_Days:
  # Frontera inferior del umbral de días con un elemento presente: 0 días no supera 183.
  definition result.fostered_elderly_cohabitation_days equals [0]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A08_Negative_Days:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A08_Negative_Days:
  # Días negativos: dato fuera de dominio (ADR 003 §4.4). No superan 183 y no generan un
  # importe negativo, porque el suelo de $0,00 del ADR 003 §4.1 también alcanza a la cuantía.
  definition result.fostered_elderly_cohabitation_days equals [-100]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A09_Prorated_Two_Taxpayers:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A09_Prorated_Two_Taxpayers:
  # Art. 3.4: 500,00 ÷ 2 = 250,00 por contribuyente.
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.non_remunerated_foster_care_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A10_Prorated_Three_Taxpayers:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A10_Prorated_Three_Taxpayers:
  # Art. 3.4: 500,00 ÷ 3 = 166,666… → 166,67 con un solo redondeo (ADR 003 §3.d.1).
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.non_remunerated_foster_care_deduction = $166.67
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A11_Prorated_Two_Of_Three:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A11_Prorated_Two_Of_Three:
  # Art. 3.1 y 3.4 con dos personas entre tres contribuyentes: 1.000,00 ÷ 3 = 333,333… →
  # 333,33, un solo redondeo al final.
  definition result.fostered_elderly_cohabitation_days equals [184; 365]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.non_remunerated_foster_care_deduction = $333.33
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A12_Prorated_Seven_Taxpayers:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A12_Prorated_Seven_Taxpayers:
  # Art. 3.4: 500,00 ÷ 7 = 71,42857… → 71,43.
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.non_remunerated_foster_care_deduction = $71.43
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A13_Single_Rounding_Three_Of_Three:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A13_Single_Rounding_Three_Of_Three:
  # Discrimina el redondeo único de ADR 003 §3.d.1: tres personas entre tres contribuyentes.
  # La cadena es 1.500,00 ÷ 3 = 500,00 exactos → $500.00. Redondear cada cuota por separado
  # (500,00 ÷ 3 = 166,666… → 166,67) y sumarlas daría 500,01, que es lo prohibido.
  definition result.fostered_elderly_cohabitation_days equals [184; 184; 184]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A14_Zero_Divisor:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A14_Zero_Divisor:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction = 0` está fuera de contrato (el
  # art. 3.4 habla de «más de un contribuyente» y la precondición es un entero ≥ 1) y la
  # guarda `Integer.max of (…, 1)` lo lleva a 1: 500,00 ÷ 1 = 500,00, sin dividir por cero.
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A15_Negative_Divisor:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A15_Negative_Divisor:
  # Divisor negativo: la misma guarda `Integer.max of (…, 1)` lo lleva a 1 y el importe queda
  # entero en 500,00 en lugar de invertir el signo de la deducción (ADR 003 §4.1).
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals -3
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A16_Joint_37k_Three_Persons_Two_Taxpayers:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A16_Joint_37k_Three_Persons_Two_Taxpayers:
  # Art. 3.3 y 3.4 juntos: base imponible 30.000,00 + 7.000,00 = 37.000,00 en conjunta
  # (no superior al límite de 37.000), tres personas con derecho entre dos contribuyentes:
  # 1.500,00 ÷ 2 = 750,00. El art. 3.4 no limita el prorrateo a la tributación individual
  # —a diferencia del art. 13.2, que sí dice «y éstos realicen declaración individual»—, así
  # que el reparto por partes iguales se aplica con el número de contribuyentes que convivan
  # con el acogido, sea cual sea el modo de tributación de la declaración.
  definition result.fostered_elderly_cohabitation_days equals [184; 200; 365]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.non_remunerated_foster_care_deduction = $750.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A17_Individual_25999_99:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A17_Individual_25999_99:
  # `u - 0,01` del umbral individual del art. 3.3: 20.000,00 + 5.999,99 = 25.999,99 no es
  # superior a 26.000 → el requisito se cumple y la deducción es 500,00.
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,999.99
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A18_Individual_26000_00:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A18_Individual_26000_00:
  # `u` del umbral individual: «no resulte superior a 26.000 euros» es `<=` (ADR 003 §1.1,
  # fila «no superior a»), así que 26.000,00 exactos sí dan derecho.
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A19_Individual_26000_01:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A19_Individual_26000_01:
  # `u + 0,01` del umbral individual: 26.000,01 es superior a 26.000 → art. 3.3 incumplido
  # y la deducción es 0,00 aunque la persona acogida supere los 183 días.
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A20_Joint_36999_99:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A20_Joint_36999_99:
  # `u - 0,01` del umbral conjunto del art. 3.3: 30.000,00 + 6.999,99 = 36.999,99.
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,999.99
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A21_Joint_37000_00:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A21_Joint_37000_00:
  # `u` del umbral conjunto: 37.000,00 exactos no son superiores a 37.000 → sí dan derecho.
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A22_Joint_37000_01:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A22_Joint_37000_01:
  # `u + 0,01` del umbral conjunto: 37.000,01 supera el límite del art. 3.3 → 0,00.
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $7,000.01
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A23_Individual_30k_Exceeds:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A23_Individual_30k_Exceeds:
  # Los dos umbrales son exclusivos por modo: 30.000,00 en tributación individual supera los
  # 26.000 del art. 3.3 y la deducción es 0,00 (aunque no llegue a los 37.000 de la conjunta).
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A24_Joint_30k_Meets:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A24_Joint_30k_Meets:
  # El mismo 30.000,00 en tributación conjunta no supera los 37.000 del art. 3.3 y sí da
  # derecho a los 500,00: el par de casos A23/A24 prueba que el modo elige el umbral.
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A25_Sum_Of_Bases_Over_Limit:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A25_Sum_Of_Bases_Over_Limit:
  # El límite mide la base imponible, que es la suma de la general y la del ahorro: la
  # general sola (20.000,00) pasaría los 26.000, pero 20.000,00 + 6.000,01 = 26.000,01 no.
  # Tres personas acogidas no rescatan la deducción: el art. 3.3 es un requisito previo.
  definition result.fostered_elderly_cohabitation_days equals [184; 200; 365]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A26_Negative_General_Base:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A26_Negative_General_Base:
  # Clase `negative_money`, importe negativo literal: una base general de −1.000,00 no es
  # superior a 26.000, así que el requisito del art. 3.3 se cumple y la deducción es 500,00
  # (ADR 003 §4.4: dato fuera de dominio que no anula un derecho; la base se suma con su signo).
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A27_Both_Bases_Negative:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A27_Both_Bases_Negative:
  # Las dos bases negativas: −1.000,00 + −1.000,00 = −2.000,00, que no supera el límite.
  # El orden de la suma no altera nada y la deducción sigue siendo 500,00.
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals -$1,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A28_Savings_Negative_Offsets:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A28_Savings_Negative_Offsets:
  # Base del ahorro negativa que compensa la general: 30.000,00 − 4.000,00 = 26.000,00, justo
  # el umbral individual, de modo que el art. 3.3 se cumple. Prueba que el límite se mide
  # sobre la suma con signo y no sobre la base general aislada.
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals -$4,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A29_Individual_25999_99_General_Only:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A29_Individual_25999_99_General_Only:
  # `u - 0,01` del umbral individual con la base entera en la general y el ahorro a cero:
  # 25.999,99 no es superior a 26.000 → 500,00. Es el mismo punto que A17 sin componer la
  # suma, para que la frontera quede afirmada también con el importe literal.
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $25,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A30_Individual_26000_01_General_Only:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A30_Individual_26000_01_General_Only:
  # `u + 0,01` del umbral individual con la base entera en la general: 26.000,01 es superior
  # a 26.000 → 0,00, aunque la persona acogida supere los 183 días.
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $26,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A31_Joint_36999_99_General_Only:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A31_Joint_36999_99_General_Only:
  # `u - 0,01` del umbral de la conjunta con el ahorro a cero: 36.999,99 no es superior a
  # 37.000 → 500,00.
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $36,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A32_Joint_37000_01_General_Only:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A32_Joint_37000_01_General_Only:
  # `u + 0,01` del umbral de la conjunta con el ahorro a cero: 37.000,01 supera el límite
  # del art. 3.3 → 0,00.
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $37,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A33_Individual_26000_00_General_Only:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A33_Individual_26000_00_General_Only:
  # `u` del umbral individual con la base entera en la general y el ahorro a cero: 26.000,00
  # exactos no son superiores a 26.000 → 500,00 (ADR 003 §1.1, fila «no superior a»).
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $26,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_A34_Joint_37000_00_General_Only:
  output result scope Asturias_foster_care_deductions.AsturiasNonRemuneratedFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_A34_Joint_37000_00_General_Only:
  # `u` del umbral de la conjunta con el ahorro a cero: 37.000,00 exactos no son superiores
  # a 37.000 → 500,00.
  definition result.fostered_elderly_cohabitation_days equals [200]
  definition result.general_tax_base equals $37,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.non_remunerated_foster_care_deduction = $500.00
```

## 6. Art. 13 — casos del scope `AsturiasFamilyFosterCareDeduction`

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B01_Empty_List:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B01_Empty_List:
  # Clase `empty_and_singleton_list`, extremo vacío: sin menores en acogimiento familiar (los
  # de finalidad preadoptiva los excluye el llamador, art. 13.1) no hay cuantía que sumar.
  definition result.fostered_minors_cohabitation_days equals []
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B02_Singleton_184_Days:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B02_Singleton_184_Days:
  # Clase `empty_and_singleton_list`, extremo de un solo elemento, y `u+1` del umbral de 183
  # días: 184 días → 500,00; 500,00 ÷ 1 = 500,00.
  definition result.fostered_minors_cohabitation_days equals [184]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B03_183_Days_Exact:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B03_183_Days_Exact:
  # `u` del umbral de 183 días del art. 13.1: el precepto no dice «más de», nombra la
  # convivencia «183 días» como condición del derecho, así que los 183 exactos dan 500,00
  # (a diferencia del art. 3.1). Este caso fija la diferencia entre los dos artículos.
  definition result.fostered_minors_cohabitation_days equals [183]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B04_182_Days:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B04_182_Days:
  # `u-1` del umbral de 183 días y `u+1` del de 90: 182 días caen en «superior a 90 e
  # inferior a 183» y dan 250,00.
  definition result.fostered_minors_cohabitation_days equals [182]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B05_91_Days:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B05_91_Days:
  # `u+1` del umbral de 90 días: 91 es superior a 90 e inferior a 183 → 250,00.
  definition result.fostered_minors_cohabitation_days equals [91]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B06_90_Days_Exact:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B06_90_Days_Exact:
  # `u` del umbral de 90 días: el art. 13.1 exige «superior a 90», así que los 90 exactos no
  # dan los 250,00 ni, por supuesto, los 500,00 (ADR 003 §1.1, fila «superior a»).
  definition result.fostered_minors_cohabitation_days equals [90]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B07_89_Days:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B07_89_Days:
  # `u-1` del umbral de 90 días: por debajo no hay deducción.
  definition result.fostered_minors_cohabitation_days equals [89]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B08_365_Days:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B08_365_Days:
  # Convivencia de todo el período impositivo: 365 > 183 → 500,00.
  definition result.fostered_minors_cohabitation_days equals [365]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B09_Mixed_Tiers:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B09_Mixed_Tiers:
  # Tres menores en los tres tramos: 500,00 (184) + 250,00 (182) + 0,00 (90) = 750,00.
  definition result.fostered_minors_cohabitation_days equals [184; 182; 90]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $750.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B10_Two_Minors_Full_Tier:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B10_Two_Minors_Full_Tier:
  # Dos menores por encima del umbral (183 y 365): 500,00 × 2 = 1.000,00. El menor de 183
  # días exactos también computa, que es justo lo que lo separa del art. 3.1.
  definition result.fostered_minors_cohabitation_days equals [183; 365]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B11_Two_Minors_Reduced_Tier:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B11_Two_Minors_Reduced_Tier:
  # Dos menores en el tramo de 250 (91 y 182 días): 250,00 × 2 = 500,00.
  definition result.fostered_minors_cohabitation_days equals [91; 182]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B12_Negative_Days:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B12_Negative_Days:
  # Días negativos: dato fuera de dominio (ADR 003 §4.4); no caen en ningún tramo del
  # art. 13.1 y la cuantía no puede ser negativa (ADR 003 §4.1).
  definition result.fostered_minors_cohabitation_days equals [-5]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B13_Zero_Days:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B13_Zero_Days:
  # Frontera inferior con un elemento presente: 0 días no dan derecho a nada.
  definition result.fostered_minors_cohabitation_days equals [0]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B14_Prorated_Two_Taxpayers:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B14_Prorated_Two_Taxpayers:
  # Art. 13.2: un menor en el tramo de 250 entre dos contribuyentes: 250,00 ÷ 2 = 125,00.
  definition result.fostered_minors_cohabitation_days equals [182]
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.family_foster_care_deduction = $125.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B15_Prorated_Three_Taxpayers:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B15_Prorated_Three_Taxpayers:
  # Art. 13.2: 250,00 ÷ 3 = 83,333… → 83,33 con un solo redondeo.
  definition result.fostered_minors_cohabitation_days equals [182]
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.family_foster_care_deduction = $83.33
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B16_Single_Rounding_Three_Of_Three:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B16_Single_Rounding_Three_Of_Three:
  # Discrimina el redondeo único (ADR 003 §3.d.1): tres menores de 500,00 entre tres
  # contribuyentes. La cadena es 1.500,00 ÷ 3 = 500,00 exactos → $500.00; redondear cada
  # cuota por separado (166,666… → 166,67) y sumar daría 500,01, que es lo prohibido.
  definition result.fostered_minors_cohabitation_days equals [184; 184; 184]
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.family_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B17_Single_Rounding_Reduced_Tier:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B17_Single_Rounding_Reduced_Tier:
  # Segunda discriminación del redondeo único: tres menores de 250,00 entre tres
  # contribuyentes. 750,00 ÷ 3 = 250,00 exactos → $250.00; por menor, 83,33 × 3 = 249,99.
  definition result.fostered_minors_cohabitation_days equals [182; 182; 182]
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.family_foster_care_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B18_Prorated_Seven_Taxpayers:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B18_Prorated_Seven_Taxpayers:
  # Art. 13.2 con dos menores entre siete contribuyentes: 1.000,00 ÷ 7 = 142,857… → 142,86.
  definition result.fostered_minors_cohabitation_days equals [184; 200]
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.family_foster_care_deduction = $142.86
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B19_Half_Cent_Rounds_Up:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B19_Half_Cent_Rounds_Up:
  # Mitad de céntimo exacta: 250,00 ÷ 16 = 15,625. La conversión a `money` redondea al
  # céntimo y la mitad va al alza (ADR 003 §3.d), así que se espera $15.63 y no $15.62.
  definition result.fostered_minors_cohabitation_days equals [182]
  definition result.taxpayers_sharing_deduction equals 16
  assertion result.family_foster_care_deduction = $15.63
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B20_Prorated_Four_Taxpayers:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B20_Prorated_Four_Taxpayers:
  # Art. 13.2: 250,00 ÷ 4 = 62,50 exactos.
  definition result.fostered_minors_cohabitation_days equals [182]
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.family_foster_care_deduction = $62.50
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B21_Prorated_Two_Mixed_Tiers:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B21_Prorated_Two_Mixed_Tiers:
  # Art. 13.1 y 13.2 con los dos tramos y dos contribuyentes: (500,00 + 250,00) ÷ 2 =
  # 375,00.
  definition result.fostered_minors_cohabitation_days equals [184; 182]
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.family_foster_care_deduction = $375.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B22_Zero_Divisor:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B22_Zero_Divisor:
  # Clase `zero_divisor`: el art. 13.2 presupone «más de un contribuyente» y la precondición
  # es un entero ≥ 1; la guarda `Integer.max of (…, 1)` convierte el 0 en divisor 1:
  # 500,00 ÷ 1 = 500,00, sin dividir por cero.
  definition result.fostered_minors_cohabitation_days equals [184]
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.family_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B23_Negative_Divisor:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B23_Negative_Divisor:
  # Divisor negativo: la misma guarda lo lleva a 1, de modo que la deducción es 500,00 y no
  # −250,00 (ADR 003 §4.1 prohíbe que una deducción cambie de signo).
  definition result.fostered_minors_cohabitation_days equals [184]
  definition result.taxpayers_sharing_deduction equals -2
  assertion result.family_foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS05_B24_91_And_90:
  output result scope Asturias_foster_care_deductions.AsturiasFamilyFosterCareDeduction
scope Test_Oracle_Asturias_W2AS05_B24_91_And_90:
  # Los dos lados de la frontera de 90 días en la misma lista: 91 sí (250,00), 90 no (0,00),
  # total 250,00.
  definition result.fostered_minors_cohabitation_days equals [91; 90]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.family_foster_care_deduction = $250.00
```

## 7. Cobertura de los umbrales y de las clases de entrada

| Umbral del backlog | `u-1` / `u-0,01` | `u` | `u+1` / `u+0,01` |
| :--- | :--- | :--- | :--- |
| 183 días del art. 3.1 («más de») | A04 (182 → 0,00) | A03 (183 → 0,00) | A02 (184 → 500,00) |
| 183 días del art. 13.1 (condición) | B04 (182 → 250,00) | B03 (183 → 500,00) | B02 (184 → 500,00) |
| 90 días del art. 13.1 («superior a», «inferior a») | B07 (89 → 0,00) y B04 (182 → 250,00) | B06 (90 → 0,00) | B05 (91 → 250,00) |
| $26,000.00 del art. 3.3 (individual) | A17 (25.999,99 → 500,00) y A29 (25.999,99 literal) | A18 (26.000,00 → 500,00) | A19 (26.000,01 → 0,00) y A30 (26.000,01 literal) |
| $37,000.00 del art. 3.3 (conjunta) | A20 (36.999,99 → 500,00) y A31 (36.999,99 literal) | A21 (37.000,00 → 500,00) | A22 (37.000,01 → 0,00) y A32 (37.000,01 literal) |

| Clase de entrada | Casos |
| :--- | :--- |
| `negative_money` | A26 (−1.000,00), A27 (−1.000,00 y −1.000,00), A28 (−4.000,00 en la base del ahorro) |
| `zero_divisor` | A14 (0), A15 (−3), B22 (0), B23 (−2) |
| `empty_and_singleton_list` | A01 y B01 (vacías), A02 y B02 (un elemento), A05/A06/B09/B10/B11/B21 (varias) |

Los $500,00 y $250,00 del art. 13.1 y los $500,00 del art. 3.1 son cuantías fijas, no umbrales: se
prueban en el valor exacto (A02, B02, B04) y en cada tramo. No hay umbral de edad ni `date` en la
`catala-metadata`, por lo que el 65.º cumpleaños y las fechas de fin de mes quedan fuera de este
fichero: la lista de personas acogidas trae solo a las que cumplen el requisito de edad, y los días
de convivencia son enteros (ver §2, puntos 5 y 7).
