> Using Navarre_scale
> Using Fiscal_math

# Tests (Oracle) — W2-NA-26 Escalas general y del ahorro, y anualidades por alimentos

Valores calculados manualmente a partir de las escalas de los arts. 59.1 y 60 y de los límites del art. 59.3, en `sources/ccaa/2026/navarra/BON-n-2008-90013.md`. Los importes de cuota se redondean una vez al céntimo al final.


```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_Savings6k_Zero:
  output result scope Navarre_scale.NavarreSavingsScale
scope Test_Oracle_Navarre_W2NA26_Savings6k_Zero:
  # Art. 60: 20% hasta 6.000 euros; el céntimo siguiente inicia el tramo al 22%.
  definition result.savings_taxable_base equals $0.00
  assertion result.savings_gross_tax = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_Savings6k_Below6000:
  output result scope Navarre_scale.NavarreSavingsScale
scope Test_Oracle_Navarre_W2NA26_Savings6k_Below6000:
  # Art. 60: 20% hasta 6.000 euros; el céntimo siguiente inicia el tramo al 22%.
  definition result.savings_taxable_base equals $5,999.99
  assertion result.savings_gross_tax = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_Savings6k_At6000:
  output result scope Navarre_scale.NavarreSavingsScale
scope Test_Oracle_Navarre_W2NA26_Savings6k_At6000:
  # Art. 60: 20% hasta 6.000 euros; el céntimo siguiente inicia el tramo al 22%.
  definition result.savings_taxable_base equals $6,000.00
  assertion result.savings_gross_tax = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_Savings6k_Above6000:
  output result scope Navarre_scale.NavarreSavingsScale
scope Test_Oracle_Navarre_W2NA26_Savings6k_Above6000:
  # Art. 60: 20% hasta 6.000 euros; el céntimo siguiente inicia el tramo al 22%.
  definition result.savings_taxable_base equals $6,000.01
  assertion result.savings_gross_tax = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_Annuity6k_Zero:
  output result scope Navarre_scale.NavarreGeneralScale
scope Test_Oracle_Navarre_W2NA26_Annuity6k_Zero:
  # Art. 59.3: el límite de 6.000 euros se aplica por hijo; se calcula por separado la escala sobre anualidad y resto.
  definition result.general_taxable_base equals $20,000.00
  definition result.alimentary_annuities_to_children equals $0.00
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals false
  definition result.annuity_justified_by_bank_document equals true
  assertion result.general_gross_tax = $4,297.88
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_Annuity6k_Below6000:
  output result scope Navarre_scale.NavarreGeneralScale
scope Test_Oracle_Navarre_W2NA26_Annuity6k_Below6000:
  # Art. 59.3: el límite de 6.000 euros se aplica por hijo; se calcula por separado la escala sobre anualidad y resto.
  definition result.general_taxable_base equals $20,000.00
  definition result.alimentary_annuities_to_children equals $5,999.99
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals false
  definition result.annuity_justified_by_bank_document equals true
  assertion result.general_gross_tax = $3,716.66
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_Annuity6k_At6000:
  output result scope Navarre_scale.NavarreGeneralScale
scope Test_Oracle_Navarre_W2NA26_Annuity6k_At6000:
  # Art. 59.3: el límite de 6.000 euros se aplica por hijo; se calcula por separado la escala sobre anualidad y resto.
  definition result.general_taxable_base equals $20,000.00
  definition result.alimentary_annuities_to_children equals $6,000.00
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals false
  definition result.annuity_justified_by_bank_document equals true
  assertion result.general_gross_tax = $3,716.66
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_Annuity6k_Above6000:
  output result scope Navarre_scale.NavarreGeneralScale
scope Test_Oracle_Navarre_W2NA26_Annuity6k_Above6000:
  # Art. 59.3: el límite de 6.000 euros se aplica por hijo; se calcula por separado la escala sobre anualidad y resto.
  definition result.general_taxable_base equals $20,000.00
  definition result.alimentary_annuities_to_children equals $6,000.01
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals false
  definition result.annuity_justified_by_bank_document equals true
  assertion result.general_gross_tax = $3,716.66
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_Annuity8k_Zero:
  output result scope Navarre_scale.NavarreGeneralScale
scope Test_Oracle_Navarre_W2NA26_Annuity8k_Zero:
  # Art. 59.3: el límite anual de anualidad es 8.000 euros por hijo con discapacidad igual o superior al 33%.
  definition result.general_taxable_base equals $20,000.00
  definition result.alimentary_annuities_to_children equals $0.00
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals true
  definition result.annuity_justified_by_bank_document equals true
  assertion result.general_gross_tax = $4,297.88
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_Annuity8k_Below8000:
  output result scope Navarre_scale.NavarreGeneralScale
scope Test_Oracle_Navarre_W2NA26_Annuity8k_Below8000:
  # Art. 59.3: el límite anual de anualidad es 8.000 euros por hijo con discapacidad igual o superior al 33%.
  definition result.general_taxable_base equals $20,000.00
  definition result.alimentary_annuities_to_children equals $7,999.99
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals true
  definition result.annuity_justified_by_bank_document equals true
  assertion result.general_gross_tax = $3,656.66
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_Annuity8k_At8000:
  output result scope Navarre_scale.NavarreGeneralScale
scope Test_Oracle_Navarre_W2NA26_Annuity8k_At8000:
  # Art. 59.3: el límite anual de anualidad es 8.000 euros por hijo con discapacidad igual o superior al 33%.
  definition result.general_taxable_base equals $20,000.00
  definition result.alimentary_annuities_to_children equals $8,000.00
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals true
  definition result.annuity_justified_by_bank_document equals true
  assertion result.general_gross_tax = $3,656.66
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_Annuity8k_Above8000:
  output result scope Navarre_scale.NavarreGeneralScale
scope Test_Oracle_Navarre_W2NA26_Annuity8k_Above8000:
  # Art. 59.3: el límite anual de anualidad es 8.000 euros por hijo con discapacidad igual o superior al 33%.
  definition result.general_taxable_base equals $20,000.00
  definition result.alimentary_annuities_to_children equals $8,000.01
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals true
  definition result.annuity_justified_by_bank_document equals true
  assertion result.general_gross_tax = $3,656.66
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_GeneralScale_Negative:
  output result scope Navarre_scale.NavarreGeneralScale
scope Test_Oracle_Navarre_W2NA26_GeneralScale_Negative:
  # Art. 59.1: cuota íntegra acumulada publicada para el límite de tramo; la base negativa no genera cuota.
  definition result.general_taxable_base equals -$1.00
  definition result.alimentary_annuities_to_children equals $0.00
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals false
  definition result.annuity_justified_by_bank_document equals false
  assertion result.general_gross_tax = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_GeneralScale_At4458:
  output result scope Navarre_scale.NavarreGeneralScale
scope Test_Oracle_Navarre_W2NA26_GeneralScale_At4458:
  # Art. 59.1: cuota íntegra acumulada publicada para el límite de tramo; la base negativa no genera cuota.
  definition result.general_taxable_base equals $4,458.00
  definition result.alimentary_annuities_to_children equals $0.00
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals false
  definition result.annuity_justified_by_bank_document equals false
  assertion result.general_gross_tax = $579.54
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_GeneralScale_At10030:
  output result scope Navarre_scale.NavarreGeneralScale
scope Test_Oracle_Navarre_W2NA26_GeneralScale_At10030:
  # Art. 59.1: cuota íntegra acumulada publicada para el límite de tramo; la base negativa no genera cuota.
  definition result.general_taxable_base equals $10,030.00
  definition result.alimentary_annuities_to_children equals $0.00
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals false
  definition result.annuity_justified_by_bank_document equals false
  assertion result.general_gross_tax = $1,805.38
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_GeneralScale_At21175:
  output result scope Navarre_scale.NavarreGeneralScale
scope Test_Oracle_Navarre_W2NA26_GeneralScale_At21175:
  # Art. 59.1: cuota íntegra acumulada publicada para el límite de tramo; la base negativa no genera cuota.
  definition result.general_taxable_base equals $21,175.00
  definition result.alimentary_annuities_to_children equals $0.00
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals false
  definition result.annuity_justified_by_bank_document equals false
  assertion result.general_gross_tax = $4,591.63
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_GeneralScale_At35663:
  output result scope Navarre_scale.NavarreGeneralScale
scope Test_Oracle_Navarre_W2NA26_GeneralScale_At35663:
  # Art. 59.1: cuota íntegra acumulada publicada para el límite de tramo; la base negativa no genera cuota.
  definition result.general_taxable_base equals $35,663.00
  definition result.alimentary_annuities_to_children equals $0.00
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals false
  definition result.annuity_justified_by_bank_document equals false
  assertion result.general_gross_tax = $8,648.27
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_GeneralScale_At51266:
  output result scope Navarre_scale.NavarreGeneralScale
scope Test_Oracle_Navarre_W2NA26_GeneralScale_At51266:
  # Art. 59.1: cuota íntegra acumulada publicada para el límite de tramo; la base negativa no genera cuota.
  definition result.general_taxable_base equals $51,266.00
  definition result.alimentary_annuities_to_children equals $0.00
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals false
  definition result.annuity_justified_by_bank_document equals false
  assertion result.general_gross_tax = $14,343.37
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_GeneralScale_At66869:
  output result scope Navarre_scale.NavarreGeneralScale
scope Test_Oracle_Navarre_W2NA26_GeneralScale_At66869:
  # Art. 59.1: cuota íntegra acumulada publicada para el límite de tramo; la base negativa no genera cuota.
  definition result.general_taxable_base equals $66,869.00
  definition result.alimentary_annuities_to_children equals $0.00
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals false
  definition result.annuity_justified_by_bank_document equals false
  assertion result.general_gross_tax = $20,818.61
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_GeneralScale_At89159:
  output result scope Navarre_scale.NavarreGeneralScale
scope Test_Oracle_Navarre_W2NA26_GeneralScale_At89159:
  # Art. 59.1: cuota íntegra acumulada publicada para el límite de tramo; la base negativa no genera cuota.
  definition result.general_taxable_base equals $89,159.00
  definition result.alimentary_annuities_to_children equals $0.00
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals false
  definition result.annuity_justified_by_bank_document equals false
  assertion result.general_gross_tax = $30,626.21
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_GeneralScale_At139310:
  output result scope Navarre_scale.NavarreGeneralScale
scope Test_Oracle_Navarre_W2NA26_GeneralScale_At139310:
  # Art. 59.1: cuota íntegra acumulada publicada para el límite de tramo; la base negativa no genera cuota.
  definition result.general_taxable_base equals $139,310.00
  definition result.alimentary_annuities_to_children equals $0.00
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals false
  definition result.annuity_justified_by_bank_document equals false
  assertion result.general_gross_tax = $54,197.18
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_GeneralScale_At195034:
  output result scope Navarre_scale.NavarreGeneralScale
scope Test_Oracle_Navarre_W2NA26_GeneralScale_At195034:
  # Art. 59.1: cuota íntegra acumulada publicada para el límite de tramo; la base negativa no genera cuota.
  definition result.general_taxable_base equals $195,034.00
  definition result.alimentary_annuities_to_children equals $0.00
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals false
  definition result.annuity_justified_by_bank_document equals false
  assertion result.general_gross_tax = $81,501.94
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA26_GeneralScale_At334344:
  output result scope Navarre_scale.NavarreGeneralScale
scope Test_Oracle_Navarre_W2NA26_GeneralScale_At334344:
  # Art. 59.1: cuota íntegra acumulada publicada para el límite de tramo; la base negativa no genera cuota.
  definition result.general_taxable_base equals $334,344.00
  definition result.alimentary_annuities_to_children equals $0.00
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals false
  definition result.annuity_justified_by_bank_document equals false
  assertion result.general_gross_tax = $151,853.49
```