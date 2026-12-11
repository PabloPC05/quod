> Using Extremadura_school_materials_deduction
> Using Fiscal_types

# Tests (Coder) — W2-EX-07 Deducción por la compra de material escolar (art. 10)

Los umbrales en dinero del ticket se prueban en `u - 0,01`, `u` y `u + 0,01`, cada punto con su
importe literal en los bloques `catala` de abajo:

| Umbral | Precepto | Casos |
| :--- | :--- | :--- |
| `$30,000.00` | art. 10, «no sea superior a 30.000 euros en caso de tributación individual» | `$29,999.99`, `$30,000.00`, `$30,000.01` |
| `$55,000.00` | art. 10, «o a 55.000 euros en caso de tributación conjunta» | `$54,999.99`, `$55,000.00`, `$55,000.01` |

Los dos umbrales de edad que concreta el Manual de Renta 2025 se prueban en el día del aniversario
que cumple la edad y en el día anterior: 6 años (nacido el 2020-12-31 con devengo el 2026-12-31
entra; nacido el 2021-01-01, con 5 años, no) y 15 años (nacido el 2011-12-31 cumple 15 y entra;
nacido el 2010-12-31 cumple 16 y no). El umbral de 3.000 habitantes se prueba en `2999`, `3000` y
`3001`, y el importe `$0` en `$0.00` y en `$0.01`.

Las clases de entrada del ticket se cubren así: `empty_and_singleton_list` con la lista vacía
(`$0.00` de deducción) y con la lista de un solo descendiente; `negative_money` con una base
imponible general negativa, que se conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1);
`zero_divisor` con `taxpayers_sharing_deduction` a `0` (el divisor se blinda con
`Integer.max of (…, 1)`) y con las bases a `$0.00`; `boundary_dates` con el 31 de diciembre y con
un nacimiento el 29 de febrero, que `CompletedAge` recorta al último día de febrero en los años no
bisiestos (ADR 003 §2.2).

Los importes esperados están calculados a mano desde el art. 10 y el art. 12 bis, sin ejecutar el
módulo. El reparto se compone en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.c.1):
un hijo con dos contribuyentes son 15,00 euros y siete contribuyentes, 4,2857… → 4,29 euros.

## Art. 10 — límite de renta en tributación individual

```catala
#[test]
declaration scope Test_W2EX07_Ind_29_999_99:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Ind_29_999_99:
  # Un céntimo por debajo del límite individual: la deducción se practica.
  definition result.descendants_birth_dates equals [|2015-06-15|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2EX07_Ind_30_000_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Ind_30_000_00:
  # El límite exacto de 30.000 euros sigue dentro: «no sea superior».
  definition result.descendants_birth_dates equals [|2015-06-15|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2EX07_Ind_30_000_01:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Ind_30_000_01:
  # Un céntimo por encima del límite individual: no hay deducción.
  definition result.descendants_birth_dates equals [|2015-06-15|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX07_Joint_54_999_99:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Joint_54_999_99:
  # Un céntimo por debajo del límite conjunto: la deducción se practica.
  definition result.descendants_birth_dates equals [|2015-06-15|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $54,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2EX07_Joint_55_000_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Joint_55_000_00:
  # El límite exacto de 55.000 euros sigue dentro en tributación conjunta.
  definition result.descendants_birth_dates equals [|2015-06-15|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $55,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2EX07_Joint_55_000_01:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Joint_55_000_01:
  # Un céntimo por encima del límite conjunto: no hay deducción.
  definition result.descendants_birth_dates equals [|2015-06-15|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $55,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX07_Edad_5:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Edad_5:
  # Nacido el 2021-01-01: con 5 años a 31 de diciembre no está en edad escolar obligatoria.
  definition result.descendants_birth_dates equals [|2021-01-01|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX07_Edad_6_exacta:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Edad_6_exacta:
  # Nacido el 2020-12-31: cumple 6 años el día del devengo y entra en la deducción.
  definition result.descendants_birth_dates equals [|2020-12-31|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2EX07_Edad_15_exacta:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Edad_15_exacta:
  # Nacido el 2011-12-31: cumple 15 años el día del devengo y sigue dentro.
  definition result.descendants_birth_dates equals [|2011-12-31|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2EX07_Edad_16:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Edad_16:
  # Nacido el 2010-12-31: cumple 16 años el día del devengo y queda fuera.
  definition result.descendants_birth_dates equals [|2010-12-31|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX07_Edad_6_Feb29:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Edad_6_Feb29:
  # Nacido el 2020-02-29: el aniversario se recorta al 2026-02-28 y cumple 6 años.
  definition result.descendants_birth_dates equals [|2020-02-29|]
  definition result.accrual_date equals |2026-02-28|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2EX07_Filtra_fuera_de_edad:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Filtra_fuera_de_edad:
  # Dos fechas, una de 11 años y otra de 5: solo la primera genera deducción.
  definition result.descendants_birth_dates equals [|2015-06-15|; |2021-01-01|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2EX07_Poblacion_2999_familia_numerosa:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Poblacion_2999_familia_numerosa:
  # 2999 habitantes y familia numerosa: el art. 12 bis suprime el límite y la deducción se practica.
  definition result.descendants_birth_dates equals [|2015-06-15|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2EX07_Poblacion_3000_familia_numerosa:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Poblacion_3000_familia_numerosa:
  # 3000 habitantes no es «población inferior a 3.000»: el límite sigue vigente y no hay deducción.
  definition result.descendants_birth_dates equals [|2015-06-15|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX07_Poblacion_3001_familia_numerosa:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Poblacion_3001_familia_numerosa:
  # 3001 habitantes: fuera del art. 12 bis, el límite individual excluye la deducción.
  definition result.descendants_birth_dates equals [|2015-06-15|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3001
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX07_Poblacion_2999_sin_condiciones:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Poblacion_2999_sin_condiciones:
  # 2999 habitantes sin familia numerosa ni ascendiente con dos hijos: el art. 12 bis no aplica.
  definition result.descendants_birth_dates equals [|2015-06-15|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX07_Poblacion_2999_ascendiente_dos_hijos:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Poblacion_2999_ascendiente_dos_hijos:
  # 2999 habitantes y ascendiente con dos hijos: sin límite aunque la suma supere 55.000 en conjunta.
  definition result.descendants_birth_dates equals [|2015-06-15|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals true
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2EX07_Poblacion_2999_lista_vacia:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Poblacion_2999_lista_vacia:
  # El art. 12 bis levanta el límite, pero sin descendientes en edad escolar no hay deducción.
  definition result.descendants_birth_dates equals []
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX07_Ind_2_hijos_2_titulares:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Ind_2_hijos_2_titulares:
  # Dos hijos en individual con dos contribuyentes: 30 × 2 ÷ 2 = 30,00.
  definition result.descendants_birth_dates equals [|2015-06-15|; |2016-06-15|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2EX07_Ind_1_hijo_2_titulares:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Ind_1_hijo_2_titulares:
  # Un hijo en individual con dos contribuyentes: 30 ÷ 2 = 15,00.
  definition result.descendants_birth_dates equals [|2015-06-15|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2EX07_Joint_2_hijos_2_titulares:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Joint_2_hijos_2_titulares:
  # En conjunta no hay prorrateo: dos hijos son 60,00 aunque el llamador indique dos contribuyentes.
  definition result.descendants_birth_dates equals [|2015-06-15|; |2016-06-15|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2EX07_Ind_3_hijos_4_titulares:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Ind_3_hijos_4_titulares:
  # Tres hijos en individual con cuatro contribuyentes: 30 × 3 ÷ 4 = 22,50.
  definition result.descendants_birth_dates equals [|2015-06-15|; |2016-06-15|; |2017-06-15|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 4
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $22.50
```

```catala
#[test]
declaration scope Test_W2EX07_Ind_2_hijos_3_titulares:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Ind_2_hijos_3_titulares:
  # Dos hijos en individual con tres contribuyentes: 30 × 2 ÷ 3 = 20,00.
  definition result.descendants_birth_dates equals [|2015-06-15|; |2016-06-15|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 3
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $20.00
```

```catala
#[test]
declaration scope Test_W2EX07_Ind_1_hijo_7_titulares:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Ind_1_hijo_7_titulares:
  # Un hijo en individual con siete contribuyentes: 30 ÷ 7 = 4,2857… y un solo redondeo da 4,29.
  definition result.descendants_birth_dates equals [|2015-06-15|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 7
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $4.29
```

```catala
#[test]
declaration scope Test_W2EX07_Ind_1_hijo_0_titulares:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Ind_1_hijo_0_titulares:
  # Divisor cero: se blinda con Integer.max of (…, 1) y la deducción es la entera, 30,00.
  definition result.descendants_birth_dates equals [|2015-06-15|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 0
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2EX07_Base_negativa:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Base_negativa:
  # Base imponible general negativa: se conserva con su signo y la suma cumple el límite.
  definition result.descendants_birth_dates equals [|2015-06-15|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals -$1.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2EX07_Base_cero:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Base_cero:
  # Suma de bases en $0.00: el límite se cumple y la deducción se practica.
  definition result.descendants_birth_dates equals [|2015-06-15|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2EX07_Base_un_centimo:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction
scope Test_W2EX07_Base_un_centimo:
  # Suma de bases en $0.01: el límite se cumple y la deducción se practica.
  definition result.descendants_birth_dates equals [|2015-06-15|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```
