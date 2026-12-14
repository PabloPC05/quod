> Module Fiscal_types

# Tipos fiscales base de Quod

Única fuente de verdad para enumeraciones, estructuras, *scopes* y reglas transversales del sistema tributario español. Ningún otro módulo de `src/` puede volver a declarar un tipo o un cálculo que ya viva aquí (`AGENTS.md` §1.3).

Contenido congelado en la Oleada 0:

1. Período impositivo y devengo (`TaxPeriod`, arts. 12 y 13 LIRPF).
2. Edad cumplida a una fecha (`CompletedAge`, art. 61.3.ª LIRPF).
3. Territorio de residencia y regímenes fiscales (arts. 4.2, 4.3, 68.4 y DA 32.ª LIRPF).
4. Redondeos de `money` en Catala 1.3 (comportamiento comprobado, sin regla AEAT inventada).
5. Modalidad de tributación y grado de discapacidad.

Las decisiones de diseño y las ambigüedades legales detectadas están razonadas en `docs/ADR/001-territorio-fiscal.md`.

## 1. Período impositivo y devengo

Texto literal de la Ley 35/2006 (LIRPF) tal como figura en `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`.

### Artículo 12. Regla general.

1\. El período impositivo será el año natural.

2\. El Impuesto se devengará el 31 de diciembre de cada año, sin perjuicio de lo establecido en el artículo siguiente.

### Artículo 13. Período impositivo inferior al año natural.

1\. El período impositivo será inferior al año natural cuando se produzca el fallecimiento del contribuyente en un día distinto al 31 de diciembre.

2\. En tal supuesto el período impositivo terminará y se devengará el impuesto en la fecha del fallecimiento.

El art. 14 (imputación temporal) **no** se modela aquí: no altera ni la fecha de devengo ni la duración del período impositivo, solo la asignación de rentas a un período, que corresponde a los módulos de cada fuente de renta.

`TaxPeriod` fija la fecha de devengo y el período de cualquier liquidación. `deceased_on` es opcional porque el fallecimiento es eventual; el período se abre siempre el 1 de enero del ejercicio y solo puede **acortarse** por fallecimiento (art. 13.1), nunca alargarse. Contrato de uso: si `deceased_on` está presente, la fecha debe caer dentro de `tax_year`; una fecha fuera del ejercicio es un error de quien llama al *scope*, no un supuesto regulado por los arts. 12 y 13 (ver ADR 001 §6).

Esa precondición es **ejecutable**, no solo documental. `TaxPeriodPrecondition` la calcula sobre las entradas y `TaxPeriod` la exige con un `assertion`, que es el mecanismo que Catala 1.3.2 tiene para rechazar una entrada: un `assertion` que no se cumple es un error fatal (`AssertionFailed`) y aborta la evaluación en el intérprete y en los tres backends, con el texto de `#[error.message]`. Así, una fecha de fallecimiento fuera del ejercicio no devuelve un período impositivo imposible (devengo anterior al 1 de enero o posterior al 31 de diciembre) sino que se rechaza en el acto. El contrato se publica en un *scope* propio porque un `assertion` que falla no deja leer ninguna salida del *scope*: la única forma de fijar por pruebas las dos ramas de la frontera es consultar la precondición directamente.

```catala-metadata
declaration scope TaxPeriodPrecondition:
  input tax_year content integer
  input deceased_on content optional of date
  output deceased_on_within_tax_year content boolean

declaration scope TaxPeriod:
  input tax_year content integer
  input deceased_on content optional of date
  precondition scope TaxPeriodPrecondition
  internal year_end content date
  internal death_shortens_period content boolean
  output period_start content date
  output accrual_date content date
  output period_end content date
```

```catala
scope TaxPeriodPrecondition:
  # Arts. 12 y 13: el fallecimiento solo acorta el período impositivo si ocurre
  # dentro del año natural. `Absent` es un ejercicio sin fallecimiento y cumple
  # el contrato. No se compara con `period_start` ni con `year_end` porque lo
  # que el art. 13.1 presupone es el año del ejercicio, no un día concreto.
  definition deceased_on_within_tax_year equals
    match deceased_on with pattern
    -- Absent: true
    -- Present content death_date: (Date.get_year of death_date) = tax_year

scope TaxPeriod:
  definition precondition.tax_year equals tax_year
  definition precondition.deceased_on equals deceased_on

  # Precondición del *scope*, no regla de derecho: los arts. 12 y 13 no regulan
  # un fallecimiento fuera del ejercicio (ADR 001 §6), así que la entrada se
  # rechaza en lugar de producir un período que la ley no prevé.
  #[error.message = "TaxPeriod: deceased_on cae fuera de tax_year; los arts. 12 y 13 LIRPF no regulan ese supuesto (ADR 001 §6)"]
  assertion precondition.deceased_on_within_tax_year

  definition year_end equals Date.of_year_month_day of (tax_year, 12, 31)

  definition death_shortens_period equals
    match deceased_on with pattern
    -- Absent: false
    -- Present content death_date: death_date != year_end

  label calendar_year_rule_art_12_1
  definition period_start equals Date.of_year_month_day of (tax_year, 1, 1)

  label year_end_accrual_rule_art_12_2
  definition accrual_date equals year_end

  label death_accrual_rule_art_13_2
  exception year_end_accrual_rule_art_12_2
  definition accrual_date
  under condition death_shortens_period
  # La condición ya exige un fallecimiento registrado: la rama `Absent` es
  # inalcanzable y devuelve la fecha de la regla general para no inventar una
  # fecha de devengo que la ley no prevé.
  consequence equals
    match deceased_on with pattern
    -- Absent: year_end
    -- Present content death_date: death_date

  # Arts. 12 y 13.2: el período impositivo termina el mismo día en que se
  # devenga el Impuesto.
  definition period_end equals accrual_date
```

## 2. Edad cumplida a una fecha

El cálculo de la edad no depende de los arts. 12 y 13 sino de qué fecha se toma como referencia. El texto que obliga a tomar la fecha de devengo es el art. 61.3.ª LIRPF:

### Artículo 61. Normas comunes para la aplicación del mínimo del contribuyente y por descendientes, ascendientes y discapacidad.

3.ª La determinación de las circunstancias personales y familiares que deban tenerse en cuenta a efectos de lo establecido en los artículos 57, 58, 59 y 60 de esta Ley, se realizará atendiendo a la situación existente en la fecha de devengo del Impuesto.

`CompletedAge` recibe la fecha de referencia (normalmente `TaxPeriod.accrual_date`) y devuelve la edad cumplida: los años completos transcurridos desde el nacimiento, incrementándose el día del aniversario. El aniversario se calcula sobre el año de la fecha de referencia y se recorta al último día del mes cuando el día de nacimiento no existe en ese año (nacidos el 29 de febrero: el aniversario es el 28 de febrero en años no bisiestos). Esa convención coincide con `Date.is_old_enough_rounding_down` de la biblioteca estándar y con el cómputo civil de años; la ley no la regula expresamente (ver ADR 001).

```catala-metadata
declaration scope CompletedAge:
  input birth_date content date
  input reference_date content date
  internal reference_year content integer
  internal anniversary_day content integer
  internal birthday_reached content boolean
  output completed_age content integer
```

```catala
scope CompletedAge:
  definition reference_year equals Date.get_year of reference_date

  definition anniversary_day equals
    let birth_month equals Date.get_month of birth_date in
    let month_start equals Date.of_year_month_day of (reference_year, birth_month, 1) in
    let month_length equals Date.get_day of (Date.last_day_of_month of month_start) in
    Integer.min of (Date.get_day of birth_date), month_length

  definition birthday_reached equals
    let birth_month equals Date.get_month of birth_date in
    reference_date >= (Date.of_year_month_day of (reference_year, birth_month, anniversary_day))

  definition completed_age equals
    let elapsed_years equals reference_year - (Date.get_year of birth_date) in
    if birthday_reached then elapsed_years else elapsed_years - 1
```

## 3. Territorio de residencia

Texto literal de la Ley 35/2006 (LIRPF) que sostiene la separación de regímenes.

### Artículo 4. Ámbito de aplicación.

1\. El Impuesto sobre la Renta de las Personas Físicas se aplicará en todo el territorio español.

2\. Lo dispuesto en el apartado anterior se entenderá sin perjuicio de los regímenes tributarios forales de concierto y convenio económico en vigor, respectivamente, en los Territorios Históricos del País Vasco y en la Comunidad Foral de Navarra.

3\. En Canarias, Ceuta y Melilla se tendrán en cuenta las especialidades previstas en su normativa específica y en esta Ley.

### Artículo 68. Deducciones.

4\. Deducción por rentas obtenidas en Ceuta o Melilla.

1.º Contribuyentes residentes en Ceuta o Melilla.

a) Los contribuyentes que tengan su residencia habitual y efectiva en Ceuta o Melilla se deducirán el 60 por ciento de la parte de la suma de las cuotas íntegras estatal y autonómica que proporcionalmente corresponda a las rentas computadas para la determinación de las bases liquidables que hubieran sido obtenidas en Ceuta o Melilla.

### Disposición adicional trigésima segunda. Escala autonómica aplicable a los residentes en Ceuta y Melilla.

La escala autonómica aplicable a los contribuyentes que tengan su residencia habitual en Ceuta o Melilla será la prevista en el artículo 65 de esta Ley.

### Artículo 8. Contribuyentes.

1\. Son contribuyentes por este impuesto:

a) Las personas físicas que tengan su residencia habitual en territorio español.

b) Las personas físicas que tuviesen su residencia habitual en el extranjero por alguna de las circunstancias previstas en el artículo 10 de esta Ley.

2\. No perderán la condición de contribuyentes por este impuesto las personas físicas de nacionalidad española que acrediten su nueva residencia fiscal en un país o territorio considerado como paraíso fiscal. Esta regla se aplicará en el período impositivo en que se efectúe el cambio de residencia y durante los cuatro períodos impositivos siguientes.

### Artículo 65. Escala aplicable a los residentes en el extranjero.

En el caso de los contribuyentes que tuviesen su residencia habitual en el extranjero por concurrir alguna de las circunstancias a las que se refieren el apartado 2 del artículo 8 y el apartado 1 del artículo 10 de esta Ley, las escalas aplicables serán la establecida en el apartado 1 del artículo 63 y la siguiente:

El territorio se modela en cuatro capas, sin duplicar ningún valor:

- `CommonRegimeAutonomousCommunity`: las 15 comunidades autónomas de régimen común (las 17 menos el País Vasco y Navarra). Es el dominio de la escala y las deducciones autonómicas de las Oleadas 2A y 2B. Canarias pertenece aquí: sus especialidades fiscales (REF) son materia de otra norma, no un régimen foral (art. 4.3).
- `ForalTerritory`: los territorios con régimen foral del art. 4.2, separando el convenio económico navarro del concierto vasco, que se despliega por territorio histórico (`BasqueHistoricalTerritory`: Álava, Bizkaia, Gipuzkoa). Es el dominio de la Oleada 2C.
- `AutonomousCity`: Ceuta y Melilla, que no son comunidades autónomas, tienen escala autonómica propia por DA 32.ª y deducción por rentas obtenidas allí (art. 68.4).
- `AbroadRegime` (constructor sin contenido de `ResidenceTerritory`): contribuyentes con residencia habitual en el extranjero por los arts. 8.2 y 10.1, que no residen en ninguna comunidad ni ciudad autónoma y aplican la escala del art. 65 en lugar de una escala autonómica. La tabla del art. 65 se copiará literalmente en el módulo que la use (Oleada 1), no aquí.
- `ResidenceTerritory`: unión de las capas anteriores, para los *scopes* que necesitan un único dato de residencia (p. ej. el mapeo del Modelo 100) sin perder el régimen.

```catala-metadata
declaration enumeration CommonRegimeAutonomousCommunity:
  -- Andalusia
  -- Aragon
  -- Asturias
  -- BalearicIslands
  -- CanaryIslands
  -- Cantabria
  -- CastileAndLeon
  -- CastileLaMancha
  -- Catalonia
  -- Extremadura
  -- Galicia
  -- LaRioja
  -- Madrid
  -- Murcia
  -- ValencianCommunity

declaration enumeration BasqueHistoricalTerritory:
  -- Alava
  -- Bizkaia
  -- Gipuzkoa

declaration enumeration ForalTerritory:
  -- Navarre
  -- Basque content BasqueHistoricalTerritory

declaration enumeration AutonomousCity:
  -- Ceuta
  -- Melilla

declaration enumeration ResidenceTerritory:
  -- CommonRegime content CommonRegimeAutonomousCommunity
  -- ForalRegime content ForalTerritory
  -- CityRegime content AutonomousCity
  -- AbroadRegime
```

## 4. Redondeos de `money`

Comportamiento de `money` comprobado empíricamente en Catala 1.3.2 (`catala interpret` y los tests de `src/core/tests/test_fiscal_types.catala_en.md`, que lo dejan fijado para que un cambio de versión no pase inadvertido):

1. `money` es un importe en euros con exactamente dos decimales. Los literales `$` no admiten más de dos decimales: `$1.005` es un error de sintaxis. Para partir de un valor con más precisión hay que usar un `decimal` y multiplicar.
2. Toda operación aritmética cuyo resultado es `money` redondea a dos decimales **alejándose de cero** (mitad hacia arriba en valor absoluto), no al par: `$1 / 8 = $0.13`, `-$1 / 8 = -$0.13`, `$0.05 / 2 = $0.03`, `round of $2.5 = $3.00`.
3. El redondeo se aplica en **cada** operación, no al final de la cadena: `($10 * 0.1235) * 3 = $3.72` (1,235 € se redondea a 1,24 € antes de multiplicar por 3).
4. `Money.round_to_decimal`, `Money.round_by_excess`, `Money.round_by_default` y `Money.truncate` de la biblioteca estándar heredan el mismo criterio: `Money.round_to_decimal of $1.25, 1 = $1.30`.
5. `integer of` aplicado a un `money` redondea (`integer of $3.50 = 4`), mientras que aplicado a un `decimal` trunca hacia cero (`integer of 3.99 = 3`, `integer of -3.99 = -3`).

No hace falta ningún tipo ni *helper* propio de redondeo, y **no se modela ninguna regla de redondeo de la AEAT**: `sources/` no contiene ninguna regla de redondeo para los artículos cubiertos por este módulo ni por la Oleada 1, y `AGENTS.md` §1.1 prohíbe inventar texto legal. Si una norma futura fija un redondeo oficial (por ejemplo un truncamiento a euros o un redondeo de cuota), se añadirá aquí con su cita literal y su test de frontera.

## 5. Modalidad de tributación y grado de discapacidad

Se mantienen las dos enumeraciones de la Oleada 0. `None` no colisiona con nada en Catala 1.3.2: los tipos opcionales usan los constructores `Present`/`Absent` y no `None`, así que el nombre se conserva tal cual.

```catala-metadata
declaration enumeration FilingMode:
  -- Individual
  -- Joint

declaration enumeration DisabilityLevel:
  -- None
  -- Between33And65
  -- AtLeast65
```
