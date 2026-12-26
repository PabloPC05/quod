> Module Bizkaia_exempt_income
> Using Fiscal_types

# W2-BI-02 — Rentas exentas: cuantías y límites de los números del art. 9 (art. 9)

Texto legal aplicable copiado literalmente de `sources/ccaa/2026/bizkaia/NF-13-2013.md`; las notas de consolidación y los apartados ajenos a la interfaz congelada no se incorporan.

```catala-metadata
declaration enumeration BizkaiaExemptIncomeKind:
  -- SeveranceIndemnity
  -- DamagesIndemnityInsurance
  -- WorkPerformedAbroad
  -- DividendsAndProfitShares
  -- LifeAnnuityOver65
  -- OtherExemptIncome

declaration structure BizkaiaExemptIncomeItem:
  # Art. 9.37: importe destinado a constituir la renta vitalicia asegurada; el resto del campo se
  # ignora en las demás clases (art. 9.5, 9.7, 9.17 y 9.24 no prorratean por este dato).
  data kind content BizkaiaExemptIncomeKind
  data gross_amount content money
  data amount_destined_to_life_annuity content money

declaration scope BizkaiaExemptIncome:
  # Art. 9.7: la cuantía exenta se eleva a 200.000 euros si la lesión inhabilita para cualquier
  # ocupación y a 300.000 si además se necesita asistencia de otra persona.
  input permanently_unable_for_any_occupation content boolean
  input needs_assistance_of_another_person content boolean
  input exempt_income_items content list of BizkaiaExemptIncomeItem
  internal damages_insurance_limit content money
  output total_exempt_amount content money
  output taxable_excess content money
```

## Artículo 9 — texto literal relevante

5. Las indemnizaciones por despido o cese del trabajador, en la cuantía establecida con carácter obligatorio en el Estatuto de los Trabajadores, en su normativa reglamentaria de desarrollo o, en su caso, en la normativa reguladora de la ejecución de sentencias, sin que pueda considerarse como tal la establecida en virtud de convenio, pacto o contrato. Asimismo, estarán exentas las indemnizaciones que, en aplicación del apartado 2 del artículo 30 de la Ley 11/2019, de 20 de diciembre, de Cooperativas de Euskadi, la persona socia trabajadora o de trabajo perciba al causar baja en la cooperativa, en la misma cuantía que la establecida como obligatoria por la normativa laboral para el cese previsto en la letra c) del artículo 52 del Estatuto de los Trabajadores.

El importe de la indemnización exenta establecida en este número no podrá superar la cantidad de 187.272 euros.

7. Las percepciones derivadas de contratos de seguro por idéntico tipo de daños a los señalados en el número anterior por cualquier causa hasta 150.000 euros. Esta cuantía se elevará a 200.000 euros si la lesión inhabilitara al perceptor para la realización de cualquier ocupación o actividad y a 300.000 euros si, adicionalmente, el perceptor necesitara de la asistencia de otra persona para los actos más esenciales de la vida diaria.

17. Los rendimientos del trabajo percibidos por trabajos efectivamente realizados en el extranjero, siempre que se cumplan los siguientes requisitos:

1. Que dichos trabajos se realicen para una empresa o entidad no residente en España o un establecimiento permanente radicado en el extranjero, en las condiciones que reglamentariamente se establezcan. En particular, cuando la entidad destinataria de los trabajos esté vinculada con la entidad empleadora del trabajador o con aquélla en la que preste sus servicios, deberán cumplirse los requisitos previstos en el apartado 1 del artículo 44 de la Norma Foral del Impuesto sobre Sociedades.

2. Que en el territorio en que se realicen los trabajos se aplique un impuesto de naturaleza idéntica o análoga a la de este impuesto y no se trate de un país o territorio considerado como paraíso fiscal. Se considerará cumplido este requisito cuando el país o territorio en el que se realicen los trabajos tenga suscrito con España un convenio para evitar la doble imposición internacional que contenga cláusula de intercambio de información.

La exención se aplicará a las retribuciones devengadas durante los días de estancia en el extranjero, con el límite máximo de 60.100 euros anuales.

24. Los dividendos y participaciones en beneficios a que se refieren las letras a) y b) del artículo 34 de esta Norma Foral, con el límite de 1.500 euros anuales.

37. Los rendimientos derivados de las prestaciones por supervivencia en forma de capital o rescates derivados de contratos de seguros de vida, obtenidos por contribuyentes mayores de 65 años, siempre que el importe total obtenido se destine en el plazo de seis meses a constituir una renta vitalicia asegurada a su favor, en las condiciones que reglamentariamente se determinen. La cantidad máxima total que a tal efecto podrá destinarse a constituir rentas vitalicias será de 240.000 euros.

En el caso de que el o la contribuyente aplique asimismo la exención prevista en el artículo 42 f) de esta Norma Foral, la cantidad máxima prevista en el párrafo anterior se aplicará de manera conjunta con la prevista en el primer párrafo del mencionado artículo 42 f).

Cuando el importe reinvertido sea inferior al total de la prestación percibida, únicamente se excluirá de tributación la parte proporcional del rendimiento de capital mobiliario obtenido que corresponda a la cantidad reinvertida.

## Implementación

```catala
scope BizkaiaExemptIncome:
  # El importe de cada renta se limita por separado según el número del artículo 9.
  # El límite conjunto de 240.000 euros con el art. 42.f) ya se distribuye por el llamador.
  definition total_exempt_amount equals
    Money.sum of (map each item among exempt_income_items to
      match item.kind with pattern
      -- SeveranceIndemnity:
        Money.min of (Money.max of $0, item.gross_amount), $187,272.00
      -- DamagesIndemnityInsurance:
        Money.min of (Money.max of $0, item.gross_amount), damages_insurance_limit
      -- WorkPerformedAbroad:
        Money.min of (Money.max of $0, item.gross_amount), $60,100.00
      -- DividendsAndProfitShares:
        Money.min of (Money.max of $0, item.gross_amount), $1,500.00
      -- LifeAnnuityOver65:
        Money.min of
          (Money.max of $0, item.gross_amount),
          (Money.min of (Money.max of $0, item.amount_destined_to_life_annuity), $240,000.00)
      -- OtherExemptIncome:
        Money.max of $0, item.gross_amount)

  definition damages_insurance_limit equals
    if needs_assistance_of_another_person then $300,000.00
    else if permanently_unable_for_any_occupation then $200,000.00
    else $150,000.00

  definition taxable_excess equals
    Money.max of $0,
      ((Money.sum of (map each item among exempt_income_items to
          Money.max of $0, item.gross_amount)) - total_exempt_amount)
```
