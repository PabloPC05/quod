> Module Navarre_income_individualization

# W2-NA-13 — Individualización de rendimientos y variaciones patrimoniales (arts. 19, 23 y 46)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-13`; artículos: CCAA_NAVARRA 19, CCAA_NAVARRA 23, CCAA_NAVARRA 46). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `1595fff4e2bd96863056a32256497e3c0fc5ce8ae2a4816654b1f0df8fe42be5`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreEmploymentIndividualization:
  # Art. 19: los rendimientos del trabajo se atribuyen a quien generó el derecho.
  input employment_income_amount content money
  # Art. 14.2.a): las prestaciones se atribuyen a quien las tiene reconocidas.
  input benefit_holder_is_taxpayer content boolean
  output individual_employment_income content money

declaration scope NavarreCapitalIndividualization:
  # Art. 23: los rendimientos del capital se atribuyen a los titulares de los bienes o
  # derechos (art. 7.º de la Ley Foral 13/1992 del Impuesto sobre el Patrimonio).
  input capital_income_amount content money
  input ownership_share content decimal
  output individual_capital_income content money

declaration scope NavarrePatrimonialIndividualization:
  # Art. 46: los incrementos y disminuciones se atribuyen por la titularidad de los bienes.
  input capital_variation_amount content money
  input taxpayer_ownership_share content decimal
  # Art. 46: los incrementos no justificados, por la titularidad en que se manifiesten.
  input unjustified_increase_amount content money
  output individual_capital_variation content money
```
