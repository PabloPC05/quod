> Module Withholdings
> Using Fiscal_types
> Using Fiscal_math

# Retenciones, ingresos a cuenta y pagos fraccionados (LIRPF 99, 100 y 101; RIRPF 74 a 112)

_El módulo formaliza tres piezas del sistema de pagos a cuenta: la retención del trabajo por el procedimiento general (`EmploymentWithholdingRate`), los tipos fijos de retención (`FixedWithholdings`) y el pago fraccionado trimestral del Modelo 130 (`QuarterlyInstallmentsMod130`). El límite cuantitativo que excluye la obligación de retener se calcula aparte (`WithholdingExclusionLimit`)._

_Vigencia: se usa la redacción vigente durante 2026. El art. 101.11 LIRPF y los arts. 85, 109.2 y 110.5 RIRPF tienen en el fichero consolidado de `sources/lirpf_35_2006/2026/` una redacción con efectos 1 de enero de 2027; el texto que se copia aquí es el de `sources/lirpf_35_2006/2026/pre2027/` (`sources/README.md`, campo `use_for` de `sources/MANIFEST.json`). La disposición transitoria 22.ª RIRPF es nueva en 2027 y no se aplica. El art. 24 y el art. 85 LIRPF no pertenecen a este ticket._

_Fuera de alcance, sin cómputo: los arts. 74 a 79 RIRPF y el art. 99.2 LIRPF (sujetos obligados a retener), el art. 100 LIRPF y los arts. 102 a 108 RIRPF (obligaciones formales y activos financieros), los procedimientos especiales de los arts. 89 a 94 RIRPF (prestaciones pasivas, imputación de retribuciones variables y regularizaciones del art. 87), los ingresos a cuenta sobre retribuciones en especie (arts. 102 y 103 RIRPF) y los porcentajes de los arts. 95.4, 95.5, 100 y 101 RIRPF, que coinciden con los apartados 5.b), 5.c), 8, 9 y 10 del art. 101 LIRPF aquí modelados._

## 1. Artículo 99 LIRPF — obligación de practicar pagos a cuenta

### Artículo 99. Obligación de practicar pagos a cuenta.

1\. En el Impuesto sobre la Renta de las Personas Físicas, los pagos a cuenta que, en todo caso, tendrán la consideración de deuda tributaria, podrán consistir en:

a) Retenciones.

b) Ingresos a cuenta.

c) Pagos fraccionados.

_El módulo cubre las tres modalidades del apartado 1: la retención sobre rendimientos del trabajo (apartado 1.a), los tipos fijos de retención del art. 101 (apartado 1.a) y el pago fraccionado del art. 101.11 (apartado 1.c)._

## 2. Artículo 81 RIRPF — límite cuantitativo excluyente (`WithholdingExclusionLimit`)

### Artículo 81. Límite cuantitativo excluyente de la obligación de retener.

1\. No se practicará retención sobre los rendimientos del trabajo cuya cuantía, determinada según lo previsto en el artículo 83.2 de este Reglamento, no supere el importe anual establecido en el cuadro siguiente en función del número de hijos y otros descendientes y de la situación del contribuyente:

| Situación del contribuyente | 0 – Euros | 1 – Euros | 2 o más – Euros |
| --- | --- | --- | --- |
| Situación del contribuyente | N.º de hijos y otros descendientes | N.º de hijos y otros descendientes | N.º de hijos y otros descendientes |
| 1.ª Contribuyente soltero, viudo, divorciado o separado legalmente. | – | 17.644 | 18.694 |
| 2.ª Contribuyente cuyo cónyuge no obtenga rentas superiores a 1.500 euros anuales, excluidas las exentas. | 17.197 | 18.130 | 19.262 |
| 3.ª Otras situaciones. | 15.876 | 16.342 | 16.867 |

A efectos de la aplicación de lo previsto en el cuadro anterior, se entiende por hijos y otros descendientes aquéllos que dan derecho al mínimo por descendientes previsto en el artículo 58 de la Ley del Impuesto.

En cuanto a la situación del contribuyente, ésta podrá ser una de las tres siguientes:

1.ª Contribuyente soltero, viudo, divorciado o separado legalmente. Se trata del contribuyente soltero, viudo, divorciado o separado legalmente con descendientes, cuando tenga derecho a la reducción establecida en el artículo 84.2.4.º de la Ley de Impuesto para unidades familiares monoparentales.

2.ª Contribuyente cuyo cónyuge no obtenga rentas superiores a 1.500 euros, excluidas las exentas. Se trata del contribuyente casado, y no separado legalmente, cuyo cónyuge no obtenga rentas anuales superiores a 1.500 euros, excluidas las exentas.

3.ª Otras situaciones, que incluye las siguientes:

a) El contribuyente casado, y no separado legalmente, cuyo cónyuge obtenga rentas superiores a 1.500 euros, excluidas las exentas.

b) El contribuyente soltero, viudo, divorciado o separado legalmente, sin descendientes o con descendientes a su cargo, cuando, en este último caso, no tenga derecho a la reducción establecida en el artículo 84.2.4.º de la Ley del Impuesto por darse la circunstancia de convivencia a que se refiere el párrafo segundo de dicho apartado.

c) Los contribuyentes que no manifiesten estar en ninguna de las situaciones 1.ª y 2.ª anteriores.

2\. Los importes previstos en el cuadro anterior se incrementarán en 600 euros en el caso de pensiones o haberes pasivos del régimen de Seguridad Social y de Clases Pasivas y en 1.200 euros para prestaciones o subsidios por desempleo.

3\. Lo dispuesto en los apartados anteriores no será de aplicación cuando correspondan los tipos fijos de retención, en los casos a los que se refiere el apartado 1, números 3.º 4.º y 5.º, del artículo 80 y los tipos mínimos de retención a los que se refiere el artículo 86.2 de este Reglamento.

_Celda «–»: el cuadro no fija importe para la situación 1.ª con cero descendientes, que el propio precepto define como situación «con descendientes». El modelo lo representa con `Absent`, de modo que ese supuesto no aporta límite excluyente. El apartado 2 se modela como suma de los dos incrementos, que el texto enumera sin excluirse; en la práctica se refieren a percepciones distintas._

```catala-metadata
declaration enumeration WithholdingExclusionSituation:
  -- SingleWidowedDivorcedOrLegallySeparated
  -- SpouseIncomeUpTo1500Euros
  -- OtherSituations

declaration scope WithholdingExclusionLimit:
  input taxpayer_situation content WithholdingExclusionSituation
  input descendants_entitled_to_allowance content integer
  input recipient_receives_public_pension content boolean
  input recipient_receives_unemployment_benefit content boolean
  internal table_limit content optional of money
  internal pension_or_unemployment_increment content money
  output exclusion_limit content optional of money
```

```catala
scope WithholdingExclusionLimit:
  # Art. 81.1: importe anual del cuadro en función de la situación y del
  # número de hijos y otros descendientes con derecho al mínimo por
  # descendientes. La celda «–» de la situación 1.ª con cero descendientes no
  # tiene importe.
  label exclusion_table_art_81_1
  definition table_limit equals
    match taxpayer_situation with pattern
    -- SingleWidowedDivorcedOrLegallySeparated:
      if descendants_entitled_to_allowance = 0 then Absent
      else if descendants_entitled_to_allowance = 1 then Present content $17,644
      else Present content $18,694
    -- SpouseIncomeUpTo1500Euros:
      if descendants_entitled_to_allowance = 0 then Present content $17,197
      else if descendants_entitled_to_allowance = 1 then Present content $18,130
      else Present content $19,262
    -- OtherSituations:
      if descendants_entitled_to_allowance = 0 then Present content $15,876
      else if descendants_entitled_to_allowance = 1 then Present content $16,342
      else Present content $16,867

  label pension_and_unemployment_increment_art_81_2
  definition pension_or_unemployment_increment equals
    (if recipient_receives_public_pension then $600 else $0)
    + (if recipient_receives_unemployment_benefit then $1,200 else $0)

  definition exclusion_limit equals
    match table_limit with pattern
    -- Absent: Absent
    -- Present content limit:
      Present content (limit + pension_or_unemployment_increment)
```

## 3. Artículos 82 a 86 RIRPF y artículos 80 y 101.1 LIRPF — retención del trabajo (`EmploymentWithholdingRate`)

### Artículo 82. Procedimiento general para determinar el importe de la retención.

Para calcular las retenciones sobre rendimientos del trabajo, a las que se refiere el artículo 80.1.1.º de este Reglamento, se practicarán, sucesivamente, las siguientes operaciones:

1.ª Se determinará, de acuerdo con lo previsto en el artículo 83 de este Reglamento, la base para calcular el tipo de retención.

2.ª Se determinará, de acuerdo con lo previsto en el artículo 84 de este Reglamento, el mínimo personal y familiar para calcular el tipo de retención.

3.ª Se determinará, de acuerdo con lo previsto en el artículo 85 de este Reglamento, la cuota de retención.

4.ª Se determinará el tipo de retención, en la forma prevista en el artículo 86 de este Reglamento.

5.ª El importe de la retención será el resultado de aplicar el tipo de retención a la cuantía total de las retribuciones que se satisfagan o abonen, teniendo en cuenta las regularizaciones que procedan de acuerdo al artículo 87 de este Reglamento.

### Artículo 84. Mínimo personal y familiar para calcular el tipo de retención.

El mínimo personal y familiar para calcular el tipo de retención se determinará con arreglo a lo dispuesto en el título V de la Ley del Impuesto, aplicando las siguientes especialidades:

1.º El retenedor no deberá tener en cuenta la circunstancia contemplada en el artícu­lo 61.2.ª de la Ley del Impuesto.

2.º Los descendientes se computarán por mitad, excepto cuando el contribuyente tenga derecho, de forma exclusiva, a la aplicación de la totalidad del mínimo familiar por este concepto.

### Artículo 85. Cuota de retención.

1\. Para calcular la cuota de retención se practicarán, sucesivamente, las siguientes operaciones:

1.º A la base para calcular el tipo de retención a que se refiere el artículo 83 de este Reglamento se le aplicarán los tipos que se indican en la siguiente escala:

2.º La cuantía resultante se minorará en el importe derivado de aplicar al importe del mínimo personal y familiar para calcular el tipo de retención a que se refiere el artículo 84 de este Reglamento, la escala prevista en el número 1.º anterior, sin que pueda resultar negativa como consecuencia de tal minoración.

2\. Cuando el perceptor de rendimientos del trabajo satisfaga anualidades por alimentos en favor de los hijos por decisión judicial sin derecho a la aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58 de la Ley del Impuesto, siempre que su importe sea inferior a la base para calcular el tipo de retención, para calcular la cuota de retención se practicarán, sucesivamente, las siguientes operaciones:

1.º Se aplicará la escala prevista en el número 1.º del apartado anterior separadamente al importe de dichas anualidades y al resto de la base para calcular el tipo de retención.

2.º La cuantía total resultante se minorará en el importe derivado de aplicar la escala prevista en el número 1.º del apartado anterior al importe del mínimo personal y familiar para calcular el tipo de retención incrementado en 1.980 euros anuales, sin que pueda resultar negativa como consecuencia de tal minoración.

A tal fin, el contribuyente deberá poner en conocimiento de su pagador, en la forma prevista en el artículo 88 de este Reglamento, dicha circunstancia.

3\. Cuando el contribuyente obtenga una cuantía total de retribución, a la que se refiere el artículo 83.2 de este reglamento, no superior a 35.200 euros anuales, la cuota de retención, calculada de acuerdo con lo previsto en los apartados anteriores, tendrá como límite máximo el resultado de aplicar el porcentaje del 43 por ciento a la diferencia positiva entre el importe de la cuantía total de retribución y el que corresponda, según su situación, de los mínimos excluidos de retención previstos en el artículo 81 de este reglamento.

_La escala del número 1.º del apartado 1 es la transcrita en el art. 101.1 LIRPF de este mismo módulo, con idénticos límites, cuotas acumuladas y tipos; se transcribe una sola vez para que no pueda divergir. El apartado 3 (límite máximo del 43 por ciento cuando la cuantía total no supera 35.200 euros) no se modela: exige la cuantía total del art. 83.2 y los mínimos excluidos del art. 81 y su aplicación práctica es una comprobación de tope sobre la cuota, no un elemento del tipo; queda anotado para el integrador._

### Artículo 86. Tipo de retención.

1\. El tipo de retención será el resultante de multiplicar por 100 el cociente obtenido de dividir la cuota de retención por la cuantía total de las retribuciones a que se refiere el artículo 83.2 de este Reglamento, y se expresará con dos decimales.

Cuando la diferencia entre la base para calcular el tipo de retención y el mínimo personal y familiar para calcular el tipo de retención fuese cero o negativa, el tipo de retención será cero.

Cuando la cuantía total de las retribuciones a la que se refiere el artículo 83.2 de este Reglamento sea inferior a 33.007,2 euros y el contribuyente, de acuerdo con lo dispuesto en el artículo 88.1 de este Reglamento, hubiese comunicado a su pagador que destina cantidades para la adquisición o rehabilitación de su vivienda habitual utilizando financiación ajena por las que vaya a tener derecho a la deducción por inversión en vivienda habitual regulada en la disposición transitoria decimoctava de la Ley del Impuesto, el tipo de retención se reducirá en dos enteros, sin que pueda resultar negativo como consecuencia de tal minoración.

2\. El tipo de retención resultante de lo dispuesto en el apartado anterior no podrá ser inferior al 2 por ciento cuando se trate de contratos o relaciones de duración inferior al año o deriven de una relación laboral especial de las personas artistas que desarrollan su actividad en las artes escénicas, audiovisuales y musicales, así como de las personas que realizan actividades técnicas o auxiliares necesarias para el desarrollo de dicha actividad, ni inferior al 15 por ciento cuando los rendimientos del trabajo se deriven de otras relaciones laborales especiales de carácter dependiente. Los citados porcentajes serán el 0,8 por ciento y el 6 por ciento, respectivamente, cuando se trate de rendimientos del trabajo obtenidos en Ceuta y Melilla que se beneficien de la deducción prevista en el artículo 68.4 de la Ley del Impuesto.

No obstante, no serán de aplicación los tipos mínimos del 6 y 15 por ciento de retención a que se refiere el párrafo anterior a los rendimientos obtenidos por los penados en las instituciones penitenciarias ni a los rendimientos derivados de relaciones laborales de carácter especial que afecten a personas con discapacidad.

### Artículo 80. Importe de las retenciones sobre rendimientos del trabajo.

1\. La retención a practicar sobre los rendimientos del trabajo será el resultado de aplicar a la cuantía total de las retribuciones que se satisfagan o abonen, el tipo de retención que corresponda de los siguientes:

1.º Con carácter general, el tipo de retención que resulte según el artículo 86 de este Reglamento.

3.º El 35 por ciento para las retribuciones que se perciban por la condición de administradores y miembros de los Consejos de Administración, de las Juntas que hagan sus veces y demás miembros de otros órganos representativos.

No obstante, cuando los rendimientos procedan de entidades cuyo importe neto de la cifra de negocios del último período impositivo finalizado con anterioridad al pago de los rendimientos sea inferior a 100.000 euros, el porcentaje de retención e ingreso a cuenta será del 19 por ciento. Si dicho período impositivo hubiere tenido una duración inferior al año, el importe neto de la cifra de negocios se elevará al año.

4.º El 15 por ciento para los rendimientos derivados de impartir cursos, conferencias, coloquios, seminarios y similares, o derivados de la elaboración de obras literarias, artísticas o científicas, siempre que se ceda el derecho a su explotación.

No obstante lo anterior, el porcentaje de retención sobre los rendimientos del trabajo derivados de la elaboración de obras literarias, artísticas o científicas a que se refiere el párrafo anterior será del 7 por ciento cuando el volumen de tales rendimientos íntegros correspondiente al ejercicio inmediato anterior sea inferior a 15.000 euros y represente más del 75 por ciento de la suma de los rendimientos íntegros de actividades económicas y del trabajo obtenidos por el contribuyente en dicho ejercicio. Para la aplicación de este tipo de retención, los contribuyentes deberán comunicar al pagador de los rendimientos la concurrencia de dichas circunstancias, quedando obligado el pagador a conservar la comunicación debidamente firmada.

5.º El 15 por ciento para los atrasos que correspondan imputar a ejercicios anteriores, salvo cuando resulten de aplicación los tipos previstos en los números 3.º o 4.º de este apartado.

2\. Cuando se trate de rendimientos del trabajo obtenidos en Ceuta y Melilla que se beneficien de la deducción prevista en el artículo 68.4 de la Ley del Impuesto, se reducirán en un 60 por ciento:

a) El tipo de retención a que se refiere el artículo 86.1 de este Reglamento.

b) Los tipos de retención previstos en los números 3.º, 4.º y 5.º del apartado anterior.

### Artículo 101. Importe de los pagos a cuenta.

1\. El porcentaje de retención e ingreso a cuenta sobre los rendimientos del trabajo derivados de relaciones laborales o estatutarias y de pensiones y haberes pasivos se determinará con arreglo al procedimiento que reglamentariamente se establezca.

Para determinar el porcentaje de retención o ingreso a cuenta se podrán tener en consideración las circunstancias personales y familiares y, en su caso, las rentas del cónyuge y las reducciones y deducciones, así como las retribuciones variables previsibles, en los términos que reglamentariamente se establezcan, y se aplicará la siguiente escala:

| Base para calcular el tipo de retención – Hasta euros | Cuota de retención – Euros | Resto base para calcular el tipo de retención – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 12.450,00 | 19,00 |
| 12.450,00 | 2.365,50 | 7.750,00 | 24,00 |
| 20.200,00 | 4.225,50 | 15.000,00 | 30,00 |
| 35.200,00 | 8.725,50 | 24.800,00 | 37,00 |
| 60.000,00 | 17.901,50 | 240.000,00 | 45,00 |
| 300.000,00 | 125.901,50 | En adelante | 47,00 |

_La base para calcular el tipo de retención (art. 83 RIRPF, con las reducciones de sus apartados 2 y 3) y el mínimo personal y familiar para calcular el tipo de retención (art. 84 RIRPF, con las especialidades de cómputo de los descendientes) entran como entradas: su cálculo es un procedimiento reglamentario propio, ajeno a los tres *scopes* de este ticket. La escala se aplica con `Fiscal_math.ProgressiveScale`, que no declara tipos propios; las retribuciones variables previsibles del tercer párrafo del art. 101.1 son una presunción probatoria, no un cálculo._

_Cadena de reglas del art. 86, en el orden del precepto: la definición base es la del párrafo primero, y cada párrafo o apartado posterior se aplica como excepción etiquetada de la anterior (párrafo segundo: tipo cero; párrafo tercero: reducción de dos enteros; apartado 2: tipos mínimos; art. 80.2.a: reducción del 60 por ciento en Ceuta y Melilla). El art. 81.1 cierra la cadena como excepción: cuando la cuantía total no supera el límite excluyente, no se practica retención y el tipo es cero. Los tipos mínimos del art. 86.2 son excluyentes entre sí por el propio texto (contratos inferiores al año o relación artística frente a otras relaciones especiales), de modo que se seleccionan con una enumeración y no con excepciones hermanas._

_Contrato de uso: el art. 83.1 RIRPF hace que la base para calcular el tipo de retención no pueda superar la cuantía total de las retribuciones, porque la base es esa cuantía minorada en las reducciones. Con `total_remuneration` igual a cero y una base superior al mínimo personal y familiar no hay tipo de retención que calcular: es una entrada incoherente de quien llama al scope, no un supuesto regulado, y por eso no se enmascara con una regla de corrección (mismo criterio que `TaxPeriod` con `deceased_on` en `docs/ADR/001-territorio-fiscal.md`)._

```catala-metadata
declaration enumeration MinimumWithholdingRateCase:
  -- NoMinimumRate
  -- ContractUnderOneYearOrArtisticSpecialRelation
  -- OtherSpecialDependentEmploymentRelation

declaration scope EmploymentWithholdingRate:
  input withholding_rate_base content money
  input total_remuneration content money
  input personal_and_family_allowance_for_withholding_rate content money
  input judicial_food_annuities_for_children content money
  input children_entitled_to_descendants_allowance content boolean
  input housing_investment_deduction_communicated content boolean
  input employment_relation_kind content MinimumWithholdingRateCase
  input income_obtained_in_ceuta_or_melilla_with_deduction content boolean
  input penitentiary_institution_income content boolean
  input special_employment_relation_with_disability content boolean
  input withholding_exclusion_limit content optional of money
  internal withholding_scale content list of Fiscal_math.ScaleBracket
  internal scale_quota_on_base content money
  internal scale_quota_on_allowance content money
  internal food_annuities_case_applies content boolean
  internal scale_quota_on_food_annuities content money
  internal scale_quota_on_remaining_base content money
  internal scale_quota_on_increased_allowance content money
  internal allowance_not_exceeded content boolean
  internal general_withholding_rate content decimal
  internal rate_before_housing_reduction content decimal
  internal rate_after_housing_reduction content decimal
  internal rate_after_ceuta_or_melilla_reduction content decimal
  internal rate_before_art_81_exclusion content decimal
  internal minimum_rate content decimal
  internal minimum_rate_applies content boolean
  internal housing_deduction_reduction_applies content boolean
  internal retention_excluded_by_art_81_1 content boolean
  output withholding_quota content money
  output withholding_rate content decimal
  output withholding_amount content money
```

```catala
scope EmploymentWithholdingRate:
  # Escala del art. 85.1 RIRPF (idéntica a la del art. 101.1 LIRPF).
  definition withholding_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,450.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,450.00 -- bracket_width: Present content $7,750.00 -- applicable_rate: 24% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $20,200.00 -- bracket_width: Present content $15,000.00 -- applicable_rate: 30% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,200.00 -- bracket_width: Present content $24,800.00 -- applicable_rate: 37% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $60,000.00 -- bracket_width: Present content $240,000.00 -- applicable_rate: 45% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Absent -- applicable_rate: 47% }
  ]

  definition scale_quota_on_base equals
    (output of Fiscal_math.ProgressiveScale with {
      -- scale_brackets: withholding_scale
      -- base_amount: withholding_rate_base
    }).scale_gross_tax

  definition scale_quota_on_allowance equals
    (output of Fiscal_math.ProgressiveScale with {
      -- scale_brackets: withholding_scale
      -- base_amount: personal_and_family_allowance_for_withholding_rate
    }).scale_gross_tax

  # Art. 85.2: anualidades por alimentos en favor de los hijos por decisión
  # judicial sin derecho de estos al mínimo por descendientes, siempre que su
  # importe sea inferior a la base para calcular el tipo de retención. Una
  # anualidad nula no activa el supuesto: no hay anualidad que satisfacer.
  definition food_annuities_case_applies equals
    judicial_food_annuities_for_children > $0
    and not children_entitled_to_descendants_allowance
    and judicial_food_annuities_for_children < withholding_rate_base

  definition scale_quota_on_food_annuities equals
    (output of Fiscal_math.ProgressiveScale with {
      -- scale_brackets: withholding_scale
      -- base_amount: judicial_food_annuities_for_children
    }).scale_gross_tax

  definition scale_quota_on_remaining_base equals
    (output of Fiscal_math.ProgressiveScale with {
      -- scale_brackets: withholding_scale
      -- base_amount: (withholding_rate_base - judicial_food_annuities_for_children)
    }).scale_gross_tax

  definition scale_quota_on_increased_allowance equals
    (output of Fiscal_math.ProgressiveScale with {
      -- scale_brackets: withholding_scale
      -- base_amount: (personal_and_family_allowance_for_withholding_rate + $1,980)
    }).scale_gross_tax

  # Art. 85.1: escala sobre la base menos escala sobre el mínimo, sin que la
  # cuota pueda resultar negativa.
  label withholding_quota_general_rule_art_85_1
  definition withholding_quota equals
    Money.max of $0, (scale_quota_on_base - scale_quota_on_allowance)

  label food_annuities_rule_art_85_2
  exception withholding_quota_general_rule_art_85_1
  definition withholding_quota
  under condition food_annuities_case_applies
  consequence equals
    Money.max of $0,
      ((scale_quota_on_food_annuities + scale_quota_on_remaining_base)
      - scale_quota_on_increased_allowance)

  # Art. 86.1, párrafo segundo: diferencia cero o negativa del mínimo.
  definition allowance_not_exceeded equals
    (withholding_rate_base - personal_and_family_allowance_for_withholding_rate) <= $0

  # Art. 86.1, párrafo tercero: cuantía total inferior a 33.007,2 euros.
  definition housing_deduction_reduction_applies equals
    housing_investment_deduction_communicated and total_remuneration < $33,007.20

  # Art. 86.1, párrafo primero: 100 por el cociente, expresado con dos
  # decimales. El tipo se devuelve como fracción (19 % = 0.19), de modo que
  # «dos decimales» del porcentaje son cuatro de la fracción: es la unidad única
  # del proyecto y la que fija el ADR 003 §3.e.2 (divergencia D-4), compartida con
  # el tipo medio del art. 63.2 de `State_gross_tax` y el del art. 80.2 de
  # `Differential_deductions`.
  label withholding_rate_general_rule_art_86_1
  definition general_withholding_rate equals
    (Decimal.round_to_decimal of (100.0 * (withholding_quota / total_remuneration)), 2) / 100.0

  label zero_withholding_rate_rule_art_86_1_paragraph_2
  definition rate_before_housing_reduction equals
    if allowance_not_exceeded then 0.0 else general_withholding_rate

  label housing_deduction_reduction_rule_art_86_1_paragraph_3
  definition rate_after_housing_reduction equals
    if housing_deduction_reduction_applies then
      Decimal.max of 0.0, (rate_before_housing_reduction - 0.02)
    else rate_before_housing_reduction

  # Art. 80.2.a: el tipo del art. 86.1 se reduce en un 60 por ciento en Ceuta y
  # Melilla. La reducción se aplica antes del tope del art. 86.2, que ya fija
  # sus propios valores para Ceuta y Melilla (0,8 y 6 por ciento).
  label ceuta_or_melilla_rate_reduction_rule_art_80_2
  definition rate_after_ceuta_or_melilla_reduction equals
    if income_obtained_in_ceuta_or_melilla_with_deduction then
      rate_after_housing_reduction * 40%
    else rate_after_housing_reduction

  label minimum_withholding_rate_rule_art_86_2
  definition minimum_rate equals
    match employment_relation_kind with pattern
    -- NoMinimumRate: 0.0
    -- ContractUnderOneYearOrArtisticSpecialRelation:
      if income_obtained_in_ceuta_or_melilla_with_deduction then 0.8% else 2%
    -- OtherSpecialDependentEmploymentRelation:
      if income_obtained_in_ceuta_or_melilla_with_deduction then 6% else 15%

  definition minimum_rate_applies equals
    match employment_relation_kind with pattern
    -- NoMinimumRate: false
    -- ContractUnderOneYearOrArtisticSpecialRelation: true
    -- OtherSpecialDependentEmploymentRelation:
      not (penitentiary_institution_income or special_employment_relation_with_disability)

  definition rate_before_art_81_exclusion equals
    if minimum_rate_applies then
      Decimal.max of minimum_rate, rate_after_ceuta_or_melilla_reduction
    else rate_after_ceuta_or_melilla_reduction

  label withholding_rate_rule_art_86
  definition withholding_rate equals rate_before_art_81_exclusion

  definition retention_excluded_by_art_81_1 equals
    match withholding_exclusion_limit with pattern
    -- Absent: false
    -- Present content limit: total_remuneration <= limit

  label retention_exclusion_rule_art_81_1
  exception withholding_rate_rule_art_86
  definition withholding_rate
  under condition retention_excluded_by_art_81_1
  consequence equals 0.0

  label retention_amount_rule_art_82_5
  definition withholding_amount equals total_remuneration * withholding_rate
```

## 4. Artículo 101 LIRPF y artículo 95 RIRPF — tipos fijos de retención (`FixedWithholdings`)

### Artículo 101. Importe de los pagos a cuenta.

2\. El porcentaje de retención e ingreso a cuenta sobre los rendimientos del trabajo que se perciban por la condición de administradores y miembros de los consejos de administración, de las juntas que hagan sus veces, y demás miembros de otros órganos representativos, será del 35 por ciento.

No obstante, en los términos que reglamentariamente se establezcan, cuando los rendimientos procedan de entidades con un importe neto de la cifra de negocios inferior a 100.000 euros, el porcentaje de retención e ingreso a cuenta será del 19 por ciento.

Los porcentajes de retención e ingreso a cuenta previstos en este apartado se reducirán en un 60 por ciento cuando se trate de rendimientos obtenidos en Ceuta o Melilla que tengan derecho a la deducción en la cuota prevista en el artículo 68.4 de esta Ley.

3\. El porcentaje de retención e ingreso a cuenta sobre los rendimientos del trabajo derivados de impartir cursos, conferencias, coloquios, seminarios y similares, o derivados de la elaboración de obras literarias, artísticas o científicas, siempre que se ceda el derecho a su explotación, será del 15 por ciento.

No obstante lo anterior, el porcentaje de retención sobre los rendimientos del trabajo derivados de la elaboración de obras literarias, artísticas o científicas a que se refiere el párrafo anterior será del 7 por ciento cuando el volumen de tales rendimientos íntegros correspondiente al ejercicio inmediato anterior sea inferior a 15.000 euros y represente más del 75 por ciento de la suma de los rendimientos íntegros de actividades económicas y del trabajo obtenidos por el contribuyente en dicho ejercicio. Para la aplicación de este tipo de retención, los contribuyentes deberán comunicar al pagador de los rendimientos la concurrencia de dichas circunstancias, quedando obligado el pagador a conservar la comunicación debidamente firmada.

Estos porcentajes se reducirán en un 60 por ciento cuando se trate de rendimientos del trabajo obtenidos en Ceuta y Melilla que tengan derecho a la deducción en la cuota prevista en el artículo 68.4 de esta ley.

4\. El porcentaje de retención e ingreso a cuenta sobre los rendimientos del capital mobiliario será del 19 por ciento. Dicho porcentaje será el 15 por ciento para los rendimientos del capital mobiliario procedentes de la propiedad intelectual cuando el contribuyente no sea el autor.

Este porcentaje se reducirá en un 60 por ciento cuando se trate de rendimientos que tengan derecho a la deducción en la cuota prevista en el artículo 68.4 de esta Ley procedentes de las sociedades a que se refiere la letra h) del número 3.º del citado artículo.

5\. Los porcentajes de las retenciones e ingresos a cuenta sobre los rendimientos derivados de actividades económicas serán:

a) El 15 por ciento, en el caso de los rendimientos de actividades profesionales establecidos en vía reglamentaria.

No obstante, se aplicará el porcentaje del 7 por ciento sobre los rendimientos de actividades profesionales que se establezcan reglamentariamente.

Estos porcentajes se reducirán en un 60 por ciento cuando los rendimientos tengan derecho a la deducción en la cuota prevista en el artículo 68.4 de esta Ley.

b) El 2 por ciento en el caso de rendimientos procedentes de actividades agrícolas o ganaderas, salvo en el caso de las actividades ganaderas de engorde de porcino y avicultura, en que se aplicará el 1 por ciento.

c) El 2 por ciento en el caso de rendimientos procedentes de actividades forestales.

d) El 1 por ciento para otras actividades empresariales que determinen su rendimiento neto por el método de estimación objetiva, en los supuestos y condiciones que reglamentariamente se establezcan.

6\. El porcentaje de pagos a cuenta sobre las ganancias patrimoniales derivadas de las transmisiones o reembolsos de acciones y participaciones de instituciones de inversión colectiva será del 19 por ciento.

No se aplicará retención cuando no proceda computar la ganancia patrimonial, de acuerdo con lo previsto en el artículo 94.1.a) de esta Ley.

El porcentaje de retención e ingreso a cuenta sobre las ganancias patrimoniales derivadas de los aprovechamientos forestales de los vecinos en montes públicos que reglamentariamente se establezcan, será del 19 por 100.

El porcentaje de retención e ingreso a cuenta sobre las ganancias patrimoniales derivadas de la transmisión de derechos de suscripción será el 19 por ciento.

7\. El porcentaje de retención e ingreso a cuenta sobre los premios que se entreguen como consecuencia de la participación en juegos, concursos, rifas o combinaciones aleatorias, estén o no vinculadas a la oferta, promoción o venta de determinados bienes, productos o servicios, será del 19 por ciento.

8\. El porcentaje de retención e ingreso a cuenta sobre los rendimientos procedentes del arrendamiento o subarrendamiento de bienes inmuebles urbanos, cualquiera que sea su calificación, será del 19 por ciento.

Este porcentaje se reducirá en un 60 por ciento cuando el inmueble esté situado en Ceuta o Melilla en los términos previstos en el artículo 68.4 de esta Ley.

9\. El porcentaje de retención e ingreso a cuenta sobre los rendimientos procedentes de la propiedad industrial, de la prestación de asistencia técnica, del arrendamiento de bienes muebles, negocios o minas y del subarrendamiento sobre los bienes anteriores, cualquiera que sea su calificación, será del 19 por ciento.

El porcentaje de retención e ingreso a cuenta sobre los rendimientos procedentes de la propiedad intelectual, cualquiera que sea su calificación, será del 15 por ciento¸ salvo cuando resulte de aplicación el tipo del 7 por ciento previsto en los apartados 3 y 5 de este artículo. Igualmente, dicho porcentaje será del 7 por ciento cuando se trate de anticipos a cuenta derivados de la cesión de la explotación de derechos de autor que se vayan a devengar a lo largo de varios años.

10\. El porcentaje de retención e ingreso a cuenta sobre los rendimientos procedentes de la cesión del derecho a la explotación del derecho de imagen, cualquiera que sea su calificación, será el 24 por ciento. El porcentaje de ingreso a cuenta en el supuesto previsto en el artículo 92.8 de esta Ley será del 19 por ciento.

Tratándose de atrasos que corresponda imputar a ejercicios anteriores, el porcentaje de retención e ingreso a cuenta será del 15 por ciento, salvo que resulte de aplicación los porcentajes previstos en los apartados 2 y 3 de este artículo.

Los porcentajes de retención e ingreso a cuenta previstos en este apartado se reducirán en un 60 por ciento cuando se trate de rendimientos obtenidos en Ceuta o Melilla que tengan derecho a la deducción en la cuota prevista en el artículo 68.4 de esta Ley.

### Artículo 95. Importe de las retenciones sobre rendimientos de actividades económicas.

1\. Cuando los rendimientos sean contraprestación de una actividad profesional, se aplicará el tipo de retención del 15 por ciento sobre los ingresos íntegros satisfechos.

No obstante lo dispuesto en el párrafo anterior, en el caso de contribuyentes que inicien el ejercicio de actividades profesionales, el tipo de retención será del 7 por ciento en el período impositivo de inicio de actividades y en los dos siguientes, siempre y cuando no hubieran ejercido actividad profesional alguna en el año anterior a la fecha de inicio de las actividades

Para la aplicación del tipo de retención previsto en el párrafo anterior, los contribuyentes deberán comunicar al pagador de los rendimientos la concurrencia de dicha circunstancia, quedando obligado el pagador a conservar la comunicación debidamente firmada.

Estos porcentajes se reducirán en un 60 por ciento cuando los rendimientos tengan derecho a la deducción en la cuota prevista en el artículo 68.4 de la Ley del Impuesto.

_Los supuestos del párrafo cuarto del art. 95.1 RIRPF (recaudadores municipales, mediadores de seguros, delegados comerciales de la Sociedad Estatal Loterías y Apuestas del Estado y los grupos y agrupaciones de las Tarifas del Impuesto sobre Actividades Económicas) y el del párrafo primero del art. 101.2 RIRPF no se modelan: son hechos que el pagador comprueba y que llegan como `professional_seven_percent_rate_applies` y `seven_percent_intellectual_property_rate_applies`. La comprobación cuantitativa del párrafo segundo del art. 101.3 LIRPF (15.000 euros y 75 por ciento) sí se calcula._

_Clasificación de las rentas: el párrafo primero del art. 101.3 da el mismo 15 por ciento a los cursos y conferencias y a las obras literarias, artísticas o científicas, pero el 7 por ciento del párrafo segundo solo alcanza a estas últimas, por eso son dos clases distintas (`CoursesConferencesAndSeminars` y `LiteraryArtisticOrScientificWorks`). La propiedad intelectual es una sola clase (`IntellectualPropertyRights`): el párrafo segundo del art. 101.4 y el del art. 101.9 coinciden en el 15 por ciento y el segundo añade los casos del 7 por ciento, de modo que no se modelan dos veces; cuando el contribuyente es el autor, la renta es rendimiento de actividad profesional (art. 95.1 RIRPF) y se clasifica como `ProfessionalActivity`._

```catala-metadata
declaration enumeration WithholdingIncomeClass:
  -- EmploymentBoardMembership
  -- CoursesConferencesAndSeminars
  -- LiteraryArtisticOrScientificWorks
  -- EmploymentArrearsPriorYears
  -- MovableCapitalIncome
  -- ProfessionalActivity
  -- AgriculturalOrLivestockActivity
  -- ForestryActivity
  -- BusinessActivityUnderObjectiveEstimation
  -- CollectiveInvestmentTransferGain
  -- PublicForestryUsufructGain
  -- SubscriptionRightsTransferGain
  -- GamesPrizes
  -- UrbanPropertyLease
  -- IndustrialPropertyTechnicalAssistanceAndMovablePropertyLease
  -- IntellectualPropertyRights
  -- ImageExploitationRights

declaration scope FixedWithholdings:
  input income_class content WithholdingIncomeClass
  input payer_net_turnover content money
  input prior_year_arts_works_gross_income content money
  input prior_year_economic_and_employment_gross_income content money
  input seven_percent_intellectual_property_rate_applies content boolean
  input professional_seven_percent_rate_applies content boolean
  input pork_or_poultry_fattening_livestock content boolean
  input capital_gain_not_computed_under_art_94_1_a content boolean
  input income_obtained_in_ceuta_or_melilla_with_deduction content boolean
  input payment_on_account_art_92_8 content boolean
  internal arts_works_seven_percent_applies content boolean
  internal statutory_rate content decimal
  internal statutory_rate_is_ceuta_reducible content boolean
  internal ceuta_or_melilla_reduction_applies content boolean
  output withholding_rate content decimal
```

```catala
scope FixedWithholdings:
  # Art. 101.3, párrafo segundo: volumen de rendimientos del ejercicio
  # inmediato anterior inferior a 15.000 euros y más del 75 por ciento de la
  # suma de los rendimientos íntegros de actividades económicas y del trabajo.
  # La comparación se hace en decimal para no desplazar el umbral del 75 por
  # ciento con el redondeo de `money` (docs/CATALA_1X_SPEC.md §6).
  definition arts_works_seven_percent_applies equals
    prior_year_arts_works_gross_income < $15,000
    and (decimal of prior_year_arts_works_gross_income)
      > (decimal of prior_year_economic_and_employment_gross_income) * 75%

  # Art. 101.2, 101.3, 101.4, 101.5, 101.6, 101.7, 101.8, 101.9 y 101.10, y
  # art. 95.1 RIRPF para el 7 por ciento de las actividades profesionales.
  label statutory_fixed_rate_art_101
  definition statutory_rate equals
    match income_class with pattern
    -- EmploymentBoardMembership:
      if payer_net_turnover < $100,000 then 19% else 35%
    -- CoursesConferencesAndSeminars: 15%
    -- LiteraryArtisticOrScientificWorks:
      if arts_works_seven_percent_applies then 7% else 15%
    -- EmploymentArrearsPriorYears: 15%
    -- MovableCapitalIncome: 19%
    -- ProfessionalActivity:
      if professional_seven_percent_rate_applies then 7% else 15%
    -- AgriculturalOrLivestockActivity:
      if pork_or_poultry_fattening_livestock then 1% else 2%
    -- ForestryActivity: 2%
    -- BusinessActivityUnderObjectiveEstimation: 1%
    -- CollectiveInvestmentTransferGain:
      if capital_gain_not_computed_under_art_94_1_a then 0% else 19%
    -- PublicForestryUsufructGain: 19%
    -- SubscriptionRightsTransferGain: 19%
    -- GamesPrizes: 19%
    -- UrbanPropertyLease: 19%
    -- IndustrialPropertyTechnicalAssistanceAndMovablePropertyLease: 19%
    -- IntellectualPropertyRights:
      if seven_percent_intellectual_property_rate_applies then 7% else 15%
    -- ImageExploitationRights:
      if payment_on_account_art_92_8 then 19% else 24%

  # Art. 101.2, párrafo tercero; 101.3, párrafo tercero; 101.4, párrafo
  # segundo; 101.5, párrafo final; 101.8, párrafo segundo y 101.1, párrafo
  # quinto: los porcentajes del trabajo, del capital mobiliario, de las
  # actividades económicas y del arrendamiento de inmuebles urbanos se reducen
  # en Ceuta y Melilla. Los del 101.6, 101.7, 101.9 y 101.10 no.
  definition statutory_rate_is_ceuta_reducible equals
    match income_class with pattern
    -- EmploymentBoardMembership: true
    -- CoursesConferencesAndSeminars: true
    -- LiteraryArtisticOrScientificWorks: true
    -- EmploymentArrearsPriorYears: true
    -- MovableCapitalIncome: true
    -- ProfessionalActivity: true
    -- AgriculturalOrLivestockActivity: true
    -- ForestryActivity: true
    -- BusinessActivityUnderObjectiveEstimation: true
    -- CollectiveInvestmentTransferGain: false
    -- PublicForestryUsufructGain: false
    -- SubscriptionRightsTransferGain: false
    -- GamesPrizes: false
    -- UrbanPropertyLease: true
    -- IndustrialPropertyTechnicalAssistanceAndMovablePropertyLease: false
    -- IntellectualPropertyRights: false
    -- ImageExploitationRights: false

  definition ceuta_or_melilla_reduction_applies equals
    income_obtained_in_ceuta_or_melilla_with_deduction and statutory_rate_is_ceuta_reducible

  label ceuta_or_melilla_reduction_art_101
  definition withholding_rate equals
    if ceuta_or_melilla_reduction_applies then statutory_rate * 40% else statutory_rate
```

## 5. Artículos 109 a 111 RIRPF y artículo 101.11 LIRPF — pago fraccionado del Modelo 130 (`QuarterlyInstallmentsMod130`)

### Artículo 109. Obligados al pago fraccionado.

1\. Los contribuyentes que ejerzan actividades económicas estarán obligados a autoliquidar e ingresar en el Tesoro, en concepto de pago a cuenta del Impuesto sobre la Renta de las Personas Físicas, la cantidad que resulte de lo establecido en los artículos siguientes, sin perjuicio de las excepciones previstas en los apartados siguientes.

2\. Los contribuyentes que desarrollen actividades profesionales no estarán obligados a efectuar pago fraccionado en relación con las mismas si, en el año natural anterior, al menos el 70 por ciento de los ingresos de la actividad fueron objeto de retención o ingreso a cuenta.

5\. A efectos de lo dispuesto en los apartados 2, 3 y 4 anteriores, en caso de inicio de la actividad se tendrá en cuenta el porcentaje de ingresos que hayan sido objeto de retención o ingreso a cuenta durante el período a que se refiere el pago fraccionado.

### Artículo 110. Importe del fraccionamiento.

1\. Los contribuyentes a que se refiere el artículo anterior ingresarán, en cada plazo, las cantidades siguientes:

a) Por las actividades que estuvieran en el método de estimación directa, en cualquiera de sus modalidades, el 20 por ciento del rendimiento neto correspondiente al período de tiempo transcurrido desde el primer día del año hasta el último día del trimestre a que se refiere el pago fraccionado.

De la cantidad resultante por aplicación de lo dispuesto en esta letra se deducirán los pagos fraccionados que, en relación con estas actividades, habría correspondido ingresar en los trimestres anteriores del mismo año si no se hubiera aplicado lo dispuesto en la letra c) del apartado 3 de este artículo.

2\. Los porcentajes señalados en el apartado anterior se reducirán en un 60 por ciento para las actividades económicas que tengan derecho a la deducción en la cuota prevista en el artículo 68.4 de la Ley del Impuesto.

3\. De la cantidad resultante por aplicación de lo dispuesto en los apartados anteriores, se podrán deducir, en su caso:

a) Las retenciones practicadas y los ingresos a cuenta efectuados correspondientes al período de tiempo transcurrido desde el primer día del año hasta el último día del trimestre al que se refiere el pago fraccionado, cuando se trate de:

1.º Actividades profesionales que determinen su rendimiento neto por el método de estimación directa, en cualquiera de sus modalidades.

c) Cuando la cuantía de los rendimientos netos de actividades económicas del ejercicio anterior sea igual o inferior a 12.000 euros, el importe que resulte del siguiente cuadro:

|  |  |
| --- | --- |
| Cuantía de los rendimientos netos del ejercicio anterior – Euros | Importe de la minoración – Euros |
| Igual o inferior a 9.000 | 100 |
| Entre 9.000,01 y 10.000 | 75 |
| Entre 10.000,01 y 11.000 | 50 |
| Entre 11.000,01 y 12.000 | 25 |

Cuando el importe de la minoración prevista en esta letra sea superior a la cantidad resultante por aplicación de lo dispuesto en los apartados anteriores y en las letras a) y b) de este apartado, la diferencia podrá deducirse en cualquiera de los siguientes pagos fraccionados correspondientes al mismo período impositivo cuyo importe positivo lo permita y hasta el límite máximo de dicho importe.

d) Cuando los contribuyentes destinen cantidades para la adquisición o rehabilitación de su vivienda habitual utilizando financiación ajena, por las que vayan a tener derecho a la deducción por inversión en vivienda habitual regulada en la disposición transitoria decimoctava de la Ley del Impuesto, las cuantías que se citan a continuación:

1.º Tratándose de contribuyentes que ejerzan actividades que estuvieran en el método de estimación directa, en cualquiera de sus modalidades, cuyos rendimientos íntegros previsibles del período impositivo sean inferiores a 33.007,2 euros, se podrá deducir el 2 por ciento del rendimiento neto correspondiente al período de tiempo transcurrido desde el primer día del año hasta el último día del trimestre a que se refiere el pago fraccionado.

A estos efectos se considerarán como rendimientos íntegros previsibles del período impositivo los que resulten de elevar al año los rendimientos íntegros correspondientes al primer trimestre.

En ningún caso podrá practicarse una deducción por importe superior a 660,14 euros en cada trimestre.

Las deducciones previstas en esta letra d) no resultarán de aplicación cuando los contribuyentes ejerzan dos o más actividades comprendidas en ordinales distintos, ni cuando perciban rendimientos del trabajo y hubiesen efectuado a su pagador la comunicación a que se refiere el párrafo segundo del artículo 88.1 de este Reglamento, ni cuando las cantidades se destinen a la construcción o ampliación de la vivienda.

4\. Los contribuyentes podrán aplicar en cada uno de los pagos fraccionados porcentajes superiores a los indicados.

### Artículo 111. Declaración e ingreso.

1\. Los empresarios y profesionales estarán obligados a declarar e ingresar trimestralmente en el Tesoro Público las cantidades determinadas conforme a lo dispuesto en el artículo anterior en los plazos siguientes:

a) Los tres primeros trimestres, entre el día 1 y el 20 de los meses de abril, julio y octubre.

b) Cuarto trimestre, entre el día 1 y el 30 del mes de enero.

Cuando de la aplicación de lo dispuesto en el artículo anterior no resultasen cantidades a ingresar, los contribuyentes presentarán una declaración negativa.

### Artículo 101. Importe de los pagos a cuenta.

11\. Los porcentajes de los pagos fraccionados que deban practicar los contribuyentes que ejerzan actividades económicas serán los siguientes:

a) El 20 por ciento, cuando se trate de actividades que determinen el rendimiento neto por el método de estimación directa, en cualquiera de sus modalidades.

Estos porcentajes se reducirán en un 60 por ciento para las actividades económicas que tengan derecho a la deducción en la cuota prevista en el artículo 68.4 de esta Ley.

_El scope modela únicamente la letra a) del art. 110.1 y del art. 101.11 (estimación directa, que es la que se autoliquida en el Modelo 130) y, de las deducciones del art. 110.3, las letras a), c) y d). Los apartados 3 y 4 del art. 109 (actividades agrícolas, ganaderas y forestales) y las letras b) y c) del art. 110.1 corresponden a otros modelos de pago fraccionado y no se computan aquí. Los tramos del cuadro de la letra c) se aplican con los importes del texto: al tener `money` dos decimales, «entre 9.000,01 y 10.000» equivale a «superior a 9.000 y no superior a 10.000». El exceso de minoración que el texto permite arrastrar a pagos posteriores no se calcula: el scope devuelve el importe a ingresar del trimestre, nunca negativo (art. 111.1, declaración negativa)._

```catala-metadata
declaration scope QuarterlyInstallmentsMod130:
  input professional_activity content boolean
  input prior_year_withheld_income_percentage content decimal
  input current_period_withheld_income_percentage content decimal
  input activity_started_during_period content boolean
  input economic_activity_net_income_for_period content money
  input prior_year_net_income content money
  input previous_installments_without_prior_year_minoracion content money
  input retentions_and_payments_on_account_for_period content money
  input foreseeable_gross_income_for_tax_period content money
  input income_obtained_in_ceuta_or_melilla_with_deduction content boolean
  input voluntary_higher_percentage content optional of decimal
  input destines_amounts_to_housing_with_financing content boolean
  input two_or_more_activities_in_different_ordinals content boolean
  input employment_income_with_art_88_1_communication content boolean
  input housing_construction_or_extension content boolean
  internal reference_withheld_income_percentage content decimal
  internal withholding_obligation_excluded content boolean
  internal applicable_percentage content decimal
  internal percentage_after_ceuta_or_melilla_reduction content decimal
  internal installment_before_prior_year_minoracion content money
  internal retentions_deduction content money
  internal prior_year_minoracion content money
  internal housing_deduction_applies content boolean
  internal housing_deduction content money
  internal total_deductions content money
  output installment_obliged content boolean
  output installment_payment content money
```

```catala
scope QuarterlyInstallmentsMod130:
  # Art. 109.5: en caso de inicio de la actividad se toma el porcentaje de
  # ingresos retenidos del propio período del pago fraccionado.
  label reference_withheld_income_percentage_art_109_5
  definition reference_withheld_income_percentage equals
    if activity_started_during_period then current_period_withheld_income_percentage
    else prior_year_withheld_income_percentage

  # Art. 109.2: actividades profesionales con al menos el 70 por ciento de los
  # ingresos del año anterior objeto de retención o ingreso a cuenta.
  label withholding_obligation_exclusion_art_109_2
  definition withholding_obligation_excluded equals
    professional_activity and reference_withheld_income_percentage >= 70%

  definition installment_obliged equals not withholding_obligation_excluded

  # Art. 110.4 (porcentajes superiores) sobre el 20 por ciento del art.
  # 110.1.a) y del art. 101.11.a) LIRPF.
  label percentage_rule_art_110_1_a_and_110_4
  definition applicable_percentage equals
    match voluntary_higher_percentage with pattern
    -- Absent: 20%
    -- Present content percentage: Decimal.max of 20%, percentage

  # Art. 110.2 (y art. 101.11, párrafo final).
  label ceuta_or_melilla_reduction_art_110_2
  definition percentage_after_ceuta_or_melilla_reduction equals
    if income_obtained_in_ceuta_or_melilla_with_deduction then applicable_percentage * 40%
    else applicable_percentage

  # Art. 110.1.a, primer párrafo, y segundo párrafo.
  label installment_general_rule_art_110_1_a
  definition installment_before_prior_year_minoracion equals
    (economic_activity_net_income_for_period * percentage_after_ceuta_or_melilla_reduction)
    - previous_installments_without_prior_year_minoracion

  # Art. 110.3.a: retenciones e ingresos a cuenta del período.
  label retentions_deduction_rule_art_110_3_a
  definition retentions_deduction equals retentions_and_payments_on_account_for_period

  # Art. 110.3.c: minoración según los rendimientos netos del ejercicio
  # anterior.
  label prior_year_income_minoracion_rule_art_110_3_c
  definition prior_year_minoracion equals
    if prior_year_net_income <= $9,000 then $100
    else if prior_year_net_income <= $10,000 then $75
    else if prior_year_net_income <= $11,000 then $50
    else if prior_year_net_income <= $12,000 then $25
    else $0

  # Art. 110.3.d: 2 por ciento del rendimiento neto, con el límite de 660,14
  # euros por trimestre y con las exclusiones del último párrafo.
  label housing_deduction_rule_art_110_3_d
  definition housing_deduction_applies equals
    destines_amounts_to_housing_with_financing
    and not two_or_more_activities_in_different_ordinals
    and not employment_income_with_art_88_1_communication
    and not housing_construction_or_extension
    and foreseeable_gross_income_for_tax_period < $33,007.20

  definition housing_deduction equals
    if housing_deduction_applies then
      Money.min of (economic_activity_net_income_for_period * 2%), $660.14
    else $0

  definition total_deductions equals
    retentions_deduction + prior_year_minoracion + housing_deduction

  # Art. 111.1: si no resulta cantidad a ingresar se presenta declaración
  # negativa; el importe a ingresar no puede ser negativo.
  label installment_payment_rule_art_110_and_111_1
  definition installment_payment equals
    if installment_obliged then
      Money.max of $0, (installment_before_prior_year_minoracion - total_deductions)
    else $0
```
