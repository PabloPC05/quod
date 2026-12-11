> Using Cantabria_rent_deductions
> Using Fiscal_types

# Tests de frontera — W2-CB-02. Deducción por arrendamiento de la vivienda habitual y su variante en
# municipios en riesgo de despoblamiento (arts. 2.1 y 2.11.1)

Los umbrales en dinero de los dos artículos se prueban en `u-0.01`, `u` y `u+0.01`: el 10 por 100 de
la renta de la letra b) del art. 2.1, los topes de 300 y 600 euros del art. 2.1 y los de 600 y 1.200
del art. 2.11.1, y las dos bases de la deducción en `$0` y `$0.01`. El 10 % y el 20 % del tipo, la
edad y el grado de discapacidad no son umbrales monetarios sino el tipo aplicable o el requisito de
la letra a): se fijan en su valor exacto y en los dos valores enteros que los hacen cambiar de lado
(35/36/37 años, 39/40/41 años, 64/65/66 años, `Between33And65`/`AtLeast65`).

Los importes esperados están calculados a mano desde el texto del art. 2.1 y del art. 2.11.1, sin
ejecutar el módulo. La cadena es `min(10 % × cantidad satisfecha; 300 o 600)` en el art. 2.1 y
`min(20 % × cantidad satisfecha; 600 o 1.200)` en el art. 2.11.1, con una sola conversión a `money`
y el resultado acotado en `$0` (ADR 003 §3.d.1 y §4.1).

Las dos clases de entrada del ticket se cubren así: `negative_money`, con cantidades satisfechas
negativas que dejan la deducción en `$0` (ADR 003 §4.1 y §4.4), incluido el caso en que el producto
es negativo y solo el suelo lo evita; y `boundary_dates`, con nacimientos el 31 de diciembre —el
aniversario cae en la propia fecha de devengo— y el 29 de febrero de un año bisiesto, además de la
fecha de devengo del 31 de diciembre de 2026.

## Artículo 2.1. Deducción por arrendamiento de vivienda habitual

```catala
#[test]
declaration scope Test_W2CB02_1_Base_Cero:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Base_Cero:
  definition result.rent_amounts_paid equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $0
  # Base de la deducción en `$0`: el 10 % es 0 y el alquiler no excede de nada; la deducción no llega al céntimo.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Base_Un_Centimo:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Base_Un_Centimo:
  definition result.rent_amounts_paid equals $0.01
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $0
  # `$0.01` de alquiler con renta `$0`: la letra b) se cumple porque supera el 10 % de la renta, pero el 10 % de 0,01 son 0,001 euros, que la conversión única a `money` redondea a 0,00 (ADR 003 §3.d.1).
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Umbral_Diez_Por_Ciento_Menos_Un_Centimo:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Umbral_Diez_Por_Ciento_Menos_Un_Centimo:
  definition result.rent_amounts_paid equals $999.99
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $10,000
  # Renta de 10.000 euros: el 10 % son 1.000. Con 999,99 euros de alquiler la letra b) no se cumple y no hay deducción.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Umbral_Diez_Por_Ciento_Exacto:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Umbral_Diez_Por_Ciento_Exacto:
  definition result.rent_amounts_paid equals $1,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $10,000
  # Alquiler igual al 10 % de la renta: la letra b) pide que lo «exceda», desigualdad estricta, así que el valor exacto no da derecho.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Umbral_Diez_Por_Ciento_Mas_Un_Centimo:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Umbral_Diez_Por_Ciento_Mas_Un_Centimo:
  definition result.rent_amounts_paid equals $1,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $10,000
  # Un céntimo por encima del 10 % de la renta abre la letra b): 10 % de 1.000,01 son 100,001 euros, que la conversión única a `money` lleva a 100,00.
  assertion result.primary_residence_rent_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Tipo_Diez_Por_Ciento:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Tipo_Diez_Por_Ciento:
  definition result.rent_amounts_paid equals $1,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # Tipo del art. 2.1, párrafo primero en su valor exacto: 10 % de 1.000 euros son 100,00, por debajo del tope de 300.
  assertion result.primary_residence_rent_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Tope_Individual_Menos_Un_Centimo:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Tope_Individual_Menos_Un_Centimo:
  definition result.rent_amounts_paid equals $2,999.90
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # 10 % de 2.999,90 son 299,99: un céntimo por debajo del tope de 300 euros de la tributación individual.
  assertion result.primary_residence_rent_deduction = $299.99
```
```catala
#[test]
declaration scope Test_W2CB02_1_Tope_Individual_Exacto:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Tope_Individual_Exacto:
  definition result.rent_amounts_paid equals $3,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # 10 % de 3.000 son exactamente el tope de 300 euros, que se aplica sin quedar por debajo.
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Tope_Individual_Mas_Un_Centimo:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Tope_Individual_Mas_Un_Centimo:
  definition result.rent_amounts_paid equals $3,000.10
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # 10 % de 3.000,10 son 300,01: el tope de 300 euros de la tributación individual corta el exceso.
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Tope_Individual_Producto_Muy_Por_Encima:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Tope_Individual_Producto_Muy_Por_Encima:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # 10 % de 6.000 son 600 euros: el tope individual deja la deducción en 300 y no en el importe del producto.
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Tope_Conjunto_Menos_Un_Centimo:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Tope_Conjunto_Menos_Un_Centimo:
  definition result.rent_amounts_paid equals $5,999.90
  definition result.filing_mode equals Joint
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # En tributación conjunta el tope es de 600 euros (art. 2.1, párrafo segundo): 10 % de 5.999,90 son 599,99, un céntimo por debajo.
  assertion result.primary_residence_rent_deduction = $599.99
```
```catala
#[test]
declaration scope Test_W2CB02_1_Tope_Conjunto_Exacto:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Tope_Conjunto_Exacto:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Joint
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # 10 % de 6.000 son exactamente el tope de 600 euros de la declaración conjunta.
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Tope_Conjunto_Mas_Un_Centimo:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Tope_Conjunto_Mas_Un_Centimo:
  definition result.rent_amounts_paid equals $6,000.10
  definition result.filing_mode equals Joint
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # 10 % de 6.000,10 son 600,01 y el tope conjunto de 600 euros corta el exceso.
  assertion result.primary_residence_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Edad_Treinta_Y_Cinco:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Edad_Treinta_Y_Cinco:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # 35 años cumplidos a la fecha de devengo: «menos de treinta y seis años» se cumple y la deducción llega al tope de 300 euros.
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Edad_Treinta_Y_Seis:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Edad_Treinta_Y_Seis:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # 36 años: la letra a) pide «menos de treinta y seis» y con cero hijos no hay otra alternativa que la ampare.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Edad_Treinta_Y_Siete:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Edad_Treinta_Y_Siete:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1989-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # 37 años sin hijos y sin discapacidad: ninguna de las tres alternativas de la letra a) se cumple.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Edad_Treinta_Y_Nueve_Dos_Hijos:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Edad_Treinta_Y_Nueve_Dos_Hijos:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1987-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 2
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # Segunda alternativa de la letra a) en su valor inmediatamente inferior al umbral: 39 años y dos hijos en el mínimo familiar dan derecho.
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Edad_Cuarenta_Dos_Hijos:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Edad_Cuarenta_Dos_Hijos:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 2
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # 40 años: la alternativa de la letra a) pide «menos de cuarenta años» y el valor exacto la deja fuera.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Edad_Cuarenta_Y_Uno_Dos_Hijos:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Edad_Cuarenta_Y_Uno_Dos_Hijos:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1985-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 2
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # 41 años con dos hijos: por encima del umbral de los cuarenta y sin llegar a los sesenta y cinco.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Edad_Treinta_Y_Nueve_Un_Hijo:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Edad_Treinta_Y_Nueve_Un_Hijo:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1987-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 1
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # 39 años pero un solo hijo: la letra a) exige «dos o más hijos incluidos en su mínimo familiar».
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Edad_Sesenta_Y_Cuatro:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Edad_Sesenta_Y_Cuatro:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1962-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # 64 años: la tercera alternativa pide «sesenta y cinco o más años».
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Edad_Sesenta_Y_Cinco:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Edad_Sesenta_Y_Cinco:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1961-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # 65 años en su valor exacto: «o más» es `>=` y da derecho a la deducción.
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Edad_Sesenta_Y_Seis:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Edad_Sesenta_Y_Seis:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1960-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # 66 años: por encima del umbral de los sesenta y cinco.
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Discapacidad_Sesenta_Y_Cinco_Grado:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Discapacidad_Sesenta_Y_Cinco_Grado:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1989-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals AtLeast65
  definition result.taxpayer_income equals $5,000
  # 37 años con un grado de discapacidad de al menos el 65 %: el último inciso de la letra a) exonera del requisito de edad.
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Discapacidad_Entre_Treinta_Y_Tres_Y_Sesenta_Y_Cinco:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Discapacidad_Entre_Treinta_Y_Tres_Y_Sesenta_Y_Cinco:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1989-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals Between33And65
  definition result.taxpayer_income equals $5,000
  # Un grado entre el 33 % y el 65 % no alcanza el «igual o superior al 65 %» del último inciso y no exonera.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Discapacidad_Ninguna:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Discapacidad_Ninguna:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1989-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # Sin discapacidad acreditada, a los 37 años no hay exoneración ni alternativa de edad.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Nacimiento_Aniversario_Treinta_Y_Cinco:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Nacimiento_Aniversario_Treinta_Y_Cinco:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1991-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # Nacido el 31 de diciembre: el aniversario cae en la propia fecha de devengo y la edad cumplida es 35, no 34 (ADR 001 y ADR 003 §1.3).
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Nacimiento_Aniversario_Treinta_Y_Seis:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Nacimiento_Aniversario_Treinta_Y_Seis:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # El mismo día del devengo cumple 36 años: el aniversario cuenta y la letra a) deja de amparar la deducción.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Nacimiento_Veintinueve_De_Febrero:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Nacimiento_Veintinueve_De_Febrero:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # Nacido el 29 de febrero: en 2026, año no bisiesto, el aniversario se recorta al 28 de febrero y la edad cumplida a 31 de diciembre es 34.
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Nacimiento_Aniversario_Sesenta_Y_Cinco:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Nacimiento_Aniversario_Sesenta_Y_Cinco:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # Cumple 65 años exactamente el día del devengo: la tercera alternativa se cumple en su fecha límite.
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Importe_Satisfecho_Negativo:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Importe_Satisfecho_Negativo:
  definition result.rent_amounts_paid equals -$1,000
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals $5,000
  # Un importe satisfecho negativo es un dato fuera de dominio del llamador (ADR 003 §4.4): no supera el 10 % de una renta positiva y la deducción queda en 0,00.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB02_1_Importe_Satisfecho_Negativo_Suelo:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_W2CB02_1_Importe_Satisfecho_Negativo_Suelo:
  definition result.rent_amounts_paid equals -$500
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.disability_level equals None
  definition result.taxpayer_income equals -$10,000
  # Con las dos entradas negativas la letra b) se cumple mecánicamente y el producto es negativo: el suelo en `$0` del ADR 003 §4.1 impide una deducción negativa.
  assertion result.primary_residence_rent_deduction = $0.00
```
## Artículo 2.11.1. Deducción por arrendamiento en municipios afectados por riesgo de despoblamiento

```catala
#[test]
declaration scope Test_W2CB02_2_Base_Cero:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_W2CB02_2_Base_Cero:
  definition result.rent_amounts_paid equals $0
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals true
  # Base en `$0`: el 20 % es 0 y la deducción no llega al céntimo.
  assertion result.depopulation_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB02_2_Base_Un_Centimo:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_W2CB02_2_Base_Un_Centimo:
  definition result.rent_amounts_paid equals $0.01
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals true
  # `$0.01` de alquiler: el 20 % son 0,002 euros, que la conversión única a `money` redondea a 0,00 (ADR 003 §3.d.1).
  assertion result.depopulation_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB02_2_Vivienda_Fuera_De_Municipio_Con_Riesgo:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_W2CB02_2_Vivienda_Fuera_De_Municipio_Con_Riesgo:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals false
  # La vivienda no está en un municipio afectado por riesgo de despoblamiento: el supuesto del art. 2.11.1 no concurre y no hay deducción.
  assertion result.depopulation_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB02_2_Tipo_Veinte_Por_Ciento:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_W2CB02_2_Tipo_Veinte_Por_Ciento:
  definition result.rent_amounts_paid equals $1,000
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals true
  # Tipo del art. 2.11.1 en su valor exacto: 20 % de 1.000 euros son 200,00, por debajo del tope de 600.
  assertion result.depopulation_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2CB02_2_Tope_Individual_Menos_Un_Centimo:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_W2CB02_2_Tope_Individual_Menos_Un_Centimo:
  definition result.rent_amounts_paid equals $2,999.95
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals true
  # 20 % de 2.999,95 son 599,99: un céntimo por debajo del tope de 600 euros de la tributación individual.
  assertion result.depopulation_rent_deduction = $599.99
```
```catala
#[test]
declaration scope Test_W2CB02_2_Tope_Individual_Exacto:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_W2CB02_2_Tope_Individual_Exacto:
  definition result.rent_amounts_paid equals $3,000
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals true
  # 20 % de 3.000 son exactamente el tope de 600 euros del art. 2.11.1 en tributación individual.
  assertion result.depopulation_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_W2CB02_2_Tope_Individual_Mas_Un_Centimo:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_W2CB02_2_Tope_Individual_Mas_Un_Centimo:
  definition result.rent_amounts_paid equals $3,000.05
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals true
  # 20 % de 3.000,05 son 600,01: el tope individual corta el céntimo de exceso.
  assertion result.depopulation_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_W2CB02_2_Tope_Individual_Producto_Muy_Por_Encima:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_W2CB02_2_Tope_Individual_Producto_Muy_Por_Encima:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals true
  # 20 % de 6.000 son 1.200 euros, el doble del tope individual: la deducción se queda en 600.
  assertion result.depopulation_rent_deduction = $600.00
```
```catala
#[test]
declaration scope Test_W2CB02_2_Tope_Conjunto_Menos_Un_Centimo:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_W2CB02_2_Tope_Conjunto_Menos_Un_Centimo:
  definition result.rent_amounts_paid equals $5,999.95
  definition result.filing_mode equals Joint
  definition result.dwelling_in_depopulation_municipality equals true
  # En tributación conjunta el tope es de 1.200 euros: 20 % de 5.999,95 son 1.199,99, un céntimo por debajo.
  assertion result.depopulation_rent_deduction = $1,199.99
```
```catala
#[test]
declaration scope Test_W2CB02_2_Tope_Conjunto_Exacto:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_W2CB02_2_Tope_Conjunto_Exacto:
  definition result.rent_amounts_paid equals $6,000
  definition result.filing_mode equals Joint
  definition result.dwelling_in_depopulation_municipality equals true
  # 20 % de 6.000 son exactamente el tope de 1.200 euros de la declaración conjunta.
  assertion result.depopulation_rent_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_W2CB02_2_Tope_Conjunto_Mas_Un_Centimo:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_W2CB02_2_Tope_Conjunto_Mas_Un_Centimo:
  definition result.rent_amounts_paid equals $6,000.05
  definition result.filing_mode equals Joint
  definition result.dwelling_in_depopulation_municipality equals true
  # 20 % de 6.000,05 son 1.200,01 y el tope conjunto corta el exceso.
  assertion result.depopulation_rent_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_W2CB02_2_Importe_Satisfecho_Negativo:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_W2CB02_2_Importe_Satisfecho_Negativo:
  definition result.rent_amounts_paid equals -$1,000
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals true
  # Un importe satisfecho negativo deja la deducción en 0,00 por el suelo del ADR 003 §4.1, sin devolver un importe negativo.
  assertion result.depopulation_rent_deduction = $0.00
```
