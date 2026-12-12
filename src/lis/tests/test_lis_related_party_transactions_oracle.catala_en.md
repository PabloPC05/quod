> Using Lis_related_party_transactions

# Tests (Oracle) — W4-IS-04 Operaciones vinculadas: límite de gastos financieros, valoración y ajuste del art. 18.11

Escenarios independientes de los arts. 16, 17 y 18 de la LIS 27/2014, calculados a mano desde el
texto fijado y la `catala-metadata` congelada (huella
`206f9c2e7775b169aa21dc5a3f3f6f6ef26867c5d875da6c1deabf669ac43324`, recongelada por
`docs/ADR/025-arbitraje-sociedades-is04-is05.md` §1.8 en
`637171cfdf9377887f937089e8e6e33fcf9c1218c124d8112bcfe3ef5b60a0d4`: ningún puerto cambia, solo
los comentarios que fijan el contrato). Este fichero prueba el
contrato de los seis `scopes` con lo que la ley manda, no con la implementación del Coder: si un
caso falla, el hallazgo es del módulo o de la spec, y se escala con el cierre JSON.

Norma fijada: `sources/lis_27_2014/2026/BOE-A-2014-12328.md` (`BOE-A-2014-12328`, commit
`c6bcc005446b5bcac10ac4994040d0e6d7af09c1`) [LIS_27_2014]. Las notas de consolidación del BOE
(`<small>…</small>`) no se reproducen: este fichero no es un módulo y no aportan nada al cálculo.

## 1. Texto legal operativo

Art. 16.1, 16.2, 16.4, 16.5 y 16.6, líneas 830–868:

```text
1\. Los gastos financieros netos serán deducibles con el límite del 30 por ciento del beneficio operativo del ejercicio.

En todo caso, serán deducibles gastos financieros netos del período impositivo por importe de 1 millón de euros.

2\. En el caso de que los gastos financieros netos del período impositivo no alcanzaran el límite establecido en el apartado 1 de este artículo, la diferencia entre el citado límite y los gastos financieros netos del período impositivo se adicionará al límite previsto en el apartado 1 de este artículo, respecto de la deducción de gastos financieros netos en los períodos impositivos que concluyan en los cinco años inmediatos y sucesivos, hasta que se deduzca dicha diferencia.

4\. Si el período impositivo de la entidad tuviera una duración inferior al año, el importe previsto en el párrafo cuarto del apartado 1 de este artículo será el resultado de multiplicar 1 millón de euros por la proporción existente entre la duración del período impositivo respecto del año.

El límite previsto en este apartado no resultará de aplicación en el período impositivo en que se adquieran las participaciones en el capital o fondos propios de entidades si la adquisición se financia con deuda, como máximo, en un 70 por ciento del precio de adquisición.

6\. La limitación prevista en este artículo no resultará de aplicación:

a) A las entidades de crédito y aseguradoras. A estos efectos, recibirán el tratamiento de las entidades de crédito aquellas entidades cuyos derechos de voto correspondan, directa o indirectamente, íntegramente a aquellas, y cuya única actividad consista en la emisión y colocación en el mercado de instrumentos financieros para reforzar el capital regulatorio y la financiación de tales entidades.

b) En el período impositivo en que se produzca la extinción de la entidad, salvo que la misma sea consecuencia de una operación de reestructuración.
```

Art. 17.5, 17.6 y 17.10, líneas 872–932:

```text
5\. En los supuestos previstos en las letras a), b), c) y d) del apartado anterior, la entidad transmitente integrará en su base imponible la diferencia entre el valor de mercado de los elementos transmitidos y su valor fiscal.

6\. En la reducción de capital con devolución de aportaciones se integrará en la base imponible de los socios el exceso del valor de mercado de los elementos recibidos sobre el valor fiscal de la participación.

10\. La reducción de capital cuya finalidad sea diferente a la devolución de aportaciones no determinará para los socios rentas, positivas o negativas, integrables en la base imponible.
```

Art. 18.3, líneas 934–990:

```text
3\. Las personas o entidades vinculadas, con objeto de justificar que las operaciones efectuadas se han valorado por su valor de mercado, deberán mantener a disposición de la Administración tributaria, de acuerdo con principios de proporcionalidad y suficiencia, la documentación específica que se establezca reglamentariamente.

Dicha documentación tendrá un contenido simplificado en relación con las personas o entidades vinculadas cuyo importe neto de la cifra de negocios, definido en los términos establecidos en el artículo 101 de esta Ley, sea inferior a 45 millones de euros.

La documentación específica no será exigible:

d) A las operaciones realizadas con la misma persona o entidad vinculada, siempre que el importe de la contraprestación del conjunto de operaciones no supere los 250.000 euros, de acuerdo con el valor de mercado.
```

Art. 18.11, líneas 1063–1077:

```text
11\. En aquellas operaciones en las que se determine que el valor convenido es distinto del valor de mercado, la diferencia entre ambos valores tendrá, para las personas o entidades vinculadas, el tratamiento fiscal que corresponda a la naturaleza de las rentas puestas de manifiesto como consecuencia de la existencia de dicha diferencia.

a) Cuando la diferencia fuese a favor del socio o partícipe, la parte de la misma que se corresponda con el porcentaje de participación en la entidad se considerará como retribución de fondos propios para la entidad y como participación en beneficios para el socio. La parte de la diferencia que no se corresponda con aquel porcentaje, tendrá para la entidad la consideración de retribución de fondos propios y para el socio o partícipe de utilidad percibida de una entidad por la condición de socio, accionista, asociado o partícipe.

b) Cuando la diferencia fuese a favor de la entidad, la parte de la diferencia que se corresponda con el porcentaje de participación en la misma tendrá la consideración de aportación del socio o partícipe a los fondos propios de la entidad, y aumentará el valor de adquisición de la participación del socio o partícipe. La parte de la diferencia que no se corresponda con el porcentaje de participación en la entidad, tendrá la consideración de renta para la entidad, y de liberalidad para el socio o partícipe.
```

## 2. Reglas que se deducen del texto (y de los ADR que las cierran)

1. **Art. 16.1 — el límite aplicable es el mayor de dos importes legales.** «con el límite del 30 por
   ciento del beneficio operativo» y «En todo caso, serán deducibles … por importe de 1 millón de
   euros». ADR 011 §4 cierra la lectura: el máximo de los dos, no la suma. Los dos importes son
   legales y ya están redondeados, de modo que el máximo no añade redondeo (ADR 003 §3.c.2). Se
   prueba el techo del 30 por ciento, el del millón y el caso en que el millón salva un beneficio
   operativo nulo. `net_financial_expenses` llega **ya depurado** de los gastos no deducibles de
   las letras g) y h) del art. 15 y del art. 15 bis, como exige la definición del apartado: el
   llamador los resta en el módulo del art. 15 y volver a restarlos aquí sería una doble
   minoración (ADR 025 §1.7).
2. **Art. 16.1 — el 30 por ciento se redondea una sola vez.** Es un producto único sobre `money`: con
   un beneficio operativo de $3,333,333.33 el 30 por ciento exacto es 999.999,999 y se convierte en
   **$1,000,000.00** al céntimo más próximo, mitad al alza (ADR 003 §3.d).
3. **Art. 16.2 — la diferencia no se deduce, se arrastra.** «la diferencia entre el citado límite y
   los gastos financieros netos del período impositivo se adicionará al límite … en los períodos
   impositivos que concluyan en los cinco años inmediatos y sucesivos». Sale por
   `unused_limit_to_carry_forward` y solo existe mientras los gastos netos no alcancen el límite: con
   los gastos por encima del techo vale $0.00.
4. **Art. 16.4 — el millón se prorratea por días sobre 365.** ADR 011 §7 fija el denominador («365
   días», el que el art. 29.1 escribe expresamente). Con 182 días el millón prorrateado es
   1.000.000 × 182 ÷ 365 = 498.630,136986… → **$498,630.14**.
5. **Art. 16.5 — el límite adicional del 30 por ciento de la entidad adquirente no se reconstruye.**
   ADR 011 §10: el booleano dice que el límite no se aplica cuando la deuda no supera el 70 por
   ciento del precio, pero el importe del límite adicional no se reconstruye porque el texto lo
   refiere al «beneficio operativo de la propia entidad que realizó dicha adquisición», que es un
   dato. Por eso el techo efectivo es el del art. 16.1 con el booleano en los dos valores.
6. **Art. 16.6 — sin limitación, todo es deducible y no hay límite que arrastrar.** «La limitación
   prevista en este artículo no resultará de aplicación»: la entidad de crédito o aseguradora y el
   período de extinción deducen los gastos financieros netos sin techo, y el art. 16.2 —que adiciona
   una diferencia *del* límite— no tiene objeto, de modo que `unused_limit_to_carry_forward` es $0.00.
7. **Art. 16.1 — suelo $0 en la deducción y en el no deducible.** Unos gastos financieros netos
   negativos (los ingresos por cesión de capitales propios superan los gastos) no generan una
   deducción negativa: la deducción vale $0.00 y el importe no deducible también (ADR 003 §4.1).
8. **Art. 17.5 — la diferencia es una renta con signo.** «la entidad transmitente integrará en su base
   imponible **la diferencia** entre el valor de mercado de los elementos transmitidos y su valor
   fiscal». No es una deducción, así que el suelo $0 de ADR 003 §4.1 no la alcanza: si el valor de
   mercado es inferior al fiscal, la diferencia negativa se integra (es una pérdida). Se prueba en
   −$0.01 y en −$20,000.00. ADR 025 §1.6 lo cierra expresamente y contrasta con el art. 17.6, que
   integra «el exceso» y por eso sí se acota en $0.00.
9. **Art. 17.6 — «el exceso» sí tiene suelo.** El texto integra «el exceso del valor de mercado de los
   elementos recibidos sobre el valor fiscal de la participación»: si el valor de mercado no supera al
   fiscal no hay exceso y la renta es $0.00, no un importe negativo.
10. **Art. 17.10 — la reducción que no devuelve aportaciones no genera renta.** «no determinará para
    los socios rentas, positivas o negativas»: $0.00 con cualquier valor de mercado y cualquier valor
    fiscal de la participación, y ese $0.00 no es un suelo sino la ausencia de renta.
11. **Art. 18.3 — los dos umbrales de la documentación se leen al revés uno del otro.** El contenido
    simplificado exige una cifra de negocios «**inferior** a 45 millones» (estricto: $45,000,000.00 ya
    no lo tiene) y la exención de la letra d) exige que la contraprestación «**no supere** los 250.000
    euros» (no estricto: $250,000.00 sigue exento). ADR 003 §1.1.
12. **Art. 18.3 — la obligación y el contenido son dos cosas distintas.** El párrafo primero impone
    mantener «la documentación específica»; el párrafo segundo dice que «Dicha documentación tendrá un
    contenido simplificado» para las entidades pequeñas. Son dos preguntas independientes: si la
    documentación es exigible (párrafo primero y cuarto, con las exenciones del grupo de consolidación
    y de los 250.000 euros) y si su contenido es simplificado (párrafo segundo, con las cinco
    operaciones que nunca lo admiten). ADR 025 §1.1 fija qué salida recoge cada pregunta:
    `specific_documentation_required` es la exigibilidad de la documentación del párrafo primero
    —la que el precepto llama «la documentación específica»— y vale **verdadero también cuando el
    contenido exigido es el simplificado**; es el párrafo cuarto, y solo él, el que la declara no
    exigible, mientras que el tercero únicamente niega el contenido simplificado. La oposición
    «específica / simplificada» no está en el texto: el párrafo segundo habla de «un contenido
    simplificado» de *dicha* documentación. El art. 18.3 tiene tres estados y no dos:
    (i) supuesto del párrafo cuarto → las dos salidas falsas; (ii) exigible con el contenido del
    párrafo segundo → las dos verdaderas; (iii) exigible con el contenido general → específica
    verdadera y simplificada falsa.
13. **Art. 18.6 — dos cortes estrictos y dos no estrictos.** «más del 75 por ciento de los ingresos»
    (a) es estricto: 0,75 exacto no cumple. «no sea inferior al 75 por ciento del resultado previo» (b)
    no lo es: 0,75 exacto sí cumple. Y en c) 2.º, «no sea inferior a 1,5 veces el salario medio» y «no
    podrá ser inferior a 5 veces el Indicador Público de Renta de Efectos Múltiples» tampoco son
    estrictos: el mínimo exacto cumple.
14. **Art. 18.6 — el mínimo por socio es un producto único.** 1,5 × $30,000.01 = 45.000,015 →
    **$45,000.02** (mitad al alza, ADR 003 §3.d), y el mínimo con el IPREM es 5 × $7,200.00 =
    **$36,000.00**. Un salario medio de $0.00 no revienta el cálculo: el mínimo es $0.00.
15. **Art. 18.11 — el reparto es una diferencia con dos direcciones y tres naturalezas.** La letra
    a) (diferencia a favor del socio, esto es, valor convenido por encima del de mercado) dice dos
    cosas sobre la entidad y dos sobre el socio. Para **la entidad** las dos partes de la diferencia
    son «retribución de fondos propios»: la que «se corresponda con el porcentaje de participación»
    lo es de forma expresa y la que no se corresponde con aquel porcentaje «tendrá para la entidad la
    consideración de retribución de fondos propios» también. Para **el socio** el porcentaje sí
    separa: la parte proporcional es «participación en beneficios» y el resto «utilidad percibida …
    por la condición de socio». La letra b) (diferencia a favor de la entidad) invierte las
    naturalezas: la parte proporcional es una «aportación del socio … a los fondos propios» —que no
    tiene salida en este scope— y el resto es «renta para la entidad» y «liberalidad para el socio».
    De ahí el resultado que se asevera: con la diferencia a favor del socio,
    `own_funds_remuneration_amount` es la **diferencia entera** y el porcentaje solo reparte el lado
    del socio; con la diferencia a favor de la entidad, `own_funds_remuneration_amount` es $0.00 y
    `partner_liberality_amount` es el resto. El tramo del porcentaje es un producto único y el otro
    tramo suma con él la diferencia exacta, sin un segundo redondeo.

### 2.1 Los `internal` no son aseverables

La spec congelada declara `internal` en estos seis `scopes` (`thirty_percent_limit`,
`million_euro_limit`, `applicable_financial_expense_limit`, `simplified_documentation_applicable`,
`minimum_remuneration_per_partner`, `difference_favouring_partner` y `difference_favouring_entity`).
Un test de Catala no puede definir ni aseverar un `internal` de un subscope, así que cada uno se
prueba **por la salida**: los importes de los escenarios están elegidos para que el resultado
distinga la lectura correcta de sus vecinas (el millón en $999,999.99, $1,000,000.00 y
$1,000,000.01; el 30 por ciento en 5.999.999,99, 6.000.000,00 y 6.000.000,01; el período de 182 días
frente al año completo).

## 3. Scope `LisNetFinancialExpensesDeduction` — art. 16

Beneficio operativo de $20,000,000.00 y período de 365 días salvo donde se diga otra cosa: el 30 por
ciento del beneficio operativo son $6,000,000.00 y el millón prorrateado es $1,000,000.00, de modo
que el límite aplicable es $6,000,000.00 y todo el tramo del millón queda por debajo.

### 3.1 El techo del 30 por ciento en sus tres literales

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_16_Thirty_Percent_Minus_One_Cent:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_Oracle_LIS_W4IS04_16_Thirty_Percent_Minus_One_Cent:
  # u − 0,01. Límite: 30 % × 20.000.000,00 = 6.000.000,00; millón: 1.000.000,00 × 365 ÷ 365.
  # Gastos 5.999.999,99, un céntimo por debajo: deducible 5.999.999,99 y el céntimo que queda hasta
  # el límite es la diferencia del art. 16.2 (6.000.000,00 − 5.999.999,99).
  definition result.net_financial_expenses equals $5,999,999.99
  definition result.operating_profit equals $20,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals true
  assertion result.deductible_net_financial_expenses = $5,999,999.99
  assertion result.non_deductible_net_financial_expenses = $0.00
  assertion result.unused_limit_to_carry_forward = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_16_Thirty_Percent_Exact:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_Oracle_LIS_W4IS04_16_Thirty_Percent_Exact:
  # u exacto: gastos 6.000.000,00 = límite del 30 por ciento. Se deduce todo y no queda diferencia
  # que adicionar al límite de los cinco años siguientes (art. 16.2: «no alcanzaran el límite»).
  definition result.net_financial_expenses equals $6,000,000.00
  definition result.operating_profit equals $20,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals true
  assertion result.deductible_net_financial_expenses = $6,000,000.00
  assertion result.non_deductible_net_financial_expenses = $0.00
  assertion result.unused_limit_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_16_Thirty_Percent_Plus_One_Cent:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_Oracle_LIS_W4IS04_16_Thirty_Percent_Plus_One_Cent:
  # u + 0,01: gastos 6.000.000,01 frente al techo de 6.000.000,00. El céntimo sobrante no es
  # deducible del período y tampoco genera diferencia a favor del art. 16.2.
  definition result.net_financial_expenses equals $6,000,000.01
  definition result.operating_profit equals $20,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals true
  assertion result.deductible_net_financial_expenses = $6,000,000.00
  assertion result.non_deductible_net_financial_expenses = $0.01
  assertion result.unused_limit_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_16_Below_Limit_Base_Case:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_Oracle_LIS_W4IS04_16_Below_Limit_Base_Case:
  # Caso base del art. 16.1 sin frontera: gastos 4.000.000,00 por debajo del techo de 6.000.000,00.
  # La diferencia 6.000.000,00 − 4.000.000,00 = 2.000.000,00 es la del art. 16.2.
  definition result.net_financial_expenses equals $4,000,000.00
  definition result.operating_profit equals $20,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals true
  assertion result.deductible_net_financial_expenses = $4,000,000.00
  assertion result.non_deductible_net_financial_expenses = $0.00
  assertion result.unused_limit_to_carry_forward = $2,000,000.00
```

### 3.2 El techo del millón (beneficio operativo de $1,000,000.00: el 30 por ciento son $300,000.00)

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_16_Million_Minus_One_Cent:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_Oracle_LIS_W4IS04_16_Million_Minus_One_Cent:
  # u − 0,01 del umbral del millón. Límite: max(30 % × 1.000.000,00 = 300.000,00;
  # 1.000.000,00 × 365 ÷ 365 = 1.000.000,00) = 1.000.000,00, porque el art. 16.1 dice «en todo
  # caso» (ADR 011 §4). Gastos 999.999,99: deducible íntegro y 0,01 de diferencia del art. 16.2.
  definition result.net_financial_expenses equals $999,999.99
  definition result.operating_profit equals $1,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals true
  assertion result.deductible_net_financial_expenses = $999,999.99
  assertion result.non_deductible_net_financial_expenses = $0.00
  assertion result.unused_limit_to_carry_forward = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_16_Million_Exact:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_Oracle_LIS_W4IS04_16_Million_Exact:
  # u exacto del millón: gastos 1.000.000,00 con el límite en 1.000.000,00. Nada que arrastrar.
  definition result.net_financial_expenses equals $1,000,000.00
  definition result.operating_profit equals $1,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals true
  assertion result.deductible_net_financial_expenses = $1,000,000.00
  assertion result.non_deductible_net_financial_expenses = $0.00
  assertion result.unused_limit_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_16_Million_Plus_One_Cent:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_Oracle_LIS_W4IS04_16_Million_Plus_One_Cent:
  # u + 0,01 del millón: gastos 1.000.000,01 frente al límite de 1.000.000,00. Si el módulo sumara
  # el porcentaje y el millón (en vez del máximo) el deducible sería 1.300.000,00 y este caso lo
  # delata.
  definition result.net_financial_expenses equals $1,000,000.01
  definition result.operating_profit equals $1,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals true
  assertion result.deductible_net_financial_expenses = $1,000,000.00
  assertion result.non_deductible_net_financial_expenses = $0.01
  assertion result.unused_limit_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_16_Million_Floor_With_Zero_Operating_Profit:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_Oracle_LIS_W4IS04_16_Million_Floor_With_Zero_Operating_Profit:
  # El supuesto que ADR 011 §4 usa para descartar la lectura acumulativa: con beneficio operativo
  # nulo el 30 por ciento vale 0,00 y el «en todo caso» del art. 16.1 sigue deduciendo hasta el
  # millón. Gastos 500.000,00: deducible íntegro y 500.000,00 de diferencia del art. 16.2.
  definition result.net_financial_expenses equals $500,000.00
  definition result.operating_profit equals $0.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals true
  assertion result.deductible_net_financial_expenses = $500,000.00
  assertion result.non_deductible_net_financial_expenses = $0.00
  assertion result.unused_limit_to_carry_forward = $500,000.00
```

### 3.3 El cero y el céntimo en los gastos financieros netos

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_16_Zero_Net_Financial_Expenses:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_Oracle_LIS_W4IS04_16_Zero_Net_Financial_Expenses:
  # $0 en gastos: no hay nada que deducir, nada que dejar de deducir y el límite entero (30 % ×
  # 20.000.000,00 = 6.000.000,00) queda como diferencia del art. 16.2.
  definition result.net_financial_expenses equals $0.00
  definition result.operating_profit equals $20,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals true
  assertion result.deductible_net_financial_expenses = $0.00
  assertion result.non_deductible_net_financial_expenses = $0.00
  assertion result.unused_limit_to_carry_forward = $6,000,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_16_One_Cent_Net_Financial_Expenses:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_Oracle_LIS_W4IS04_16_One_Cent_Net_Financial_Expenses:
  # $0,01 en gastos: el céntimo es deducible entero y la diferencia del art. 16.2 es
  # 6.000.000,00 − 0,01 = 5.999.999,99. El importe literal de un céntimo es el otro extremo de la
  # frontera del $0.
  definition result.net_financial_expenses equals $0.01
  definition result.operating_profit equals $20,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals true
  assertion result.deductible_net_financial_expenses = $0.01
  assertion result.non_deductible_net_financial_expenses = $0.00
  assertion result.unused_limit_to_carry_forward = $5,999,999.99
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_16_Negative_Net_Financial_Expenses:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_Oracle_LIS_W4IS04_16_Negative_Net_Financial_Expenses:
  # Clase de entrada negative_money. El art. 16.1 define los gastos financieros netos como el
  # «exceso de gastos financieros respecto de los ingresos derivados de la cesión a terceros de
  # capitales propios»: si los ingresos superan a los gastos el exceso es negativo y no hay
  # deducción. Ni la deducción ni el importe no deducible pueden ser negativos (ADR 003 §4.1); la
  # diferencia del art. 16.2 con un importe negativo no la fija el texto y no se asevera.
  definition result.net_financial_expenses equals -$500,000.00
  definition result.operating_profit equals $20,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals true
  assertion result.deductible_net_financial_expenses = $0.00
  assertion result.non_deductible_net_financial_expenses = $0.00
```

### 3.4 El prorrateo del millón por la duración del período (art. 16.4)

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_16_Period_Of_182_Days:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_Oracle_LIS_W4IS04_16_Period_Of_182_Days:
  # Art. 16.4 con 182 días y ADR 011 §7 (365 días): millón prorrateado = 1.000.000,00 × 182 ÷ 365 =
  # 498.630,136986… → $498,630.14, que supera al 30 % × 1.000.000,00 = 300.000,00. Gastos
  # 400.000,00: deducible íntegro y diferencia del art. 16.2 = 498.630,14 − 400.000,00 = 98.630,14.
  # Sin prorratear el límite sería 1.000.000,00 y la diferencia 600.000,00.
  definition result.net_financial_expenses equals $400,000.00
  definition result.operating_profit equals $1,000,000.00
  definition result.tax_period_days equals 182
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals true
  assertion result.deductible_net_financial_expenses = $400,000.00
  assertion result.non_deductible_net_financial_expenses = $0.00
  assertion result.unused_limit_to_carry_forward = $98,630.14
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_16_Zero_Day_Period:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_Oracle_LIS_W4IS04_16_Zero_Day_Period:
  # Divisor a cero por el lado de los días: un período de 0 días con beneficio operativo nulo deja
  # los dos sumandos del límite en 0,00, así que no se deduce nada y no hay límite que arrastrar.
  # El dato es una precondición del llamador (ADR 003 §4.4) y el scope no puede reventar.
  definition result.net_financial_expenses equals $500,000.00
  definition result.operating_profit equals $0.00
  definition result.tax_period_days equals 0
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals true
  assertion result.deductible_net_financial_expenses = $0.00
  assertion result.non_deductible_net_financial_expenses = $500,000.00
  assertion result.unused_limit_to_carry_forward = $0.00
```

### 3.5 El 30 por ciento de un beneficio operativo con fracción de céntimo

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_16_Thirty_Percent_Rounds_Half_Up:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_Oracle_LIS_W4IS04_16_Thirty_Percent_Rounds_Half_Up:
  # 30 % × 3.333.333,33 = 999.999,999 → $1,000,000.00 con un solo redondeo (ADR 003 §3.d); el
  # millón prorrateado también es 1.000.000,00, así que el límite es el mismo por los dos lados.
  # Gastos 1.200.000,00: 1.000.000,00 deducibles y 200.000,00 no deducibles. Un truncamiento daría
  # 999.999,99 de deducible y 200.000,01 de no deducible.
  definition result.net_financial_expenses equals $1,200,000.00
  definition result.operating_profit equals $3,333,333.33
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals true
  assertion result.deductible_net_financial_expenses = $1,000,000.00
  assertion result.non_deductible_net_financial_expenses = $200,000.00
  assertion result.unused_limit_to_carry_forward = $0.00
```

### 3.6 Las excepciones del art. 16.6 y el hecho del 16.5

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_16_Credit_Institution_No_Limit:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_Oracle_LIS_W4IS04_16_Credit_Institution_No_Limit:
  # Art. 16.6.a): «La limitación prevista en este artículo no resultará de aplicación» a las
  # entidades de crédito y aseguradoras. Gastos 10.000.000,00 con el techo en 6.000.000,00: se
  # deducen enteros, nada queda no deducible y no hay límite que arrastrar porque el art. 16.2
  # adiciona una diferencia *del* límite.
  definition result.net_financial_expenses equals $10,000,000.00
  definition result.operating_profit equals $20,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals true
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals true
  assertion result.deductible_net_financial_expenses = $10,000,000.00
  assertion result.non_deductible_net_financial_expenses = $0.00
  assertion result.unused_limit_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_16_Entity_Extinction_No_Limit:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_Oracle_LIS_W4IS04_16_Entity_Extinction_No_Limit:
  # Art. 16.6.b): el período impositivo en que se extingue la entidad (y no es una operación de
  # reestructuración, que entra como hecho del llamador). Gastos 7.000.000,00 sobre un techo de
  # 6.000.000,00: deducibles enteros.
  definition result.net_financial_expenses equals $7,000,000.00
  definition result.operating_profit equals $20,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals true
  definition result.acquisition_debt_at_most_70_percent_of_price equals true
  assertion result.deductible_net_financial_expenses = $7,000,000.00
  assertion result.non_deductible_net_financial_expenses = $0.00
  assertion result.unused_limit_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_16_Acquisition_Debt_At_Most_70_Percent:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_Oracle_LIS_W4IS04_16_Acquisition_Debt_At_Most_70_Percent:
  # Art. 16.5, párrafo tercero: con deuda de adquisición «como máximo, en un 70 por ciento del
  # precio de adquisición» el límite adicional no se aplica, así que el único techo es el del
  # art. 16.1: 6.000.000,00. Gastos 7.000.000,00 → 1.000.000,00 no deducibles.
  definition result.net_financial_expenses equals $7,000,000.00
  definition result.operating_profit equals $20,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals true
  assertion result.deductible_net_financial_expenses = $6,000,000.00
  assertion result.non_deductible_net_financial_expenses = $1,000,000.00
  assertion result.unused_limit_to_carry_forward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_16_Acquisition_Debt_Above_70_Percent:
  output result scope Lis_related_party_transactions.LisNetFinancialExpensesDeduction

scope Test_Oracle_LIS_W4IS04_16_Acquisition_Debt_Above_70_Percent:
  # El otro lado del 70 por ciento del art. 16.5: la deuda de adquisición supera el 70 por ciento
  # del precio y el límite adicional del párrafo primero sí existe, pero ADR 011 §10 fija que su
  # importe no se reconstruye (depende del beneficio operativo de la entidad adquirente, que es un
  # dato). El techo efectivo es por tanto el del art. 16.1 y el resultado coincide con el caso
  # anterior.
  definition result.net_financial_expenses equals $7,000,000.00
  definition result.operating_profit equals $20,000,000.00
  definition result.tax_period_days equals 365
  definition result.entity_is_credit_institution_or_insurer equals false
  definition result.period_is_entity_extinction equals false
  definition result.acquisition_debt_at_most_70_percent_of_price equals false
  assertion result.deductible_net_financial_expenses = $6,000,000.00
  assertion result.non_deductible_net_financial_expenses = $1,000,000.00
  assertion result.unused_limit_to_carry_forward = $0.00
```

## 4. Scope `LisMarketValueIncome` — art. 17.5

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_17_5_Positive_Difference:
  output result scope Lis_related_party_transactions.LisMarketValueIncome

scope Test_Oracle_LIS_W4IS04_17_5_Positive_Difference:
  # Art. 17.5: valor de mercado 150.000,00 menos valor fiscal 100.000,00 = 50.000,00 integrados.
  definition result.market_value_of_element equals $150,000.00
  definition result.tax_value_of_element equals $100,000.00
  assertion result.integrated_income = $50,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_17_5_Zero_Difference:
  output result scope Lis_related_party_transactions.LisMarketValueIncome

scope Test_Oracle_LIS_W4IS04_17_5_Zero_Difference:
  # $0 integrado: valor de mercado igual al valor fiscal.
  definition result.market_value_of_element equals $100,000.00
  definition result.tax_value_of_element equals $100,000.00
  assertion result.integrated_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_17_5_One_Cent_Negative:
  output result scope Lis_related_party_transactions.LisMarketValueIncome

scope Test_Oracle_LIS_W4IS04_17_5_One_Cent_Negative:
  # La diferencia del art. 17.5 con signo, en su literal mínimo: 100.000,00 − 100.000,01 =
  # -0,01. No es una deducción y ADR 003 §4.1 no la acota en $0: acotarla ocultaría una pérdida.
  definition result.market_value_of_element equals $100,000.00
  definition result.tax_value_of_element equals $100,000.01
  assertion result.integrated_income = -$0.01
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_17_5_Negative_Difference:
  output result scope Lis_related_party_transactions.LisMarketValueIncome

scope Test_Oracle_LIS_W4IS04_17_5_Negative_Difference:
  # Transmisión con pérdida: valor de mercado 80.000,00 y valor fiscal 100.000,00 →
  # -20.000,00, que se integran como renta negativa.
  definition result.market_value_of_element equals $80,000.00
  definition result.tax_value_of_element equals $100,000.00
  assertion result.integrated_income = -$20,000.00
```

## 5. Scope `LisCapitalReductionIncome` — arts. 17.6 y 17.10

El `scope` modela el **párrafo primero del art. 17.6 con la exclusión del art. 17.10** (ADR 025
§1.4): con `capital_reduction_returns_contributions` verdadero integra «el exceso del valor de
mercado de los elementos recibidos sobre el valor fiscal de la participación» y con falso aplica
«no determinará para los socios rentas, positivas o negativas». La distribución de beneficios del
art. 17.7 y la prima de emisión del párrafo segundo del 17.6 quedan **fuera** del `scope`: ningún
hecho de la interfaz los distingue de la reducción de aportaciones, y el llamador los resuelve donde
corresponda.

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_17_6_Excess_Of_Market_Value:
  output result scope Lis_related_party_transactions.LisCapitalReductionIncome

scope Test_Oracle_LIS_W4IS04_17_6_Excess_Of_Market_Value:
  # Art. 17.6: «el exceso del valor de mercado de los elementos recibidos sobre el valor fiscal de
  # la participación» = 150.000,00 − 100.000,00 = 50.000,00.
  definition result.market_value_of_element_received equals $150,000.00
  definition result.tax_value_of_participation equals $100,000.00
  definition result.capital_reduction_returns_contributions equals true
  assertion result.integrated_income = $50,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_17_6_One_Cent_Excess:
  output result scope Lis_related_party_transactions.LisCapitalReductionIncome

scope Test_Oracle_LIS_W4IS04_17_6_One_Cent_Excess:
  # El exceso en un céntimo: 100.000,01 − 100.000,00 = 0,01.
  definition result.market_value_of_element_received equals $100,000.01
  definition result.tax_value_of_participation equals $100,000.00
  definition result.capital_reduction_returns_contributions equals true
  assertion result.integrated_income = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_17_6_Zero_Excess:
  output result scope Lis_related_party_transactions.LisCapitalReductionIncome

scope Test_Oracle_LIS_W4IS04_17_6_Zero_Excess:
  # $0 de exceso: el valor de mercado coincide con el valor fiscal de la participación y no hay
  # renta que integrar.
  definition result.market_value_of_element_received equals $100,000.00
  definition result.tax_value_of_participation equals $100,000.00
  definition result.capital_reduction_returns_contributions equals true
  assertion result.integrated_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_17_6_No_Excess_When_Market_Below_Tax_Value:
  output result scope Lis_related_party_transactions.LisCapitalReductionIncome

scope Test_Oracle_LIS_W4IS04_17_6_No_Excess_When_Market_Below_Tax_Value:
  # El art. 17.6 integra «el exceso», no «la diferencia»: con 100.000,00 de valor de mercado y
  # 150.000,00 de valor fiscal no hay exceso y la renta es $0.00, no -50.000,00. Es el contraste
  # deliberado con el art. 17.5 del §4, que sí integra «la diferencia».
  definition result.market_value_of_element_received equals $100,000.00
  definition result.tax_value_of_participation equals $150,000.00
  definition result.capital_reduction_returns_contributions equals true
  assertion result.integrated_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_17_10_No_Income:
  output result scope Lis_related_party_transactions.LisCapitalReductionIncome

scope Test_Oracle_LIS_W4IS04_17_10_No_Income:
  # Art. 17.10: la reducción de capital «cuya finalidad sea diferente a la devolución de
  # aportaciones no determinará para los socios rentas, positivas o negativas». El $0.00 no es un
  # suelo: aunque el valor de mercado supere al fiscal en 50.000,00 no hay renta que integrar.
  definition result.market_value_of_element_received equals $150,000.00
  definition result.tax_value_of_participation equals $100,000.00
  definition result.capital_reduction_returns_contributions equals false
  assertion result.integrated_income = $0.00
```

## 6. Scope `LisRelatedPartyDocumentation` — art. 18.3

Cifra de negocios de $10,000,000.00 y contraprestación de $1,000,000.00 salvo donde se diga otra
cosa: por debajo de los 45 millones (contenido simplificado procedente) y por encima de los 250.000
euros (documentación exigible).

**Qué fija el texto y qué salida recoge cada cosa.** El art. 18.3 contiene dos preguntas distintas.
La primera es si la documentación es exigible: nace del párrafo primero («deberán mantener a
disposición de la Administración tributaria … la documentación específica») y solo se levanta en los
cuatro supuestos del párrafo cuarto, que son los del grupo de consolidación fiscal y los 250.000
euros. La segunda es cuál es su contenido: el párrafo segundo dice que «dicha documentación tendrá un
contenido simplificado» por debajo de 45 millones y el párrafo tercero excluye de ese contenido cinco
clases de operaciones. Las dos preguntas las decide la ley, y ADR 025 §1.1 decide cuál de las dos
salidas recoge la primera: `specific_documentation_required` es la exigibilidad de la documentación
del párrafo primero —el objeto que el precepto llama «la documentación específica»— y vale
**verdadero también cuando el contenido exigido es el simplificado**. No es el complementario de
`simplified_documentation_required`; el art. 18.3 tiene tres estados:

| Situación | `specific_documentation_required` | `simplified_documentation_required` |
| :--- | :---: | :---: |
| Un supuesto del párrafo cuarto («no será exigible») | falso | falso |
| Exigible con el contenido del párrafo segundo | verdadero | verdadero |
| Exigible con el contenido general (cifra ≥ 45 M € o una de las cinco operaciones del párrafo tercero) | verdadero | falso |

El fundamento está en el texto: el párrafo primero **nombra la obligación**; el párrafo segundo no
crea otra ni exime de ninguna («**Dicha** documentación tendrá un contenido simplificado»); y el
único lugar donde la Ley dice que la documentación no se debe es el párrafo cuarto, mientras que el
tercero no exime de documentar, sino que **niega el contenido simplificado** («En ningún caso, el
contenido simplificado de la documentación resultará de aplicación»), de modo que una operación
excluida sigue debiendo la documentación completa. La lectura mutuamente excluyente tendría que
sostener que la Ley reduce el contenido de algo que no se debe. De ahí que los quince escenarios de
este apartado aseveren **las dos salidas**: son las dos preguntas del precepto.

Sobre el sujeto de la cifra de negocios: el párrafo segundo la refiere a «las personas o entidades
vinculadas cuyo importe neto de la cifra de negocios … sea inferior a 45 millones de euros», no
expresamente al declarante. ADR 025 §1.2 lo cierra: es la cifra de la persona o entidad que
documenta —el declarante— y, si integra un grupo, la consolidada que el llamador aporte; qué cifra
se toma con grupo lo difiere el precepto al reglamento (RIS, que no está en `sources/`, ADR 011 §9).
Estos escenarios leen la cifra de la entidad que documenta.

### 6.1 La frontera de los 45 millones (contenido simplificado)

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_3_Turnover_Minus_One_Cent:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_Oracle_LIS_W4IS04_18_3_Turnover_Minus_One_Cent:
  # u − 0,01: 44.999.999,99 es «inferior a 45 millones de euros», así que la documentación es
  # exigible con el contenido del párrafo segundo: las dos salidas valen verdadero, porque
  # specific_documentation_required es la exigibilidad del párrafo primero y el párrafo segundo no
  # exime de documentar, solo reduce el contenido (ADR 025 §1.1).
  definition result.net_turnover_amount equals $44,999,999.99
  definition result.counterparty_transactions_amount equals $1,000,000.00
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = true
  assertion result.specific_documentation_required = true
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_3_Turnover_Exact_45_Millions:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_Oracle_LIS_W4IS04_18_3_Turnover_Exact_45_Millions:
  # u exacto: el texto dice «sea inferior a 45 millones», de modo que precisamente 45.000.000,00
  # ya no tiene contenido simplificado (ADR 003 §1.1). La documentación sigue siendo exigible.
  definition result.net_turnover_amount equals $45,000,000.00
  definition result.counterparty_transactions_amount equals $1,000,000.00
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = true
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_3_Turnover_Plus_One_Cent:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_Oracle_LIS_W4IS04_18_3_Turnover_Plus_One_Cent:
  # u + 0,01: 45.000.000,01 tampoco admite contenido simplificado.
  definition result.net_turnover_amount equals $45,000,000.01
  definition result.counterparty_transactions_amount equals $1,000,000.00
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = true
```

### 6.2 La frontera de los 250.000 euros (exención de la letra d)

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_3_Transactions_250K_Minus_One_Cent:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_Oracle_LIS_W4IS04_18_3_Transactions_250K_Minus_One_Cent:
  # u − 0,01: 249.999,99 «no supera» los 250.000 euros, así que la documentación específica no es
  # exigible y, sin obligación, tampoco hay contenido simplificado que exigir.
  definition result.net_turnover_amount equals $10,000,000.00
  definition result.counterparty_transactions_amount equals $249,999.99
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = false
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_3_Transactions_250K_Exact:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_Oracle_LIS_W4IS04_18_3_Transactions_250K_Exact:
  # u exacto: 250.000,00 «no supere» los 250.000 euros — el texto no dice «sea inferior», así que
  # el valor exacto sigue exento (ADR 003 §1.1).
  definition result.net_turnover_amount equals $10,000,000.00
  definition result.counterparty_transactions_amount equals $250,000.00
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = false
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_3_Transactions_250K_Plus_One_Cent:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_Oracle_LIS_W4IS04_18_3_Transactions_250K_Plus_One_Cent:
  # u + 0,01: 250.000,01 sí supera el umbral, la exención de la letra d) no se aplica y, con una
  # cifra de negocios de 10 millones, el contenido exigible es el simplificado. La documentación se
  # debe por el párrafo primero y su contenido es el del segundo, así que las dos salidas valen
  # verdadero: el párrafo segundo no exime de documentar (ADR 025 §1.1).
  definition result.net_turnover_amount equals $10,000,000.00
  definition result.counterparty_transactions_amount equals $250,000.01
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = true
  assertion result.specific_documentation_required = true
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_3_Zero_Transactions:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_Oracle_LIS_W4IS04_18_3_Zero_Transactions:
  # $0 de contraprestación: muy por debajo de los 250.000 euros, sin documentación de ningún tipo.
  definition result.net_turnover_amount equals $10,000,000.00
  definition result.counterparty_transactions_amount equals $0.00
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = false
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_3_One_Cent_Transactions:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_Oracle_LIS_W4IS04_18_3_One_Cent_Transactions:
  # $0,01 de contraprestación: el otro extremo de la frontera del $0, igual de exento.
  definition result.net_turnover_amount equals $10,000,000.00
  definition result.counterparty_transactions_amount equals $0.01
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = false
```

### 6.3 Las cinco operaciones que nunca admiten contenido simplificado

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_3_Business_Transfer_Excluded:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_Oracle_LIS_W4IS04_18_3_Business_Transfer_Excluded:
  # Art. 18.3, párrafo tercero, 2.º: «las operaciones de transmisión de negocios» nunca admiten
  # contenido simplificado, aunque la cifra de negocios sea de 10 millones. La documentación sí es
  # exigible.
  definition result.net_turnover_amount equals $10,000,000.00
  definition result.counterparty_transactions_amount equals $1,000,000.00
  definition result.transaction_is_business_transfer equals true
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = true
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_3_Share_Transfer_Excluded:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_Oracle_LIS_W4IS04_18_3_Share_Transfer_Excluded:
  # Art. 18.3, párrafo tercero, 3.º: transmisión de valores o participaciones representativos de
  # los fondos propios. El hecho entra ya calificado por el llamador.
  definition result.net_turnover_amount equals $10,000,000.00
  definition result.counterparty_transactions_amount equals $1,000,000.00
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals true
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = true
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_3_Real_Estate_Excluded:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_Oracle_LIS_W4IS04_18_3_Real_Estate_Excluded:
  # Art. 18.3, párrafo tercero, 4.º: «las operaciones sobre inmuebles».
  definition result.net_turnover_amount equals $10,000,000.00
  definition result.counterparty_transactions_amount equals $1,000,000.00
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals true
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = true
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_3_Intangible_Excluded:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_Oracle_LIS_W4IS04_18_3_Intangible_Excluded:
  # Art. 18.3, párrafo tercero, 5.º: «las operaciones sobre activos intangibles».
  definition result.net_turnover_amount equals $10,000,000.00
  definition result.counterparty_transactions_amount equals $1,000,000.00
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals true
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = true
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_3_Objective_Estimation_Excluded:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_Oracle_LIS_W4IS04_18_3_Objective_Estimation_Excluded:
  # Art. 18.3, párrafo tercero, 1.º: contribuyente del IRPF en estimación objetiva con un
  # porcentaje igual o superior al 25 por ciento del capital o de los fondos propios. El 25 por
  # ciento y la vinculación son hechos del llamador (ADR 011 §10), de modo que el booleano entra
  # ya calificado.
  definition result.net_turnover_amount equals $10,000,000.00
  definition result.counterparty_transactions_amount equals $1,000,000.00
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals false
  definition result.objective_estimation_related_party_transaction equals true
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = true
```

### 6.4 La exención del grupo de consolidación fiscal

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_3_Same_Fiscal_Group_No_Documentation:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_Oracle_LIS_W4IS04_18_3_Same_Fiscal_Group_No_Documentation:
  # Art. 18.3, párrafo cuarto, a): la documentación específica no es exigible a las operaciones
  # entre entidades de un mismo grupo de consolidación fiscal. Ni obligación ni contenido
  # simplificado que exigir.
  definition result.net_turnover_amount equals $10,000,000.00
  definition result.counterparty_transactions_amount equals $1,000,000.00
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals true
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = false
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_3_Same_Fiscal_Group_Above_45_Millions:
  output result scope Lis_related_party_transactions.LisRelatedPartyDocumentation

scope Test_Oracle_LIS_W4IS04_18_3_Same_Fiscal_Group_Above_45_Millions:
  # El grupo de consolidación exime de la documentación aunque la cifra de negocios supere los 45
  # millones: la exención del párrafo cuarto actúa antes que el contenido simplificado del segundo.
  definition result.net_turnover_amount equals $50,000,000.00
  definition result.counterparty_transactions_amount equals $1,000,000.00
  definition result.transaction_is_business_transfer equals false
  definition result.transaction_is_share_transfer equals false
  definition result.transaction_is_real_estate equals false
  definition result.transaction_is_intangible_asset equals false
  definition result.entity_and_counterparty_in_same_fiscal_group equals true
  definition result.objective_estimation_related_party_transaction equals false
  assertion result.simplified_documentation_required = false
  assertion result.specific_documentation_required = false
```

## 7. Scope `LisRelatedPartyProfessionalServices` — art. 18.6

Base: 0,80 de ingresos por actividades profesionales, 0,80 de retribuciones sobre el resultado
previo, salario medio de $30,000.00, asalariados análogos existentes, IPREM de $7,200.00 (la única
cuantía que consta en `sources/`, la de 2023, ADR 011 §9) y una retribución de $50,000.00 por socio.

**Dos precondiciones del llamador y una invocación socio a socio.** El art. 18.6 exige tres cosas
que la spec no recibe, y ADR 025 §1.3 decide cómo se tratan: que la entidad cuente con «los medios
materiales y humanos adecuados para el desarrollo de la actividad» (letra a, segundo inciso) y que
los criterios de reparto «consten por escrito» con la contribución de cada socio (letra c) 1.º) son
**precondiciones del llamador** (ADR 003 §4.4) —quien invoca el `scope` afirma que concurren—, porque
no son importes y ninguna cifra de este apartado depende de ellos; y el último párrafo —el
incumplimiento del número 2.º «en relación con alguno de los socio-profesionales» no impide aplicar
el apartado a los restantes— no necesita campo, porque el `scope` ya es de un socio (recibe
`partner_remuneration_amount`) y el llamador lo invoca una vez por socio. La salida publica, por
tanto, los tres requisitos **cuantitativos**: el 75 por ciento de los ingresos, el 75 por ciento del
resultado previo y 1,5 veces el salario medio o 5 veces el IPREM.

### 7.1 La letra a: «más del 75 por ciento» de los ingresos (corte estricto)

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_6_a_Share_Minus_One_Hundredth:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_Oracle_LIS_W4IS04_18_6_a_Share_Minus_One_Hundredth:
  # u − 0,01 del 75 por ciento de la letra a: 0,7499 no cumple, y las letras b) y c) sí.
  definition result.professional_activity_income_share equals 0.7499
  definition result.partners_remuneration_over_prior_result equals 0.80
  definition result.partner_remuneration_amount equals $50,000.00
  definition result.average_salary_of_comparable_employees equals $30,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals true
  assertion result.market_value_presumption_applicable = false
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_6_a_Share_75_Exact:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_Oracle_LIS_W4IS04_18_6_a_Share_75_Exact:
  # u exacto: el texto dice «más del 75 por ciento», así que 0,75 no llega (ADR 003 §1.1). Es el
  # corte estricto y se distingue del de la letra b.
  definition result.professional_activity_income_share equals 0.75
  definition result.partners_remuneration_over_prior_result equals 0.80
  definition result.partner_remuneration_amount equals $50,000.00
  definition result.average_salary_of_comparable_employees equals $30,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals true
  assertion result.market_value_presumption_applicable = false
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_6_a_Share_Plus_One_Hundredth:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_Oracle_LIS_W4IS04_18_6_a_Share_Plus_One_Hundredth:
  # u + 0,01: 0,7501 supera el 75 por ciento y, con las otras dos condiciones cumplidas, la
  # presunción del art. 18.6 procede.
  definition result.professional_activity_income_share equals 0.7501
  definition result.partners_remuneration_over_prior_result equals 0.80
  definition result.partner_remuneration_amount equals $50,000.00
  definition result.average_salary_of_comparable_employees equals $30,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals true
  assertion result.market_value_presumption_applicable = true
```

### 7.2 La letra b: «no sea inferior al 75 por ciento» (corte no estricto)

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_6_b_Ratio_Minus_One_Hundredth:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_Oracle_LIS_W4IS04_18_6_b_Ratio_Minus_One_Hundredth:
  # u − 0,01 del 75 por ciento de la letra b: 0,7499 es inferior y rompe la presunción.
  definition result.professional_activity_income_share equals 0.80
  definition result.partners_remuneration_over_prior_result equals 0.7499
  definition result.partner_remuneration_amount equals $50,000.00
  definition result.average_salary_of_comparable_employees equals $30,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals true
  assertion result.market_value_presumption_applicable = false
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_6_b_Ratio_75_Exact:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_Oracle_LIS_W4IS04_18_6_b_Ratio_75_Exact:
  # u exacto de la letra b: «no sea inferior al 75 por ciento», de modo que 0,75 cumple. El mismo
  # literal 0,75 en la letra a incumple: los dos cortes no son simétricos.
  definition result.professional_activity_income_share equals 0.80
  definition result.partners_remuneration_over_prior_result equals 0.75
  definition result.partner_remuneration_amount equals $50,000.00
  definition result.average_salary_of_comparable_employees equals $30,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals true
  assertion result.market_value_presumption_applicable = true
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_6_b_Ratio_Plus_One_Hundredth:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_Oracle_LIS_W4IS04_18_6_b_Ratio_Plus_One_Hundredth:
  # u + 0,01 de la letra b: 0,7501 cumple igual que el valor exacto.
  definition result.professional_activity_income_share equals 0.80
  definition result.partners_remuneration_over_prior_result equals 0.7501
  definition result.partner_remuneration_amount equals $50,000.00
  definition result.average_salary_of_comparable_employees equals $30,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals true
  assertion result.market_value_presumption_applicable = true
```

### 7.3 La letra c) 2.º: 1,5 veces el salario medio

1,5 × $30,000.00 = **$45,000.00** de mínimo por socio.

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_6_c_One_And_Half_Times_Minus_One_Cent:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_Oracle_LIS_W4IS04_18_6_c_One_And_Half_Times_Minus_One_Cent:
  # u − 0,01 del mínimo de 45.000,00: una retribución de 44.999,99 «es inferior» y rompe la
  # presunción.
  definition result.professional_activity_income_share equals 0.80
  definition result.partners_remuneration_over_prior_result equals 0.80
  definition result.partner_remuneration_amount equals $44,999.99
  definition result.average_salary_of_comparable_employees equals $30,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals true
  assertion result.market_value_presumption_applicable = false
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_6_c_One_And_Half_Times_Exact:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_Oracle_LIS_W4IS04_18_6_c_One_And_Half_Times_Exact:
  # u exacto: «No sea inferior a 1,5 veces», el mínimo exacto de 45.000,00 cumple.
  definition result.professional_activity_income_share equals 0.80
  definition result.partners_remuneration_over_prior_result equals 0.80
  definition result.partner_remuneration_amount equals $45,000.00
  definition result.average_salary_of_comparable_employees equals $30,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals true
  assertion result.market_value_presumption_applicable = true
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_6_c_One_And_Half_Times_Plus_One_Cent:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_Oracle_LIS_W4IS04_18_6_c_One_And_Half_Times_Plus_One_Cent:
  # u + 0,01 del mínimo: 45.000,01 lo supera y la presunción procede.
  definition result.professional_activity_income_share equals 0.80
  definition result.partners_remuneration_over_prior_result equals 0.80
  definition result.partner_remuneration_amount equals $45,000.01
  definition result.average_salary_of_comparable_employees equals $30,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals true
  assertion result.market_value_presumption_applicable = true
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_6_c_Rounds_Half_Up_Below:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_Oracle_LIS_W4IS04_18_6_c_Rounds_Half_Up_Below:
  # El mínimo con fracción de céntimo: 1,5 × 30.000,01 = 45.000,015 → $45,000.02 con un solo
  # redondeo, mitad al alza (ADR 003 §3.d). 45.000,01 queda un céntimo por debajo y no cumple.
  definition result.professional_activity_income_share equals 0.80
  definition result.partners_remuneration_over_prior_result equals 0.80
  definition result.partner_remuneration_amount equals $45,000.01
  definition result.average_salary_of_comparable_employees equals $30,000.01
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals true
  assertion result.market_value_presumption_applicable = false
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_6_c_Rounds_Half_Up_At_Minimum:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_Oracle_LIS_W4IS04_18_6_c_Rounds_Half_Up_At_Minimum:
  # El mismo mínimo de 45.000,02 alcanzado exactamente: cumple. Con un redondeo truncado el
  # mínimo sería 45.000,01 y este caso pasaría por error.
  definition result.professional_activity_income_share equals 0.80
  definition result.partners_remuneration_over_prior_result equals 0.80
  definition result.partner_remuneration_amount equals $45,000.02
  definition result.average_salary_of_comparable_employees equals $30,000.01
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals true
  assertion result.market_value_presumption_applicable = true
```

### 7.4 La letra c) 2.º en ausencia de asalariados análogos: 5 veces el IPREM

5 × $7,200.00 = **$36,000.00** de mínimo por socio.

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_6_c_Five_Times_Iprem_Minus_One_Cent:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_Oracle_LIS_W4IS04_18_6_c_Five_Times_Iprem_Minus_One_Cent:
  # u − 0,01 del mínimo de 36.000,00: sin asalariados análogos, la retribución de 35.999,99 es
  # inferior a 5 veces el IPREM y la presunción no procede.
  definition result.professional_activity_income_share equals 0.80
  definition result.partners_remuneration_over_prior_result equals 0.80
  definition result.partner_remuneration_amount equals $35,999.99
  definition result.average_salary_of_comparable_employees equals $30,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals false
  assertion result.market_value_presumption_applicable = false
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_6_c_Five_Times_Iprem_Exact:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_Oracle_LIS_W4IS04_18_6_c_Five_Times_Iprem_Exact:
  # u exacto: «no podrá ser inferior a 5 veces el IPREM», el mínimo exacto de 36.000,00 cumple.
  # Con asalariados análogos el mínimo habría sido 45.000,00 y este caso fallaría: distingue la
  # rama del IPREM de la del salario medio.
  definition result.professional_activity_income_share equals 0.80
  definition result.partners_remuneration_over_prior_result equals 0.80
  definition result.partner_remuneration_amount equals $36,000.00
  definition result.average_salary_of_comparable_employees equals $30,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals false
  assertion result.market_value_presumption_applicable = true
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_6_c_Five_Times_Iprem_Plus_One_Cent:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_Oracle_LIS_W4IS04_18_6_c_Five_Times_Iprem_Plus_One_Cent:
  # u + 0,01 del mínimo: 36.000,01 lo supera y la presunción procede sin asalariados análogos.
  definition result.professional_activity_income_share equals 0.80
  definition result.partners_remuneration_over_prior_result equals 0.80
  definition result.partner_remuneration_amount equals $36,000.01
  definition result.average_salary_of_comparable_employees equals $30,000.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals false
  assertion result.market_value_presumption_applicable = true
```

### 7.5 Mínimos a cero: ni el salario medio ni el IPREM dividen

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_6_Zero_Average_Salary:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_Oracle_LIS_W4IS04_18_6_Zero_Average_Salary:
  # Salario medio de $0,00: el mínimo por socio es 1,5 × 0,00 = 0,00 y una retribución de 0,00
  # «no es inferior». Ni el producto ni el suelo revientan.
  definition result.professional_activity_income_share equals 0.80
  definition result.partners_remuneration_over_prior_result equals 0.80
  definition result.partner_remuneration_amount equals $0.00
  definition result.average_salary_of_comparable_employees equals $0.00
  definition result.public_multiple_income_indicator equals $7,200.00
  definition result.comparable_employees_exist equals true
  assertion result.market_value_presumption_applicable = true
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_6_Zero_Iprem_Without_Comparable_Employees:
  output result scope Lis_related_party_transactions.LisRelatedPartyProfessionalServices

scope Test_Oracle_LIS_W4IS04_18_6_Zero_Iprem_Without_Comparable_Employees:
  # El otro mínimo a cero: sin asalariados análogos y con IPREM de $0,00 el mínimo es 0,00 y una
  # retribución de un céntimo ya lo supera.
  definition result.professional_activity_income_share equals 0.80
  definition result.partners_remuneration_over_prior_result equals 0.80
  definition result.partner_remuneration_amount equals $0.01
  definition result.average_salary_of_comparable_employees equals $30,000.00
  definition result.public_multiple_income_indicator equals $0.00
  definition result.comparable_employees_exist equals false
  assertion result.market_value_presumption_applicable = true
```

## 8. Scope `LisRelatedPartyDifferenceAllocation` — art. 18.11

Convenio de signo que se usa en todo el apartado: el valor convenido es lo que la entidad paga al
socio, de modo que **convenido por encima de mercado es una diferencia a favor del socio** (letra a)
y **convenido por debajo de mercado es una diferencia a favor de la entidad** (letra b). ADR 025
§1.5 lo fija como convenio de interfaz: la diferencia es `agreed_value − market_value`, positiva a
favor del socio y negativa a favor de la entidad, porque sin él los cuatro importes de salida son
indeterminados y el precepto es simétrico. Con un
porcentaje de participación del 25 por ciento, el tramo del porcentaje es la cuarta parte de la
diferencia y el resto las tres cuartas partes.

El porcentaje reparte **solo el lado del socio**. Para la entidad, la letra a) califica la diferencia
entera como retribución de fondos propios —el inciso del porcentaje y el del resto—, así que
`own_funds_remuneration_amount` es la diferencia completa; en la letra b), en cambio, la parte
proporcional es una aportación a los fondos propios (sin salida) y la otra es renta de la entidad, de
modo que `own_funds_remuneration_amount` vale $0.00 y lo que se asevera es la liberalidad del socio.

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_11_Favouring_Partner_Quarter:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_Oracle_LIS_W4IS04_18_11_Favouring_Partner_Quarter:
  # Diferencia a favor del socio de 150.000,00 − 100.000,00 = 50.000,00 y participación del 25 por
  # ciento. Para la entidad la diferencia entera es «retribución de fondos propios» (art. 18.11.a,
  # los dos incisos), así que own_funds_remuneration_amount = 50.000,00. El porcentaje solo reparte
  # el lado del socio: tramo proporcional 50.000,00 × 0,25 = 12.500,00 «participación en beneficios»
  # y resto 50.000,00 − 12.500,00 = 37.500,00 «utilidad percibida». No hay liberalidad.
  definition result.agreed_value equals $150,000.00
  definition result.market_value equals $100,000.00
  definition result.participation_percentage equals 0.25
  assertion result.own_funds_remuneration_amount = $50,000.00
  assertion result.partner_profit_distribution_amount = $12,500.00
  assertion result.partner_income_amount = $37,500.00
  assertion result.partner_liberality_amount = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_11_Favouring_Entity_Quarter:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_Oracle_LIS_W4IS04_18_11_Favouring_Entity_Quarter:
  # La misma diferencia de 50.000,00 pero a favor de la entidad: convenido 100.000,00 y mercado
  # 150.000,00. El tramo del 25 por ciento (12.500,00) es una aportación del socio a los fondos
  # propios y no tiene salida en este scope; el resto, 50.000,00 × 0,75 = 37.500,00, es renta para la
  # entidad y liberalidad para el socio. Nada es utilidad del socio ni retribución de fondos propios.
  definition result.agreed_value equals $100,000.00
  definition result.market_value equals $150,000.00
  definition result.participation_percentage equals 0.25
  assertion result.own_funds_remuneration_amount = $0.00
  assertion result.partner_profit_distribution_amount = $0.00
  assertion result.partner_income_amount = $0.00
  assertion result.partner_liberality_amount = $37,500.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_11_No_Difference:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_Oracle_LIS_W4IS04_18_11_No_Difference:
  # $0 de diferencia: convenido igual a mercado. El art. 18.11 solo actúa «en aquellas operaciones
  # en las que se determine que el valor convenido es distinto del valor de mercado», así que las
  # cuatro salidas valen $0.00.
  definition result.agreed_value equals $100,000.00
  definition result.market_value equals $100,000.00
  definition result.participation_percentage equals 0.25
  assertion result.own_funds_remuneration_amount = $0.00
  assertion result.partner_profit_distribution_amount = $0.00
  assertion result.partner_income_amount = $0.00
  assertion result.partner_liberality_amount = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_11_One_Cent_Favouring_Partner:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_Oracle_LIS_W4IS04_18_11_One_Cent_Favouring_Partner:
  # La diferencia mínima, un céntimo a favor del socio: 100.000,01 − 100.000,00 = 0,01. Para la
  # entidad el céntimo entero es retribución de fondos propios, de modo que
  # own_funds_remuneration_amount es $0.01. Tramo del porcentaje del socio:
  # 0,01 × 0,25 = 0,0025 → $0.00 de participación en
  # beneficios; resto: 0,01 − 0,00 = 0,01 de utilidad percibida. Los dos tramos suman la diferencia
  # exacta porque el resto se obtiene por sustracción, no por un segundo producto.
  definition result.agreed_value equals $100,000.01
  definition result.market_value equals $100,000.00
  definition result.participation_percentage equals 0.25
  assertion result.own_funds_remuneration_amount = $0.01
  assertion result.partner_profit_distribution_amount = $0.00
  assertion result.partner_income_amount = $0.01
  assertion result.partner_liberality_amount = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_11_Four_Cents_Favouring_Entity:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_Oracle_LIS_W4IS04_18_11_Four_Cents_Favouring_Entity:
  # Cuatro céntimos a favor de la entidad (convenido 100.000,00 y mercado 100.000,04) repartidos
  # sin redondeo: el tramo del 25 por ciento es 0,04 × 0,25 = 0,01 de aportación (sin salida) y el
  # resto es 0,04 × 0,75 = 0,03 de liberalidad.
  definition result.agreed_value equals $100,000.00
  definition result.market_value equals $100,000.04
  definition result.participation_percentage equals 0.25
  assertion result.own_funds_remuneration_amount = $0.00
  assertion result.partner_profit_distribution_amount = $0.00
  assertion result.partner_income_amount = $0.00
  assertion result.partner_liberality_amount = $0.03
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_11_Zero_Percentage:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_Oracle_LIS_W4IS04_18_11_Zero_Percentage:
  # Porcentaje de participación 0: no hay «parte … que se corresponda con el porcentaje», así que
  # la participación en beneficios del socio vale $0.00 y toda la diferencia de 50.000,00 es
  # utilidad percibida por el socio (letra a). Para la entidad nada cambia con el porcentaje: los
  # dos incisos de la letra a) califican toda la diferencia como retribución de fondos propios.
  definition result.agreed_value equals $150,000.00
  definition result.market_value equals $100,000.00
  definition result.participation_percentage equals 0.0
  assertion result.own_funds_remuneration_amount = $50,000.00
  assertion result.partner_profit_distribution_amount = $0.00
  assertion result.partner_income_amount = $50,000.00
  assertion result.partner_liberality_amount = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LIS_W4IS04_18_11_Full_Percentage:
  output result scope Lis_related_party_transactions.LisRelatedPartyDifferenceAllocation

scope Test_Oracle_LIS_W4IS04_18_11_Full_Percentage:
  # Porcentaje de participación 1 (el 100 por ciento): toda la diferencia de 50.000,00 se
  # corresponde con el porcentaje, es retribución de fondos propios para la entidad y participación
  # en beneficios para el socio, y no queda resto que sea utilidad.
  definition result.agreed_value equals $150,000.00
  definition result.market_value equals $100,000.00
  definition result.participation_percentage equals 1.0
  assertion result.own_funds_remuneration_amount = $50,000.00
  assertion result.partner_profit_distribution_amount = $50,000.00
  assertion result.partner_income_amount = $0.00
  assertion result.partner_liberality_amount = $0.00
```
