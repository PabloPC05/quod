> Module Navarre_real_estate_income

# Decreto Foral Legislativo 4/2008 — artículos 24, 25, 26

## Texto legal literal

###### Artículo 24. Rendimientos íntegros del capital inmobiliario.

Tendrán la consideración de rendimientos íntegros procedentes de la titularidad de bienes inmuebles rústicos y urbanos o de derechos reales que recaigan sobre ellos, todos los que se deriven del arrendamiento o de la constitución o cesión de derechos o facultades de uso o disfrute sobre tales bienes o derechos reales, cualquiera que sea su denominación o naturaleza.

Se computará como rendimiento íntegro el importe que por todos los conceptos deba satisfacer el arrendatario o subarrendatario, el cesionario o el adquirente, incluido, en su caso, el correspondiente a todos aquellos bienes cuyo uso resulte cedido junto al inmueble, excluido el Impuesto sobre el Valor Añadido.

###### Artículo 25. Rendimiento neto del capital inmobiliario.

1\. El rendimiento neto del capital inmobiliario será el resultado de disminuir el rendimiento íntegro en el importe de los gastos necesarios para su obtención, así como en el importe del deterioro sufrido por el uso o transcurso del tiempo en los bienes o derechos de los que procedan los rendimientos, en las condiciones que reglamentariamente se determinen.

El importe total a deducir no podrá exceder, para cada bien o derecho, de la cuantía de los respectivos rendimientos íntegros obtenidos por el arrendamiento o cesión del inmueble o derecho. El exceso se podrá deducir en los cuatro años inmediatos y sucesivos, conjuntamente con los del periodo impositivo correspondiente, y con el límite señalado en este apartado. Si el mencionado exceso concurre con gastos del periodo impositivo éstos se aplicarán en primer lugar.

2\. El rendimiento neto positivo calculado con arreglo a lo dispuesto en el apartado anterior se reducirá:

a) Un 70 por ciento, cuando proceda del arrendamiento de viviendas intermediado a través de la sociedad pública instrumental regulada en el artículo 13 de la Ley Foral 10/2010, de 10 de mayo, del Derecho a la Vivienda en Navarra, y en el artículo 77 del Decreto Foral 61/2013, de 18 de septiembre, por el que se regulan las actuaciones protegibles en materia de vivienda.

El porcentaje de reducción establecido en el párrafo anterior será el 90 por ciento cuando el contrato de arrendamiento recaiga sobre viviendas situadas en una zona de mercado residencial tensionado.

b) Un 50 por ciento, cuando la vivienda esté situada en una zona de mercado residencial tensionado y el rendimiento proceda del arrendamiento con destino a vivienda permanente regulado en el artículo 2 de la Ley 29/1994, de 24 de noviembre, de Arrendamientos Urbanos, excluyéndose, a estos efectos, los arrendamientos por habitaciones.

Para la aplicación de las reducciones establecidas en este apartado 2, será necesario que, a fecha de devengo del impuesto, el contrato de arrendamiento esté debidamente registrado en el Registro de Contratos de Arrendamiento de Vivienda de Navarra previsto en el artículo 90 de la Ley Foral 10/2010, de 10 de mayo del Derecho a la Vivienda en Navarra.

Las reducciones sólo resultarán aplicables respecto de los rendimientos declarados por el sujeto pasivo.

3\. Una vez aplicada, en su caso, la reducción del apartado anterior, los rendimientos netos positivos que se califiquen reglamentariamente como obtenidos de forma notoriamente irregular en el tiempo o se hayan generado en un periodo superior a dos años se reducirán en un 30 por 100. Los rendimientos íntegros a los que se podrá aplicar esta reducción no podrán superar la cuantía de 300.000 euros. Al exceso sobre este importe no se le aplicará reducción alguna. En ningún caso será aplicable esta reducción si los rendimientos se cobran de forma fraccionada.

###### Artículo 26. Usufructo en caso de parentesco.

En los supuestos de constitución de derechos de usufructo sobre inmuebles a favor del cónyuge, pareja estable o parientes hasta el tercer grado inclusive, incluidos los afines, el rendimiento neto no podrá ser inferior al valor del mismo a efectos del Impuesto sobre Sucesiones y Donaciones, con aplicación, en su caso, a dicho rendimiento de la reducción prevista en el apartado 3 del artículo anterior.

## Modelado

```catala-metadata
declaration scope NavarreRealEstateIncome:
  # Art. 24: todo lo satisfecho por el arrendatario, excluido el IVA.
  input rent_amount content money
  input amounts_paid_by_tenant content money
  input vat_amount content money
  # Art. 25.1: gastos necesarios y deterioro, sin que el total exceda de los rendimientos
  # íntegros de cada bien; el exceso se deduce en los cuatro años siguientes.
  input necessary_expenses content money
  input depreciation content money
  input excess_expenses_from_prior_years content money
  # Art. 25.2: 70 % si el arrendamiento está intermediado por la sociedad pública, 90 % en
  # zona de mercado residencial tensionado y 50 % en vivienda permanente tensionada.
  input housing_intermediated_by_public_company content boolean
  input tensioned_residential_market_zone content boolean
  input permanent_housing_lease content boolean
  # Art. 25.3: reducción del 30 % por irregularidad, con el tope de 300.000 euros.
  input irregular_rental_income content money
  input income_collected_in_installments content boolean
  # Art. 26: usufructo a favor de cónyuge, pareja estable o parientes hasta tercer grado.
  input usufruct_value_for_inheritance_tax content money
  input related_party_degree content integer
  internal gross_amount content decimal
  internal housing_reduction_rate content decimal
  internal irregular_reduction content decimal
  output gross_rental_income content money
  output net_real_estate_income content money
  output excess_expenses_to_carry_forward content money
```

```catala
scope NavarreRealEstateIncome:
  # Art. 24: componer todos los conceptos y excluir el IVA con un único redondeo.
  definition gross_amount equals
    decimal of rent_amount + decimal of amounts_paid_by_tenant - decimal of vat_amount
  definition gross_rental_income equals $1.00 * gross_amount
  # Art. 25.2: lectura provisional de la reducción aplicable; la concurrencia entre letras
  # queda expresamente abierta en N-D-4 del ADR 2C.
  definition housing_reduction_rate equals
    if housing_intermediated_by_public_company and tensioned_residential_market_zone then 90%
    else if housing_intermediated_by_public_company then 70%
    else if tensioned_residential_market_zone and permanent_housing_lease then 50%
    else 0%
  definition irregular_reduction equals
    if income_collected_in_installments or irregular_rental_income <= $0 or gross_rental_income <= $0 then 0.0
    else if irregular_rental_income >= $300,000
      then if gross_rental_income >= $300,000 then 90000.0 else (decimal of gross_rental_income) * 30%
    else if irregular_rental_income >= gross_rental_income then (decimal of gross_rental_income) * 30%
    else (decimal of irregular_rental_income) * 30%
  definition excess_expenses_to_carry_forward equals
    Money.max of
      ((Money.max of (necessary_expenses + depreciation, $0)
        + Money.max of excess_expenses_from_prior_years, $0)
        - Money.max of gross_rental_income, $0),
      $0
  definition net_real_estate_income equals
    let positive_gross equals if gross_amount > 0.0 then gross_amount else 0.0 in
    let current_expense_amount equals necessary_expenses + depreciation in
    let current_expenses equals if current_expense_amount > $0 then decimal of current_expense_amount else 0.0 in
    let current_allowed equals if current_expenses >= positive_gross then positive_gross else current_expenses in
    let prior_available_amount equals positive_gross - current_allowed in
    let prior_available equals if prior_available_amount > 0.0 then prior_available_amount else 0.0 in
    let prior_expenses equals if excess_expenses_from_prior_years > $0 then decimal of excess_expenses_from_prior_years else 0.0 in
    let prior_allowed equals if prior_expenses >= prior_available then prior_available else prior_expenses in
    let net_amount equals positive_gross - current_allowed - prior_allowed in
    let net_before_reductions equals if net_amount > 0.0 then net_amount else 0.0 in
    let net_after_housing_reduction equals
      net_before_reductions * (1.0 - housing_reduction_rate) in
    let net_before_irregular_reduction equals
      if related_party_degree >= 0 and related_party_degree <= 3
      then if net_after_housing_reduction >= decimal of usufruct_value_for_inheritance_tax
           then net_after_housing_reduction
           else decimal of usufruct_value_for_inheritance_tax
      else net_after_housing_reduction in
    let final_amount equals net_before_irregular_reduction - irregular_reduction in
    $1.00 * (if final_amount > 0.0 then final_amount else 0.0)
```
