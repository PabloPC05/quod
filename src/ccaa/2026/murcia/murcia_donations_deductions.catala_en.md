> Module Murcia_donations_deductions
> Using Fiscal_types

# W2-MU-05 — Deducciones por donativos al mecenazgo cultural, a la investigación biosanitaria y por donación de bienes del patrimonio cultural

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-05`; artículos: Murcia 1.Dos). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `e57f4d99ab2ae407549294d58f8d4eb17129d1f8406ead8ce4bc073b3fad267a`) al implementar el bloque `catala`.

```catala-metadata
declaration scope MurciaCulturalPatronageDonationDeduction:
  # Art. 1.Dos.1.a): «El importe a deducir será el 50 % de las cantidades donadas» en
  # donaciones dinerarias puras y simples destinadas a la protección del patrimonio
  # cultural de la Región de Murcia o a la promoción de actividades culturales,
  # artísticas, sociales, científico-tecnológicas y medioambientales.
  input donations_to_cultural_patronage content money
  # Art. 1.Dos.1.d): la base se minora en las cantidades que constituyan base de la
  # deducción estatal por donativos del art. 68.3 LIRPF.
  input state_donation_deduction_base content money
  # Art. 1.Dos.4: la deducción es incompatible «con el crédito fiscal a que se refiere el
  # artículo 12 de la Ley de Mecenazgo de la Comunidad Autónoma de la Región de Murcia, en
  # tanto el referido crédito fiscal permanezca vigente». El crédito no es una deducción
  # del Impuesto: entra como hecho del llamador (duda D-9).
  input regional_patronage_tax_credit_applied content boolean
  internal deductible_base content decimal
  internal coefficient content decimal
  output cultural_patronage_donation_deduction content money

declaration scope MurciaBiosanitaryResearchDonationDeduction:
  # Art. 1.Dos.2.a): «El importe a deducir será el 50 % de las cantidades donadas» cuando
  # el destino sea la investigación biosanitaria a que se refiere la Ley 4/1994, de 26 de
  # julio, de Salud de la Región de Murcia.
  input donations_to_biosanitary_research content money
  # Art. 1.Dos.2.d): minoración por la base de la deducción estatal del art. 68.3 LIRPF.
  input state_donation_deduction_base content money
  # Art. 1.Dos.4: incompatibilidad con el crédito fiscal de la Ley de Mecenazgo.
  input regional_patronage_tax_credit_applied content boolean
  internal deductible_base content decimal
  internal coefficient content decimal
  output biosanitary_research_donation_deduction content money

declaration scope MurciaCulturalHeritageAssetDonationDeduction:
  # Art. 1.Dos.3: «el 15 % de las donaciones puras y simples efectuadas durante el período
  # impositivo de bienes» inscritos en el Inventario del Patrimonio Cultural de la Región
  # de Murcia. La base es «el valor contable que tuviesen los bienes donados en el momento
  # de la transmisión» y, en su defecto, el valor del Impuesto sobre el Patrimonio, con el
  # límite del valor normal en el mercado.
  input donated_asset_book_value content money
  input donated_asset_patrimonial_value content money
  input donated_asset_market_value content money
  # Art. 1.Dos.4: incompatibilidad con el crédito fiscal de la Ley de Mecenazgo.
  input regional_patronage_tax_credit_applied content boolean
  internal book_or_patrimonial_value content money
  internal deductible_base content money
  internal coefficient content decimal
  output cultural_heritage_asset_donation_deduction content money
```
