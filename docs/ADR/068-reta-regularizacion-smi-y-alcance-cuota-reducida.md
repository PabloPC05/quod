# ADR 068 — RETA: límite del SMI y alcance de las interfaces congeladas

- **Fecha:** 2026-12-23
- **Estado:** Aceptado para la interpretación literal; las ampliaciones de interfaz quedan pendientes de recongelación por el Planner.
- **Ámbito:** W4-SS-05 (`SsRetaAnnualRegularisation`) y W4-SS-06 (`SsRetaReducedQuotaEligibility`, `SsRetaReducedQuota`), con límite SMI del art. 38 ter.6 LETA y condición de regularización del art. 308.1.c), regla 3.ª LGSS.
- **Fuentes fijadas:**
  - `sources/lgss_8_2015/2026/BOE-A-2015-11724.md` (LGSS, art. 308.1.c), regla 3.ª, líneas 5673-5679).
  - `sources/lgss_8_2015/2026/BOE-A-2022-12482.md` (RDL 13/2022, disposición transitoria quinta, líneas 1523-1529).
  - `sources/aux/2026/BOE-A-2007-13409.md` (LETA, art. 38 ter.2-6, líneas 1057-1077).

## 1. Decisión sobre la igualdad con el SMI

El art. 38 ter.2 permite el segundo período cuando los rendimientos «sean inferiores al salario mínimo interprofesional anual». El apartado 6 dice que no se regulariza si fueron «inferiores» y que sí se regulariza si «superasen» el SMI. Las palabras de ambos extremos son estrictas: igualdad no es inferioridad ni superación. Para la regularización, se adopta la comparación `annual_net_computable_income > annual_minimum_interprofessional_wage`; por tanto, con igualdad exacta no procede regularizar. La elegibilidad del segundo período mantiene su condición estricta `<`, de modo que igualdad tampoco habilita ese período.

La distinción se verifica con importes en `money`: SMI − $0.01 queda por debajo, SMI exacto queda en igualdad y SMI + $0.01 lo supera. No se aplica tolerancia ni redondeo adicional (ADR 003 §3.b). La cuota reducida del período inicial sigue sin regularización conforme al apartado 6.

Si el segundo período abarca dos años naturales, el texto exige comparar cada año. La interfaz congelada recibe el ingreso de un año (`annual_net_computable_income`), su SMI (`annual_minimum_interprofessional_wage`) y el booleano `prior_natural_year_income_below_interprofessional_wage`. Su semántica queda fijada en el §4: `true` representa que el ingreso del año previo fue estrictamente inferior al SMI (`<`); `false` incluye igualdad y superación (`>=`). La comparación cuantitativa del año corriente usa los importes y conserva el operador estricto correspondiente al precepto.

## 2. Regularización anual y límites del tramo

La regla 3.ª del art. 308.1.c) condiciona la regularización a que la base definitiva «no esté comprendida entre la base de cotización mínima y la máxima correspondiente al tramo». Es la base **definitiva** la que se compara con el intervalo. Una base provisional dentro del tramo no sustituye esa condición.

El `catala-metadata` congelado de `SsRetaAnnualRegularisation` no incluye el tramo aplicable ni sus bases mínima y máxima. Sus entradas son la base provisional, la cuota provisional, la base definitiva, los tipos, los meses y el pago voluntario. Por tanto, con esa interfaz no se puede distinguir correctamente una base definitiva dentro del intervalo de una base fuera de él; ni comparar la provisional con los límites corrige la carencia. El scope conserva el cálculo de las diferencias y su signo, pero sus salidas solo se pueden aplicar después de comprobar externamente el presupuesto de la regla 3.ª. La metadata debe recongelarse para que el scope haga esa comprobación internamente; esta ADR no cambia la huella ni añade campos.

La base definitiva sí se calcula en `SsRetaDefinitiveContributionBase` con el tramo que ese scope ya recibe. En particular, los valores proporcionales por debajo y por encima se limitan a la base mínima y máxima, respectivamente, como se requiere para publicar una base válida. Ese ajuste no permite reconstruir si la base proporcional original rebasó el intervalo a partir de la salida limitada; no se usa como sustituto del dato que falta en la interfaz de regularización.

## 3. Solicitud, baja y renuncia de la cuota reducida

El art. 38 ter.3 exige solicitud al alta y, para el segundo período, antes de su comienzo; también permite renuncia con efectos el primer día del mes siguiente a su comunicación. El apartado 4 extingue el derecho cuando se causa baja durante un período aplicable. La metadata congelada no ofrece una fecha ni un booleano para la solicitud previa del segundo período, la baja o la renuncia. `requested_at_registration` solo acredita el requisito expresado en su nombre, y las fechas de alta y referencia no permiten deducir actos posteriores.

En la interfaz vigente, el llamador debe suministrar `reduced_quota_applies = false` desde el primer día en que la baja extingue el derecho o la renuncia produce efectos, y no debe tratar como elegible el segundo período si no hubo solicitud previa con la declaración prevista en el apartado 3. El scope no puede validar esos hechos con entradas propias ni emitir su fecha efectiva. Para formalizarlos dentro del módulo, el Planner tendrá que congelar los hechos requeridos (solicitud del segundo período y oportunidad, baja y fecha, renuncia y fecha) y definir su efecto sobre la elegibilidad y el período aplicable.

La entrada booleana agregada no autoriza a inferir una fecha ni a reutilizar `requested_at_registration` con un significado distinto. En consecuencia, tests con hechos de solicitud previa, baja o renuncia requieren esa recongelación; no se añaden campos ni se falsea la semántica de la interfaz en los tests de esta entrega.

## 4. Semántica del booleano del año previo

La interfaz congelada de `SsRetaReducedQuota` llama
`prior_natural_year_income_below_interprofessional_wage` al booleano que resume los rendimientos
del año natural previo, cuando el segundo período abarca dos años. `true` significa que esos
rendimientos fueron **estrictamente inferiores al SMI** (`<`); `false` incluye tanto la igualdad
como la superación (`>=`). El llamador calcula el booleano desde el ingreso y el SMI efectivos de
ese año previo, conforme al requisito estricto del art. 38 ter.2.

La lectura se apoya en el art. 38 ter.2 LETA, que exige que los rendimientos «sean inferiores al
salario mínimo interprofesional anual» y dispone que, cuando el segundo período abarque parte de dos
años naturales, «el requisito relativo a los rendimientos económicos se deberá cumplir en cada uno
de ellos». El booleano codifica esa misma desigualdad estricta para el año previo; la comprobación
cuantitativa del año corriente mantiene el operador `<` establecido en el §1. El apartado 6 usa
«superasen» para activar la regularización, por lo que la igualdad tampoco la activa.

> «sean inferiores al salario mínimo interprofesional anual que corresponda a este período»; «el
> requisito relativo a los rendimientos económicos se deberá cumplir en cada uno de ellos».
> — Art. 38 ter.2 LETA, `sources/aux/2026/BOE-A-2007-13409.md`, líneas 1057-1062.

## 5. Cómputo de los meses naturales completos

`months_since_registration` representa meses naturales completos ya transcurridos. El art. 38 ter.1
LETA fija el inicio en la fecha de efectos del alta y concede la cuota «durante los doce meses
naturales completos siguientes». Si el alta no comienza el día 1, el mes parcial del alta queda
excluido. El llamador debe suministrar `reference_date` como el primer día posterior al último mes
natural completo cuyo transcurso se quiere contar, y conservar la fecha efectiva real en
`registration_effective_date`. Así, para un alta efectiva el 15 de enero, el 1 de febrero representa
cero meses completos y el 1 de marzo representa uno (enero parcial excluido; febrero completo).
Este contrato se aplica también a los períodos ampliados del apartado 10 y hace ejecutable la
fórmula de meses completos sin falsear la fecha de alta. La interfaz congelada no se modifica.

> «a contar desde la fecha de efectos del alta y durante los doce meses naturales completos
> siguientes».
> — Art. 38 ter.1 LETA, `sources/aux/2026/BOE-A-2007-13409.md`, líneas 1049-1052.

Para el período a regularizar, `months_of_the_regularised_period` también debe ser positivo. El
art. 308.1.c), reglas 3.ª y 5.ª, presupone un período a regularizar al mandar distribuir en él los
rendimientos y determinar las bases mensuales definitivas. El llamador debe excluir períodos
inexistentes; W4-SS-05 rechaza cero y valores negativos con una aserción, sin sustituir el divisor.

## 6. Redondeo y suelos

Se mantiene ADR 003 §3.c: el prorrateo anual se calcula en `decimal` y se convierte a `money` una sola vez. Las cuotas se redondean al céntimo al calcular cada importe legal; las diferencias conservan su signo. En `SsRetaMonthlyQuota` y `SsRetaAnnualRegularisation`, el producto de la base por el tipo conserva el signo: los arts. 308.1.b) y 308.1.c) no fijan un suelo `$0` para ese producto (ADR 003 §4.1). Los importes de cuota/base que el precepto sí manda acotar conservan los suelos `$0` aplicables. Esta ADR no modifica el texto español copiado de las fuentes.
