> Using Aragon_dependent_care_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-AR-04 Deducción por el cuidado de personas dependientes (art. 110-5)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que la implementación o la especificación congelada no reproducen el BOE, y se escala con el cierre
JSON del ticket, no se ajusta el caso.

Texto fijado: `sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (BOA-d-2005-90006, commit
`b1bac943f0e5c237717b8bf1bf0cedca6b958352`), art. 110-5 (líneas 238-257), art. 160-1 (líneas
1805-1832) y art. 160-2 (líneas 1833-1876). La interfaz que se prueba es la `catala-metadata`
congelada por el Planner en `docs/wave2_backlog/aragon.json`, con huella
`ef1753ea98d7cf6cb3eebf168d9c6f379e2c8e0eab7b6f12b7480c0b65c9cc57`.

## 0. Texto de los preceptos (cita literal)

**Art. 110-5.**

El cuidado de personas dependientes que convivan con el contribuyente, al menos durante la mitad del
periodo impositivo, otorgará el derecho a una deducción de 150 euros sobre la cuota íntegra
autonómica del impuesto, conforme al siguiente régimen:

a) A los efectos de esta deducción se considerará persona dependiente al ascendiente mayor de 75
años y al ascendiente o descendiente con un grado de discapacidad igual o superior al 65 por 100,
cualquiera que sea su edad.

b) No procederá la deducción si la persona dependiente tiene rentas anuales, excluidas las exentas,
superiores a 8.000 euros.

c) La cantidad resultante de la suma de la base imponible general y la base imponible del ahorro,
menos el mínimo del contribuyente y el mínimo por descendientes, no puede ser superior a 35.000
euros en declaración conjunta y 21.000 euros en declaración individual.

d) Cuando dos o más contribuyentes tengan derecho a la aplicación de esta deducción, su importe se
prorrateará por partes iguales. Cuando la deducción corresponda a contribuyentes con distinto grado
de parentesco, su aplicación corresponderá a los de grado más cercano, salvo que éstos no tengan
rentas anuales, excluidas las exentas, superiores a 8.000 euros, en cuyo caso corresponderá a los del
siguiente grado.

**Art. 160-2.4** (el importe con el régimen de fiscalidad diferenciada):

4\. Deducción de la cuota íntegra autonómica del impuesto por el cuidado de personas dependientes.

La deducción prevista en el artículo 110-5 de este texto refundido será de 300 euros cuando resulte
aplicable el régimen de fiscalidad diferenciada.

**Art. 160-1.2 y 3** (supuesto del régimen, que el llamador acredita con el booleano
`differentiated_taxation_regime`):

2\. Con carácter general, los beneficios del régimen especial de fiscalidad diferenciada establecidos
en los artículos siguientes se aplicarán a personas y bienes que residan o se hallen radicados en
alguna de las dos categorías siguientes y siempre que les corresponda un valor inferior a 100 en el
Índice Sintético de Desarrollo Territorial elaborado conforme a la Estrategia de Ordenación
Territorial de Aragón:

3\. Podrá acogerse a este régimen especial quien tenga su residencia habitual, durante el año natural
en que se devengue la correspondiente obligación tributaria y en los cuatro siguientes, en alguno de
los asentamientos rurales contemplados en el apartado 2 de este artículo. En el supuesto de un
matrimonio que opte por la tributación conjunta, este requisito se entenderá cumplido cuando esta
circunstancia concurra en cualquiera de los cónyuges.

## 1. Convenciones con las que se fijan los valores esperados

1. **El importe es por persona dependiente** (ADR 006 §1). El párrafo primero concede «una deducción
   de 150 euros» por el cuidado de «personas dependientes»; ADR 006 §1 resuelve la duda en favor de
   la lectura por persona: cada persona que cumpla la letra a), no supere el límite de rentas de la
   letra b) y cuyo cuidado corresponda a este contribuyente aporta su propio sumando, y el total es
   la suma de los sumandos. El caso de control obligatorio del ADR (dos personas, «total 300,00» y
   su variante de prorrateo «225,00») está en §3.
2. **Un solo redondeo por persona** (ADR 003 §3.c.2 y §3.d.1, y `rounding_notes` del ticket). El
   cociente del prorrateo se arrastra en `decimal` y se convierte a `money` una sola vez **por
   persona**: el importe de cada persona es él mismo un importe legal («su importe se prorrateará por
   partes iguales», letra d), y por eso el redondeo intermedio no es un artefacto. El total es la
   suma de los sumandos ya redondeados. §8.8 fija la diferencia con la lectura alternativa (una sola
   conversión sobre la suma), que daría un céntimo menos.
3. **«superiores a 8.000 euros» → `> $8,000.00`** (ADR 003 §1.1, fila «superior a»): 8.000,00 €
   **no** supera el umbral y la deducción procede; 8.000,01 € lo supera y no procede. El límite es
   **de la persona dependiente** («si la persona dependiente tiene rentas anuales…»), no del
   contribuyente: se aplica persona a persona (§4).
4. **«no puede ser superior a 35.000 euros en declaración conjunta y 21.000 en declaración
   individual» → `<= $21,000.00` (individual) y `<= $35,000.00` (conjunta)** (ADR 003 §1.1, fila «no
   supere / no exceda»). El límite de la letra c) es **global** —una sola comprobación por
   declaración, sobre la suma de bases menos los dos mínimos—, a diferencia del de la letra b), que
   es por persona. El modo de tributación decide cuál de los dos importes se aplica: 30.000,00 €
   caben en conjunta y no caben en individual (§6.4 y §6.5).
5. **La fórmula de la letra c) se calcula literalmente**: `base general + base del ahorro − mínimo
   del contribuyente − mínimo por descendientes`, y se compara con el límite. Los dos mínimos se
   restan de verdad (§6.3); no son un adorno del contrato.
6. **«al menos durante la mitad del periodo impositivo» → `2 × meses >= 12`** (ADR 003 §2.3, la
   regla ya fijada para el art. 61.5.ª LIRPF), con los meses ya contados por el llamador. La frontera
   está en **6 meses** de convivencia: 5 no llegan, 6 sí (§7).
7. **El importe es 150,00 € y 300,00 € con el régimen de fiscalidad diferenciada** (art. 110-5,
   párrafo primero, y art. 160-2.4: «será de 300 euros»). El régimen es un hecho acreditado del
   llamador (arts. 160-1.2 y 160-1.3) y no levanta ninguna de las dos condiciones de la deducción: con
   el régimen aplicable, un límite incumplido sigue dando `$0.00` (§6.6).
8. **Suelo en `$0.00`** (ADR 003 §4.1): la deducción es una minoración de la cuota íntegra
   autonómica y su importe nunca es negativo. Aquí la única vía a un importe negativo sería un
   divisor fuera de dominio, que la convención de la flota blinda con `Integer.max of n, 1` (§9).
9. **Cadena de excepciones: no hay ninguna.** La `catala-metadata` congelada no publica ningún
   `label` ni ninguna `exception`, y el texto tampoco crea prelación entre las letras b) y c): las
   dos tienen la misma consecuencia —no procede la deducción— y la letra d) no enfrenta un supuesto a
   otro, sino que reparte y ordena la titularidad, trabajo que hace el llamador antes de la lista
   (`AGENTS.md` §1.2 y ADR 003 §4.3). La prueba de que el modelo no se inventa una prelación es el
   conjunto de §4, §6 y §7: cada requisito falla en solitario, con los demás cumplidos, y el
   resultado baja a `$0.00`.
10. **Ni escala autonómica ni columna «cuota íntegra» en este ticket.** El art. 110-5 es una cuantía
    fija prorrateada, no una escala: la escala de Aragón es el art. 110-1 y su ticket es `W2-AR-01`
    (`test_aragon_scale_oracle.catala_en.md`), donde se contrasta límite a límite la columna «Cuota
    íntegra» del cuadro del BOE. Aquí no hay tramos que probar (§11).
11. **El umbral de 75 años no es alcanzable desde este contrato.** El `boundary_thresholds` del
    ticket lo cita (art. 110-5.a), pero la `catala-metadata` congelada no tiene campo de edad ni de
    grado de discapacidad: la calificación de la persona dependiente llega hecha en la lista
    `dependents` («solo llegan las personas dependientes del apartado a)»). Se documenta como duda en
    el cierre (§12), no se inventa un campo.

## 2. Aritmética a mano

### 2.1 La base de todos los casos

Salvo que el caso diga otra cosa, las entradas comunes son:

| Entrada | Valor | Por qué |
| :--- | ---: | :--- |
| `general_tax_base` | `$18,000.00` | art. 110-5.c) |
| `savings_tax_base` | `$6,000.00` | art. 110-5.c) |
| `taxpayer_personal_allowance` | `$5,550.00` | art. 57 LIRPF, casilla [0511] |
| `descendants_allowance` | `$0.00` | art. 58 LIRPF, casilla [0513] |
| `filing_mode` | `Individual` | art. 110-5.c) |
| `differentiated_taxation_regime` | `false` | art. 160-2.4 |

La cantidad de la letra c) es `18.000,00 + 6.000,00 − 5.550,00 − 0,00 = 18.450,00`, que no supera
21.000,00 (individual) ni 35.000,00 (conjunta): el límite se cumple en los dos modos.

### 2.2 Los dos sumandos del importe

| Magnitud | Fórmula | Valor |
| :--- | :--- | ---: |
| Importe por persona sin régimen diferenciado | `150,00 ÷ taxpayers_sharing_deduction` | §8 |
| Importe por persona con régimen diferenciado | `300,00 ÷ taxpayers_sharing_deduction` | §8.6 y §8.7 |
| Total | suma de los sumandos de las personas que cumplen | §3 a §10 |

### 2.3 Cocientes del prorrateo (redondeo al céntimo, mitad al alza)

| `k` | Cociente exacto | Redondeo a `money` |
| ---: | :--- | ---: |
| 1 | `150` | `150.00` |
| 2 | `75` | `75.00` |
| 3 | `50` | `50.00` |
| 4 | `37,5` | `37.50` |
| 7 | `21,428571428…` | `21.43` |
| 9 | `16,666666666…` | `16.67` |
| 16 | `9,375` | `9.38` (**no** `9.37`: la mitad se va al alza) |

Con el régimen diferenciado: `300 ÷ 4 = 75,00`; `300 ÷ 7 = 42,857142857…` → `42.86`.

### 2.4 Las dos fronteras de la letra c)

| Caso | Cálculo | Límite | ¿Procede? |
| :--- | :--- | ---: | :---: |
| comodín | `18.000 + 6.000 − 5.550 = 18.450,00` | 21.000,00 | sí |
| `u − 0,01` | `20.000 + 6.549,99 − 5.550 = 20.999,99` | 21.000,00 | sí |
| `u` | `20.000 + 6.550,00 − 5.550 = 21.000,00` | 21.000,00 | sí |
| `u + 0,01` | `20.000 + 6.550,01 − 5.550 = 21.000,01` | 21.000,00 | **no** |
| conjunta `u − 0,01` | `20.000 + 20.549,99 − 5.550 = 34.999,99` | 35.000,00 | sí |
| conjunta `u` | `20.000 + 20.550,00 − 5.550 = 35.000,00` | 35.000,00 | sí |
| conjunta `u + 0,01` | `20.000 + 20.550,01 − 5.550 = 35.000,01` | 35.000,00 | **no** |

## 3. Regla general y caso de control del ADR 006 §1

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_One_Dependent_150_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_One_Dependent_150_00:
  # Caso base. Art. 110-5, párrafo primero: «una deducción de 150 euros» por el cuidado de una
  # persona dependiente; 150,00 ÷ 1 cotitular = 150,00.
  # Letra b): 3.000,00 no es «superior a 8.000» → procede.
  # Letra c): 18.000,00 + 6.000,00 − 5.550,00 = 18.450,00 ≤ 21.000,00 (individual) → procede.
  # Convivencia: 12 meses → 2 × 12 = 24 ≥ 12 → cumple la mitad del período.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Adr006_Control_300_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Adr006_Control_300_00:
  # Caso de control obligatorio del ADR 006 §1. Dos personas dependientes, ninguna compartida.
  # Entradas del ADR: base general 18.000,00, base del ahorro 6.000,00, mínimo del contribuyente
  # 5.550,00, mínimo por descendientes 0,00, individual, sin régimen diferenciado.
  # Letra b): A con 8.000,00 («no superiores a 8.000»: admite la letra b)) y B con 3.000,00 → las
  # dos proceden, se aplica persona a persona.
  # Letra c) global: 18.000,00 + 6.000,00 − 5.550,00 = 18.450,00 ≤ 21.000,00 → procede.
  # Convivencia: 7 meses cada una → 2 × 7 = 14 ≥ 12 → cumple.
  # Aritmética: A = 150,00 ÷ 1 = 150,00; B = 150,00 ÷ 1 = 150,00; total 300,00.
  # La lectura agregada («150 euros por declaración») daría 150,00: este caso la descarta.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $8,000.00 -- cohabitation_months: 7 -- taxpayers_sharing_deduction: 1 };
       Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 7 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Adr006_Control_Prorated_225_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Adr006_Control_Prorated_225_00:
  # Variante de prorrateo del caso de control del ADR 006 §1: la persona B es compartida con otro
  # contribuyente y el régimen de fiscalidad diferenciada no aplica.
  # Letra d): «su importe se prorrateará por partes iguales» por esa persona.
  # Aritmética: A = 150,00 ÷ 1 = 150,00; B = 150,00 ÷ 2 = 75,00; total 225,00.
  # (El prorrateo se reparte por persona, no sobre el total: 300,00 ÷ 2 = 150,00 sería otra cosa y
  # el ADR publica 225,00.)
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $8,000.00 -- cohabitation_months: 7 -- taxpayers_sharing_deduction: 1 };
       Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 7 -- taxpayers_sharing_deduction: 2 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $225.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Differentiated_One_Dependent_300_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Differentiated_One_Dependent_300_00:
  # Art. 160-2.4: «La deducción prevista en el artículo 110-5 […] será de 300 euros cuando resulte
  # aplicable el régimen de fiscalidad diferenciada».
  # Aritmética: 300,00 ÷ 1 = 300,00. El régimen no altera las letras b) ni c), que siguen cumplidas
  # (rentas 3.000,00; 18.450,00 ≤ 21.000,00).
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.dependent_care_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Differentiated_Two_Prorated_450_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Differentiated_Two_Prorated_450_00:
  # Art. 160-2.4 con la letra d): el importe de 300 euros es el de cada persona dependiente y se
  # prorratea por persona.
  # Aritmética: A = 300,00 ÷ 1 = 300,00; B = 300,00 ÷ 2 = 150,00; total 450,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 };
       Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $4,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 2 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.dependent_care_deduction = $450.00
```

## 4. Frontera de la letra b): «superiores a 8.000 euros», persona a persona

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Income_7999_99_150_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Income_7999_99_150_00:
  # Letra b) en `u − 0,01`: 7.999,99 no es «superior a 8.000» → procede. 150,00 ÷ 1 = 150,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $7,999.99 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Income_8000_00_150_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Income_8000_00_150_00:
  # Letra b) en `u`: «superiores a 8.000 euros» es estricto, así que 8.000,00 **no** supera el
  # umbral y la deducción procede (ADR 003 §1.1). 150,00 ÷ 1 = 150,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $8,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Income_8000_01_0_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Income_8000_01_0_00:
  # Letra b) en `u + 0,01`: 8.000,01 sí es «superior a 8.000 euros» → «No procederá la deducción».
  # Con la única persona dependiente fuera, el total es 0,00 aunque la letra c) se cumpla.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $8,000.01 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Income_Per_Person_150_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Income_Per_Person_150_00:
  # El límite de rentas de la letra b) es de la persona dependiente, no del contribuyente: la
  # persona A (3.000,00) cuenta y la B (8.000,01) queda fuera.
  # Aritmética: 150,00 (A) + 0,00 (B) = 150,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 };
       Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $8,000.01 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Income_Per_Person_Differentiated_300_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Income_Per_Person_Differentiated_300_00:
  # Art. 160-2.4 tampoco levanta la letra b): la persona B (8.000,01) sigue fuera y la A cuenta con
  # el importe del régimen diferenciado. Aritmética: 300,00 + 0,00 = 300,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 };
       Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $8,000.01 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.dependent_care_deduction = $300.00
```

## 5. Letra c) en declaración individual: frontera de 21.000,00 y el juego de los mínimos

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Individual_20999_99_150_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Individual_20999_99_150_00:
  # Letra c) individual en `u − 0,01`: 20.000,00 + 6.549,99 − 5.550,00 = 20.999,99 ≤ 21.000,00.
  # Aritmética: 150,00 ÷ 1 = 150,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,549.99
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Individual_21000_00_150_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Individual_21000_00_150_00:
  # Letra c) individual en `u`: «no puede ser superior a […] 21.000 euros» admite el valor exacto
  # (ADR 003 §1.1). 20.000,00 + 6.550,00 − 5.550,00 = 21.000,00 → procede. 150,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,550.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Individual_21000_01_0_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Individual_21000_01_0_00:
  # Letra c) individual en `u + 0,01`: 20.000,00 + 6.550,01 − 5.550,00 = 21.000,01 > 21.000,00 →
  # la deducción no procede. La letra c) es global: cierra las dos personas dependientes a la vez.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 };
       Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,550.01
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Both_Allowances_21000_00_150_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Both_Allowances_21000_00_150_00:
  # La letra c) resta **los dos** mínimos: «menos el mínimo del contribuyente y el mínimo por
  # descendientes». 22.000,00 + 5.000,00 − 4.000,00 − 2.000,00 = 21.000,00 ≤ 21.000,00 → procede.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $22,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $4,000.00
  definition result.descendants_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Both_Allowances_21000_01_0_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Both_Allowances_21000_01_0_00:
  # Mismo caso con el mínimo por descendientes un céntimo por debajo:
  # 22.000,00 + 5.000,00 − 4.000,00 − 1.999,99 = 21.000,01 > 21.000,00 → 0,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $22,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.taxpayer_personal_allowance equals $4,000.00
  definition result.descendants_allowance equals $1,999.99
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Two_Dependents_At_Limit_300_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Two_Dependents_At_Limit_300_00:
  # Justo en el límite de la letra c) (21.000,00) las dos personas dependientes proceden:
  # 150,00 + 150,00 = 300,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 };
       Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,550.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Differentiated_Over_Limit_0_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Differentiated_Over_Limit_0_00:
  # Art. 160-2.4 no es una excepción a la letra c): con 21.000,01 la deducción no procede ni
  # siquiera con el régimen de fiscalidad diferenciada → 0,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,550.01
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.dependent_care_deduction = $0.00
```

## 6. Letra c) en declaración conjunta: frontera de 35.000,00

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Joint_34999_99_150_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Joint_34999_99_150_00:
  # Letra c) conjunta en `u − 0,01`: 20.000,00 + 20.549,99 − 5.550,00 = 34.999,99 ≤ 35.000,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $20,549.99
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Joint_35000_00_150_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Joint_35000_00_150_00:
  # Letra c) conjunta en `u`: «no puede ser superior a 35.000 euros en declaración conjunta»
  # admite el valor exacto. 20.000,00 + 20.550,00 − 5.550,00 = 35.000,00 → 150,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $20,550.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Joint_35000_01_0_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Joint_35000_01_0_00:
  # Letra c) conjunta en `u + 0,01`: 20.000,00 + 20.550,01 − 5.550,00 = 35.000,01 > 35.000,00 →
  # 0,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $20,550.01
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Joint_30000_00_150_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Joint_30000_00_150_00:
  # El modo de tributación decide qué límite se aplica: 30.000,00 caben en la conjunta
  # (≤ 35.000,00) aunque no cabrían en la individual (≤ 21.000,00).
  # 25.000,00 + 10.550,00 − 5.550,00 = 30.000,00 → 150,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $10,550.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Individual_30000_00_0_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Individual_30000_00_0_00:
  # El mismo 30.000,00 en declaración individual supera 21.000,00 → 0,00. La pareja de casos con
  # §6.4 prueba que el límite sigue a `filing_mode` y no se toma siempre el más alto.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $10,550.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $0.00
```

## 7. «Al menos durante la mitad del periodo impositivo»: frontera de 6 meses

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Cohabitation_5_Months_0_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Cohabitation_5_Months_0_00:
  # Párrafo primero: «que convivan con el contribuyente, al menos durante la mitad del periodo
  # impositivo». Con 5 meses, 2 × 5 = 10 < 12 → no se alcanza la mitad → 0,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 5 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Cohabitation_6_Months_150_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Cohabitation_6_Months_150_00:
  # Frontera exacta de la mitad del período: 6 meses → 2 × 6 = 12 = 12 → «al menos la mitad»
  # (ADR 003 §2.3) → procede. 150,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 6 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Cohabitation_7_Months_150_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Cohabitation_7_Months_150_00:
  # 7 meses → 2 × 7 = 14 ≥ 12 → procede. 150,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 7 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Cohabitation_0_Months_0_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Cohabitation_0_Months_0_00:
  # Cero meses de convivencia: 2 × 0 = 0 < 12 → la persona no es dependiente a efectos del
  # párrafo primero → 0,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 0 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Cohabitation_12_Months_150_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Cohabitation_12_Months_150_00:
  # El período impositivo completo: 12 meses → 2 × 12 = 24 ≥ 12 → procede. 150,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Cohabitation_Mixed_150_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Cohabitation_Mixed_150_00:
  # La convivencia se comprueba persona a persona: A con 12 meses cuenta y B con 5 no.
  # Aritmética: 150,00 (A) + 0,00 (B) = 150,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 };
       Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 5 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Cohabitation_Both_Six_300_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Cohabitation_Both_Six_300_00:
  # Las dos personas en la frontera de los 6 meses: 2 × 6 = 12 = 12 cada una → 150,00 + 150,00 =
  # 300,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 6 -- taxpayers_sharing_deduction: 1 };
       Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 6 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $300.00
```

## 8. Prorrateo de la letra d): «por partes iguales»

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Prorated_Two_75_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Prorated_Two_75_00:
  # Letra d): «su importe se prorrateará por partes iguales». 150,00 ÷ 2 = 75,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 2 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Prorated_Three_50_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Prorated_Three_50_00:
  # 150,00 ÷ 3 = 50,00 exacto.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 3 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $50.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Prorated_Four_37_50:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Prorated_Four_37_50:
  # 150,00 ÷ 4 = 37,50 exacto.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 4 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $37.50
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Prorated_Seven_21_43:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Prorated_Seven_21_43:
  # 150,00 ÷ 7 = 21,428571428… → el céntimo más próximo es 21,43 (ADR 003 §3.d.1).
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 7 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $21.43
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Prorated_Nine_16_67:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Prorated_Nine_16_67:
  # 150,00 ÷ 9 = 16,666666666… → 16,67 (no truncamiento a 16,66: ADR 003 §3.d.3).
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 9 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $16.67
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Prorated_Sixteen_9_38:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Prorated_Sixteen_9_38:
  # Empate exacto al medio céntimo: 150,00 ÷ 16 = 9,375 → 9,38 (la mitad se aleja de cero,
  # `src/core/fiscal_types.catala_en.md` §4). Truncar daría 9,37.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 16 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $9.38
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Prorated_Differentiated_Four_75_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Prorated_Differentiated_Four_75_00:
  # Art. 160-2.4 con la letra d): 300,00 ÷ 4 = 75,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 4 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.dependent_care_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Prorated_Differentiated_Seven_42_86:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Prorated_Differentiated_Seven_42_86:
  # 300,00 ÷ 7 = 42,857142857… → 42,86.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 7 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.dependent_care_deduction = $42.86
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Prorated_Two_Of_Nine_33_34:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Prorated_Two_Of_Nine_33_34:
  # Redondeo único **por persona** (ADR 003 §3.c.2 y `rounding_notes` del ticket): cada persona es
  # un importe legal propio y se convierte a `money` una sola vez.
  # Aritmética: 150,00 ÷ 9 = 16,666666666… → 16,67 cada una; total 16,67 + 16,67 = 33,34.
  # La conversión única sobre la suma daría 33,333333… → 33,33: este caso separa las dos lecturas
  # y fija 33,34.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 9 };
       Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 9 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $33.34
```

## 9. Lista vacía, lista unitaria y divisor cero

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Empty_List_0_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Empty_List_0_00:
  # Evidencia `empty_and_singleton_list`, lado vacío: sin personas dependientes no hay sumandos,
  # aunque la letra c) se cumpla holgadamente (18.450,00 ≤ 21.000,00). Total 0,00.
  definition result.dependents equals
      []
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Empty_List_Differentiated_0_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Empty_List_Differentiated_0_00:
  # Lista vacía con el régimen de fiscalidad diferenciada: el importe de 300 euros del art. 160-2.4
  # es por persona dependiente, así que sin personas tampoco hay 300,00. Total 0,00.
  definition result.dependents equals
      []
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.dependent_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Singleton_List_37_50:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Singleton_List_37_50:
  # Evidencia `empty_and_singleton_list`, lado unitario: una lista de un solo elemento, en la
  # frontera de la convivencia (6 meses) y con 4 cotitulares. 150,00 ÷ 4 = 37,50.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $8,000.00 -- cohabitation_months: 6 -- taxpayers_sharing_deduction: 4 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $37.50
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Zero_Taxpayers_150_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Zero_Taxpayers_150_00:
  # Evidencia `zero_divisor`: `taxpayers_sharing_deduction = 0` con la precondición «entero >= 1»
  # incumplida. La convención de la flota blinda el divisor con `Integer.max of n, 1`
  # (`rounding_notes` del ticket y `test_galicia_birth_deduction_oracle.catala_en.md` §9): con cero
  # cotitulares no hay reparto y el importe legal no se reduce → 150,00 ÷ 1 = 150,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 0 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Zero_Taxpayers_Differentiated_300_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Zero_Taxpayers_Differentiated_300_00:
  # El mismo divisor cero con el importe del régimen diferenciado: 300,00 ÷ 1 = 300,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 0 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.dependent_care_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Negative_Taxpayers_150_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Negative_Taxpayers_150_00:
  # Recuento negativo (`-2`), dato fuera de dominio del llamador (ADR 003 §4.4). El blindaje con
  # `Integer.max of n, 1` lo lleva a 1 y la deducción nunca es negativa ni crece por el divisor
  # (ADR 003 §4.1): 150,00 ÷ 1 = 150,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: -2 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```

## 10. Importes negativos (`negative_money`)

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Negative_Income_150_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Negative_Income_150_00:
  # Evidencia `negative_money` sobre la letra b): rentas de la persona dependiente `-1.000,00`. El
  # texto solo cierra el supuesto por arriba («superiores a 8.000 euros»), así que un importe
  # negativo no supera el umbral y la deducción procede: 150,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $0.00 - $1,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Negative_General_Base_150_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Negative_General_Base_150_00:
  # Base imponible general negativa en el sentido conservado del ADR 003 §4.1 (`-5.000,00`), base
  # del ahorro 0,00 y mínimo del contribuyente 5.550,00: la cantidad de la letra c) es
  # -5.000,00 + 0,00 − 5.550,00 = -10.550,00, que no es «superior» a 21.000,00 → procede. 150,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00 - $5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Negative_Savings_Base_150_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Negative_Savings_Base_150_00:
  # Base del ahorro negativa (`-2.000,00`) con base general 10.000,00 y mínimo del contribuyente
  # 5.550,00: 10.000,00 − 2.000,00 − 5.550,00 = 2.450,00 ≤ 21.000,00 → procede. 150,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00 - $2,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR04_Negative_Allowance_150_00:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction
scope Test_Oracle_Aragon_W2AR04_Negative_Allowance_150_00:
  # Evidencia `negative_money` sobre el mínimo del contribuyente, que es el término que la letra c)
  # resta: con `-5.550,00` la fórmula literal da 12.000,00 + 3.000,00 − (−5.550,00) = 20.550,00 ≤
  # 21.000,00 y, leída la entrada como un cero (importe sin efecto), da 15.000,00 ≤ 21.000,00. Las
  # dos lecturas coinciden en que el límite se cumple, y el caso fija ese valor: 150,00.
  definition result.dependents equals
      [Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $3,000.00
  definition result.taxpayer_personal_allowance equals $0.00 - $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```

## 11. Lo que este ticket no puede probar desde su contrato

| Frontera o regla | Dónde está en el BOE | Por qué no se prueba aquí |
| :--- | :--- | :--- |
| **75 años** (edad del ascendiente) | art. 110-5.a) | La `catala-metadata` congelada no tiene campo de edad: la calificación del apartado a) llega hecha en `dependents`. Su frontera (`completed_age >= 75`, ADR 003 §1.3) es del llamador y del módulo de mínimos, no de este *scope*. |
| **65 por 100** de discapacidad | art. 110-5.a) | Igual que la anterior: no hay campo de grado de discapacidad en la lista de personas dependientes. |
| **Prelación por grado de parentesco** | art. 110-5.d), párrafo segundo | Exige un modelo de parentescos que no está en `sources/`; el comentario congelado dice que solo llegan las personas cuya deducción corresponde a este contribuyente (ADR 003 §4.2). |
| **Escala autonómica y columna «cuota íntegra»** | art. 110-1 | Este artículo es una cuantía fija prorrateada, no una escala: los tramos y su límite pertenecen a `W2-AR-01` (`test_aragon_scale_oracle.catala_en.md`). |
| **`label` / `exception`** | — | El contrato congelado no publica ninguno y el texto no crea prelación entre las letras b) y c): la consecuencia de ambas es la misma (§1.9). |
| **Régimen de fiscalidad diferenciada (hecho)** | arts. 160-1.2 y 160-1.3 | Llega como booleano acreditado por el llamador: el índice sintético de desarrollo territorial inferior a 100, el rango del asentamiento y la residencia del año y los cuatro siguientes no están en `sources/` como datos del contribuyente. |

## 12. Divergencias abiertas y dudas que se escalan

Los cuarenta y ocho casos se han recalculado a mano desde el texto fijado en la ronda de verificación
ciega del ticket y **no se ha cambiado ninguno**: sus cifras siguen saliendo del BOE y de la
`catala-metadata` congelada. Las dos dudas que quedan abiertas se escalan en
`docs/ticket_reports/W2-AR-04__oracle.json`, no se resuelven tocando los casos (`AGENTS.md` §5.2).

### 12.1 Prorrateo: una conversión por persona frente a una sobre el total

`Test_Oracle_Aragon_W2AR04_Prorated_Two_Of_Nine_33_34` es el único caso que diverge de la
implementación: espera `$33.34` y el módulo da `$33.33` (`clerk test --backend interpret`: 47 pasados
y 1 fallido de 48). El cálculo a mano no cambia: dos personas dependientes, cada una compartida por
nueve contribuyentes, y el importe de cada persona es `150,00 ÷ 9 = 16,666…`, que redondeado al
céntimo es `16,67`; el contribuyente suma sus dos sumandos, `16,67 + 16,67 = 33,34`. La letra d) del
art. 110-5 dice «se prorrateará por partes iguales» y **no dice cómo se redondea el cociente**: el
criterio lo fija la spec congelada —ADR 006 §1 y `rounding_notes` del ticket, «la conversión a
`money` es única por persona dependiente; los sumandos se acotan en `$0` antes de sumar»—, que es
justo lo que el caso fija. La lectura que da `$33.33` (sumar los dos cocientes exactos y convertir una
sola vez sobre el total) es la que el caso descarta, y ni se adopta ni se descarta aquí: la arbitra el
ADR que pide el cierre JSON, o el contraste con Renta WEB del primer caso real con dos personas
dependientes y tres o más cotitulares.

### 12.2 Recuento de la verificación ciega

La verificación de la ronda reportó «0 fallidos de 0 (—)» en los tres backends, y esa cifra no
procede de este fichero: es el valor por defecto del cruce cuando `clerk test` no llega a imprimir su
cuadro de resumen. El fichero declara 48 `#[test]` y, en el cruce ciego repetido con las dos ramas,
corre los 48 en los tres backends. La diferencia de cifras es de los backends compilados: abortan el
programa de test en la primera aserción fallida y `clerk` cuenta como fallidos los casos que no llegó
a ejecutar (37 pasados y 11 fallidos con `ocaml`, `python` y `c`), mientras que `--backend interpret`
ejecuta los cuarenta y ocho y da 47 pasados. Para leer el estado de este fichero, la cifra que vale
es la de `interpret`; para el cruce, un 0 de 0 significa «no ejecutó», no «no falla».
