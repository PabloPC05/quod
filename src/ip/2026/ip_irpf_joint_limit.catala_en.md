> Module Ip_irpf_joint_limit


# W5-IP-19 — Límite conjunto de las cuotas de IRPF y de Patrimonio del 60 por ciento y reducción del 80 por ciento (escudo fiscal)

Fuente fijada: `sources/ip_19_1991/2026/BOE-A-1991-14392.md` (IP_19_1991, ejercicio 2026).

### Artículo 31. Límite de la cuota íntegra.

Uno. La cuota íntegra de este Impuesto conjuntamente con las cuotas del Impuesto sobre la Renta de las Personas Físicas, no podrá exceder, para los sujetos pasivos sometidos al impuesto por obligación personal, del 60 por 100 de la suma de las bases imponibles de este último. A estos efectos:

a) No se tendrá en cuenta la parte de la base imponible del ahorro derivada de ganancias y pérdidas patrimoniales que corresponda al saldo positivo de las obtenidas por las transmisiones de elementos patrimoniales adquiridos o de mejoras realizadas en los mismos con más de un año de antelación a la fecha de transmisión, ni la parte de las cuotas íntegras del Impuesto sobre la Renta de las Personas Físicas correspondientes a dicha parte de la base imponible del ahorro.

Se sumará a la base imponible del ahorro el importe de los dividendos y participaciones en beneficios a los que se refiere la letra a) del apartado 6 de la disposición transitoria vigésima segunda del texto refundido de la Ley del Impuesto sobre Sociedades aprobado por el Real Decreto Legislativo 4/2004, de 5 de marzo.

b) No se tendrá en cuenta la parte del Impuesto sobre el Patrimonio que corresponda a elementos patrimoniales que, por su naturaleza o destino, no sean susceptibles de producir los rendimientos gravados por la Ley del Impuesto sobre la Renta de las Personas Físicas.

c) En el supuesto de que la suma de ambas cuotas supere el límite anterior, se reducirá la cuota del Impuesto sobre el Patrimonio hasta alcanzar el límite indicado, sin que la reducción pueda exceder del 80 por 100.

Dos. Cuando los componentes de una unidad familiar hayan optado por la tributación conjunta en el Impuesto sobre la Renta de las Personas Físicas, el límite de las cuotas íntegras conjuntas de dicho Impuesto y de la del Impuesto sobre el Patrimonio, se calculará acumulando las cuotas íntegras devengadas por aquéllos en este último tributo. En su caso, la reducción que proceda practicar se prorrateará entre los sujetos pasivos en proporción a sus respectivas cuotas íntegras en el Impuesto sobre el Patrimonio, sin perjuicio de lo dispuesto en el apartado anterior.

```catala-metadata
# Art. 31 de la Ley 19/1991: límite de la cuota íntegra del Impuesto sobre el Patrimonio junto con las
# cuotas del IRPF —el 60 por 100 de la suma de las bases imponibles del IRPF—, con las exclusiones de
# las letras a) y b) del apartado uno, la reducción tope del 80 por 100 de la letra c) y la
# tributación conjunta del apartado dos.
declaration scope IpIrpfJointLimit:
  # Art. 31.uno LIP: «La cuota íntegra de este Impuesto conjuntamente con las cuotas del Impuesto
  # sobre la Renta de las Personas Físicas, no podrá exceder [...] del 60 por 100 de la suma de las
  # bases imponibles de este último».
  input ip_gross_tax content money
  input irpf_gross_tax content money
  input irpf_general_taxable_base content money
  input irpf_savings_taxable_base content money
  # Art. 31.uno.a) LIP: «No se tendrá en cuenta la parte de la base imponible del ahorro derivada de
  # ganancias y pérdidas patrimoniales que corresponda al saldo positivo de las obtenidas por las
  # transmisiones de elementos patrimoniales adquiridos o de mejoras realizadas en los mismos con
  # más de un año de antelación a la fecha de transmisión, ni la parte de las cuotas íntegras del
  # Impuesto sobre la Renta de las Personas Físicas correspondientes a dicha parte».
  input long_term_gains_in_savings_base content money
  input irpf_gross_tax_on_long_term_gains content money
  # Art. 31.uno.b) LIP: «No se tendrá en cuenta la parte del Impuesto sobre el Patrimonio que
  # corresponda a elementos patrimoniales que, por su naturaleza o destino, no sean susceptibles de
  # producir los rendimientos gravados por la Ley del Impuesto sobre la Renta de las Personas
  # Físicas». La clasificación de los bienes es un juicio del llamador.
  input assets_not_producing_irpf_income_value content money
  input ip_gross_tax_on_assets_not_producing_irpf_income content money
  # Art. 31.dos LIP: tributación conjunta de la unidad familiar en el IRPF, con acumulación de las
  # cuotas del IP y prorrateo de la reducción «en proporción a sus respectivas cuotas íntegras».
  input joint_filing_in_family_unit content boolean
  input family_unit_ip_gross_tax content list of money
  # Art. 31.uno.b) LIP: la parte excluida de las cuotas íntegras familiares de IP se aporta
  # agregada para los miembros de la unidad familiar.
  input family_unit_ip_gross_tax_on_assets_not_producing_irpf_income content money
  internal adjusted_bases_sum content money
  internal adjusted_ip_gross_tax content money
  internal adjusted_quotas content money
  internal reduction_amount_decimal content decimal
  output limit_amount content money
  output quotas_considered content money
  output excess_amount content money
  output reduction_amount content money
  output reduction_share content decimal
  output net_gross_tax content money
```

```catala
scope IpIrpfJointLimit:
  # Los importes de cada sumando se acotan individualmente a cero, conforme a ADR 003 §4.1.
  definition adjusted_bases_sum equals
    (Money.max of $0, irpf_general_taxable_base)
      + (Money.max of $0,
        (irpf_savings_taxable_base - Money.max of $0, long_term_gains_in_savings_base))

  definition adjusted_ip_gross_tax equals
    if joint_filing_in_family_unit
    then
      Money.max of $0,
        ((Money.sum of (map each family_ip_quota among family_unit_ip_gross_tax to
            Money.max of $0, family_ip_quota)
          - (Money.max of $0, family_unit_ip_gross_tax_on_assets_not_producing_irpf_income)
          - (Money.max of $0, ip_gross_tax))
          + Money.max of $0,
              (ip_gross_tax -
                (if assets_not_producing_irpf_income_value > $0
                 then Money.max of $0, ip_gross_tax_on_assets_not_producing_irpf_income
                 else $0)))
    else
      Money.max of $0,
        (ip_gross_tax -
          (if assets_not_producing_irpf_income_value > $0
           then Money.max of $0, ip_gross_tax_on_assets_not_producing_irpf_income
           else $0))

  definition adjusted_quotas equals
    adjusted_ip_gross_tax
      + Money.max of $0,
        (irpf_gross_tax - Money.max of $0, irpf_gross_tax_on_long_term_gains)

  # La parte de cuota del IP no considerada se descuenta por art. 31.uno.b); el límite
  # se aplica a los sumandos positivos de las bases (art. 31.uno y letra a).
  label joint_quota_limit_art_31_1
  definition limit_amount equals
    $1.00 * (60% * (decimal of adjusted_bases_sum))

  definition quotas_considered equals adjusted_quotas
  definition excess_amount equals Money.max of $0, (quotas_considered - limit_amount)

  # La letra b) excluye los bienes improductivos de quotas_considered, pero la letra c) aplica
  # el tope del 80 % a la cuota íntegra que se reduce (ADR 086). En tributación conjunta esta
  # base es la suma de las cuotas íntegras familiares del art. 31.dos.
  label maximum_ip_reduction_art_31_1_c
  definition reduction_amount_decimal equals
    if joint_filing_in_family_unit
    then
      Decimal.min of (decimal of excess_amount),
        (80% * (decimal of (Money.sum of (map each family_ip_quota among family_unit_ip_gross_tax to
            Money.max of $0, family_ip_quota))))
    else
      Decimal.min of (decimal of excess_amount),
        (80% * (decimal of (Money.max of $0, ip_gross_tax)))
  definition reduction_amount equals money of reduction_amount_decimal

  # En tributación individual, reduction_share es la fracción de la cuota íntegra total que se
  # reduce. En tributación conjunta es la participación de la cuota íntegra individual en la
  # familiar, usada para prorratear la reducción (art. 31.dos y ADR 086).
  definition reduction_share equals
    if joint_filing_in_family_unit
    then
      if Money.sum of (map each family_ip_quota among family_unit_ip_gross_tax to
        Money.max of $0, family_ip_quota) = $0
      then 0.0
      else
        (decimal of (Money.max of $0, ip_gross_tax))
          / (decimal of (Money.sum of (map each family_ip_quota among family_unit_ip_gross_tax to
              Money.max of $0, family_ip_quota)))
    else
      if Money.max of $0, ip_gross_tax = $0
      then 0.0
      else reduction_amount_decimal / (decimal of (Money.max of $0, ip_gross_tax))

  definition net_gross_tax equals
    if joint_filing_in_family_unit
    then
      Money.max of $0,
        money of (Decimal.max of 0.0,
          ((decimal of ip_gross_tax) - (reduction_amount_decimal * reduction_share)))
    else
      money of (Decimal.max of 0.0,
        ((decimal of ip_gross_tax) - reduction_amount_decimal))
```
