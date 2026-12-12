> Using Bizkaia_family_unit

# Tests (Coder) — W2-BI-14 Unidad familiar, tributación conjunta y reducción por tributación conjunta (arts. 73, 98 y 99)

Los seis umbrales del ticket se prueban en `u - 0,01`, `u` y `u + 0,01`. Los dos que el texto usa
como comparación se prueban sobre la entrada que comparan: los 235 euros al mes por descendiente de
la letra D del art. 98.1, con 234,99, 235,00 y 235,01, porque el precepto dice «igual o inferior a
235 euros» y la frontera es `<=`. Los otros cuatro —4.896,00 euros del art. 73, 35.000,00 de la letra
d) del art. 99.2 y 1.530,00 y 1.955,00 de la letra e)— son cuantías legales que el módulo devuelve,
no valores que compare, así que se prueban por su valor exacto y por los dos céntimos que las
rodean: el resultado es la cifra del texto y por tanto queda estrictamente entre `u - 0,01` y
`u + 0,01`, de modo que no puede confundirse con el céntimo vecino. La cifra de 36.000,00 euros de
la letra e) recibe el mismo tratamiento. El `$0` se prueba en `$0.00` y en `$0.01`.

Las clases de entrada del ticket se cubren así: `boundary_dates` con las fechas de situación
`|2026-12-31|`, `|2026-06-30|` y `|2028-02-29|` en el art. 98.3, que es donde el cómputo de la
situación existente a 31 de diciembre se rompe; `negative_money` con una anualidad por alimentos
negativa —que sigue cumpliendo el umbral sin recortarse (ADR 003 §4.1)— y con una base imponible
negativa en el `scope` de los límites, que no altera ninguna de las tres cifras.

Los importes esperados están calculados a mano desde los arts. 73, 98.1, 98.2 y 99.2 y desde el
art. 87.2 y 87.4 al que la letra e) remite, sin ejecutar el módulo.

## Artículo 73 — reducción por tributación conjunta

```catala
#[test]
declaration scope Test_W2BI14_Art73_Sin_Opcion_Conyuges:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_W2BI14_Art73_Sin_Opcion_Conyuges:
  # Sin opción por la tributación conjunta no hay reducción del art. 73, aunque la modalidad de la
  # unidad familiar sea la de la letra A) del art. 98.1. Es el `$0` por su valor exacto.
  definition result.joint_filing_elected equals false
  definition result.family_unit_modality equals MarriedOrRegisteredPartner
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $0.00
  definition result.exclusive_custody equals false
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.joint_filing_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI14_Art73_Sin_Opcion_Anualidad_De_Un_Centimo:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_W2BI14_Art73_Sin_Opcion_Anualidad_De_Un_Centimo:
  # El otro lado del `$0`: una anualidad de 0,01 euros tampoco devenga la reducción si no se ha
  # optado por la tributación conjunta, y la modalidad tampoco la crea.
  definition result.joint_filing_elected equals false
  definition result.family_unit_modality equals SingleParent
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $0.01
  definition result.exclusive_custody equals false
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.joint_filing_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI14_Art73_Con_Opcion_Conyuges:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_W2BI14_Art73_Con_Opcion_Conyuges:
  # Art. 73: «la base imponible general se reducirá en el importe de 4.896 euros anuales por
  # declaración». La reducción es la cifra legal exacta: queda estrictamente por encima de 4.895,99
  # y por debajo de 4.896,01, de modo que no se confunde con el céntimo vecino.
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals MarriedOrRegisteredPartner
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $0.00
  definition result.exclusive_custody equals false
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.joint_filing_reduction = $4,896.00
  assertion result.joint_filing_reduction > $4,895.99
  assertion result.joint_filing_reduction < $4,896.01
```

```catala
#[test]
declaration scope Test_W2BI14_Art73_Con_Opcion_Una_Sola_Persona_Progenitora:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_W2BI14_Art73_Con_Opcion_Una_Sola_Persona_Progenitora:
  # Art. 73 y art. 99.2, párrafo primero: la cuantía es la misma «por declaración» con la modalidad
  # monoparental de la letra B) del art. 98.1, porque los importes no se elevan ni se multiplican en
  # función del número de miembros de la unidad familiar.
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals SingleParent
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $0.01
  definition result.exclusive_custody equals false
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.joint_filing_reduction = $4,896.00
```

```catala
#[test]
declaration scope Test_W2BI14_Art73_Situacion_A_Mitad_De_Anio:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_W2BI14_Art73_Situacion_A_Mitad_De_Anio:
  # Art. 98.3: la determinación de los miembros se hace a la situación existente a 31 de diciembre y
  # el párrafo segundo de ese apartado niega la reducción proporcional de la reducción por
  # tributación conjunta. Un fin de mes distinto del de devengo no prorratea los 4.896 euros.
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals MarriedOrRegisteredPartner
  definition result.declaration_date equals |2026-06-30|
  definition result.monthly_alimony_per_descendant equals $0.00
  definition result.exclusive_custody equals false
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.joint_filing_reduction = $4,896.00
```

## Artículo 98.1.D — umbral de 235 euros al mes por descendiente

```catala
#[test]
declaration scope Test_W2BI14_Art98_1_D_Custodia_Exclusiva_U_Menos:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_W2BI14_Art98_1_D_Custodia_Exclusiva_U_Menos:
  # u-0.01: con 234,99 euros al mes por descendiente la anualidad «es igual o inferior a 235 euros»
  # y la custodia exclusiva acredita el mantenimiento económico exclusivo, de modo que la unidad de
  # la letra D) del art. 98.1 queda cerrada y nadie forma parte de dos unidades (art. 98.2).
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals EconomicallyDependentChildren
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $234.99
  definition result.exclusive_custody equals true
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.member_of_a_single_family_unit = true
```

```catala
#[test]
declaration scope Test_W2BI14_Art98_1_D_Custodia_Exclusiva_U:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_W2BI14_Art98_1_D_Custodia_Exclusiva_U:
  # u: el texto dice «igual o inferior a 235 euros al mes», así que 235,00 euros exactos sí cumplen
  # el umbral (ADR 003 §1.1) y el mantenimiento exclusivo queda acreditado en la custodia exclusiva.
  definition result.joint_filing_elected equals false
  definition result.family_unit_modality equals EconomicallyDependentChildren
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $235.00
  definition result.exclusive_custody equals true
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.member_of_a_single_family_unit = true
```

```catala
#[test]
declaration scope Test_W2BI14_Art98_1_D_Custodia_Exclusiva_U_Mas:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_W2BI14_Art98_1_D_Custodia_Exclusiva_U_Mas:
  # u+0.01: con 235,01 euros al mes por descendiente el umbral del párrafo cuarto no se cumple y,
  # sin la acreditación del llamador, la letra D) del art. 98.1 no cierra la unidad: los
  # descendientes conservan el vínculo económico con la otra rama (art. 98.2).
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals EconomicallyDependentChildren
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $235.01
  definition result.exclusive_custody equals true
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.member_of_a_single_family_unit = false
  assertion result.joint_filing_reduction = $4,896.00
```

```catala
#[test]
declaration scope Test_W2BI14_Art98_1_D_Mantenimiento_Acreditado_Por_Encima_Del_Umbral:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_W2BI14_Art98_1_D_Mantenimiento_Acreditado_Por_Encima_Del_Umbral:
  # Art. 98.1.D, párrafos quinto y sexto: la demanda judicial por impago, la declaración jurada y el
  # incumplimiento en la custodia compartida son medios de prueba alternativos al umbral, así que la
  # acreditación del llamador cierra la unidad aunque la anualidad supere los 235 euros al mes.
  definition result.joint_filing_elected equals false
  definition result.family_unit_modality equals EconomicallyDependentChildren
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $235.01
  definition result.exclusive_custody equals false
  definition result.maintenance_borne_exclusively_by_one_parent equals true
  assertion result.member_of_a_single_family_unit = true
```

```catala
#[test]
declaration scope Test_W2BI14_Art98_1_D_Sin_Custodia_Exclusiva_Ni_Acreditacion:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_W2BI14_Art98_1_D_Sin_Custodia_Exclusiva_Ni_Acreditacion:
  # El umbral del párrafo cuarto solo se aplica «en los supuestos de custodia exclusiva»: con un
  # céntimo de anualidad pero sin custodia exclusiva y sin acreditación, la unidad de la letra D) no
  # queda cerrada.
  definition result.joint_filing_elected equals false
  definition result.family_unit_modality equals EconomicallyDependentChildren
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $0.01
  definition result.exclusive_custody equals false
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.member_of_a_single_family_unit = false
```

```catala
#[test]
declaration scope Test_W2BI14_Art98_1_D_Custodia_Exclusiva_Sin_Anualidad:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_W2BI14_Art98_1_D_Custodia_Exclusiva_Sin_Anualidad:
  # Frontera inferior del importe: cero euros de anualidad es «inferior a 235 euros al mes» con el
  # margen entero, de modo que la custodia exclusiva acredita el mantenimiento sin anualidad alguna.
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals EconomicallyDependentChildren
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $0.00
  definition result.exclusive_custody equals true
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.member_of_a_single_family_unit = true
  assertion result.joint_filing_reduction = $4,896.00
```

```catala
#[test]
declaration scope Test_W2BI14_Art98_1_D_Anualidad_Negativa:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_W2BI14_Art98_1_D_Anualidad_Negativa:
  # Clase `negative_money`: la comparación con el umbral no recorta el signo del importe (ADR 003
  # §4.1), de modo que una anualidad negativa fuera de contrato sigue siendo inferior a 235 euros al
  # mes y la custodia exclusiva acredita el mantenimiento exclusivo.
  definition result.joint_filing_elected equals false
  definition result.family_unit_modality equals EconomicallyDependentChildren
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals -$1,000.00
  definition result.exclusive_custody equals true
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.member_of_a_single_family_unit = true
```

## Artículo 98.1 — modalidades A, B y C

```catala
#[test]
declaration scope Test_W2BI14_Art98_1_A_Conyuges:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_W2BI14_Art98_1_A_Conyuges:
  # Art. 98.1.A: la modalidad de los cónyuges o miembros de la pareja de hecho es una unidad familiar
  # por sí misma, sin dependencia económica que acreditar: una anualidad muy por encima del umbral no
  # la deshace.
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals MarriedOrRegisteredPartner
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $235.01
  definition result.exclusive_custody equals false
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.member_of_a_single_family_unit = true
  assertion result.joint_filing_reduction = $4,896.00
```

```catala
#[test]
declaration scope Test_W2BI14_Art98_1_B_Monoparental:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_W2BI14_Art98_1_B_Monoparental:
  # Art. 98.1.B: la unidad de una sola persona progenitora, adoptante o acogedora con las personas de
  # las letras a), b) y c) de la letra A) es una unidad familiar cerrada sin umbral de anualidades.
  definition result.joint_filing_elected equals false
  definition result.family_unit_modality equals SingleParent
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $0.00
  definition result.exclusive_custody equals true
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.member_of_a_single_family_unit = true
```

```catala
#[test]
declaration scope Test_W2BI14_Art98_1_C_Custodia_Atribuida_Por_Violencia:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_W2BI14_Art98_1_C_Custodia_Atribuida_Por_Violencia:
  # Art. 98.1.C: «no se tendrá en cuenta la dependencia económica a que se refiere la letra D)
  # siguiente», así que la anualidad de 235,01 euros —por encima del umbral— no impide que la
  # unidad de la custodia atribuida por violencia doméstica o de género quede cerrada.
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals ExclusiveCustodyAttributedByGenderViolence
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $235.01
  definition result.exclusive_custody equals true
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.member_of_a_single_family_unit = true
  assertion result.joint_filing_reduction = $4,896.00
```

```catala
#[test]
declaration scope Test_W2BI14_Art98_3_Situacion_En_Anio_Bisiesto:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_W2BI14_Art98_3_Situacion_En_Anio_Bisiesto:
  # Art. 98.3: la situación se determina a 31 de diciembre, pero el 29 de febrero de un año bisiesto
  # es la otra fecha de fin de mes donde se rompe el cómputo de la situación; con custodia exclusiva
  # y 234,99 euros al mes la unidad de la letra D) sigue cerrada.
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals EconomicallyDependentChildren
  definition result.declaration_date equals |2028-02-29|
  definition result.monthly_alimony_per_descendant equals $234.99
  definition result.exclusive_custody equals true
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.member_of_a_single_family_unit = true
  assertion result.joint_filing_reduction = $4,896.00
```

## Artículo 99.2.d — límite de 35.000 euros de la deducción por edad

```catala
#[test]
declaration scope Test_W2BI14_Art99_2_D_U_Menos:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits
scope Test_W2BI14_Art99_2_D_U_Menos:
  # u-0.01: con una base imponible de 34.999,99 euros el límite de la letra d) del art. 99.2 sigue
  # siendo el de la declaración individual, 35.000,00 euros exactos: la letra d) no figura entre los
  # límites que la letra e) duplica.
  definition result.joint_filing_elected equals true
  definition result.taxpayer_age equals 40
  definition result.tax_base equals $34,999.99
  assertion result.age_deduction_income_limit = $35,000.00
  assertion result.age_deduction_income_limit > $34,999.99
  assertion result.age_deduction_income_limit < $35,000.01
```

```catala
#[test]
declaration scope Test_W2BI14_Art99_2_D_U:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits
scope Test_W2BI14_Art99_2_D_U:
  # u: con una base imponible de exactamente 35.000,00 euros el límite del art. 99.2.d sigue siendo
  # el mismo, porque el límite es una cifra del texto y no una función de la base.
  definition result.joint_filing_elected equals false
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $35,000.00
  assertion result.age_deduction_income_limit = $35,000.00
```

```catala
#[test]
declaration scope Test_W2BI14_Art99_2_D_U_Mas:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits
scope Test_W2BI14_Art99_2_D_U_Mas:
  # u+0.01: 35.000,01 euros de base imponible tampoco elevan el límite, que sigue siendo el de la
  # declaración individual y no se multiplica por el número de miembros (art. 99.2, párrafo primero).
  definition result.joint_filing_elected equals true
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $35,000.01
  assertion result.age_deduction_income_limit = $35,000.00
  assertion result.age_deduction_income_limit < $35,000.01
```

```catala
#[test]
declaration scope Test_W2BI14_Art99_2_D_Base_Negativa:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits
scope Test_W2BI14_Art99_2_D_Base_Negativa:
  # Clase `negative_money`: una base imponible negativa fuera de contrato deja las tres cifras del
  # art. 99.2 intactas, porque ninguna de ellas se calcula sobre la base.
  definition result.joint_filing_elected equals true
  definition result.taxpayer_age equals 40
  definition result.tax_base equals -$1,000.00
  assertion result.age_deduction_income_limit = $35,000.00
  assertion result.housing_acquisition_annual_limit = $3,060.00
  assertion result.housing_acquisition_lifetime_limit = $36,000.00
```

```catala
#[test]
declaration scope Test_W2BI14_Art99_2_Base_Cero:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits
scope Test_W2BI14_Art99_2_Base_Cero:
  # Frontera inferior del importe: una base imponible de 0,00 euros no altera el límite de la letra
  # d) ni los de la letra e).
  definition result.joint_filing_elected equals false
  definition result.taxpayer_age equals 40
  definition result.tax_base equals $0.00
  assertion result.age_deduction_income_limit = $35,000.00
  assertion result.housing_acquisition_annual_limit = $1,530.00
```

```catala
#[test]
declaration scope Test_W2BI14_Art99_2_Base_Un_Centimo:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits
scope Test_W2BI14_Art99_2_Base_Un_Centimo:
  # El otro lado de la frontera del `$0`: 0,01 euros de base imponible tampoco mueven los límites.
  definition result.joint_filing_elected equals false
  definition result.taxpayer_age equals 40
  definition result.tax_base equals $0.01
  assertion result.age_deduction_income_limit = $35,000.00
  assertion result.housing_acquisition_annual_limit = $1,530.00
```

## Artículo 99.2.e — límites de 1.530 y 1.955 euros, y la cifra de 36.000

```catala
#[test]
declaration scope Test_W2BI14_Art99_2_E_Anual_Individual_General:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits
scope Test_W2BI14_Art99_2_E_Anual_Individual_General:
  # u-0.01 y u+0.01 del límite anual del art. 87.2: en la declaración individual de un contribuyente
  # de 40 años la deducción máxima anual son 1.530,00 euros exactos, de modo que queda entre
  # 1.529,99 y 1.530,01.
  definition result.joint_filing_elected equals false
  definition result.taxpayer_age equals 40
  definition result.tax_base equals $20,000.00
  assertion result.housing_acquisition_annual_limit = $1,530.00
  assertion result.housing_acquisition_annual_limit > $1,529.99
  assertion result.housing_acquisition_annual_limit < $1,530.01
```

```catala
#[test]
declaration scope Test_W2BI14_Art99_2_E_Anual_Individual_Menor_De_36:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits
scope Test_W2BI14_Art99_2_E_Anual_Individual_Menor_De_36:
  # Art. 87.4.b): el contribuyente con «una edad inferior a 36 años» tiene un límite anual de
  # 1.955,00 euros, que queda entre 1.954,99 y 1.955,01.
  definition result.joint_filing_elected equals false
  definition result.taxpayer_age equals 35
  definition result.tax_base equals $20,000.00
  assertion result.housing_acquisition_annual_limit = $1,955.00
  assertion result.housing_acquisition_annual_limit > $1,954.99
  assertion result.housing_acquisition_annual_limit < $1,955.01
```

```catala
#[test]
declaration scope Test_W2BI14_Art99_2_E_Anual_Individual_36_Anios:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits
scope Test_W2BI14_Art99_2_E_Anual_Individual_36_Anios:
  # Frontera de edad de la letra e) con el art. 87.4: «inferior a 36 años» es `<` (ADR 003 §1.1), de
  # modo que con 36 años cumplidos ya se aplica el límite general de 1.530,00 euros.
  definition result.joint_filing_elected equals false
  definition result.taxpayer_age equals 36
  definition result.tax_base equals $20,000.00
  assertion result.housing_acquisition_annual_limit = $1,530.00
```

```catala
#[test]
declaration scope Test_W2BI14_Art99_2_E_Anual_Conjunta_General:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits
scope Test_W2BI14_Art99_2_E_Anual_Conjunta_General:
  # Art. 99.2.e, último inciso: en la declaración conjunta de una unidad familiar del art. 98.1 el
  # límite anual del art. 87.2 se duplica, 2 × 1.530,00 = 3.060,00 euros.
  definition result.joint_filing_elected equals true
  definition result.taxpayer_age equals 40
  definition result.tax_base equals $20,000.00
  assertion result.housing_acquisition_annual_limit = $3,060.00
```

```catala
#[test]
declaration scope Test_W2BI14_Art99_2_E_Anual_Conjunta_Menor_De_36:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits
scope Test_W2BI14_Art99_2_E_Anual_Conjunta_Menor_De_36:
  # Art. 99.2.e sobre el límite del art. 87.4.b): con declaración conjunta y edad inferior a 36 años
  # la duplicación alcanza al límite especial, 2 × 1.955,00 = 3.910,00 euros.
  definition result.joint_filing_elected equals true
  definition result.taxpayer_age equals 35
  definition result.tax_base equals $20,000.00
  assertion result.housing_acquisition_annual_limit = $3,910.00
```

```catala
#[test]
declaration scope Test_W2BI14_Art99_2_E_Anual_Conjunta_36_Anios:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits
scope Test_W2BI14_Art99_2_E_Anual_Conjunta_36_Anios:
  # Con declaración conjunta y 36 años cumplidos ya no hay especialidad por edad: el límite duplicado
  # es el del art. 87.2, 3.060,00 euros, y no el de 3.910,00.
  definition result.joint_filing_elected equals true
  definition result.taxpayer_age equals 36
  definition result.tax_base equals $20,000.00
  assertion result.housing_acquisition_annual_limit = $3,060.00
```

```catala
#[test]
declaration scope Test_W2BI14_Art99_2_E_Global_Individual:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits
scope Test_W2BI14_Art99_2_E_Global_Individual:
  # Art. 99.2.e, primera frase: «La cifra de 36.000 euros a que se refiere el apartado 3 del artículo
  # 87 ... se aplicará individualmente por cada contribuyente». En la declaración individual el
  # límite global es 36.000,00 euros exactos, entre 35.999,99 y 36.000,01.
  definition result.joint_filing_elected equals false
  definition result.taxpayer_age equals 40
  definition result.tax_base equals $20,000.00
  assertion result.housing_acquisition_lifetime_limit = $36,000.00
  assertion result.housing_acquisition_lifetime_limit > $35,999.99
  assertion result.housing_acquisition_lifetime_limit < $36,000.01
```

```catala
#[test]
declaration scope Test_W2BI14_Art99_2_E_Global_Conjunta:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits
scope Test_W2BI14_Art99_2_E_Global_Conjunta:
  # El último inciso del art. 99.2.e duplica «la deducción máxima anual a que se refieren los
  # apartados 2 y 4 del artículo 87», no la cifra de su apartado 3: en la declaración conjunta el
  # límite global por contribuyente sigue siendo 36.000,00 euros y no 72.000,00.
  definition result.joint_filing_elected equals true
  definition result.taxpayer_age equals 35
  definition result.tax_base equals $20,000.00
  assertion result.housing_acquisition_lifetime_limit = $36,000.00
  assertion result.housing_acquisition_lifetime_limit > $35,999.99
  assertion result.housing_acquisition_lifetime_limit < $36,000.01
```
