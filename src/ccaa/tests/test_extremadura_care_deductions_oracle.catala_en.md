> Using Extremadura_care_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-EX-04 Deducciones por cuidado de familiares con discapacidad y por cuidado de hijos menores de hasta 14 años

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo
es que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del
ticket. La única excepción es el caso que la revisión posterior devolvió
(`Test_W2EX04_Oracle_Art5_Prorated_220_Two_Relatives_Three_Taxpayers`): se recalculó desde el
art. 5.1.a) y el ADR 003 §3.c y su valor pasó de `146,66` a `146,67`, porque el error era del
cálculo a mano —un `money` intermedio por familiar— y no del módulo.

Norma fijada: `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (BOE-A-2018-8159, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`), artículo **5** (líneas 201-221), artículo **6**
(líneas 223-245) y artículo **12 bis** (líneas 705-721). La interfaz que se prueba es la
`catala-metadata` congelada por el Planner en `docs/wave2_backlog/extremadura.json`, con huella
`b1b566a815f68b3defdb7c2020168e4ae84620c5b3b6e680d99230849f64f097`.

## 0. Texto de los artículos (cita literal)

### Artículo 5

```text
###### Artículo 5. Deducción autonómica por cuidado de familiares con discapacidad.

1\. El contribuyente podrá deducir de la cuota íntegra autonómica 150 euros por cada ascendiente o descendiente con un grado de discapacidad igual o superior al 65 % o que esté judicialmente incapacitado o se haya establecido la curatela representativa del contribuyente.

Para que haya lugar a la deducción deberán cumplirse los siguientes requisitos:

a) Que el ascendiente o descendiente con discapacidad conviva de forma ininterrumpida al menos durante la mitad del período impositivo con el contribuyente. Cuando dos o más contribuyentes con el mismo grado de parentesco tengan derecho a la aplicación de esta deducción respecto de una misma persona, su importe se prorrateará entre ellos por partes iguales. Cuando los contribuyentes tengan distinto grado de parentesco respecto de la persona con discapacidad, la aplicación de la deducción corresponderá al de grado más cercano.

b) Que la suma de las bases imponibles general y del ahorro del contribuyente no sea superior a 30.000 euros en tributación individual o a 55.000 euros en caso de tributación conjunta. Existiendo más de un contribuyente que conviva con la persona con discapacidad, y para el caso de que solo uno de ellos reúna el requisito de límite de renta, este podrá aplicarse la deducción completa.

c) Que la renta general y del ahorro del ascendiente o descendiente con discapacidad no sean superiores al doble del indicador público de renta de efectos múltiples (IPREM), incluidas las exentas, ni tenga obligación legal de presentar declaración por el Impuesto sobre el Patrimonio.

d) Que se acredite la convivencia efectiva por los Servicios Sociales de base o por cualquier otro organismo público competente.

2\. El derecho a la deducción de la cuota íntegra autonómica será de 220 euros para aquel contribuyente, que reuniendo todos y cada uno de los requisitos del apartado anterior, tenga a su cargo a un ascendiente o descendiente con discapacidad, que ha sido evaluado por los servicios sociales y se le ha reconocido el derecho a una ayuda a la dependencia, pero que a 31 de diciembre aún no la percibe efectivamente.

<small>Se modifica la letra b) del apartado 1 por la disposición final 2.4 de la Ley 2/2026, de 3 de agosto. [Ref. BOE-A-2026-17839](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-17839)</small>

<small>Téngase en cuenta que esta modificación tiene efectos desde el 1 de enero de 2026, según establece la disposición final 7 de la citada Ley.</small>

<small>Se modifica por la disposición final 1.1 de la Ley 1/2024, de 5 de febrero. [Ref. BOE-A-2024-3213](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-3213)</small>
```

### Artículo 6

```text
###### Artículo 6. Deducción autonómica por cuidado de hijos menores de hasta 14 años inclusive.

Los contribuyentes que por motivos de trabajo, por cuenta propia o ajena, tengan que dejar a sus hijos menores de hasta 14 años inclusive al cuidado de una persona empleada del hogar o en guarderías, centros de ocio, campamentos urbanos, centros deportivos, ludotecas o similares, autorizados por la administración autonómica o local competente, podrán deducir de la cuota íntegra autonómica el 10% de las cantidades satisfechas en el período, con el límite máximo de 400 euros por unidad familiar, siempre que concurran los siguientes requisitos:

a) Que en la fecha de devengo del impuesto los hijos tengan 14 o menos años de edad.

b) Que ambos padres realicen una actividad por cuenta propia o ajena por la que estén dados de alta en el régimen correspondiente de la Seguridad Social o mutualidad.

c) Que, en el caso de que la deducción sea aplicable por gastos de una persona empleada del hogar, esta esté dada de alta en el régimen correspondiente de la Seguridad Social.

d) Que en el caso de que la deducción sea aplicable por gastos en guarderías, centros de ocio, campamentos urbanos, centros deportivos, ludotecas o similares, se disponga de la correspondiente factura.

e) Que se tenga derecho a aplicar el mínimo por descendiente regulado en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las Leyes de los Impuestos sobre Sociedades, sobre la Renta de No Residentes y sobre el Patrimonio por cada uno de los hijos por los que se vaya a aplicar la deducción autonómica.

f) Que la base imponible total a efectos del IRPF no exceda de 30.000 euros en tributación individual o 55.000 euros en tributación conjunta.

Cuando más de un contribuyente tenga derecho a la aplicación de esa deducción con respecto a los mismos descendientes, su importe será prorrateado entre ellos.

<small>Se modifica la letra f) por la disposición final 2.5 de la Ley 2/2026, de 3 de agosto. [Ref. BOE-A-2026-17839](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-17839)</small>

<small>Téngase en cuenta que esta modificación tiene efectos desde el 1 de enero de 2026, según establece la disposición final 7 de la citada Ley.</small>

<small>Se modifica por el art. 3 del Decreto-ley 11/2020, de 29 de mayo. [Ref. BOE-A-2020-7442#a3](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-7442#a3)</small>
```

### Artículo 12 bis

```text
###### Artículo 12 bis. Exclusión de los límites de renta para contribuyentes residentes en municipios y entidades locales menores de Extremadura con población inferior a 3.000 habitantes a efectos de la aplicación de determinadas deducciones autonómicas.

Para la aplicación de las deducciones autonómicas establecidas en los artículos 3, 5, 6, 7, 8, 9, 10, 11.ter y 11.quater de esta ley, no existirá ningún límite en las bases imponibles general y del ahorro siempre que se trate de contribuyentes con residencia habitual en municipios y entidades locales menores con una población inferior a 3.000 habitantes y además:

a) formen parte de una familia que tenga la consideración legal de numerosa, o

b) sean ascendientes separado legalmente, o sin vínculo matrimonial, con dos hijos sin derecho a percibir anualidades por alimentos y por los que tenga derecho a la totalidad del mínimo por descendientes, previsto en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

<small>Se modifica por la disposición final 2.15 de la Ley 2/2026, de 3 de agosto. [Ref. BOE-A-2026-17839](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-17839)</small>

<small>Téngase en cuenta que esta modificación tiene efectos desde el 1 de enero de 2026, según establece la disposición final 7 de la citada Ley.</small>

<small>Se modifica por la disposición final 1.3 de la Ley 1/2024, de 5 de febrero. [Ref. BOE-A-2024-3213](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-3213)</small>

<small>Se añade por la disposición final 2.3 de la Ley 3/2022, de 17 de marzo. [Ref. BOE-A-2022-5853#df-2](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-5853#df-2)</small>

<small>Este artículo será de aplicación a los hechos imponibles que se devengen a partir del 1 de enero de 2022, según establece la disposición final 5 de la citada Ley.</small>
```

## 1. Convenciones con las que se fijan los valores esperados

1. **«no sea superior a U» y «no exceda de U»** (arts. 5.1.b y 6.1.f) → `<= U` (ADR 003 §1.1):
   el valor exacto del umbral **cumple** y `u + 0,01` **no cumple**. Umbrales: `30.000,00` en
   tributación individual y `55.000,00` en conjunta.
2. **La magnitud limitada es la suma de las bases, no cada base.** El art. 5.1.b dice «la suma de
   las bases imponibles general y del ahorro» y el art. 6.1.f «la base imponible total»: se prueba
   con `15.000,00 + 15.000,00 = 30.000,00` (pasa) y `15.000,00 + 15.000,01 = 30.000,01` (no pasa).
3. **«igual o superior al 65 %»** (art. 5.1) → el enum `Fiscal_types.DisabilityLevel` sólo tiene
   tres valores: `AtLeast65` es el que cumple; `Between33And65` (33 % a menos del 65 %) **no**
   cumple, y `None` tampoco salvo por la vía alternativa de la incapacitación judicial o la
   curatela representativa, que es una condición **independiente** («o que esté judicialmente
   incapacitado o se haya establecido la curatela representativa»), no un grado superior.
4. **Requisitos copulativos del art. 5.1.** Convivencia al menos la mitad del período (a), límite
   de bases (b), renta del familiar no superior al doble del IPREM y sin obligación de declarar por
   Patrimonio (c). El llamador los entrega como hechos acreditados (ADR 003 §4.2); el fallo de
   cualquiera deja la deducción en `0,00`.
5. **Cuantías del art. 5.** `150,00` por cada familiar que cumple el apartado 1; `220,00` si además
   «ha sido evaluado por los servicios sociales y se le ha reconocido el derecho a una ayuda a la
   dependencia, pero que a 31 de diciembre aún no la percibe» (art. 5.2). Son cuantías **por
   persona** («por cada ascendiente o descendiente»); dos familiares suman `300,00` o `370,00` si
   uno de ellos está en el supuesto del apartado 2.
6. **Prorrateo del art. 5.1.a).** «su importe se prorrateará entre ellos por partes iguales» →
   `cuantía ÷ max(taxpayers_sharing_deduction, 1)`, el cociente en `decimal`; la deducción del
   contribuyente es la **suma en `decimal`** de sus cuotas de todos los familiares, convertida a
   `money` **una sola vez** al final (ADR 003 §3.c.1 y §3.d.1). La cuota de un familiar no es un
   importe que la ley nombre, así que redondearla a `money` antes de sumarla sería el `money`
   intermedio que §3.c.2 no admite. El divisor a `0` (o negativo) se comporta como `1`
   (`Integer.max of (n, 1)`).
7. **Art. 12 bis.** «no existirá ningún límite en las bases imponibles general y del ahorro» si el
   contribuyente reside en un municipio de población **inferior a 3.000** habitantes (`< 3.000`,
   es decir `<= 2.999`; el valor exacto `3.000` **no** exime) **y además** es familia numerosa (a)
   **o** ascendiente separado legalmente o sin vínculo matrimonial con dos hijos en las condiciones
   de la letra b). La exención alcanza expresamente a los arts. 5 y 6.
8. **Art. 6: 10 % con límite de 400,00 por unidad familiar.** `min(0,10 × gasto propio, 400 × gasto
   propio ÷ gasto de la unidad)`, con la cadena en `decimal` y una sola conversión a `money`
   (`rounding_notes` del ticket): el límite se agota en la unidad de convivencia, y el Manual
   práctico de Renta 2025 lo reparte «en función de las cantidades satisfechas por cada uno de los
   progenitores». Con un solo contribuyente el límite es `400,00`.
9. **Suelo en `$0` en cada deducción** (ADR 003 §4.1): un gasto negativo no puede devolver una
   deducción negativa. El suelo es por deducción, no por base.
10. **Redondeo.** `money` redondea al céntimo más próximo, mitad al alza, y **sólo** al final de la
    cadena (ADR 003 §3.d): `0,10 × 3.333,33 = 333,333` → `333,33`; `150 ÷ 16 = 9,375` → `9,38`.
11. **Clases de borde.** `negative_money`: importes negativos literales (bases y rentas en §4 y §5,
    gasto en §10). `zero_divisor`: `taxpayers_sharing_deduction` a `0` (§7) y
    `family_unit_child_care_expenses` a `$0` (§10). `empty_and_singleton_list`: `disabled_relatives`
    vacía (§3) y con un solo elemento (§3). `boundary_dates`: no aplica; ningún *input* del ticket
    es una fecha (la convivencia, la edad de los hijos y el devengo llegan ya resueltos al módulo).

## 2. Aritmética a mano de los dos scopes

| Scope | Deducción |
| :--- | :--- |
| `ExtremaduraDisabledRelativeCareDeduction` (arts. 5 y 12 bis) | `Σ en decimal por cada familiar que cumple: (220,00 si ayuda a la dependencia pendiente, si no 150,00) ÷ max(cotitulares, 1)`, con una sola conversión a `money` al final, sólo si `bases <= 30.000,00` (individual) / `<= 55.000,00` (conjunta) o si el art. 12 bis exime del límite |
| `ExtremaduraChildCareDeduction` (arts. 6 y 12 bis) | `min(0,10 × gasto propio, 400,00 × gasto propio ÷ gasto de la unidad)` si los requisitos a) a e) se cumplen y `bases <= 30.000,00` / `<= 55.000,00`, o si el art. 12 bis exime del límite |

En cualquier otro caso la deducción es `$0.00`.

## 3. Art. 5.1 — cuantía fija, grado de discapacidad y listas vacía y unitaria

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Empty_List:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Empty_List:
  # Ningún ascendiente ni descendiente en la lista: 0 × 150,00 = 0,00 aunque se cumpla el
  # límite de bases. Evidencia de la clase empty_and_singleton_list (lista vacía).
  definition result.disabled_relatives equals []
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Singleton_AtLeast65:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Singleton_AtLeast65:
  # Un único familiar con grado igual o superior al 65 % (AtLeast65) y todos los requisitos:
  # 1 × 150,00 ÷ 1 cotitular = 150,00. Evidencia de empty_and_singleton_list (lista unitaria).
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Between33And65_Not_Qualifying:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Between33And65_Not_Qualifying:
  # Grado entre el 33 % y menos del 65 % (Between33And65): no llega al «igual o superior al
  # 65 %» del art. 5.1 y no hay incapacitación ni curatela. Deducción 0,00, no 150,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: Between33And65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Judicial_Incapacitation_Without_Grade:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Judicial_Incapacitation_Without_Grade:
  # Sin grado de discapacidad (None) pero judicialmente incapacitado: el art. 5.1 une con «o»
  # las dos vías, así que cumple y la deducción es 1 × 150,00 = 150,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: None -- judicial_incapacitation_or_representative_curatorship: true -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_No_Cohabitation:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_No_Cohabitation:
  # No convive al menos la mitad del período impositivo (art. 5.1.a): la deducción es 0,00
  # aunque el grado sea del 65 % o más.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: false -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Patrimony_Filing_Obligation:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Patrimony_Filing_Obligation:
  # El familiar tiene obligación legal de presentar declaración por el Impuesto sobre el
  # Patrimonio (art. 5.1.c, segundo requisito): no hay deducción, 0,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: true -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Two_Relatives_One_Disqualified:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Two_Relatives_One_Disqualified:
  # Dos familiares en la lista; uno no convive la mitad del período. Sólo cuenta el que
  # cumple: 1 × 150,00 = 150,00 (no 300,00).
  definition result.disabled_relatives equals [
              Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 };
              Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: false -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Three_Relatives:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Three_Relatives:
  # «150 euros por cada ascendiente o descendiente»: tres familiares que cumplen, con un solo
  # cotitular cada uno: 3 × 150,00 ÷ 1 = 450,00.
  definition result.disabled_relatives equals [
              Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 };
              Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 };
              Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $450.00
```

## 4. Art. 5.1.c — renta del familiar frente al doble del IPREM

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Relative_Income_Under_Double_Iprem:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Relative_Income_Under_Double_Iprem:
  # u - 0,01 del doble del IPREM: 16.800,00 - 0,01 = 16.799,99 <= 16.800,00. «no sean
  # superiores al doble del IPREM» → <= (ADR 003 §1.1). Deducción 150,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $16,799.99 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Relative_Income_At_Double_Iprem:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Relative_Income_At_Double_Iprem:
  # u del doble del IPREM: 16.800,00 = 16.800,00. El valor exacto cumple («no superiores a»):
  # deducción 150,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $16,800.00 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Relative_Income_Over_Double_Iprem:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Relative_Income_Over_Double_Iprem:
  # u + 0,01 del doble del IPREM: 16.800,01 > 16.800,00. El familiar deja de dar derecho a la
  # deducción: 0,00, no una deducción reducida.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $16,800.01 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Relative_Income_Negative:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Relative_Income_Negative:
  # Importe negativo literal (clase negative_money): renta del familiar -1.000,00 <= doble del
  # IPREM, así que cumple el art. 5.1.c y la deducción es 150,00 (no se recorta a 0).
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: -$1,000.00 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

## 5. Art. 5.1.b — umbrales de `$30,000.00` (individual) y `$55,000.00` (conjunta)

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Individual_Under:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Individual_Under:
  # u - 0,01 del umbral individual: 20.000,00 + 9.999,99 = 29.999,99 <= 30.000,00. Deducción
  # 1 × 150,00 = 150,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $9,999.99
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Individual_At:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Individual_At:
  # u del umbral individual: 20.000,00 + 10.000,00 = 30.000,00. «no sea superior a» → <=
  # (ADR 003 §1.1): el valor exacto SÍ cumple y la deducción es 150,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Individual_Over:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Individual_Over:
  # u + 0,01 del umbral individual: 20.000,00 + 10.000,01 = 30.000,01 > 30.000,00. Se pierde
  # el derecho a la deducción: 0,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Limit_Is_Sum:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Limit_Is_Sum:
  # El límite se aplica a la suma, no a cada base: 15.000,00 + 15.000,00 = 30.000,00 <=
  # 30.000,00 aunque ninguna base llegue sola al umbral. Deducción 150,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Limit_Sum_Cent_Over:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Limit_Sum_Cent_Over:
  # El céntimo que rompe el umbral está en la base del ahorro: 15.000,00 + 15.000,01 =
  # 30.000,01 > 30.000,00. Deducción 0,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $15,000.01
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Individual_Over_But_Joint_Under:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Individual_Over_But_Joint_Under:
  # Las mismas bases (30.000,01) en tributación conjunta quedan por debajo de 55.000,00: el
  # modo de tributación elige el umbral y la deducción es 150,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Joint_Under:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Joint_Under:
  # u - 0,01 del umbral conjunto: 40.000,00 + 14.999,99 = 54.999,99 <= 55.000,00. Deducción
  # 150,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $14,999.99
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Joint_At:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Joint_At:
  # u del umbral conjunto: 40.000,00 + 15.000,00 = 55.000,00. El valor exacto cumple
  # («no sea superior a»): deducción 150,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Joint_Over:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Joint_Over:
  # u + 0,01 del umbral conjunto: 40.000,00 + 15.000,01 = 55.000,01 > 55.000,00. Deducción
  # 0,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $15,000.01
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Negative_Base:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Negative_Base:
  # Importe negativo literal (clase negative_money): base general -10.000,00 + ahorro
  # 25.000,00 = 15.000,00 <= 30.000,00. La suma es algebraica y la deducción es 150,00; el
  # suelo en $0 es de la deducción, no de la base (ADR 003 §4.1).
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $25,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

## 6. Art. 12 bis — exclusión del límite en municipios de menos de 3.000 habitantes

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Art12bis_Large_Family_2999:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Art12bis_Large_Family_2999:
  # Población 2.999 (< 3.000) y familia numerosa: el art. 12 bis excluye el límite de bases
  # aunque la suma 40.000,00 + 20.000,00 = 60.000,00 supere los 30.000,00 individuales.
  # Deducción 150,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Art12bis_Population_3000_No_Exclusion:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Art12bis_Population_3000_No_Exclusion:
  # Frontera de la población: 3.000 habitantes NO es «inferior a 3.000», así que el art. 12
  # bis no aplica y vuelve el límite: 60.000,00 > 30.000,00 → deducción 0,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Art12bis_2999_Without_Family_Condition:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Art12bis_2999_Without_Family_Condition:
  # Población 2.999 pero ni familia numerosa ni ascendiente con dos hijos: falta la condición
  # «y además» del art. 12 bis, que es copulativa con la población. Vuelve el límite:
  # 30.000,01 > 30.000,00 → 0,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Art12bis_Single_Parent:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Art12bis_Single_Parent:
  # Vía b) del art. 12 bis: ascendiente separado legalmente o sin vínculo matrimonial con dos
  # hijos, población 1.000. Sin límite de bases (45.000,00 > 30.000,00): deducción 150,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 1000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals true
  assertion result.disabled_relative_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Art12bis_Also_Excludes_Joint_Limit:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Art12bis_Also_Excludes_Joint_Limit:
  # La exclusión del art. 12 bis no distingue modo de tributación: en conjunta con población
  # 500 y familia numerosa, 100.000,00 (muy por encima de 55.000,00) siguen dando 150,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $80,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 500
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

## 7. Art. 5.2 — 220 euros por la ayuda a la dependencia pendiente de percibir

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Pending_Dependency_220:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Pending_Dependency_220:
  # Reconocida la ayuda a la dependencia y aún no percibida a 31 de diciembre (art. 5.2),
  # cumpliendo todos los requisitos del apartado 1: 1 × 220,00 ÷ 1 = 220,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: true -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $220.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Pending_Dependency_Over_Limit:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Pending_Dependency_Over_Limit:
  # El art. 5.2 exige «reuniendo todos y cada uno de los requisitos del apartado anterior»:
  # con bases 30.000,01 > 30.000,00 no hay 220,00 ni 150,00, sino 0,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: true -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Pending_Dependency_Over_Iprem:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Pending_Dependency_Over_Iprem:
  # Ayuda pendiente pero renta del familiar 16.800,01 > doble del IPREM: no cumple el
  # art. 5.1.c y tampoco hay derecho a los 220,00 del art. 5.2: 0,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $16,800.01 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: true -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Pending_And_Not_Pending:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Pending_And_Not_Pending:
  # Dos familiares con todos los requisitos; al primero se le ha reconocido la ayuda a la
  # dependencia y aún no la percibe (art. 5.2: 220,00) y el segundo no (art. 5.1: 150,00).
  # La cuantía es por persona: 220,00 + 150,00 = 370,00, no 440,00.
  definition result.disabled_relatives equals [
              Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: true -- taxpayers_sharing_deduction: 1 };
              Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $370.00
```

## 8. Art. 5.1.a) — prorrateo por partes iguales y divisor a cero

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Prorated_Three_Taxpayers:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Prorated_Three_Taxpayers:
  # Tres contribuyentes con el mismo grado de parentesco: 150,00 ÷ 3 = 50,00 exactos.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 3 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Prorated_220_Three_Taxpayers:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Prorated_220_Three_Taxpayers:
  # 220,00 ÷ 3 = 73,333… → 73,33 con una sola conversión a money (mitad al alza, ADR 003
  # §3.d).
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: true -- taxpayers_sharing_deduction: 3 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $73.33
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Prorated_220_Two_Relatives_Three_Taxpayers:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Prorated_220_Two_Relatives_Three_Taxpayers:
  # Dos familiares en el supuesto del art. 5.2 y tres cotitulares cada uno: 220,00 ÷ 3 =
  # 73,333… por familiar. La deducción del contribuyente es la suma en decimal de sus dos
  # cuotas, 146,666…, convertida a money UNA SOLA VEZ al final: 146,67. Redondear cada cuota a
  # 73,33 antes de sumar daría 146,66 y sería el `money` intermedio que ADR 003 §3.c.2 no
  # admite: la cuota de un familiar no es un importe legal, la deducción sí (§3.c.1 y §3.d.1).
  definition result.disabled_relatives equals [
              Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: true -- taxpayers_sharing_deduction: 3 };
              Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: true -- taxpayers_sharing_deduction: 3 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $146.67
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Prorated_Half_Cent_Up:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Prorated_Half_Cent_Up:
  # 150,00 ÷ 16 = 9,375 exactos. money redondea al céntimo más próximo, mitad al alza
  # (ADR 003 §3.d): 9,38, no 9,37.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 16 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $9.38
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Different_Sharing_Counts:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Different_Sharing_Counts:
  # El prorrateo es por persona y por su número de cotitulares: primer familiar con 2
  # (150,00 ÷ 2 = 75,00) y segundo con 1 (150,00 ÷ 1 = 150,00). Total 225,00.
  definition result.disabled_relatives equals [
              Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 2 };
              Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 1 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $225.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Sharing_Zero:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Sharing_Zero:
  # Divisor a cero (clase zero_divisor): 0 cotitulares se comporta como 1 (Integer.max of
  # (n, 1), ADR 003 §3.e.2). Deducción íntegra: 150,00; nunca una división por cero.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: 0 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art5_Sharing_Negative:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction
scope Test_W2EX04_Oracle_Art5_Sharing_Negative:
  # Cotitulares negativos (-2): el divisor se acota a 1 (ADR 003 §3.e.2) y la deducción es
  # la íntegra, 150,00.
  definition result.disabled_relatives equals [Extremadura_care_deductions.ExtremaduraDisabledRelative { -- disability_level: AtLeast65 -- judicial_incapacitation_or_representative_curatorship: false -- cohabitation_at_least_half_period: true -- relative_income: $0 -- patrimony_return_filing_obligation: false -- dependency_assistance_pending_payment: false -- taxpayers_sharing_deduction: -2 }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

## 9. Art. 6.1 — 10 % de las cantidades satisfechas con el límite de 400 euros

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Requirements_Not_Met:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Requirements_Not_Met:
  # Falla alguno de los requisitos a) a e) (por ejemplo, uno de los progenitores sin alta en
  # la Seguridad Social): «siempre que concurran los siguientes requisitos» → 0,00.
  definition result.child_care_expenses equals $4,000.00
  definition result.family_unit_child_care_expenses equals $4,000.00
  definition result.requirements_met equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Ten_Percent:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Ten_Percent:
  # 10 % × 2.000,00 = 200,00; límite prorrateado 400,00 × 2.000,00 ÷ 2.000,00 = 400,00.
  # min(200,00; 400,00) = 200,00.
  definition result.child_care_expenses equals $2,000.00
  definition result.family_unit_child_care_expenses equals $2,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Ten_Percent_Rounding:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Ten_Percent_Rounding:
  # 10 % × 3.333,33 = 333,333 → 333,33 (un solo redondeo, ADR 003 §3.d). Límite 400,00.
  definition result.child_care_expenses equals $3,333.33
  definition result.family_unit_child_care_expenses equals $3,333.33
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $333.33
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Below_Fixed_Maximum_400:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Below_Fixed_Maximum_400:
  # u - 0,01 del límite de 400,00 en la deducción: 10 % × 3.999,90 = 399,99 < 400,00.
  definition result.child_care_expenses equals $3,999.90
  definition result.family_unit_child_care_expenses equals $3,999.90
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $399.99
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_At_Fixed_Maximum_400:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_At_Fixed_Maximum_400:
  # u del límite: 10 % × 4.000,00 = 400,00 = límite máximo. min(400,00; 400,00) = 400,00.
  definition result.child_care_expenses equals $4,000.00
  definition result.family_unit_child_care_expenses equals $4,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Over_Fixed_Maximum_400:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Over_Fixed_Maximum_400:
  # u + 0,01 del límite: 10 % × 4.000,10 = 400,01 > 400,00. El límite corta y la deducción
  # es 400,00, no 400,01.
  definition result.child_care_expenses equals $4,000.10
  definition result.family_unit_child_care_expenses equals $4,000.10
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Ceiling_Bites:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Ceiling_Bites:
  # 10 % × 10.000,00 = 1.000,00 y el límite es 400,00: deducción 400,00.
  definition result.child_care_expenses equals $10,000.00
  definition result.family_unit_child_care_expenses equals $10,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $400.00
```

## 10. Art. 6 — prorrateo del límite de 400 euros por unidad familiar

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Prorated_Limit_Half:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Prorated_Limit_Half:
  # Dos progenitores al 50 % del gasto de la unidad: propio 4.000,00 de 8.000,00. 10 % ×
  # 4.000,00 = 400,00; límite prorrateado 400,00 × 4.000,00 ÷ 8.000,00 = 200,00.
  # min = 200,00. La suma de las dos declaraciones no supera los 400,00 de la unidad.
  definition result.child_care_expenses equals $4,000.00
  definition result.family_unit_child_care_expenses equals $8,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Prorated_Limit_Third:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Prorated_Limit_Third:
  # Propio 4.000,00 de 12.000,00: límite prorrateado 400,00 × 4.000,00 ÷ 12.000,00 =
  # 133,333… → 133,33. min(400,00; 133,33) = 133,33.
  definition result.child_care_expenses equals $4,000.00
  definition result.family_unit_child_care_expenses equals $12,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $133.33
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Prorated_Limit_Not_Binding:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Prorated_Limit_Not_Binding:
  # Propio 1.000,00 de 3.000,00: 10 % × 1.000,00 = 100,00 frente a un límite prorrateado de
  # 400,00 × 1.000,00 ÷ 3.000,00 = 133,33. Manda el 10 %: 100,00.
  definition result.child_care_expenses equals $1,000.00
  definition result.family_unit_child_care_expenses equals $3,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Prorated_Quarter:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Prorated_Quarter:
  # Propio 5.000,00 de 20.000,00: 10 % × 5.000,00 = 500,00; límite 400,00 × 5.000,00 ÷
  # 20.000,00 = 100,00. min = 100,00. La cuarta parte del tope de la unidad.
  definition result.child_care_expenses equals $5,000.00
  definition result.family_unit_child_care_expenses equals $20,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Zero_Divisor_Zero_Expenses:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Zero_Divisor_Zero_Expenses:
  # Divisor a cero (clase zero_divisor): el gasto de la unidad es $0 y el propio también, de
  # modo que la proporción no está definida; el blindaje del divisor no puede inventar una
  # deducción. 10 % × 0,00 = 0,00: deducción 0,00.
  definition result.child_care_expenses equals $0
  definition result.family_unit_child_care_expenses equals $0
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Negative_Expenses:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Negative_Expenses:
  # Importe negativo literal (clase negative_money): «cantidades satisfechas» de -1.000,00 no
  # existe; 10 % × -1.000,00 = -100,00 y el suelo en $0 de la deducción (ADR 003 §4.1) la
  # deja en 0,00, nunca en -100,00.
  definition result.child_care_expenses equals -$1,000.00
  definition result.family_unit_child_care_expenses equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $0.00
```

## 11. Art. 6.1.f — umbrales de bases de `$30,000.00` y `$55,000.00`

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Individual_Under:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Individual_Under:
  # u - 0,01 del umbral individual: 25.000,00 + 4.999,99 = 29.999,99 <= 30.000,00.
  # Deducción: min(10 % × 4.000,00; 400,00) = 400,00.
  definition result.child_care_expenses equals $4,000.00
  definition result.family_unit_child_care_expenses equals $4,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Individual_At:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Individual_At:
  # u del umbral individual: 25.000,00 + 5.000,00 = 30.000,00. «no exceda de» → <=
  # (ADR 003 §1.1): el valor exacto cumple y la deducción es 400,00.
  definition result.child_care_expenses equals $4,000.00
  definition result.family_unit_child_care_expenses equals $4,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Individual_Over:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Individual_Over:
  # u + 0,01 del umbral individual: 25.000,00 + 5.000,01 = 30.000,01 > 30.000,00.
  # Deducción 0,00.
  definition result.child_care_expenses equals $4,000.00
  definition result.family_unit_child_care_expenses equals $4,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Joint_Under:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Joint_Under:
  # u - 0,01 del umbral conjunto: 45.000,00 + 9.999,99 = 54.999,99 <= 55.000,00.
  # Deducción 400,00.
  definition result.child_care_expenses equals $4,000.00
  definition result.family_unit_child_care_expenses equals $4,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $9,999.99
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Joint_At:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Joint_At:
  # u del umbral conjunto: 45.000,00 + 10.000,00 = 55.000,00. El valor exacto cumple:
  # deducción 400,00.
  definition result.child_care_expenses equals $4,000.00
  definition result.family_unit_child_care_expenses equals $4,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Joint_Over:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Joint_Over:
  # u + 0,01 del umbral conjunto: 45.000,00 + 10.000,01 = 55.000,01 > 55.000,00.
  # Deducción 0,00.
  definition result.child_care_expenses equals $4,000.00
  definition result.family_unit_child_care_expenses equals $4,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Negative_Base:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Negative_Base:
  # Importe negativo literal (clase negative_money): base general -5.000,00 + ahorro 0,00 =
  # -5.000,00 <= 30.000,00, así que el límite del art. 6.1.f se cumple y la deducción es
  # 400,00. La base negativa se conserva (ADR 003 §4.1); el suelo es de la deducción.
  definition result.child_care_expenses equals $4,000.00
  definition result.family_unit_child_care_expenses equals $4,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $400.00
```

## 12. Art. 6 + art. 12 bis — exclusión del límite de bases

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Art12bis_Large_Family_2999:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Art12bis_Large_Family_2999:
  # Población 2.999 (< 3.000) y familia numerosa: el art. 12 bis excluye el límite aunque
  # 25.000,00 + 15.000,00 = 40.000,00 > 30.000,00 individuales. Deducción 400,00.
  definition result.child_care_expenses equals $4,000.00
  definition result.family_unit_child_care_expenses equals $4,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Art12bis_Population_3000_No_Exclusion:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Art12bis_Population_3000_No_Exclusion:
  # Frontera de población: 3.000 habitantes no es «inferior a 3.000», no hay exclusión y
  # 40.000,00 > 30.000,00 deja la deducción en 0,00.
  definition result.child_care_expenses equals $4,000.00
  definition result.family_unit_child_care_expenses equals $4,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Art12bis_2999_Without_Family_Condition:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Art12bis_2999_Without_Family_Condition:
  # Población 2.999 sin familia numerosa ni ascendiente con dos hijos: el art. 12 bis exige
  # las dos cosas («y además»). Con 30.000,01 > 30.000,00 la deducción es 0,00.
  definition result.child_care_expenses equals $4,000.00
  definition result.family_unit_child_care_expenses equals $4,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Art12bis_Single_Parent:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Art12bis_Single_Parent:
  # Vía b) del art. 12 bis: población 800, ascendiente sin vínculo matrimonial con dos hijos.
  # 50.000,00 supera el umbral individual, pero no hay límite: deducción 400,00.
  definition result.child_care_expenses equals $4,000.00
  definition result.family_unit_child_care_expenses equals $4,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 800
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals true
  assertion result.child_care_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2EX04_Oracle_Art6_Art12bis_Keeps_Prorated_Limit:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction
scope Test_W2EX04_Oracle_Art6_Art12bis_Keeps_Prorated_Limit:
  # El art. 12 bis suprime el límite de bases, no el tope de 400,00 por unidad familiar:
  # población 2.999, familia numerosa, 60.000,00 de bases, pero propio 4.000,00 de 8.000,00.
  # 10 % × 4.000,00 = 400,00 y límite prorrateado 200,00: deducción 200,00.
  definition result.child_care_expenses equals $4,000.00
  definition result.family_unit_child_care_expenses equals $8,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $200.00
```

## 13. Resumen de fronteras y clases de borde

| Frontera | Casos |
| :--- | :--- |
| `$30,000.00` individual (arts. 5.1.b y 6.1.f) | `29,999.99`, `30,000.00`, `30,000.01`, suma partida y base negativa |
| `$55,000.00` conjunta (arts. 5.1.b y 6.1.f) | `54,999.99`, `55,000.00`, `55,000.01` |
| `65 %` (art. 5.1) | `Between33And65` (no cumple), `AtLeast65` (cumple) y vía alternativa de incapacitación o curatela |
| `3,000 habitantes` (art. 12 bis) | `2,999` (exime), `3,000` (no exime), `2,999` sin condición familiar (no exime) |
| `$400.00` por unidad familiar (art. 6.1) | `399,99`, `400,00`, `400,01`-`1.000,00` cortados, `200,00` y `133,33` prorrateados |
| `$150.00` / `$220.00` (art. 5) | cuantía unitaria, dos familiares (`370,00`), prorrateos `50,00`, `73,33`, `146,67`, `9,38`, `225,00` |
| doble IPREM (art. 5.1.c) | `16,799.99`, `16,800.00`, `16,800.01`, renta negativa |
| `negative_money` | bases y rentas negativas (§5 y §4) y gasto negativo (§10) |
| `zero_divisor` | `taxpayers_sharing_deduction` a `0` y a `-2` (§8); `family_unit_child_care_expenses` a `$0` (§10) |
| `empty_and_singleton_list` | `disabled_relatives` vacía y con un elemento (§3) |
| `boundary_dates` (no declarada) | no aplica: el contrato no recibe fechas; devengo, convivencia y edad llegan resueltos |
