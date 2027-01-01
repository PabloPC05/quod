> Using Tax_base_reductions_2025
> Using Fiscal_types
> Using Joint_filing

# Tests de frontera — `Tax_base_reductions_2025` (W1-14, arts. 50 a 55 LIRPF y arts. 49 a 51 RIRPF)

## 0. Cobertura

`PensionPlanReductionLimit` (arts. 51.5 a 51.7, 52.1, 53.1 y 54.1 LIRPF y arts. 49 a 51 RIRPF): el 30 por 100 de la suma de los rendimientos netos del trabajo y de actividades económicas y los 1.500 euros anuales del art. 52.1.a) y b); el cuadro de la aportación máxima del trabajador y la regla del multiplicador 1 por encima de 60.000 euros (art. 52.1.1.º); los incrementos de 8.500 y 4.250 euros y su tope conjunto (art. 52.1 y 1.2.º); el tope de 5.000 euros de las primas a seguros colectivos de dependencia satisfechas por la empresa, dentro del 30 por 100 según el criterio de la AEAT (ADR 088, sección 1.bis), y el de 1.500 euros de las primas de dependencia (art. 51.5); el umbral de 8.000 euros de rentas del cónyuge y el límite de 1.000 euros (art. 51.7); los límites de 10.000 y 24.250 euros y el orden y reparto proporcional de los límites conjuntos (arts. 53.1 y 54.1); y la imputación de las aportaciones de ejercicios anteriores (arts. 52.2 y 51 RIRPF).

`TaxableBases` (art. 50): el orden de las reducciones del apartado 1, la base que no puede resultar negativa, el reparto de la reducción por tributación conjunta con carácter previo y el remanente de la reducción del art. 55 que minora la base imponible del ahorro. La base imponible general puede ser negativa (art. 48.a): el apartado 10 fija que las reducciones se limitan a su parte positiva y que la base negativa se publica intacta para que el art. 50.3 la compense en los cuatro años siguientes.

Cada umbral `u` del texto se prueba en `0`, `u - 0.01`, `u` y `u + 0.01`. Los importes fijos del texto (8.500, 4.250, 5.000) se prueban por sus combinaciones y su tope. El 30 por 100 se redondea a céntimos antes de compararse con 1.500 euros (`docs/CATALA_1X_SPEC.md` §6), así que el cruce de los 5.000 euros de rendimientos se prueba con los rendimientos que dan 1.499,99 y 1.500,00 euros de límite. El criterio de la AEAT sobre el tope del 30 por 100 (ADR 088) se prueba en la sección 1.bis: el ejemplo del Manual práctico de Renta, las fronteras del 30 % frente a 1.500 euros más incrementos, los rendimientos cero, la prima colectiva con y sin margen del 30 % y los rendimientos altos.


## 1. Límite máximo conjunto del art. 52.1

```catala
#[test]
declaration scope Test_No_Rendimientos_Ni_Aportaciones_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_No_Rendimientos_Ni_Aportaciones_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.net_income_percentage_limit = $9,000.00
  assertion unit.prevision_social_limit = $1,500.00
  assertion unit.prevision_social_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Percentage_Limit_Below_1500_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Percentage_Limit_Below_1500_2025:
  definition unit.net_employment_and_business_income equals $4,999.98
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.net_income_percentage_limit = $1,499.99
  assertion unit.prevision_social_limit = $1,499.99
```
```catala
#[test]
declaration scope Test_Percentage_Limit_At_1500_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Percentage_Limit_At_1500_2025:
  definition unit.net_employment_and_business_income equals $5,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.net_income_percentage_limit = $1,500.00
  assertion unit.prevision_social_limit = $1,500.00
```
```catala
#[test]
declaration scope Test_Percentage_Limit_Above_1500_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Percentage_Limit_Above_1500_2025:
  definition unit.net_employment_and_business_income equals $5,000.02
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.net_income_percentage_limit = $1,500.01
  assertion unit.prevision_social_limit = $1,500.00
```
```catala
#[test]
declaration scope Test_Aportacion_Below_Limit_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Aportacion_Below_Limit_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $1,499.99
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.prevision_social_reduction = $1,499.99
```
```catala
#[test]
declaration scope Test_Aportacion_At_Limit_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Aportacion_At_Limit_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $1,500.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.prevision_social_reduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Aportacion_Above_Limit_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Aportacion_Above_Limit_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $1,500.01
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.prevision_social_reduction = $1,500.00
```

## 1.bis. Criterio de la AEAT sobre el tope del 30 por 100 (ADR 088)

El art. 52.1 admite dos lecturas («la menor de a) el 30 por 100 y b) 1.500 euros. Este límite se incrementará en…»). Quod adopta el criterio de la AEAT del ADR 088: el límite máximo conjunto es `min(30 % de los rendimientos, 1.500 + incrementos)` y la prima colectiva de dependencia de la empresa se reduce dentro del 30 por 100 que queda libre, con su tope propio de 5.000 euros. Estos tests fijan ese criterio; los valores se han recalculado a mano sobre el texto del precepto y sobre el ejemplo publicado por la AEAT.

```catala
#[test]
declaration scope Test_Aeat_Manual_Example_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Aeat_Manual_Example_2025:
  # Ejemplo «Aportaciones a sistemas de previsión social» (don S.M.G., retribución flexible)
  # del Manual práctico de Renta de la AEAT, capítulo 13:
  # https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c13-determinacion-renta-contribuyente-sujeta-gravamen/reducciones-base-imponible-general/reducciones-aportaciones-contribuciones-sistemas-prevision-social/normas-comunes-aplicables-aportaciones-sistemas-social/ejemplo-aportaciones-sistemas-prevision-social.html
  # Rendimientos netos 30.500 € (30 % = 9.150 €); contribución empresarial 1.400 €; aportación
  # del trabajador al mismo instrumento 2.300 € (cuadro: 1.250 + 0,25 × (1.400 − 500) = 1.475 €);
  # aportaciones al plan 4.200 € (500 + 1.400 + 2.300); prima colectiva 1.000 €; excesos de 2024
  # 5.000 € (3.500 del plan + 1.500 de la prima). La AEAT limita el conjunto a 9.150 €, reduce
  # primero los 5.000 € arrastrados, reparten los 4.150 € restantes a las aportaciones del plan
  # y dejan la prima en 0 € (remanente trasladable, art. 52.2).
  definition unit.net_employment_and_business_income equals $30,500.00
  definition unit.business_contributions equals $1,400.00
  definition unit.employee_contributions_to_same_instrument equals $2,300.00
  definition unit.gross_employment_income_from_contributing_employer equals $35,000.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $4,200.00
  definition unit.carried_forward_contributions equals $5,000.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $1,000.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.net_income_percentage_limit = $9,150.00
  assertion unit.employee_contribution_cap = $1,475.00
  assertion unit.applicable_increases = $8,500.00
  assertion unit.prevision_social_limit = $9,150.00
  assertion unit.reduction_applied_to_carried_forward_contributions = $5,000.00
  assertion unit.reduction_applied_to_current_year_contributions = $4,150.00
  assertion unit.prevision_social_reduction = $9,150.00
  assertion unit.company_collective_dependency_premium_reduction = $0.00
  assertion unit.total_prevision_social_reduction = $9,150.00
```
```catala
#[test]
declaration scope Test_Incremented_Limit_Percentage_Below_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Incremented_Limit_Percentage_Below_2025:
  # Frontera inferior de la letra b) incrementada (1.500 + 8.500 = 10.000 €): el 30 % queda
  # por debajo y es el que manda. 33.333,30 × 30 % = 9.999,99 € exactos.
  definition unit.net_employment_and_business_income equals $33,333.30
  definition unit.business_contributions equals $1,000.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.net_income_percentage_limit = $9,999.99
  assertion unit.applicable_increases = $8,500.00
  assertion unit.prevision_social_limit = $9,999.99
```
```catala
#[test]
declaration scope Test_Incremented_Limit_Percentage_At_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Incremented_Limit_Percentage_At_2025:
  # Frontera exacta: 33.333,33 × 30 % = 9.999,999 €, que `money` redondea a 10.000,00 €;
  # el límite conjunto es 10.000,00 € por cualquiera de las dos cantidades.
  definition unit.net_employment_and_business_income equals $33,333.33
  definition unit.business_contributions equals $1,000.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.net_income_percentage_limit = $10,000.00
  assertion unit.applicable_increases = $8,500.00
  assertion unit.prevision_social_limit = $10,000.00
```
```catala
#[test]
declaration scope Test_Incremented_Limit_Percentage_Above_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Incremented_Limit_Percentage_Above_2025:
  # Frontera superior: 33.333,37 × 30 % = 10.000,011 €, redondeado a 10.000,01 €; manda la
  # letra b) incrementada (10.000,00 €), no la suma de la lectura anterior (10.000,00 € también
  # aquí, pero por min(10.000,01; 10.000,00) y no por 1.500,00 + 8.500,00).
  definition unit.net_employment_and_business_income equals $33,333.37
  definition unit.business_contributions equals $1,000.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.net_income_percentage_limit = $10,000.01
  assertion unit.applicable_increases = $8,500.00
  assertion unit.prevision_social_limit = $10,000.00
```
```catala
#[test]
declaration scope Test_Zero_Income_With_Increases_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Zero_Income_With_Increases_2025:
  # Rendimientos cero con incremento de 8.500 €: el 30 % es 0 € y topes el total, así que no
  # se reduce nada (la lectura anterior daría min(0; 1.500) + 8.500 = 8.500 € de límite).
  definition unit.net_employment_and_business_income equals $0.00
  definition unit.business_contributions equals $1,000.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $2,000.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.net_income_percentage_limit = $0.00
  assertion unit.applicable_increases = $8,500.00
  assertion unit.prevision_social_limit = $0.00
  assertion unit.prevision_social_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Company_Premium_With_Percentage_Room_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Company_Premium_With_Percentage_Room_2025:
  # Prima colectiva con margen del 30 %: 30.000 € de rendimientos dan 9.000 € de tope y no hay
  # otras reducciones, así que la prima de 1.000 € se reduce entera dentro de su tope de 5.000 €.
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $1,000.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.company_collective_dependency_premium_reduction = $1,000.00
  assertion unit.total_prevision_social_reduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Company_Premium_Without_Percentage_Room_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Company_Premium_Without_Percentage_Room_2025:
  # Prima colectiva sin margen del 30 %: 5.000 € de rendimientos dan 1.500 € de tope, que las
  # aportaciones del plan agotan; la prima queda en 0 € (la lectura anterior la reducía aparte:
  # 1.000 € de prima y 2.500 € de total).
  definition unit.net_employment_and_business_income equals $5,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $2,000.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $1,000.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.prevision_social_limit = $1,500.00
  assertion unit.prevision_social_reduction = $1,500.00
  assertion unit.company_collective_dependency_premium_reduction = $0.00
  assertion unit.total_prevision_social_reduction = $1,500.00
```
```catala
#[test]
declaration scope Test_High_Income_Result_Unchanged_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_High_Income_Result_Unchanged_2025:
  # Rendimientos altos: con 100.000 € el 30 % son 30.000 €, por encima de la letra b)
  # incrementada (10.000 €), así que el resultado no cambia respecto de la lectura anterior
  # (min(30.000; 1.500) + 8.500 = 10.000 € = min(30.000; 10.000)).
  definition unit.net_employment_and_business_income equals $100,000.00
  definition unit.business_contributions equals $1,000.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $12,000.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.net_income_percentage_limit = $30,000.00
  assertion unit.applicable_increases = $8,500.00
  assertion unit.prevision_social_limit = $10,000.00
  assertion unit.prevision_social_reduction = $10,000.00
```

## 2. Cuadro de la aportación máxima del trabajador y multiplicador 1 (art. 52.1.1.º)

```catala
#[test]
declaration scope Test_Employee_Cap_Without_Company_Contribution_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Employee_Cap_Without_Company_Contribution_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $500.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.employee_contribution_cap = $0.00
  assertion unit.applicable_increases = $0.00
```
```catala
#[test]
declaration scope Test_Employee_Cap_At_500_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Employee_Cap_At_500_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $500.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.employee_contribution_cap = $1,250.00
  assertion unit.applicable_increases = $8,500.00
  # ADR 088 (criterio AEAT): con rendimientos de 30.000,00 € el 30 % son 9.000,00 € y la letra b)
  # incrementada es 1.500,00 + 8.500,00 = 10.000,00 €; el límite conjunto es el menor, 9.000,00 €
  # (antes se sumaban los incrementos después del mínimo: 1.500,00 + 8.500,00 = 10.000,00 €).
  assertion unit.prevision_social_limit = $9,000.00
```
```catala
#[test]
declaration scope Test_Employee_Cap_Over_500_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Employee_Cap_Over_500_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $500.01
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.employee_contribution_cap = $1,250.00
```
```catala
#[test]
declaration scope Test_Employee_Cap_At_1500_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Employee_Cap_At_1500_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $1,500.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.employee_contribution_cap = $1,500.00
```
```catala
#[test]
declaration scope Test_Employee_Cap_Over_1500_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Employee_Cap_Over_1500_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $1,500.01
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.employee_contribution_cap = $1,500.01
```
```catala
#[test]
declaration scope Test_Multiplier_One_At_60000_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Multiplier_One_At_60000_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $2,000.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $60,000.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.employee_contribution_cap = $2,000.00
```
```catala
#[test]
declaration scope Test_Multiplier_One_Over_60000_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Multiplier_One_Over_60000_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $2,000.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $60,000.01
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.employee_contribution_cap = $2,000.00
```

## 3. Incrementos del art. 52.1 y su tope conjunto de 8.500 euros

```catala
#[test]
declaration scope Test_Increase_Only_Company_Contribution_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Increase_Only_Company_Contribution_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $4,000.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.applicable_increases = $8,500.00
  # ADR 088 (criterio AEAT): con rendimientos de 30.000,00 € el 30 % son 9.000,00 € y la letra b)
  # incrementada es 1.500,00 + 8.500,00 = 10.000,00 €; el límite conjunto es el menor, 9.000,00 €
  # (antes se sumaban los incrementos después del mínimo: 1.500,00 + 8.500,00 = 10.000,00 €).
  assertion unit.prevision_social_limit = $9,000.00
```
```catala
#[test]
declaration scope Test_Increase_Only_Self_Employed_Plan_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Increase_Only_Self_Employed_Plan_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $1,000.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.applicable_increases = $4,250.00
  assertion unit.prevision_social_limit = $5,750.00
```
```catala
#[test]
declaration scope Test_Increases_Capped_At_8500_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Increases_Capped_At_8500_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $4,000.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $1,000.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.applicable_increases = $8,500.00
  # ADR 088 (criterio AEAT): con rendimientos de 30.000,00 € el 30 % son 9.000,00 € y la letra b)
  # incrementada es 1.500,00 + 8.500,00 = 10.000,00 €; el límite conjunto es el menor, 9.000,00 €
  # (antes se sumaban los incrementos después del mínimo: 1.500,00 + 8.500,00 = 10.000,00 €).
  assertion unit.prevision_social_limit = $9,000.00
```

## 4. Primas de dependencia y seguros colectivos (arts. 51.5 y 52.1, último párrafo)

```catala
#[test]
declaration scope Test_Dependency_Premium_Below_1500_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Dependency_Premium_Below_1500_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $1,499.99
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.dependency_insurance_premium_reduction = $1,499.99
  assertion unit.prevision_social_reduction = $1,499.99
```
```catala
#[test]
declaration scope Test_Dependency_Premium_At_1500_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Dependency_Premium_At_1500_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $1,500.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.dependency_insurance_premium_reduction = $1,500.00
  assertion unit.prevision_social_reduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Dependency_Premium_Above_1500_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Dependency_Premium_Above_1500_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $1,500.01
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.dependency_insurance_premium_reduction = $1,500.00
  assertion unit.prevision_social_reduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Company_Collective_Premium_Below_5000_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Company_Collective_Premium_Below_5000_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $4,999.99
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.company_collective_dependency_premium_reduction = $4,999.99
```
```catala
#[test]
declaration scope Test_Company_Collective_Premium_At_5000_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Company_Collective_Premium_At_5000_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $5,000.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.company_collective_dependency_premium_reduction = $5,000.00
```
```catala
#[test]
declaration scope Test_Company_Collective_Premium_Above_5000_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Company_Collective_Premium_Above_5000_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $5,000.01
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.company_collective_dependency_premium_reduction = $5,000.00
```

## 5. Aportaciones a los sistemas del cónyuge (art. 51.7)

```catala
#[test]
declaration scope Test_Spouse_Income_Below_8000_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Spouse_Income_Below_8000_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $1,000.00
  definition unit.spouse_net_employment_and_business_income equals $7,999.99
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.spouse_prevision_social_reduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Spouse_Income_At_8000_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Spouse_Income_At_8000_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $1,000.00
  definition unit.spouse_net_employment_and_business_income equals $8,000.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.spouse_prevision_social_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Spouse_Income_Above_8000_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Spouse_Income_Above_8000_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $1,000.00
  definition unit.spouse_net_employment_and_business_income equals $8,000.01
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.spouse_prevision_social_reduction = $0.00
```
```catala
#[test]
declaration scope Test_Spouse_Contribution_Below_1000_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Spouse_Contribution_Below_1000_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $999.99
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.spouse_prevision_social_reduction = $999.99
```
```catala
#[test]
declaration scope Test_Spouse_Contribution_Above_1000_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Spouse_Contribution_Above_1000_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $1,000.01
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.spouse_prevision_social_reduction = $1,000.00
```

## 6. Aportaciones de ejercicios anteriores (arts. 52.2 y 51 RIRPF)

```catala
#[test]
declaration scope Test_Carried_Forward_Contributions_First_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Carried_Forward_Contributions_First_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $2,000.00
  definition unit.carried_forward_contributions equals $1,000.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.reduction_applied_to_carried_forward_contributions = $1,000.00
  assertion unit.reduction_applied_to_current_year_contributions = $500.00
  assertion unit.prevision_social_reduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Carried_Forward_Exhausts_Limit_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Carried_Forward_Exhausts_Limit_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $1,000.00
  definition unit.carried_forward_contributions equals $2,000.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.reduction_applied_to_carried_forward_contributions = $1,500.00
  assertion unit.reduction_applied_to_current_year_contributions = $0.00
  assertion unit.prevision_social_reduction = $1,500.00
```

## 7. Sistemas a favor de personas con discapacidad (art. 53.1)

```catala
#[test]
declaration scope Test_Disability_Own_Contribution_Below_24250_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Disability_Own_Contribution_Below_24250_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $24,249.99
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.disability_plan_reduction = $24,249.99
```
```catala
#[test]
declaration scope Test_Disability_Own_Contribution_At_24250_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Disability_Own_Contribution_At_24250_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $24,250.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.disability_plan_reduction = $24,250.00
```
```catala
#[test]
declaration scope Test_Disability_Own_Contribution_Above_24250_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Disability_Own_Contribution_Above_24250_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $24,250.01
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.disability_plan_reduction = $24,250.00
```
```catala
#[test]
declaration scope Test_Disability_Related_Persons_Below_10000_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Disability_Related_Persons_Below_10000_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $9,999.99
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.disability_plan_reduction = $9,999.99
```
```catala
#[test]
declaration scope Test_Disability_Related_Persons_At_10000_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Disability_Related_Persons_At_10000_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $10,000.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.disability_plan_reduction = $10,000.00
```
```catala
#[test]
declaration scope Test_Disability_Related_Persons_Above_10000_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Disability_Related_Persons_Above_10000_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $10,000.01
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.disability_plan_reduction = $10,000.00
```
```catala
#[test]
declaration scope Test_Disability_Own_Contribution_Leaves_No_Room_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Disability_Own_Contribution_Leaves_No_Room_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $24,250.00
  definition unit.disability_plan_contributions_by_related_persons equals $10,000.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.disability_plan_reduction = $24,250.00
```
```catala
#[test]
declaration scope Test_Disability_Joint_Limit_Own_Contributions_First_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Disability_Joint_Limit_Own_Contributions_First_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $24,000.00
  definition unit.disability_plan_contributions_by_related_persons equals $10,000.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.disability_plan_reduction = $24,250.00
```
```catala
#[test]
declaration scope Test_Disability_Joint_Limit_Proportional_Share_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Disability_Joint_Limit_Proportional_Share_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $10,000.00
  definition unit.other_declarants_disability_plan_reductions equals $24,250.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.disability_plan_reduction = $7,080.29
```

## 8. Patrimonios protegidos (art. 54.1)

```catala
#[test]
declaration scope Test_Protected_Patrimony_Below_10000_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Protected_Patrimony_Below_10000_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $9,999.99
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.protected_patrimony_reduction = $9,999.99
```
```catala
#[test]
declaration scope Test_Protected_Patrimony_At_10000_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Protected_Patrimony_At_10000_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $10,000.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.protected_patrimony_reduction = $10,000.00
```
```catala
#[test]
declaration scope Test_Protected_Patrimony_Above_10000_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Protected_Patrimony_Above_10000_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $10,000.01
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.protected_patrimony_reduction = $10,000.00
```
```catala
#[test]
declaration scope Test_Protected_Patrimony_Joint_Limit_Proportional_Share_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Protected_Patrimony_Joint_Limit_Proportional_Share_2025:
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $0.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $10,000.00
  definition unit.other_declarants_protected_patrimony_reductions equals $20,000.00
  assertion unit.protected_patrimony_reduction = $8,083.33
```

## 9. Determinación de las bases liquidables (art. 50)

```catala
#[test]
declaration scope Test_Zero_Bases_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025

scope Test_Zero_Bases_2025:
  definition unit.general_tax_base equals $0.00
  definition unit.savings_tax_base equals $0.00
  definition unit.filing_mode equals Individual
  definition unit.family_unit_modality equals NotInFamilyUnit
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals $0.00
  definition unit.disability_plan_reduction equals $0.00
  definition unit.protected_patrimony_reduction equals $0.00
  definition unit.compensatory_pension_and_alimony_reduction equals $0.00
  definition unit.professional_athletes_mutuality_reduction equals $0.00
  assertion unit.general_taxable_base = $0.00
  assertion unit.savings_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_First_Cent_Base_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025

scope Test_First_Cent_Base_2025:
  # Frontera superior del $0 del art. 50: un céntimo de base imponible general
  # sobrevive a las reducciones del apartado 1, que es lo que la cláusula de no
  # negatividad protege.
  definition unit.general_tax_base equals $0.01
  definition unit.savings_tax_base equals $0.00
  definition unit.filing_mode equals Individual
  definition unit.family_unit_modality equals NotInFamilyUnit
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals $0.00
  definition unit.disability_plan_reduction equals $0.00
  definition unit.protected_patrimony_reduction equals $0.00
  definition unit.compensatory_pension_and_alimony_reduction equals $0.00
  definition unit.professional_athletes_mutuality_reduction equals $0.00
  assertion unit.general_taxable_base = $0.01
  assertion unit.savings_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_Without_Reductions_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025

scope Test_Without_Reductions_2025:
  definition unit.general_tax_base equals $10,000.00
  definition unit.savings_tax_base equals $5,000.00
  definition unit.filing_mode equals Individual
  definition unit.family_unit_modality equals NotInFamilyUnit
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals $0.00
  definition unit.disability_plan_reduction equals $0.00
  definition unit.protected_patrimony_reduction equals $0.00
  definition unit.compensatory_pension_and_alimony_reduction equals $0.00
  definition unit.professional_athletes_mutuality_reduction equals $0.00
  assertion unit.general_taxable_base = $10,000.00
  assertion unit.savings_taxable_base = $5,000.00
  assertion unit.general_reductions_applied = $0.00
```

```catala
#[test]
declaration scope Test_General_Reduction_At_Base_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025

scope Test_General_Reduction_At_Base_2025:
  definition unit.general_tax_base equals $1,500.00
  definition unit.savings_tax_base equals $0.00
  definition unit.filing_mode equals Individual
  definition unit.family_unit_modality equals NotInFamilyUnit
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals $1,500.00
  definition unit.disability_plan_reduction equals $0.00
  definition unit.protected_patrimony_reduction equals $0.00
  definition unit.compensatory_pension_and_alimony_reduction equals $0.00
  definition unit.professional_athletes_mutuality_reduction equals $0.00
  assertion unit.general_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_General_Reduction_Above_Base_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025

scope Test_General_Reduction_Above_Base_2025:
  definition unit.general_tax_base equals $100.00
  definition unit.savings_tax_base equals $1,000.00
  definition unit.filing_mode equals Individual
  definition unit.family_unit_modality equals NotInFamilyUnit
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals $200.00
  definition unit.disability_plan_reduction equals $0.00
  definition unit.protected_patrimony_reduction equals $0.00
  definition unit.compensatory_pension_and_alimony_reduction equals $0.00
  definition unit.professional_athletes_mutuality_reduction equals $0.00
  assertion unit.general_taxable_base = $0.00
  assertion unit.savings_taxable_base = $1,000.00
  assertion unit.general_reductions_applied = $100.00
```

```catala
#[test]
declaration scope Test_Order_Exhausts_Later_Reductions_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025

scope Test_Order_Exhausts_Later_Reductions_2025:
  definition unit.general_tax_base equals $1,000.00
  definition unit.savings_tax_base equals $0.00
  definition unit.filing_mode equals Individual
  definition unit.family_unit_modality equals NotInFamilyUnit
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals $600.00
  definition unit.disability_plan_reduction equals $600.00
  definition unit.protected_patrimony_reduction equals $100.00
  definition unit.compensatory_pension_and_alimony_reduction equals $0.00
  definition unit.professional_athletes_mutuality_reduction equals $0.00
  assertion unit.general_taxable_base = $0.00
  assertion unit.general_reductions_applied = $1,000.00
```

```catala
#[test]
declaration scope Test_Additional_Eleventh_Provision_Last_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025

scope Test_Additional_Eleventh_Provision_Last_2025:
  definition unit.general_tax_base equals $200.00
  definition unit.savings_tax_base equals $0.00
  definition unit.filing_mode equals Individual
  definition unit.family_unit_modality equals NotInFamilyUnit
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals $0.00
  definition unit.disability_plan_reduction equals $300.00
  definition unit.protected_patrimony_reduction equals $0.00
  definition unit.compensatory_pension_and_alimony_reduction equals $0.00
  definition unit.professional_athletes_mutuality_reduction equals $500.00
  assertion unit.general_taxable_base = $0.00
  assertion unit.general_reductions_applied = $200.00
```

```catala
#[test]
declaration scope Test_Art_55_Remaining_Passes_To_Savings_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025

scope Test_Art_55_Remaining_Passes_To_Savings_2025:
  definition unit.general_tax_base equals $500.00
  definition unit.savings_tax_base equals $2,000.00
  definition unit.filing_mode equals Individual
  definition unit.family_unit_modality equals NotInFamilyUnit
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals $0.00
  definition unit.disability_plan_reduction equals $0.00
  definition unit.protected_patrimony_reduction equals $0.00
  definition unit.compensatory_pension_and_alimony_reduction equals $1,000.00
  definition unit.professional_athletes_mutuality_reduction equals $0.00
  assertion unit.general_taxable_base = $0.00
  assertion unit.savings_taxable_base = $1,500.00
  assertion unit.reduction_applied_to_savings_base = $500.00
```

```catala
#[test]
declaration scope Test_Art_55_Remaining_Exceeds_Savings_Base_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025

scope Test_Art_55_Remaining_Exceeds_Savings_Base_2025:
  definition unit.general_tax_base equals $500.00
  definition unit.savings_tax_base equals $300.00
  definition unit.filing_mode equals Individual
  definition unit.family_unit_modality equals NotInFamilyUnit
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals $0.00
  definition unit.disability_plan_reduction equals $0.00
  definition unit.protected_patrimony_reduction equals $0.00
  definition unit.compensatory_pension_and_alimony_reduction equals $2,000.00
  definition unit.professional_athletes_mutuality_reduction equals $0.00
  assertion unit.general_taxable_base = $0.00
  assertion unit.savings_taxable_base = $0.00
  assertion unit.reduction_applied_to_savings_base = $300.00
```

```catala
#[test]
declaration scope Test_Only_Art_55_Minors_Savings_Base_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025

scope Test_Only_Art_55_Minors_Savings_Base_2025:
  definition unit.general_tax_base equals $100.00
  definition unit.savings_tax_base equals $1,000.00
  definition unit.filing_mode equals Individual
  definition unit.family_unit_modality equals NotInFamilyUnit
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals $200.00
  definition unit.disability_plan_reduction equals $0.00
  definition unit.protected_patrimony_reduction equals $0.00
  definition unit.compensatory_pension_and_alimony_reduction equals $0.00
  definition unit.professional_athletes_mutuality_reduction equals $0.00
  assertion unit.general_taxable_base = $0.00
  assertion unit.savings_taxable_base = $1,000.00
  assertion unit.reduction_applied_to_savings_base = $0.00
```

```catala
#[test]
declaration scope Test_Joint_Filing_Spouses_Modality_Applied_First_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025

scope Test_Joint_Filing_Spouses_Modality_Applied_First_2025:
  definition unit.general_tax_base equals $10,000.00
  definition unit.savings_tax_base equals $0.00
  definition unit.filing_mode equals Joint
  definition unit.family_unit_modality equals SpousesModality
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals $1,500.00
  definition unit.disability_plan_reduction equals $0.00
  definition unit.protected_patrimony_reduction equals $0.00
  definition unit.compensatory_pension_and_alimony_reduction equals $0.00
  definition unit.professional_athletes_mutuality_reduction equals $0.00
  assertion unit.general_taxable_base = $5,100.00
  assertion unit.general_reductions_applied = $1,500.00
```

```catala
#[test]
declaration scope Test_Joint_Filing_Parent_And_Children_Modality_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025

scope Test_Joint_Filing_Parent_And_Children_Modality_2025:
  definition unit.general_tax_base equals $10,000.00
  definition unit.savings_tax_base equals $0.00
  definition unit.filing_mode equals Joint
  definition unit.family_unit_modality equals ParentAndChildrenModality
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals $0.00
  definition unit.disability_plan_reduction equals $0.00
  definition unit.protected_patrimony_reduction equals $0.00
  definition unit.compensatory_pension_and_alimony_reduction equals $0.00
  definition unit.professional_athletes_mutuality_reduction equals $0.00
  assertion unit.general_taxable_base = $7,850.00
```

```catala
#[test]
declaration scope Test_Joint_Filing_Cohabitation_Exclusion_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025

scope Test_Joint_Filing_Cohabitation_Exclusion_2025:
  definition unit.general_tax_base equals $10,000.00
  definition unit.savings_tax_base equals $0.00
  definition unit.filing_mode equals Joint
  definition unit.family_unit_modality equals ParentAndChildrenModality
  definition unit.lives_with_parent_of_a_member_child equals true
  definition unit.prevision_social_reduction equals $0.00
  definition unit.disability_plan_reduction equals $0.00
  definition unit.protected_patrimony_reduction equals $0.00
  definition unit.compensatory_pension_and_alimony_reduction equals $0.00
  definition unit.professional_athletes_mutuality_reduction equals $0.00
  assertion unit.general_taxable_base = $10,000.00
```

```catala
#[test]
declaration scope Test_Joint_Filing_Remaining_Passes_To_Savings_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025

scope Test_Joint_Filing_Remaining_Passes_To_Savings_2025:
  definition unit.general_tax_base equals $1,000.00
  definition unit.savings_tax_base equals $5,000.00
  definition unit.filing_mode equals Joint
  definition unit.family_unit_modality equals SpousesModality
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals $0.00
  definition unit.disability_plan_reduction equals $0.00
  definition unit.protected_patrimony_reduction equals $0.00
  definition unit.compensatory_pension_and_alimony_reduction equals $0.00
  definition unit.professional_athletes_mutuality_reduction equals $0.00
  assertion unit.general_taxable_base = $0.00
  assertion unit.savings_taxable_base = $2,600.00
```

```catala
#[test]
declaration scope Test_Individual_Filing_No_Joint_Reduction_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025

scope Test_Individual_Filing_No_Joint_Reduction_2025:
  definition unit.general_tax_base equals $10,000.00
  definition unit.savings_tax_base equals $0.00
  definition unit.filing_mode equals Individual
  definition unit.family_unit_modality equals SpousesModality
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals $0.00
  definition unit.disability_plan_reduction equals $0.00
  definition unit.protected_patrimony_reduction equals $0.00
  definition unit.compensatory_pension_and_alimony_reduction equals $0.00
  definition unit.professional_athletes_mutuality_reduction equals $0.00
  assertion unit.general_taxable_base = $10,000.00
```

## 10. Base imponible general negativa y base del ahorro negativa (arts. 48.a, 49.1 y 50.3)

El art. 48.a integra en la base imponible general «sin limitación alguna» el saldo de los rendimientos y las imputaciones de renta, así que la base imponible general puede ser negativa. El art. 50.1 prohíbe que las reducciones la hagan negativa «como consecuencia de dichas disminuciones», no que conserve un signo que ya traía: cada reducción se limita a la parte positiva de la base que encuentra y la base negativa se publica intacta en `general_taxable_base`, que es el saldo que el art. 50.3 permite compensar en los cuatro años siguientes. La base imponible del ahorro no puede ser negativa (art. 49.1), pero si llegara no admite minoración ni genera remanente falso.

```catala
#[test]
declaration scope Test_Negative_Reductions_Do_Not_Increase_Taxable_Bases_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025

#[test]
declaration scope Test_Mixed_Reductions_Clamp_Negative_Inputs_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025
```

```catala
scope Test_Negative_Reductions_Do_Not_Increase_Taxable_Bases_2025:
  # Las cinco entradas negativas se acotan a cero: ninguna eleva las bases ni
  # el remanente del art. 55 puede aumentar la base del ahorro.
  definition unit.general_tax_base equals $10,000.00
  definition unit.savings_tax_base equals $1,000.00
  definition unit.filing_mode equals Individual
  definition unit.family_unit_modality equals NotInFamilyUnit
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals -$100.00
  definition unit.disability_plan_reduction equals -$200.00
  definition unit.protected_patrimony_reduction equals -$300.00
  definition unit.compensatory_pension_and_alimony_reduction equals -$400.00
  definition unit.professional_athletes_mutuality_reduction equals -$500.00
  assertion unit.general_taxable_base = $10,000.00
  assertion unit.savings_taxable_base = $1,000.00
  assertion unit.general_reductions_applied = $0.00
  assertion unit.reduction_applied_to_savings_base = $0.00

scope Test_Mixed_Reductions_Clamp_Negative_Inputs_2025:
  # Las reducciones positivas se aplican en orden; las negativas, incluida la
  # del art. 55, no elevan la base general ni producen remanente negativo.
  definition unit.general_tax_base equals $5,000.00
  definition unit.savings_tax_base equals $750.00
  definition unit.filing_mode equals Individual
  definition unit.family_unit_modality equals NotInFamilyUnit
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals $1,000.00
  definition unit.disability_plan_reduction equals $500.00
  definition unit.protected_patrimony_reduction equals -$3,000.00
  definition unit.compensatory_pension_and_alimony_reduction equals -$250.00
  definition unit.professional_athletes_mutuality_reduction equals -$400.00
  assertion unit.general_taxable_base = $3,500.00
  assertion unit.savings_taxable_base = $750.00
  assertion unit.general_reductions_applied = $1,500.00
  assertion unit.reduction_applied_to_savings_base = $0.00
```

```catala
#[test]
declaration scope Test_Negative_General_Base_With_Joint_Reduction_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025

#[test]
declaration scope Test_Negative_General_Base_Without_Reductions_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025

#[test]
declaration scope Test_Negative_General_Base_Consumes_No_Art_51_Reduction_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025

#[test]
declaration scope Test_Negative_General_Base_Remainder_Comes_Only_From_Art_55_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025

#[test]
declaration scope Test_Minus_One_Cent_General_Base_Takes_No_Reduction_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025

#[test]
declaration scope Test_Negative_Savings_Base_Takes_No_Reduction_2025:
  output unit scope Tax_base_reductions_2025.TaxableBases2025
```

```catala
scope Test_Negative_General_Base_With_Joint_Reduction_2025:
  # Base general de −5.000 € con la reducción de 3.400 € de la primera modalidad:
  # la base general se conserva y la base del ahorro recibe el remanente íntegro.
  definition unit.general_tax_base equals -$5,000.00
  definition unit.savings_tax_base equals $5,000.00
  definition unit.filing_mode equals Joint
  definition unit.family_unit_modality equals SpousesModality
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals $0.00
  definition unit.disability_plan_reduction equals $0.00
  definition unit.protected_patrimony_reduction equals $0.00
  definition unit.compensatory_pension_and_alimony_reduction equals $0.00
  definition unit.professional_athletes_mutuality_reduction equals $0.00
  assertion unit.general_taxable_base = -$5,000.00
  assertion unit.savings_taxable_base = $1,600.00
  assertion unit.general_reductions_applied = $0.00
  assertion unit.reduction_applied_to_savings_base = $0.00

scope Test_Negative_General_Base_Without_Reductions_2025:
  # El caso del art. 48.a sin ninguna reducción: la base liquidable general
  # negativa se publica tal cual y no se toca la base del ahorro.
  definition unit.general_tax_base equals -$5,000.00
  definition unit.savings_tax_base equals $5,000.00
  definition unit.filing_mode equals Individual
  definition unit.family_unit_modality equals NotInFamilyUnit
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals $0.00
  definition unit.disability_plan_reduction equals $0.00
  definition unit.protected_patrimony_reduction equals $0.00
  definition unit.compensatory_pension_and_alimony_reduction equals $0.00
  definition unit.professional_athletes_mutuality_reduction equals $0.00
  assertion unit.general_taxable_base = -$5,000.00
  assertion unit.savings_taxable_base = $5,000.00
  assertion unit.general_reductions_applied = $0.00

scope Test_Negative_General_Base_Consumes_No_Art_51_Reduction_2025:
  # Ninguna reducción de la cadena del art. 50.1 se aplica sobre la parte
  # negativa de la base: la de 1.500 € del art. 51 queda sin practicar y la base
  # negativa sobrevive.
  definition unit.general_tax_base equals -$5,000.00
  definition unit.savings_tax_base equals $0.00
  definition unit.filing_mode equals Individual
  definition unit.family_unit_modality equals NotInFamilyUnit
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals $1,500.00
  definition unit.disability_plan_reduction equals $0.00
  definition unit.protected_patrimony_reduction equals $0.00
  definition unit.compensatory_pension_and_alimony_reduction equals $0.00
  definition unit.professional_athletes_mutuality_reduction equals $0.00
  assertion unit.general_taxable_base = -$5,000.00
  assertion unit.general_reductions_applied = $0.00

scope Test_Negative_General_Base_Remainder_Comes_Only_From_Art_55_2025:
  # El remanente que minora la base del ahorro es la reducción del art. 55 no
  # aplicada a la base general —1.000 €—, no 1.000 − (−5.000) = 6.000 €.
  definition unit.general_tax_base equals -$5,000.00
  definition unit.savings_tax_base equals $5,000.00
  definition unit.filing_mode equals Individual
  definition unit.family_unit_modality equals NotInFamilyUnit
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals $0.00
  definition unit.disability_plan_reduction equals $0.00
  definition unit.protected_patrimony_reduction equals $0.00
  definition unit.compensatory_pension_and_alimony_reduction equals $1,000.00
  definition unit.professional_athletes_mutuality_reduction equals $0.00
  assertion unit.general_taxable_base = -$5,000.00
  assertion unit.reduction_applied_to_savings_base = $1,000.00
  assertion unit.savings_taxable_base = $4,000.00
  assertion unit.general_reductions_applied = $0.00

scope Test_Minus_One_Cent_General_Base_Takes_No_Reduction_2025:
  # Frontera: un céntimo negativo tampoco admite minoración.
  definition unit.general_tax_base equals -$0.01
  definition unit.savings_tax_base equals $1,000.00
  definition unit.filing_mode equals Individual
  definition unit.family_unit_modality equals NotInFamilyUnit
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals $0.00
  definition unit.disability_plan_reduction equals $0.00
  definition unit.protected_patrimony_reduction equals $0.00
  definition unit.compensatory_pension_and_alimony_reduction equals $1,000.00
  definition unit.professional_athletes_mutuality_reduction equals $0.00
  assertion unit.general_taxable_base = -$0.01
  assertion unit.reduction_applied_to_savings_base = $1,000.00
  assertion unit.savings_taxable_base = $0.00

scope Test_Negative_Savings_Base_Takes_No_Reduction_2025:
  # La base del ahorro negativa no está prevista por el art. 49.1, pero el
  # *scope* no la minora ni genera con ella un remanente falso.
  definition unit.general_tax_base equals $0.00
  definition unit.savings_tax_base equals -$1,000.00
  definition unit.filing_mode equals Individual
  definition unit.family_unit_modality equals NotInFamilyUnit
  definition unit.lives_with_parent_of_a_member_child equals false
  definition unit.prevision_social_reduction equals $0.00
  definition unit.disability_plan_reduction equals $0.00
  definition unit.protected_patrimony_reduction equals $0.00
  definition unit.compensatory_pension_and_alimony_reduction equals $1,000.00
  definition unit.professional_athletes_mutuality_reduction equals $0.00
  assertion unit.general_taxable_base = $0.00
  assertion unit.reduction_applied_to_savings_base = $0.00
  assertion unit.savings_taxable_base = -$1,000.00
```

## Total del art. 51 que llega a la base (Wave Gate 3)

```catala
#[test]
declaration scope Test_Total_Prevision_Social_Reduction_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Total_Prevision_Social_Reduction_2025:
  # 1.500 de aportaciones propias (límite conjunto del art. 52.1) + 1.000 del cónyuge
  # (art. 51.7) + 5.000 de primas colectivas de dependencia (art. 52.1, último párrafo).
  definition unit.net_employment_and_business_income equals $30,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $2,000.00
  definition unit.carried_forward_contributions equals $0.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $6,000.00
  definition unit.spouse_prevision_social_contributions equals $1,200.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.prevision_social_reduction = $1,500.00
  assertion unit.total_prevision_social_reduction = $7,500.00
```

```catala
#[test]
declaration scope Test_Negative_Net_Income_Produces_No_Pension_Reduction_2025:
  output unit scope Tax_base_reductions_2025.PensionPlanReductionLimit2025

scope Test_Negative_Net_Income_Produces_No_Pension_Reduction_2025:
  definition unit.net_employment_and_business_income equals -$10,000.00
  definition unit.business_contributions equals $0.00
  definition unit.employee_contributions_to_same_instrument equals $0.00
  definition unit.gross_employment_income_from_contributing_employer equals $0.00
  definition unit.sectoral_and_own_business_plan_contributions equals $0.00
  definition unit.pension_plan_contributions equals $10,000.00
  definition unit.carried_forward_contributions equals $10,000.00
  definition unit.dependency_insurance_premiums equals $0.00
  definition unit.company_collective_dependency_premiums equals $0.00
  definition unit.spouse_prevision_social_contributions equals $0.00
  definition unit.spouse_net_employment_and_business_income equals $0.00
  definition unit.disability_plan_contributions_by_taxpayer equals $0.00
  definition unit.disability_plan_contributions_by_related_persons equals $0.00
  definition unit.other_declarants_disability_plan_reductions equals $0.00
  definition unit.protected_patrimony_contributions equals $0.00
  definition unit.other_declarants_protected_patrimony_reductions equals $0.00
  assertion unit.net_income_percentage_limit = $0.00
  assertion unit.prevision_social_limit = $0.00
  assertion unit.prevision_social_reduction = $0.00
```
