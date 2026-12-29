> Module Isd_andalucia_inheritance_bonus
> Using Isd_state_tariff_and_tax

# W8-AN-08 · ISD 2026 · Andalucía · Sucesiones · bonificación

La cuota exacta incluye, en su caso, los seguros de vida.
El beneficio se limita al saldo tras deducciones estatales. Beneficio y neto
se redondean por separado desde la cuota exacta.

Fuente literal de los artículos y remisiones del contrato (ADR 083 §3).
`sources/ccaa/2026/andalucia/BOE-A-2021-17915.md`

###### Artículo 39. Bonificación en adquisiciones «mortis causa».

Los contribuyentes incluidos en los Grupos I y II de los previstos en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, o en los supuestos de equiparaciones establecidos en el artículo 26, aplicarán una bonificación del 99% en la cuota tributaria derivada de adquisiciones *mortis causa,* incluidas las de los beneficiarios de pólizas de seguro de vida.

###### Artículo 26. Mejora de las reducciones de la base imponible, coeficientes multiplicadores y bonificaciones de la cuota mediante equiparaciones.

1\. A los efectos establecidos en el apartado 2 de este artículo, se establecen las siguientes equiparaciones:

a) Las parejas o uniones de hecho inscritas en el Registro de Parejas de Hecho de la Comunidad Autónoma de Andalucía o en registros análogos de otras administraciones públicas se equipararán a los cónyuges.

b) Las personas objeto de un acogimiento familiar permanente y guarda con fines de adopción se equipararán a los adoptados.

c) Las personas que realicen un acogimiento familiar permanente y guarda con fines de adopción se equipararán a los adoptantes.

Se entiende por acogimiento familiar permanente y guarda con fines de adopción los constituidos con arreglo a la Ley 1/1998, de 20 de abril, de los Derechos y la Atención al Menor o norma que la sustituya y las disposiciones del Código Civil.

2\. Las equiparaciones previstas en el presente artículo se aplicarán a:

a) Las reducciones en la base imponible, coeficientes multiplicadores y bonificaciones en la cuota previstas en el Capítulo III del Título I de la presente Ley.

b) Las reducciones en la base imponible previstas en el artículo 20 de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones.

## Interfaz

```catala-metadata
declaration scope IsdAndaluciaInheritanceBonus:
  input current_tax_exact content decimal
  input state_deductions content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  output regional_bonus_amount content money
  output net_tax content money
```

## Cálculo

```catala
declaration available_tax content decimal
  depends on current_tax content decimal, deductions content money
  equals Decimal.max of 0.0, (current_tax - (decimal of deductions))

scope IsdAndaluciaInheritanceBonus:
  assertion current_tax_exact >= 0.0 and state_deductions >= $0

  label no_bonus
  definition regional_bonus_amount equals $0
  exception no_bonus
  definition regional_bonus_amount
  under condition relationship_group = GroupI or relationship_group = GroupII
  consequence equals
    let balance equals available_tax of current_tax_exact, state_deductions in
    let benefit equals 99% * current_tax_exact in
    $1 * (Decimal.min of balance, benefit)

  label after_state_deductions
  definition net_tax equals $1 * (available_tax of current_tax_exact, state_deductions)
  exception after_state_deductions
  definition net_tax
  under condition relationship_group = GroupI or relationship_group = GroupII
  consequence equals
    let balance equals available_tax of current_tax_exact, state_deductions in
    let benefit equals 99% * current_tax_exact in
    $1 * (Decimal.max of 0.0, (balance - benefit))
```
