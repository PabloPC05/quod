> Using Iva_prorrata_general

# Tests (Oracle) — W4-IVA-09 Regla de prorrata: aplicación, clases y prorrata general

Escenarios independientes de los arts. 102, 103 y 104 LIVA, calculados a mano desde el texto
fijado y la `catala-metadata` congelada (huella
`7e9bbd2edd0748a5c0ad3f3752f5a7c83cd85d94c5f71fcd1afd8251426a11c1`). Este fichero prueba el
contrato de los cuatro `scopes` con lo que la ley manda, no con la implementación del Coder: si
un caso falla, el hallazgo es del módulo o de la spec y se escala con el cierre JSON.

## 1. Texto legal de referencia

`sources/liva_37_1992/2026/BOE-A-1992-28740.md`, líneas 4339–4348 (norma `BOE-A-1992-28740`,
commit `0867881142a53c353d9a33b19995bfa3eec1d349`):

```text
###### Artículo 102. Regla de prorrata.

Uno. La regla de prorrata será de aplicación cuando el sujeto pasivo, en el ejercicio de su actividad empresarial o profesional, efectúe conjuntamente entregas de bienes o prestaciones de servicios que originen el derecho a la deducción y otras operaciones de análoga naturaleza que no habiliten para el ejercicio del citado derecho.

Dos. No obstante lo dispuesto en el apartado anterior, los sujetos pasivos podrán deducir íntegramente las cuotas soportadas en las adquisiciones o importaciones de bienes o en las prestaciones de servicios en la medida en que se destinen a la realización de los autoconsumos a que se refiere el artículo 9, número 1.º, letra c), que tengan por objeto bienes constitutivos de las existencias y de los autoconsumos comprendidos en la letra d) del mismo artículo y número de esta Ley.
```

Las notas de consolidación del BOE que siguen a ese artículo se omiten aquí: reproducirlas exige
copiar su marca `<small>` y este fichero no es un módulo, de modo que la cita se limita al texto
operativo.

`sources/liva_37_1992/2026/BOE-A-1992-28740.md`, líneas 4349–4362:

```text
###### Artículo 103. Clases de prorrata y criterios de aplicación.

Uno. La regla de prorrata tendrá dos modalidades de aplicación: general y especial.

La regla de prorrata general se aplicará cuando no se den las circunstancias indicadas en el apartado siguiente.

Dos. La regla de prorrata especial será aplicable en los siguientes supuestos:

1.º Cuando los sujetos pasivos opten por la aplicación de dicha regla en los plazos y forma que se determinen reglamentariamente.

2.º Cuando el montante total de las cuotas deducibles en un año natural por aplicación de la regla de prorrata general exceda en un 10 por ciento o más del que resultaría por aplicación de la regla de prorrata especial.
```

`sources/liva_37_1992/2026/BOE-A-1992-28740.md`, líneas 4363–4428, los apartados que este
ticket modela (uno, dos con los dos términos de la fracción, tres, cuatro y el párrafo final de
redondeo del apartado dos):

```text
Uno. En los casos de aplicación de la regla de prorrata general, sólo será deducible el impuesto soportado en cada período de liquidación en el porcentaje que resulte de lo dispuesto en el apartado dos siguiente.

Para la aplicación de lo dispuesto en el párrafo anterior no se computarán en el impuesto soportado las cuotas que no sean deducibles en virtud de lo dispuesto en los artículos 95 y 96 de esta Ley.

Dos. El porcentaje de deducción a que se refiere el apartado anterior se determinará multiplicando por 100 el resultante de una fracción en la que figuren:

1.º En el numerador, el importe total, determinado para cada año natural, de las entregas de bienes y prestaciones de servicios que originen el derecho a la deducción, realizadas por el sujeto pasivo en el desarrollo de su actividad empresarial o profesional o, en su caso, en el sector diferenciado que corresponda.

2.º En el denominador, el importe total, determinado para el mismo período de tiempo, de las entregas de bienes y prestaciones de servicios realizadas por el sujeto pasivo en el desarrollo de su actividad empresarial o profesional o, en su caso, en el sector diferenciado que corresponda, incluidas aquellas que no originen el derecho a deducir.

La prorrata de deducción resultante de la aplicación de los criterios anteriores se redondeará en la unidad superior.

Tres. Para la determinación del porcentaje de deducción no se computarán en ninguno de los términos de la relación:

1.º Las operaciones realizadas desde establecimientos permanentes situados fuera del territorio de aplicación del Impuesto.

2.º Las cuotas del Impuesto sobre el Valor Añadido que hayan gravado directamente las operaciones a que se refiere el apartado anterior.

3.º El importe de las entregas y exportaciones de los bienes de inversión que el sujeto pasivo haya utilizado en su actividad empresarial o profesional.

4.º El importe de las operaciones inmobiliarias o financieras que no constituyan actividad empresarial o profesional habitual del sujeto pasivo.

En todo caso se reputará actividad empresarial o profesional habitual del sujeto pasivo la de arrendamiento.

Tendrán la consideración de operaciones financieras a estos efectos las descritas en el artículo 20, apartado uno, número 18.º de esta Ley, incluidas las que no gocen de exención.

5.º Las operaciones no sujetas al impuesto según lo dispuesto en el artículo 7 de esta Ley.

6.º Las operaciones a que se refiere el artículo 9, número 1.º, letra d) de esta Ley.

Cuatro. A los efectos del cálculo de la prorrata, se entenderá por importe total de las operaciones la suma de las contraprestaciones correspondientes a las mismas, determinadas según lo establecido en los artículos 78 y 79 de esta Ley, incluso respecto de las operaciones exentas o no sujetas al impuesto.

A efectos de lo dispuesto en el párrafo anterior, en aquellas operaciones en las que la contraprestación fuese inferior a la base imponible del Impuesto sobre el Valor Añadido deberá computarse el importe de esta última en lugar de aquélla.
```

## 2. Reglas que se deducen del texto (y de los ADR que las cierran)

1. **Art. 102.uno — cuándo procede la prorrata.** «Cuando … efectúe **conjuntamente** entregas de
   bienes o prestaciones de servicios que originen el derecho a la deducción **y otras** operaciones
   … que no habiliten para el ejercicio del citado derecho». Es una conjunción, no una disyunción:
   `prorrata_rule_applies` es verdadero solo con los dos hechos a la vez, y con una sola de las dos
   clases de operaciones no hay prorrata (deducción íntegra o nada que deducir, según el caso).
2. **Art. 102.dos — deducción íntegra de los autoconsumos.** «No obstante lo dispuesto en el
   apartado anterior, los sujetos pasivos podrán deducir íntegramente las cuotas soportadas … en la
   medida en que se destinen a la realización de los autoconsumos a que se refiere el artículo 9,
   número 1.º, letra c), que tengan por objeto bienes constitutivos de las existencias y de los
   autoconsumos comprendidos en la letra d)». Es un hecho que entra del llamador, que ya calificó el
   autoconsumo; cuando es verdadero, la deducción es íntegra. Los escenarios afirman
   `full_deduction_applies = true` solo en combinación con la prorrata procedente, porque el texto no
   dice si el apartado dos actúa también cuando el apartado uno no se cumple (duda abierta en §6).
3. **Art. 103 — las dos modalidades.** `Uno`: general «cuando no se den las circunstancias indicadas
   en el apartado siguiente». `Dos`, dos supuestos **alternativos** de especial: la **opción** del
   sujeto pasivo (1.º) y el **exceso** de la general sobre la especial «en un 10 por ciento o más»
   (2.º). Por eso las dos salidas del scope son independientes: `general_exceeds_special_by_ten_percent_or_more`
   informa del segundo supuesto y `special_prorrata_applies` de la disyunción de ambos.
4. **Art. 103.dos.2.º — el 10 por ciento.** «Exceda en un 10 por ciento **o más**»: el valor exacto
   del 10 por ciento ya obliga a la prorrata especial. La comparación se hace en `decimal` (ADR 003
   §3.a) para no desplazar el umbral un céntimo: con la especial en $1,000.00 el disparo está en
   $1,100.00 y el punto anterior, $1,099.99, excede en 9,999 por ciento y no llega.
5. **Art. 104.dos — la fracción.** Numerador: el importe total de las operaciones «que originen el
   derecho a la deducción». Denominador: el total «incluidas aquellas que no originen el derecho a
   deducir». Al multiplicador por 100 le sigue el párrafo final: «se redondeará en la unidad
   superior», y el ADR 014 §2 fija que el redondeo es del **porcentaje entero** (un 63,00 por ciento
   se queda en 63 y un 63,001 en 64), no de la fracción.
6. **Art. 104.cuatro — la base imponible sustituye a la contraprestación.** Cuando la contraprestación
   es inferior a la base imponible se computa esta última; el scope recibe **un ajuste por término**
   (ADR 014 §6), de modo que el ajuste del numerador se suma al numerador y el del denominador al
   denominador.
7. **Art. 104.tres — las seis clases que no se computan.** «No se computarán en ninguno de los
   términos de la relación»: entran como un único agregado y el ADR 014 §6 decide que **se resta del
   denominador y no del numerador**, porque son operaciones que tampoco originan derecho.
8. **Denominador nulo.** El art. 104.dos no prevé una prorrata sin operaciones y el ADR 014 §6 fija
   `Absent` en `deduction_percentage` (con `deduction_percentage_defined = false`) antes que inventar
   un cero por ciento: un tipo cero es una afirmación sobre el gravamen que la ley no hace (ADR 003
   §3.e.4, divergencia D-5). El mismo criterio cubre el denominador que la resta del apartado tres
   deja en cero.
9. **Art. 104.uno — la cuota deducible.** «Sólo será deducible el impuesto soportado en cada período
   de liquidación **en el porcentaje** que resulte de lo dispuesto en el apartado dos», y el segundo
   párrafo aparta del impuesto soportado «las cuotas que no sean deducibles en virtud de lo dispuesto
   en los artículos 95 y 96». La cadena va en `decimal` y se convierte a `money` una sola vez (ADR
   003 §3.c.1 y §3.d, mitad al alza), con suelo `$0` (ADR 003 §4.1).

### 2.1 Los `internal` no son aseverables

La spec congelada declara cinco `internal` (`numerator_amount`, `denominator_amount`,
`prorrata_fraction`, `deducible_quotas_amount` y `deduction_share`). Un test de Catala no puede
definir ni aseverar un `internal` de un subscope, así que el numerador, el denominador y la fracción
se prueban **por la salida**: cada escenario elige agregados cuyo cociente distingue la lectura
correcta de las vecinas (§4). Lo mismo vale para el importe deducible del art. 104.uno, que se prueba
por `deductible_amount`.

## 3. Scope `IvaProrrataApplicability` — art. 102

### 3.1 Los dos hechos concurren: la prorrata procede

Actividad mixta del art. 102.uno, sin autoconsumos del apartado dos → prorrata sí, deducción íntegra no.

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_102_Mixed_Activity_Prorrata_Applies:
  output result scope Iva_prorrata_general.IvaProrrataApplicability

scope Test_Oracle_IVA_W4IVA09_102_Mixed_Activity_Prorrata_Applies:
  # Art. 102.uno: entregas que originan el derecho Y otras que no lo habilitan, "conjuntamente".
  definition result.carries_out_operations_granting_deduction equals true
  definition result.carries_out_operations_not_granting_deduction equals true
  definition result.operation_is_self_consumption_of_stocks_or_under_article_9_one_d equals false
  assertion result.prorrata_rule_applies = true
  assertion result.full_deduction_applies = false
```

### 3.2 Una sola clase de operaciones: no hay prorrata

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_102_Only_Granting_No_Prorrata:
  output result scope Iva_prorrata_general.IvaProrrataApplicability

scope Test_Oracle_IVA_W4IVA09_102_Only_Granting_No_Prorrata:
  # Solo operaciones que originan el derecho: falta el segundo término de la conjunción del art.
  # 102.uno. Sin prorrata hay deducción íntegra de lo soportado, no un reparto.
  definition result.carries_out_operations_granting_deduction equals true
  definition result.carries_out_operations_not_granting_deduction equals false
  definition result.operation_is_self_consumption_of_stocks_or_under_article_9_one_d equals false
  assertion result.prorrata_rule_applies = false
  assertion result.full_deduction_applies = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_102_Only_Not_Granting_No_Prorrata:
  output result scope Iva_prorrata_general.IvaProrrataApplicability

scope Test_Oracle_IVA_W4IVA09_102_Only_Not_Granting_No_Prorrata:
  # El espejo del caso anterior: solo operaciones que no habilitan la deducción. No hay nada que
  # prorratear y el art. 102.uno tampoco se cumple.
  definition result.carries_out_operations_granting_deduction equals false
  definition result.carries_out_operations_not_granting_deduction equals true
  definition result.operation_is_self_consumption_of_stocks_or_under_article_9_one_d equals false
  assertion result.prorrata_rule_applies = false
  assertion result.full_deduction_applies = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_102_No_Operations_At_All:
  output result scope Iva_prorrata_general.IvaProrrataApplicability

scope Test_Oracle_IVA_W4IVA09_102_No_Operations_At_All:
  # Ni una clase ni la otra: el supuesto de hecho del art. 102.uno está vacío.
  definition result.carries_out_operations_granting_deduction equals false
  definition result.carries_out_operations_not_granting_deduction equals false
  definition result.operation_is_self_consumption_of_stocks_or_under_article_9_one_d equals false
  assertion result.prorrata_rule_applies = false
  assertion result.full_deduction_applies = false
```

### 3.3 El apartado dos: deducción íntegra de los autoconsumos

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_102_Self_Consumption_Full_Deduction:
  output result scope Iva_prorrata_general.IvaProrrataApplicability

scope Test_Oracle_IVA_W4IVA09_102_Self_Consumption_Full_Deduction:
  # Art. 102.dos: autoconsumo de existencias o del art. 9.1.º d) → deducción íntegra "no obstante
  # lo dispuesto en el apartado anterior", que aquí sí se cumple (las dos clases concurren).
  definition result.carries_out_operations_granting_deduction equals true
  definition result.carries_out_operations_not_granting_deduction equals true
  definition result.operation_is_self_consumption_of_stocks_or_under_article_9_one_d equals true
  assertion result.prorrata_rule_applies = true
  assertion result.full_deduction_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_102_Self_Consumption_Without_Mixed_Activity:
  output result scope Iva_prorrata_general.IvaProrrataApplicability

scope Test_Oracle_IVA_W4IVA09_102_Self_Consumption_Without_Mixed_Activity:
  # Autoconsumo del art. 9.1.º d) sin la actividad mixta del art. 102.uno. Aquí solo se afirma lo
  # que el texto no discute —que no hay regla de prorrata—: si el apartado dos actúa también sin el
  # apartado uno es la duda D-1 de §6 y no se inventa un valor esperado.
  definition result.carries_out_operations_granting_deduction equals false
  definition result.carries_out_operations_not_granting_deduction equals false
  definition result.operation_is_self_consumption_of_stocks_or_under_article_9_one_d equals true
  assertion result.prorrata_rule_applies = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_102_Self_Consumption_Only_Granting:
  output result scope Iva_prorrata_general.IvaProrrataApplicability

scope Test_Oracle_IVA_W4IVA09_102_Self_Consumption_Only_Granting:
  # El mismo borde por el otro lado: autoconsumo con actividad que solo origina derecho a deducir.
  definition result.carries_out_operations_granting_deduction equals true
  definition result.carries_out_operations_not_granting_deduction equals false
  definition result.operation_is_self_consumption_of_stocks_or_under_article_9_one_d equals true
  assertion result.prorrata_rule_applies = false
```

## 4. Scope `IvaProrrataClass` — art. 103

### 4.1 Frontera del 10 por ciento: el valor exacto ya obliga a la especial

Con la prorrata especial en $1,000.00, el 10 por ciento del art. 103.dos.2.º son $100.00, así que la
frontera está en $1,100.00: el exceso se mide sobre el montante de la **especial**
(100,00 × 1,000,00 ÷ 100 = 100,00).

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_103_Ten_Percent_Exact:
  output result scope Iva_prorrata_general.IvaProrrataClass

scope Test_Oracle_IVA_W4IVA09_103_Ten_Percent_Exact:
  # u exacto del umbral: 1.000,00 = 1.000,00 × 110 % → exceso del 10,00 por ciento, y el texto dice
  # "un 10 por ciento o más", así que la prorrata especial es obligatoria.
  definition result.taxpayer_opts_for_special_prorrata equals false
  definition result.general_prorrata_deduction_total equals $1,100.00
  definition result.special_prorrata_deduction_total equals $1,000.00
  assertion result.general_exceeds_special_by_ten_percent_or_more = true
  assertion result.special_prorrata_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_103_Ten_Percent_Minus_One_Cent:
  output result scope Iva_prorrata_general.IvaProrrataClass

scope Test_Oracle_IVA_W4IVA09_103_Ten_Percent_Minus_One_Cent:
  # u − 0,01: 1.099,99 ÷ 1.000,00 = 109,999 %, exceso de 9,999 por ciento, que no llega al 10.
  # Con un redondeo intermedio a céntimos este caso se perdería; se compara en decimal (ADR 003 §3.a).
  definition result.taxpayer_opts_for_special_prorrata equals false
  definition result.general_prorrata_deduction_total equals $1,099.99
  definition result.special_prorrata_deduction_total equals $1,000.00
  assertion result.general_exceeds_special_by_ten_percent_or_more = false
  assertion result.special_prorrata_applies = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_103_Ten_Percent_Plus_One_Cent:
  output result scope Iva_prorrata_general.IvaProrrataClass

scope Test_Oracle_IVA_W4IVA09_103_Ten_Percent_Plus_One_Cent:
  # u + 0,01: 1.100,01 = 110,001 % de 1.000,00 → el exceso supera el 10 por ciento.
  definition result.taxpayer_opts_for_special_prorrata equals false
  definition result.general_prorrata_deduction_total equals $1,100.01
  definition result.special_prorrata_deduction_total equals $1,000.00
  assertion result.general_exceeds_special_by_ten_percent_or_more = true
  assertion result.special_prorrata_applies = true
```

### 4.2 El resto del recorrido del umbral

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_103_Hundred_Percent_Excess:
  output result scope Iva_prorrata_general.IvaProrrataClass

scope Test_Oracle_IVA_W4IVA09_103_Hundred_Percent_Excess:
  # Exceso del 100 por ciento: 2.000,00 frente a 1.000,00. El umbral del 100 % del backlog en su
  # lectura de este apartado: el doble del montante de la especial.
  definition result.taxpayer_opts_for_special_prorrata equals false
  definition result.general_prorrata_deduction_total equals $2,000.00
  definition result.special_prorrata_deduction_total equals $1,000.00
  assertion result.general_exceeds_special_by_ten_percent_or_more = true
  assertion result.special_prorrata_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_103_Equal_Totals:
  output result scope Iva_prorrata_general.IvaProrrataClass

scope Test_Oracle_IVA_W4IVA09_103_Equal_Totals:
  # Exceso del 0 por ciento: las dos reglas dan el mismo montante, de modo que la general no
  # "excede en un 10 por ciento o más" y rige la general del art. 103.uno.
  definition result.taxpayer_opts_for_special_prorrata equals false
  definition result.general_prorrata_deduction_total equals $1,000.00
  definition result.special_prorrata_deduction_total equals $1,000.00
  assertion result.general_exceeds_special_by_ten_percent_or_more = false
  assertion result.special_prorrata_applies = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_103_General_Below_Special:
  output result scope Iva_prorrata_general.IvaProrrataClass

scope Test_Oracle_IVA_W4IVA09_103_General_Below_Special:
  # La general da menos que la especial: no hay exceso que medir y el sujeto pasivo no optó.
  definition result.taxpayer_opts_for_special_prorrata equals false
  definition result.general_prorrata_deduction_total equals $900.00
  definition result.special_prorrata_deduction_total equals $1,000.00
  assertion result.general_exceeds_special_by_ten_percent_or_more = false
  assertion result.special_prorrata_applies = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_103_Special_Total_Zero:
  output result scope Iva_prorrata_general.IvaProrrataClass

scope Test_Oracle_IVA_W4IVA09_103_Special_Total_Zero:
  # La especial no da nada y la general, un céntimo: cualquier importe positivo supera en un 10 por
  # ciento o más a cero, así que el art. 103.dos.2.º se cumple. Se declara el cero en el importe
  # (clase zero_divisor) para fijar además que el reparto no divide por él.
  definition result.taxpayer_opts_for_special_prorrata equals false
  definition result.general_prorrata_deduction_total equals $0.01
  definition result.special_prorrata_deduction_total equals $0
  assertion result.general_exceeds_special_by_ten_percent_or_more = true
  assertion result.special_prorrata_applies = true
```

### 4.3 La opción del sujeto pasivo (art. 103.dos.1.º)

Es un supuesto autónomo del exceso: la especial se aplica por la sola opción, y las dos salidas del
scope quedan desacopladas.

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_103_Option_Without_Excess:
  output result scope Iva_prorrata_general.IvaProrrataClass

scope Test_Oracle_IVA_W4IVA09_103_Option_Without_Excess:
  # Opción del art. 103.dos.1.º con la general por debajo de la especial: especial sí (por opción),
  # exceso no. Si el módulo derivara el exceso de la opción —o al revés— este caso lo delata.
  definition result.taxpayer_opts_for_special_prorrata equals true
  definition result.general_prorrata_deduction_total equals $900.00
  definition result.special_prorrata_deduction_total equals $1,000.00
  assertion result.general_exceeds_special_by_ten_percent_or_more = false
  assertion result.special_prorrata_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_103_Option_With_Excess:
  output result scope Iva_prorrata_general.IvaProrrataClass

scope Test_Oracle_IVA_W4IVA09_103_Option_With_Excess:
  # Las dos circunstancias del art. 103.dos a la vez: la opción y el exceso del 10 por ciento
  # exacto. La consecuencia es la misma (especial) y el módulo no debe caer en un conflicto.
  definition result.taxpayer_opts_for_special_prorrata equals true
  definition result.general_prorrata_deduction_total equals $1,100.00
  definition result.special_prorrata_deduction_total equals $1,000.00
  assertion result.general_exceeds_special_by_ten_percent_or_more = true
  assertion result.special_prorrata_applies = true
```

## 5. Scope `IvaGeneralProrrataPercentage` — art. 104.dos, 104.tres y 104.cuatro

La fracción que el scope compone, con las dos decisiones del ADR 014 §6:

- numerador = `operations_granting_deduction_amount` + `consideration_to_taxable_base_adjustment_granting` −
  `operations_not_computable_granting_amount`
- denominador = los cuatro agregados originales − `operations_not_computable_amount`
- porcentaje = techo de 100 × numerador ÷ denominador, y `Absent` si el denominador es cero.

Cada caso elige agregados cuyo cociente distingue esa lectura de sus vecinas: si el módulo sumara el
ajuste del apartado cuatro al término equivocado, o dejara en el numerador una operación excluida,
el porcentaje esperado cambia y el caso falla.

### 5.1 Denominador nulo — clase `zero_divisor`

Sin ninguna operación, el cociente del art. 104.dos no existe. El texto no manda una prorrata del
cero por ciento y el ADR 014 §6 publica `Absent`.

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Zero_Denominator_Absent:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Oracle_IVA_W4IVA09_104_Zero_Denominator_Absent:
  # Numerador y denominador nulos: 100 × 0 ÷ 0 no existe → Absent y defined = false (ADR 014 §6,
  # ADR 003 §3.e.4). Se declaran el cero de los dos agregados y el del importe no computable para
  # fijar que ningún divisor llega a la división sin blindar.
  definition result.operations_granting_deduction_amount equals $0
  definition result.operations_not_granting_deduction_amount equals $0
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $0
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage = Absent
  assertion result.deduction_percentage_defined = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Zero_Denominator_After_Article_104_Three:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Oracle_IVA_W4IVA09_104_Zero_Denominator_After_Article_104_Three:
  # El apartado tres deja el denominador en cero: 900,00 + 100,00 − 1.000,00 = 0. El cociente sigue
  # sin existir aunque haya operaciones, porque "no se computan en ninguno de los términos".
  definition result.operations_granting_deduction_amount equals $900.00
  definition result.operations_not_granting_deduction_amount equals $100.00
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $1,000.00
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage = Absent
  assertion result.deduction_percentage_defined = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Denominator_One_Cent:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Oracle_IVA_W4IVA09_104_Denominator_One_Cent:
  # El denominador más pequeño posible: 0,01 ÷ 0,01 = 100 por ciento. Un céntimo de operaciones que
  # originan el derecho y nada más: no hay cero que blindar y el porcentaje vuelve a definirse.
  definition result.operations_granting_deduction_amount equals $0.01
  definition result.operations_not_granting_deduction_amount equals $0
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $0
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage = Present content 100
  assertion result.deduction_percentage_defined = true
```

### 5.2 Frontera del 0 por ciento

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Zero_Percent_Exact:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Oracle_IVA_W4IVA09_104_Zero_Percent_Exact:
  # u = 0 %: hay operaciones (denominador 1.000,00) pero ninguna origina el derecho, así que
  # 100 × 0 ÷ 1.000,00 = 0. El cero por ciento es una respuesta legal, no un cociente inexistente:
  # por eso aquí el porcentaje sí está definido.
  definition result.operations_granting_deduction_amount equals $0
  definition result.operations_not_granting_deduction_amount equals $1,000.00
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $0
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage = Present content 0
  assertion result.deduction_percentage_defined = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Zero_Percent_Plus_One_Cent:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Oracle_IVA_W4IVA09_104_Zero_Percent_Plus_One_Cent:
  # u + 0,01 en el numerador: 100 × 0,01 ÷ 1.000,00 = 0,001 por ciento, que redondeado en la unidad
  # superior es 1. El punto simétrico por abajo no existe: un porcentaje negativo no es una prorrata.
  definition result.operations_granting_deduction_amount equals $0.01
  definition result.operations_not_granting_deduction_amount equals $999.99
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $0
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage = Present content 1
  assertion result.deduction_percentage_defined = true
```

### 5.3 Frontera del 100 por ciento

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Hundred_Percent_Exact:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Oracle_IVA_W4IVA09_104_Hundred_Percent_Exact:
  # u = 100 %: todas las operaciones del período originan el derecho a deducir →
  # 100 × 1.000,00 ÷ 1.000,00 = 100.
  definition result.operations_granting_deduction_amount equals $1,000.00
  definition result.operations_not_granting_deduction_amount equals $0
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $0
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage = Present content 100
  assertion result.deduction_percentage_defined = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Hundred_Percent_Minus_One_Cent:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Oracle_IVA_W4IVA09_104_Hundred_Percent_Minus_One_Cent:
  # u − 0,01: 100 × 999,99 ÷ 1.000,00 = 99,999 por ciento; el techo en la unidad superior lo deja
  # en 100. Es la prueba de que el redondeo es hacia arriba y no al entero más próximo.
  definition result.operations_granting_deduction_amount equals $999.99
  definition result.operations_not_granting_deduction_amount equals $0.01
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $0
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage = Present content 100
  assertion result.deduction_percentage_defined = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Hundred_Percent_Plus_One_Cent:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Oracle_IVA_W4IVA09_104_Hundred_Percent_Plus_One_Cent:
  # u + 0,01 sobre el importe del numerador: 1.000,01 ÷ 1.000,01 vuelve a ser el 100 por ciento.
  # El exceso sobre el 100 por ciento no se alcanza con agregados no negativos (duda D-2 de §6).
  definition result.operations_granting_deduction_amount equals $1,000.01
  definition result.operations_not_granting_deduction_amount equals $0
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $0
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage = Present content 100
  assertion result.deduction_percentage_defined = true
```

### 5.4 El redondeo en la unidad superior, en un entero exacto y en el céntimo siguiente

El ADR 014 §2.4 exige fijar el techo en la frontera de un entero: 63,00 se queda en 63 y 63,001 sube
a 64, porque `integer of` trunca hacia cero y el techo se construye sumando uno solo cuando la
fracción no es exacta.

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Integer_Exact_Sixty_Three:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Oracle_IVA_W4IVA09_104_Integer_Exact_Sixty_Three:
  # 100 × 630,00 ÷ 1.000,00 = 63,00 exacto: el porcentaje es 63, no 64.
  definition result.operations_granting_deduction_amount equals $630.00
  definition result.operations_not_granting_deduction_amount equals $370.00
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $0
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage = Present content 63
  assertion result.deduction_percentage_defined = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Integer_Just_Above_Sixty_Three:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Oracle_IVA_W4IVA09_104_Integer_Just_Above_Sixty_Three:
  # 100 × 630,01 ÷ 1.000,00 = 63,001 por ciento: la fracción no es exacta, así que el techo la
  # lleva a 64. Aquí el redondeo por operación y el truncamiento a la fracción fallan los dos.
  definition result.operations_granting_deduction_amount equals $630.01
  definition result.operations_not_granting_deduction_amount equals $369.99
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $0
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage = Present content 64
  assertion result.deduction_percentage_defined = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Integer_Exact_Ninety_Nine:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Oracle_IVA_W4IVA09_104_Integer_Exact_Ninety_Nine:
  # 100 × 990,00 ÷ 1.000,00 = 99,00 exacto. Es el punto exacto inmediatamente inferior al 100 por
  # ciento observable en un entero: el techo no lo sube.
  definition result.operations_granting_deduction_amount equals $990.00
  definition result.operations_not_granting_deduction_amount equals $10.00
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $0
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage = Present content 99
  assertion result.deduction_percentage_defined = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Integer_Just_Above_Ninety_Nine:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Oracle_IVA_W4IVA09_104_Integer_Just_Above_Ninety_Nine:
  # 100 × 990,01 ÷ 1.000,00 = 99,001 por ciento → 100. El escalón entre 99 y 100 está en el entero,
  # no en el céntimo del 100 por ciento.
  definition result.operations_granting_deduction_amount equals $990.01
  definition result.operations_not_granting_deduction_amount equals $9.99
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $0
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage = Present content 100
  assertion result.deduction_percentage_defined = true
```

### 5.5 Art. 104.cuatro: la base imponible en el término que toca

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Adjustment_In_Numerator:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Oracle_IVA_W4IVA09_104_Adjustment_In_Numerator:
  # Contraprestación inferior a la base imponible en operaciones que originan el derecho: el
  # numerador sube 20,00 (980,00 + 20,00 = 1.000,00) y el denominador los sigue; 100 × 1.000,00 ÷
  # 1.000,00 = 100. Si el ajuste se sumara solo al denominador, saldría 98.
  definition result.operations_granting_deduction_amount equals $980.00
  definition result.operations_not_granting_deduction_amount equals $0
  definition result.consideration_to_taxable_base_adjustment_granting equals $20.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $0
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage = Present content 100
  assertion result.deduction_percentage_defined = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Adjustment_In_Denominator:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Oracle_IVA_W4IVA09_104_Adjustment_In_Denominator:
  # El ajuste del apartado cuatro sobre operaciones que NO originan derecho: denominador
  # 1.000,00 + 100,00 = 1.100,00; 100 × 1.000,00 ÷ 1.100,00 = 90,9090… → 91.
  definition result.operations_granting_deduction_amount equals $1,000.00
  definition result.operations_not_granting_deduction_amount equals $0
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $100.00
  definition result.operations_not_computable_amount equals $0
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage = Present content 91
  assertion result.deduction_percentage_defined = true
```

### 5.6 Art. 104.tres: se excluyen ambos términos con el desglose de origen

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Not_Computable_From_Denominator:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Oracle_IVA_W4IVA09_104_Not_Computable_From_Denominator:
  # Numerador 900,00 (el importe no computable no lo toca) y denominador
  # 900,00 + 200,00 − 100,00 = 1.000,00: 100 × 900,00 ÷ 1.000,00 = 90. Si el módulo restara el
  # importe no computable de los dos términos sería 100 × 800,00 ÷ 900,00 = 89, que es otro valor.
  definition result.operations_granting_deduction_amount equals $900.00
  definition result.operations_not_granting_deduction_amount equals $200.00
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $100.00
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage = Present content 90
  assertion result.deduction_percentage_defined = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Not_Computable_Neutralises_Excluded_Operations:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Oracle_IVA_W4IVA09_104_Not_Computable_Neutralises_Excluded_Operations:
  # Las operaciones excluidas por el apartado tres entran en el agregado de las que no originan
  # derecho y se restan después: 1.000,00 + 100,00 − 100,00 = 1.000,00 → 100. El total que la ley
  # no computa no puede bajar el porcentaje.
  definition result.operations_granting_deduction_amount equals $1,000.00
  definition result.operations_not_granting_deduction_amount equals $100.00
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $100.00
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage = Present content 100
  assertion result.deduction_percentage_defined = true
```


```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Not_Computable_From_Numerator:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Oracle_IVA_W4IVA09_104_Not_Computable_From_Numerator:
  # 1.000,00 con derecho − 200,00 no computables = 800,00; denominador 2.000,00 − 200,00
  # = 1.800,00; 100 × 800,00 ÷ 1.800,00 = 44,44… → 45. Sin excluirlo del numerador sería 56.
  definition result.operations_granting_deduction_amount equals $1,000.00
  definition result.operations_not_granting_deduction_amount equals $1,000.00
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $200.00
  definition result.operations_not_computable_granting_amount equals $200.00
  assertion result.deduction_percentage = Present content 45
  assertion result.deduction_percentage_defined = true
```

## 6. Scope `IvaProrrataDeductionAmount` — art. 104.uno

`deductible_amount` es el impuesto soportado, menos las cuotas no deducibles de los arts. 95 y 96,
por el porcentaje de prorrata; con suelo `$0` y un solo redondeo al céntimo (ADR 003 §3.c.1, §3.d y
§4.1).

### 6.1 Frontera del 0 y del 100 por ciento del porcentaje

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_One_Hundred_Percent_Deduction:
  output result scope Iva_prorrata_general.IvaProrrataDeductionAmount

scope Test_Oracle_IVA_W4IVA09_104_One_Hundred_Percent_Deduction:
  # u = 100 %: 1.000,00 × 100 ÷ 100 = 1.000,00, la deducción íntegra del impuesto soportado.
  definition result.supported_quotas_amount equals $1,000.00
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  definition result.deduction_percentage equals 100
  assertion result.deductible_amount = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Zero_Percent_Deduction:
  output result scope Iva_prorrata_general.IvaProrrataDeductionAmount

scope Test_Oracle_IVA_W4IVA09_104_Zero_Percent_Deduction:
  # u = 0 %: 1.000,00 × 0 ÷ 100 = 0,00. Un porcentaje nulo no deduplica las cuotas: las anula.
  definition result.supported_quotas_amount equals $1,000.00
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  definition result.deduction_percentage equals 0
  assertion result.deductible_amount = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Sixty_Three_Percent_Deduction:
  output result scope Iva_prorrata_general.IvaProrrataDeductionAmount

scope Test_Oracle_IVA_W4IVA09_104_Sixty_Three_Percent_Deduction:
  # El porcentaje que publica el art. 104.dos se aplica tal cual: 1.000,00 × 63 ÷ 100 = 630,00.
  definition result.supported_quotas_amount equals $1,000.00
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  definition result.deduction_percentage equals 63
  assertion result.deductible_amount = $630.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Sixty_Four_Percent_Deduction:
  output result scope Iva_prorrata_general.IvaProrrataDeductionAmount

scope Test_Oracle_IVA_W4IVA09_104_Sixty_Four_Percent_Deduction:
  # El porcentaje redondeado hacia arriba se aplica como entero: 1.000,00 × 64 ÷ 100 = 640,00,
  # diez euros más que con 63. Es lo que el art. 104.dos, párrafo final, manda.
  definition result.supported_quotas_amount equals $1,000.00
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  definition result.deduction_percentage equals 64
  assertion result.deductible_amount = $640.00
```

### 6.2 Las cuotas no deducibles de los arts. 95 y 96 quedan fuera del impuesto soportado

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Non_Deductible_Quotas_Excluded:
  output result scope Iva_prorrata_general.IvaProrrataDeductionAmount

scope Test_Oracle_IVA_W4IVA09_104_Non_Deductible_Quotas_Excluded:
  # Art. 104.uno, párrafo segundo: (1.000,00 − 400,00) × 50 ÷ 100 = 300,00. Si no se excluyeran,
  # saldría 500,00.
  definition result.supported_quotas_amount equals $1,000.00
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $400.00
  definition result.deduction_percentage equals 50
  assertion result.deductible_amount = $300.00
```

### 6.3 El redondeo único al céntimo, mitad al alza

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Rounding_Half_Up:
  output result scope Iva_prorrata_general.IvaProrrataDeductionAmount

scope Test_Oracle_IVA_W4IVA09_104_Rounding_Half_Up:
  # 999,99 × 33 ÷ 100 = 329,9967 → 330,00 con un solo redondeo al céntimo (ADR 003 §3.d). Redondear
  # dos veces, sobre el importe y sobre el porcentaje, daría otra cifra.
  definition result.supported_quotas_amount equals $999.99
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  definition result.deduction_percentage equals 33
  assertion result.deductible_amount = $330.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Rounding_Half_Cent_Up:
  output result scope Iva_prorrata_general.IvaProrrataDeductionAmount

scope Test_Oracle_IVA_W4IVA09_104_Rounding_Half_Cent_Up:
  # Medio céntimo exacto: 0,01 × 50 ÷ 100 = 0,005 → 0,01, mitad al alza (ADR 003 §3.d).
  definition result.supported_quotas_amount equals $0.01
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  definition result.deduction_percentage equals 50
  assertion result.deductible_amount = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Rounding_Just_Below_Half_Cent:
  output result scope Iva_prorrata_general.IvaProrrataDeductionAmount

scope Test_Oracle_IVA_W4IVA09_104_Rounding_Just_Below_Half_Cent:
  # El céntimo anterior al medio céntimo: 0,01 × 49 ÷ 100 = 0,0049 → 0,00. Con dos redondeos
  # intermedios el resultado también sería 0,00, pero el caso fija que el corte está en el medio.
  definition result.supported_quotas_amount equals $0.01
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  definition result.deduction_percentage equals 49
  assertion result.deductible_amount = $0.00
```

### 6.4 Suelo `$0`: clases `negative_money` y `zero_divisor`

La deducción es una minoración y el impuesto soportado que no existe no puede devolver un importe
negativo (ADR 003 §4.1). El importe negativo entra como literal y el suelo lo deja en cero.

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Negative_Supported_Quotas:
  output result scope Iva_prorrata_general.IvaProrrataDeductionAmount

scope Test_Oracle_IVA_W4IVA09_104_Negative_Supported_Quotas:
  # Impuesto soportado negativo (rectificación de cuotas): −1.000,00 × 50 ÷ 100 = −500,00 y el suelo
  # del ADR 003 §4.1 lo deja en 0,00. Un resultado negativo afirmaría una cuota a ingresar.
  definition result.supported_quotas_amount equals -$1,000.00
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  definition result.deduction_percentage equals 50
  assertion result.deductible_amount = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Non_Deductible_Above_Supported:
  output result scope Iva_prorrata_general.IvaProrrataDeductionAmount

scope Test_Oracle_IVA_W4IVA09_104_Non_Deductible_Above_Supported:
  # Las cuotas no deducibles de los arts. 95 y 96 superan al impuesto soportado (100,00 − 300,00 =
  # −200,00): el apartado uno no deja nada que deducir y el suelo lo publica como 0,00.
  definition result.supported_quotas_amount equals $100.00
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $300.00
  definition result.deduction_percentage equals 50
  assertion result.deductible_amount = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA09_104_Zero_Supported_Quotas:
  output result scope Iva_prorrata_general.IvaProrrataDeductionAmount

scope Test_Oracle_IVA_W4IVA09_104_Zero_Supported_Quotas:
  # Sin impuesto soportado en el período: 0,00 × 100 ÷ 100 = 0,00. El cero del divisor se declara
  # explícito para fijar que no hay reparto sobre una cuota inexistente.
  definition result.supported_quotas_amount equals $0
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0
  definition result.deduction_percentage equals 100
  assertion result.deductible_amount = $0.00
```

## 7. Cobertura de umbrales y clases de entrada

| Umbral del backlog | Artículo | Casos |
| :--- | :--- | :--- |
| 0 % | art. 104.dos (denominador nulo) y art. 104.uno (porcentaje nulo) | `104_Zero_Denominator_Absent`, `104_Zero_Denominator_After_Article_104_Three`, `104_Denominator_One_Cent`, `104_Zero_Percent_Exact`, `104_Zero_Percent_Plus_One_Cent`, `104_Zero_Percent_Deduction` |
| 10 % | art. 103.dos.2.º | `103_Ten_Percent_Exact`, `103_Ten_Percent_Minus_One_Cent`, `103_Ten_Percent_Plus_One_Cent`, `103_Equal_Totals`, `103_General_Below_Special`, `103_Special_Total_Zero`, `103_Option_With_Excess` |
| 100 % | art. 104.dos (todas las operaciones originan el derecho) | `104_Hundred_Percent_Exact`, `104_Hundred_Percent_Minus_One_Cent`, `104_Hundred_Percent_Plus_One_Cent`, `104_Integer_Exact_Sixty_Three`, `104_Integer_Just_Above_Sixty_Three`, `104_Integer_Exact_Ninety_Nine`, `104_Integer_Just_Above_Ninety_Nine`, `104_One_Hundred_Percent_Deduction` |

| Clase de entrada | Evidencia |
| :--- | :--- |
| `zero_divisor` | `definitions` a `$0` de `operations_not_granting_deduction_amount` y `operations_not_computable_amount` (los dos divisores que el ticket añade) y `$0`/`$0.00` de los cinco agregados de la fracción: `104_Zero_Denominator_Absent`, `104_Denominator_One_Cent`, `104_Hundred_Percent_Exact`, `104_Zero_Supported_Quotas`, `103_Special_Total_Zero` |
| `negative_money` | `-$1,000.00` en `supported_quotas_amount` de `104_Negative_Supported_Quotas` |

Los `internal` de la spec (`numerator_amount`, `denominator_amount`, `prorrata_fraction`,
`deducible_quotas_amount`, `deduction_share`) no se aseveran porque un test de Catala no puede
leerlos; su contenido se prueba por `deduction_percentage` y por `deductible_amount` en los casos de
§5 y §6.

## 8. Dudas que este fichero deja abiertas

- **D-1 — El apartado dos del art. 102 sin el apartado uno.** El texto dice «No obstante lo dispuesto
  en el apartado anterior», y no aclara si la deducción íntegra de los autoconsumos del art. 9.1.º c)
  y d) exige que haya actividad mixta. Los escenarios de §3.3 afirman `full_deduction_applies` solo
  cuando la prorrata procede; el valor en los otros tres cruces queda sin valor esperado.
- **D-2 — Techo del porcentaje.** El apartado tres resta el importe no computable del denominador y el
  texto no fija un límite superior: con agregados no negativos el porcentaje no pasa de 100, pero una
  resta del apartado tres mayor que el total de las operaciones que no originan derecho lo llevaría
  por encima del 100 por ciento. Ni el BOE ni la spec congelada dicen cuál es el resultado; no se
  inventa un valor esperado.
- **D-3 — El 0 por ciento frente al cociente inexistente.** El scope publica `Absent` con denominador
  nulo (§5.1) y `0` cuando hay operaciones y ninguna originan derecho (§5.2). Es la lectura del ADR
  014 §6 y del ADR 003 §3.e.4, y se prueba en los dos sentidos porque un módulo que devolviera `0`
  también en el primer caso pasaría un test escrito solo con el segundo.
