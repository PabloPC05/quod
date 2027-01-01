> Module Tax_bases_integration_2025
> Using Fiscal_types
> Using Employment_net
> Using Real_estate_income
> Using Movable_capital_income
> Using Business_objective_and_reductions
> Using Capital_gains_rules
> Using Capital_gains_exemptions
> Using Imputed_income

# Ley 35/2006 (LIRPF), artículos 44 a 49 — integración y compensación de rentas

*Módulo W1-13. Clasifica las rentas del contribuyente en renta general o renta del ahorro (arts. 44, 45 y 46), divide la base imponible en sus dos partes (art. 47.2) y determina la base imponible general (art. 48) y la base imponible del ahorro (art. 49), con la compensación cruzada limitada al 25 por ciento y el arrastre de los saldos negativos a los cuatro ejercicios siguientes.*

## Alcance del módulo

- `RelatedEntityCapitalIncomeSplit` — parte de los rendimientos del capital mobiliario del art. 25.2 que corresponde al exceso de los capitales propios cedidos a una entidad vinculada sobre el triple de sus fondos propios: es renta general y no renta del ahorro (art. 46.a), párrafos segundo a cuarto.
- `GeneralTaxBase` — base imponible general (arts. 45, 47.2.a y 48).
- `SavingsTaxBase` — base imponible del ahorro (arts. 46, 47.2.b y 49).

*Preceptos de los artículos 44 a 49 que **no** se modelan aquí:*

- Art. 44: no fija ninguna cuantía; su clasificación se agota en los arts. 45 y 46.
- Rentas exentas (arts. 6 y 7 LIRPF): no se integran en ninguna de las dos bases y el llamador no las aporta (`Exemptions_and_accrual`, W1-01).
- Rentas atribuidas por las entidades en régimen de atribución de rentas (arts. 86 a 90): conservan la naturaleza que tienen en la entidad y se aportan ya integradas en el rendimiento o la ganancia de su fuente (`Imputed_income.IncomeAttributionRegime`, W1-10).
- Art. 84.2 y art. 50: la reducción por tributación conjunta y las bases liquidables son de `Tax_base_reductions` (W1-14); las dos bases imponibles de este módulo son su entrada.

## 1. Clases de renta (art. 44)

A efectos del cálculo del Impuesto, las rentas del contribuyente se clasificarán, según proceda, como renta general o como renta del ahorro.

## 2. Renta general (art. 45)

Formarán la renta general los rendimientos y las ganancias y pérdidas patrimoniales que con arreglo a lo dispuesto en el artículo siguiente no tengan la consideración de renta del ahorro, así como las imputaciones de renta a que se refieren los artículos 85, 91, 92 y 95 de esta Ley y el Capítulo II del Título VII del texto refundido de la Ley del Impuesto sobre Sociedades.

- **Modelado.** `GeneralTaxBase` integra en su saldo del párrafo a) los rendimientos netos del trabajo, del capital inmobiliario, del capital mobiliario general y de las actividades económicas y las imputaciones de renta de los arts. 85, 91, 92 y 95 LIRPF y del Capítulo II del Título VII del texto refundido de la Ley del Impuesto sobre Sociedades.
- Las ganancias y pérdidas patrimoniales que no sean renta del ahorro entran en el párrafo b). En la Oleada 1 el único supuesto es la ganancia patrimonial no justificada del art. 39 LIRPF, que el propio art. 39 manda integrar en la base liquidable general y que `Capital_gains_exemptions` entrega como `unjustified_capital_gain`.

## 3. Renta del ahorro (art. 46)

Constituyen la renta del ahorro:

a) Los rendimientos del capital mobiliario previstos en los apartados 1, 2 y 3 del artículo 25 de esta Ley.

No obstante, formarán parte de la renta general los rendimientos del capital mobiliario previstos en el apartado 2 del artículo 25 de esta Ley correspondientes al exceso del importe de los capitales propios cedidos a una entidad vinculada respecto del resultado de multiplicar por tres los fondos propios, en la parte que corresponda a la participación del contribuyente, de esta última.

A efectos de computar dicho exceso, se tendrá en consideración el importe de los fondos propios de la entidad vinculada reflejados en el balance correspondiente al último ejercicio cerrado con anterioridad a la fecha de devengo del Impuesto y el porcentaje de participación del contribuyente existente en esta fecha.

En los supuestos en los que la vinculación no se defina en función de la relación socios o partícipes-entidad, el porcentaje de participación a considerar será el 25 por ciento.

b) Las ganancias y pérdidas patrimoniales que se pongan de manifiesto con ocasión de transmisiones de elementos patrimoniales.

- **Modelado.** El saldo del párrafo a) lo aporta el rendimiento neto del capital mobiliario del ahorro (`Movable_capital_income.NetMovableCapitalIncome`, W1-05) y el del párrafo b) el saldo de las ganancias y pérdidas patrimoniales puestas de manifiesto con ocasión de transmisiones, ya depurado de las pérdidas no computables del art. 33.5 (`Capital_gains_rules`, W1-08), de las exenciones de los arts. 33.4 y 38 y del abatimiento de la DT 9.ª (`Capital_gains_exemptions`, W1-09).

### 3.1 Exceso de capitales propios cedidos a una entidad vinculada (art. 46.a, párrafos segundo a cuarto)

```catala-metadata
declaration scope RelatedEntityCapitalIncomeSplit2025:
  input related_party_capital_ceded content money
  input related_party_equity_value content money
  input shareholding_relationship content boolean
  input participation_percentage content decimal
  input related_party_movable_capital_income content money
  internal relevant_participation_percentage content decimal
  internal excess_capital content money
  internal excess_capital_share content decimal
  output excess_related_party_income content money
```

- `related_party_capital_ceded` — «el importe de los capitales propios cedidos a una entidad vinculada» (párrafo segundo).
- `related_party_equity_value` — «el importe de los fondos propios de la entidad vinculada reflejados en el balance correspondiente al último ejercicio cerrado con anterioridad a la fecha de devengo del Impuesto» (párrafo tercero).
- `participation_percentage` — «el porcentaje de participación del contribuyente existente en esta fecha» (párrafo tercero). `shareholding_relationship` indica si la vinculación se define en función de la relación socios o partícipes-entidad: si no, el párrafo cuarto fija el 25 por ciento.
- `related_party_movable_capital_income` — rendimientos del apartado 2 del art. 25 obtenidos de la entidad vinculada.
- **Nota de interpretación.** El párrafo segundo no fija cómo se determinan los rendimientos «correspondientes» al exceso: se prorratean por el capital que los genera (`exceso / capitales cedidos`), que es la lectura que mantiene la proporcionalidad del precepto, porque el triple de los fondos propios limita el capital cedido y el exceso se mide en capital. Tampoco reparte el precepto los gastos deducibles del art. 26 entre la parte general y la del ahorro; se traslada a la renta general el importe de los rendimientos correspondientes al exceso y el resto queda en la base del ahorro. Ambas son decisiones de modelado, no texto del BOE: si el Integrador adopta otro criterio, los cambios se concentran en `excess_capital_share`.

```catala
scope RelatedEntityCapitalIncomeSplit2025:
  # Art. 46.a), párrafo cuarto: cuando la vinculación no se define en función de
  # la relación socios o partícipes-entidad, el porcentaje es el 25 por ciento.
  definition relevant_participation_percentage equals
    if shareholding_relationship then participation_percentage else 25%

  # Art. 46.a), párrafos segundo y tercero: el exceso es el capital cedido que
  # supera el resultado de multiplicar por tres los fondos propios en la parte
  # que corresponde a la participación del contribuyente.
  definition excess_capital equals
    Money.max of $0, (related_party_capital_ceded - (related_party_equity_value * (relevant_participation_percentage * 3.0)))

  # Art. 46.a), párrafo segundo: «los rendimientos (...) correspondientes al
  # exceso». El precepto no fija la fórmula del reparto; se atribuye al exceso
  # la parte del rendimiento proporcional al capital que lo genera (ver la nota
  # de interpretación de este apartado).
  definition excess_capital_share equals
    if related_party_capital_ceded > $0
    then decimal of excess_capital / decimal of related_party_capital_ceded
    else 0.0

  # Art. 46.a), párrafo primero: sin exceso, todo el rendimiento del apartado 2
  # del art. 25 es renta del ahorro.
  label art_46_a_rendimientos_del_ahorro
  definition excess_related_party_income equals $0

  # Art. 46.a), párrafo segundo: «No obstante, formarán parte de la renta
  # general» los rendimientos correspondientes al exceso.
  label art_46_a_segundo_parrafo_exceso
  exception art_46_a_rendimientos_del_ahorro
  definition excess_related_party_income
  under condition excess_capital > $0
  consequence equals related_party_movable_capital_income * excess_capital_share
```

## 4. División de la base imponible (art. 47)

1\. Para el cálculo de la base imponible, las cuantías positivas o negativas de las rentas del contribuyente se integrarán y compensarán de acuerdo con lo previsto en esta Ley.

2\. Atendiendo a la clasificación de la renta, la base imponible se dividirá en dos partes:

a) La base imponible general.

b) La base imponible del ahorro.

- **Modelado.** El art. 47 no fija cuantías: obliga a calcular dos bases separadas, que son las salidas de `GeneralTaxBase` y `SavingsTaxBase`.

## 5. Base imponible general (art. 48)

La base imponible general será el resultado de sumar los siguientes saldos:

a) El saldo resultante de integrar y compensar entre sí, sin limitación alguna, en cada período impositivo, los rendimientos y las imputaciones de renta a que se refiere el artículo 45 de esta Ley.

b) El saldo positivo resultante de integrar y compensar, exclusivamente entre sí, en cada período impositivo, las ganancias y pérdidas patrimoniales, excluidas las previstas en el artículo siguiente.

Si el resultado de la integración y compensación a que se refiere este párrafo arrojase saldo negativo, su importe se compensará con el saldo positivo de las rentas previstas en el párrafo a) de este artículo, obtenido en el mismo período impositivo, con el límite del 25 por ciento de dicho saldo positivo.

Si tras dicha compensación quedase saldo negativo, su importe se compensará en los cuatro años siguientes en el mismo orden establecido en los párrafos anteriores.

La compensación deberá efectuarse en la cuantía máxima que permita cada uno de los ejercicios siguientes y sin que pueda practicarse fuera del plazo de cuatro años mediante la acumulación a pérdidas patrimoniales de ejercicios posteriores.

- **Modelado.** El párrafo a) se integra «sin limitación alguna»: todos los rendimientos y las imputaciones de renta del art. 45 se suman en un único saldo. El párrafo b) solo se suma cuando es positivo; si es negativo, se compensa con el saldo positivo del párrafo a) con el límite del 25 por ciento de ese saldo y el resto queda pendiente para los cuatro ejercicios siguientes.
- El límite se calcula sobre el saldo positivo de las rentas del párrafo a) del propio período, de modo que si ese saldo no es positivo no hay compensación posible y el saldo negativo de las ganancias y pérdidas se arrastra íntegro.
- `pending_capital_losses_from_prior_years` recibe el saldo negativo pendiente de los cuatro ejercicios anteriores: se compensa «en el mismo orden», es decir, primero con las ganancias y pérdidas del período y después, si subsiste saldo negativo, con el saldo positivo del párrafo a) y su límite del 25 por ciento.

```catala-metadata
declaration scope GeneralTaxBase2025:
  input net_employment_income content money
  input net_real_estate_income content money
  input net_general_movable_capital_income content money
  input business_net_income_after_reductions content money
  input imputed_real_estate_income content money
  input cfc_imputed_income content money
  input image_rights_imputed_income content money
  input tax_haven_iic_imputed_income content money
  input corporate_transparency_imputed_income content money
  input excess_related_party_income content money
  input general_capital_gain_or_loss content money
  input pending_capital_losses_from_prior_years content money
  internal income_and_imputation_balance content money
  internal capital_gain_or_loss_balance content money
  internal compensation_limit content money
  internal compensated_capital_loss content money
  output general_tax_base content money
  output pending_capital_loss_carried_forward content money
```

- `net_employment_income`, `net_real_estate_income`, `business_net_income_after_reductions`, `net_general_movable_capital_income` y `excess_related_party_income`: rendimientos del trabajo (arts. 17 a 20), del capital inmobiliario (arts. 22 a 24), de las actividades económicas (arts. 27 a 32), del capital mobiliario de la renta general (art. 25.4) y la parte del art. 25.2 que el art. 46.a) traslada a la renta general.
- `imputed_real_estate_income` (art. 85), `cfc_imputed_income` (art. 91), `image_rights_imputed_income` (art. 92), `tax_haven_iic_imputed_income` (art. 95) y `corporate_transparency_imputed_income` (Capítulo II del Título VII del texto refundido de la Ley del Impuesto sobre Sociedades, a la que remite el art. 45).
- `general_capital_gain_or_loss` — ganancias y pérdidas patrimoniales «excluidas las previstas en el artículo siguiente» (art. 48.b). El único supuesto modelado en la Oleada 1 es la ganancia patrimonial no justificada del art. 39 LIRPF.
- `pending_capital_losses_from_prior_years` — saldo negativo pendiente de los cuatro ejercicios anteriores, en positivo; `pending_capital_loss_carried_forward` — saldo negativo que queda pendiente al cerrar el período, en positivo.

```catala
scope GeneralTaxBase2025:
  # Art. 48.a), en relación con el art. 45: los rendimientos y las imputaciones
  # de renta se integran y compensan entre sí sin limitación alguna.
  definition income_and_imputation_balance equals
    net_employment_income + net_real_estate_income + net_general_movable_capital_income
    + business_net_income_after_reductions + imputed_real_estate_income
    + cfc_imputed_income + image_rights_imputed_income
    + tax_haven_iic_imputed_income + corporate_transparency_imputed_income
    + excess_related_party_income

  # Art. 48.b): las ganancias y pérdidas patrimoniales se integran y compensan
  # exclusivamente entre sí; los saldos negativos pendientes de ejercicios
  # anteriores se compensan en el mismo orden, primero aquí.
  definition capital_gain_or_loss_balance equals
    general_capital_gain_or_loss - pending_capital_losses_from_prior_years

  # Art. 48.b), párrafo segundo: el límite del 25 por ciento se aplica sobre el
  # saldo positivo de las rentas y las imputaciones del párrafo a).
  definition compensation_limit equals
    Money.max of $0, (income_and_imputation_balance * 25%)

  definition compensated_capital_loss equals
    if capital_gain_or_loss_balance < $0
    then Money.min of ($0 - capital_gain_or_loss_balance), compensation_limit
    else $0

  # Art. 48: la base imponible general es la suma de los dos saldos.
  label art_48_suma_de_los_saldos
  definition general_tax_base equals
    income_and_imputation_balance + capital_gain_or_loss_balance

  # Art. 48.b), párrafo segundo: si el saldo es negativo, se compensa con el
  # saldo positivo del párrafo a) con el límite del 25 por ciento de dicho saldo
  # positivo. Sin saldo positivo en el párrafo a) el límite es cero y no hay
  # compensación posible.
  label art_48_b_segundo_parrafo_limite_25
  exception art_48_suma_de_los_saldos
  definition general_tax_base
  under condition capital_gain_or_loss_balance < $0
  consequence equals
    income_and_imputation_balance - compensated_capital_loss

  # Art. 48.b), párrafo tercero: el saldo negativo que no se compensa queda para
  # los cuatro ejercicios siguientes.
  definition pending_capital_loss_carried_forward equals
    Money.max of $0, (($0 - capital_gain_or_loss_balance) - compensated_capital_loss)
```

## 6. Base imponible del ahorro (art. 49)

1\. La base imponible del ahorro estará constituida por el saldo positivo de sumar los siguientes saldos:

a) El saldo positivo resultante de integrar y compensar, exclusivamente entre sí, en cada período impositivo, los rendimientos a que se refiere el artículo 46 de esta Ley.

Si el resultado de la integración y compensación a que se refiere este párrafo arrojase saldo negativo, su importe se compensará con el saldo positivo de las rentas previstas en la letra b) de este apartado, obtenido en el mismo período impositivo, con el límite del 25 por ciento de dicho saldo positivo.

Si tras dicha compensación quedase saldo negativo, su importe se compensará en los cuatro años siguientes en el mismo orden establecido en los párrafos anteriores.

b) El saldo positivo resultante de integrar y compensar, exclusivamente entre sí, en cada período impositivo, las ganancias y pérdidas patrimoniales obtenidas en el mismo a que se refiere el artículo 46 de esta Ley.

Si el resultado de la integración y compensación a que se refiere este párrafo arrojase saldo negativo, su importe se compensará con el saldo positivo de las rentas previstas en la letra a) de este apartado, obtenido en el mismo período impositivo, con el límite del 25 por ciento de dicho saldo positivo.

Si tras dicha compensación quedase saldo negativo, su importe se compensará en los cuatro años siguientes en el mismo orden establecido en los párrafos anteriores.

2\. Las compensaciones previstas en el apartado anterior deberán efectuarse en la cuantía máxima que permita cada uno de los ejercicios siguientes y sin que puedan practicarse fuera del plazo a que se refiere el apartado anterior mediante la acumulación a rentas negativas de ejercicios posteriores.

- **Modelado.** La base es el «saldo positivo» de sumar los dos saldos del apartado 1. Cada letra solo aporta su saldo cuando es positivo; cuando una es negativa se compensa con el saldo positivo de la otra con el límite del 25 por ciento de ese saldo positivo y el resto queda pendiente para los cuatro ejercicios siguientes (apartado 2). Si los dos saldos son negativos no hay saldo positivo con el que compensar: la base es cero y los dos saldos quedan pendientes.
- El saldo de la letra a) se minora en la parte del art. 25.2 que el art. 46.a), párrafo segundo, traslada a la renta general (`excess_related_party_income`), de modo que esa renta no se compute dos veces.
- `pending_movable_capital_income_loss_from_prior_years` y `pending_savings_capital_loss_from_prior_years` reciben los saldos negativos pendientes de los cuatro ejercicios anteriores de cada letra, en positivo; se compensan «en el mismo orden», primero dentro de su propia letra y después con el saldo positivo de la otra letra y su límite del 25 por ciento.
- **Orden de compensación (ADR 087).** El límite del 25 por ciento se calcula sobre el saldo positivo de la letra de destino «obtenido en el mismo período impositivo», es decir, el saldo del período antes de compensar nada, y es un límite **conjunto**: lo comparten la compensación cruzada del período y la de las pérdidas pendientes que crucen a esa misma letra. El orden es: (1) compensación cruzada de los saldos del período; (2) cada pendiente se absorbe dentro de su propia letra, sin límite, contra el saldo positivo que le queda; (3) el resto de cada pendiente cruza a la otra letra con el remanente del límite conjunto y con el saldo positivo que le queda a esa letra. Es el criterio del Manual práctico de Renta 2025 de la AEAT, capítulo 12, caso práctico («límite conjunto del 25 por 100 de dicho saldo», 25 por 100 s/4.000 = 1.000; se compensan 800 del período, 2.800 dentro de su letra y 200 de los 500 pendientes, base 200).

```catala-metadata
declaration scope SavingsTaxBase2025:
  input net_movable_capital_income content money
  input excess_related_party_income content money
  input savings_capital_gain_or_loss content money
  input pending_movable_capital_income_loss_from_prior_years content money
  input pending_savings_capital_loss_from_prior_years content money
  internal movable_capital_income_balance content money
  internal savings_capital_balance content money
  internal movable_capital_compensation_limit content money
  internal savings_capital_compensation_limit content money
  internal compensated_movable_capital_loss content money
  internal compensated_savings_capital_loss content money
  internal movable_balance_after_period_compensation content money
  internal savings_balance_after_period_compensation content money
  internal movable_compensation_limit_remaining content money
  internal savings_compensation_limit_remaining content money
  internal absorbed_movable_pending_loss content money
  internal absorbed_savings_pending_loss content money
  internal movable_balance_after_pending_absorption content money
  internal savings_balance_after_pending_absorption content money
  internal movable_pending_loss_remaining content money
  internal savings_pending_loss_remaining content money
  internal cross_compensated_movable_pending_loss content money
  internal cross_compensated_savings_pending_loss content money
  internal movable_capital_final_balance content money
  internal savings_capital_final_balance content money
  output savings_tax_base content money
  output pending_movable_capital_income_loss_carried_forward content money
  output pending_savings_capital_loss_carried_forward content money
```

- `net_movable_capital_income` — rendimiento neto del capital mobiliario del ahorro (arts. 25.1 a 25.3 y 26), de `Movable_capital_income.NetMovableCapitalIncome` (W1-05).
- `excess_related_party_income` — salida de `RelatedEntityCapitalIncomeSplit`.
- `savings_capital_gain_or_loss` — saldo de las ganancias y pérdidas patrimoniales del art. 46.b), depurado por `Capital_gains_rules` (W1-08) y `Capital_gains_exemptions` (W1-09).

```catala
scope SavingsTaxBase2025:
  # Art. 49.1.a), en relación con el art. 46.a): saldo del período de la letra a),
  # sin la parte que el art. 46.a), párrafo segundo, traslada a la renta general.
  # Las pérdidas pendientes de ejercicios anteriores no se restan aquí: se
  # compensan después, «en el mismo orden» (ADR 087).
  definition movable_capital_income_balance equals
    net_movable_capital_income - excess_related_party_income

  # Art. 49.1.b), en relación con el art. 46.b): saldo del período de la letra b).
  definition savings_capital_balance equals
    savings_capital_gain_or_loss

  # Art. 49.1.a) y b), párrafo segundo: el límite del 25 por ciento se calcula
  # sobre el saldo positivo de la letra de destino «obtenido en el mismo período
  # impositivo», antes de practicar compensación alguna (Manual AEAT 2025, cap. 12:
  # «25 por 100 s/4.000»; ADR 087). Es un límite conjunto: lo comparten la
  # compensación del período y la de las pendientes que crucen a esa letra.
  definition movable_capital_compensation_limit equals
    Money.max of $0, (movable_capital_income_balance * 25%)
  definition savings_capital_compensation_limit equals
    Money.max of $0, (savings_capital_balance * 25%)

  # Art. 49.1.a), párrafo segundo: el saldo negativo del período de la letra a) se
  # compensa con el saldo positivo del período de la letra b), con el límite
  # conjunto de esta última.
  definition compensated_movable_capital_loss equals
    if movable_capital_income_balance < $0
    then Money.min of ($0 - movable_capital_income_balance), savings_capital_compensation_limit
    else $0

  # Art. 49.1.b), párrafo segundo: y a la inversa. Las dos direcciones son
  # excluyentes: la cruzada exige saldo negativo en el origen y positivo en el
  # destino, de modo que a lo sumo una de las dos se practica.
  definition compensated_savings_capital_loss equals
    if savings_capital_balance < $0
    then Money.min of ($0 - savings_capital_balance), movable_capital_compensation_limit
    else $0

  # Saldos de cada letra tras la compensación cruzada del período, y remanente del
  # límite conjunto de cada letra de destino.
  definition movable_balance_after_period_compensation equals
    movable_capital_income_balance + compensated_movable_capital_loss - compensated_savings_capital_loss
  definition savings_balance_after_period_compensation equals
    savings_capital_balance - compensated_movable_capital_loss + compensated_savings_capital_loss
  definition movable_compensation_limit_remaining equals
    movable_capital_compensation_limit - compensated_savings_capital_loss
  definition savings_compensation_limit_remaining equals
    savings_capital_compensation_limit - compensated_movable_capital_loss

  # Art. 49.1.a) y b), párrafo tercero («en el mismo orden establecido en los
  # párrafos anteriores»): cada pendiente se compensa primero dentro de su propia
  # letra, contra el saldo positivo que le queda, sin límite (la integración dentro
  # de la letra no tiene tope; el 25 por ciento solo limita la cruzada).
  definition absorbed_movable_pending_loss equals
    Money.min of pending_movable_capital_income_loss_from_prior_years, (Money.max of $0, movable_balance_after_period_compensation)
  definition absorbed_savings_pending_loss equals
    Money.min of pending_savings_capital_loss_from_prior_years, (Money.max of $0, savings_balance_after_period_compensation)
  definition movable_balance_after_pending_absorption equals
    movable_balance_after_period_compensation - absorbed_movable_pending_loss
  definition savings_balance_after_pending_absorption equals
    savings_balance_after_period_compensation - absorbed_savings_pending_loss
  definition movable_pending_loss_remaining equals
    pending_movable_capital_income_loss_from_prior_years - absorbed_movable_pending_loss
  definition savings_pending_loss_remaining equals
    pending_savings_capital_loss_from_prior_years - absorbed_savings_pending_loss

  # Art. 49.1.a) y b), párrafos segundo y tercero, y apartado 2 («en la cuantía
  # máxima que permita cada uno de los ejercicios siguientes»): el resto de cada
  # pendiente cruza a la otra letra con el remanente del límite conjunto de esa
  # letra y con el saldo positivo que le queda (Manual AEAT 2025, cap. 12: «límite
  # conjunto del 25 por 100 de dicho saldo»; ADR 087).
  definition cross_compensated_movable_pending_loss equals
    Money.min of movable_pending_loss_remaining, (Money.min of savings_compensation_limit_remaining, (Money.max of $0, savings_balance_after_pending_absorption))
  definition cross_compensated_savings_pending_loss equals
    Money.min of savings_pending_loss_remaining, (Money.min of movable_compensation_limit_remaining, (Money.max of $0, movable_balance_after_pending_absorption))

  # Saldos finales de cada letra tras todas las compensaciones.
  definition movable_capital_final_balance equals
    movable_balance_after_pending_absorption - cross_compensated_savings_pending_loss
  definition savings_capital_final_balance equals
    savings_balance_after_pending_absorption - cross_compensated_movable_pending_loss

  # Art. 49.1: la base imponible del ahorro es el saldo positivo de sumar los dos
  # saldos del apartado.
  label art_49_1_suma_de_los_saldos
  definition savings_tax_base equals
    movable_capital_final_balance + savings_capital_final_balance

  # Art. 49.1.a), párrafo segundo: si el saldo final de la letra a) es negativo no
  # entra en la suma; se ha compensado con la letra b) hasta donde alcanzaba el
  # límite y el resto queda pendiente para los cuatro ejercicios siguientes.
  label art_49_1_a_segundo_parrafo_limite_25
  exception art_49_1_suma_de_los_saldos
  definition savings_tax_base
  under condition movable_capital_final_balance < $0
  consequence equals Money.max of $0, savings_capital_final_balance

  # Art. 49.1.b), párrafo segundo: y a la inversa. Si los dos saldos finales son
  # negativos no hay saldo positivo con el que compensar y la base es cero.
  label art_49_1_b_segundo_parrafo_limite_25
  exception art_49_1_a_segundo_parrafo_limite_25
  definition savings_tax_base
  under condition savings_capital_final_balance < $0
  consequence equals Money.max of $0, movable_capital_final_balance

  # Art. 49.1.a), párrafo tercero, y apartado 2: lo que no se compensa de la letra
  # a) —el resto de su saldo negativo del período más su pendiente sin compensar—
  # queda para los cuatro ejercicios siguientes.
  definition pending_movable_capital_income_loss_carried_forward equals
    (Money.max of $0, ($0 - movable_capital_final_balance)) + (movable_pending_loss_remaining - cross_compensated_movable_pending_loss)

  # Art. 49.1.b), párrafo tercero, y apartado 2.
  definition pending_savings_capital_loss_carried_forward equals
    (Money.max of $0, ($0 - savings_capital_final_balance)) + (savings_pending_loss_remaining - cross_compensated_savings_pending_loss)
```

## 7. Composición con los módulos de la tanda anterior

Las dos bases consumen las salidas ya calculadas de los módulos de Batch 1 como entradas de tipo `money`: ningún rendimiento se recalcula aquí (`docs/CATALA_1X_SPEC.md` §6, «Sub-scopes»).

| Entrada | Origen |
| :--- | :--- |
| `net_employment_income` | `Employment_net.NetEmploymentIncome` (W1-03) |
| `net_real_estate_income` | `Real_estate_income.NetRealEstateIncome` (W1-04) |
| `net_general_movable_capital_income` | `Movable_capital_income.NetMovableCapitalIncome` (W1-05); hoy es una variable `internal` de ese *scope*, ver la nota final |
| `business_net_income_after_reductions` | `Business_objective_and_reductions.BusinessIncomeReductions` (W1-07); `Business_direct_estimation.DirectBusinessNetIncome` (W1-06) aporta el rendimiento antes de las reducciones del art. 32 |
| `imputed_real_estate_income` | `Imputed_income.ImputedRealEstateIncome` (W1-10) |
| `cfc_imputed_income` | `Imputed_income.ImageRightsAndCFC` (W1-10) |
| `image_rights_imputed_income` | `Imputed_income.ImageRightsAndCFC` (W1-10) |
| `tax_haven_iic_imputed_income` | Art. 95 LIRPF; sin módulo en la Oleada 1 |
| `corporate_transparency_imputed_income` | Art. 45 LIRPF, remisión al Capítulo II del Título VII del texto refundido de la Ley del Impuesto sobre Sociedades; esa norma no está en `sources/` |
| `excess_related_party_income` | `RelatedEntityCapitalIncomeSplit` |
| `general_capital_gain_or_loss` | `Capital_gains_exemptions.UnjustifiedCapitalGain` (W1-09, art. 39) |
| `net_movable_capital_income` | `Movable_capital_income.NetMovableCapitalIncome` (W1-05) |
| `savings_capital_gain_or_loss` | Saldo de `Capital_gains_rules.WashSaleLossBlock` (W1-08) minorado por las exenciones y el abatimiento de `Capital_gains_exemptions` (W1-09) |

- **Nota para el Integrador.** La parte general del rendimiento neto del capital mobiliario (`net_general_movable_capital_income`) es hoy una variable `internal` de `Movable_capital_income.NetMovableCapitalIncome`: para cablearla hay que publicarla como `output` en `Movable_capital_income`. No se recalcula aquí para no duplicar el art. 26.
