> Using Extremadura_birth_and_foster_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-EX-03 Deducciones por parto o adopción múltiple, por nacimiento o adopción de descendientes y por acogimiento de menores

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal
fijado, con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del
módulo (`AGENTS.md` §2, rol Test & Oracle, y §5.2). No se ha leído ni ejecutado el módulo del
Coder ni sus tests: si un caso falla, el hallazgo es que la implementación (o la
`catala-metadata` congelada) no reproduce el BOE, y se escala con el informe de cierre del
ticket sin tocar el caso.

Texto fijado: `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (BOE-A-2018-8159, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`), **artículo 3** (líneas 163-171), **artículo 3 bis**
(líneas 173-191), **artículo 4** (líneas 193-199) y **artículo 12 bis** (líneas 705-721). La
interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/extremadura.json`, con huella
`d2d3c8e845b6b66a82efe66e105a90966ba7c8f7ef4cdb53d4435e0c011fcefb`.

## 0. Texto de partida (cita literal)

### Artículo 3. Deducción autonómica por parto o adopción múltiple.

```text
1\. En el caso de parto o adopción múltiple, los contribuyentes tendrán derecho a la aplicación de una deducción de 300 euros por hijo nacido o adoptado en el período impositivo, siempre que la suma de la base imponible general y del ahorro no sea superior a 30.000 euros en caso de tributación individual o a 55.000 euros en caso de tributación conjunta.

2\. La deducción corresponderá al contribuyente con quien convivan los hijos y que tenga derecho a aplicar el mínimo por descendiente regulado en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las Leyes de los Impuestos sobre Sociedades, sobre la Renta de No Residentes y sobre el Patrimonio. Cuando los hijos que den derecho a la deducción convivan con más de un contribuyente, el importe de la deducción se prorrateará por partes iguales.
```

<small>Se modifica por la disposición final 2.2 de la Ley 2/2026, de 3 de agosto. [Ref. BOE-A-2026-17839](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-17839)</small>

<small>Téngase en cuenta que esta modificación tiene efectos desde el 1 de enero de 2026, según establece la disposición final 7 de la citada Ley.</small>

### Artículo 3 bis. Deducción en la cuota íntegra autonómica por nacimiento o adopción de descendientes.

```text
1\. Por cada hijo nacido o adoptado en el período impositivo, los contribuyentes podrán deducir de la cuota íntegra autonómica de dicho año y de los dos siguientes:

a) 500 euros por el primer hijo.

b) 1.000 euros por el segundo hijo.

c) 1.200 euros por el tercero y siguientes.

2\. Para aplicar esta deducción, la suma de las bases imponibles general y del ahorro del contribuyente no podrá ser superior a 30.000 euros en tributación individual y 55.000 euros en tributación conjunta.

3\. La deducción corresponderá al contribuyente con quien convivan los hijos y que tenga derecho a aplicar el mínimo por descendiente regulado en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las Leyes de los Impuestos sobre Sociedades, sobre la Renta de No Residentes y sobre el Patrimonio. Cuando los hijos que den derecho a la deducción convivan con más de un contribuyente, el importe de la deducción se prorrateará por partes iguales.

4\. La aplicación de esta deducción será compatible con la prevista en el artículo 3 de esta Ley.
```

<small>Se añade por la disposición final 2.3 de la Ley 2/2026, de 3 de agosto. [Ref. BOE-A-2026-17839](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-17839)</small>

<small>Téngase en cuenta que esta adición tiene efectos desde el 1 de enero de 2026, según establece la disposición final 7 de la citada Ley.</small>

### Artículo 4. Deducción autonómica por acogimiento de menores.

```text
Los contribuyentes podrán deducir de la cuota íntegra autonómica la cantidad de 250 euros por cada menor en régimen de acogimiento familiar temporal, permanente o de urgencia, siempre que convivan con el menor 183 días o más durante el período impositivo. Si el tiempo de convivencia durante el período impositivo, incluido el acogimiento familiar que sea de urgencia, fuera inferior a 183 días y superior a 90 días, el importe de la deducción por cada menor acogido será de 125 euros.

En el caso de acogimiento de menores por matrimonio, el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos, si optaran por la declaración individual.

Si, de acuerdo con el artículo 8 de la Ley 5/2003, de 20 de marzo, de Parejas de Hecho de la Comunidad Autónoma de Extremadura, el acogimiento de menores se realizara por parejas de hecho, el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de sus miembros.
```

### Artículo 12 bis. Exclusión de los límites de renta para contribuyentes residentes en municipios y entidades locales menores de Extremadura con población inferior a 3.000 habitantes a efectos de la aplicación de determinadas deducciones autonómicas.

```text
Para la aplicación de las deducciones autonómicas establecidas en los artículos 3, 5, 6, 7, 8, 9, 10, 11.ter y 11.quater de esta ley, no existirá ningún límite en las bases imponibles general y del ahorro siempre que se trate de contribuyentes con residencia habitual en municipios y entidades locales menores con una población inferior a 3.000 habitantes y además:

a) formen parte de una familia que tenga la consideración legal de numerosa, o

b) sean ascendientes separado legalmente, o sin vínculo matrimonial, con dos hijos sin derecho a percibir anualidades por alimentos y por los que tenga derecho a la totalidad del mínimo por descendientes, previsto en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.
```

## 1. Convenciones con las que se calculan los esperados

1. **El límite de renta se cierra por el lado del cumplimiento.** «no sea superior a» (art. 3.1) y
   «no podrá ser superior a» (art. 3 bis.2) son `<=`: una suma de exactamente 30.000,00 euros en
   individual o 55.000,00 en conjunta **sí** da derecho; 0,01 euro más lo pierde. Por eso cada
   umbral se prueba en `u - 0.01`, `u` y `u + 0.01`, y el punto `u` pertenece al tramo que concede
   la deducción (ADR 003 §1.2).
2. **El art. 12 bis solo alcanza al art. 3.** La enumeración de 12 bis nombra los arts. 3, 5, 6, 7,
   8, 9, 10, 11.ter y 11.quater; **no** nombra el art. 3 bis ni el art. 4. Por eso el scope de
   nacimiento o adopción (3 bis) no recibe población y pierde la deducción con cualquier base por
   encima de 30.000 / 55.000, mientras que el del parto múltiple (art. 3) la conserva si se cumplen
   las condiciones de 12 bis (spec congelada, comentario de `ExtremaduraBirthOrAdoptionDeduction`).
3. **El art. 12 bis no suprime el límite «para siempre»: lo suprime solo si,** además de residir en
   un municipio de menos de 3.000 habitantes, se es familia numerosa (letra a) o ascendiente
   separado / sin vínculo matrimonial con dos hijos (letra b). Es una conjunción: población **y**
   uno de los dos hechos. La población se compara con `< 3.000` en enteros (2.999 sí, 3.000 ya no).
4. **Parto o adopción múltiple (art. 3.1): 300 euros por cada hijo.** Es un importe por hijo, no un
   importe único por el hecho. `children_count` es el número de hijos del parto o adopción múltiple
   y el llamador ya ha acreditado que es múltiple (≥ 2); con 0 hijos la multiplicación da 0,00 y
   ese único extremo se prueba aquí.
5. **Escala del art. 3 bis.1:** 500,00 por el primer hijo, 1.000,00 por el segundo y 1.200,00 por el
   tercero **y siguientes**. El ordinal es la posición del hijo entre **todos** los hijos del
   contribuyente, y dos gemelos ocupan los ordinales primero y segundo (ADR 007 §3): por eso
   `[1; 2]` → 500,00 + 1.000,00 = 1.500,00. La ventana temporal (el año del nacimiento o adopción y
   los dos siguientes) la controla el llamador, que solo incluye en la lista los hijos que dan
   derecho al ejercicio; el scope no recibe años ni fechas.
6. **Acogimiento (art. 4):** 250,00 por cada menor con convivencia de 183 días o más; 125,00 si la
   convivencia es inferior a 183 días **y superior a 90** días. Los dos extremos son asimétricos:
   183 entra en los 250,00 (`>=`), mientras que 90 **no** entra en los 125,00 porque el texto exige
   «superior a 90» (`>`). Con 90 días o menos la deducción por ese menor es 0,00.
7. **Prorrateo «por partes iguales»** (arts. 3.2, 3 bis.3 y 4, párrafos segundo y tercero): se divide
   el importe total por el número de contribuyentes con derecho, arrastrando la operación en
   `decimal` y convirtiendo a `money` una sola vez (ADR 003 §3.d). El divisor se blinda con
   `Integer.max of (taxpayers_sharing_deduction, 1)`: **cero cotitulares no divide** y la cuota
   total se conserva (ADR 003 §3.e.2). El reparto se acota en `[0, 1]`.
8. **Suelo en `$0.00`** en toda deducción (ADR 003 §4.1). Ningún caso de este fichero espera un
   importe negativo; cuando la entrada es negativa la salida se queda en el importe legal (el
   límite del art. 3.1 se cumple con bases negativas porque son «no superiores» a 30.000 / 55.000).
9. **Compatibilidad art. 3 ↔ art. 3 bis (art. 3 bis.4).** Son dos deducciones acumulables: el
   mismo contribuyente puede cobrar el parto múltiple y el nacimiento. Los scopes son
   independientes y no se compensan entre sí; este fichero prueba cada uno por separado y la
   compatibilidad se resuelve en el llamador. No hay una deducción que prevalezca sobre la otra.
10. **Redondeo único exterior.** Cada deducción compone la cuantía y el reparto en `decimal` y
    convierte a `money` una sola vez, al final; la suma de varios hijos/minores se hace ya en
    `money` (ADR 003 §3.d.1). Los casos con divisor 3 fijan el valor de esa cadena.

## 2. Scope `ExtremaduraMultipleBirthDeduction` (art. 3, con el art. 12 bis)

Constante legal: `amount_per_child = $300.00`. Límite: 30.000,00 individual / 55.000,00 conjunta,
salvo que el art. 12 bis lo excluya.

### 2.1 Cuantía por hijo y reparto entre contribuyentes

```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_Zero_Children_0_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_Zero_Children_0_00:
  # Art. 3.1: 300,00 × 0 hijos = 0,00. Extremo inferior de la multiplicación.
  definition result.children_count equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_Two_Children_600_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_Two_Children_600_00:
  # Art. 3.1: 300,00 × 2 hijos = 600,00 (parto múltiple, un solo contribuyente).
  definition result.children_count equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_Three_Children_900_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_Three_Children_900_00:
  # Art. 3.1: 300,00 × 3 hijos = 900,00 (tres hijos del mismo parto múltiple).
  definition result.children_count equals 3
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_Two_Children_Two_Taxpayers_300_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_Two_Children_Two_Taxpayers_300_00:
  # Art. 3.2: los hijos conviven con dos contribuyentes → 600,00 ÷ 2 = 300,00.
  definition result.children_count equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.multiple_birth_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_Three_Children_Two_Taxpayers_450_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_Three_Children_Two_Taxpayers_450_00:
  # Art. 3.2: 900,00 ÷ 2 = 450,00 (reparto por partes iguales, división exacta).
  definition result.children_count equals 3
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.multiple_birth_deduction = $450.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_Two_Children_Three_Taxpayers_200_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_Two_Children_Three_Taxpayers_200_00:
  # Art. 3.2: 600,00 ÷ 3 = 200,00 (reparto exacto; sin redondeo que aplicar).
  definition result.children_count equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.multiple_birth_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_Zero_Taxpayers_600_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_Zero_Taxpayers_600_00:
  # Clase zero_divisor: divisor a 0. `Integer.max of (0, 1) = 1`, así que 600,00 ÷ 1 = 600,00.
  # Cero cotitulares es un dato fuera de dominio; la convención es que no divide (ADR 003 §3.e.2).
  definition result.children_count equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.multiple_birth_deduction = $600.00
```

### 2.2 Bases cero, negativas y suelo en $0.00

```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_Base_Zero_600_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_Base_Zero_600_00:
  # Suma de bases = 0,00 <= 30.000 → límite cumplido → 300,00 × 2 = 600,00.
  definition result.children_count equals 2
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_Base_Zero_Cent_600_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_Base_Zero_Cent_600_00:
  # 0,01 <= 30.000 → límite cumplido → 600,00. Frontera inferior de $0.
  definition result.children_count equals 2
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_Negative_Bases_600_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_Negative_Bases_600_00:
  # Clase negative_money: bases literales negativas. -1.000,00 + -500,00 = -1.500,00, que es
  # «no superior a» 30.000,00, así que el límite se cumple y la deducción no se vuelve negativa:
  # 300,00 × 2 = 600,00.
  definition result.children_count equals 2
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals -$500.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $600.00
```

### 2.3 Frontera individual de $30,000.00

```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_Individual_29999_99_600_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_Individual_29999_99_600_00:
  # u - 0,01: 29.999,99 <= 30.000 → límite cumplido → 600,00.
  definition result.children_count equals 2
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_Individual_30000_00_600_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_Individual_30000_00_600_00:
  # u del umbral: «no sea superior a 30.000» incluye el propio 30.000,00 → 600,00.
  definition result.children_count equals 2
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_Individual_30000_01_0_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_Individual_30000_01_0_00:
  # u + 0,01: 30.000,01 es superior a 30.000 y no hay art. 12 bis (población 10.000, sin título)
  # → no hay derecho → 0,00.
  definition result.children_count equals 2
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```

### 2.4 Frontera conjunta de $55,000.00

```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_Joint_54999_99_600_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_Joint_54999_99_600_00:
  # u - 0,01 en tributación conjunta: 54.999,99 <= 55.000 → 600,00.
  definition result.children_count equals 2
  definition result.general_tax_base equals $54,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_Joint_55000_00_600_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_Joint_55000_00_600_00:
  # u del umbral conjunto: 55.000,00 «no superior a» 55.000 → 600,00.
  definition result.children_count equals 2
  definition result.general_tax_base equals $55,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_Joint_55000_01_0_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_Joint_55000_01_0_00:
  # u + 0,01: 55.000,01 > 55.000 → sin derecho (población 10.000) → 0,00.
  definition result.children_count equals 2
  definition result.general_tax_base equals $55,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_Joint_40000_00_600_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_Joint_40000_00_600_00:
  # 40.000,00 supera los 30.000 individuales pero cabe en los 55.000 conjuntos → 600,00.
  # Es la prueba de que el límite se elige por `filing_mode`.
  definition result.children_count equals 2
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_Individual_40000_00_0_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_Individual_40000_00_0_00:
  # La misma suma de 40.000,00 en individual supera los 30.000 → 0,00.
  definition result.children_count equals 2
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```

### 2.5 Art. 12 bis — frontera de 3.000 habitantes y hechos de la letra a) y b)

```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_12bis_Pop_2999_Large_Family_600_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_12bis_Pop_2999_Large_Family_600_00:
  # u - 1 del umbral entero de población: 2.999 < 3.000 y familia numerosa (letra a) → art. 12 bis
  # excluye el límite y una base de 100.000 no lo impide → 300,00 × 2 = 600,00.
  definition result.children_count equals 2
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_12bis_Pop_3000_Large_Family_0_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_12bis_Pop_3000_Large_Family_0_00:
  # u del umbral entero: 3.000 no es «inferior a 3.000» → el art. 12 bis no aplica; con base
  # 100.000 en individual se supera el límite del art. 3.1 → 0,00.
  definition result.children_count equals 2
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_12bis_Pop_3001_Large_Family_0_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_12bis_Pop_3001_Large_Family_0_00:
  # u + 1: 3.001 tampoco es inferior a 3.000 → sin exclusión → 0,00.
  definition result.children_count equals 2
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3001
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_12bis_Pop_1000_Single_Parent_600_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_12bis_Pop_1000_Single_Parent_600_00:
  # Art. 12 bis b): población 1.000 < 3.000 y ascendiente con dos hijos (no familia numerosa)
  # → exclusión del límite → 600,00. Basta uno de los dos hechos porque la norma dice «o».
  definition result.children_count equals 2
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 1000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_12bis_Pop_2999_No_Facts_0_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_12bis_Pop_2999_No_Facts_0_00:
  # Población 2.999 pero ni familia numerosa ni ascendiente con dos hijos: el art. 12 bis exige
  # las dos cosas (población Y hecho), así que el límite de 30.000 vuelve a aplicarse → 0,00.
  definition result.children_count equals 2
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Multiple_12bis_Pop_500_Large_Family_600_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction
scope Test_Oracle_W2EX03_Multiple_12bis_Pop_500_Large_Family_600_00:
  # Población 500 con familia numerosa: la exclusión no depende del tamaño exacto, solo de ser
  # inferior a 3.000 → 600,00 con base de 50.000 en individual.
  definition result.children_count equals 2
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $600.00
```

## 3. Scope `ExtremaduraBirthOrAdoptionDeduction` (art. 3 bis)

Escala: primer hijo 500,00; segundo 1.000,00; tercero y siguientes 1.200,00. Límite 30.000,00
individual / 55.000,00 conjunta. El art. 12 bis **no** alcanza al art. 3 bis.

### 3.1 Escala de ordinales y lista vacía / de un solo elemento

```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_Empty_List_0_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_Empty_List_0_00:
  # Clase empty_and_singleton_list (extremo vacío): ningún hijo con deducción en el ejercicio
  # → suma vacía = 0,00.
  definition result.birth_or_adoption_ordinals equals []
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_First_Child_500_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_First_Child_500_00:
  # Art. 3 bis.1 a): primer hijo → 500,00 (lista de un solo elemento).
  definition result.birth_or_adoption_ordinals equals [1]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_Second_Child_1000_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_Second_Child_1000_00:
  # Art. 3 bis.1 b): segundo hijo → 1.000,00.
  definition result.birth_or_adoption_ordinals equals [2]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_Third_Child_1200_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_Third_Child_1200_00:
  # Art. 3 bis.1 c): tercer hijo → 1.200,00.
  definition result.birth_or_adoption_ordinals equals [3]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_Fourth_Child_1200_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_Fourth_Child_1200_00:
  # «tercero y siguientes»: el cuarto hijo cobra los mismos 1.200,00 que el tercero.
  definition result.birth_or_adoption_ordinals equals [4]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_Twins_1_2_1500_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_Twins_1_2_1500_00:
  # ADR 007 §3: dos gemelos ocupan el ordinal primero y el segundo → 500,00 + 1.000,00 = 1.500,00.
  definition result.birth_or_adoption_ordinals equals [1; 2]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_2_3_2200_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_2_3_2200_00:
  # Dos hijos que ocupan los ordinales segundo y tercero: 1.000,00 + 1.200,00 = 2.200,00.
  definition result.birth_or_adoption_ordinals equals [2; 3]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $2,200.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_1_2_3_2700_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_1_2_3_2700_00:
  # Tres hijos: 500,00 + 1.000,00 + 1.200,00 = 2.700,00 (frontera del tercer hijo).
  definition result.birth_or_adoption_ordinals equals [1; 2; 3]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $2,700.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_1_2_3_4_3900_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_1_2_3_4_3900_00:
  # Cuatro hijos: 500,00 + 1.000,00 + 1.200,00 + 1.200,00 = 3.900,00.
  definition result.birth_or_adoption_ordinals equals [1; 2; 3; 4]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $3,900.00
```

### 3.2 Reparto entre contribuyentes y redondeo único

```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_Third_Two_Taxpayers_600_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_Third_Two_Taxpayers_600_00:
  # Art. 3 bis.3: 1.200,00 ÷ 2 = 600,00.
  definition result.birth_or_adoption_ordinals equals [3]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_Twins_Two_Taxpayers_750_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_Twins_Two_Taxpayers_750_00:
  # Caso de control del ADR 007 §3: gemelos 1.500,00 ÷ 2 = 750,00.
  definition result.birth_or_adoption_ordinals equals [1; 2]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $750.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_1_2_3_Three_Taxpayers_900_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_1_2_3_Three_Taxpayers_900_00:
  # 2.700,00 ÷ 3 = 900,00 (división exacta).
  definition result.birth_or_adoption_ordinals equals [1; 2; 3]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.birth_or_adoption_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_First_Three_Taxpayers_166_67:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_First_Three_Taxpayers_166_67:
  # Redondeo único: 500,00 ÷ 3 = 166,666… → 166,67 (mitad hacia arriba en valor absoluto;
  # el reparto se arrastra en decimal y se convierte una sola vez, ADR 003 §3.d).
  definition result.birth_or_adoption_ordinals equals [1]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.birth_or_adoption_deduction = $166.67
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_1_3_Three_Taxpayers_566_67:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_1_3_Three_Taxpayers_566_67:
  # 500,00 + 1.200,00 = 1.700,00; 1.700,00 ÷ 3 = 566,666… → 566,67.
  definition result.birth_or_adoption_ordinals equals [1; 3]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.birth_or_adoption_deduction = $566.67
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_Third_Zero_Taxpayers_1200_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_Third_Zero_Taxpayers_1200_00:
  # Clase zero_divisor: 0 cotitulares se blinda a 1 → 1.200,00 ÷ 1 = 1.200,00.
  definition result.birth_or_adoption_ordinals equals [3]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.birth_or_adoption_deduction = $1,200.00
```

### 3.3 Bases cero, negativas y fronteras de renta del art. 3 bis.2

```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_Base_Zero_500_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_Base_Zero_500_00:
  # Bases 0,00 <= 30.000 → primer hijo 500,00.
  definition result.birth_or_adoption_ordinals equals [1]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_Base_Zero_Cent_500_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_Base_Zero_Cent_500_00:
  # 0,01 <= 30.000 → 500,00.
  definition result.birth_or_adoption_ordinals equals [1]
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_Negative_Bases_500_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_Negative_Bases_500_00:
  # Clase negative_money: -3.000,00 + -1,00 = -3.001,00, «no superior a» 30.000 → 500,00.
  definition result.birth_or_adoption_ordinals equals [1]
  definition result.general_tax_base equals -$3,000.00
  definition result.savings_tax_base equals -$1.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_Individual_29999_99_500_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_Individual_29999_99_500_00:
  # u - 0,01: 29.999,99 <= 30.000 → 500,00.
  definition result.birth_or_adoption_ordinals equals [1]
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_Individual_30000_00_500_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_Individual_30000_00_500_00:
  # u: «no podrá ser superior a 30.000» incluye 30.000,00 → 500,00.
  definition result.birth_or_adoption_ordinals equals [1]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_Individual_30000_01_0_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_Individual_30000_01_0_00:
  # u + 0,01: 30.000,01 > 30.000 → 0,00. El art. 12 bis no alcanza al art. 3 bis.
  definition result.birth_or_adoption_ordinals equals [1]
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_Joint_54999_99_500_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_Joint_54999_99_500_00:
  # u - 0,01 conjunto: 54.999,99 <= 55.000 → 500,00.
  definition result.birth_or_adoption_ordinals equals [1]
  definition result.general_tax_base equals $54,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_Joint_55000_00_500_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_Joint_55000_00_500_00:
  # u conjunto: 55.000,00 no es superior a 55.000 → 500,00.
  definition result.birth_or_adoption_ordinals equals [1]
  definition result.general_tax_base equals $55,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_Joint_55000_01_0_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_Joint_55000_01_0_00:
  # u + 0,01 conjunto: 55.000,01 > 55.000 → 0,00.
  definition result.birth_or_adoption_ordinals equals [1]
  definition result.general_tax_base equals $55,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_Joint_40000_00_500_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_Joint_40000_00_500_00:
  # 40.000,00 cabe en el límite conjunto de 55.000 aunque no en el individual → 500,00.
  definition result.birth_or_adoption_ordinals equals [1]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_Individual_40000_00_0_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_Individual_40000_00_0_00:
  # La misma suma en individual supera los 30.000 → 0,00; sin art. 12 bis no hay válvula.
  definition result.birth_or_adoption_ordinals equals [1]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Birth_Third_Over_Limit_0_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction
scope Test_Oracle_W2EX03_Birth_Third_Over_Limit_0_00:
  # Sin derecho por renta, el ordinal no rescata la deducción: tercer hijo con 30.000,01 → 0,00.
  definition result.birth_or_adoption_ordinals equals [3]
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```

## 4. Scope `ExtremaduraFosterCareDeduction` (art. 4)

Cuantías: 250,00 por menor con 183 días o más; 125,00 por menor con más de 90 y menos de 183
días; 0,00 en el resto. Reparto por partes iguales entre los cónyuges o miembros de la pareja de
hecho que tributan individualmente.

### 4.1 Fronteras de días: 183 y 90

```catala
#[test]
declaration scope Test_Oracle_W2EX03_Foster_Empty_List_0_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction
scope Test_Oracle_W2EX03_Foster_Empty_List_0_00:
  # Clase empty_and_singleton_list (extremo vacío): ningún menor acogido → 0,00.
  definition result.foster_care_cohabitation_days equals []
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Foster_183_Days_250_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction
scope Test_Oracle_W2EX03_Foster_183_Days_250_00:
  # u del umbral: «183 días o más» incluye exactamente 183 → 250,00 (lista de un elemento).
  definition result.foster_care_cohabitation_days equals [183]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Foster_184_Days_250_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction
scope Test_Oracle_W2EX03_Foster_184_Days_250_00:
  # u + 1: 184 días siguen en el tramo de 250,00 (no hay tramo superior).
  definition result.foster_care_cohabitation_days equals [184]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Foster_182_Days_125_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction
scope Test_Oracle_W2EX03_Foster_182_Days_125_00:
  # u - 1: 182 es inferior a 183 y superior a 90 → 125,00.
  definition result.foster_care_cohabitation_days equals [182]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $125.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Foster_91_Days_125_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction
scope Test_Oracle_W2EX03_Foster_91_Days_125_00:
  # u + 1 del umbral inferior: 91 > 90 y < 183 → 125,00.
  definition result.foster_care_cohabitation_days equals [91]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $125.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Foster_90_Days_0_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction
scope Test_Oracle_W2EX03_Foster_90_Days_0_00:
  # u del umbral inferior: el texto exige «superior a 90», así que 90 NO entra en los 125,00 → 0,00.
  definition result.foster_care_cohabitation_days equals [90]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Foster_89_Days_0_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction
scope Test_Oracle_W2EX03_Foster_89_Days_0_00:
  # u - 1: 89 días no superan los 90 → 0,00.
  definition result.foster_care_cohabitation_days equals [89]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Foster_Zero_Days_0_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction
scope Test_Oracle_W2EX03_Foster_Zero_Days_0_00:
  # 0 días de convivencia → 0,00 (extremo del recorrido de días).
  definition result.foster_care_cohabitation_days equals [0]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Foster_Negative_Days_0_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction
scope Test_Oracle_W2EX03_Foster_Negative_Days_0_00:
  # Un dato de días fuera de dominio (-5) no genera derecho y no puede producir una deducción
  # negativa → 0,00 (suelo, ADR 003 §4.1).
  definition result.foster_care_cohabitation_days equals [-5]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Foster_365_Days_250_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction
scope Test_Oracle_W2EX03_Foster_365_Days_250_00:
  # Un año natural completo (365 días) no multiplica la cuantía: 250,00 por menor, no por día.
  definition result.foster_care_cohabitation_days equals [365]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $250.00
```

### 4.2 Varios menores, reparto y redondeo único

```catala
#[test]
declaration scope Test_Oracle_W2EX03_Foster_183_And_182_375_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction
scope Test_Oracle_W2EX03_Foster_183_And_182_375_00:
  # Dos menores: 250,00 (183 días) + 125,00 (182 días) = 375,00.
  definition result.foster_care_cohabitation_days equals [183; 182]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $375.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Foster_90_And_91_125_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction
scope Test_Oracle_W2EX03_Foster_90_And_91_125_00:
  # Un menor con 90 días (0,00) y otro con 91 (125,00): 0,00 + 125,00 = 125,00.
  definition result.foster_care_cohabitation_days equals [90; 91]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $125.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Foster_183_And_90_250_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction
scope Test_Oracle_W2EX03_Foster_183_And_90_250_00:
  # El menor con 90 días no aporta; el de 183 aporta 250,00 → 250,00.
  definition result.foster_care_cohabitation_days equals [183; 90]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Foster_Two_183_Two_Taxpayers_250_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction
scope Test_Oracle_W2EX03_Foster_Two_183_Two_Taxpayers_250_00:
  # Dos menores de 183 días: 250,00 + 250,00 = 500,00; 500,00 ÷ 2 = 250,00.
  definition result.foster_care_cohabitation_days equals [183; 183]
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.foster_care_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Foster_183_And_182_Two_Taxpayers_187_50:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction
scope Test_Oracle_W2EX03_Foster_183_And_182_Two_Taxpayers_187_50:
  # 375,00 ÷ 2 = 187,50 (reparto exacto al céntimo).
  definition result.foster_care_cohabitation_days equals [183; 182]
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.foster_care_deduction = $187.50
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Foster_Two_183_Three_Taxpayers_166_67:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction
scope Test_Oracle_W2EX03_Foster_Two_183_Three_Taxpayers_166_67:
  # Redondeo único: 500,00 ÷ 3 = 166,666… → 166,67. Si el módulo prorrateara cada menor por
  # separado (166,67 + 166,67 = 333,34 en vez de 166,67) el caso falla, que es lo que se busca.
  definition result.foster_care_cohabitation_days equals [183; 183]
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.foster_care_deduction = $166.67
```
```catala
#[test]
declaration scope Test_Oracle_W2EX03_Foster_183_Zero_Taxpayers_250_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction
scope Test_Oracle_W2EX03_Foster_183_Zero_Taxpayers_250_00:
  # Clase zero_divisor: 0 cotitulares se blinda a 1 → 250,00 ÷ 1 = 250,00.
  definition result.foster_care_cohabitation_days equals [183]
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.foster_care_deduction = $250.00
```

## 5. Fronteras de calendario (`boundary_dates`)

El art. 4 no recibe fechas: los días de convivencia son un dato que el llamador ya ha contado
(ADR 003 §2.3), y por eso el módulo no puede desviarse con el cómputo civil de plazos. Los
extremos de calendario que el llamador debe haber contado bien son el fin de año del devengo
(31 de diciembre: |2026-12-31|) y el 29 de febrero de un año bisiesto (|2024-02-29|, con 366 días
en el período). El caso siguiente fija la cuantía de un acogimiento que cubre el año bisiesto
completo: el número de días no altera los 250,00, pero deja constancia de la frontera.

```catala
#[test]
declaration scope Test_Oracle_W2EX03_Foster_366_Days_Leap_250_00:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction
scope Test_Oracle_W2EX03_Foster_366_Days_Leap_250_00:
  # Año bisiesto 2024: 366 días de convivencia (incluye |2024-02-29|). Sigue siendo «183 días o
  # más» → 250,00. El devengo del ejercicio es |2026-12-31|; la fecha no entra en el scope.
  definition result.foster_care_cohabitation_days equals [366]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $250.00
```
