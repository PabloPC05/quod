> Module LaRioja_young_home_deductions
> Using Fiscal_types

# W2-LR-10 — Deducciones por inversión en vivienda habitual y por arrendamiento de vivienda habitual de los menores de 36 años (art. 32.11 y 32.12)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-10`; artículos: La Rioja 32.11, La Rioja 32.12). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `4113c76e4837d68811e2250c9b012625b6d51b126004de39a55bf58c00c38fe5`) al implementar el bloque `catala`.

```catala-metadata
declaration structure LaRiojaRentalContract:
  # Art. 32.12: «las cantidades no subvencionadas satisfechas en el ejercicio» para el alquiler de
  # la vivienda habitual, ya atribuidas al contribuyente.
  data non_subsidised_rent_paid content money
  # Art. 32.12, segundo inciso: «siempre y cuando la vivienda habitual se encuentre situada en uno
  # de los pequeños municipios enumerados en el anexo I de esta ley».
  data housing_in_small_municipality content boolean

declaration scope LaRiojaYoungHomeInvestmentDeduction:
  # Art. 32.11.1 y 32.11.2: «podrán deducir el 15 % de las cantidades satisfechas en el periodo de
  # que se trate por la adquisición o rehabilitación de la vivienda ... La base máxima de esta
  # deducción será de 9.000 euros anuales y estará constituida por las cantidades satisfechas para
  # la adquisición o rehabilitación de la vivienda, incluidos los gastos originados que hayan
  # corrido a cargo del adquirente y, en el caso de financiación ajena, la amortización, los
  # intereses ... y demás gastos derivados de la misma».
  input amounts_satisfied content money
  # «Los contribuyentes menores de 36 años a fecha de devengo del impuesto».
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 32.11.3: «incompatible con las establecidas en los apartados a) y b) de la disposición
  # transitoria 1.ª ..., para aquellos jóvenes que hubieran adquirido o rehabilitado su vivienda
  # antes del día 1 de enero de 2013, los cuales seguirán aplicándose las previstas en la
  # disposición transitoria 1.ª a) y b)».
  input transitional_home_deduction_applies content boolean
  # Art. 32.11.4: el límite de base liquidable de la letra común (W2-LR-03).
  input income_limit_met content boolean
  internal young_taxpayer content boolean
  internal maximum_base content money
  internal deduction_base content money
  output young_home_investment_deduction content money

declaration scope LaRiojaYoungHomeRentDeduction:
  # Art. 32.12: el 10 % con «límite anual de 300 € por contrato de arrendamiento» o el 20 % con
  # «límite anual de 400 € por contrato» cuando la vivienda está en un municipio del anexo I; «la
  # deducción total aplicada no podrá exceder de 400 euros» (Manual de Renta 2025).
  input rental_contracts content list of LaRiojaRentalContract
  # «Que el contribuyente no haya cumplido los 36 años de edad a la fecha de devengo del
  # impuesto. En caso de tributación conjunta el requisito de la edad habrá de cumplirlo al menos
  # uno de los cónyuges».
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 32.12.4.º: «Que el contribuyente no tenga derecho durante el mismo periodo impositivo a
  # deducción alguna por inversión en vivienda habitual».
  input home_investment_deduction_applies content boolean
  # Art. 32.12.5.º: el límite de base liquidable de la letra común (W2-LR-03).
  input income_limit_met content boolean
  # «Cuando dos contribuyentes tengan derecho a la aplicación de la deducción, el importe total,
  # sin exceder del límite establecido por contrato de arrendamiento, se prorrateará por partes
  # iguales». Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  internal young_taxpayer content boolean
  # Importe por contrato y total en `decimal`, con el tope de 400 euros antes del reparto.
  internal contract_amounts content list of decimal
  internal deduction_total content decimal
  output young_home_rent_deduction content money
```
