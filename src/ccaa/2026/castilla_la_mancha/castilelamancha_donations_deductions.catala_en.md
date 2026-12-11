> Module CastileLaMancha_donations_deductions
> Using Fiscal_types

# W2-CM-08 — Deducciones por donaciones: cooperación internacional, investigación y desarrollo, y patrimonio cultural (arts. 10, 11 y 11 bis)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_la_mancha.json`, ticket `W2-CM-08`; artículos: Castilla-La Mancha 10, Castilla-La Mancha 11, Castilla-La Mancha 11 bis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7db1405d6df870f1a7896133c1a7b7579efeea87a8b143e2c969ebb1b5062e01`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileLaManchaDevelopmentCooperationDonationsDeduction:
  # Art. 10.1: el 15 por 100 de las donaciones dinerarias efectuadas a fundaciones, ONG,
  # asociaciones de ayuda a personas con discapacidad y otras entidades sin fines lucrativos de
  # los arts. 2 y 3 de la Ley 49/2002, inscritas en los registros de Castilla-La Mancha.
  input donations_amount content money
  # Art. 10.4: «la base de la deducción [...] no podrá exceder del 10 por ciento de la base
  # liquidable del contribuyente», que el Manual de Renta 2025 identifica con la base
  # liquidable general y la del ahorro.
  input general_taxable_base content money
  input savings_taxable_base content money
  internal combined_taxable_base content money
  internal maximum_base content money
  internal limited_base content money
  internal deduction_coefficient content decimal
  output development_cooperation_donations_deduction content money

declaration scope CastileLaManchaResearchDonationsDeduction:
  # Art. 11.1: el 15 por 100 de las donaciones dinerarias a la Administración de la Junta y sus
  # organismos, o a entidades sin fines lucrativos, con fines de investigación, desarrollo
  # científico e innovación empresarial, «hasta el límite del 10 por ciento de dicha cuota».
  input donations_amount content money
  # Art. 11.1: la cuota sobre la que se mide el límite es la cuota íntegra autonómica
  # (casilla [0546] según el Manual de Renta 2025), que publica W2-CM-01.
  input regional_gross_tax content money
  internal maximum_deduction content money
  internal deduction_coefficient content decimal
  output research_donations_deduction content money

declaration scope CastileLaManchaCulturalHeritageDonationsDeduction:
  # Art. 11 bis.1: el 15 por 100 de las donaciones puras y simples de bienes del patrimonio
  # cultural de Castilla-La Mancha inscritos en el Inventario.
  input cultural_goods_donations_amount content money
  # Art. 11 bis.2: el 15 por 100 de las cantidades destinadas a la conservación, reparación y
  # restauración de esos bienes.
  input conservation_amounts_paid content money
  # Art. 11 bis.3: el 15 por 100 de las cantidades donadas para fines culturales del plan de
  # mecenazgo cultural de Castilla-La Mancha.
  input cultural_patronage_donations_amount content money
  # Art. 11 bis.4: la suma de las bases de los tres apartados no puede exceder del 10 por 100 de
  # la base liquidable del contribuyente (general y del ahorro, según el Manual de Renta 2025).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 11 bis.5: las deducciones son incompatibles con el crédito fiscal de la Ley de
  # Mecenazgo Cultural de Castilla-La Mancha mientras esté vigente y se haya aplicado.
  input cultural_patronage_tax_credit_applied content boolean
  internal combined_taxable_base content money
  internal total_bases content money
  internal maximum_base content money
  internal limited_bases content money
  internal deduction_coefficient content decimal
  internal cultural_heritage_deduction_before_credit content money
  output cultural_heritage_donations_deduction content money
```
