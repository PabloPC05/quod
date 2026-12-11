> Module Catalonia_language_and_research_donations_deductions
> Using Fiscal_types

# W2-CT-08 — Donaciones a entidades que fomentan la lengua catalana o la occitana y a entidades de investigación (arts. 612-6 y 612-7)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cataluna.json`, ticket `W2-CT-08`; artículos: Cataluña 612-6, Cataluña 612-7). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7e9580d06def09e00a457ee445d840d709947177341ee02400261a32cda4f2f5`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CataloniaLanguageDonationsDeduction:
  # Art. 612-6.1 del Decreto Legislativo 1/2024: 15 % de los donativos a favor del Instituto
  # de Estudios Catalanes, del Instituto de Estudios Araneses-Academia Aranesa de la Lengua
  # Occitana, de entidades privadas sin finalidad de lucro, de organizaciones sindicales y
  # empresariales o de colegios profesionales y otras corporaciones de derecho público que
  # fomenten la lengua catalana o la occitana, «con el límite máximo del 10 % de la cuota
  # íntegra autonómica».
  input donations_to_catalan_language_entities content money
  # Art. 73 LIRPF: cuota íntegra autonómica sobre la que se mide el límite.
  input regional_gross_tax content money
  internal deduction_before_cap content decimal
  internal maximum_deduction content decimal
  output language_donations_deduction content money

declaration scope CataloniaResearchDonationsDeduction:
  # Art. 612-7.1: 30 % de los donativos a favor de las universidades catalanas, de los
  # institutos universitarios y otros centros de investigación integrados o adscritos a
  # universidades catalanas y de los centros de investigación promovidos o participados por
  # la Generalitat, «con el límite máximo del 10 % de la cuota íntegra autonómica»; la
  # segunda frase añade que «la suma de esta deducción junto con la deducción por donativos a
  # favor de entidades sin finalidad de lucro establecida por la normativa del Estado no
  # puede superar en ningún caso el porcentaje de deducción del 100 %».
  # Base donada: sobre ella se miden el 30 % y el límite del 100 % (ADR 005 §8).
  input donations_to_research_entities content money
  # Art. 73 LIRPF: cuota íntegra autonómica sobre la que se mide el límite del 10 %.
  input regional_gross_tax content money
  # Art. 68.3 LIRPF (W1-16): deducción estatal por donativos sobre los mismos donativos, que
  # entra en el límite del 100 % de la segunda frase del art. 612-7.1.
  input state_donations_deduction_for_same_donations content money
  # Art. 612-7.1: 30 % de la base donada, en `decimal` (ADR 003 §3.d.1).
  internal deduction_before_cap content decimal
  # Art. 612-7.1, segunda frase: el «porcentaje de deducción del 100 %» se mide sobre la
  # misma base donada, así que lo que queda disponible para la deducción autonómica es la
  # base donada menos la deducción estatal por esos donativos, con suelo en $0 y en `decimal`
  # (ADR 005 §8).
  internal combined_rate_limit content decimal
  # min(10 % × cuota íntegra autonómica; `combined_rate_limit`), en `decimal` (ADR 005 §8).
  internal maximum_deduction content decimal
  output research_donations_deduction content money
```
