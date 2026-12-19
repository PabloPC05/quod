> Module Ip_foreign_tax_and_ceuta_bonus

# W5-IP-18 — Deducción por impuestos satisfechos en el extranjero y bonificación de la cuota en Ceuta y Melilla

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/ip_itsgf.json`, ticket `W5-IP-18`; artículos: IP 32, IP 33). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7707633a33d591fee75ddaa3a1281ba1625e4861ffadfe169eb3422a1e456585`) al implementar el bloque `catala`.

```catala-metadata
# Arts. 32 y 33 de la Ley 19/1991: deducción por impuestos satisfechos en el extranjero, con el tipo
# medio efectivo del apartado 2, y bonificación del 75 por ciento de la parte de la cuota que
# proporcionalmente corresponda a bienes situados en Ceuta y Melilla.
declaration scope IpForeignTaxDeduction:
  # Art. 32.1.a) LIP: «El importe efectivo de lo satisfecho en el extranjero, por razón de gravamen
  # de carácter personal que afecte a los elementos patrimoniales computados en el Impuesto».
  input foreign_tax_paid content money
  # Art. 32.2 LIP: «el resultado de multiplicar por 100 el cociente obtenido de dividir la cuota
  # íntegra resultante de la aplicación de la escala por la base liquidable».
  input gross_tax content money
  input liquidable_base content money
  # Art. 32.1.b) LIP: «El resultado de aplicar el tipo medio efectivo del Impuesto a la parte de base
  # liquidable gravada en el extranjero».
  input foreign_taxed_liquidable_base content money
  # Art. 32.1 LIP: «sin perjuicio de lo que se disponga en los Tratados o Convenios Internacionales».
  input international_treaty_provides_otherwise content boolean
  output effective_average_rate content decimal
  output deduction_amount content money

declaration scope IpCeutaMelillaBonus:
  # Art. 33.uno LIP: bienes «situado o que debiera ejercitarse o cumplirse en Ceuta y Melilla y sus
  # dependencias», y el total computado para la parte proporcional de la cuota.
  input ceuta_melilla_assets_value content money
  input total_computable_assets_value content money
  input gross_tax content money
  # Art. 33.uno, párr. 2 LIP: «La anterior bonificación no será de aplicación a los no residentes en
  # dichas ciudades, salvo por lo que se refiera a valores representativos del capital social de
  # entidades jurídicas domiciliadas y con objeto social en las citadas ciudades o cuando se trate
  # de establecimientos permanentes situados en las mismas».
  input taxpayer_resides_in_city content boolean
  input shares_or_permanent_establishment_in_city content boolean
  output asset_share content decimal
  output bonus_amount content money
```
