> Module Madrid_birth_and_adoption_deductions
> Using Fiscal_types

# W2-M-05 — Deducción por nacimiento o adopción de hijos y por adopción internacional (arts. 4 y 5)

Texto literal copiado sin modificar de `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`
(`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2010, de 21 de octubre, del Consejo de Gobierno, por
el que se aprueba el Texto Refundido de las Disposiciones Legales de la Comunidad de Madrid en
materia de tributos cedidos por el Estado. Se copia la redacción vigente en 2026 y se omiten las
notas `<small>` de consolidación (historial de reformas), que no forman parte del texto articulado.
La última modificación de los dos artículos es la del art. único.6 y 7 de la Ley 13/2023, de 15 de
diciembre, con efectos desde el 1 de enero de 2023, y el fichero no contiene texto posterior en el
cuerpo (`sources/README.md`).

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-05`, huella
`38dd7e29e69b0cb5dd62c94d8826bbae67501566cc9c83afa1931de88c1ab9f3`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration scope MadridBirthOrAdoptionDeduction:
  # Art. 4.1 y 4.2: 721,70 euros por hijo nacido o adoptado, duplicados en el
  # primer período cuando el parto o la adopción es múltiple.
  input children_count content integer
  input multiple_birth_or_adoption content boolean
  input first_period content boolean
  input lives_with_both_parents content boolean
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  # Art. 18.1, párrafos segundo y tercero: límites de base imponible del art. 4.
  input article_4_income_limit_met content boolean
  input family_unit_income_limit_met content boolean
  internal amount_coefficient content decimal
  output birth_or_adoption_deduction content money

declaration scope MadridInternationalAdoptionDeduction:
  # Art. 5.1 y 5.3: 721,70 euros por hijo adoptado, incrementados un 50 %
  # cuando convive con ambos padres adoptivos.
  input adopted_children_count content integer
  input lives_with_both_adoptive_parents content boolean
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  internal amount_coefficient content decimal
  output international_adoption_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Cuantías fijas, no umbrales de comparación.** Los 721,70 euros del art. 4.1 y del art. 5.1 y el
   50 % del art. 5.3 son sumandos y multiplicadores del importe legal, no cotas contra las que se
   compare una base: no hay operador de desigualdad que elegir ni frontera de céntimo que desplazar
   (la tabla de `docs/ADR/003-convenciones-de-modelado.md` §1.1 no tiene aquí nada que traducir). Lo
   que fija el módulo es el importe exacto que resulta de cada supuesto.
2. **Un solo redondeo (ADR 003 §3.c.1 y §3.d.1).** El número de hijos, el incremento del art. 4.2 o
   del art. 5.3 y el prorrateo del art. 4.3 o del art. 5.3 se componen **en `decimal`** en el
   interno `amount_coefficient`; el importe legal se obtiene con un único producto sobre `money`
   (`$721.70 * amount_coefficient`), que es el único punto de la cadena que redondea al céntimo. Dos
   productos o divisiones encadenados sobre `money` redondearían dos veces y se apartarían del
   céntimo de la AEAT.
3. **El incremento del art. 4.2 es una excepción, no una resta.** «Se incrementará en 721,70 euros
   por cada hijo» equivale a duplicar la cuantía del primer período, de modo que el coeficiente que
   multiplica a los 721,70 euros pasa de 1 a 2 por hijo. Se modela con `label` y `exception` sobre la
   regla general del art. 4.1, como manda `AGENTS.md` §1.2, y no con una condición negativa.
4. **El prorrateo exige convivencia con los dos progenitores y tributación individual.** El art. 4.3
   prorratea «cuando los hijos nacidos o adoptados convivan con ambos progenitores … si optaran por
   tributación individual», y el art. 5.3 repite la regla con los padres adoptivos. Por tanto el
   divisor del prorrateo solo se aplica con `lives_with_both_parents` (o
   `lives_with_both_adoptive_parents`) **y** `Fiscal_types.FilingMode.Individual`; en tributación
   conjunta, o cuando convive un solo progenitor, la deducción es única.
5. **`taxpayers_sharing_deduction` es una precondición (entero ≥ 1).** La división se protege con
   `Integer.max of (…, 1)`, igual que `Minimo_personal` y `Madrid_taxpayer_and_ascendants_minimum`,
   para que un valor fuera de contrato no divida por cero (clase `zero_divisor` del ticket). Un
   prorrateo entre tres contribuyentes con un solo hijo da 240,57 euros (240,5666… antes del único
   redondeo), no 240,56. `children_count` y `adopted_children_count` son también precondiciones
   (enteros ≥ 0) y, además, se acotan con `Integer.max of (…, 0)` en las cuatro ramas del
   `amount_coefficient` —las dos del art. 4 y las dos del art. 5—: un número negativo de hijos es un
   error de quien llama, pero el importe de una deducción en cuota nunca es negativo (ADR 003 §4.1) y
   en la rama del art. 4.2 el factor 2,0 del incremento amplificaría el signo. El recorte no toca el
   prorrateo del art. 4.3 ni del art. 5.3 ni las excepciones de los límites del art. 18.1.
6. **Los límites de base imponible del art. 18.1 no se recalculan aquí.** Llegan como los booleanos
   `article_4_income_limit_met` (párrafo segundo: 30.930 euros individuales y 37.322,20 conjuntos) y
   `family_unit_income_limit_met` (párrafo tercero: 61.860 euros de suma de bases de la unidad
   familiar) de `Madrid_deduction_limits.MadridDeductionsIncomeLimits`, ticket W2-M-17. Este módulo
   los aplica como excepción de la regla general, nunca como condición negativa de la regla base.
7. **El `not` de las dos excepciones no silencia ningún `Conflict`.** `AGENTS.md` §1.2 prohíbe usar
   una condición negativa para esquivar un `Conflict` entre dos reglas que pueden concurrir. Aquí no
   hay dos supuestos legales que se solapen: el booleano de entrada ya es, por su nombre y por su
   contrato, el resultado del test del precepto, y la excepción es la otra rama del mismo test —«no
   sea superior a» en el párrafo segundo y «no se tendrá derecho … cuando … sea superior a» en el
   párrafo tercero—. Las dos excepciones se encadenan en el orden del texto (ADR 003 §4.3).
8. **El art. 5 es compatible con el art. 4 (art. 5.2).** No hay `exception` ni exclusión entre los dos
   *scope*: un mismo hijo adoptado internacionalmente genera la deducción del art. 5 y, si procede, la
   del art. 4. La compatibilidad se cierra en el integrador autonómico, que suma las dos salidas.
9. **El art. 5 no tiene límite de base imponible.** El art. 18.1 solo somete a límite las deducciones
   de los arts. 4, 6, 7 y 8, de modo que el *scope* de la adopción internacional no recibe los
   booleanos de límite.

## Artículo 4. Deducción por nacimiento o adopción de hijos.

1\. Los contribuyentes podrán deducir 721,70 euros por cada hijo nacido o adoptado tanto en el período impositivo en el que se produzca el nacimiento o la adopción como en cada uno de los dos períodos impositivos siguientes.

2\. En el caso de partos o adopciones múltiples la cuantía correspondiente al primer período impositivo en que se aplique la deducción se incrementará en 721,70 euros por cada hijo.

3\. Solo tendrán derecho a practicar la deducción los padres que convivan con los hijos nacidos o adoptados. Cuando los hijos nacidos o adoptados convivan con ambos progenitores el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos si optaran por tributación individual.

El art. 4.1 fija la cuantía por hijo —721,70 euros— y el período en que se aplica (el del nacimiento o
adopción y los dos siguientes). El dato temporal entra como `first_period`, que el llamador marca
cuando el período impositivo es el primero en que se practica la deducción; el módulo no reconstruye
la serie de tres ejercicios porque el art. 4.1 no fija ninguna regla de cómputo que este *scope*
pueda resolver con los datos de un solo ejercicio. «Partos o adopciones múltiples» entra como
`multiple_birth_or_adoption`, y el número de hijos como `children_count`.

```catala
scope MadridBirthOrAdoptionDeduction:
  # Art. 4.3, segundo inciso: el importe «se prorrateará por partes iguales en la
  # declaración de cada uno de ellos si optaran por tributación individual», de modo que
  # el prorrateo solo opera cuando los hijos conviven con ambos progenitores y la
  # modalidad es individual; en tributación conjunta, o con un solo progenitor, la
  # deducción es única. El número de contribuyentes con derecho es una precondición
  # (entero ≥ 1) y se acota a 1 para que ningún valor fuera de contrato divida por cero.
  label amount_coefficient_art_4_1
  definition amount_coefficient equals
    (decimal of (Integer.max of (children_count, 0)))
    / (decimal of (if lives_with_both_parents and filing_mode = Individual
                   then Integer.max of (taxpayers_sharing_deduction, 1)
                   else 1))

  # Art. 4.2: en partos o adopciones múltiples la cuantía del primer período «se
  # incrementará en 721,70 euros por cada hijo», esto es, se duplica: el coeficiente que
  # multiplica a la cuantía del art. 4.1 pasa de 1 a 2 por hijo. Es una excepción de la
  # regla general del art. 4.1 y no una resta ni una condición negativa (AGENTS.md §1.2).
  label multiple_birth_or_adoption_increase_art_4_2
  exception amount_coefficient_art_4_1
  definition amount_coefficient
  under condition multiple_birth_or_adoption and first_period
  consequence equals
    2.0 * (decimal of (Integer.max of (children_count, 0)))
      / (decimal of (if lives_with_both_parents and filing_mode = Individual
                     then Integer.max of (taxpayers_sharing_deduction, 1)
                     else 1))

  # Art. 4.1: 721,70 euros por cada hijo nacido o adoptado. Es el único producto sobre
  # `money` de la cadena —el coeficiente ya lleva el número de hijos, el incremento del
  # art. 4.2 y el prorrateo del art. 4.3 en `decimal`—, así que la conversión a `money`
  # redondea una sola vez (ADR 003 §3.c.1).
  label birth_or_adoption_deduction_art_4_1
  definition birth_or_adoption_deduction equals $721.70 * amount_coefficient

  # Art. 18.1, párrafo segundo: «Solo tendrán derecho a la aplicación de la deducción
  # establecida en el artículo 4 los contribuyentes cuya base imponible … no sea superior
  # a 30.930 euros en tributación individual o a 37.322,20 euros en tributación conjunta».
  # El límite llega ya resuelto desde `Madrid_deduction_limits.MadridDeductionsIncomeLimits`
  # (ticket W2-M-17). El `not` no esquiva ningún `Conflict`: la entrada es el resultado del
  # test del precepto y esta excepción es su otra rama («no sea superior a»).
  label article_4_income_limit_art_18_1
  exception birth_or_adoption_deduction_art_4_1
  definition birth_or_adoption_deduction
  under condition not article_4_income_limit_met
  consequence equals $0

  # Art. 18.1, párrafo tercero: «Sin perjuicio de los límites generales establecidos en los
  # párrafos anteriores, no se tendrá derecho a la aplicación de las deducciones contenidas
  # en los artículos 4 y 8 cuando la suma de las bases imponibles de todos los miembros de la
  # unidad familiar de la que el contribuyente pueda formar parte sea superior a 61.860
  # euros». Es un límite independiente del anterior y se encadena como excepción del suyo,
  # en el orden del texto y sin hermanar dos reglas que pueden concurrir (ADR 003 §4.3).
  label family_unit_income_limit_art_18_1
  exception article_4_income_limit_art_18_1
  definition birth_or_adoption_deduction
  under condition not family_unit_income_limit_met
  consequence equals $0
```

## Artículo 5. Deducción por adopción internacional de niños.

1\. En el supuesto de adopción internacional, los contribuyentes podrán deducir 721,70 euros por cada hijo adoptado en el período impositivo.

Se entenderá que la adopción tiene carácter internacional cuando así resulte de las normas y convenios aplicables a esta materia.

2\. Esta deducción es compatible con la deducción por nacimiento o adopción de hijos regulada en el artículo 4 de esta ley.

3\. Cuando el niño adoptado conviva con ambos padres adoptivos el importe de la deducción se incrementará en un 50 % sobre la cifra establecida en los apartados anteriores, y se prorrateará por partes iguales en la declaración de cada uno de ellos si optaran por tributación individual.

El art. 5.1 fija la cuantía por hijo adoptado —721,70 euros— en el período impositivo y remite a las
normas y convenios aplicables para calificar la adopción como internacional, calificación que no está
en `sources/` y que el llamador aporta ya resuelta al decidir si el hijo es adoptado
internacionalmente: el número de esos hijos entra como `adopted_children_count`. El art. 5.3 añade el
incremento del 50 %, que da 1.082,55 euros por hijo antes del prorrateo, y repite la regla de
prorrateo del art. 4.3. El art. 5.2 no crea ninguna regla de exclusión: las dos deducciones son
compatibles y se suman fuera de este módulo.

```catala
scope MadridInternationalAdoptionDeduction:
  # Art. 5.3, segundo inciso: el importe «se prorrateará por partes iguales en la declaración
  # de cada uno de ellos si optaran por tributación individual», de modo que el prorrateo solo
  # opera cuando el niño adoptado convive con ambos padres adoptivos y la modalidad es
  # individual. El número de contribuyentes con derecho es precondición (entero ≥ 1) y se acota
  # a 1 para no dividir por cero.
  label amount_coefficient_art_5_1
  definition amount_coefficient equals
    (decimal of (Integer.max of (adopted_children_count, 0)))
    / (decimal of (if lives_with_both_adoptive_parents and filing_mode = Individual
                   then Integer.max of (taxpayers_sharing_deduction, 1)
                   else 1))

  # Art. 5.3: cuando el niño adoptado convive con ambos padres adoptivos el importe «se
  # incrementará en un 50 % sobre la cifra establecida en los apartados anteriores»: 721,70
  # euros × 1,5 = 1.082,55 euros por hijo antes del prorrateo. El incremento se compone en
  # `decimal`, sin redondeo intermedio, y es excepción de la regla general del art. 5.1
  # (AGENTS.md §1.2).
  label both_adoptive_parents_increase_art_5_3
  exception amount_coefficient_art_5_1
  definition amount_coefficient
  under condition lives_with_both_adoptive_parents
  consequence equals
    1.5 * (decimal of (Integer.max of (adopted_children_count, 0)))
      / (decimal of (if lives_with_both_adoptive_parents and filing_mode = Individual
                     then Integer.max of (taxpayers_sharing_deduction, 1)
                     else 1))

  # Art. 5.1: 721,70 euros por cada hijo adoptado en el período impositivo, con el incremento
  # del art. 5.3 y el prorrateo ya compuestos en `decimal`. Único producto sobre `money`, con
  # un solo redondeo al céntimo (ADR 003 §3.c.1).
  definition international_adoption_deduction equals $721.70 * amount_coefficient
```
