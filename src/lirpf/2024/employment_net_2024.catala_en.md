> Module Employment_net_2024
> Using Fiscal_types

# Ley 35/2006 (LIRPF), artículos 19 y 20; Real Decreto 439/2007 (RIRPF), artículos 10 y 11

_Texto legal copiado literalmente de `sources/lirpf_35_2006/2024/BOE-A-2006-20764.md` y `sources/lirpf_35_2006/2024/BOE-A-2007-6820.md`. Los párrafos legales se transcriben sin retoque; las notas de modelado van en cursiva y no forman parte del texto del BOE._

_El módulo recibe `gross_employment_income` como entrada: la determinación de los rendimientos íntegros del trabajo (arts. 16 a 18 LIRPF) corresponde al módulo `Employment_gross` y se integra en la tanda siguiente._

## 0. Rendimiento íntegro computable (art. 18.1 LIRPF)

### Artículo 18. Porcentajes de reducción aplicables a determinados rendimientos del trabajo (apartado 1).

1\. Como regla general, los rendimientos íntegros se computarán en su totalidad, salvo que les resulte de aplicación alguno de los porcentajes de reducción a los que se refieren los apartados siguientes. Dichos porcentajes no resultarán de aplicación cuando la prestación se perciba en forma de renta.

_El importe de la reducción lo publica `Employment_gross.IrregularWorkReduction` (arts. 18.2, 18.3 y 18.4 LIRPF, W1-02). Este módulo no lo recalcula: lo descuenta del rendimiento íntegro, que es la cuantía sobre la que el precepto manda computar «en su totalidad, salvo» la reducción aplicable. La cuantía resultante es la que el Manual Práctico de la AEAT llama «total ingresos computables» y la que el ejemplo del capítulo 3 usa para el límite del art. 19.2.f) y para el rendimiento neto del art. 20 (`tests/golden_aeat/aeat_caso_practico_trabajo.json`): 20.300 − 3.060 = 17.240. Por eso los tres *scopes* del módulo reciben `irregular_work_reduction` y no un rendimiento íntegro ya minorado, que obligaría a quien llama a restar el art. 18 por su cuenta._

## 1. Gastos deducibles del trabajo (`DeductibleEmploymentExpenses`)

### Artículo 19. Rendimiento neto del trabajo.

1\. El rendimiento neto del trabajo será el resultado de disminuir el rendimiento íntegro en el importe de los gastos deducibles.

2\. Tendrán la consideración de gastos deducibles exclusivamente los siguientes:

a) Las cotizaciones a la Seguridad Social o a mutualidades generales obligatorias de funcionarios.

b) Las detracciones por derechos pasivos.

c) Las cotizaciones a los colegios de huérfanos o entidades similares.

d) Las cuotas satisfechas a sindicatos y colegios profesionales, cuando la colegiación tenga carácter obligatorio, en la parte que corresponda a los fines esenciales de estas instituciones, y con el límite que reglamentariamente se establezca.

e) Los gastos de defensa jurídica derivados directamente de litigios suscitados en la relación del contribuyente con la persona de la que percibe los rendimientos, con el límite de 300 euros anuales.

f) En concepto de otros gastos distintos de los anteriores, 2.000 euros anuales.

Tratándose de contribuyentes desempleados inscritos en la oficina de empleo que acepten un puesto de trabajo que exija el traslado de su residencia habitual a un nuevo municipio, en las condiciones que reglamentariamente se determinen, se incrementará dicha cuantía, en el periodo impositivo en el que se produzca el cambio de residencia y en el siguiente, en 2.000 euros anuales adicionales.

Tratándose de personas con discapacidad que obtengan rendimientos del trabajo como trabajadores activos, se incrementará dicha cuantía en 3.500 euros anuales. Dicho incremento será de 7.750 euros anuales, para las personas con discapacidad que siendo trabajadores activos acrediten necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 por ciento.

Los gastos deducibles a que se refiere esta letra f) tendrán como límite el rendimiento íntegro del trabajo una vez minorado por el resto de gastos deducibles previstos en este apartado.

### Artículo 10. Gastos deducibles por cuotas satisfechas a sindicatos y Colegios profesionales.

Para la determinación del rendimiento neto del trabajo, serán deducibles las cuotas satisfechas a sindicatos. También serán deducibles las cuotas satisfechas a Colegios profesionales, cuando la colegiación tenga carácter obligatorio para el desempeño del trabajo, en la parte que corresponda a los fines esenciales de estas instituciones, con el límite de 500 euros anuales.

### Artículo 11. Otros gastos deducibles.

1\. Podrán deducir la cuantía de 2.000 euros anuales adicionales establecida en el segundo párrafo de la letra f) del artículo 19.2 de la Ley del Impuesto, los contribuyentes desempleados e inscritos en una oficina de empleo que acepten un puesto de trabajo situado en un municipio distinto al de su residencia habitual, siempre que el nuevo puesto de trabajo exija el cambio de dicha residencia.

_Interpretación fijada: el límite reglamentario de 500 euros anuales del art. 10 RIRPF recae sobre las cuotas de colegios profesionales, no sobre las cuotas sindicales, que ese mismo artículo declara deducibles sin límite. El art. 19.2.d) LIRPF difiere el concreto límite a la norma reglamentaria, de modo que se aplica el que el Reglamento fija y en los términos en que lo fija._

_El art. 11.2 RIRPF (atribución del incremento a un concreto rendimiento cuando el contribuyente obtiene varios rendimientos del trabajo) queda fuera de los *scopes* de este módulo: reparte el gasto entre varios rendimientos íntegros. La reducción del art. 18.2 LIRPF y su calificación por el art. 12 RIRPF se calculan en `Employment_gross.IrregularWorkReduction` (W1-02) y entran aquí como la entrada `irregular_work_reduction` de los tres *scopes*: cada uno recibe el rendimiento íntegro y la reducción, y obtiene la cuantía computable del art. 18.1. Sin esa entrada, quien llama tendría que restar el art. 18 por su cuenta y pasar dos «rendimientos íntegros» distintos a *scopes* de la misma cadena._

```catala-metadata
declaration scope DeductibleEmploymentExpenses2024:
  input gross_employment_income content money
  input irregular_work_reduction content money
  input social_security_contributions content money
  input passive_rights_deductions content money
  input orphan_school_contributions content money
  input union_fees content money
  input professional_college_fees content money
  input legal_defence_expenses content money
  input disability_level content Fiscal_types.DisabilityLevel
  input active_worker content boolean
  input requires_assistance_or_reduced_mobility content boolean
  input unemployed_registered_at_employment_office content boolean
  input relocation_requires_change_of_residence content boolean
  input relocation_period_offset content optional of integer
  internal professional_college_fees_deductible content money
  internal legal_defence_expenses_deductible content money
  internal income_computed_after_art_18_2 content money
  internal is_disabled content boolean
  internal disability_at_least_65 content boolean
  internal disability_increment content money
  internal relocation_period_eligible content boolean
  internal relocation_increment content money
  internal other_expenses_before_limit content money
  internal other_expenses_limit content money
  output expenses_excluding_other_expenses content money
  output other_deductible_expenses content money
  output deductible_employment_expenses content money
```

```catala
scope DeductibleEmploymentExpenses2024:
  # Art. 18.1 LIRPF: los rendimientos íntegros se computan en su totalidad salvo la
  # reducción que resulte aplicable; la cuantía computable es la base de los gastos.
  label art_18_1_income_computed_expenses
  definition income_computed_after_art_18_2 equals
    gross_employment_income - irregular_work_reduction

  # Art. 19.2.d) LIRPF y art. 10 RIRPF: las cuotas de colegios profesionales se
  # deducen en la parte que corresponda a los fines esenciales de la institución
  # y con el límite reglamentario de 500 euros anuales.
  label professional_college_fees_art_10_rirpf
  definition professional_college_fees_deductible equals
    Money.min of professional_college_fees, $500

  # Art. 19.2.e) LIRPF: gastos de defensa jurídica con el límite de 300 euros
  # anuales.
  label legal_defence_expenses_art_19_2_e
  definition legal_defence_expenses_deductible equals
    Money.min of legal_defence_expenses, $300

  # Art. 19.2.f) LIRPF: el incremento por discapacidad exige rendimientos del
  # trabajo obtenidos como trabajador activo.
  definition is_disabled equals
    match disability_level with pattern
    -- None: false
    -- Between33And65: true
    -- AtLeast65: true

  definition disability_at_least_65 equals
    match disability_level with pattern
    -- None: false
    -- Between33And65: false
    -- AtLeast65: true

  label disability_worker_increment_art_19_2_f
  definition disability_increment equals
    if is_disabled and active_worker then $3,500 else $0

  label severe_disability_worker_increment_art_19_2_f
  exception disability_worker_increment_art_19_2_f
  definition disability_increment
  under condition is_disabled and active_worker
    and (requires_assistance_or_reduced_mobility or disability_at_least_65)
  consequence equals $7,750

  # Art. 19.2.f) LIRPF: el incremento por traslado se aplica en el período
  # impositivo del cambio de residencia y en el siguiente.
  definition relocation_period_eligible equals
    match relocation_period_offset with pattern
    -- Absent: false
    -- Present content offset: offset >= 0 and offset <= 1

  label relocation_increment_art_19_2_f
  definition relocation_increment equals
    if unemployed_registered_at_employment_office
      and relocation_requires_change_of_residence
      and relocation_period_eligible
    then $2,000 else $0

  # Art. 19.2.f) LIRPF: 2.000 euros anuales por otros gastos distintos de los
  # anteriores, más los incrementos que procedan.
  label other_expenses_art_19_2_f
  definition other_expenses_before_limit equals
    $2,000 + disability_increment + relocation_increment

  # Art. 19.2.f) LIRPF, último párrafo: el límite es el rendimiento íntegro del
  # trabajo minorado por el resto de gastos deducibles. El límite no puede ser
  # negativo: un gasto deducible negativo carece de sentido y el texto no lo
  # contempla, por lo que se acota inferiormente en cero.
  label other_expenses_limit_art_19_2_f
  definition other_expenses_limit equals
    Money.max of $0, (income_computed_after_art_18_2 - expenses_excluding_other_expenses)

  label other_expenses_capped_art_19_2_f
  definition other_deductible_expenses equals
    Money.min of other_expenses_before_limit, other_expenses_limit

  # Art. 19.2.a), b) y c) LIRPF entran por su importe íntegro: cotizaciones a la
  # Seguridad Social o a mutualidades generales obligatorias de funcionarios,
  # detracciones por derechos pasivos y cotizaciones a colegios de huérfanos o
  # entidades similares. Las letras d) y e) llevan límite y se calculan aparte.
  label expenses_excluding_other_expenses_art_19_2
  definition expenses_excluding_other_expenses equals
    social_security_contributions
    + passive_rights_deductions
    + orphan_school_contributions
    + union_fees
    + professional_college_fees_deductible
    + legal_defence_expenses_deductible

  # Art. 19.1 LIRPF: los gastos deducibles del art. 19.2 en su conjunto.
  label deductible_employment_expenses_art_19_2
  definition deductible_employment_expenses equals
    expenses_excluding_other_expenses + other_deductible_expenses
```

## 2. Reducción por obtención de rendimientos del trabajo (`EmploymentIncomeReduction`)

### Artículo 20. Reducción por obtención de rendimientos del trabajo.

Los contribuyentes con rendimientos netos del trabajo inferiores a 19.747,5 euros siempre que no tengan rentas, excluidas las exentas, distintas de las del trabajo superiores a 6.500 euros, minorarán el rendimiento neto del trabajo en las siguientes cuantías:

a) Contribuyentes con rendimientos netos del trabajo iguales o inferiores a 14.852 euros: 7.302 euros anuales.

b) Contribuyentes con rendimientos netos del trabajo superiores a 14.852 euros, pero iguales o inferiores a 17.673,52 euros: 7.302 euros menos el resultado de multiplicar por 1,75 la diferencia entre el rendimiento del trabajo y 14.852 euros anuales.

c) Contribuyentes con rendimientos netos del trabajo comprendidos entre 17.673,52 y 19.747,5 euros: 2.364,34 euros menos el resultado de multiplicar por 1,14 la diferencia entre el rendimiento del trabajo y 17.673,52 euros anuales.

A estos efectos, el rendimiento neto del trabajo será el resultante de minorar el rendimiento íntegro en los gastos previstos en las letras a), b), c), d) y e) del artículo 19.2 de esta Ley.

Como consecuencia de la aplicación de la reducción prevista en este artículo, el saldo resultante no podrá ser negativo.

_Escala del art. 20: los tres tramos de las letras a), b) y c) son excluyentes entre sí por sus propios intervalos, de modo que se expresan como una escala y no como excepciones. El párrafo final del artículo desplaza el concepto de rendimiento neto a efectos de la reducción: es el íntegro computable del art. 18.1 —ya descontada la reducción del art. 18— minorado solo en los gastos de las letras a) a e) del art. 19.2, sin la letra f). El ejemplo del Manual lo confirma: 17.240 − 3.600 = 13.640._

```catala-metadata
declaration scope EmploymentIncomeReduction2024:
  input gross_employment_income content money
  input irregular_work_reduction content money
  input expenses_excluding_other_expenses content money
  input non_employment_income_excluding_exempt content money
  internal income_computed_after_art_18_2 content money
  internal net_employment_income_for_reduction content money
  internal income_limits_met content boolean
  internal bracket_reduction content money
  output employment_income_reduction content money
```

```catala
scope EmploymentIncomeReduction2024:
  # Art. 20, párrafo final: a estos efectos, rendimiento íntegro minorado en los
  # gastos de las letras a), b), c), d) y e) del art. 19.2.
  label art_18_1_income_computed_employment_reduction
  definition income_computed_after_art_18_2 equals
    gross_employment_income - irregular_work_reduction

  # Art. 20, párrafo final: a estos efectos, el rendimiento íntegro es la cuantía del
  # art. 18.1, ya minorada en la reducción del art. 18.
  label net_employment_income_for_reduction_art_20
  definition net_employment_income_for_reduction equals
    income_computed_after_art_18_2 - expenses_excluding_other_expenses

  # Art. 20, primer párrafo: rendimientos netos del trabajo inferiores a 19.747,5
  # euros y ausencia de rentas distintas de las del trabajo, excluidas las
  # exentas, superiores a 6.500 euros.
  label income_limits_art_20
  definition income_limits_met equals
    net_employment_income_for_reduction < $19,747.50
    and non_employment_income_excluding_exempt <= $6,500

  label reduction_bracket_a_art_20
  definition bracket_reduction equals
    if net_employment_income_for_reduction <= $14,852 then $7,302
    else if net_employment_income_for_reduction <= $17,673.52 then
      $1.00 *
        ((decimal of $7,302)
          - ((decimal of (net_employment_income_for_reduction - $14,852)) * 1.75))
    else
      $1.00 *
        ((decimal of $2,364.34)
          - ((decimal of (net_employment_income_for_reduction - $17,673.52)) * 1.14))

  label employment_income_reduction_art_20
  definition employment_income_reduction equals
    if income_limits_met then bracket_reduction else $0
```

## 3. Rendimiento neto del trabajo (`NetEmploymentIncome`)

### Artículo 19. Rendimiento neto del trabajo (apartado 1) y artículo 20 (saldo no negativo).

1\. El rendimiento neto del trabajo será el resultado de disminuir el rendimiento íntegro en el importe de los gastos deducibles.

Como consecuencia de la aplicación de la reducción prevista en este artículo, el saldo resultante no podrá ser negativo.

_El saldo no negativo del art. 20 es una consecuencia de aplicar *esa* reducción: el módulo acota en cero únicamente cuando la reducción del art. 20 es mayor que cero, para no alterar un rendimiento neto del art. 19.1 negativo en un supuesto en el que la reducción no llega a aplicarse._

```catala-metadata
declaration scope NetEmploymentIncome2024:
  input gross_employment_income content money
  input irregular_work_reduction content money
  input deductible_employment_expenses content money
  input employment_income_reduction content money
  internal income_computed_after_art_18_2 content money
  internal net_employment_income_before_reduction content money
  internal reduction_applied content boolean
  output net_employment_income content money
```

```catala
scope NetEmploymentIncome2024:
  # Art. 18.1 LIRPF: la reducción del art. 18.2 se descuenta del rendimiento íntegro
  # y la cuantía resultante es la que se minora en los gastos del art. 19.
  label art_18_1_income_computed_net
  definition income_computed_after_art_18_2 equals
    gross_employment_income - irregular_work_reduction

  # Art. 19.1 LIRPF: rendimiento íntegro computable menos gastos deducibles.
  label net_employment_income_before_reduction_art_19_1
  definition net_employment_income_before_reduction equals
    income_computed_after_art_18_2 - deductible_employment_expenses

  definition reduction_applied equals employment_income_reduction > $0

  # Art. 20, último párrafo: como consecuencia de la reducción, el saldo no
  # puede ser negativo.
  label net_employment_income_not_negative_art_20
  definition net_employment_income equals
    if reduction_applied then
      Money.max of $0, (net_employment_income_before_reduction - employment_income_reduction)
    else net_employment_income_before_reduction
```
