> Module Navarre_taxable_base_reductions

# W2-NA-25 — Reducciones de la base liquidable general (arts. 55, 56 y 57)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-25`; artículos: CCAA_NAVARRA 55, CCAA_NAVARRA 56, CCAA_NAVARRA 57). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 1 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder
pega la `catala-metadata` congelada **completa y sin cambios** (huella
`548c8b374f39590c5269c2ac09da9cc2e15ed72fb53395cf9b6bb43ce4a1b6d5`) al escribir el bloque `catala` que alimenta esos
sub-scopes. La interfaz pública (`input`/`output`) ya está expuesta para que el Oracle
escriba sus tests en paralelo.

```catala-metadata
declaration scope NavarreTaxBaseReductions:
  # Art. 55.1.1.º a 5.º: aportaciones y contribuciones a sistemas de previsión social.
  input pension_plan_contributions content money
  input employer_contributions content money
  input mutualidad_contributions content money
  # Art. 55.1.4.º: seguros de dependencia severa o gran dependencia, 1.500 euros anuales, y
  # 5.000 euros como límite propio e independiente de las primas de la empresa.
  input severe_dependency_insurance_premiums content money
  input employer_collective_dependency_premiums content money
  # Art. 55.1.7.º.a): 1.500 euros incrementados y el 30 % (50 % a partir de 50 años) de los
  # rendimientos netos del trabajo y de actividades percibidos individualmente.
  input net_employment_and_business_income content money
  input participant_completed_age content integer
  # Art. 55.1.7.º.a).b’).1.º: incremento de 8.500 euros, con coeficiente 1 si los rendimientos
  # íntegros del trabajo de la empresa que contribuye superan 60.000 euros.
  input company_employment_income content money
  # Art. 55.1.7.º.a).b’).2.º: incremento de 4.250 euros en planes sectoriales y asimilados.
  input sectoral_plan_contributions content money
  # Art. 55.1.9.º: cónyuge sin rentas, con el límite de 1.000 euros.
  input spouse_contributions content money
  input spouse_net_income content money
  # Art. 55.2: pensiones compensatorias y anualidades por alimentos no fijadas a favor de hijos.
  input spousal_compensation_payments content money
  input alimony_annuities_not_for_children content money
  internal contribution_limit content decimal
  internal income_percentage_limit content decimal
  output total_prevision_social_reduction content money
  output alimony_reduction content money
  output reductions_amount content money

declaration scope NavarreTaxableBases:
  # Art. 55: base liquidable general = parte general menos las reducciones.
  # Art. 56: la base liquidable general negativa se compensa en los cuatro años siguientes.
  input general_tax_base content money
  # Art. 56: la base liquidable general negativa se compensa con las positivas de los cuatro
  # años siguientes.
  input prior_years_negative_taxable_base content money
  # Art. 57: la base liquidable especial del ahorro coincide con la parte especial del ahorro.
  input savings_tax_base content money
  # [sub-scope de la spec congelada; lo declara el Coder] reductions_scope scope NavarreTaxBaseReductions
  internal positive_general_base content decimal
  output general_taxable_base content money
  output savings_taxable_base content money
  output pending_negative_taxable_base content money
```
