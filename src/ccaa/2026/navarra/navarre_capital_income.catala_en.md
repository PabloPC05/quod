> Module Navarre_capital_income
> Using Fiscal_types

# Decreto Foral Legislativo 4/2008 (Navarra) — artículos 20, 21 y 22: rendimientos del capital

Texto literal del articulado fijado en `sources/ccaa/2026/navarra/BON-n-2008-90013.md`.
Se omiten las notas editoriales de consolidación, que no forman parte del texto legal.

Los importes y las calificaciones que dependen de normativa reglamentaria o de otros preceptos
llegan resueltos por el llamador. La transmisión patrimonial y la afectación a actividades
empresariales o profesionales excluyen el importe general del scope bruto.

```catala-metadata
declaration scope NavarreCapitalIncomeGross:
  # Art. 20: contraprestaciones por la puesta a disposición de elementos patrimoniales no
  # afectos a actividades económicas.
  input patrimonial_consideration content money
  input assets_affected_to_business_activity content boolean
  input income_comes_from_transmission content boolean
  # Art. 21: valoración de las retribuciones no dinerarias del capital por precio de mercado.
  input market_price_of_goods_or_services content money
  output capital_income_gross content money
  output in_kind_capital_income content money

declaration scope NavarreCapitalIncomeNet:
  # Art. 22: rendimiento neto = íntegro menos gastos deducibles.
  input capital_income_gross content money
  input deductible_expenses content money
  gross_scope scope NavarreCapitalIncomeGross
  internal net_amount content decimal
  output net_capital_income content money
```

```catala
scope NavarreCapitalIncomeGross:
  label no_qualifying_capital_income_art_20
  definition capital_income_gross equals $0.00
  label no_qualifying_in_kind_capital_income_art_20
  definition in_kind_capital_income equals $0.00
  label capital_income_from_unaffected_assets_art_20
  exception no_qualifying_capital_income_art_20
  definition capital_income_gross
  under condition assets_affected_to_business_activity = false and income_comes_from_transmission = false
  consequence equals patrimonial_consideration + in_kind_capital_income
  label in_kind_capital_income_from_unaffected_assets_art_20
  exception no_qualifying_in_kind_capital_income_art_20
  definition in_kind_capital_income
  under condition assets_affected_to_business_activity = false and income_comes_from_transmission = false
  consequence equals market_price_of_goods_or_services

scope NavarreCapitalIncomeNet:
  definition gross_scope.patrimonial_consideration equals capital_income_gross
  definition gross_scope.assets_affected_to_business_activity equals false
  definition gross_scope.income_comes_from_transmission equals false
  definition gross_scope.market_price_of_goods_or_services equals $0.00
  definition net_amount equals (decimal of gross_scope.capital_income_gross) - (decimal of deductible_expenses)
  definition net_capital_income equals $1.00 * net_amount
```

## Modelado

La consideración patrimonial tributa como rendimiento de capital si no está afecta a una actividad
empresarial o profesional ni deriva de una transmisión, sin perjuicio de las calificaciones
específicas que aporte el llamador. El importe de mercado es el dato de valoración para rendimientos
en especie. El rendimiento neto conserva el signo de la diferencia entre rendimientos íntegros y
gastos deducibles.

## Artículo 20. Rendimientos íntegros del capital

###### Artículo 20. Rendimientos íntegros del capital.

1\. Tendrán la consideración de rendimientos íntegros del capital la totalidad de las contraprestaciones o utilidades, cualquiera que sea su denominación o naturaleza, dinerarias o en especie, que provengan directa o indirectamente de elementos patrimoniales, bienes o derechos cuya titularidad corresponda al sujeto pasivo y no se hallen afectos a actividades empresariales o profesionales realizadas por el mismo.

2\. No obstante, las rentas derivadas de la transmisión de la titularidad de los elementos patrimoniales, aun cuando exista un pacto de reserva de dominio, tributarán como incrementos o disminuciones de patrimonio, salvo que por esta Ley Foral se califiquen como rendimientos del capital.

3\. En todo caso, se incluirán como rendimientos del capital:

a) Los provenientes de los bienes inmuebles, tanto rústicos como urbanos, que no se hallen afectos a actividades empresariales o profesionales realizadas por el sujeto pasivo.

b) Los que provengan del capital mobiliario y, en general, de los restantes bienes o derechos de que sea titular el sujeto pasivo, que no se encuentren afectos a actividades empresariales o profesionales realizadas por el mismo.

###### Artículo 21. Valoración de las retribuciones no dinerarias o en especie.

1\. Las retribuciones no dinerarias o en especie se valorarán según el precio de mercado de los bienes o servicios recibidos, directa o indirectamente.

Reglamentariamente podrán establecerse los criterios aplicables para la determinación del citado precio de mercado.

2\. El ingreso a cuenta que, en su caso, se establezca sobre las retribuciones no dinerarias o en especie, de acuerdo con lo previsto en el artículo 80 de esta Ley Foral, se calculará sobre el valor a que se refiere el apartado anterior.

3\. En los casos de retribuciones en especie se incluirá como rendimiento del capital la valoración resultante de lo dispuesto en el apartado 1 de este artículo y, en su caso, el ingreso a cuenta a que se refiere el apartado 2 anterior, salvo que su importe hubiera sido repercutido al perceptor de la renta.

###### Artículo 22. Rendimiento neto del capital.

El rendimiento neto del capital será el resultado de disminuir los rendimientos íntegros en el importe de los gastos deducibles.
