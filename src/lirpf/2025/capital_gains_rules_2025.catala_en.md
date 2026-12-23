> Module Capital_gains_rules_2025
> Using Fiscal_types
> Using Fiscal_math

# Ley 35/2006 (LIRPF), artículos 33 a 37 — Ganancias y pérdidas patrimoniales

*Módulo W1-08. Implementa el cálculo general de las ganancias y pérdidas patrimoniales (arts. 33.1, 34, 35, 36 y 37), la exención por transmisión de la vivienda habitual de mayores de 65 años o personas en situación de dependencia severa o gran dependencia (art. 33.4.b) y la antiaplicación de pérdidas patrimoniales (art. 33.5, párrafos e, f y g), con el refuerzo reglamentario del art. 40.1 del RIRPF en materia de amortizaciones.*

## Alcance del módulo

- `CapitalGainOrLoss` — importe de la ganancia o pérdida patrimonial: diferencia entre los valores de adquisición y de transmisión (art. 34.1.a) con las reglas de valoración de los arts. 35, 36, 37.1.a), 37.1.b) y 37.2; y valor de mercado en los supuestos sin transmisión (art. 34.1.b). Publica además el valor de transmisión que el art. 37.1.b), párrafo quinto, manda tener en cuenta para el valor de adquisición del adquirente (B0-A).
- `Over65PrimaryResidenceExemption` — exención de la ganancia obtenida al transmitir la vivienda habitual por mayores de 65 años o por personas en situación de dependencia severa o de gran dependencia (art. 33.4.b).
- `WashSaleLossBlock` — pérdidas patrimoniales que no se computan por readquisición del mismo elemento dentro del año siguiente (art. 33.5.e) o por adquisición de valores homogéneos dentro de los dos meses (art. 33.5.f) o del año (art. 33.5.g) anterior o posterior.

*Párrafos de los artículos 33 a 37 que **no** se modelan en este ticket, por no ser necesarios para sus tres scopes:*

- Art. 33.2 y 33.3: supuestos en que se estima que no existe alteración en la composición del patrimonio o que no existe ganancia o pérdida patrimonial. Son exclusiones de la propia definición de renta y se modelarán cuando reciban scope propio; su efecto numérico sería `$0`.
- Art. 33.4.a), c) y d): el resto de supuestos de exención de ganancias patrimoniales.
- Art. 33.5.a), b), c) y d): pérdidas no justificadas, debidas al consumo, a liberalidades y al juego.
- Art. 36, párrafos segundo y tercero: subrogación en pactos sucesorios y en las adquisiciones lucrativas del art. 33.3.c.
- Art. 37.1.c) a 37.1.n): reembolso de instituciones de inversión colectiva, aportaciones no dinerarias, disolución de sociedades, traspasos, indemnizaciones, permutas, rentas vitalicias, derechos reales de goce, incorporaciones, futuros y opciones y elementos afectos.
- Art. 37.1.a), párrafos segundo y tercero: derechos de suscripción y acciones parcial o totalmente liberadas.
- Art. 37.1.b), los dos últimos párrafos de la letra: derechos de suscripción y acciones parcial o totalmente liberadas de valores no admitidos a negociación.
- Art. 37.3: remisión al texto refundido de la Ley del Impuesto sobre Sociedades para el canje de valores.

## 1. Concepto de ganancia o pérdida patrimonial (art. 33.1)

1\. Son ganancias y pérdidas patrimoniales las variaciones en el valor del patrimonio del contribuyente que se pongan de manifiesto con ocasión de cualquier alteración en la composición de aquél, salvo que por esta Ley se califiquen como rendimientos.

- **Modelado.** `CapitalGainOrLoss` recibe ya calificada la existencia de la alteración y su importe: el art. 33.1 no fija una cantidad, sino la frontera entre ganancia patrimonial y rendimiento, que se resuelve en los módulos de cada fuente de renta.

## 2. Exención por transmisión de la vivienda habitual (art. 33.4)

4\. Estarán exentas del Impuesto las ganancias patrimoniales que se pongan de manifiesto:

b) Con ocasión de la transmisión de su vivienda habitual por mayores de 65 años o por personas en situación de dependencia severa o de gran dependencia de conformidad con la Ley de promoción de la autonomía personal y atención a las personas en situación de dependencia.

- **Modelado.** `Over65PrimaryResidenceExemption` aplica el art. 33.4.b) y solo exime ganancias: una pérdida no se exime, porque el precepto habla de "ganancias patrimoniales". La edad se mide en la fecha de la transmisión, y el *scope* recibe la edad cumplida ya calculada (`taxpayer_age`), con el mismo contrato que `Minimo_personal.TaxpayerPersonalAllowance`: el llamante la obtiene con `Fiscal_types.CompletedAge` usando como fecha de referencia la de la transmisión.

## 3. Pérdidas patrimoniales no computables (art. 33.5)

5\. No se computarán como pérdidas patrimoniales las siguientes:

e) Las derivadas de las transmisiones de elementos patrimoniales, cuando el transmitente vuelva a adquirirlos dentro del año siguiente a la fecha de dicha transmisión.

Esta pérdida patrimonial se integrará cuando se produzca la posterior transmisión del elemento patrimonial.

f) Las derivadas de las transmisiones de valores o participaciones admitidos a negociación en alguno de los mercados secundarios oficiales de valores definidos en la Directiva 2004/39/CE del Parlamento Europeo y del Consejo de 21 de abril de 2004 relativa a los mercados de instrumentos financieros, cuando el contribuyente hubiera adquirido valores homogéneos dentro de los dos meses anteriores o posteriores a dichas transmisiones.

g) Las derivadas de las transmisiones de valores o participaciones no admitidos a negociación en alguno de los mercados secundarios oficiales de valores definidos en la Directiva 2004/39/CE del Parlamento Europeo y del Consejo de 21 de abril de 2004 relativa a los mercados de instrumentos financieros, cuando el contribuyente hubiera adquirido valores homogéneos en el año anterior o posterior a dichas transmisiones.

En los casos previstos en los párrafos f) y g) anteriores, las pérdidas patrimoniales se integrarán a medida que se transmitan los valores o participaciones que permanezcan en el patrimonio del contribuyente.

- **Modelado.** `WashSaleLossBlock` solo puede bloquear pérdidas: si el resultado es una ganancia o cero, la regla general del art. 34 se aplica sin cambios. La pérdida bloqueada se entrega aparte (`deferred_capital_loss`) porque el art. 33.5.e) ordena integrarla en la posterior transmisión del elemento y el último párrafo del apartado 5 la integra a medida que se transmitan los valores que permanezcan en el patrimonio.

## 4. Importe de las ganancias y pérdidas patrimoniales (art. 34)

1\. El importe de las ganancias o pérdidas patrimoniales será:

a) En el supuesto de transmisión onerosa o lucrativa, la diferencia entre los valores de adquisición y transmisión de los elementos patrimoniales.

b) En los demás supuestos, el valor de mercado de los elementos patrimoniales o partes proporcionales, en su caso.

2\. Si se hubiesen efectuado mejoras en los elementos patrimoniales transmitidos, se distinguirá la parte del valor de enajenación que corresponda a cada componente del mismo.

## 5. Transmisiones a título oneroso (art. 35)

1\. El valor de adquisición estará formado por la suma de:

a) El importe real por el que dicha adquisición se hubiera efectuado.

b) El coste de las inversiones y mejoras efectuadas en los bienes adquiridos y los gastos y tributos inherentes a la adquisición, excluidos los intereses, que hubieran sido satisfechos por el adquirente.

En las condiciones que reglamentariamente se determinen, este valor se minorará en el importe de las amortizaciones.

2\. El valor de transmisión será el importe real por el que la enajenación se hubiese efectuado. De este valor se deducirán los gastos y tributos a que se refiere la letra b) del apartado 1 en cuanto resulten satisfechos por el transmitente.

Por importe real del valor de enajenación se tomará el efectivamente satisfecho, siempre que no resulte inferior al normal de mercado, en cuyo caso prevalecerá éste.

## 6. Transmisiones a título lucrativo (art. 36)

Cuando la adquisición o la transmisión hubiera sido a título lucrativo se aplicarán las reglas del artículo anterior, tomando por importe real de los valores respectivos aquéllos que resulten de la aplicación de las normas del Impuesto sobre Sucesiones y Donaciones, sin que puedan exceder del valor de mercado.

## 7. Normas específicas de valoración (art. 37)

1\. Cuando la alteración en el valor del patrimonio proceda:

a) De la transmisión a título oneroso de valores admitidos a negociación en alguno de los mercados regulados de valores definidos en la Directiva 2004/39/CE del Parlamento Europeo y del Consejo, de 21 de abril de 2004, relativa a los mercados de instrumentos financieros, y representativos de la participación en fondos propios de sociedades o entidades, la ganancia o pérdida se computará por la diferencia entre su valor de adquisición y el valor de transmisión, determinado por su cotización en dichos mercados en la fecha en que se produzca aquélla o por el precio pactado cuando sea superior a la cotización.

b) De la transmisión a título oneroso de valores no admitidos a negociación en alguno de los mercados regulados de valores definidos en la Directiva 2004/39/CE del Parlamento Europeo y del Consejo, de 21 de abril de 2004, relativa a los mercados de instrumentos financieros, y representativos de la participación en fondos propios de sociedades o entidades, la ganancia o pérdida se computará por la diferencia entre su valor de adquisición y el valor de transmisión.

Salvo prueba de que el importe efectivamente satisfecho se corresponde con el que habrían convenido partes independientes en condiciones normales de mercado, el valor de transmisión no podrá ser inferior al mayor de los dos siguientes:

El valor del patrimonio neto que corresponda a los valores transmitidos resultante del balance correspondiente al último ejercicio cerrado con anterioridad a la fecha del devengo del Impuesto.

El que resulte de capitalizar al tipo del 20 por ciento el promedio de los resultados de los tres ejercicios sociales cerrados con anterioridad a la fecha del devengo del Impuesto. A este último efecto, se computarán como beneficios los dividendos distribuidos y las asignaciones a reservas, excluidas las de regularización o de actualización de balances.

El valor de transmisión así calculado se tendrá en cuenta para determinar el valor de adquisición de los valores o participaciones que corresponda al adquirente.

- **Simetría del adquirente (B0-A, ADR 010 §4.1).** `CapitalGainOrLoss` publica `acquirer_acquisition_amount`: en la transmisión onerosa de valores no admitidos es `Present` del valor de transmisión calculado por este artículo, antes de restar los gastos y tributos del transmitente (que no satisface el adquirente); en cualquier otro supuesto es `Absent`. El llamador lo entrega como `acquisition_amount` del adquirente en su propio `CapitalGainOrLoss` (art. 35.1.a). Sin esta salida, una venta por debajo del suelo grava al transmitente por el suelo mientras el adquirente conserva el precio pactado como coste, y la operación parece neutra en la carga conjunta cuando no lo es.
- **Parte de los valores transmitidos (B0-B, ADR 010 §4.2).** El patrimonio neto es el «que corresponda a los valores transmitidos», y la capitalización se aplica al promedio de resultados en esa misma parte: el *scope* no prorratea, lo hace el llamador. Con el total de la sociedad el suelo absorbe en silencio cualquier precio pactado inferior a él.

2\. A efectos de lo dispuesto en las letras a), b) y c) del apartado anterior, cuando existan valores homogéneos se considerará que los transmitidos por el contribuyente son aquéllos que adquirió en primer lugar.

- **Orden de lotes.** El art. 37.2 no se calcula aquí: ordena qué lote se considera transmitido cuando existen valores homogéneos, de modo que `CapitalGainOrLoss` recibe el valor de adquisición del lote que resulte de aplicar ese orden (el adquirido en primer lugar) al construir las entradas del *scope*. La contabilidad de lotes es materia de la fuente de renta que los aporta.

## 8. Reglamento del Impuesto: amortizaciones del valor de adquisición (RIRPF, art. 40.1)

1\. El valor de adquisición de los elementos patrimoniales transmitidos se minorará en el importe de las amortizaciones fiscalmente deducibles, computándose en todo caso la amortización mínima, con independencia de la efectiva consideración de ésta como gasto.

A estos efectos, se considerará como amortización mínima la resultante del período máximo de amortización o el porcentaje fijo que corresponda, según cada caso.

- **Reglamento.** El art. 35.1, párrafo segundo, remite a "las condiciones que reglamentariamente se determinen"; el art. 40.1 del RIRPF fija que la minoración alcanza a la amortización fiscalmente deducible y "en todo caso" a la amortización mínima. Por eso `amortizations` es una única entrada que ya incorpora la amortización mínima aunque no se haya contabilizado como gasto.

## 9. Tipos del módulo

```catala-metadata
declaration enumeration TransferTitle2025:
  -- Onerous
  -- Lucrative

declaration enumeration CapitalAssetKind2025:
  -- ListedSecurity
  -- UnlistedSecurity
  -- OtherAsset

declaration enumeration DependencySituation2025:
  -- NotDependent
  -- ModerateDependency
  -- SevereDependency
  -- MajorDependency
```

- `TransferTitle` — título de la adquisición o de la transmisión: oneroso o lucrativo (arts. 34.1.a, 35, 36).
- `CapitalAssetKind` — elemento patrimonial: valores admitidos a negociación en mercados regulados (art. 37.1.a), valores no admitidos (art. 37.1.b) y los demás elementos (art. 35.2, párrafo segundo).
- `DependencySituation` — grados de dependencia de la Ley 39/2006 citados por el art. 33.4.b: dependencia moderada (grado I), severa (grado II) y gran dependencia (grado III). No se reutiliza `Fiscal_types.DisabilityLevel`, que mide el grado de discapacidad de los arts. 60 y 72 y ss. LIRPF, no la situación de dependencia.

## 10. `CapitalGainOrLoss` — cálculo general

```catala-metadata
declaration scope CapitalGainOrLoss2025:
  input asset_kind content CapitalAssetKind2025
  input is_transmission content boolean
  input acquisition_title content TransferTitle2025
  input transmission_title content TransferTitle2025
  input acquisition_amount content money
  input isd_acquisition_value content money
  input acquisition_market_value content money
  input investment_and_improvement_costs content money
  input acquisition_expenses_and_taxes content money
  input amortizations content money
  input transmission_amount content money
  input isd_transmission_value content money
  input normal_market_value content money
  input transmission_expenses_and_taxes content money
  input quotation_value content money
  # Art. 37.1.b), párrafo tercero: «El valor del patrimonio neto que corresponda a los valores
  # transmitidos». El llamador entrega la parte de los valores transmitidos, nunca el total de
  # la sociedad (B0-B).
  input net_equity_value content money
  # Art. 37.1.b), párrafo cuarto: promedio de los resultados de los tres ejercicios sociales
  # cerrados, en la parte que corresponda a los valores transmitidos (B0-B, ADR 010 §4.2).
  input three_year_average_results content money
  input independent_parties_price_evidence content boolean
  internal real_acquisition_amount content money
  internal acquisition_value content money
  internal real_transmission_amount content money
  internal capitalized_three_year_average content money
  internal transmission_value_floor content money
  internal gross_transmission_value content money
  internal transmission_value content money
  output capital_gain_or_loss content money
  # Art. 37.1.b), párrafo quinto: «El valor de transmisión así calculado se tendrá en cuenta
  # para determinar el valor de adquisición de los valores o participaciones que corresponda al
  # adquirente» (B0-A). Presente solo en la transmisión onerosa de valores no admitidos.
  output acquirer_acquisition_amount content optional of money
```

- `isd_acquisition_value` y `isd_transmission_value` son los valores que resultan de las normas del Impuesto sobre Sucesiones y Donaciones (art. 36); solo se usan cuando el título correspondiente es lucrativo.
- `normal_market_value` es el valor normal de mercado del elemento en la fecha de transmisión (art. 35.2, párrafo segundo, y art. 34.1.b).
- `quotation_value` es la cotización en los mercados regulados de la Directiva 2004/39/CE en la fecha de la transmisión (art. 37.1.a).
- `net_equity_value` es el valor del patrimonio neto **que corresponda a los valores transmitidos**, resultante del balance del último ejercicio cerrado antes del devengo (art. 37.1.b), párrafo tercero), y `three_year_average_results` es el promedio de los resultados de los tres ejercicios sociales cerrados antes del devengo **en la parte que corresponda a los valores transmitidos** (párrafo cuarto, ADR 010 §4.2). Los dos se entregan ya prorrateados por la fracción del capital transmitida; nunca el total de la sociedad.
- `acquirer_acquisition_amount` es el valor de transmisión «así calculado» que el art. 37.1.b), párrafo quinto, manda tener en cuenta para el valor de adquisición del adquirente: `Present` solo en la transmisión onerosa de valores no admitidos.
- `independent_parties_price_evidence` es la "prueba de que el importe efectivamente satisfecho se corresponde con el que habrían convenido partes independientes en condiciones normales de mercado" que exceptúa los mínimos del art. 37.1.b.

```catala
scope CapitalGainOrLoss2025:
  # Art. 36: si la adquisición fue lucrativa, el importe real es el valor del
  # Impuesto sobre Sucesiones y Donaciones, sin exceder el de mercado.
  definition real_acquisition_amount equals
    if acquisition_title = Onerous
    then acquisition_amount
    else Money.min of isd_acquisition_value, acquisition_market_value

  # Art. 35.1.a), 35.1.b) y párrafo segundo (RIRPF art. 40.1): importe real más
  # inversiones, mejoras, gastos y tributos inherentes, menos amortizaciones.
  definition acquisition_value equals
    (real_acquisition_amount + investment_and_improvement_costs + acquisition_expenses_and_taxes) - amortizations

  # Art. 36: si la transmisión fue lucrativa, el importe real es el valor del
  # Impuesto sobre Sucesiones y Donaciones, sin exceder el de mercado.
  definition real_transmission_amount equals
    if transmission_title = Onerous
    then transmission_amount
    else Money.min of isd_transmission_value, normal_market_value

  # Art. 37.1.b), párrafo segundo: capitalizar al 20 por ciento el promedio de
  # los resultados de los tres ejercicios sociales cerrados.
  definition capitalized_three_year_average equals
    three_year_average_results / 20%

  # Art. 35.2, párrafo segundo, y art. 34.1.b): valor normal de mercado del
  # elemento.
  label art_35_2_normal_market_value
  definition transmission_value_floor equals normal_market_value

  # Art. 37.1.a): en los valores admitidos a negociación el valor de transmisión
  # es la cotización o el precio pactado cuando sea superior a ella.
  label art_37_1_a_quotation_value
  exception art_35_2_normal_market_value
  definition transmission_value_floor
  under condition transmission_title = Onerous and asset_kind = ListedSecurity
  consequence equals quotation_value

  # Art. 37.1.b): en los valores no admitidos, el valor de transmisión no puede
  # ser inferior al mayor del patrimonio neto y de la capitalización, salvo
  # prueba del precio entre partes independientes.
  label art_37_1_b_net_equity_or_capitalization
  exception art_35_2_normal_market_value
  definition transmission_value_floor
  under condition transmission_title = Onerous and asset_kind = UnlistedSecurity and independent_parties_price_evidence = false
  consequence equals Money.max of net_equity_value, capitalized_three_year_average

  # Art. 35.2, párrafo segundo: prevalece el valor normal de mercado cuando el
  # importe efectivamente satisfecho resulte inferior a él.
  definition gross_transmission_value equals
    Money.max of real_transmission_amount, transmission_value_floor

  # Art. 35.2, párrafo primero: se deducen los gastos y tributos satisfechos
  # por el transmitente.
  definition transmission_value equals
    gross_transmission_value - transmission_expenses_and_taxes

  # Art. 34.1.a): diferencia entre los valores de adquisición y de transmisión.
  label art_34_1_a_acquisition_and_transmission_values
  definition capital_gain_or_loss equals
    transmission_value - acquisition_value

  # Art. 34.1.b): en los demás supuestos, el valor de mercado del elemento.
  label art_34_1_b_market_value
  exception art_34_1_a_acquisition_and_transmission_values
  definition capital_gain_or_loss
  under condition is_transmission = false
  consequence equals normal_market_value

  # Art. 37.1.b), párrafo quinto: fuera de la transmisión onerosa de valores no
  # admitidos, el precepto no fija el valor de adquisición del adquirente.
  label art_37_1_b_acquirer_not_applicable
  definition acquirer_acquisition_amount equals Absent

  # Art. 37.1.b), párrafo quinto: el valor de transmisión así calculado (antes de
  # los gastos y tributos del transmitente) se tiene en cuenta para el valor de
  # adquisición de los valores que corresponda al adquirente.
  label art_37_1_b_acquirer_acquisition_value
  exception art_37_1_b_acquirer_not_applicable
  definition acquirer_acquisition_amount
  under condition is_transmission and transmission_title = Onerous and asset_kind = UnlistedSecurity
  consequence equals Present content gross_transmission_value
```

## 11. `Over65PrimaryResidenceExemption` — exención del art. 33.4.b)

```catala-metadata
declaration scope Over65PrimaryResidenceExemption2025:
  input is_primary_residence content boolean
  input taxpayer_age content integer
  input dependency_situation content DependencySituation2025
  input capital_gain_or_loss content money
  internal age_requirement_met content boolean
  internal dependency_requirement_met content boolean
  output exempt_capital_gain content money
```

```catala
scope Over65PrimaryResidenceExemption2025:
  # Art. 33.4.b): "mayores de 65 años" = 65 años cumplidos o más (ADR 002, criterio AEAT).
  definition age_requirement_met equals taxpayer_age >= 65

  # Art. 33.4.b): dependencia severa (grado II) o gran dependencia (grado III)
  # de la Ley de promoción de la autonomía personal y atención a las personas en
  # situación de dependencia.
  definition dependency_requirement_met equals
    dependency_situation = SevereDependency or dependency_situation = MajorDependency

  label art_33_4_no_exemption
  definition exempt_capital_gain equals $0

  # Art. 33.4.b): exención de la ganancia obtenida al transmitir la vivienda
  # habitual.
  label art_33_4_b_primary_residence
  exception art_33_4_no_exemption
  definition exempt_capital_gain
  under condition is_primary_residence and (age_requirement_met or dependency_requirement_met) and capital_gain_or_loss > $0
  consequence equals capital_gain_or_loss
```

## 12. `WashSaleLossBlock` — antiaplicación de pérdidas (art. 33.5.e, f y g)

```catala-metadata
declaration scope WashSaleLossBlock2025:
  input asset_kind content CapitalAssetKind2025
  input transfer_date content date
  input reacquisition_date content optional of date
  input homogeneous_acquisition_date content optional of date
  input capital_gain_or_loss content money
  internal is_loss content boolean
  internal reacquired_within_following_year content boolean
  internal listed_homogeneous_values_within_two_months content boolean
  internal unlisted_homogeneous_values_within_one_year content boolean
  output computed_capital_gain_or_loss content money
  output deferred_capital_loss content money
```

- `reacquisition_date` es la fecha en que el transmitente vuelve a adquirir el mismo elemento patrimonial (art. 33.5.e); `Absent` cuando no lo readquiere.
- `homogeneous_acquisition_date` es la fecha de la adquisición de valores homogéneos anterior o posterior a la transmisión (art. 33.5.f y g); `Absent` cuando no hay ninguno en el entorno del precepto.
- `deferred_capital_loss` es el importe, con signo negativo, de la pérdida no computada que queda pendiente de integrar.

```catala
scope WashSaleLossBlock2025:
  definition is_loss equals capital_gain_or_loss < $0

  # Art. 33.5.e): el transmitente vuelve a adquirir el elemento "dentro del año
  # siguiente a la fecha de dicha transmisión"; el cómputo del plazo empieza el
  # día siguiente (art. 5.1 del Código Civil, ver ADR 001). Los extremos del
  # plazo se calculan con Date.add_round_down/Date.sub_round_down: si el día
  # equivalente no existe en el mes de vencimiento, el plazo vence el último día
  # del mes (art. 5.1 del Código Civil).
  definition reacquired_within_following_year equals
    match reacquisition_date with pattern
    -- Absent: false
    -- Present content reacquisition: reacquisition > transfer_date and reacquisition <= Date.add_round_down of transfer_date, 1 year

  # Art. 33.5.f): valores admitidos a negociación, "dentro de los dos meses
  # anteriores o posteriores a dichas transmisiones".
  definition listed_homogeneous_values_within_two_months equals
    match homogeneous_acquisition_date with pattern
    -- Absent: false
    -- Present content acquisition: asset_kind = ListedSecurity and acquisition >= Date.sub_round_down of transfer_date, 2 month and acquisition <= Date.add_round_down of transfer_date, 2 month

  # Art. 33.5.g): valores no admitidos a negociación, "en el año anterior o
  # posterior a dichas transmisiones".
  definition unlisted_homogeneous_values_within_one_year equals
    match homogeneous_acquisition_date with pattern
    -- Absent: false
    -- Present content acquisition: asset_kind = UnlistedSecurity and acquisition >= Date.sub_round_down of transfer_date, 1 year and acquisition <= Date.add_round_down of transfer_date, 1 year

  # Art. 33.5: la regla general del art. 34 se aplica salvo en los supuestos que
  # el propio apartado 5 excluye.
  label art_33_5_losses_computed
  definition computed_capital_gain_or_loss equals capital_gain_or_loss

  # Art. 33.5.e): pérdida no computable por readquisición dentro del año.
  label art_33_5_e_reacquisition_within_following_year
  exception art_33_5_losses_computed
  definition computed_capital_gain_or_loss
  under condition is_loss and reacquired_within_following_year
  consequence equals $0

  # Art. 33.5.f): pérdida no computable por valores homogéneos admitidos a
  # negociación adquiridos dentro de los dos meses anteriores o posteriores.
  label art_33_5_f_listed_homogeneous_values
  exception art_33_5_e_reacquisition_within_following_year
  definition computed_capital_gain_or_loss
  under condition is_loss and listed_homogeneous_values_within_two_months
  consequence equals $0

  # Art. 33.5.g): pérdida no computable por valores homogéneos no admitidos a
  # negociación adquiridos en el año anterior o posterior. Las letras f) y g) son
  # excluyentes entre sí por el tipo de valor; el encadenamiento solo fija el
  # árbol de excepciones.
  label art_33_5_g_unlisted_homogeneous_values
  exception art_33_5_f_listed_homogeneous_values
  definition computed_capital_gain_or_loss
  under condition is_loss and unlisted_homogeneous_values_within_one_year
  consequence equals $0

  # Art. 33.5, párrafos e, f y g: la pérdida excluida se integra en una
  # liquidación posterior, de modo que aquí queda como pérdida pendiente.
  definition deferred_capital_loss equals
    capital_gain_or_loss - computed_capital_gain_or_loss
```
