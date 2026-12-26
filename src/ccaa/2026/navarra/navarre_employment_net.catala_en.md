> Module Navarre_employment_net
> Using Fiscal_types

# Decreto Foral Legislativo 4/2008 (Navarra) — artículos 17 y 18: rendimiento neto del trabajo

Texto literal del articulado fijado en `sources/ccaa/2026/navarra/BON-n-2008-90013.md`.
Se omiten las notas editoriales de consolidación, que no forman parte del texto legal.

El *scope* calcula exclusivamente la reducción del 30 % que representa `irregular_employment_income`
y que supera el período de generación indicado. Las demás reducciones del art. 17.2 requieren
hechos que no forman parte de la interfaz congelada. El límite reglamentario de colegios
profesionales y el requisito declarativo del art. 18.2 llegan resueltos por el llamador.

```catala-metadata
declaration scope NavarreEmploymentNet:
  # Art. 17.1: rendimiento neto = íntegro menos gastos deducibles.
  input employment_income_gross content money
  input social_security_contributions content money
  input professional_body_fees content money
  # Art. 18.1.c): gastos de defensa jurídica, con el límite de 300 euros anuales.
  input legal_defence_expenses content money
  # Art. 17.2: reducción del 30 % por irregularidad, con el tope de 300.000 euros.
  input irregular_employment_income content money
  input generation_period_years content decimal
  internal deductible_expenses content decimal
  internal irregular_reduction content decimal
  output deductible_employment_expenses content money
  output employment_income_reduction content money
  output net_employment_income content money
```

```catala
scope NavarreEmploymentNet:
  definition deductible_expenses equals (decimal of social_security_contributions) + (decimal of professional_body_fees) + (decimal of (Money.min of (legal_defence_expenses, $300.00)))
  definition deductible_employment_expenses equals $1.00 * deductible_expenses

  label no_irregular_employment_reduction_art_17_2_a
  definition irregular_reduction equals 0.0
  label irregular_employment_reduction_art_17_2_a
  exception no_irregular_employment_reduction_art_17_2_a
  definition irregular_reduction
  under condition generation_period_years > 2.0
  consequence equals 0.30 * (decimal of (Money.min of (irregular_employment_income, $300,000.00)))
  definition employment_income_reduction equals $1.00 * irregular_reduction

  definition net_employment_income equals employment_income_gross - deductible_employment_expenses - employment_income_reduction
```

## Modelado

Los gastos de defensa jurídica se limitan a 300 euros. Las cuotas profesionales recibidas como
entrada ya cumplen el límite reglamentario y la condición del art. 18.2. La reducción del 30 % solo
se activa cuando el período de generación es superior a dos años; el importe sometido a reducción
se limita a 300.000 euros. El resto de reducciones del art. 17.2 no se calcula con esta interfaz.

## Artículo 17. Rendimiento neto del trabajo

###### Artículo 17. Rendimiento neto del trabajo.

1\. El rendimiento neto del trabajo será el resultado de disminuir el rendimiento íntegro en el importe de los gastos deducibles a los que se refiere el artículo siguiente.

2\. Los rendimientos íntegros se computarán en su totalidad, excepto que les sea de aplicación alguna de las reducciones siguientes:

a) El 30 por 100, en el caso de rendimientos distintos de los previstos en el artículo 14.2.a) que tengan un periodo de generación superior a dos años y que no se obtengan de forma periódica o recurrente, así como aquellos que se califiquen reglamentariamente como obtenidos de forma notoriamente irregular en el tiempo. Cuando los rendimientos con un periodo de generación superior a dos años se perciban de forma fraccionada, sólo será aplicable la reducción si el cociente resultante de dividir el número de años de generación, computados de fecha a fecha, entre el número de periodos impositivos de fraccionamiento, es superior a dos.

No obstante lo previsto en el primer párrafo, la reducción será aplicable a las prestaciones previstas en el artículo 14.2.a) 1.º y 2.º siempre y cuando vengan reconocidas por sentencia judicial y correspondan a más de dos años, computados desde la fecha en que se reconoce el derecho a la prestación hasta la fecha de la sentencia.

Los rendimientos íntegros a los que se podrá aplicar esta reducción no podrán superar la cuantía de 300.000 euros. Al exceso sobre este importe no se le aplicará reducción alguna. A efectos de este cómputo la cuantía total de los rendimientos íntegros vendrá determinada por la suma aritmética de los rendimientos del trabajo procedentes de la propia empresa o de otras empresas del grupo de sociedades en las que concurran las circunstancias previstas en el artículo 42 del Código de Comercio, incluyendo las cantidades que en su caso pudieran estar exentas, y con independencia del número de periodos impositivos a los que se imputen.

b) El 40 por 100, en el caso de las prestaciones contempladas en el artículo 14.2.a).1.ª y 2.ª, siempre que hayan transcurrido dos años desde la primera aportación.

c) El 50 por 100, en el caso de rendimientos derivados de prestaciones de seguros de dependencia y de prestaciones por invalidez, en los términos y grados que se fijen reglamentariamente, en los supuestos a los que se refiere el artículo 14.2.a).

d) El 70 por 100, en el caso de rendimientos derivados de prestaciones por fallecimiento de contratos de seguro de vida, en los que el riesgo asegurado sea únicamente la muerte o invalidez, en los supuestos contemplados en el artículo 14.2.a).5.ª

3\. Las reducciones previstas en el apartado anterior no se aplicarán a las prestaciones a que se refiere el artículo 14.2.a) de esta Ley Foral, cuando se perciban en forma de renta, ni a las contribuciones empresariales imputadas que reduzcan la base imponible, de acuerdo al artículo 55.1 de esta Ley Foral.







###### Artículo 18. Gastos deducibles.

1\. Tendrán la consideración de gastos deducibles exclusivamente los siguientes:

a) Las cotizaciones a la Seguridad Social, las obligatorias de funcionarios a las Mutualidades Generales y las detracciones por derechos pasivos y cotizaciones a los Colegios de Huérfanos o Instituciones similares.

b) Las cuotas satisfechas por el sujeto pasivo a Colegios Profesionales, en la parte que corresponda a los fines esenciales de estas instituciones, cuando la pertenencia a los mismos sea obligatoria para el ejercicio de la actividad de que los rendimientos procedan y con el límite que reglamentariamente se establezca.

c) Los gastos de defensa jurídica derivados directamente de litigios suscitados en la relación del contribuyente con la persona o entidad de la que percibe o vaya a percibir los rendimientos del trabajo, con el límite de 300 euros anuales.

2\. La deducción de los gastos a que se refiere el apartado 1.b) estará condicionada a que las cuotas satisfechas por los sujetos pasivos figuren en las declaraciones presentadas por los colegios profesionales ante la administración tributaria en los modelos establecidos en la normativa tributaria.
