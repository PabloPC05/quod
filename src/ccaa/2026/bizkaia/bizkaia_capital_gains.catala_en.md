> Module Bizkaia_capital_gains
> Using Fiscal_types

# W2-BI-09 — Ganancias y pérdidas patrimoniales: norma general y transmisiones onerosas y lucrativas (arts. 44, 45 y 46)

El importe de la ganancia o pérdida patrimonial en la Norma Foral 13/2013 de Bizkaia es la
diferencia entre el valor de transmisión y el de adquisición (art. 44.1.a) con las reglas del
art. 45 —importe real más inversiones, mejoras, gastos y tributos inherentes, menos
amortizaciones, todo ello actualizado por coeficientes reglamentarios— y el valor de mercado en
los supuestos en que no hay transmisión (art. 44.1.b); en las transmisiones lucrativas los valores
respectivos son los del Impuesto sobre Sucesiones y Donaciones (art. 46). El *scope* publica el
valor de adquisición, el de transmisión y su diferencia, con el signo de la pérdida conservado:
la compensación de los arts. 43 y 65 es de otro ticket.

Texto literal copiado sin modificar de `sources/ccaa/2026/bizkaia/NF-13-2013.md` (norma
`CCAA_BIZKAIA` del `sources/MANIFEST.json`, texto derivado del PDF oficial consolidado a
2026-01-01, ADR 008), líneas 1263 a 1299: los artículos 44, 45 y 46 de la Norma Foral 13/2013, de
5 de diciembre, del Impuesto sobre la Renta de las Personas Físicas.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **El importe real de adquisición llega partido en sus dos supuestos legales, que son
   excluyentes.** El art. 45.1.a) toma «el importe real por el que dicha adquisición se hubiere
   efectuado» y el art. 46 lo sustituye, cuando el título es lucrativo, por «aquellos que resulten
   de la aplicación de las normas del Impuesto sobre Sucesiones y Donaciones». La `catala-metadata`
   congelada no lleva discriminador del título, así que el llamador entrega uno de los dos importes
   y deja el otro en `$0`, y el *scope* los suma: la suma de dos importes reales excluyentes es el
   importe real (nota 11, duda abierta sobre el discriminador).
2. **Los coeficientes de actualización del art. 45.2 son del llamador.** El precepto se remite a
   «los coeficientes que se aprueben reglamentariamente» y el Decreto Foral que los aprueba para
   2026 no está en `sources/`, así que entran como `decimal` con su año ya resuelto: uno para los
   importes de las letras a) y b) del art. 45.1 y otro para las amortizaciones (art. 45.2.a y b).
   Un coeficiente de 1.0 modela el supuesto en que no procede actualización. Un coeficiente cero o
   negativo es un dato fuera de dominio del llamador y el *scope* no lo corrige (ADR 003 §4.4).
3. **El importe de las amortizaciones es del llamador y computa siempre, también la mínima.** El
   art. 45.1, párrafo segundo manda minorar el valor «en el importe de las amortizaciones
   reglamentariamente practicadas, computándose, en todo caso, la amortización mínima»; la tabla de
   coeficientes del Impuesto sobre Sociedades a la que remite no está fijada en `sources/`, de modo
   que `accumulated_depreciation` llega ya calculada —con la mínima incluida— y el *scope* solo
   aplica el art. 45.2.b).
4. **El valor de transmisión es el efectivamente satisfecho, salvo que el de mercado sea superior.**
   El art. 45.3, párrafo segundo manda tomar por importe real «el efectivamente satisfecho, siempre
   que no resulte inferior al normal de mercado, en cuyo caso prevalecerá éste», que es una
   prevalencia del mayor y se modela con `Money.max of real_transmission_amount,
   normal_market_value`; los gastos y tributos del art. 45.3, párrafo primero —los de la letra b)
   del art. 45.1 satisfechos por el transmitente— se deducen después, de ese importe ya
   actualizado, y no llevan coeficiente porque el art. 45.2 solo actualiza el valor de adquisición.
5. **Nada se acota en `$0` salvo donde la ley lo manda, y aquí no lo manda.** El valor de
   adquisición, el de transmisión y la ganancia o pérdida conservan su signo (ADR 003 §4.1): una
   pérdida patrimonial es un importe negativo que el art. 43 compensa después con las ganancias del
   ejercicio y que el art. 65 arrastra a los cuatro siguientes, y recortarla en `$0` aquí falsearía
   esas compensaciones. La amortización que supera los importes de adquisición o los gastos de
   transmisión que superan el valor de enajenación son datos fuera de dominio del llamador
   (ADR 003 §4.4) y se ven en la salida en lugar de enmascararse.
6. **Un solo redondeo por resultado legal (ADR 003 §3.d.1).** La actualización del art. 45.2 encadena
   dos coeficientes distintos sobre dos magnitudes distintas: la cadena se compone entera en
   `decimal` y se convierte a `money` una única vez con `$1.00 * …` en cada salida, que es donde se
   decide el céntimo. La suma previa de los tres importes del art. 45.1 es exacta en `money` —un
   importe de dos decimales más otro no redondea— y es ella misma un importe legal que el precepto
   nombra («el valor de adquisición estará formado por la suma de»).
7. **El art. 44.2 no añade un importe.** «Si se hubiesen efectuado mejoras [...] se distinguirá la
   parte del valor de enajenación que corresponda a cada componente» reparte el valor de enajenación
   entre componentes; el *scope* recibe el coste de las inversiones y mejoras del componente por el
   art. 45.1.b) y el valor de enajenación que a ese componente corresponde, y el reparto es del
   llamador.
8. **El art. 44.1.b) se alcanza sin discriminador cuando la adquisición no tiene importes.** En los
   «demás supuestos» el importe es «el valor de mercado de los elementos patrimoniales»; con los
   importes de adquisición a `$0`, la regla del art. 44.1.a) calculada aquí devuelve exactamente el
   valor de mercado, que es lo que dice la letra b). Hay un test que lo fija (duda abierta 2).
9. **Sin `label` ni `exception`.** Los tres artículos tienen una sola regla de cálculo cada uno y
   ninguna hipótesis alternativa que pueda concurrir sobre la misma salida: la prevalencia del valor
   de mercado del art. 45.3 es un máximo, no un supuesto excluyente, así que no hay excepciones que
   encadenar ni condición negativa que silencie un `Conflict` (AGENTS.md §1.2).
10. **Ningún apartado de los ADR menciona los artículos 44, 45 y 46.** Las convenciones aplicadas
    son las transversales del ADR 003 (§3.c y §3.d para el redondeo, §4.1 para el signo, §4.2 y
    §4.4 para los datos del llamador) y la fuente foral del ADR 008.

## Artículo 44. Importe de las ganancias o pérdidas patrimoniales. Norma general.

1. El importe de las ganancias o pérdidas patrimoniales será:

a) En el supuesto de transmisión onerosa o lucrativa, la diferencia entre los valores de adquisición, actualizado cuando proceda de conformidad con lo dispuesto en el artículo siguiente, y transmisión de los elementos patrimoniales.

b) En los demás supuestos, el valor de mercado de los elementos patrimoniales o partes proporcionales, en su caso.

2. Si se hubiesen efectuado mejoras en los elementos patrimoniales transmitidos, se distinguirá la parte del valor de enajenación que corresponda a cada componente del mismo.

## Artículo 45. Transmisiones a título oneroso.

1. El valor de adquisición estará formado por la suma de:

a) El importe real por el que dicha adquisición se hubiere efectuado.

b) El coste de las inversiones y mejoras efectuadas en los bienes adquiridos y los gastos y tributos inherentes a la adquisición, excluidos los intereses, que hubieran sido satisfechos por el adquirente.

Este valor se minorará, cuando proceda, en el importe de las amortizaciones reglamentariamente practicadas, computándose, en todo caso, la amortización mínima.

2. El valor de adquisición a que se refiere el apartado anterior se actualizará mediante la aplicación de los coeficientes que se aprueben reglamentariamente, atendiendo principalmente a la evolución del índice de precios del consumo producido desde la fecha de adquisición de los elementos patrimoniales y de la estimada para el ejercicio de su transmisión. Los coeficientes se aplicarán de la siguiente manera:

a) Sobre los importes a que se refieren las letras a) y b) del apartado anterior, atendiendo al año en que se hayan satisfecho.

b) Sobre las amortizaciones, atendiendo al año al que correspondan.

3. El valor de transmisión será el importe real por el que la enajenación se hubiese efectuado. De este valor se deducirán los gastos y tributos a que se refiere la letra b) del apartado 1 anterior en cuanto resulten satisfechos por el transmitente.

Por importe real del valor de enajenación se tomará el efectivamente satisfecho, siempre que no resulte inferior al normal de mercado, en cuyo caso prevalecerá éste.

## Artículo 46. Transmisiones a título lucrativo.

Cuando la adquisición o la transmisión hubiere sido a título lucrativo se aplicarán las reglas del artículo anterior, tomando por importe real de los valores respectivos aquellos que resulten de la aplicación de las normas del Impuesto sobre Sucesiones y Donaciones.

En las adquisiciones lucrativas por título sucesorio con eficacia de presente a que se refiere la letra b) del apartado 2 del artículo 41 de esta Norma Foral, se tomará como valor de adquisición de los bienes a efectos de futuras transmisiones el que tuvieran en el momento de la entrega de los bienes por parte del donante al donatario, excepto que el donatario transmita los mismos bienes antes de que se produzca el fallecimiento del donante, en cuyo caso el donatario se subrogará, respecto de los valores y fechas de adquisición de dichos bienes, en la posición del donante, conservando los que tuviera éste con anterioridad al pacto sucesorio con eficacia de presente.

En las adquisiciones a que se refieren las letras c), d) y f) del apartado 2 del artículo 41 de esta Norma Foral, que sean lucrativas, el donatario se subrogará, respecto de los valores y fechas de adquisición de dichos bienes, en la posición del donante.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-09`,
huella `994dcaf9f14b1a0f75c7b7d22d374fed86fa95ce3c78fb665263e0c24f1c0de2`), sin sub-scopes y sin
cambios.

```catala-metadata
declaration scope BizkaiaCapitalGainOrLoss:
  # Art. 44.1.a) y art. 45: importe real de adquisición y de transmisión, gastos y tributos
  # inherentes (excluidos los intereses) y amortizaciones, computando la amortización mínima.
  input real_acquisition_amount content money
  input acquisition_expenses_and_taxes content money
  input improvements_and_investments content money
  input accumulated_depreciation content money
  input real_transmission_amount content money
  input transmission_expenses_and_taxes content money
  input normal_market_value content money
  # Art. 45.2: coeficientes de actualización aprobados reglamentariamente, por año.
  input updating_coefficient_for_acquisition content decimal
  input updating_coefficient_for_depreciation content decimal
  # Art. 46: los valores de las transmisiones lucrativas son los del Impuesto sobre Sucesiones
  # y Donaciones, que el llamador aporta ya calculados.
  input lucrative_acquisition_value content money
  output acquisition_value content money
  output transmission_value content money
  output capital_gain_or_loss content money
```

## Implementación

```catala
scope BizkaiaCapitalGainOrLoss:
  # Arts. 45.1.a) y 46: el importe real de la adquisición es el precio satisfecho (art. 45.1.a) o,
  # si el título es lucrativo, el valor que resulte de las normas del Impuesto sobre Sucesiones y
  # Donaciones (art. 46). Los dos supuestos son excluyentes y el llamador deja en `$0` el que no
  # aplica (nota 1): el *scope* suma los dos importes reales, la suma de las letras a) y b) del
  # art. 45.1 —inversiones, mejoras y gastos y tributos inherentes, excluidos los intereses— y
  # minora las amortizaciones del párrafo segundo, con la amortización mínima ya incluida (nota 3).
  # El art. 45.2 actualiza esos importes con su coeficiente y las amortizaciones con el suyo
  # (letras a y b del apartado 2): la cadena va entera en `decimal` y se convierte a `money` una
  # sola vez (nota 6, ADR 003 §3.d.1). El signo se conserva (nota 5, ADR 003 §4.1).
  definition acquisition_value equals
    $1.00
    * (((decimal of (real_acquisition_amount + lucrative_acquisition_value + improvements_and_investments + acquisition_expenses_and_taxes))
        * updating_coefficient_for_acquisition)
       - ((decimal of accumulated_depreciation) * updating_coefficient_for_depreciation))

  # Art. 45.3, párrafo segundo: por importe real de la enajenación se toma el efectivamente
  # satisfecho «siempre que no resulte inferior al normal de mercado, en cuyo caso prevalecerá
  # éste», que es el mayor de los dos. El párrafo primero deduce después los gastos y tributos de
  # la letra b) del art. 45.1 satisfechos por el transmitente. Esta regla calcula también el
  # art. 44.1.b) cuando la adquisición no tiene importes (nota 8).
  definition transmission_value equals
    (Money.max of real_transmission_amount, normal_market_value) - transmission_expenses_and_taxes

  # Art. 44.1.a): la diferencia entre los valores de adquisición y de transmisión, con el signo de
  # la pérdida conservado para que la compensen los arts. 43 y 65 (nota 5, ADR 003 §4.1).
  definition capital_gain_or_loss equals transmission_value - acquisition_value
```
