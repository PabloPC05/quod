> Using Canarias_rental_market_placement_deduction

# Tests de frontera — W2-CA-10. Deducción por la puesta de viviendas en el mercado de arrendamiento de viviendas habituales

Dos umbrales del art. 16: los 1.000 euros por inmueble del apartado 1, prorrateados por el
porcentaje de participación del apartado 2, y los cinco inmuebles del apartado 3.c). El de 1.000
euros es el techo del importe de un inmueble, de modo que su `u-0.01` es una cuota de titularidad
que deja el importe un céntimo por debajo (0,99999) y su `u+0.01` se prueba sobre la suma de dos
inmuebles (0,5 y 0,50001), que es donde el techo deja de ser el límite de la deducción: 1.000,01.
La cuota por encima del 100 por ciento (1,00001) es un valor fuera de contrato que el módulo acota
en `[0, 1]` (ADR 003 §3.e.2) y que deja la deducción en los 1.000,00 del apartado 1. El tope de
cinco inmuebles es un recuento, no un importe: se prueba en cuatro, cinco y seis inmuebles —`u-1`,
`u` y `u+1`, que es el paso de una lista— y la lista vacía y la de un solo elemento son los dos
extremos del recorrido.

Los importes esperados están calculados a mano desde el art. 16, sin ejecutar el módulo: cada
inmueble aporta `1.000 × cuota` arrastrado en `decimal`, la suma se convierte a `money` una sola vez
y cada sumando y el total tienen suelo en `$0` (ADR 003 §3.d.1, §3.e.2 y §4.1).

## Lista vacía y lista de un solo elemento

```catala
#[test]
declaration scope Test_W2CA10_Lista_Vacia_Sin_Deduccion:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_W2CA10_Lista_Vacia_Sin_Deduccion:
  definition result.placed_properties equals []
  # Sin ningún inmueble en el mercado de arrendamiento no hay nada que deducir: el apartado 1
  # entrega 1.000 euros «por cada uno de estos bienes inmuebles» y no hay ninguno.
  assertion result.rental_market_placement_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA10_Lista_De_Un_Inmueble_Al_Cincuenta_Por_Ciento:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_W2CA10_Lista_De_Un_Inmueble_Al_Cincuenta_Por_Ciento:
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 0.5 }]
  # Un inmueble en plena propiedad al 50 %: la mitad de los 1.000 euros del apartado 1.
  assertion result.rental_market_placement_deduction = $500.00
```

## Art. 16.1 y 16.2: el techo de 1.000 euros por inmueble

```catala
#[test]
declaration scope Test_W2CA10_Mil_Euros_U_Menos:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_W2CA10_Mil_Euros_U_Menos:
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 0.99999 }]
  # u-0.01: el 99,999 % de 1.000 euros son 999,99, un céntimo por debajo del techo del apartado 1.
  assertion result.rental_market_placement_deduction = $999.99
```

```catala
#[test]
declaration scope Test_W2CA10_Mil_Euros_U:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_W2CA10_Mil_Euros_U:
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 1.0 }]
  # u: la plena titularidad de un inmueble son exactamente los 1.000 euros del apartado 1.
  assertion result.rental_market_placement_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CA10_Mil_Euros_U_Mas_Cuota_Fuera_De_Rango:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_W2CA10_Mil_Euros_U_Mas_Cuota_Fuera_De_Rango:
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 1.00001 }]
  # Una cuota de participación superior al 100 % no existe y el módulo la acota en 1
  # (ADR 003 §3.e.2), de modo que el importe se queda en los 1.000 euros del apartado 1 y la
  # deducción no puede superar la cuantía legal por inmueble.
  assertion result.rental_market_placement_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CA10_Mil_Euros_U_Mas_En_La_Suma:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_W2CA10_Mil_Euros_U_Mas_En_La_Suma:
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 0.5 }; Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 0.50001 }]
  # u+0.01 del techo de 1.000 euros: los 1.000 euros son el máximo de cada inmueble, no de la
  # deducción, así que la suma sí pasa de 1.000,01. Los dos inmuebles respetan el techo por
  # separado —500,00 y 500,01— y la deducción es 1.000,01, sin que el redondeo mueva un céntimo.
  assertion result.rental_market_placement_deduction = $1,000.01
```

```catala
#[test]
declaration scope Test_W2CA10_Cuota_Negativa_Acotada:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_W2CA10_Cuota_Negativa_Acotada:
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: -0.5 }]
  # Una cuota de titularidad negativa está fuera de contrato y se acota en 0 (ADR 003 §3.e.2):
  # el suelo en $0 del ADR 003 §4.1 no puede dejar la deducción por debajo de cero.
  assertion result.rental_market_placement_deduction = $0.00
```

## Art. 16.2: prorrateo y un solo redondeo

```catala
#[test]
declaration scope Test_W2CA10_Prorrateo_Dos_Inmuebles_Al_Cincuenta:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_W2CA10_Prorrateo_Dos_Inmuebles_Al_Cincuenta:
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 0.5 }; Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 0.5 }]
  # Dos inmuebles al 50 %: 500 + 500. La suma se arrastra en `decimal` y se convierte una sola vez,
  # así que son 1.000,00 exactos.
  assertion result.rental_market_placement_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CA10_Redondeo_Unico_De_La_Suma:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_W2CA10_Redondeo_Unico_De_La_Suma:
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 0.123455 }; Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 0.123455 }]
  # Cada inmueble aporta 123,455 euros y la suma es 246,91. Redondear cada sumando por separado
  # daría 123,46 + 123,46 = 246,92; la cadena en `decimal` con una sola conversión da 246,91
  # (ADR 003 §3.d.1 y `AGENTS.md` §5.4).
  assertion result.rental_market_placement_deduction = $246.91
```

## Art. 16.3.c): el tope de cinco inmuebles

```catala
#[test]
declaration scope Test_W2CA10_Cuatro_Inmuebles:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_W2CA10_Cuatro_Inmuebles:
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 1.0 }; Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 1.0 }; Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 1.0 }; Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 1.0 }]
  # u-1: un inmueble por debajo del tope del apartado 3.c): 4 × 1.000 = 4.000,00.
  assertion result.rental_market_placement_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2CA10_Cinco_Inmuebles:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_W2CA10_Cinco_Inmuebles:
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 1.0 }; Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 1.0 }; Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 1.0 }; Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 1.0 }; Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 1.0 }]
  # u: el máximo del apartado 3.c) son cinco inmuebles, 5 × 1.000 = 5.000,00, que es la deducción
  # máxima del artículo por contribuyente.
  assertion result.rental_market_placement_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2CA10_Cinco_Inmuebles_Con_Cuotas_Distintas:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_W2CA10_Cinco_Inmuebles_Con_Cuotas_Distintas:
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 1.0 }; Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 1.0 }; Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 0.75 }; Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 0.3 }; Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 0.0 }]
  # El apartado 3.c) cuenta inmuebles, no euros: los cinco siguen siendo cinco «con independencia
  # del porcentaje de titularidad» y aportan 1.000 + 1.000 + 750 + 300 + 0 = 3.050,00.
  assertion result.rental_market_placement_deduction = $3,050.00
```

```catala
#[test]
declaration scope Test_W2CA10_Seis_Inmuebles_Fuera_De_Contrato:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_W2CA10_Seis_Inmuebles_Fuera_De_Contrato:
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 1.0 }; Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 1.0 }; Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 1.0 }; Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 1.0 }; Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 1.0 }; Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 1.0 }]
  # u+1: el tope de cinco inmuebles es una precondición del llamador (ADR 003 §4.4), porque la ley
  # no fija cuáles se eligen cuando hay más. El módulo suma lo que recibe y no trunca la lista: seis
  # inmuebles dan 6.000,00 y el recorte es responsabilidad de quien llama, no una regla inventada.
  assertion result.rental_market_placement_deduction = $6,000.00
```

## Cuota de titularidad cero

```catala
#[test]
declaration scope Test_W2CA10_Cuota_Cero_Un_Inmueble:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_W2CA10_Cuota_Cero_Un_Inmueble:
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 0.0 }]
  # Sin participación en la propiedad ni en el usufructo (0 es el divisor nulo del prorrateo del
  # apartado 2) el importe del inmueble es 0 y la deducción no existe.
  assertion result.rental_market_placement_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA10_Cuota_Cero_No_Anula_Los_Demas:
  output result scope Canarias_rental_market_placement_deduction.CanariasRentalMarketPlacementDeduction
scope Test_W2CA10_Cuota_Cero_No_Anula_Los_Demas:
  definition result.placed_properties equals
      [Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 0.0 }; Canarias_rental_market_placement_deduction.CanariasPropertyPlacedInRentalMarket {
        -- ownership_share: 0.25 }]
  # Un inmueble con cuota nula no es un divisor de nada: aporta 0 y el otro aporta 250,00, así que
  # la deducción es 250,00 y no $0.00.
  assertion result.rental_market_placement_deduction = $250.00
```
