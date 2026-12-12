> Module Lsc_director_remuneration
> Using Fiscal_types

# W4-LSC-05 — Carácter gratuito del cargo, límite de la remuneración anual y contrato del consejero ejecutivo

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/lsc.json`, ticket `W4-LSC-05`; artículos: LSC 217, LSC 249). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `ecc77e5773c6fdbe7b0101bda6107b2fced2ab19249078374239120c06ccccb2`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration LscDirectorRemunerationConcept:
  # Art. 217.2, letras a) a g): conceptos retributivos que puede fijar el sistema de
  # remuneración establecido en los estatutos.
  -- FixedAllowance
  -- AttendanceFees
  -- ProfitParticipation
  -- VariableRemunerationWithIndicators
  -- SharesOrShareLinkedRemuneration
  -- SeveranceIndemnities
  -- SavingsOrPensionSchemes

declaration structure LscDirectorRemunerationItem:
  # Art. 217.2: retribución percibida por un administrador en su condición de tal, con el
  # concepto del sistema de remuneración al que corresponde.
  data concept content LscDirectorRemunerationConcept
  data amount content money

declaration scope LscDirectorRemunerationRegime:
  # Art. 217.1: el cargo de administrador es gratuito, a menos que los estatutos sociales
  # establezcan lo contrario determinando el sistema de remuneración.
  input remuneration_system_set_in_bylaws content boolean
  output office_is_gratuitous content boolean

declaration scope LscDirectorRemunerationMaximum:
  # Art. 217.3: el importe máximo de la remuneración anual del conjunto de los administradores en
  # su condición de tales debe estar aprobado por la junta general y permanece vigente mientras
  # no se apruebe su modificación.
  input annual_maximum_approved_by_general_meeting content money
  input directors_remuneration content list of LscDirectorRemunerationItem
  internal total_remuneration_of_the_board content money
  internal excess_over_approved_maximum content money
  output total_annual_remuneration content money
  output excess_remuneration content money
  output remuneration_within_approved_maximum content boolean

declaration scope LscExecutiveDirectorContract:
  # Art. 249.3 y 249.4: el consejero delegado o con funciones ejecutivas necesita contrato
  # aprobado por el consejo, y no puede percibir retribución alguna por funciones ejecutivas
  # cuyas cantidades o conceptos no estén previstos en ese contrato.
  input contract_approved_by_the_board content boolean
  input executive_functions_remuneration content money
  input amount_provided_in_contract content money
  input all_concepts_provided_in_contract content boolean
  internal non_contractual_amount content money
  output payable_executive_remuneration content money
  output non_contractual_remuneration content money
```
