> Module LaRioja_small_municipality_home_deduction
> Using Fiscal_types

# W2-LR-05 — Deducción por adquisición, construcción o rehabilitación de vivienda habitual en pequeños municipios (art. 32.2)

La deducción autonómica riojana que premia la compra, la construcción o la rehabilitación de la
vivienda habitual en uno de los municipios del anexo I de la Ley 10/2017 a partir del 1 de enero de
2017: el 5 por 100 de las cantidades satisfechas en el ejercicio, con una base máxima de 9.040 euros y
un tope de 452 euros por declaración. El *scope* recibe la cantidad satisfecha ya resuelta y devuelve
la deducción de la cuota íntegra autonómica.

Texto literal copiado sin modificar de `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (norma
`CCAA_LA_RIOJA` del `sources/MANIFEST.json`, BOE-A-2017-13750, commit
`6342b51e829deabc0e0147bf848b84ec08e7c152`, SHA-256
`5ba12b8ff098152cd41dbe099c455b6928104765d29cba11400dfe34122bee16`): líneas 463 a 474, es decir, el
apartado 2 completo del art. 32 con sus seis párrafos. No hay notas `<small>` de consolidación en
este bloque, así que no se omite ninguna.

Las remisiones del apartado 2 al art. 68.1.3.º de la Ley 35/2006 y a los arts. 54 y 55 del Real
Decreto 439/2007, las dos en su redacción vigente a 31 de diciembre de 2012, definen el concepto de
vivienda habitual, el plazo de ocupación, la permanencia y los conceptos de adquisición, construcción
y rehabilitación. Son requisitos de hecho y no magnitudes del *scope*: el llamador los acredita antes
de entregar la cantidad satisfecha (decisión 3).

`docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md` §12 nombra este artículo al resolver su
compatibilidad con la deducción del art. 32.11 (inversión en vivienda habitual de los menores de 36
años): las dos deducciones son compatibles y se suman, cada una sobre sus propias cantidades y con su
propio límite. La compatibilidad no se modela aquí —el módulo del art. 32.11 es otro ticket y el
llamador entrega las mismas cantidades a los dos *scopes*—, pero queda escrito para que no se añada
una exclusión que el texto no declara.

## Texto fijado del art. 32.2

2\. Deducción por la adquisición, construcción o rehabilitación de vivienda habitual en pequeños municipios dentro del periodo impositivo.

Los contribuyentes con residencia habitual, a efectos fiscales, en la Comunidad Autónoma de La Rioja que hubieran adquirido, rehabilitado o iniciado la construcción de su vivienda habitual a partir del 1 de enero de 2017 en los pequeños municipios que se detallan en el anexo I de esta ley podrán deducir el 5 % de las cantidades satisfechas para ello en el presente ejercicio, con el límite máximo de 452 euros por declaración. La base máxima de esta deducción será de 9.040 euros.

Para que dicha vivienda tenga el carácter de habitual deberán cumplirse los requisitos establecidos en el artículo 68.1.3.º de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta, en su redacción vigente a 31 de diciembre de 2012; y en el artículo 54 del Real Decreto 439/2007, de 30 de marzo, por el que se aprueba el Reglamento del Impuesto sobre la Renta de las Personas Físicas y se modifica el Reglamento de Planes y Fondos de Pensiones, aprobado por Real Decreto 304/2004, de 20 de febrero, en su redacción vigente a 31 de diciembre de 2012, y en particular, en lo referente al concepto de vivienda habitual, plazo de ocupación y requisitos de permanencia en la misma, entre otros.

Los conceptos de adquisición, construcción y rehabilitación de vivienda habitual serán los definidos en el artículo 55 del Real Decreto 439/2007, de 30 de marzo, por el que se aprueba el Reglamento del Impuesto sobre la Renta de las Personas Físicas, en su redacción vigente a 31 de diciembre de 2012.

La aplicación de la deducción por inversión en vivienda, cualquiera que sea el contribuyente beneficiario de la medida, requerirá que el importe comprobado del patrimonio del contribuyente al finalizar el periodo de la imposición exceda del valor que arrojase su comprobación al comienzo del mismo al menos en la cuantía de las inversiones realizadas, sin computar los intereses y demás gastos de financiación.

A estos efectos, no se computarán los incrementos o disminuciones de valor experimentados durante el periodo impositivo por los elementos patrimoniales que al final del mismo sigan formando parte del patrimonio del contribuyente ni tampoco el incremento patrimonial obtenido por hechos imponibles sujetos al impuesto de sucesiones y donaciones.

## Decisiones de modelado

1. **La base máxima de 9.040 euros acota la base, no la deducción.** El último inciso del primer
   párrafo —«La base máxima de esta deducción será de 9.040 euros»— recae sobre las cantidades
   satisfechas, y el 5 por 100 se aplica después sobre la base ya acotada. Se implementa con el campo
   `internal maximum_base` de la `catala-metadata` congelada y con `deduction_base` como el mínimo
   entre la cantidad recibida y ese tope. El tope de 452 euros del mismo párrafo acota, en cambio, el
   resultado de la deducción, y por eso se aplica con `Money.min` al final, no a la base.
2. **Los dos topes muerden a la vez, y eso es aritmética del texto, no una elección.** El 5 por 100 de
   9.040 euros son exactamente 452,00 euros, de modo que cualquier base igual o superior a 9.040,00
   euros produce 452,00 euros por las dos vías. El módulo mantiene las dos acotaciones porque la
   `catala-metadata` congelada las declara y porque son dos mandatos distintos del precepto, y los
   tests de frontera lo dejan escrito en vez de dar por supuesto que una de las dos sobra.
3. **Todo lo que el precepto exige como hecho entra como dato del llamador.** La residencia habitual
   en La Rioja a efectos fiscales, la fecha de adquisición, rehabilitación o inicio de la construcción
   —«a partir del 1 de enero de 2017»—, la localización en un municipio del anexo I (el código de
   municipio de la casilla [1067] del Modelo 100), el carácter de vivienda habitual con los requisitos
   de los arts. 68.1.3.º de la Ley 35/2006 y 54 y 55 del Real Decreto 439/2007 en su redacción a
   31 de diciembre de 2012 y el aumento del patrimonio comprobado de los dos últimos párrafos —con su
   regla de cómputo: no se computan los incrementos o disminuciones de valor de los elementos que al
   final del periodo sigan en el patrimonio del contribuyente ni el incremento obtenido por hechos
   imponibles sujetos al impuesto de sucesiones y donaciones— no son magnitudes que la norma calcule:
   el llamador los acredita. El *scope* no recibe la fecha de adquisición porque
   la `catala-metadata` congelada no la declara y porque el artículo no fija ninguna consecuencia
   aritmética de esa fecha, solo el requisito de que la vivienda se haya adquirido a partir de ella.
4. **Un solo redondeo, sobre `decimal` (ADR 003 §3.d.1).** El 5 por 100 se compone sobre `decimal` a
   partir de la base ya acotada y la conversión a `money` es única, en el producto final; no hay dos
   productos ni dos divisiones encadenados sobre `money`.
5. **Suelo en `$0` en la base y en la deducción (ADR 003 §4.1).** Una cantidad satisfecha negativa
   —dato fuera de contrato del llamador, cubierto por la clase de entrada `negative_money`— no puede
   producir una deducción negativa, que además aumentaría indebidamente la cuota. Se acota a `$0` en
   `deduction_base` con `Money.max` y otra vez en el resultado, después del 5 por 100.
6. **Sin excepciones ni etiquetas.** El artículo no contiene ningún supuesto que retira la deducción
   una vez acreditados los hechos: no hay límite de renta —el Manual de Renta 2025 no publica ninguno
   para este apartado y el del art. 32.3 no se le añade—, no hay prorrateo entre declarantes —el tope
   es «por declaración»— y no hay cadena de `label` / `exception` que modelar (`AGENTS.md` §1.2).

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-05`,
huella `e7798ab82d35250896233a2b05154256c5eed8a6c96090ce088af016197ddeaf`), sin sub-scopes y sin
cambios.

```catala-metadata
declaration scope LaRiojaSmallMunicipalityHomeDeduction:
  # Art. 32.2 de la Ley 10/2017: «Los contribuyentes con residencia habitual, a efectos
  # fiscales, en la Comunidad Autónoma de La Rioja que hubieran adquirido, rehabilitado o
  # iniciado la construcción de su vivienda habitual a partir del 1 de enero de 2017 en los
  # pequeños municipios que se detallan en el anexo I de esta ley podrán deducir el 5 % de las
  # cantidades satisfechas para ello en el presente ejercicio, con el límite máximo de 452 euros
  # por declaración. La base máxima de esta deducción será de 9.040 euros».
  # Cantidades satisfechas en el ejercicio, ya atribuidas y no subvencionadas. Los requisitos de
  # residencia, municipio del anexo I, fecha de adquisición, concepto de vivienda habitual y
  # aumento del patrimonio comprobado son hechos del llamador.
  input amounts_satisfied content money
  internal maximum_base content money
  internal deduction_base content money
  output small_municipality_home_deduction content money
```

## Implementación

```catala
scope LaRiojaSmallMunicipalityHomeDeduction:
  # Contrato de la entrada:
  # -- amounts_satisfied: money. Art. 32.2, primer párrafo: «podrán deducir el 5 % de las cantidades
  #    satisfechas para ello en el presente ejercicio». El llamador entrega la cantidad satisfecha en
  #    el ejercicio por la adquisición, construcción o rehabilitación de la vivienda habitual, ya
  #    atribuida al declarante cuando la vivienda sea común, ya minorada en las subvenciones
  #    percibidas, y habiendo acreditado que la vivienda es habitual y radica en un municipio del
  #    anexo I adquirido a partir del 1 de enero de 2017 (decisión 3).

  # Art. 32.2, primer párrafo: «La base máxima de esta deducción será de 9.040 euros». Es un importe
  # legal en `money` y acota la base, no la deducción (decisión 1).
  definition maximum_base equals $9,040.00

  # Art. 32.2, primer párrafo: la base de la deducción es la cantidad satisfecha, sin superar los
  # 9.040 euros. `Money.min` es una comparación exacta entre importes (ADR 003 §3.b) y el suelo en
  # `$0` cubre una cantidad negativa del llamador (ADR 003 §4.1 y decisión 5).
  definition deduction_base equals
    Money.max of $0, (Money.min of (amounts_satisfied, maximum_base))

  # Art. 32.2, primer párrafo: «el 5 % de las cantidades satisfechas […] con el límite máximo de 452
  # euros por declaración». El porcentaje se compone sobre `decimal` y la conversión a `money` es
  # única, en el producto (ADR 003 §3.d.1 y decisión 4); el tope de 452 euros se aplica después, con
  # `Money.min`, porque acota la deducción y no la base (decisión 1), y el suelo en `$0` repite la
  # acotación sobre el resultado (decisión 5).
  definition small_municipality_home_deduction equals
    Money.min of
      ((Money.max of $0,
          ($1.00 * (5% * (decimal of deduction_base)))),
       $452.00)
```
