> Module Ip_irpf_joint_limit

# W5-IP-19 — Límite conjunto de las cuotas de IRPF y de Patrimonio del 60 por ciento y reducción del 80 por ciento (escudo fiscal)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/ip_itsgf.json`, ticket `W5-IP-19`; artículos: IP 31). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `f5afabd8fd73672405c9971d14984178beb804e48d71e9b35d7aac0a8099092a`) al implementar el bloque `catala`.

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
  internal adjusted_bases_sum content money
  internal adjusted_ip_gross_tax content money
  internal adjusted_quotas content money
  output limit_amount content money
  output quotas_considered content money
  output excess_amount content money
  output reduction_amount content money
  output reduction_share content decimal
  output net_gross_tax content money
```
