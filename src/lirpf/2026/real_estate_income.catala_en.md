> Module Real_estate_income
> Using Fiscal_types

# Ley 35/2006 (LIRPF) — Artículos 22, 23 y 24; y Real Decreto 439/2007 (RIRPF) — Artículos 13 a 16

Rendimientos del capital inmobiliario: rendimiento íntegro (art. 22 LIRPF), gastos deducibles
(art. 23.1 LIRPF y arts. 13 y 14 RIRPF), reducciones por arrendamiento de vivienda (art. 23.2
LIRPF) y límite del rendimiento neto cuando el arrendatario es el cónyuge o un pariente (art. 24
LIRPF).

Origen del texto literal (ver `sources/README.md` y `sources/MANIFEST.json`):

- arts. 22 y 23 LIRPF: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`.
- art. 24 LIRPF: `sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md`,
  la redacción vigente durante 2026 (entrada `LIRPF_35_2006_PRE2027_A`, campo `use_for`). La
  nota «Se modifica, con efectos desde 1 de enero de 2027, por el art. 6.3.1 del Real
  Decreto-ley 26/2026» quedó sin efecto por la Resolución de 2 de octubre de 2026, y el párrafo
  del porcentaje medio efectivo que introduce el Real Decreto-ley 29/2026 no rige en 2026.
- arts. 13 a 16 RIRPF: `sources/lirpf_35_2006/2026/BOE-A-2007-6820.md`.

Los tres *scopes* del ticket W1-04 son `RealEstateDeductibleExpenses` (art. 23.1 LIRPF y
arts. 13 y 14 RIRPF), `ResidentialLeaseReduction` (art. 23.2 LIRPF) y `NetRealEstateIncome`
(arts. 22, 23 y 24 LIRPF). Quedan copiados pero no modelados, porque el plan de la Oleada 1 no
les asigna *scope*: la reducción del 30 por ciento del art. 23.3 LIRPF con su límite de 300.000
euros, la definición de rentas del capital inmobiliario notoriamente irregulares del art. 15
RIRPF y el art. 16 RIRPF, suprimido desde el 1 de enero de 2015 (la reducción por arrendamiento
de vivienda vigente es la del art. 23.2 LIRPF que se modela aquí).

## 1. Texto legal

### Artículo 22. Rendimientos íntegros del capital inmobiliario.

1\. Tendrán la consideración de rendimientos íntegros procedentes de la titularidad de bienes inmuebles rústicos y urbanos o de derechos reales que recaigan sobre ellos, todos los que se deriven del arrendamiento o de la constitución o cesión de derechos o facultades de uso o disfrute sobre aquéllos, cualquiera que sea su denominación o naturaleza.

2\. Se computará como rendimiento íntegro el importe que por todos los conceptos deba satisfacer el adquirente, cesionario, arrendatario o subarrendatario, incluido, en su caso, el correspondiente a todos aquellos bienes cedidos con el inmueble y excluido el Impuesto sobre el Valor Añadido o, en su caso, el Impuesto General Indirecto Canario.

### Artículo 23. Gastos deducibles y reducciones.

1\. Para la determinación del rendimiento neto, se deducirán de los rendimientos íntegros los gastos siguientes:

a) Todos los gastos necesarios para la obtención de los rendimientos. Se considerarán gastos necesarios para la obtención de los rendimientos, entre otros, los siguientes:

1.º Los intereses de los capitales ajenos invertidos en la adquisición o mejora del bien, derecho o facultad de uso y disfrute del que procedan los rendimientos, y demás gastos de financiación, así como los gastos de reparación y conservación del inmueble. El importe total a deducir por estos gastos no podrá exceder, para cada bien o derecho, de la cuantía de los rendimientos íntegros obtenidos. El exceso se podrá deducir en los cuatro años siguientes de acuerdo con lo señalado en este número 1.º

2.º Los tributos y recargos no estatales, así como las tasas y recargos estatales, cualquiera que sea su denominación, siempre que incidan sobre los rendimientos computados o sobre el bien o derecho productor de aquéllos y no tengan carácter sancionador.

3.º Los saldos de dudoso cobro en las condiciones que se establezcan reglamentariamente.

4.º Las cantidades devengadas por terceros como consecuencia de servicios personales.

b) Las cantidades destinadas a la amortización del inmueble y de los demás bienes cedidos con éste, siempre que respondan a su depreciación efectiva, en las condiciones que reglamentariamente se determinen. Tratándose de inmuebles, se entiende que la amortización cumple el requisito de efectividad si no excede del resultado de aplicar el 3 por ciento sobre el mayor de los siguientes valores: el coste de adquisición satisfecho o el valor catastral, sin incluir el valor del suelo.

En el supuesto de rendimientos derivados de la titularidad de un derecho o facultad de uso o disfrute, será igualmente deducible en concepto de depreciación, con el límite de los rendimientos íntegros, la parte proporcional del valor de adquisición satisfecho, en las condiciones que reglamentariamente se determinen.

2\. En los supuestos de arrendamiento de bienes inmuebles destinados a vivienda a que se refiere el apartado 1 del artículo 2 de la Ley 29/1994, de 24 de noviembre, de Arrendamientos Urbanos, el rendimiento neto positivo calculado con arreglo a lo dispuesto en el apartado anterior se reducirá:

a) Cuando se hubiera formalizado por el mismo arrendador un nuevo contrato de arrendamiento y no tenga éste, en el momento de la celebración del contrato, la consideración de gran tenedor a que se refiere la letra k) del artículo 3 de la Ley 12/2023, de 24 de mayo, por el derecho a la vivienda:

1.º En el que la renta inicial se hubiera rebajado en más de un 5 por ciento en relación con la última renta del anterior contrato de arrendamiento de la misma vivienda, una vez aplicada, en su caso, la cláusula de actualización anual del contrato anterior:

a´) En un 100 por ciento cuando una vez finalizado el plazo mínimo de cinco años o la última de las prórrogas a que se refieren, respectivamente, los artículos 9 y 10 de la Ley 29/1994, de 24 de noviembre, se hubiera formalizado por el mismo arrendador un nuevo contrato de arrendamiento con el mismo arrendatario.

La misma reducción resultará de aplicación cuando el nuevo contrato de arrendamiento se hubiera celebrado con otro arrendatario, siempre que la citada renta inicial fuera inferior al límite máximo del precio aplicable conforme al sistema de índices de precios de referencia atendiendo a las condiciones y características de la vivienda arrendada y del edificio en que se ubique previsto en la disposición adicional segunda del Real Decreto-ley 7/2019, de 1 de marzo, de medidas urgentes en materia de vivienda y alquiler o valor aplicable, todo ello de acuerdo con la metodología y los criterios establecidos por resolución del Ministerio de Vivienda y Agenda Urbana.

b´) En un 95 por ciento, cuando no dándose el requisito previsto en el párrafo anterior, la vivienda esté situada en una zona de mercado residencial tensionado y el arrendatario tenga una edad comprendida entre 18 y 35 años.

c´) En un 90 por ciento, cuando no dándose los requisitos previstos en los párrafos anteriores, la vivienda esté situada en una zona de mercado residencial tensionado.

d´) En un 85 por ciento, cuando no dándose los requisitos previstos en los párrafos anteriores, el arrendatario tenga una edad comprendida entre 18 y 35 años.

e’) En un 70 por ciento, en los restantes casos no previstos en los párrafos anteriores.

A efectos de aplicar la reducción prevista en las letras b´) y d´) anteriores, cuando existan varios arrendatarios de una misma vivienda, esta reducción se aplicará sobre la parte del rendimiento neto que proporcionalmente corresponda a los arrendatarios que cumplan el requisito de edad referido.

2.º En el que la renta inicial no sea superior a la última renta del anterior contrato de arrendamiento de la misma vivienda, una vez aplicada, en su caso, la cláusula de actualización anual del contrato anterior, en un 50 por ciento.

3.º En el que la renta inicial se hubiera incrementado en relación con la última renta del anterior contrato de arrendamiento de la misma vivienda, una vez aplicada, en su caso, la cláusula de actualización anual del contrato anterior, se reducirá:

a´) En un 40 por ciento, cuando el citado incremento de la renta inicial sea igual o inferior al 5 por ciento.

b´) En un 30 por ciento, cuando el citado incremento de la citada renta inicial fuera superior al 5 por ciento pero igual o inferior al 10 por ciento.

c´) En un 25 por ciento, cuando el citado incremento de la citada renta inicial fuera superior al 10 por ciento pero igual o inferior al 15 por ciento.

d´) En un 20 por ciento, cuando el citado incremento de la citada renta inicial fuera superior al 15 por ciento pero igual o inferior al 20 por ciento.

e´) En un 15 por ciento, cuando el citado incremento de la citada renta inicial fuera superior al 20 por ciento.

b) Cuando el contribuyente hubiera alquilado por primera vez la vivienda y no tenga, en el momento de la celebración del contrato, la consideración de gran tenedor a que se refiere la letra k) del artículo 3 de la Ley 12/2023, de 24 de mayo, por el derecho a la vivienda:

1.º En un 100 por ciento, cuando la citada renta inicial fuera inferior al límite máximo del precio aplicable conforme al sistema de índices de precios de referencia señalado anteriormente, o valor aplicable de acuerdo con la metodología y los criterios establecidos por resolución del Ministerio de Vivienda y Agenda Urbana.

2.º En un 95 por ciento, cuando no dándose el requisito previsto en el párrafo anterior, la vivienda esté situada en una zona de mercado residencial tensionado y el arrendatario tenga una edad comprendida entre 18 y 35 años.

3.º En un 90 por ciento, cuando no dándose los requisitos previstos en los párrafos anteriores, la vivienda esté situada en una zona de mercado residencial tensionado.

4.º En un 85 por ciento, cuando no dándose los requisitos previstos en los párrafos anteriores, el arrendatario tenga una edad comprendida entre 18 y 35 años.

A efectos de aplicar la reducción prevista en los números 2.º y 4.º anteriores, cuando existan varios arrendatarios de una misma vivienda, esta reducción se aplicará sobre la parte del rendimiento neto que proporcionalmente corresponda a los arrendatarios que cumplan el requisito de edad referido.

5.º En un 50 por ciento, cuando la renta sea superior o igual al límite máximo del precio aplicable conforme al sistema de índices de precios de referencia señalado anteriormente o valor aplicable de acuerdo con la metodología y los criterios establecidos por resolución del Ministerio de Vivienda y Agenda Urbana.

c) En un 70 por ciento cuando el arrendatario sea una Administración Pública o entidad sin fines lucrativos a las que sea de aplicación el régimen especial regulado en el título II de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, que destine la vivienda al alquiler social con una renta mensual inferior a la establecida en el programa de ayudas al alquiler del plan estatal de vivienda, o al alojamiento de personas en situación de vulnerabilidad económica a que se refiere la Ley 19/2021, de 20 de diciembre, por la que se establece el ingreso mínimo vital, o cuando la vivienda esté acogida a algún programa público de vivienda o calificación en virtud del cual la Administración competente establezca una limitación en la renta del alquiler.

d) En un 60 por ciento cuando la vivienda hubiera sido objeto de una actuación de rehabilitación en los términos previstos en el apartado 1 del artículo 41 del Reglamento del Impuesto que hubiera finalizado en los dos años anteriores a la fecha de la celebración del contrato de arrendamiento.

Los requisitos señalados en los párrafos anteriores deberán cumplirse en el momento de celebrar el contrato de arrendamiento, siendo la reducción aplicable durante la vigencia del contrato mientras se sigan cumpliendo los mismos. No obstante, la reducción será del 80 por ciento durante el periodo en que, de acuerdo con lo dispuesto en el apartado 1 del artículo 10 de la Ley de Arrendamientos Urbanos, se prorrogue tácitamente el contrato de arrendamiento de vivienda en los supuestos en que la renta inicial no exceda del límite máximo del precio aplicable conforme al sistema de índices de precios de referencia señalado anteriormente o valor aplicable de acuerdo con la metodología y los criterios establecidos por resolución del Ministerio de Vivienda y Agenda Urbana, en el momento de dicha prórroga, siempre que el arrendador no tenga la consideración de gran tenedor a que se refiere la letra k) del artículo 3 de la Ley 12/2023, de 24 de mayo, por el derecho a la vivienda.

En caso de cumplirse los requisitos para aplicar varias de las reducciones señaladas a un mismo rendimiento neto, le resultará de aplicación la reducción de mayor cuantía.

Estas reducciones sólo resultarán aplicables sobre los rendimientos netos positivos que hayan sido calculados por el contribuyente en una autoliquidación presentada antes de que se haya iniciado un procedimiento de verificación de datos, de comprobación limitada o de inspección que incluya en su objeto la comprobación de tales rendimientos.

En ningún caso resultarán de aplicación las reducciones respecto de la parte de los rendimientos netos positivos derivada de ingresos no incluidos o de gastos indebidamente deducidos en la autoliquidación del contribuyente y que se regularicen en alguno de los procedimientos citados en el párrafo anterior, incluso cuando esas circunstancias hayan sido declaradas o aceptadas por el contribuyente durante la tramitación del procedimiento. Tampoco resultarán de aplicación las reducciones en relación con aquellos contratos de arrendamiento que incumplan lo dispuesto en el apartado 6 del artículo 17 de la Ley de Arrendamientos Urbanos.

Las zonas de mercado residencial tensionado a las que podrá resultar de aplicación lo previsto en este apartado serán las recogidas en la resolución que, de acuerdo con lo dispuesto en la legislación estatal en materia de vivienda, apruebe el Ministerio de Vivienda y Agenda Urbana.

3\. Los rendimientos netos con un período de generación superior a dos años, así como los que se califiquen reglamentariamente como obtenidos de forma notoriamente irregular en el tiempo, se reducirán en un 30 por ciento, cuando, en ambos casos, se imputen en un único período impositivo.

La cuantía del rendimiento neto a que se refiere este apartado sobre la que se aplicará la citada reducción no podrá superar el importe de 300.000 euros anuales.

### Artículo 13. Gastos deducibles de los rendimientos del capital inmobiliario.

Tendrán la consideración de gasto deducible para la determinación del rendimiento neto del capital inmobiliario todos los gastos necesarios para su obtención.

En particular, se considerarán incluidos entre los gastos a que se refiere el párrafo anterior:

a) Los intereses de los capitales ajenos invertidos en la adquisición o mejora del bien, derecho o facultad de uso o disfrute del que procedan los rendimientos, y demás gastos de financiación, así como los gastos de reparación y conservación.

A estos efectos, tendrán la consideración de gastos de reparación y conservación:

Los efectuados regularmente con la finalidad de mantener el uso normal de los bienes materiales, como el pintado, revoco o arreglo de instalaciones.

Los de sustitución de elementos, como instalaciones de calefacción, ascensor, puertas de seguridad u otros.

No serán deducibles por este concepto las cantidades destinadas a ampliación o mejora.

El importe total a deducir por los gastos previstos en este apartado a) no podrá exceder, para cada bien o derecho, de la cuantía de los rendimientos íntegros obtenidos.

El exceso se podrá deducir en los cuatro años siguientes, sin que pueda exceder, conjuntamente con los gastos por estos mismos conceptos correspondientes a cada uno de estos años, de la cuantía de los rendimientos íntegros obtenidos en cada uno de los mismos, para cada bien o derecho.

b) Los tributos y recargos no estatales, así como las tasas y recargos estatales, cualquiera que sea su denominación, siempre que incidan sobre los rendimientos computados o sobre los bienes o derechos productores de los mismos y no tengan carácter sancionador.

c) Las cantidades devengadas por terceros en contraprestación directa o indirecta o como consecuencia de servicios personales, tales como los de administración, vigilancia, portería o similares.

d) Los ocasionados por la formalización del arrendamiento, subarriendo, cesión o constitución de derechos y los de defensa de carácter jurídico relativos a los bienes, derechos o rendimientos.

e) Los saldos de dudoso cobro siempre que esta circunstancia quede suficientemente justificada. Se entenderá cumplido este requisito:

1.º Cuando el deudor se halle en situación de concurso.

2.º Cuando entre el momento de la primera gestión de cobro realizada por el contribuyente y el de la finalización del período impositivo hubiesen transcurrido más de seis meses, y no se hubiese producido una renovación de crédito.

Cuando un saldo dudoso fuese cobrado posteriormente a su deducción, se computará como ingreso en el ejercicio en que se produzca dicho cobro.

f) El importe de las primas de contratos de seguro, bien sean de responsabilidad civil, incendio, robo, rotura de cristales u otros de naturaleza análoga, sobre los bienes o derechos productores de los rendimientos.

g) Las cantidades destinadas a servicios o suministros.

h) Las cantidades destinadas a la amortización en las condiciones establecidas en el artículo siguiente de este Reglamento.

### Artículo 14. Gastos de amortización de los rendimientos del capital inmobiliario.

1\. Para la determinación del rendimiento neto del capital inmobiliario, tendrán la consideración de gasto deducible las cantidades destinadas a la amortización del inmueble y de los demás bienes cedidos con el mismo, siempre que respondan a su depreciación efectiva.

2\. Se considerará que las amortizaciones cumplen el requisito de efectividad:

a) Tratándose de inmuebles: cuando, en cada año, no excedan del resultado de aplicar el 3 por ciento sobre el mayor de los siguientes valores: el coste de adquisición satisfecho o el valor catastral, sin incluir en el cómputo el del suelo.

Cuando no se conozca el valor del suelo, éste se calculará prorrateando el coste de adquisición satisfecho entre los valores catastrales del suelo y de la construcción de cada año.

b) Tratándose de bienes de naturaleza mobiliaria, susceptibles de ser utilizados por un período superior al año y cedidos conjuntamente con el inmueble: cuando, en cada año, no excedan del resultado de aplicar a los costes de adquisición satisfechos los coeficientes de amortización determinados de acuerdo con la tabla de amortizaciones simplificada a que se refiere el artículo 30.1.ª de este Reglamento.

3\. En el caso de que los rendimientos procedan de la titularidad de un derecho o facultad de uso o disfrute, podrá amortizarse, con el límite de los rendimientos íntegros de cada derecho, su coste de adquisición satisfecho.

La amortización, en este supuesto, será el resultado de las reglas siguientes:

a) Cuando el derecho o facultad tuviese plazo de duración determinado, el que resulte de dividir el coste de adquisición satisfecho entre el número de años de duración del mismo.

b) Cuando el derecho o facultad fuese vitalicio, el resultado de aplicar al coste de adquisición satisfecho el porcentaje del 3 por ciento.

### Artículo 15. Rendimientos del capital inmobiliario obtenidos de forma notoriamente irregular en el tiempo.

A efectos de la aplicación de la reducción prevista en el artículo 23.3 de la Ley del Impuesto, se consideran rendimientos del capital inmobiliario obtenidos de forma notoriamente irregular en el tiempo, exclusivamente, los siguientes, cuando se imputen en un único período impositivo:

a) Importes obtenidos por el traspaso o la cesión del contrato de arrendamiento de locales de negocio.

b) Indemnizaciones percibidas del arrendatario, subarrendatario o cesionario por daños o desperfectos en el inmueble.

c) Importes obtenidos por la constitución o cesión de derechos de uso o disfrute de carácter vitalicio.

### Artículo 16. Reducción por arrendamiento de vivienda.

**(Suprimido)**

### Artículo 24. Rendimiento en caso de parentesco.

Cuando el adquirente, cesionario, arrendatario o subarrendatario del bien inmueble o del derecho real que recaiga sobre el mismo sea el cónyuge o un pariente, incluidos los afines, hasta el tercer grado inclusive, del contribuyente, el rendimiento neto total no podrá ser inferior al que resulte de las reglas del artículo 85 de esta ley.

## 2. Scope `RealEstateDeductibleExpenses` — gastos deducibles (art. 23.1 LIRPF y arts. 13 y 14 RIRPF)

Este *scope* se aplica **por cada bien o derecho**, porque la LIRPF limita los gastos del número
1.º de la letra a) y la amortización «para cada bien o derecho» y «con el límite de los
rendimientos íntegros»: los importes de entrada son los imputables a ese inmueble o derecho.

`financing_and_repair_expenses` agrupa los intereses de capitales ajenos y demás gastos de
financiación con los de reparación y conservación (art. 23.1.a) 1.º LIRPF y art. 13.a) RIRPF);
`other_necessary_expenses` recoge los gastos necesarios del art. 13.d), f) y g) RIRPF
(formalización, defensa jurídica, primas de seguros y suministros), que la letra a) del art. 13
RIRPF no separa en compartimentos con límite propio.

`claimed_amortization` es la cantidad destinada a la amortización por el contribuyente; el
techo de cada clase de bien sale del art. 14.2 y 14.3 RIRPF. `use_right_term_years` debe ser
mayor que cero cuando se trata de un derecho de duración determinada: una duración nula no es
un supuesto regulado y es error de quien llama al *scope* (`docs/CATALA_1X_SPEC.md` §6).

```catala-metadata
declaration enumeration RealEstateIncomeAsset:
  -- Property
  -- AttachedMovableAsset
  -- UseRight

declaration scope RealEstateDeductibleExpenses:
  input gross_real_estate_income content money
  input financing_and_repair_expenses content money
  input non_state_taxes_and_charges content money
  input doubtful_balances content money
  input doubtful_balances_meet_requirements content boolean
  input third_party_personal_services content money
  input other_necessary_expenses content money
  input claimed_amortization content money
  input asset content RealEstateIncomeAsset
  input acquisition_cost_satisfied content money
  input cadastral_value_excluding_land content money
  input simplified_amortization_coefficient content decimal
  input use_right_term_years content integer
  input use_right_is_lifelong content boolean
  internal greater_property_value content money
  internal use_right_annual_amortization content money
  internal amortization_ceiling content money
  output deductible_financing_and_repair_expenses content money
  output financing_and_repair_carryforward content money
  output deductible_doubtful_balances content money
  output deductible_amortization content money
  output total_deductible_expenses content money
```

```catala
scope RealEstateDeductibleExpenses:
  # Art. 23.1.a) 1.º LIRPF y art. 13.a) RIRPF: los intereses y demás gastos de
  # financiación, reparación y conservación no pueden exceder, para cada bien o
  # derecho, de la cuantía de los rendimientos íntegros obtenidos.
  definition deductible_financing_and_repair_expenses equals
    Money.min of financing_and_repair_expenses, gross_real_estate_income

  # Art. 23.1.a) 1.º LIRPF y art. 13.a) RIRPF: el exceso se podrá deducir en los
  # cuatro años siguientes.
  definition financing_and_repair_carryforward equals
    financing_and_repair_expenses - deductible_financing_and_repair_expenses

  # Art. 23.1.a) 3.º LIRPF y art. 13.e) RIRPF: los saldos de dudoso cobro solo son
  # gasto deducible si la circunstancia queda suficientemente justificada.
  label art_13_e_doubtful_balances_not_justified
  definition deductible_doubtful_balances equals $0

  exception art_13_e_doubtful_balances_not_justified
  definition deductible_doubtful_balances
  under condition doubtful_balances_meet_requirements
  consequence equals doubtful_balances

  # Art. 23.1.b) LIRPF y art. 14.2.a) RIRPF: la amortización del inmueble cumple
  # el requisito de efectividad si no excede del 3 por ciento sobre el mayor del
  # coste de adquisición satisfecho o del valor catastral sin incluir el suelo.
  definition greater_property_value equals
    Money.max of acquisition_cost_satisfied, cadastral_value_excluding_land

  # Art. 14.3 RIRPF: el coste de adquisición de un derecho o facultad de uso o
  # disfrute se divide entre los años de duración y, si es vitalicio, se le
  # aplica el 3 por ciento.
  definition use_right_annual_amortization equals
    if use_right_is_lifelong then acquisition_cost_satisfied * 3%
    else acquisition_cost_satisfied / use_right_term_years

  # Art. 23.1.b) LIRPF y art. 14.2 y 14.3 RIRPF: techo de la amortización según la
  # clase de bien. En el derecho de uso o disfrute, el techo incluye el límite de
  # los rendimientos íntegros de cada derecho.
  definition amortization_ceiling equals
    match asset with pattern
    -- Property: greater_property_value * 3%
    -- AttachedMovableAsset: acquisition_cost_satisfied * simplified_amortization_coefficient
    -- UseRight: Money.min of use_right_annual_amortization, gross_real_estate_income

  definition deductible_amortization equals
    Money.min of claimed_amortization, amortization_ceiling

  definition total_deductible_expenses equals
    deductible_financing_and_repair_expenses
    + non_state_taxes_and_charges
    + third_party_personal_services
    + other_necessary_expenses
    + deductible_doubtful_balances
    + deductible_amortization
```

## 3. Scope `ResidentialLeaseReduction` — reducción por arrendamiento de vivienda (art. 23.2 LIRPF)

El apartado 2 del art. 23 solo reduce «el rendimiento neto positivo» de los arrendamientos de
inmuebles destinados a vivienda del art. 2.1 de la Ley 29/1994, y solo si ese rendimiento lo
calculó el contribuyente en una autoliquidación presentada antes de que se iniciara un
procedimiento de verificación de datos, comprobación limitada o inspección. Esa premisa entra
como hecho (`net_income_self_assessed_before_verification`) porque es una circunstancia del
procedimiento, no un importe. Las exclusiones del párrafo siguiente (parte del rendimiento
derivada de ingresos no incluidos o de gastos indebidamente deducidos que se regularicen, y
contratos que incumplan el art. 17.6 de la Ley de Arrendamientos Urbanos) quedan fuera del
cálculo: no son aritmética de la reducción, sino causa de pérdida de ella, y el *scope* solo
recibe rendimientos netos ya depurados.

`initial_rent_variation_rate` es la variación de la renta inicial respecto de la última renta del
anterior contrato una vez aplicada su cláusula de actualización anual (art. 23.2.a) LIRPF):
negativa cuando la renta se rebaja. `maximum_applicable_price_index_limit` es el límite máximo
del precio aplicable conforme al sistema de índices de precios de referencia del Real
Decreto-ley 7/2019, que la letra a) 1.º a´) y la letra b) 1.º, 2.º, 4.º y 5.º comparan con la
renta inicial.

`age_qualifying_tenant_share` recoge la regla de los párrafos finales de las letras a) y b): con
varios arrendatarios de una misma vivienda, la reducción por edad se aplica solo sobre la parte
del rendimiento neto que proporcionalmente corresponda a los arrendatarios que cumplan el
requisito. Vale `1.0` cuando hay un único arrendatario.

```catala-metadata
declaration scope ResidentialLeaseReduction:
  input net_income_before_reduction content money
  input dwelling_lease content boolean
  input net_income_self_assessed_before_verification content boolean
  input initial_rent content money
  input previous_contract_rent content money
  input new_contract_by_same_lessor content boolean
  input new_contract_with_a_different_tenant content boolean
  input first_lease_of_the_dwelling content boolean
  input landlord_is_gran_tenedor content boolean
  input minimum_term_or_last_extension_completed_with_same_tenant content boolean
  input maximum_applicable_price_index_limit content money
  input dwelling_in_tensioned_residential_market_zone content boolean
  input tenant_age content integer
  input age_qualifying_tenant_share content decimal
  input qualifying_social_housing_arrangement content boolean
  input dwelling_rehabilitated_in_previous_two_years content boolean
  input tacit_extension_of_lease content boolean
  internal initial_rent_variation_rate content decimal
  internal tenant_between_18_and_35 content boolean
  internal reduction_premises_met content boolean
  internal amount_under_letter_a_number_1 content money
  internal rate_under_letter_a_number_3 content decimal
  internal amount_under_letter_a content money
  internal amount_under_letter_b content money
  internal amount_under_letter_b_gated content money
  internal amount_under_letter_c content money
  internal amount_under_letter_d content money
  internal highest_applicable_reduction content money
  internal reduction_before_premises content money
  output lease_reduction_rate content decimal
  output residential_lease_reduction content money
  output net_income_after_reduction content money
```

```catala
scope ResidentialLeaseReduction:
  definition initial_rent_variation_rate equals
    if previous_contract_rent = $0 then 0.0
    else (initial_rent - previous_contract_rent) / previous_contract_rent

  # «una edad comprendida entre 18 y 35 años» (art. 23.2.a) 1.º b´) y d´) y b) 2.º y 4.º).
  definition tenant_between_18_and_35 equals
    tenant_age >= 18 and tenant_age <= 35

  definition reduction_premises_met equals
    dwelling_lease
    and net_income_before_reduction > $0
    and net_income_self_assessed_before_verification

  # ---- Art. 23.2.a) 1.º LIRPF: renta inicial rebajada en más de un 5 por ciento.
  # El orden de la cadena reproduce el de los párrafos: cada uno exige que no se
  # den los requisitos de los anteriores, y la prioridad la resuelve `exception`.

  label art_23_2_a_1_e_remaining_cases
  definition amount_under_letter_a_number_1 equals
    net_income_before_reduction * 70%

  label art_23_2_a_1_d_young_tenant
  exception art_23_2_a_1_e_remaining_cases
  definition amount_under_letter_a_number_1
  under condition tenant_between_18_and_35
  consequence equals net_income_before_reduction * (age_qualifying_tenant_share * 85%)

  label art_23_2_a_1_c_tensioned_market
  exception art_23_2_a_1_d_young_tenant
  definition amount_under_letter_a_number_1
  under condition dwelling_in_tensioned_residential_market_zone
  consequence equals net_income_before_reduction * 90%

  label art_23_2_a_1_b_tensioned_market_young_tenant
  exception art_23_2_a_1_c_tensioned_market
  definition amount_under_letter_a_number_1
  under condition (dwelling_in_tensioned_residential_market_zone and tenant_between_18_and_35)
  consequence equals net_income_before_reduction * (age_qualifying_tenant_share * 95%)

  label art_23_2_a_1_a_same_tenant_after_minimum_term
  exception art_23_2_a_1_b_tensioned_market_young_tenant
  definition amount_under_letter_a_number_1
  under condition minimum_term_or_last_extension_completed_with_same_tenant
  consequence equals net_income_before_reduction * 100%

  # El mismo 100 por ciento cuando el nuevo contrato se celebra con otro
  # arrendatario y la renta inicial queda por debajo del límite de los índices.
  exception art_23_2_a_1_a_same_tenant_after_minimum_term
  definition amount_under_letter_a_number_1
  under condition
    new_contract_with_a_different_tenant
    and initial_rent < maximum_applicable_price_index_limit
  consequence equals net_income_before_reduction * 100%

  # ---- Art. 23.2.a) 3.º LIRPF: tramos del incremento de la renta inicial.

  label art_23_2_a_3_e_increase_over_20_percent
  definition rate_under_letter_a_number_3 equals 15%

  label art_23_2_a_3_d_increase_up_to_20_percent
  exception art_23_2_a_3_e_increase_over_20_percent
  definition rate_under_letter_a_number_3
  under condition initial_rent_variation_rate <= 20%
  consequence equals 20%

  label art_23_2_a_3_c_increase_up_to_15_percent
  exception art_23_2_a_3_d_increase_up_to_20_percent
  definition rate_under_letter_a_number_3
  under condition initial_rent_variation_rate <= 15%
  consequence equals 25%

  label art_23_2_a_3_b_increase_up_to_10_percent
  exception art_23_2_a_3_c_increase_up_to_15_percent
  definition rate_under_letter_a_number_3
  under condition initial_rent_variation_rate <= 10%
  consequence equals 30%

  exception art_23_2_a_3_b_increase_up_to_10_percent
  definition rate_under_letter_a_number_3
  under condition initial_rent_variation_rate <= 5%
  consequence equals 40%

  # ---- Art. 23.2.a) LIRPF: nuevo contrato del mismo arrendador sin ser gran tenedor.
  definition amount_under_letter_a equals
    if new_contract_by_same_lessor and not landlord_is_gran_tenedor then
      (if initial_rent_variation_rate < -5% then amount_under_letter_a_number_1
       else (if initial_rent_variation_rate <= 0.0 then net_income_before_reduction * 50%
             else net_income_before_reduction * rate_under_letter_a_number_3))
    else $0

  # ---- Art. 23.2.b) LIRPF: vivienda alquilada por primera vez sin ser gran tenedor.

  label art_23_2_b_5_at_or_above_price_index_limit
  definition amount_under_letter_b equals
    net_income_before_reduction * 50%

  label art_23_2_b_4_young_tenant
  exception art_23_2_b_5_at_or_above_price_index_limit
  definition amount_under_letter_b
  under condition tenant_between_18_and_35
  consequence equals net_income_before_reduction * (age_qualifying_tenant_share * 85%)

  label art_23_2_b_3_tensioned_market
  exception art_23_2_b_4_young_tenant
  definition amount_under_letter_b
  under condition dwelling_in_tensioned_residential_market_zone
  consequence equals net_income_before_reduction * 90%

  label art_23_2_b_2_tensioned_market_young_tenant
  exception art_23_2_b_3_tensioned_market
  definition amount_under_letter_b
  under condition (dwelling_in_tensioned_residential_market_zone and tenant_between_18_and_35)
  consequence equals net_income_before_reduction * (age_qualifying_tenant_share * 95%)

  exception art_23_2_b_2_tensioned_market_young_tenant
  definition amount_under_letter_b
  under condition initial_rent < maximum_applicable_price_index_limit
  consequence equals net_income_before_reduction * 100%

  definition amount_under_letter_b_gated equals
    if first_lease_of_the_dwelling and not landlord_is_gran_tenedor then
      amount_under_letter_b
    else $0

  # ---- Art. 23.2.c) LIRPF: arrendatario Administración Pública o entidad sin fines
  # lucrativos que destine la vivienda al alquiler social, al alojamiento de personas
  # en situación de vulnerabilidad económica o a un programa público de vivienda.
  definition amount_under_letter_c equals
    if qualifying_social_housing_arrangement then
      net_income_before_reduction * 70%
    else $0

  # ---- Art. 23.2.d) LIRPF: vivienda rehabilitada en los dos años anteriores.
  definition amount_under_letter_d equals
    if dwelling_rehabilitated_in_previous_two_years then
      net_income_before_reduction * 60%
    else $0

  # ---- Art. 23.2, párrafo final LIRPF: si concurren varias reducciones sobre un
  # mismo rendimiento neto, se aplica la de mayor cuantía.
  definition highest_applicable_reduction equals
    Money.max of (Money.max of amount_under_letter_a, amount_under_letter_b_gated), (Money.max of amount_under_letter_c, amount_under_letter_d)

  label art_23_2_highest_applicable_reduction
  definition reduction_before_premises equals highest_applicable_reduction

  # ---- Art. 23.2, párrafo de la prórroga tácita del art. 10.1 de la Ley de
  # Arrendamientos Urbanos: «No obstante, la reducción será del 80 por ciento
  # durante el periodo en que ... se prorrogue tácitamente el contrato» si la renta
  # inicial no excede del límite de los índices y el arrendador no es gran tenedor.
  exception art_23_2_highest_applicable_reduction
  definition reduction_before_premises
  under condition
    tacit_extension_of_lease
    and initial_rent <= maximum_applicable_price_index_limit
    and not landlord_is_gran_tenedor
  consequence equals net_income_before_reduction * 80%

  label art_23_2_premises_not_met
  definition residential_lease_reduction equals $0

  exception art_23_2_premises_not_met
  definition residential_lease_reduction
  under condition reduction_premises_met
  consequence equals reduction_before_premises

  definition net_income_after_reduction equals
    net_income_before_reduction - residential_lease_reduction

  definition lease_reduction_rate equals
    if net_income_before_reduction = $0 then 0.0
    else residential_lease_reduction / net_income_before_reduction
```

## 4. Scope `NetRealEstateIncome` — rendimiento neto (arts. 22, 23 y 24 LIRPF)

El rendimiento íntegro se calcula con el art. 22.2 LIRPF: el importe que por todos los conceptos
satisface el arrendatario, excluido el Impuesto sobre el Valor Añadido o, en su caso, el Impuesto
General Indirecto Canario. Sobre él actúan los gastos deducibles y, sobre el rendimiento neto
positivo, la reducción por arrendamiento de vivienda.

El art. 24 LIRPF (redacción de 2026) impone un suelo al rendimiento neto cuando el arrendatario
es el cónyuge o un pariente, incluidos los afines, hasta el tercer grado: no podrá ser inferior
al que resulte de las reglas del artículo 85. Ese importe lo calcula el módulo del art. 85
(W1-10, `Imputed_income`) y entra aquí como `imputed_income`, según la regla de aislamiento de la
tanda: los datos de otro ticket entran como `input` con el nombre del glosario.

```catala-metadata
declaration scope NetRealEstateIncome:
  input amount_paid_for_all_concepts content money
  input value_added_tax_or_igic content money
  input financing_and_repair_expenses content money
  input non_state_taxes_and_charges content money
  input doubtful_balances content money
  input doubtful_balances_meet_requirements content boolean
  input third_party_personal_services content money
  input other_necessary_expenses content money
  input claimed_amortization content money
  input asset content RealEstateIncomeAsset
  input acquisition_cost_satisfied content money
  input cadastral_value_excluding_land content money
  input simplified_amortization_coefficient content decimal
  input use_right_term_years content integer
  input use_right_is_lifelong content boolean
  input dwelling_lease content boolean
  input net_income_self_assessed_before_verification content boolean
  input initial_rent content money
  input previous_contract_rent content money
  input new_contract_by_same_lessor content boolean
  input new_contract_with_a_different_tenant content boolean
  input first_lease_of_the_dwelling content boolean
  input landlord_is_gran_tenedor content boolean
  input minimum_term_or_last_extension_completed_with_same_tenant content boolean
  input maximum_applicable_price_index_limit content money
  input dwelling_in_tensioned_residential_market_zone content boolean
  input tenant_age content integer
  input age_qualifying_tenant_share content decimal
  input qualifying_social_housing_arrangement content boolean
  input dwelling_rehabilitated_in_previous_two_years content boolean
  input tacit_extension_of_lease content boolean
  input lessee_is_related_party content boolean
  input imputed_income content money
  deductible_expenses scope RealEstateDeductibleExpenses
  lease_reduction scope ResidentialLeaseReduction
  output gross_real_estate_income content money
  output net_income_before_reduction content money
  output residential_lease_reduction content money
  output net_real_estate_income content money
```

```catala
scope NetRealEstateIncome:
  # Art. 22.2 LIRPF: se computa como rendimiento íntegro el importe que por todos
  # los conceptos deba satisfacer el arrendatario, excluido el IVA o el IGIC.
  definition gross_real_estate_income equals
    amount_paid_for_all_concepts - value_added_tax_or_igic

  definition deductible_expenses.gross_real_estate_income equals
    gross_real_estate_income
  definition deductible_expenses.financing_and_repair_expenses equals
    financing_and_repair_expenses
  definition deductible_expenses.non_state_taxes_and_charges equals
    non_state_taxes_and_charges
  definition deductible_expenses.doubtful_balances equals doubtful_balances
  definition deductible_expenses.doubtful_balances_meet_requirements equals
    doubtful_balances_meet_requirements
  definition deductible_expenses.third_party_personal_services equals
    third_party_personal_services
  definition deductible_expenses.other_necessary_expenses equals other_necessary_expenses
  definition deductible_expenses.claimed_amortization equals claimed_amortization
  definition deductible_expenses.asset equals asset
  definition deductible_expenses.acquisition_cost_satisfied equals
    acquisition_cost_satisfied
  definition deductible_expenses.cadastral_value_excluding_land equals
    cadastral_value_excluding_land
  definition deductible_expenses.simplified_amortization_coefficient equals
    simplified_amortization_coefficient
  definition deductible_expenses.use_right_term_years equals use_right_term_years
  definition deductible_expenses.use_right_is_lifelong equals use_right_is_lifelong

  # Art. 23.1 LIRPF: el rendimiento neto resulta de deducir los gastos del
  # rendimiento íntegro.
  definition net_income_before_reduction equals
    gross_real_estate_income - deductible_expenses.total_deductible_expenses

  definition lease_reduction.net_income_before_reduction equals
    net_income_before_reduction
  definition lease_reduction.dwelling_lease equals dwelling_lease
  definition lease_reduction.net_income_self_assessed_before_verification equals
    net_income_self_assessed_before_verification
  definition lease_reduction.initial_rent equals initial_rent
  definition lease_reduction.previous_contract_rent equals previous_contract_rent
  definition lease_reduction.new_contract_by_same_lessor equals
    new_contract_by_same_lessor
  definition lease_reduction.new_contract_with_a_different_tenant equals
    new_contract_with_a_different_tenant
  definition lease_reduction.first_lease_of_the_dwelling equals first_lease_of_the_dwelling
  definition lease_reduction.landlord_is_gran_tenedor equals landlord_is_gran_tenedor
  definition lease_reduction.minimum_term_or_last_extension_completed_with_same_tenant equals
    minimum_term_or_last_extension_completed_with_same_tenant
  definition lease_reduction.maximum_applicable_price_index_limit equals
    maximum_applicable_price_index_limit
  definition lease_reduction.dwelling_in_tensioned_residential_market_zone equals
    dwelling_in_tensioned_residential_market_zone
  definition lease_reduction.tenant_age equals tenant_age
  definition lease_reduction.age_qualifying_tenant_share equals
    age_qualifying_tenant_share
  definition lease_reduction.qualifying_social_housing_arrangement equals
    qualifying_social_housing_arrangement
  definition lease_reduction.dwelling_rehabilitated_in_previous_two_years equals
    dwelling_rehabilitated_in_previous_two_years
  definition lease_reduction.tacit_extension_of_lease equals tacit_extension_of_lease

  definition residential_lease_reduction equals
    lease_reduction.residential_lease_reduction

  label art_23_net_income_general_rule
  definition net_real_estate_income equals
    net_income_before_reduction - residential_lease_reduction

  # Art. 24 LIRPF: con arrendatario cónyuge o pariente hasta el tercer grado, el
  # rendimiento neto total no podrá ser inferior al de las reglas del art. 85.
  exception art_23_net_income_general_rule
  definition net_real_estate_income
  under condition
    lessee_is_related_party
    and (net_income_before_reduction - residential_lease_reduction) < imputed_income
  consequence equals imputed_income
```
