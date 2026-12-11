> Module Valencia_depopulation_residence_deduction
> Using Fiscal_types

# Ley 13/1997 (Comunitat Valenciana) — Artículos 4.Uno.aa) y 4.Sexto. Deducción por residir habitualmente en un municipio en riesgo de despoblamiento

Deducción de cuantía fija de la cuota íntegra autonómica valenciana: 330 euros por residir
habitualmente en un municipio en riesgo de despoblamiento, más un incremento único por tramo de
132, 198 o 264 euros según el número de personas por las que el contribuyente tenga derecho al
mínimo por descendientes. El art. 4.Sexto no concede nada por sí solo: dice cuándo un municipio
está «en riesgo de despoblamiento» y con ello cierra el presupuesto de la letra aa).

Texto literal copiado sin modificar de `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`
(norma `CCAA_COMUNITAT_VALENCIANA` del `sources/MANIFEST.json`, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`, líneas 670 a 674 y 832). Ninguna de las notas de
consolidación `<small>` del artículo alcanza a la letra aa) ni al apartado Seis —se refieren a las
letras c), h), i), l), n), z), ac), ad) y ae)—, así que no hay redacción posterior que excluir.

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **El incremento es único por tramo y no se acumula por descendiente (ADR 005 §14).** La letra
   concede un solo importe adicional —132 euros por una persona, 198 por dos y 264 por tres o
   más—, así que la suma de la escala no es 132 por cada descendiente. La cadena del tramo se
   descompone en el escalón marginal que aporta cada persona: 132 euros el primer descendiente, 66
   el segundo, 66 el tercero y 0 del cuarto en adelante, porque 132 + 66 + 66 = 264 cierra el
   tramo de tres o más. Lo que se reparte entre los contribuyentes con derecho al mínimo de una
   misma persona es ese escalón, no el incremento entero. Caso de control del ADR 005 §14, tomado
   del ejemplo del Manual de Renta 2025: 330 + 132 + [(198 − 132) ÷ 2] = 495 euros, con el segundo
   descendiente compartido por dos contribuyentes y el primero no.
2. **El reparto es por descendiente y no por declarante (ADR 005 §14).** El párrafo segundo
   prorratea «estos importes adicionales» «por una misma persona», es decir, el escalón de cada
   descendiente entre los contribuyentes con derecho a su mínimo. La lista llega del llamador con
   el número de titulares de cada descendiente y ordenada de menor a mayor número de titulares, de
   modo que el escalón mayor (132 euros) recae siempre en el descendiente menos compartido: es el
   reparto del ejemplo del Manual y maximiza la deducción del contribuyente. Las dos precondiciones
   son del llamador (ADR 003 §4.4); el número de titulares se acota a 1 antes de dividir para que
   un dato fuera de contrato no llegue al denominador.
3. **El art. 4.Sexto es presupuesto de la letra y no una deducción aparte.** El municipio está en
   riesgo de despoblamiento si es beneficiario del Fondo de Cooperación Municipal en el ejercicio
   del devengo o en el anterior. Residencia habitual y condición de beneficiario se exigen a la
   vez, las dos como condiciones positivas del presupuesto: no hay aquí una regla que niegue a otra
   ni un `Conflict` que silenciar (`AGENTS.md` §1.2), y el `scope` no cruza padrones ni listados de
   municipios: el hecho llega resuelto del llamador.
4. **La minoración por renta del art. 4.Cuatro no alcanza a esta letra.** El apartado Cinco aplica
   el coeficiente de reducción solo «en los supuestos a los que se refiere el párrafo primero del
   apartado cuatro» (art. 4.Cinco.1), y ese párrafo enumera las letras y párrafos a los que se
   aplica —a), b), c), d) para la familia numerosa general, e.2, f.3, g), h), i.6, k), l), n.4,
   ñ.3, u.4, v.3, w.2, y.1 y ab.2—, una lista en la que la letra aa) no está. La deducción se
   publica, por tanto, en su importe legal y sin coeficiente, que es lo que la spec congelada
   recoge: el `scope` no recibe ni la base liquidable ni el importe de la minoración.
5. **La cuantía fija y el incremento se publican por separado.** El párrafo segundo declara
   incompatibles con las letras a), b) y c) «para el mismo descendiente o asimilado» solo «estos
   importes adicionales», no la cuantía de 330 euros. El `scope` entrega los dos importes y no
   elige: la incompatibilidad la resuelve el contribuyente y la aplica el llamador (ADR 004 §2),
   igual que la elección entre deducciones incompatibles de un mismo apartado.
6. **Redondeo único (ADR 003 §3.d.1).** Los cuatro importes legales son constantes del precepto y
   el único cociente es el reparto de cada escalón entre los contribuyentes con derecho a su
   mínimo. La suma de los escalones se arrastra en `decimal` —el `internal`
   `descendant_increment`— y se convierte a `money` una sola vez con `$1.00 * (…)`, sin dos
   productos ni dos divisiones encadenados sobre `money`.
7. **La lista vacía da la cuantía fija sin regla aparte.** `Decimal.sum` de una lista vacía es
   cero, así que el contribuyente sin descendientes con derecho al mínimo recibe 330 euros y un
   incremento de `$0.00`, que es la lectura del párrafo primero sin el supuesto del segundo.

## Artículo 4.Uno.aa). Cuantía, tramo de descendientes y reparto del incremento

aa) Por residir habitualmente en un municipio en riesgo de despoblamiento: 330 euros.

El importe anterior se incrementará en 132, 198 o 264 euros en el caso de que el contribuyente tenga derecho a la aplicación del mínimo por descendientes establecido por la normativa estatal reguladora del impuesto por una, dos o tres o más personas, respectivamente. La aplicación de estos importes adicionales será incompatible, para el mismo descendiente o asimilado, con las deducciones establecidas en las letras a), b) y c) del presente apartado. Cuando dos o más contribuyentes tengan derecho a la aplicación del mínimo por descendientes por una misma persona estos importes adicionales se prorratearán entre ellos por partes iguales.

A estos efectos se estará al concepto de residencia habitual recogido en la normativa estatal reguladora del impuesto.

## Artículo 4.Sexto. Concepto de municipio en riesgo de despoblamiento

Seis. A los efectos de esta ley, para que un municipio sea considerado en riesgo de despoblamiento deberá ser beneficiario del Fondo de Cooperación Municipal para la lucha contra el despoblamiento de los municipios de la Comunitat Valenciana en el ejercicio presupuestario en el que se produzca el devengo del impuesto, o en el anterior, por cumplir los requisitos establecidos en la Ley 5/2023, de 13 de abril, integral de medidas contra el despoblamiento y por la equidad territorial en la Comunitat Valenciana.

## El `scope` del ticket

La `catala-metadata` es la congelada por el Planner para `docs/wave2_backlog/comunitat_valenciana.json`
(ticket `W2-CV-21`, huella `e53c76dbd73a0259647641baffd07e9388d20be0f749524a67f08057e0dd0417`) y se
reproduce completa y sin cambios.

```catala-metadata
declaration structure ValenciaDepopulationDescendant:
  # Art. 4.Uno.aa), párrafo segundo: «Cuando dos o más contribuyentes tengan derecho a la
  # aplicación del mínimo por descendientes por una misma persona estos importes adicionales se
  # prorratearán entre ellos por partes iguales». Precondición: >= 1.
  data taxpayers_sharing_increment content integer

declaration scope ValenciaDepopulationResidenceDeduction:
  # Art. 4.Uno.aa): «Por residir habitualmente en un municipio en riesgo de despoblamiento: 330
  # euros» y «El importe anterior se incrementará en 132, 198 o 264 euros en el caso de que el
  # contribuyente tenga derecho a la aplicación del mínimo por descendientes ... por una, dos o
  # tres o más personas, respectivamente».
  input resident_in_depopulation_risk_municipality content boolean
  # Los descendientes que dan derecho al mínimo, cada uno con el número de contribuyentes con
  # derecho a ese mínimo. El incremento es ÚNICO por tramo (132, 198 o 264 euros, que no se
  # acumulan entre sí) y lo que se reparte es el escalón que aporta cada descendiente: 132 euros el
  # primero, 66 el segundo y 66 el tercero, y 0 del cuarto en adelante porque el tramo de tres o
  # más personas ya vale 264 euros. La lista llega ordenada de MENOR a MAYOR número de
  # contribuyentes con derecho, para que el escalón mayor recaiga en el descendiente menos
  # compartido: es el reparto del ejemplo del Manual de Renta 2025, «330 + 132 + [(198 − 132) ÷ 2]
  # = 495» (ADR 005 §14).
  input descendants content list of ValenciaDepopulationDescendant
  # Art. 4.Sexto: «para que un municipio sea considerado en riesgo de despoblamiento deberá ser
  # beneficiario del Fondo de Cooperación Municipal para la lucha contra el despoblamiento ... en
  # el ejercicio presupuestario en el que se produzca el devengo del impuesto, o en el anterior».
  input municipality_beneficiary_of_depopulation_fund content boolean
  # Suma de los escalones ya repartidos, en `decimal`, con un único redondeo al final.
  internal descendant_increment content decimal
  # La cuantía fija y su incremento se publican por separado porque la incompatibilidad con las
  # letras a), b) y c) alcanza solo al incremento (art. 4.Uno.aa, párrafo segundo).
  output depopulation_residence_deduction content money
  output depopulation_descendant_increment content money
```

## El escalón marginal de cada descendiente

El incremento del párrafo segundo se compone sumando el escalón marginal que aporta cada
descendiente, ya repartido entre los contribuyentes con derecho a su mínimo: 132 euros el primero,
66 el segundo y 66 el tercero, y nada del cuarto en adelante porque el tramo de tres o más personas
vale 264 euros y los escalones no se acumulan sobre ese techo (ADR 005 §14). El ordinal se
materializa recorriendo las posiciones 1 a *n* de la lista con `List.sequence of 1, (n + 1)` —el
extremo superior queda excluido, de modo que una lista vacía da una lista vacía y un único
descendiente da la posición 1— y `List.nth_element`, el mismo patrón ya fusionado en las demás
comunidades.

```catala
scope ValenciaDepopulationResidenceDeduction:
  # Art. 4.Uno.aa), párrafo segundo y ADR 005 §14: el incremento es único por tramo y lo que se
  # reparte «por partes iguales» es el escalón que aporta cada descendiente al tramo —132 euros el
  # primero, 66 el segundo, 66 el tercero y 0 del cuarto en adelante—, dividido entre los
  # contribuyentes con derecho al mínimo de esa persona concreta. El divisor se acota a 1 porque
  # la precondición «>= 1» es del llamador (ADR 003 §4.4) y un dato fuera de contrato no puede
  # llegar al denominador. La suma se arrastra en `decimal` y la conversión a `money` es única, al
  # final (ADR 003 §3.d.1): los tests de tres descendientes compartidos por siete contribuyentes
  # fijan al céntimo el resultado de un solo redondeo.
  definition descendant_increment equals
    Decimal.sum of
      (map each position among
         (List.sequence of 1, ((number of descendants) + 1)) to
         (let slot equals List.nth_element of descendants, position in
          match slot with pattern
          # La rama `Absent` no se alcanza —el ordinal siempre existe en la lista— y solo cierra
          # el tipo del `optional`.
          -- Absent: 0.0
          -- Present content descendant:
            (if position = 1 then 132.00
             else if position = 2 then 66.00
             else if position = 3 then 66.00
             else 0.00)
            / (decimal of (Integer.max of (descendant.taxpayers_sharing_increment, 1)))))

  # Art. 4.Uno.aa), párrafo primero, y art. 4.Sexto: la cuantía fija de 330 euros se concede al
  # contribuyente que reside habitualmente en un municipio en riesgo de despoblamiento, y el
  # apartado Seis cierra ese concepto exigiendo que el municipio sea beneficiario del Fondo de
  # Cooperación Municipal en el ejercicio del devengo o en el anterior. Son dos condiciones
  # positivas que se cumplen a la vez; la regla no niega ningún otro supuesto y no hay ningún
  # `Conflict` que silenciar (AGENTS.md §1.2).
  label depopulation_residence_deduction_art_4_uno_aa
  definition depopulation_residence_deduction equals
    (if resident_in_depopulation_risk_municipality
        and municipality_beneficiary_of_depopulation_fund
     then $330
     else $0)

  # Art. 4.Uno.aa), párrafo segundo: el incremento acompaña a la cuantía fija —sin residencia en un
  # municipio en riesgo de despoblamiento no hay ni cuantía ni incremento— y solo retribuye el
  # tramo de descendientes que dan derecho al mínimo, de modo que sin ninguno de ellos es $0. La
  # incompatibilidad con las letras a), b) y c) recae solo sobre estos importes adicionales y la
  # resuelve el contribuyente, así que el `scope` publica los dos importes por separado y no los
  # elige (decisión 5, ADR 004 §2).
  label depopulation_descendant_increment_art_4_uno_aa
  definition depopulation_descendant_increment equals
    (if resident_in_depopulation_risk_municipality
        and municipality_beneficiary_of_depopulation_fund
     then $1.00 * descendant_increment
     else $0)
```
