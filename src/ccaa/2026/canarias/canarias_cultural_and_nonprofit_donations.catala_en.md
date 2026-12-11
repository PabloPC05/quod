> Module Canarias_cultural_and_nonprofit_donations
> Using Fiscal_types

# W2-CA-05 — Donaciones para fines culturales, deportivos, investigación o docencia y donaciones a entidades sin ánimo de lucro

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-05`; artículos: Canarias 4 bis, Canarias 4 ter). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `e05b206b8eff43f037452050adeff61c319d89217151a5154ccc1ff5c0e62dd9`) al implementar el bloque `catala`.

```catala-metadata
declaration structure CanariasDonationRecipient:
  # Art. 4 ter.2: «La base de la deducción será la definida en la Ley 49/2002», es decir el
  # importe del donativo a esa entidad; la escala del apartado 1 se aplica «a la base de la
  # deducción en favor de esa misma entidad».
  data deduction_base content money
  # Art. 4 ter.1, párrafo segundo: «Si en los dos periodos impositivos inmediatos anteriores
  # se hubieran realizado donativos, donaciones o aportaciones con derecho a deducción en
  # favor de una misma entidad por importe igual o superior, en cada uno de ellos, al del
  # ejercicio anterior».
  data repeated_donation_to_same_entity content boolean

declaration scope CanariasCulturalDonationsDeduction:
  # Art. 4 bis: el 15 por 100 de las donaciones y aportaciones de cada letra, cada una con
  # su propia base máxima por período impositivo y contribuyente: 50.000 euros en a), d),
  # e) y f) y 3.000 euros en b) y c).
  input public_administration_donation_base content money
  input cultural_company_donation_base content money
  input scientific_company_donation_base content money
  input university_or_research_donation_base content money
  input higher_education_access_donation_base content money
  input technology_based_capital_contribution_base content money
  # Art. 4 bis, último párrafo: el importe no puede exceder del 5 % de la cuota íntegra
  # autonómica, calculado sobre la cuota resultante de la tributación conjunta.
  input regional_gross_tax content money
  internal limited_donation_bases content list of money
  internal cultural_deduction_before_limit content decimal
  internal quota_limit content money
  output cultural_donations_deduction content money

declaration scope CanariasNonProfitDonationsDeduction:
  # Art. 4 ter.1: escala del 20 % hasta 150 euros y del 15 % del resto de la base de cada
  # entidad, con el 17,5 % para el exceso de 150 euros de la entidad en la que se reitera
  # la donación.
  input donation_recipients content list of CanariasDonationRecipient
  # Art. 4 ter.2: «La base de la deducción a la que se refiere este artículo no podrá
  # exceder del 10% de la base liquidable del contribuyente», que es la suma de la base
  # liquidable general y de la del ahorro (arts. 50 y 51 LIRPF, ADR 006 §5).
  input general_taxable_base content money
  input savings_taxable_base content money
  internal recipient_base_sum content money
  internal contributor_taxable_base content money
  internal deduction_base_limit content money
  internal base_scale_factor content decimal
  internal donations_deduction_before_limit content decimal
  output non_profit_donations_deduction content money
```
