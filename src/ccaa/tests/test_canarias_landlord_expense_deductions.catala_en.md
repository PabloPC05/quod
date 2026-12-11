> Using Canarias_landlord_expense_deductions
> Using Fiscal_types

# Tests (Coder) — W2-CA-09. Deducciones del arrendador: adecuación del inmueble arrendado (art. 15 ter) y primas de seguros de impago (art. 15 quater)

Los cuatro umbrales del ticket se prueban en sus tres puntos de frontera (`u - 0,01`, `u`, `u + 0,01`):

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `$150.00` (por inmueble) | art. 15 ter.3 | tope del importe de cada inmueble del art. 15 ter | 149,99 € con 1.499,90 € de gastos; 150,00 € con 1.500,00 €; 150,00 € con 1.500,10 €, porque el tope absorbe los 150,01 del producto |
| `$150.00` (anual) | art. 15 quater | tope del importe del art. 15 quater | 149,99 € con 199,99 € de primas; 150,00 € con 200,00 €; 150,00 € con 200,01 €, porque el tope absorbe los 150,01 del producto |
| `$800.00` | art. 15 quater.e) | importe mensual del arrendamiento | deducción en 799,99 y en 800,00; `$0` en 800,01 |
| `10 %` | art. 15 ter.1 | base de cada inmueble | 1.234,56 × 10 % = 123,456 → 123,46 €; 1.000,00 × 10 % = 100,00 € |
| `75 %` | art. 15 quater | base de las primas | 123,45 × 75 % = 92,5875 → 92,59 €; 100,00 × 75 % = 75,00 € |

Las dos bases se prueban además en `$0` y en `$0.01`: el 10 % de un céntimo son 0,001 euros y no llega
al céntimo de deducción, mientras que el 75 % de un céntimo son 0,0075 euros y sí redondea a `$0.01`.

Las tres clases de entrada declaradas por el ticket se cubren así:

- `negative_money`: unos gastos de −1.000,00 euros y unas primas de −1.000,00 euros son datos fuera de
  dominio del llamador (ADR 003 §4.4); la deducción en cuota no puede ser negativa y cada sumando y la
  salida se acotan en `$0` (ADR 003 §4.1).
- `zero_divisor`: la cuota de participación de la finca —el factor de prorrateo del art. 15 ter.3— en
  `0.0` y el importe mensual del arrendamiento en `$0.00`, que es la única base del art. 15 quater.
  Ni `ownership_share` ni `monthly_rent` son divisores, así que no hay ningún cociente que blindar y el
  módulo no divide.
- `empty_and_singleton_list`: la lista de inmuebles arrendados en `[]` y en un solo elemento.

Los importes esperados están calculados a mano desde los arts. 15 ter y 15 quater, con un solo
redondeo final en cada *scope* (AGENTS.md §5.4 y ADR 003 §3.c.1 y §3.d): art. 15 ter,
`Σ min(10 % × gastos, 150) × cuota`, con la cuota acotada en `[0, 1]` y cada sumando en `$0`; art. 15
quater, `min(75 % × primas, 150)` si la renta mensual no supera 800 euros y `$0` si la supera.

## 1. Artículo 15 ter — tope de 150 euros por inmueble (art. 15 ter.3)

```catala
#[test]
declaration scope Test_W2CA09_Art15Ter_Tope_Frontera_Inferior:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Tope_Frontera_Inferior:
  # Frontera `u - 0,01` del tope: 1.499,90 × 10 % = 149,99 euros exactos, por debajo de los 150.
  definition result.rented_properties equals [
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,499.90 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $149.99

#[test]
declaration scope Test_W2CA09_Art15Ter_Tope_En_El_Umbral:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Tope_En_El_Umbral:
  # Frontera `u` del tope: 1.500,00 × 10 % = 150,00 euros exactos, que es justo el límite máximo por
  # inmueble arrendado.
  definition result.rented_properties equals [
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,500.00 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $150.00

#[test]
declaration scope Test_W2CA09_Art15Ter_Tope_Frontera_Superior:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Tope_Frontera_Superior:
  # Frontera `u + 0,01` del tope: 1.500,10 × 10 % = 150,01 euros, que el límite máximo devuelve a
  # 150,00. El tope es del importe de la deducción, no de la base.
  definition result.rented_properties equals [
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,500.10 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $150.00
  assertion result.rental_property_preparation_deduction < $150.01

#[test]
declaration scope Test_W2CA09_Art15Ter_Tope_Absorbe_El_Producto:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Tope_Absorbe_El_Producto:
  # El tope visto desde arriba: 20.000,00 × 10 % serían 2.000,00 euros y la deducción es 150,00.
  definition result.rented_properties equals [
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $20,000.00 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $150.00

#[test]
declaration scope Test_W2CA09_Art15Ter_Un_Centimo_Que_Redondea_Al_Tope:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Un_Centimo_Que_Redondea_Al_Tope:
  # Frontera `u - 0,01` de la deducción vista desde el céntimo: 1.499,99 × 10 % = 149,999 euros, que
  # redondea a 150,00 porque el redondeo es único y al final (ADR 003 §3.c.1). Sin tope intermedio no
  # hay ningún truncamiento que separe 149,99 de 150,00.
  definition result.rented_properties equals [
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,499.99 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $150.00
```

## 2. Artículo 15 ter — el 10 por ciento y los importes pequeños

```catala
#[test]
declaration scope Test_W2CA09_Art15Ter_Diez_Por_Ciento_Sin_Tope:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Diez_Por_Ciento_Sin_Tope:
  # Art. 15 ter.1: 1.234,56 × 10 % = 123,456 → 123,46 euros, con el tope muy por encima.
  definition result.rented_properties equals [
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,234.56 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $123.46

#[test]
declaration scope Test_W2CA09_Art15Ter_Base_Cero:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Base_Cero:
  # Base `$0`: el 10 % es cero y no hay deducción.
  definition result.rented_properties equals [
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $0.00 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $0.00

#[test]
declaration scope Test_W2CA09_Art15Ter_Base_Un_Centimo:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Base_Un_Centimo:
  # Base de un céntimo: el 10 % es 0,001 euros y no llega al céntimo de deducción.
  definition result.rented_properties equals [
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $0.01 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $0.00
```

## 3. Artículo 15 ter — prorrateo del apartado 3 y cuota de participación

```catala
#[test]
declaration scope Test_W2CA09_Art15Ter_Prorrateo_Mitad:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Prorrateo_Mitad:
  # Art. 15 ter.3, párrafo segundo: «su importe se prorrateará entre ellos en función del porcentaje de
  # participación en la propiedad o usufructo». 1.000,00 × 10 % = 100,00 × 0,5 = 50,00 euros.
  definition result.rented_properties equals [
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,000.00 -- ownership_share: 0.5 }]
  assertion result.rental_property_preparation_deduction = $50.00

#[test]
declaration scope Test_W2CA09_Art15Ter_Prorrateo_Bajo_El_Tope:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Prorrateo_Bajo_El_Tope:
  # 1.000,00 × 10 % = 100,00 × 0,75 = 75,00 euros.
  definition result.rented_properties equals [
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,000.00 -- ownership_share: 0.75 }]
  assertion result.rental_property_preparation_deduction = $75.00

#[test]
declaration scope Test_W2CA09_Art15Ter_Tope_Antes_Del_Prorrateo:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Tope_Antes_Del_Prorrateo:
  # Art. 15 ter.3: el tope de 150 euros es de la finca y el prorrateo recae sobre el importe ya acotado,
  # de modo que las partes de una misma finca no suman más de 150,00 euros. 2.000,00 × 10 % = 200,00 →
  # tope 150,00 → × 0,5 = 75,00 euros. Si el tope se aplicara después del prorrateo, saldrían 100,00.
  definition result.rented_properties equals [
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $2,000.00 -- ownership_share: 0.5 }]
  assertion result.rental_property_preparation_deduction = $75.00

#[test]
declaration scope Test_W2CA09_Art15Ter_Cuota_Cero:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Cuota_Cero:
  # Clase `zero_divisor`: sin participación en la propiedad o usufructo no hay deducción. 1.000,00 × 10 %
  # = 100,00 × 0,0 = 0,00 euros.
  definition result.rented_properties equals [
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,000.00 -- ownership_share: 0.0 }]
  assertion result.rental_property_preparation_deduction = $0.00

#[test]
declaration scope Test_W2CA09_Art15Ter_Cuota_Entera:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Cuota_Entera:
  # Frontera superior de la cuota: 1,0 es el 100 % del inmueble y la deducción es el 10 % de los gastos.
  definition result.rented_properties equals [
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,000.00 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $100.00

#[test]
declaration scope Test_W2CA09_Art15Ter_Cuota_Superior_A_Uno:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Cuota_Superior_A_Uno:
  # La cuota es una fracción en `[0, 1]` (ADR 003 §3.e.2): una cuota de 1,5 es el 100 % de la finca y
  # no puede ampliar la deducción por encima de los 100,00 euros de la finca entera.
  definition result.rented_properties equals [
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,000.00 -- ownership_share: 1.5 }]
  assertion result.rental_property_preparation_deduction = $100.00

#[test]
declaration scope Test_W2CA09_Art15Ter_Cuota_Negativa:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Cuota_Negativa:
  # Una cuota negativa es un dato fuera de dominio del llamador (ADR 003 §4.4): se acota en 0 y la
  # deducción de la finca es `$0` aunque los gastos sean positivos.
  definition result.rented_properties equals [
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,000.00 -- ownership_share: -0.5 }]
  assertion result.rental_property_preparation_deduction = $0.00
```

## 4. Artículo 15 ter — importes negativos (clase `negative_money`)

```catala
#[test]
declaration scope Test_W2CA09_Art15Ter_Gastos_Negativos:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Gastos_Negativos:
  # Clase `negative_money`: unos gastos de −1.000,00 euros dan un 10 % de −100,00 y la deducción en
  # cuota no puede ser negativa, así que el sumando se acota en `$0` (ADR 003 §4.1).
  definition result.rented_properties equals [
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: -$1,000.00 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $0.00

#[test]
declaration scope Test_W2CA09_Art15Ter_Suelo_Por_Sumando:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Suelo_Por_Sumando:
  # Clase `negative_money`: el suelo se aplica a cada sumando por separado (ADR 003 §4.1), de modo que
  # la finca con gastos negativos aporta 0,00 y no resta los 100,00 euros de la otra: 100,00 + 0,00.
  definition result.rented_properties equals [
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: -$1,000.00 -- ownership_share: 1.0 };
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,000.00 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $100.00
```

## 5. Artículo 15 ter — listas, tope por inmueble y redondeo único

```catala
#[test]
declaration scope Test_W2CA09_Art15Ter_Lista_Vacia:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin ningún inmueble arrendado no hay deducción y la suma de una
  # lista vacía da `$0.00` sin regla aparte.
  definition result.rented_properties equals []
  assertion result.rental_property_preparation_deduction = $0.00

#[test]
declaration scope Test_W2CA09_Art15Ter_Dos_Inmuebles_Tope_Por_Inmueble:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Dos_Inmuebles_Tope_Por_Inmueble:
  # Art. 15 ter.3: el tope de 150 euros es «por inmueble arrendado», así que dos fincas dan 2 × 150,00 =
  # 300,00 euros y no un único tope compartido: 1.500,00 × 10 % = 150,00 en cada una.
  definition result.rented_properties equals [
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,500.00 -- ownership_share: 1.0 };
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,500.00 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $300.00

#[test]
declaration scope Test_W2CA09_Art15Ter_Dos_Inmuebles_Suma:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Dos_Inmuebles_Suma:
  # 1.000,00 × 10 % = 100,00 sin prorratear más 2.000,00 × 10 % = 200,00 acotado en 150,00 y
  # prorrateado al 50 % = 75,00: la deducción del contribuyente es 175,00 euros.
  definition result.rented_properties equals [
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,000.00 -- ownership_share: 1.0 };
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $2,000.00 -- ownership_share: 0.5 }]
  assertion result.rental_property_preparation_deduction = $175.00

#[test]
declaration scope Test_W2CA09_Art15Ter_Redondeo_Unico_En_La_Suma:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Redondeo_Unico_En_La_Suma:
  # Tres fincas con una cuota de un tercio: 100,00 × 0,333333 = 33,3333 euros cada una, suma exacta
  # 99,9999 → 100,00 euros. Redondeando por inmueble saldrían 33,33 × 3 = 99,99: la cadena se arrastra
  # en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.c.1 y §3.d).
  definition result.rented_properties equals [
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,000.00 -- ownership_share: 0.333333 };
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,000.00 -- ownership_share: 0.333333 };
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $1,000.00 -- ownership_share: 0.333333 }]
  assertion result.rental_property_preparation_deduction = $100.00

#[test]
declaration scope Test_W2CA09_Art15Ter_Tope_Aplicado_Solo_A_La_Finca_Cara:
  output result scope Canarias_landlord_expense_deductions.CanariasRentalPropertyPreparationDeduction

scope Test_W2CA09_Art15Ter_Tope_Aplicado_Solo_A_La_Finca_Cara:
  # El tope es de cada finca y no de la suma: la primera aporta 10,00 euros (100,00 × 10 %) y la segunda
  # queda en 150,00 (20.000,00 × 10 % = 2.000,00, acotados), con un total de 160,00 euros.
  definition result.rented_properties equals [
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $100.00 -- ownership_share: 1.0 };
    Canarias_landlord_expense_deductions.CanariasRentedPropertyExpense { -- deductible_expenses: $20,000.00 -- ownership_share: 1.0 }]
  assertion result.rental_property_preparation_deduction = $160.00
```

## 6. Artículo 15 quater — tope de 150 euros anuales

```catala
#[test]
declaration scope Test_W2CA09_Art15Quater_Tope_Frontera_Inferior:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction

scope Test_W2CA09_Art15Quater_Tope_Frontera_Inferior:
  # Frontera `u - 0,01` del tope: 199,99 × 75 % = 149,9925 → 149,99 euros, por debajo de los 150.
  definition result.insurance_premiums equals $199.99
  definition result.monthly_rent equals $800.00
  assertion result.rent_default_insurance_deduction = $149.99

#[test]
declaration scope Test_W2CA09_Art15Quater_Tope_En_El_Umbral:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction

scope Test_W2CA09_Art15Quater_Tope_En_El_Umbral:
  # Frontera `u` del tope: 200,00 × 75 % = 150,00 euros exactos, que es el máximo anual.
  definition result.insurance_premiums equals $200.00
  definition result.monthly_rent equals $800.00
  assertion result.rent_default_insurance_deduction = $150.00

#[test]
declaration scope Test_W2CA09_Art15Quater_Tope_Frontera_Superior:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction

scope Test_W2CA09_Art15Quater_Tope_Frontera_Superior:
  # Frontera `u + 0,01` del tope: 200,01 × 75 % = 150,0075 → 150,01 euros, que el máximo devuelve a
  # 150,00. El tope se aplica sobre el producto ya en euros (ADR 003 §3.b).
  definition result.insurance_premiums equals $200.01
  definition result.monthly_rent equals $800.00
  assertion result.rent_default_insurance_deduction = $150.00
  assertion result.rent_default_insurance_deduction < $150.01

#[test]
declaration scope Test_W2CA09_Art15Quater_Tope_Absorbe_El_Producto:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction

scope Test_W2CA09_Art15Quater_Tope_Absorbe_El_Producto:
  # El tope visto desde arriba: 1.000,00 × 75 % serían 750,00 euros y la deducción es 150,00.
  definition result.insurance_premiums equals $1,000.00
  definition result.monthly_rent equals $800.00
  assertion result.rent_default_insurance_deduction = $150.00
```

## 7. Artículo 15 quater — el 75 por ciento y los importes pequeños

```catala
#[test]
declaration scope Test_W2CA09_Art15Quater_Setenta_Y_Cinco_Por_Ciento_Sin_Tope:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction

scope Test_W2CA09_Art15Quater_Setenta_Y_Cinco_Por_Ciento_Sin_Tope:
  # 123,45 × 75 % = 92,5875 → 92,59 euros, con el tope muy por encima.
  definition result.insurance_premiums equals $123.45
  definition result.monthly_rent equals $800.00
  assertion result.rent_default_insurance_deduction = $92.59

#[test]
declaration scope Test_W2CA09_Art15Quater_Primas_Cien_Euros:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction

scope Test_W2CA09_Art15Quater_Primas_Cien_Euros:
  # 100,00 × 75 % = 75,00 euros exactos.
  definition result.insurance_premiums equals $100.00
  definition result.monthly_rent equals $800.00
  assertion result.rent_default_insurance_deduction = $75.00

#[test]
declaration scope Test_W2CA09_Art15Quater_Primas_Cero:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction

scope Test_W2CA09_Art15Quater_Primas_Cero:
  # Base `$0`: el 75 % es cero y no hay deducción.
  definition result.insurance_premiums equals $0.00
  definition result.monthly_rent equals $800.00
  assertion result.rent_default_insurance_deduction = $0.00

#[test]
declaration scope Test_W2CA09_Art15Quater_Primas_Un_Centimo:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction

scope Test_W2CA09_Art15Quater_Primas_Un_Centimo:
  # Base de un céntimo: el 75 % son 0,0075 euros, que redondean al céntimo superior y dan `$0.01`.
  definition result.insurance_premiums equals $0.01
  definition result.monthly_rent equals $800.00
  assertion result.rent_default_insurance_deduction = $0.01
```

## 8. Artículo 15 quater — límite de 800 euros mensuales de la letra e)

```catala
#[test]
declaration scope Test_W2CA09_Art15Quater_Renta_Mensual_Frontera_Inferior:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction

scope Test_W2CA09_Art15Quater_Renta_Mensual_Frontera_Inferior:
  # Frontera `u - 0,01` de la letra e): 799,99 euros de renta mensual no superan los 800 y la deducción
  # es 200,00 × 75 % = 150,00 euros.
  definition result.insurance_premiums equals $200.00
  definition result.monthly_rent equals $799.99
  assertion result.rent_default_insurance_deduction = $150.00

#[test]
declaration scope Test_W2CA09_Art15Quater_Renta_Mensual_En_El_Umbral:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction

scope Test_W2CA09_Art15Quater_Renta_Mensual_En_El_Umbral:
  # Frontera `u` de la letra e): «no sea superior a 800 euros» es `<=` (ADR 003 §1.1), así que 800,00
  # exactos cumplen el requisito.
  definition result.insurance_premiums equals $200.00
  definition result.monthly_rent equals $800.00
  assertion result.rent_default_insurance_deduction = $150.00

#[test]
declaration scope Test_W2CA09_Art15Quater_Renta_Mensual_Frontera_Superior:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction

scope Test_W2CA09_Art15Quater_Renta_Mensual_Frontera_Superior:
  # Frontera `u + 0,01` de la letra e): 800,01 euros superan el límite y no hay deducción, aunque las
  # primas sean de 200,00 euros.
  definition result.insurance_premiums equals $200.00
  definition result.monthly_rent equals $800.01
  assertion result.rent_default_insurance_deduction = $0.00

#[test]
declaration scope Test_W2CA09_Art15Quater_Renta_Mensual_Cero:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction

scope Test_W2CA09_Art15Quater_Renta_Mensual_Cero:
  # Clase `zero_divisor`: la renta mensual en `$0.00` no supera los 800 euros y el requisito se cumple;
  # 200,00 × 75 % = 150,00 euros.
  definition result.insurance_premiums equals $200.00
  definition result.monthly_rent equals $0.00
  assertion result.rent_default_insurance_deduction = $150.00

#[test]
declaration scope Test_W2CA09_Art15Quater_Renta_Alta_Sin_Deduccion:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction

scope Test_W2CA09_Art15Quater_Renta_Alta_Sin_Deduccion:
  # Una renta de 1.200,00 euros mensuales está fuera de la letra e) y anula la deducción incluso con
  # 999,99 euros de primas, que sin el requisito darían 150,00.
  definition result.insurance_premiums equals $999.99
  definition result.monthly_rent equals $1,200.00
  assertion result.rent_default_insurance_deduction = $0.00
```

## 9. Artículo 15 quater — importes negativos (clase `negative_money`)

```catala
#[test]
declaration scope Test_W2CA09_Art15Quater_Primas_Negativas:
  output result scope Canarias_landlord_expense_deductions.CanariasRentDefaultInsuranceDeduction

scope Test_W2CA09_Art15Quater_Primas_Negativas:
  # Clase `negative_money`: unas primas de −1.000,00 euros dan un 75 % de −750,00 y la deducción en
  # cuota se acota en `$0` (ADR 003 §4.1).
  definition result.insurance_premiums equals -$1,000.00
  definition result.monthly_rent equals $800.00
  assertion result.rent_default_insurance_deduction = $0.00
```
