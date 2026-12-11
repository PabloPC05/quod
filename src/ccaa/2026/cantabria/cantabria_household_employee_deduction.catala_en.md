> Module Cantabria_household_employee_deduction
> Using Fiscal_types

# W2-CB-08 — Deducción por ayuda doméstica: cotización al Sistema Especial para Empleados de Hogar (art. 2.14)

La deducción de la cuota íntegra autonómica cántabra por las cotizaciones a la Seguridad Social
satisfechas por cuenta del empleador o empleadora de un empleado o empleada del hogar familiar. El
`scope` calcula y publica su importe; la aplicación a la cuota líquida autonómica y su suma con las
demás deducciones son del ticket de cierre de la comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (norma
`CCAA_CANTABRIA` del `sources/MANIFEST.json`, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), líneas 354 a 367, en la redacción del art. 2.Cuatro de
la Ley de Cantabria 5/2026, de 28 de abril, consolidada a 1 de mayo de 2026. Se omiten las notas
`<small>` de consolidación (historial de reformas), que no forman parte del texto articulado
(`sources/README.md`).

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **El derecho a la deducción son los tres supuestos del precepto, no datos del importe.** Los
   párrafos a) a c) y la afiliación en Cantabria al Sistema Especial son requisitos de derecho y se
   modelan con una regla general de `$0` y una sola `exception` encadenada con condición positiva,
   sin condición negativa en la regla general (`AGENTS.md` §1.2 y ADR 003 §4.3): un único supuesto
   de hecho —cualquiera de las tres letras, acreditado—, no tres supuestos alternativos declarados
   como hermanos sobre la misma definición, que podrían concurrir y provocar un `Conflict`.
2. **Los tres supuestos del precepto son disyuntivos y no se acumulan.** Basta uno: hijos menores de
   edad con rentas del trabajo o de actividades económicas de los dos miembros —o familia
   monoparental con rentas del progenitor—, edad igual o superior a setenta y cinco años, o persona
   del hogar con un grado de discapacidad igual o superior al 65 %. Nada se suma por cumplir dos o
   tres a la vez, y la deducción es única por cada persona empleada. El llamador entrega el hecho ya
   depurado en `requirements_met` (ADR 003 §4.2).
3. **El 20 % se compone en `decimal` y la conversión a `money` es única (ADR 003 §3.c.1 y §3.d.1).**
   `deduction_before_cap` es el 20 por 100 de la cotización en `decimal`; el tope de 300 euros y el
   reparto entre los cónyuges-empleadores se aplican en la misma cadena de `decimal` y solo el
   resultado final se convierte a `money`. El tope va en `decimal` y no con `Money.min` porque el
   reparto del párrafo segundo del Manual 2025 lo multiplica *después*: aplicarlo sobre `money`
   encadenaría dos redondeos sobre la misma magnitud, que es justo lo que el ADR 003 §3.d.1 prohíbe.
4. **El reparto se aplica sobre el importe ya acotado y la fracción se acota en `[0, 1]`.** El
   párrafo segundo del art. 2.14 permite «prorratear entre ellos el importe de la deducción» y el
   Manual 2025 concreta que, si ambos cónyuges son empleadores, «se prorrateará por mitades la suma
   de los pagos realizados por ambos y el límite de 300 euros anuales»: el tope es de la deducción y
   se reparte, no se reparte la base antes de acotar. La fracción llega del llamador —vale 1 cuando
   un solo cónyuge es empleador— y se acota en `[0, 1]` con `Decimal.max`/`Decimal.min` (ADR 003
   §3.e.2), de modo que un dato fuera de dominio no puede inflar ni invertir el signo del resultado.
5. **El resultado se acota en `$0` con `Decimal.max of 0.0` antes de la conversión única.** Una
   cotización negativa es un dato fuera de dominio del llamador y no puede producir una deducción
   negativa, porque toda deducción en cuota es una minoración (ADR 003 §4.1). El suelo se aplica a
   la cadena completa, después del reparto, para que cubra las dos vías —la cotización negativa y la
   fracción negativa— con una sola regla.

## Texto literal

### Artículo 2. Apartado 14.

14\. Deducción por ayuda doméstica.

El contribuyente podrá deducirse el 20 % del importe satisfecho en el período impositivo por cuenta del empleador o empleadora a la Seguridad Social correspondiente a la cotización anual de un empleado o empleada del hogar familiar, con un límite de 300 euros, siempre que sus funciones sean desempeñadas en el domicilio que constituya la vivienda habitual del empleador o empleadora, y que conste inscrita en la Tesorería General de la Seguridad Social la afiliación en Cantabria al Sistema Especial del Régimen General de la Seguridad Social de Empleados del Hogar, de la persona empleada.

En el caso de que se opte por declaración individual solo se podrán deducir por una persona empleada, pudiendo prorratearse entre ellos el importe de la deducción.

Para que sea de aplicación la deducción el contribuyente ha de encontrarse en alguno de los tres supuestos siguientes:

a) Que el contribuyente o, en su caso, su cónyuge o pareja inscrita en el Registro de Parejas de Hecho de la Comunidad Autónoma de Cantabria tengan uno o más hijos menores de edad y los dos perciban rentas del trabajo o rendimientos de actividades económicas, o bien sea una familia monoparental con uno o más hijos en la que el progenitor perciba rentas del trabajo o rendimientos de actividades económicas.

b) Que el contribuyente o, en su caso, su cónyuge o pareja inscrita en el Registro de parejas de hecho de la Comunidad Autónoma de Cantabria, sea de edad igual o superior a setenta y cinco años.

c) Que forme parte del hogar familiar una persona que tenga reconocido un grado de discapacidad física, psíquica o sensorial igual o superior al 65 % de acuerdo con el baremo a que se refiere el artículo 367 del texto refundido de la Ley General de la Seguridad Social, aprobado por Real Decreto Legislativo 8/2015, de 30 de octubre. En este caso el empleador podrá ser la propia persona con discapacidad o un familiar con el que conviva, que sea ascendiente, descendiente, cónyuge o hermano.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cantabria.json`, ticket
`W2-CB-08`, huella `5a201c11025613ac54abe9139765f1e12e0101de7ef9649b38d202573843ccfc`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CantabriaHouseholdEmployeeDeduction:
  # Art. 2.14: «El contribuyente podrá deducirse el 20 % del importe satisfecho en el período
  # impositivo por cuenta del empleador o empleadora a la Seguridad Social correspondiente a la
  # cotización anual de un empleado o empleada del hogar familiar, con un límite de 300 euros».
  input household_employee_social_security_contributions content money
  # Art. 2.14, párrafos a) a c): uno de los tres supuestos del precepto (hijos menores de edad con
  # rentas del trabajo o de actividades económicas de los dos miembros, familia monoparental con
  # rentas del progenitor, o persona del hogar con discapacidad igual o superior al 65 %) y
  # afiliación en Cantabria al Sistema Especial para Empleados de Hogar, acreditados.
  input requirements_met content boolean
  # Art. 2.14 y Manual 2025: «se prorrateará por mitades la suma de los pagos realizados por ambos
  # y el límite de 300 euros anuales». Fracción acotada en [0, 1].
  input prorated_share content decimal
  internal deduction_before_cap content decimal
  internal deduction_amount content decimal
  output household_employee_deduction content money
```

## Implementación

```catala
scope CantabriaHouseholdEmployeeDeduction:
  # Art. 2.14: «El contribuyente podrá deducirse el 20 % del importe satisfecho en el período
  # impositivo por cuenta del empleador o empleadora a la Seguridad Social correspondiente a la
  # cotización anual de un empleado o empleada del hogar familiar». El producto se hace en `decimal`
  # sobre la cotización para que no haya ningún redondeo intermedio antes del tope ni del reparto
  # (ADR 003 §3.c.1 y §3.d.1).
  definition deduction_before_cap equals
    20% * (decimal of household_employee_social_security_contributions)

  # Art. 2.14: «con un límite de 300 euros» y, si los dos cónyuges son empleadores, el reparto del
  # párrafo segundo. El tope es del importe de la deducción y por eso se aplica antes de repartir; el
  # límite y la fracción se quedan en `decimal` para que la conversión a `money` sea una sola, al
  # cerrar la cadena. La fracción se acota en `[0, 1]` porque es un coeficiente de reparto
  # (ADR 003 §3.e.2), y el divisor no interviene: no hay cociente en este artículo.
  definition deduction_amount equals
    (Decimal.min of (deduction_before_cap, 300.00))
    * (Decimal.max of 0.0, (Decimal.min of (prorated_share, 1.0)))

  # Art. 2.14, párrafos a) a c) y último inciso del párrafo primero: sin uno de los tres supuestos
  # del precepto —hijos menores de edad con rentas de los dos miembros o familia monoparental, edad
  # igual o superior a setenta y cinco años, o grado de discapacidad igual o superior al 65 %— y sin
  # la afiliación en Cantabria al Sistema Especial para Empleados de Hogar, no hay derecho a la
  # deducción. Es la regla general del `scope`; el derecho es la única `exception` y lleva condición
  # positiva (AGENTS.md §1.2 y ADR 003 §4.3).
  label requirements_of_article_2_14_not_met
  definition household_employee_deduction equals $0

  # Art. 2.14: el 20 por 100 de la cotización con el tope de 300 euros y el reparto entre los
  # cónyuges-empleadores, con una sola conversión a `money` (ADR 003 §3.d.1) y el suelo en cero que
  # impide una deducción negativa ante una cotización o una fracción de reparto negativas, que son
  # datos fuera de dominio del llamador (ADR 003 §4.1).
  label household_employee_deduction_art_2_14
  exception requirements_of_article_2_14_not_met
  definition household_employee_deduction
  under condition requirements_met
  consequence equals
    $1.00 * (Decimal.max of 0.0, deduction_amount)
```
