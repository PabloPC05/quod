> Module Lirpf_estimated_income_valuation
> Using Lirpf_estimated_income_criterion

# LirpfEstimatedIncomeValuation

## Artículo 6.5

5\. Se presumirán retribuidas, salvo prueba en contrario, las prestaciones de bienes, derechos o servicios susceptibles de generar rendimientos del trabajo o del capital.

###### Artículo 40. Estimación de rentas.

1\. La valoración de las rentas estimadas a que se refiere el artículo 6.5 de esta Ley se efectuará por el valor normal en el mercado. Se entenderá por éste la contraprestación que se acordaría entre sujetos independientes, salvo prueba en contrario.

2\. Si se trata de préstamos y operaciones de captación o utilización de capitales ajenos en general, se entenderá por valor normal en el mercado el tipo de interés legal del dinero que se halle en vigor el último día del período impositivo.

## Contrato del módulo anterior (solo lectura)

      input within_article_6_5 content boolean
      input loan content boolean
      input capital_raising content boolean
      input use_of_borrowed_capital content boolean
      output use_period_end_legal_rate content boolean

## Alcance e interfaz

Aplicar los dos apartados del art. 40. Determinar el supuesto del art. 6.5: una prestación de bienes, derechos o servicios susceptible de generar rendimiento de trabajo o capital, sin prueba que desvirtúe la retribución. Pasar ese resultado a el módulo anterior, campo within_article_6_5 y las tres entradas homónimas de operaciones financieras al módulo anterior. Usar use_period_end_legal_rate para la rama especial. Fuera de la presunción ambas salidas opcionales ausentes. En la rama ordinaria devolver solo market_value con la contraprestación independiente o, si contrary_market_proof, el valor de mercado ya acreditado; la valoración probatoria es externa. En la especial devolver solo el tipo legal aportado si period_end está dentro de su intervalo de vigencia cerrado, sin inventar una tasa ni un prorrateo. missing_rate solo si corresponde el tipo y el intervalo no cubre el último día. El dato de tipo y las fechas proceden de una fuente externa acreditada. Para definir use_period_end_legal_rate invoca el módulo anterior mediante la expresión Catala (output of Lirpf_estimated_income_criterion.LirpfEstimatedIncomeCriterion with { -- within_article_6_5: EXPRESION -- loan: loan -- capital_raising: capital_raising -- use_of_borrowed_capital: use_of_borrowed_capital }).use_period_end_legal_rate. Sustituye EXPRESION por la condición pertinente entre paréntesis. Cada campo empieza por -- y no lleva coma. No declares subámbitos. Usa una definición por cada internal y output, agrupando and/or con paréntesis. Para optional usa Absent o Present content expresión.

```catala-metadata
declaration scope LirpfEstimatedIncomeValuation:
  input goods content boolean
  input rights content boolean
  input services content boolean
  input employment_yield content boolean
  input capital_yield content boolean
  input remuneration_rebutted content boolean
  input contrary_market_proof content boolean
  input loan content boolean
  input capital_raising content boolean
  input use_of_borrowed_capital content boolean
  input independent_consideration content money
  input proven_value content money
  input period_end content date
  input rate_start content date
  input rate_end content date
  input legal_rate content decimal
  internal use_period_end_legal_rate content boolean
  internal presumed_remuneration content boolean
  output market_value content optional of money
  output applicable_rate content optional of decimal
  output missing_rate content boolean
```

```catala
scope LirpfEstimatedIncomeValuation:
  definition presumed_remuneration equals
    (goods or rights or services)
    and (employment_yield or capital_yield)
    and not remuneration_rebutted

  definition use_period_end_legal_rate equals
    (output of Lirpf_estimated_income_criterion.LirpfEstimatedIncomeCriterion with {
      -- within_article_6_5: (presumed_remuneration)
      -- loan: loan
      -- capital_raising: capital_raising
      -- use_of_borrowed_capital: use_of_borrowed_capital
    }).use_period_end_legal_rate

  definition market_value equals
    if presumed_remuneration and not use_period_end_legal_rate then
      Present content (if contrary_market_proof then proven_value else independent_consideration)
    else Absent

  definition applicable_rate equals
    if use_period_end_legal_rate and period_end >= rate_start and period_end <= rate_end then
      Present content legal_rate
    else Absent

  definition missing_rate equals
    use_period_end_legal_rate and not (period_end >= rate_start and period_end <= rate_end)
```
