> Module Isd_cataluna_inheritance_asset_base
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-CT-03 — ISD 2026 · Cataluña · Sucesiones · valor individual

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:873-875`

###### Artículo 631-30. Ámbito de aplicación.

Las reducciones establecidas en las subsecciones de tercera a décima se aplican tanto en caso de adquisición de la plena propiedad o de la nuda propiedad como en caso de adquisición de cualquier otro derecho sobre los bienes afectados.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:877-879`

###### Artículo 631-31. Base de las reducciones.

Los porcentajes de reducción que establecen las subsecciones de tercera a décima se aplican sobre el importe resultante de haber deducido del valor de los bienes o derechos que son objeto de la reducción el importe de las cargas y gravámenes que establece el artículo 12 de la Ley 29/1987. El valor así determinado, sin prorrateo del importe de las deudas y gastos generales legalmente deducibles, constituye la base de cálculo de la reducción. La aplicación de la regla de cálculo establecida en el párrafo precedente no puede determinar en ningún caso bases liquidables negativas.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:881-883`

###### Artículo 631-32. Bienes comunes de los cónyuges.

Las reducciones establecidas en las subsecciones de tercera a décima, si los bienes o derechos que son objeto de la reducción han formado parte de la sociedad de gananciales regulada en el artículo 1344 del Código civil o de otros regímenes económicos matrimoniales análogos, y con independencia de las adjudicaciones concretas que resulten de la liquidación del régimen económico matrimonial, solo pueden afectar a la mitad del valor de cada bien o derecho adquirido, o a la parte que corresponda por razón de la participación del causante en la comunidad matrimonial.

```catala-metadata
declaration scope CataloniaIsdInheritanceAssetBase:
  input right_value content money
  input deductible_charges content money
  input community_property content boolean
  input deceased_share content decimal
  output reduction_base content decimal
```

```catala
scope CataloniaIsdInheritanceAssetBase:
  # La cuota acreditada incluye el caso ordinario de gananciales (0.50).
  definition reduction_base equals
    let net_value equals (decimal of right_value) - (decimal of (Money.max of $0, deductible_charges)) in
    let fraction equals if community_property then Decimal.min of 1.0, deceased_share else 1.0 in
    (Decimal.max of 0.0, net_value) * (Decimal.max of 0.0, fraction)
```
