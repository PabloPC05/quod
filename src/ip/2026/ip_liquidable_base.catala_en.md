> Module Ip_liquidable_base


# W5-IP-16 — Base liquidable: mínimo exento estatal de 700.000 euros y mínimo aprobado por la Comunidad Autónoma

Fuente fijada: `sources/ip_19_1991/2026/BOE-A-1991-14392.md` (IP_19_1991, ejercicio 2026).

### Artículo 28. Base liquidable.

Uno. En el supuesto de obligación personal, la base imponible se reducirá, en concepto de mínimo exento, en el importe que haya sido aprobado por la Comunidad Autónoma.

Dos. Si la Comunidad Autónoma no hubiese regulado el mínimo exento a que se refiere el apartado anterior, la base imponible se reducirá en 700.000 euros.

Tres. El mínimo exento señalado en el apartado anterior será aplicable en el caso de sujetos pasivos no residentes que tributen por obligación personal de contribuir y a los sujetos pasivos sometidos a obligación real de contribuir.

```catala-metadata
# Art. 28 de la Ley 19/1991: base liquidable del Impuesto sobre el Patrimonio. El mínimo exento es el
# que apruebe la Comunidad Autónoma y, si no lo aprueba, 700.000 euros; el mínimo del apartado dos
# se aplica también a los no residentes y a los sujetos por obligación real.
declaration scope IpExemptMinimum:
  # Art. 28.uno LIP: «la base imponible se reducirá, en concepto de mínimo exento, en el importe que
  # haya sido aprobado por la Comunidad Autónoma».
  input regional_minimum_approved content boolean
  input regional_minimum_amount content money
  # Art. 28.tres LIP: el mínimo del apartado dos se aplica a los no residentes por obligación
  # personal y a los sujetos por obligación real.
  input taxes_under_real_obligation content boolean
  output exempt_minimum content money
  output statutory_minimum_applied content boolean

declaration scope IpLiquidableBase:
  # Art. 28.dos LIP: si la Comunidad Autónoma no ha regulado el mínimo, «la base imponible se
  # reducirá en 700.000 euros».
  input taxable_base content money
  input exempt_minimum content money
  output liquidable_base content money
```

```catala
scope IpExemptMinimum:
  # El mínimo autonómico del apartado uno rige en obligación personal. El mínimo estatal
  # de 700.000 euros del apartado dos se extiende por el apartado tres a obligación real.
  label regional_minimum_for_personal_obligation_art_28_1
  definition exempt_minimum equals
    if regional_minimum_approved and not (taxes_under_real_obligation)
    then regional_minimum_amount
    else $700,000.00

  definition statutory_minimum_applied equals
    not (regional_minimum_approved and not (taxes_under_real_obligation))

scope IpLiquidableBase:
  # Art. 28: la reducción no produce una base liquidable negativa.
  definition liquidable_base equals
    Money.max of $0, (taxable_base - exempt_minimum)
```
