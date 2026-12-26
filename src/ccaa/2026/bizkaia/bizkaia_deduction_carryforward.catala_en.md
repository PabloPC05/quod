> Module Bizkaia_deduction_carryforward
> Using Fiscal_types

# W2-BI-28 — Régimen especial de las deducciones pendientes y normas comunes de aplicación (arts. 93 bis y 93 ter)

La `catala-metadata` congelada del Planner se reproduce sin cambios:

```catala-metadata
declaration scope BizkaiaDeductionCarryforward:
  # Arts. 93 bis y 93 ter: deducciones pendientes de los cinco ejercicios siguientes, con los
  # límites y porcentajes del período de origen y antes que las del ejercicio corriente.
  input pending_rent_deduction content money
  input pending_descendants_deduction content money
  input pending_housing_deduction content money
  input taxpayer_age content integer
  input available_gross_tax content money
  output applicable_pending_deductions content money
```

El texto legal siguiente se copia literalmente de `sources/ccaa/2026/bizkaia/NF-13-2013.md`, arts. 93 bis y 93 ter.

## Artículo 93 bis. Régimen especial para la aplicación de determinadas deducciones por las personas contribuyentes

1. Los y las contribuyentes podrán deducir las cantidades correspondientes a la deducción contemplada en el artículo 86 de esta Norma Foral que no hayan podido deducirse en el período impositivo en el que se generó el derecho a su aplicación por insuficiencia de cuota íntegra, respetando los porcentajes, límites y demás requisitos establecidos para el período impositivo de origen.

Adicionalmente, los y las contribuyentes menores de 36 años podrán deducir las cantidades correspondientes a las deducciones contempladas en los artículos 79 y 87 de esta Norma Foral que no hayan podido deducirse en el período impositivo en el que se generó el derecho a su aplicación por insuficiencia de cuota íntegra, respetando los porcentajes, límites y demás requisitos establecidos para el período impositivo de origen.

Las cantidades no deducidas a las que se refieren los párrafos anteriores se podrán aplicar en las declaraciones de los periodos impositivos que concluyan en los cinco años inmediatos y sucesivos al período impositivo del que procedan sin que pueda practicarse fuera del plazo de cinco años mediante la acumulación a deducciones pendientes de ejercicios posteriores.

En el supuesto de las deducciones generadas al amparo de los artículos 79 y 87 será requisito asimismo que a la fecha de devengo del impuesto en el período impositivo en que se vayan a aplicar el o la contribuyente tenga menos de 36 años.

2. La aplicación de lo dispuesto en el apartado 1 anterior se realizará en el primer periodo impositivo en que exista cuota íntegra suficiente y con anterioridad a la aplicación de las deducciones que por dichos conceptos se hayan generado en el período impositivo en que se va a hacer efectiva, en todo o en parte, la aplicación de las deducciones pendientes.

## Artículo 93 ter. Normas comunes para la aplicación de deducciones.

1. La aplicación de las deducciones de la cuota íntegra previstas en esta Norma Foral no aplicadas por insuficiencia de cuota, que establezcan la facultad de ser practicadas en los periodos impositivos inmediatos y sucesivos, deberá efectuarse, respetando los porcentajes, límites y demás requisitos establecidos para el período impositivo de origen, en la cuantía máxima que permita cada uno de los ejercicios siguientes y sin que pueda practicarse fuera del plazo máximo previsto en cada una de ellas mediante la acumulación a deducciones pendientes de ejercicios posteriores.

2. La aplicación de lo dispuesto en el apartado anterior se realizará en el primer periodo impositivo en que exista cuota íntegra suficiente y con anterioridad a la aplicación de la deducción que por cada concepto se haya generado en el período impositivo en que se va a hacer efectiva, en todo o en parte, la aplicación de las deducciones pendientes.

3. Lo dispuesto en los apartados anteriores no será de aplicación a la deducción prevista en el artículo 88 de esta Norma Foral, que se aplicará en los términos establecidos en el citado artículo.

## Modelado

```catala
scope BizkaiaDeductionCarryforward:
  # Arts. 93 bis y 93 ter: los importes de los arts. 79 y 87 requieren menos de 36 años en el
  # devengo del año de aplicación. El importe del art. 86 no tiene ese requisito.
  label eligible_pending_deductions
  definition applicable_pending_deductions equals
    Money.min of
      (Money.max of $0.00, available_gross_tax),
      (Money.max of $0.00,
        (Money.max of $0.00, pending_descendants_deduction)
          + (if taxpayer_age < 36 then
               (Money.max of $0.00, pending_rent_deduction)
                 + (Money.max of $0.00, pending_housing_deduction)
             else $0.00))
```

La interfaz agrega cada clase de pendientes y no incluye año de origen, antigüedad ni requisitos del período originario. Conforme al ADR 076, el llamador debe pasar exclusivamente importes vigentes, con porcentajes y límites de origen ya respetados; por ello este scope no puede verificar el plazo de cinco ejercicios ni la caducidad individual. La edad de 36 años sí se comprueba para los importes asignados en la spec a los arts. 79 y 87; el pendiente del art. 86 no recibe ese requisito. El orden respecto de la deducción corriente se resuelve en el llamador, porque la metadata no incluye esa deducción.
