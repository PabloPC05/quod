> Using BalearicIslands_disability_and_ela_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-IB-10 Deducción por discapacidad del contribuyente y de los miembros de la unidad familiar y por gastos derivados de la ELA

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Norma fijada: `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (BOE-A-2014-6925, commit
`7662a9e5c3e3b2220359bd58185c68a1ce678915`), **artículo 6** (líneas 600-621) y **artículo 6 sexties**
(líneas 792-807). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/illes_balears.json`, con huella
`02e20c1d3a06ba3e18703a539b8e0471d3ed389ed5b076e98cf73f6934397aa4`. Los dos scopes del módulo son
`BalearicIslandsDisabilityDeduction` (art. 6) y `BalearicIslandsElaExpensesDeduction` (art. 6 sexties).

## 0. Texto de los artículos (cita literal)

### Artículo 6 (líneas 600-621)

```text
###### Artículo 6. Deducción autonómica para los declarantes con discapacidad física, psíquica o sensorial o con descendientes con esta condición.

1\. Por cada contribuyente y, en su caso, por cada miembro de la unidad familiar residente en las Illes Balears que tenga la consideración legal de persona con discapacidad física, psíquica o sensorial, se establecen las siguientes deducciones según la naturaleza y el grado de la minusvalía:

a) Minusvalía física o sensorial de grado igual o superior al 33 % e inferior al 65 %: 88 euros.

b) Minusvalía física o sensorial de grado igual o superior al 65 %: 165 euros.

c) Minusvalía psíquica de grado igual o superior al 33 %: 165 euros.

2\. En caso de que los cónyuges hayan optado por la tributación individual y tengan derecho al mínimo por descendientes que regula el artículo 58 de la Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas y de modificación parcial de las leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio, cada uno tiene derecho a aplicarse íntegramente la deducción.

3\. Tienen derecho a esta deducción los contribuyentes para quienes la cuantía resultante de la suma de su base imponible total no supere el importe de 33.000 euros en caso de tributación individual y de 52.800 euros en caso de tributación conjunta.
```

### Artículo 6 sexties (líneas 792-807)

```text
###### Artículo 6 sexties. Deducción por gastos derivados de la esclerosis lateral amiotrófica (ELA).

1\. Se establece una deducción en la cuota íntegra autonómica por la cuantía correspondiente al cien por cien de los gastos satisfechos durante el ejercicio derivados de la esclerosis lateral amiotrófica del contribuyente, o de los descendientes o de los ascendientes del contribuyente a cargo de este, con un límite máximo de 3.500 euros.

A estos efectos, solo se pueden tener en cuenta los descendientes y los ascendientes del contribuyente que den derecho a aplicar el mínimo por descendientes o por ascendientes que regulan los artículos 58 y 59 de la Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas y modificación parcial de las leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio.

2\. En todo caso, la aplicación de esta deducción exige que la base imponible total no supere el importe de 84.480 euros en el caso de tributación conjunta y de 52.800 euros en el caso de tributación individual.

3\. Los gastos que dan derecho a la deducción se justificarán mediante las facturas o los documentos equivalentes correspondientes, que se mantendrán a disposición de la administración tributaria.

4\. No se integran en la base de esta deducción las primas de seguros de salud ni el resto de gastos que no lleven causa de la esclerosis lateral amiotrófica.

Sin perjuicio de lo anterior, esta deducción es compatible con la deducción regulada en el artículo 6 quinquies de este texto refundido respecto de determinados gastos relativos a personas mayores de 65 años o a personas con discapacidad.
```

## 1. Convenciones con las que se fijan los valores esperados

1. **«no supere el importe de U»** (art. 6.3 y art. 6 sexties.2) → `<= U` (ADR 003 §1.1, fila «no
   supere / no exceda»): el valor exacto del umbral **cumple** y `u + 0,01` **no cumple**.
2. **La magnitud limitada es la suma, no cada base.** El art. 6.3 dice «la cuantía resultante de la
   suma de su base imponible total» y el art. 6 sexties.2 «la base imponible total»: `s = general_tax_base
   + savings_tax_base`, comparada con el umbral. 20.000,00 + 13.000,00 = 33.000,00 cumple el umbral
   individual de 33.000,00 aunque ninguna de las dos bases llegue por separado; 20.000,00 + 13.000,01
   no cumple. La suma es algebraica: una base negativa compensa a la otra (§5 y §8).
3. **El umbral lo elige `filing_mode`, no el importe de la suma.** 33.000,01 en tributación conjunta
   está muy por debajo de 52.800,00 y cumple; 52.800,00 en tributación individual supera los 33.000,00
   y no cumple (§4 y §8). Los dos scopes usan umbrales distintos y hay que probarlo dos veces:
   art. 6.3 → 33.000,00 individual / 52.800,00 conjunta; art. 6 sexties.2 → 52.800,00 individual /
   84.480,00 conjunta.
4. **Art. 6.1, importe por persona.** La tabla que se deduce del texto, por «naturaleza y el grado de
   la minusvalía», con `Fiscal_types.DisabilityLevel` (que no lleva el grado numérico, solo el tramo):

   | `disability_type` | `disability_level` | Cuantía | Letra |
   | :--- | :--- | ---: | :--- |
   | `PhysicalOrSensory` | `Between33And65` | `$88.00` | a) «igual o superior al 33 % e inferior al 65 %» |
   | `PhysicalOrSensory` | `AtLeast65` | `$165.00` | b) «igual o superior al 65 %» |
   | `Intellectual` | `Between33And65` | `$165.00` | c) «igual o superior al 33 %» |
   | `Intellectual` | `AtLeast65` | `$165.00` | c) «igual o superior al 33 %», que el 65 % también cumple |
   | cualquiera | `None` | `$0.00` | no hay «consideración legal de persona con discapacidad» |

5. **Las fronteras del 33 % y del 65 % son fronteras de enumeración, no de importe.** El grado entra
   en `Fiscal_types.DisabilityLevel` (`None` / `Between33And65` / `AtLeast65`), así que no existe un
   «32,99 %» ni un «65,01 %» que probar: el valor exacto del 33 % es `Between33And65` (§3.1) y el del
   65 % es `AtLeast65` (§3.2), y el céntimo de al lado es el otro constructor. La letra a) cierra su
   extremo superior («e inferior al 65 %») y la letra b) lo abre («igual o superior al 65 %»): el 65 %
   exacto pertenece a b) → 165,00, nunca a a) → 88,00.
6. **No hay prorrateo (art. 6.2).** «Cada uno tiene derecho a aplicarse íntegramente la deducción»:
   el scope no recibe ningún número de contribuyentes ni divisor, y la cuantía de la lista nunca se
   divide (§3.1 y §6). La misma lista con `Individual` y con `Joint` publica el mismo importe (§6).
7. **Las cuantías del art. 6.1 son fijas** (88,00 y 165,00): no hay porcentaje, producto ni división,
   así que la suma por miembro no redondea nada (`rounding_notes` del ticket y ADR 003 §3.c.2). El
   suelo `$0` de la deducción (ADR 003 §4.1) y el de cada sumando se cumplen por construcción, porque
   ninguna cuantía legal es negativa; lo que no se acota es la base, que entra con su signo (§5).
8. **Art. 6 sexties.1: «el cien por cien de los gastos», con tope de 3.500,00.** El 100 % deja el
   importe igual al gasto: `min(gastos, 3.500,00)`, en `money`, sin ninguna operación intermedia (§7).
   El gasto llega ya depurado por el llamador (art. 6 sexties.4: sin primas de seguros de salud ni
   gastos sin causa de ELA) y el tope de 3.500,00 se entrega ya repartido entre los contribuyentes con
   derecho al mínimo respecto del mismo sujeto (Manual de la AEAT, nota del ticket).
9. **Los dos artículos no tienen escala.** Las dos deducciones se restan de la cuota íntegra
   autonómica (art. 77.1.b LIRPF) y ninguno de los dos preceptos contiene tramos, así que este fichero
   no tiene límites de escala que probar ni columna «cuota íntegra» del BOE que cerrar: esa
   comprobación es del ticket de la escala de Illes Balears (`W2-IB-02`/`W2-IB-15`, ADR 007 §4).
10. **La cadena de excepciones de estos dos artículos es la de la compatibilidad, no la de un
    `Conflict`.** El art. 6 sexties.4 declara la deducción compatible con la del art. 6 quinquies y el
    art. 6 no establece incompatibilidad alguna con la ELA: los dos scopes publican su importe íntegro
    a la vez con las mismas bases (§9) y el módulo no elige. Las letras a), b) y c) del art. 6.1
    tampoco se solapan: la naturaleza y el grado discriminan cada supuesto sin necesidad de `label`
    ni de `exception` (§3.3 y §3.4).

## 2. Aritmética a mano de los dos artículos

| Scope | Deducción | Condiciones (todas copulativas) |
| :--- | :--- | :--- |
| `BalearicIslandsDisabilityDeduction` | `Σ` de la tabla de §1.4 por miembro | `general_tax_base + savings_tax_base <= $33,000.00` (individual) o `<= $52,800.00` (conjunta) |
| `BalearicIslandsElaExpensesDeduction` | `Money.min of ela_expenses, $3,500.00`, con suelo `$0` | `general_tax_base + savings_tax_base <= $52,800.00` (individual) o `<= $84,480.00` (conjunta) |

En cualquier otro caso la deducción es `$0.00`. No hay prelación entre las dos puertas: el fallo de
cualquiera de las dos deja el importe en cero, y cada una se prueba sola en los casos de §5 y §8.

## 3. Art. 6.1 — naturaleza y grado de la minusvalía

### 3.1 Frontera del 33 % (letra a) y 88,00 euros

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Art6_33_Por_Ciento_Exacto_88:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Oracle_Art6_33_Por_Ciento_Exacto_88:
  # Art. 6.1.a): «grado igual o superior al 33 % e inferior al 65 %» → 88 euros. El valor exacto
  # del 33 % es la frontera inferior de `Between33And65`, y un solo miembro con ese grado y
  # naturaleza física o sensorial son 88,00 x 1 = 88,00. Bases a cero (0,00 + 0,00 = 0,00 <= 33.000,00):
  # la suma de bases no reduce la cuantía fija.
  definition result.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: Between33And65 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $88.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Art6_33_Por_Ciento_Psiquica_165:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Oracle_Art6_33_Por_Ciento_Psiquica_165:
  # Art. 6.1.c): la minusvalía psíquica de grado «igual o superior al 33 %» son 165 euros, sin
  # tramo superior: el mismo grado exacto del 33 % que en la letra a) valía 88,00 vale 165,00
  # cuando la naturaleza es psíquica (88,00 < 165,00, y la ley no lo corrige).
  definition result.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: Intellectual -- disability_level: Between33And65 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $165.00
```

### 3.2 Frontera del 65 % (letra b): 165,00 euros

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Art6_65_Por_Ciento_Exacto_165:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Oracle_Art6_65_Por_Ciento_Exacto_165:
  # Art. 6.1.b): «grado igual o superior al 65 %» → 165 euros. El valor exacto del 65 % pertenece a
  # b) y no a a), porque a) exige «inferior al 65 %»: 165,00 y no 88,00. Es el céntimo de al lado del
  # caso de §3.1 en la escala de la enumeración.
  definition result.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: AtLeast65 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $165.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Art6_65_Por_Ciento_Psiquica_165:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Oracle_Art6_65_Por_Ciento_Psiquica_165:
  # Art. 6.1.c) no distingue grados por encima del 33 %: una minusvalía psíquica del 65 % o más
  # sigue siendo 165 euros, la misma cuantía que la del 33 % al 65 %. Sin adición por el grado.
  definition result.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: Intellectual -- disability_level: AtLeast65 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $165.00
```

### 3.3 `DisabilityLevel.None`: no hay derecho

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Art6_Sin_Grado_No_Hay_Derecho:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Oracle_Art6_Sin_Grado_No_Hay_Derecho:
  # Art. 6.1 exige que el miembro «tenga la consideración legal de persona con discapacidad», que
  # arranca en el 33 %: un miembro declarado con grado `None` no aporta sumando, así que la lista de
  # un elemento produce 0,00 y no 88,00. La regla base de importe cero se aplica sin ninguna condición
  # negativa artificial sobre el grado.
  definition result.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: None }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

### 3.4 Suma por persona, sin prorrateo (art. 6.1 y 6.2)

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Art6_Dos_Miembros_253:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Oracle_Art6_Dos_Miembros_253:
  # «Por cada contribuyente y, en su caso, por cada miembro de la unidad familiar»: los sumandos se
  # acumulan, 88,00 (física o sensorial del 33 % al 65 %) + 165,00 (psíquica del 33 % o más) =
  # 253,00. El art. 6.2 prohíbe prorratear, así que no hay divisor: 253,00 es el importe íntegro.
  definition result.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: Between33And65 };
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: Intellectual -- disability_level: Between33And65 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $253.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Art6_Tres_Miembros_418:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Oracle_Art6_Tres_Miembros_418:
  # Tres miembros escalonados: 88,00 (a) + 165,00 (b) + 165,00 (c) = 418,00. En tributación conjunta
  # el art. 6.2 no prorratea tampoco: la unidad familiar suma sus miembros y el importe va íntegro a
  # la declaración. Bases 20.000,00 + 5.000,00 = 25.000,00 <= 52.800,00 (conjunta).
  definition result.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: Between33And65 };
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: AtLeast65 };
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: Intellectual -- disability_level: AtLeast65 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  assertion result.disability_deduction = $418.00
```

## 4. Art. 6.3 — umbral de la base imponible total

### 4.1 Tributación individual: 33.000,00

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Art6_Individual_32999_99:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Oracle_Art6_Individual_32999_99:
  # u - 0,01 del umbral individual del art. 6.3: 30.000,00 + 2.999,99 = 32.999,99 <= 33.000,00.
  # Un miembro con 88,00: la cuantía no se reduce al acercarse al límite, solo desaparece al superarlo.
  definition result.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: Between33And65 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $2,999.99
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $88.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Art6_Individual_33000_00:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Oracle_Art6_Individual_33000_00:
  # u exacto del umbral individual: 20.000,00 + 13.000,00 = 33.000,00. «no supere» es `<=` (ADR 003
  # §1.1): el valor exacto cumple y la deducción es 88,00. Ninguna de las dos bases llega sola a
  # 33.000,00, que es lo que prueba que la magnitud limitada es la suma.
  definition result.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: Between33And65 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $88.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Art6_Individual_33000_01:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Oracle_Art6_Individual_33000_01:
  # u + 0,01 del umbral individual: 20.000,00 + 13.000,01 = 33.000,01 > 33.000,00. Un céntimo de más
  # deja al contribuyente fuera del art. 6.3 y la deducción es 0,00 aunque declare dos miembros con
  # discapacidad (330,00 euros de cuantía legal), que es la minoración que el límite de renta anula.
  definition result.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: AtLeast65 };
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: Intellectual -- disability_level: AtLeast65 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.01
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

### 4.2 Tributación conjunta: 52.800,00

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Art6_Conjunta_52799_99:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Oracle_Art6_Conjunta_52799_99:
  # u - 0,01 del umbral conjunto: 50.000,00 + 2.799,99 = 52.799,99 <= 52.800,00. Un miembro del
  # art. 6.1.b): 165,00.
  definition result.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: AtLeast65 }]
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $2,799.99
  definition result.filing_mode equals Joint
  assertion result.disability_deduction = $165.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Art6_Conjunta_52800_00:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Oracle_Art6_Conjunta_52800_00:
  # u exacto del umbral conjunto: 52.000,00 + 800,00 = 52.800,00. Cumple por «no supere» (ADR 003
  # §1.1) y la deducción es el importe íntegro de los dos miembros, 165,00 + 88,00 = 253,00.
  definition result.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: Intellectual -- disability_level: Between33And65 };
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: Between33And65 }]
  definition result.general_tax_base equals $52,000.00
  definition result.savings_tax_base equals $800.00
  definition result.filing_mode equals Joint
  assertion result.disability_deduction = $253.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Art6_Conjunta_52800_01:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Oracle_Art6_Conjunta_52800_01:
  # u + 0,01 del umbral conjunto: 52.000,00 + 800,01 = 52.800,01 > 52.800,00. Deducción 0,00.
  definition result.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: Intellectual -- disability_level: AtLeast65 }]
  definition result.general_tax_base equals $52,000.00
  definition result.savings_tax_base equals $800.01
  definition result.filing_mode equals Joint
  assertion result.disability_deduction = $0.00
```

### 4.3 El umbral lo elige la modalidad, no el importe de la suma

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Art6_Conjunta_Supera_Individual_Cumple:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Oracle_Art6_Conjunta_Supera_Individual_Cumple:
  # La misma suma 33.000,01 que en §4.1 deja la deducción en 0,00 en tributación individual cumple en
  # conjunta (33.000,01 <= 52.800,00): la puerta la abre `filing_mode`, no el importe. 88,00.
  definition result.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: Between33And65 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.01
  definition result.filing_mode equals Joint
  assertion result.disability_deduction = $88.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Art6_Individual_En_El_Limite_Conjunto_No_Cumple:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Oracle_Art6_Individual_En_El_Limite_Conjunto_No_Cumple:
  # La suma 52.800,00 es el techo exacto de la tributación conjunta, pero en individual el techo es
  # 33.000,00: 52.800,00 > 33.000,00 y la deducción es 0,00. Prueba que los dos umbrales no se
  # confunden dentro del mismo scope.
  definition result.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: AtLeast65 }]
  definition result.general_tax_base equals $52,000.00
  definition result.savings_tax_base equals $800.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

## 5. Clases de entrada del art. 6

### 5.1 `empty_and_singleton_list`

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Art6_Lista_Vacia:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Oracle_Art6_Lista_Vacia:
  # Lista vacía: no hay contribuyente ni miembro con discapacidad, luego no hay cuantía que sumar:
  # 0,00. Sin ninguna condición negativa; la regla base de importe cero basta. Bases a cero (0,00 <=
  # 33.000,00) para que lo que se mida sea la lista y no la puerta del art. 6.3.
  definition result.disabled_family_members equals []
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Art6_Lista_Unitaria_Conjunta:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Oracle_Art6_Lista_Unitaria_Conjunta:
  # Lista de un solo elemento, en tributación conjunta: la cuantía del art. 6.1.c) es 165,00 y no se
  # reparte con nadie (art. 6.2). 0,00 + 52.800,00 = 52.800,00, en el techo exacto del art. 6.3
  # conjunto: cumple.
  definition result.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: Intellectual -- disability_level: AtLeast65 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $52,800.00
  definition result.filing_mode equals Joint
  assertion result.disability_deduction = $165.00
```

### 5.2 `negative_money`

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Art6_Bases_Negativas_Cumple:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Oracle_Art6_Bases_Negativas_Cumple:
  # `negative_money`: bases imponibles negativas literales, fuera de dominio (ADR 003 §4.4), que el
  # scope no reinterpreta. La suma es algebraica: -10.000,00 + -5.000,00 = -15.000,00 <= 33.000,00,
  # luego la puerta del art. 6.3 se cumple y la cuantía fija es 88,00. Lo que se acota en `$0` es la
  # deducción, nunca la base (ADR 003 §4.1).
  definition result.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: Between33And65 }]
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals -$5,000.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $88.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Art6_Base_General_Compensada:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Oracle_Art6_Base_General_Compensada:
  # La base del ahorro negativa compensa a la general: 40.000,00 + -10.000,00 = 30.000,00 <= 33.000,00.
  # Por separado la general (40.000,00) superaría el umbral, pero el art. 6.3 limita «la cuantía
  # resultante de la suma de su base imponible total»: 165,00.
  definition result.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: Intellectual -- disability_level: Between33And65 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals -$10,000.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $165.00
```

## 6. Art. 6.2 — los cónyuges se aplican la deducción íntegra

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Art6_Sin_Prorrateo_Individual_Igual_Que_Conjunta:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Oracle_Art6_Sin_Prorrateo_Individual_Igual_Que_Conjunta:
  # Art. 6.2: «cada uno tiene derecho a aplicarse íntegramente la deducción» cuando los cónyuges
  # tributan individualmente y tienen derecho al mínimo por descendientes. El scope no recibe ningún
  # número de contribuyentes ni divisor, así que el mismo miembro vale 165,00 en individual, sin el
  # 82,50 que daría un reparto por dos, y con bases 15.000,00 + 5.000,00 = 20.000,00 <= 33.000,00. El
  # caso gemelo con `Joint` (§6.2) publica el mismo importe.
  definition result.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: Intellectual -- disability_level: AtLeast65 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.disability_deduction = $165.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Art6_Sin_Prorrateo_Conjunta_Gemelo:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
scope Test_W2IB10_Oracle_Art6_Sin_Prorrateo_Conjunta_Gemelo:
  # Gemelo del caso anterior con `Joint` y las mismas bases: 165,00 otra vez. El importe legal no
  # depende de la modalidad de declaración (el art. 6.2 solo aclara que en individual tampoco se
  # reparte); lo único que cambia con la modalidad es la puerta del art. 6.3.
  definition result.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: Intellectual -- disability_level: AtLeast65 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  assertion result.disability_deduction = $165.00
```

## 7. Art. 6 sexties.1 — 100 % de los gastos con el tope de 3.500,00

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Ela_Gastos_Cero:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Oracle_Ela_Gastos_Cero:
  # Suelo `$0`: sin gastos, el 100 % es 0,00. Bases a cero (0,00 + 0,00 = 0,00 <= 52.800,00
  # individual), así que lo único que se mide es el gasto.
  definition result.ela_expenses equals $0.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Ela_Gastos_0_01:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Oracle_Ela_Gastos_0_01:
  # Justo por encima del suelo: el 100 % de 0,01 es 0,01. Si el módulo redondeara el porcentaje a
  # céntimos antes de multiplicar, este caso daría 0,00 y el suelo se habría comido un céntimo legal.
  definition result.ela_expenses equals $0.01
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Ela_Tope_3499_99:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Oracle_Ela_Tope_3499_99:
  # u - 0,01 del tope del art. 6 sexties.1: 3.499,99 < 3.500,00, luego el 100 % de los gastos es
  # 3.499,99 y el tope no actúa.
  definition result.ela_expenses equals $3,499.99
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $3,499.99
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Ela_Tope_3500_00:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Oracle_Ela_Tope_3500_00:
  # u exacto: 3.500,00 de gastos con tope 3.500,00. El 100 % es 3.500,00 y el «límite máximo» no
  # recorta: 3.500,00.
  definition result.ela_expenses equals $3,500.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $3,500.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Ela_Tope_3500_01:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Oracle_Ela_Tope_3500_01:
  # u + 0,01: 3.500,01 de gastos superan el límite máximo por un céntimo y la deducción se queda en
  # 3.500,00, no en 3.500,01: el tope es un `Money.min` sobre `money` (ADR 003 §3.b), no un `if` que
  # redondee.
  definition result.ela_expenses equals $3,500.01
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $3,500.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Ela_Tope_Muy_Superado:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Oracle_Ela_Tope_Muy_Superado:
  # 10.000,00 de gastos: el 100 % sería 10.000,00 y el límite máximo deja 3.500,00. El tope no es
  # proporcional ni se prorratea: es un importe legal fijo.
  definition result.ela_expenses equals $10,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $3,500.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Ela_Gastos_Con_Centimos:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Oracle_Ela_Gastos_Con_Centimos:
  # El 100 % no es ninguna operación: 1.234,56 de gastos justificados con factura dan 1.234,56. Prueba
  # que no hay producto por 1,00 ni arrastre en `decimal` que mueva un céntimo (ADR 003 §3.c.2).
  definition result.ela_expenses equals $1,234.56
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $1,234.56
```

### 7.1 `negative_money`: gastos negativos

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Ela_Gastos_Negativos:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Oracle_Ela_Gastos_Negativos:
  # `negative_money` sobre un importe de gasto: un gasto negativo es un dato imposible que el scope
  # recibe tal cual. El 100 % de -100,00 es -100,00 y el suelo `$0` de la deducción (ADR 003 §4.1) lo
  # deja en 0,00: una deducción negativa no puede aumentar la cuota.
  definition result.ela_expenses equals -$100.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $0.00
```

## 8. Art. 6 sexties.2 — umbral de la base imponible total

### 8.1 Tributación individual: 52.800,00

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Ela_Individual_52799_99:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Oracle_Ela_Individual_52799_99:
  # u - 0,01 del umbral individual del art. 6 sexties.2: 52.000,00 + 799,99 = 52.799,99 <= 52.800,00.
  # Gastos 1.000,00 (por debajo del tope, para que lo que se mida sea la puerta): 1.000,00.
  definition result.ela_expenses equals $1,000.00
  definition result.general_tax_base equals $52,000.00
  definition result.savings_tax_base equals $799.99
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Ela_Individual_52800_00:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Oracle_Ela_Individual_52800_00:
  # u exacto: 40.000,00 + 12.800,00 = 52.800,00. «no supere» es `<=` (ADR 003 §1.1): cumple y la
  # deducción es 1.000,00. Ninguna de las dos bases llega sola al umbral.
  definition result.ela_expenses equals $1,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $12,800.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Ela_Individual_52800_01:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Oracle_Ela_Individual_52800_01:
  # u + 0,01: 40.000,00 + 12.800,01 = 52.800,01 > 52.800,00. «En todo caso, la aplicación de esta
  # deducción exige» que no se supere el umbral: 0,00, y el gasto no se recorta, se pierde entero.
  definition result.ela_expenses equals $1,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $12,800.01
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $0.00
```

### 8.2 Tributación conjunta: 84.480,00

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Ela_Conjunta_84479_99:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Oracle_Ela_Conjunta_84479_99:
  # u - 0,01 del umbral conjunto: 80.000,00 + 4.479,99 = 84.479,99 <= 84.480,00. Gastos 1.000,00:
  # 1.000,00.
  definition result.ela_expenses equals $1,000.00
  definition result.general_tax_base equals $80,000.00
  definition result.savings_tax_base equals $4,479.99
  definition result.filing_mode equals Joint
  assertion result.ela_expenses_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Ela_Conjunta_84480_00:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Oracle_Ela_Conjunta_84480_00:
  # u exacto: 80.000,00 + 4.480,00 = 84.480,00. Cumple y la deducción es el importe con tope: con
  # 5.000,00 de gastos, 3.500,00.
  definition result.ela_expenses equals $5,000.00
  definition result.general_tax_base equals $80,000.00
  definition result.savings_tax_base equals $4,480.00
  definition result.filing_mode equals Joint
  assertion result.ela_expenses_deduction = $3,500.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Ela_Conjunta_84480_01:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Oracle_Ela_Conjunta_84480_01:
  # u + 0,01: 80.000,00 + 4.480,01 = 84.480,01 > 84.480,00. Deducción 0,00.
  definition result.ela_expenses equals $5,000.00
  definition result.general_tax_base equals $80,000.00
  definition result.savings_tax_base equals $4,480.01
  definition result.filing_mode equals Joint
  assertion result.ela_expenses_deduction = $0.00
```

### 8.3 El umbral lo elige la modalidad, no el importe de la suma

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Ela_Conjunta_Supera_Individual_Cumple:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Oracle_Ela_Conjunta_Supera_Individual_Cumple:
  # La suma 52.800,01 que en §8.1 deja la deducción en 0,00 en individual cumple en conjunta
  # (52.800,01 <= 84.480,00): la modalidad decide, no el importe. Con 5.000,00 de gastos: 3.500,00.
  definition result.ela_expenses equals $5,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $12,800.01
  definition result.filing_mode equals Joint
  assertion result.ela_expenses_deduction = $3,500.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Ela_Individual_En_El_Limite_Conjunto_No_Cumple:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Oracle_Ela_Individual_En_El_Limite_Conjunto_No_Cumple:
  # La suma 84.480,00 es el techo exacto de la conjunta, pero en individual el techo es 52.800,00:
  # 84.480,00 > 52.800,00 y la deducción es 0,00.
  definition result.ela_expenses equals $5,000.00
  definition result.general_tax_base equals $80,000.00
  definition result.savings_tax_base equals $4,480.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Ela_Bases_Negativas_Cumple:
  output result scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Oracle_Ela_Bases_Negativas_Cumple:
  # `negative_money` en las bases del art. 6 sexties.2: -20.000,00 + -5.000,00 = -25.000,00 <=
  # 52.800,00. La suma es algebraica y la deducción se mantiene en 1.234,56.
  definition result.ela_expenses equals $1,234.56
  definition result.general_tax_base equals -$20,000.00
  definition result.savings_tax_base equals -$5,000.00
  definition result.filing_mode equals Individual
  assertion result.ela_expenses_deduction = $1,234.56
```

## 9. Compatibilidad de los dos artículos: cada scope publica su importe

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Compatibilidad_Bases_Bajas:
  output disability scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
  output ela scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Oracle_Compatibilidad_Bases_Bajas:
  # Art. 6 y art. 6 sexties con las mismas bases 15.000,00 + 5.000,00 = 20.000,00, por debajo de los
  # dos umbrales individuales (33.000,00 y 52.800,00): se aplican a la vez y ninguna recorta a la
  # otra. Discapacidad 88,00; ELA con 2.000,00 de gastos, 2.000,00.
  definition disability.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: Between33And65 }]
  definition disability.general_tax_base equals $15,000.00
  definition disability.savings_tax_base equals $5,000.00
  definition disability.filing_mode equals Individual
  definition ela.ela_expenses equals $2,000.00
  definition ela.general_tax_base equals $15,000.00
  definition ela.savings_tax_base equals $5,000.00
  definition ela.filing_mode equals Individual
  assertion disability.disability_deduction = $88.00
  assertion ela.ela_expenses_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2IB10_Oracle_Compatibilidad_Puertas_Distintas:
  output disability scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabilityDeduction
  output ela scope BalearicIslands_disability_and_ela_deductions.BalearicIslandsElaExpensesDeduction
scope Test_W2IB10_Oracle_Compatibilidad_Puertas_Distintas:
  # Bases 30.000,00 + 10.000,00 = 40.000,00 en tributación individual: el art. 6.3 (33.000,00) deja
  # la deducción por discapacidad en 0,00 y el art. 6 sexties.2 (52.800,00) sí deja pasar la de ELA,
  # que es el 100 % de 3.750,00 con el tope de 3.500,00 → 3.500,00. Los dos umbrales del ticket son
  # distintos y no se arrastran de un scope al otro.
  definition disability.disabled_family_members equals [
    BalearicIslands_disability_and_ela_deductions.BalearicIslandsDisabledFamilyMember { -- disability_type: PhysicalOrSensory -- disability_level: AtLeast65 }]
  definition disability.general_tax_base equals $30,000.00
  definition disability.savings_tax_base equals $10,000.00
  definition disability.filing_mode equals Individual
  definition ela.ela_expenses equals $3,750.00
  definition ela.general_tax_base equals $30,000.00
  definition ela.savings_tax_base equals $10,000.00
  definition ela.filing_mode equals Individual
  assertion disability.disability_deduction = $0.00
  assertion ela.ela_expenses_deduction = $3,500.00
```

## 10. Resumen de fronteras cubiertas

| Umbral del backlog | Artículo | `u - 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- | :--- |
| `$33,000.00` | 6.3, individual | §4.1 (88,00) | §4.1 (88,00) | §4.1 (0,00) |
| `$52,800.00` | 6.3, conjunta | §4.2 (165,00) | §4.2 (253,00) | §4.2 (0,00) |
| `$52,800.00` | 6 sexties.2, individual | §8.1 (1.000,00) | §8.1 (1.000,00) | §8.1 (0,00) |
| `$84,480.00` | 6 sexties.2, conjunta | §8.2 (1.000,00) | §8.2 (3.500,00) | §8.2 (0,00) |
| `$3,500.00` | 6 sexties.1, tope | §7 (3.499,99) | §7 (3.500,00) | §7 (3.500,00) |
| `33 %` | 6.1.a) y c), frontera de enumeración | `None` → 0,00 (§3.3) | `Between33And65` (§3.1) | `AtLeast65` (§3.2) |
| `65 %` | 6.1.a) frente a 6.1.b) | `Between33And65` → 88,00 (§3.1) | `AtLeast65` → 165,00 (§3.2) | `AtLeast65` → 165,00 (§3.2) |

Clases de entrada: `negative_money` en §5.2 (bases del art. 6) y §7.1 y §8.3 (gastos y bases del
art. 6 sexties); `empty_and_singleton_list` en §5.1 (lista vacía y lista de un elemento). El ticket no
declara `zero_divisor` ni `boundary_dates`: ninguno de los dos artículos tiene divisor (el art. 6.2 lo
prohíbe expresamente) ni entrada de fecha, así que no hay evidencia de esas dos clases que aportar.
