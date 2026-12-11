> Module BalearicIslands_cultural_and_research_donations_deductions
> Using Fiscal_types

# W2-IB-08 — Deducciones por donaciones a la investigación, al mecenazgo cultural y al mecenazgo deportivo

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/illes_balears.json`, ticket `W2-IB-08`; artículos: Illes Balears 5, Illes Balears 5 bis, Illes Balears 5 ter). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `aa193c8a85c6db3526a395608a484e4ccdbc4eaab68433ee075601b2c1e8599d`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BalearicIslandsResearchDonationsDeduction:
  # Art. 5.1: «una deducción del 25% de las donaciones dinerarias que se realicen durante el
  # periodo impositivo, hasta el límite del 15% de la cuota íntegra autonómica, destinadas a
  # financiar la investigación, el desarrollo científico o tecnológico, o la innovación», a
  # favor de la Administración de la comunidad autónoma y sus entidades instrumentales, la
  # Universidad de las Illes Balears, las entidades sin finalidad lucrativa de los arts. 2 y 3
  # de la Ley 49/2002 y las entidades parcialmente exentas del art. 9.3 de la LIS.
  input research_donations_amount content money
  # Cuota íntegra autonómica (salida `regional_gross_tax` de BalearicIslandsGrossTax,
  # W2-IB-01); en la tanda paralela entra como dato del llamador.
  input regional_gross_tax content money
  # Art. 5.2: certificado de la entidad donataria y, para la letra c), resolución de la
  # consejería competente: hechos del llamador.
  input requirements_met content boolean
  internal donation_deduction content decimal
  internal gross_tax_cap content decimal
  output research_donations_deduction content money

declaration scope BalearicIslandsCulturalPatronageDeduction:
  # Art. 5 bis.1: «una deducción del 15 % de las cuantías en que se valoren las donaciones, las
  # cesiones de uso o los contratos de comodato, y de las cuantías satisfechas en virtud de
  # convenios de colaboración empresarial», con el límite de 660 euros por ejercicio: «El
  # límite de 660 euros anuales es único y global para el conjunto de donaciones, las cesiones
  # de uso o los contratos de comodato, y cuantías satisfechas en virtud de convenios»
  # (Manual de la AEAT).
  input cultural_patronage_amount content money
  # Art. 5 bis.2: si la cesión de uso o el comodato dura menos de un año, la deducción se
  # prorratea «en función del número de días del periodo anual».
  input contract_days content integer
  # Art. 5 bis.3: «la base imponible total del contribuyente no exceda de la cuantía de 33.000
  # euros en el caso de tributación individual y de 52.800 euros en el caso de tributación
  # conjunta». No se aplica a la rama del 25 % del apartado 4.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 5 bis.4: «una deducción del 25% ... cuando el beneficiario del mecenazgo sea la
  # Administración de la comunidad autónoma ... y el proyecto o la actividad cultural objeto del
  # mecenazgo constituya un proyecto propio de la Administración»; «no serán aplicables los
  # límites relativos a la base imponible» y «el límite máximo de la deducción aplicable será de
  # 1.200 euros por ejercicio».
  input own_project_of_the_administration content boolean
  internal income_limit_met content boolean
  internal generic_deduction content decimal
  internal own_project_deduction content decimal
  output cultural_patronage_deduction content money
  output cultural_patronage_own_project_deduction content money

declaration scope BalearicIslandsSportsPatronageDeduction:
  # Art. 5 ter.1: «una deducción del 15% de las cuantías en que se valoren las donaciones, las
  # cesiones de uso o los contratos de comodato, y de las cuantías satisfechas en virtud de
  # convenios de colaboración» de la Ley 6/2015, con el límite de 660 euros por ejercicio, que
  # es «único y global para el conjunto» (Manual de la AEAT).
  input sports_patronage_amount content money
  # Art. 5 ter.2: prorrateo «en función del número de días del periodo anual» si la cesión de
  # uso o el comodato dura menos de un año.
  input contract_days content integer
  # Art. 5 ter.3: límite de renta de 33.000 / 52.800 euros.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal deduction_amount content decimal
  output sports_patronage_deduction content money
```
