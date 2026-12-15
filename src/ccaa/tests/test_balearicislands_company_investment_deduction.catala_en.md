> Using BalearicIslands_company_investment_deduction

# Tests de frontera — W2-IB-13. Deducción por inversión en acciones o participaciones sociales de nuevas entidades o de reciente creación (art. 7 de las Illes Balears)

Los umbrales en dinero del art. 7.1 se prueban en `u-0.01`, `u` y `u+0.01`: el tope de 6.000 euros
del párrafo primero (`$5,999.99`, `$6,000.00` y un pendiente por encima del tope) y el de 12.000
euros del párrafo cuarto (`$11,999.99`, `$12,000.00` y otro pendiente por encima). Como los dos
importes son topes, el punto `u+0.01` no puede aparecer en la salida: lo que se fija es que un
pendiente superior al tope publica el tope. Los dos porcentajes se contrastan en su valor exacto
(30 % de 10.000 son 3.000; 50 % de 10.000 son 5.000) y en un importe con fracción de céntimo que
solo el redondeo único resuelve. La base de la deducción se prueba en `$0` y `$0.01`.

La ventana del párrafo primero —«en el ejercicio en que se materialice la inversión y en los dos
siguientes»— se fija en sus tres ejercicios y en los dos extremos que la cierran: una inversión del
mismo ejercicio, otra del segundo y otra del tercero dan derecho; una del cuarto ejercicio está
caducada y una de un ejercicio posterior a `tax_year` todavía no ha nacido.

Los importes esperados están calculados a mano desde el texto del art. 7.1, sin ejecutar el módulo.
La cadena de cada inversión es `30 % × invertido − aplicado antes` (o `50 %` en las sociedades
participadas por centros de investigación o universidades), acotada en cero por elemento; la suma se
compara con el tope agregado —12.000 euros si la lista trae alguna inversión de esa clase y 6.000 en
otro caso— en `decimal`, y hay una sola conversión a `money` al final (ADR 003 §3.d.1). Una lista
mixta nunca suma 18.000 euros: es la lectura del Manual de la AEAT congelada para esta comunidad
(D-IB-04).

Las dos clases de entrada del ticket se cubren así: `empty_and_singleton_list`, con la lista vacía y
con listas de un solo elemento en las dos ramas del porcentaje; y `negative_money`, con una cuantía
invertida negativa que deja el pendiente de ese elemento en cero sin restar a los demás sumandos
(ADR 003 §4.1). El ticket no declara `zero_divisor` —el módulo no divide por ningún dato— ni
`boundary_dates` —no recibe fechas, sino ejercicios enteros—.

## 1. Lista vacía y lista de un solo elemento

```catala
#[test]
declaration scope Test_W2IB13_Lista_Vacia:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin ninguna inversión no hay nada que deducir. La suma de una
  # lista vacía es cero, así que el suelo en `$0` de la deducción da `$0.00` sin regla aparte.
  definition result.investments equals []
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB13_Una_Inversion:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Una_Inversion:
  # Clase `empty_and_singleton_list`: una sola inversión de 10.000 euros en el ejercicio consultado,
  # sin participación de centros de investigación y sin deducción aplicada antes: 30 % de 10.000,00
  # son 3.000,00, por debajo del tope de 6.000,00.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $10,000.00 -- university_or_research_center_participated: false -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $3,000.00
```

## 2. La base de la deducción en `$0` y `$0.01`

```catala
#[test]
declaration scope Test_W2IB13_Base_Cero:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Base_Cero:
  # Cuantía invertida en `$0`: el 30 % es cero y la deducción tampoco llega al céntimo.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $0.00 -- university_or_research_center_participated: false -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB13_Base_Un_Centimo:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Base_Un_Centimo:
  # Cuantía invertida en `$0.01`: el 30 % son 0,003 euros, que la conversión única a `money` lleva a
  # `$0.00` (ADR 003 §3.d.1).
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $0.01 -- university_or_research_center_participated: false -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $0.00
```

## 3. Los dos porcentajes del art. 7.1

```catala
#[test]
declaration scope Test_W2IB13_Tipo_Treinta_Por_Ciento:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Tipo_Treinta_Por_Ciento:
  # Art. 7.1, párrafo primero, en su valor exacto: el 30 % de 2.000,00 euros son 600,00.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $2,000.00 -- university_or_research_center_participated: false -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2IB13_Tipo_Cincuenta_Por_Ciento:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Tipo_Cincuenta_Por_Ciento:
  # Art. 7.1, párrafo cuarto, en su valor exacto: el 50 % de 10.000,00 euros son 5.000,00, por debajo
  # del tope de 12.000,00 que acompaña a esa clase de inversión.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $10,000.00 -- university_or_research_center_participated: true -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2IB13_Redondeo_Treinta_Por_Ciento:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Redondeo_Treinta_Por_Ciento:
  # El 30 % de 3.333,33 euros son 999,999: la cadena se arrastra en `decimal` y la única conversión
  # a `money` redondea al céntimo, 1.000,00 (ADR 003 §3.d.1).
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $3,333.33 -- university_or_research_center_participated: false -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2IB13_Redondeo_Cincuenta_Por_Ciento:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Redondeo_Cincuenta_Por_Ciento:
  # El 50 % de 3.333,34 euros son 1.666,67 exactos: el tipo del párrafo cuarto se compone igual en
  # `decimal` y la conversión a `money` no desplaza el céntimo.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $3,333.34 -- university_or_research_center_participated: true -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $1,666.67
```

## 4. El tope de 6.000 euros por ejercicio

```catala
#[test]
declaration scope Test_W2IB13_Tope_Seis_Menos_Un_Centimo:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Tope_Seis_Menos_Un_Centimo:
  # 20.000,00 euros invertidos dan 6.000,00 de deducción; con 0,01 ya aplicado antes el pendiente es
  # 5.999,99, un céntimo por debajo del tope, y es el importe que se publica.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $20,000.00 -- university_or_research_center_participated: false -- deduction_applied_in_prior_years: $0.01 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $5,999.99
```

```catala
#[test]
declaration scope Test_W2IB13_Tope_Seis_Exacto:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Tope_Seis_Exacto:
  # Art. 7.1, párrafo primero: «El importe máximo de esta deducción es de 6.000 euros por
  # ejercicio». El 30 % de 20.000,00 euros son exactamente el tope y no lo supera.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $20,000.00 -- university_or_research_center_participated: false -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_W2IB13_Tope_Seis_Superado:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Tope_Seis_Superado:
  # Un céntimo más de pendiente que el tope: el 30 % de 20.000,01 euros son 6.000,003, así que la
  # deducción del ejercicio se queda en el tope de 6.000,00.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $20,000.01 -- university_or_research_center_participated: false -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $6,000.00
```

## 5. El tope de 12.000 euros de las sociedades participadas por centros de investigación o universidades

```catala
#[test]
declaration scope Test_W2IB13_Tope_Doce_Menos_Un_Centimo:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Tope_Doce_Menos_Un_Centimo:
  # 24.000,00 euros invertidos en una sociedad participada dan 12.000,00 al 50 %; con 0,01 aplicado
  # antes el pendiente es 11.999,99 y se publica tal cual.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $24,000.00 -- university_or_research_center_participated: true -- deduction_applied_in_prior_years: $0.01 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $11,999.99
```

```catala
#[test]
declaration scope Test_W2IB13_Tope_Doce_Exacto:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Tope_Doce_Exacto:
  # Art. 7.1, párrafo cuarto: «un importe máximo de 12.000 euros por ejercicio y por contribuyente».
  # El 50 % de 24.000,00 euros son exactamente el tope.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $24,000.00 -- university_or_research_center_participated: true -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $12,000.00
```

```catala
#[test]
declaration scope Test_W2IB13_Tope_Doce_Superado:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Tope_Doce_Superado:
  # El 50 % de 24.000,02 euros son 12.000,01, un céntimo por encima del tope: la deducción del
  # ejercicio se queda en 12.000,00.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $24,000.02 -- university_or_research_center_participated: true -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $12,000.00
```

## 6. El tope es agregado: las dos clases de inversión no suman 18.000 euros

```catala
#[test]
declaration scope Test_W2IB13_Dos_Clases_De_Inversion:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Dos_Clases_De_Inversion:
  # Lectura del Manual de la AEAT congelada en el fragmento (D-IB-04): «Este límite no es
  # independiente del límite general de 6.000 euros». 20.000,00 invertidos sin participación dan
  # 6.000,00 y 24.000,00 en una sociedad participada dan 12.000,00; la suma sería 18.000,00, pero el
  # tope agregado del contribuyente que hace las dos clases de inversión es 12.000,00.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $20,000.00 -- university_or_research_center_participated: false -- deduction_applied_in_prior_years: $0.00 };
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $24,000.00 -- university_or_research_center_participated: true -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $12,000.00
```

```catala
#[test]
declaration scope Test_W2IB13_Mezcla_Bajo_El_Tope_Doce:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Mezcla_Bajo_El_Tope_Doce:
  # Con una inversión en sociedad participada en la lista el tope del ejercicio es 12.000,00, no
  # 6.000,00: 15.000,00 euros al 30 % son 4.500,00 y 10.000,00 al 50 % son 5.000,00, y la suma de
  # 9.500,00 se publica entera porque cabe en el tope agregado.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $15,000.00 -- university_or_research_center_participated: false -- deduction_applied_in_prior_years: $0.00 };
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $10,000.00 -- university_or_research_center_participated: true -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $9,500.00
```

## 7. La ventana de tres ejercicios del párrafo primero

```catala
#[test]
declaration scope Test_W2IB13_Ventana_Tercer_Ejercicio:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Ventana_Tercer_Ejercicio:
  # «Esta deducción se aplicará en el ejercicio en que se materialice la inversión y en los dos
  # siguientes»: una inversión de 2024 se aplica por última vez en 2026, tercer ejercicio de la
  # ventana. Los 10.000,00 euros al 30 % siguen dando 3.000,00.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2024 -- invested_amount: $10,000.00 -- university_or_research_center_participated: false -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2IB13_Ventana_Cuarto_Ejercicio:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Ventana_Cuarto_Ejercicio:
  # Una inversión de 2023 llega a 2026 en el cuarto ejercicio: la ventana de tres ejercicios está
  # cerrada y el pendiente que quedara ya no se puede aplicar, así que la deducción es `$0.00`.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2023 -- invested_amount: $10,000.00 -- university_or_research_center_participated: false -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB13_Ventana_Inversion_Posterior:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Ventana_Inversion_Posterior:
  # Una inversión de 2027 en la declaración de 2026 todavía no se ha materializado: no hay derecho
  # que aplicar en el ejercicio consultado.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2027 -- invested_amount: $10,000.00 -- university_or_research_center_participated: true -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB13_Ventana_Segundo_Ejercicio_Con_Arrastre:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Ventana_Segundo_Ejercicio_Con_Arrastre:
  # Inversión de 2025 aplicada también en 2026, segundo ejercicio de la ventana: de los 3.000,00 que
  # genera el 30 % de 10.000,00 ya se aplicaron 1.000,00 en 2025 y quedan 2.000,00.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2025 -- invested_amount: $10,000.00 -- university_or_research_center_participated: false -- deduction_applied_in_prior_years: $1,000.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2IB13_Ventana_Con_Tope_Agregado:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Ventana_Con_Tope_Agregado:
  # Dos inversiones de 20.000,00 euros, una de 2024 y otra de 2026, coinciden en el ejercicio: cada
  # una aporta 6.000,00 de pendiente, la suma son 12.000,00 y el tope agregado de 6.000,00 (la lista
  # no trae ninguna inversión en sociedad participada) deja la deducción del ejercicio en 6.000,00.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2024 -- invested_amount: $20,000.00 -- university_or_research_center_participated: false -- deduction_applied_in_prior_years: $0.00 };
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $20,000.00 -- university_or_research_center_participated: false -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $6,000.00
```

## 8. El pendiente de cada inversión y su suelo en cero

```catala
#[test]
declaration scope Test_W2IB13_Deduccion_Agotada:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Deduccion_Agotada:
  # El 30 % de 10.000,00 euros son 3.000,00 y el llamador ya los aplicó antes: el pendiente es cero.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $10,000.00 -- university_or_research_center_participated: false -- deduction_applied_in_prior_years: $3,000.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB13_Deduccion_Pendiente_Un_Centimo:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Deduccion_Pendiente_Un_Centimo:
  # Aplicado todo menos un céntimo: quedan 0,01 euros de pendiente y se publican.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $10,000.00 -- university_or_research_center_participated: false -- deduction_applied_in_prior_years: $2,999.99 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2IB13_Cuantia_Invertida_Negativa:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Cuantia_Invertida_Negativa:
  # Clase `negative_money`: una cuantía invertida negativa, que está fuera del dominio del llamador,
  # deja el pendiente de ese elemento en cero por el suelo de la deducción (ADR 003 §4.1) en lugar
  # de producir una deducción negativa.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: -$1,000.00 -- university_or_research_center_participated: false -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB13_Negativo_No_Resta_A_Los_Demas_Sumandos:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Negativo_No_Resta_A_Los_Demas_Sumandos:
  # Clase `negative_money`: el suelo en cero es de cada sumando y no de la suma. La inversión de
  # -10.000,00 euros aporta cero —su 30 % sería -3.000,00— y no se descuenta de los 300,00 que
  # aporta la inversión de 1.000,00 euros: la deducción es 300,00 y no -2.700,00.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: -$10,000.00 -- university_or_research_center_participated: false -- deduction_applied_in_prior_years: $0.00 };
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $1,000.00 -- university_or_research_center_participated: false -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $300.00
```

## Fronteras completadas en la revisión de la tanda (art. 7.1, párrafos primero y cuarto)

Los dos topes del art. 7.1 estaban probados en `u - 0.01`, en `u` y en importes por encima cuyo
pendiente no llega al céntimo de más. Faltaba el punto `u + 0.01` de cada tope. El tope es un
importe legal y no se puede aseverar como resultado, así que los dos casos fijan el pendiente
previo al tope en 6.000,01 y en 12.000,01 euros y comprueban que la deducción del ejercicio queda
en el tope.

```catala
#[test]
declaration scope Test_W2IB13_Tope_Seis_Mas_Un_Centimo:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Tope_Seis_Mas_Un_Centimo:
  # Art. 7.1, párrafo primero: el 30 % de 20.000,10 euros son 6.000,03 y, descontados los 0,02 ya
  # aplicados en ejercicios anteriores, el pendiente del elemento es 6.000,01 —$6,000.01—, el punto `u + 0.01`
  # del importe máximo de 6.000 euros por ejercicio—, de modo que el tope lo deja en $6,000.00.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $20,000.10 -- university_or_research_center_participated: false -- deduction_applied_in_prior_years: $0.02 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_W2IB13_Tope_Doce_Mas_Un_Centimo:
  output result scope BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestmentDeduction
scope Test_W2IB13_Tope_Doce_Mas_Un_Centimo:
  # Art. 7.1, párrafo cuarto: el 50 % de 24.000,02 euros son 12.000,01 exactos —$12,000.01—, el punto `u + 0.01`
  # del importe máximo de 12.000 euros por ejercicio y por contribuyente de las inversiones en
  # sociedades participadas por centros de investigación o universidades, y el tope lo deja en
  # $12,000.00.
  definition result.investments equals [
    BalearicIslands_company_investment_deduction.BalearicIslandsCompanyInvestment { -- investment_year: 2026 -- invested_amount: $24,000.02 -- university_or_research_center_participated: true -- deduction_applied_in_prior_years: $0.00 }]
  definition result.tax_year equals 2026
  assertion result.company_investment_deduction = $12,000.00
```
