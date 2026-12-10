> Module Galicia_family_deductions

# Decreto Legislativo 1/2011 (Galicia) — Artículos 5.Tres y 5.Cuatro. Deducción para familias con hijos e hijas y deducción por acogimiento

Dos deducciones de la cuota íntegra autonómica gallega sobre la misma materia, la familia con
hijos: la del art. 5.Tres, que retribuye tener dos descendientes con derecho al mínimo por
descendientes o poseer el título de familia numerosa, y la del art. 5.Cuatro, que retribuye el
acogimiento familiar de menores.

Texto literal copiado sin modificar de `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (norma
`CCAA_GALICIA` del `sources/MANIFEST.json`, commit `0cf377100bb14930bea220ecc7128940ffb15f5a`,
líneas 311 a 335). El artículo no trae en este tramo ninguna nota de consolidación `<small>`, así
que no hay nada que excluir.

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **«Tenga dos descendientes» son exactamente dos (art. 5.Tres.1).** Corregido por el Integrador en
   la auditoría *streaming*: el Manual práctico de la AEAT (Renta 2025, deducciones autonómicas de
   Galicia, «Por familias con dos hijos/as») dice que la deducción «está pensada para familias con dos
   hijos», y con más hijos el art. 5.Tres.2 (familia numerosa) es el supuesto aplicable; las dos son
   incompatibles (art. 5.Tres.4). El Coder había leído «dos o más».
2. **Incremento de la letra b) del número 2 (ADR 004 §1).** «En el resto de los casos, la deducción
   se incrementará en 250 euros adicionales por cada hijo/a» se lee como la cuantía de la letra a)
   que corresponda a la categoría del título —250 euros, o 400 con categoría especial— más 250
   euros por cada hijo que exceda de dos: tres hijos son 500 euros y tres hijos con categoría
   especial 650. «La deducción» que se incrementa es la de la letra a) y «adicionales» son los
   hijos que esa letra no cubre; la lectura «250 más 250 por todos los hijos» contaría dos veces el
   importe de los dos primeros. El ADR 004 sustituye en esto la lectura que quedó anotada en el
   comentario de la `catala-metadata` congelada, que no se toca.
3. **Incompatibilidad (art. 5.Tres.4) y elección del contribuyente (ADR 004 §2).** Las dos
   deducciones del apartado son incompatibles entre sí, pero el `scope` publica las dos por
   separado y no elige: la elección es del contribuyente y el llamador entrega `$0` en la que no
   aplique al llevarlas al cierre del art. 77.1.b). No hay aquí ningún conflicto que silenciar con
   condiciones negativas (`AGENTS.md` §1.2).
4. **Duplicación por discapacidad (art. 5.Tres.1 y 2, párrafos segundos).** «Un grado de
   discapacidad igual o superior al 65 %» duplica la deducción del contribuyente y la de los
   descendientes con derecho a ella. El grado es un hecho acreditado que entra como dato del
   llamador (art. 5.Uno y art. 3.Tres), y el factor 2 se compone con el prorrateo en un solo
   coeficiente `decimal` (ADR 003 §3.d.1).
5. **Prorrateo por partes iguales (art. 5.Tres.3 y art. 5.Cuatro, párrafo tercero).**
   `sharing_share` es `1 / contribuyentes`; el llamador pasa 1 cuando no hay prorrateo, y en el
   acogimiento solo lo usa en el supuesto del párrafo tercero —acogimiento por matrimonios o
   parejas de hecho, en declaración individual—, porque fuera de él la deducción no se reparte.
6. **El acogimiento preadoptivo adoptado en el período no da derecho (art. 5.Cuatro, párrafo
   segundo).** El hecho entra como booleano del llamador y excluye la deducción del período; el
   precepto no distingue por menor y el dato congelado tampoco, así que el llamador cuenta en
   `fostered_minors_count` solo los menores que generan el derecho.
7. **Redondeo único (ADR 003 §3.d.1 y AGENTS.md §5.4).** Las cuantías legales son 250, 400 y 300
   euros; el incremento por hijo, la duplicación y el prorrateo se componen **en `decimal`** y se
   convierten a `money` una sola vez con `$1.00 * (…)`, de modo que no hay dos productos ni dos
   divisiones encadenados sobre `money`.
8. **Precondiciones del llamador (ADR 003 §4.4).** Los recuentos son no negativos, el número de
   contribuyentes que comparten la deducción es al menos 1 —el módulo lo acota a 1 antes de
   dividir para que un dato fuera de contrato no llegue nunca al denominador— y la categoría
   especial del título solo puede venir marcada junto al título. Un dato fuera de estos dominios
   es un error de quien llama, no un supuesto regulado.

## Artículo 5.Tres. Deducción para familias con hijos e hijas.

Tres. Deducción para familias con hijos e hijas.

1\. El contribuyente que, en la fecha de devengo del impuesto, tenga dos descendientes que generen a su favor el derecho a la aplicación del correspondiente mínimo por descendientes establecido por la normativa reguladora del impuesto, podrá deducir de la cuota íntegra autonómica la cantidad de 250 euros.

En caso de que el contribuyente o alguno de los descendientes que den derecho a aplicar esta deducción tenga un grado de discapacidad igual o superior al 65 %, la deducción anterior se duplicará.

2\. El contribuyente que, en la fecha de devengo del impuesto, posea el título de familia numerosa podrá deducir de la cuota íntegra autonómica:

a) en caso de que se trate de familias de hasta dos hijos/as, 250 euros, salvo que disfruten del título de categoría especial, en cuyo caso será de 400 euros.

b) en el resto de los casos, la deducción se incrementará en 250 euros adicionales por cada hijo/a.

En caso de que el contribuyente o alguno de los descendientes que den derecho a aplicar esta deducción tenga un grado de discapacidad igual o superior al 65 %, las deducciones anteriores se duplicarán.

3\. Cuando más de un contribuyente tenga derecho a la aplicación de las deducciones previstas en este apartado respecto de los mismos descendientes, su importe será prorrateado entre ellos por partes iguales.

4\. Las deducciones previstas en este apartado son incompatibles entre sí.

## Artículo 5.Cuatro. Deducción por acogimiento.

Cuatro. Deducción por acogimiento.

Los contribuyentes podrán deducir de la cuota íntegra autonómica la cantidad de 300 euros por cada menor en régimen de acogimiento familiar simple, permanente, provisional o preadoptivo, administrativo o judicial, formalizado por el órgano competente en materia de menores de la Xunta de Galicia.

No dará lugar a esta deducción el supuesto de acogimiento familiar preadoptivo cuando se produzca la adopción de la menor o del menor durante el período impositivo, sin perjuicio de la aplicación, en su caso, de la deducción por adopción.

En el caso de acogimiento de menores por matrimonios o por las parejas de hecho a que se refiere la disposición adicional tercera de la Ley 2/2006, de 14 de junio, de derecho civil de Galicia, el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos, si optan por la declaración individual.

## Los dos `scope` del ticket

```catala-metadata
declaration scope GaliciaChildrenFamilyDeduction:
  # Art. 5.Tres.1: «tenga dos descendientes que generen a su favor el derecho a la
  # aplicación del correspondiente mínimo por descendientes».
  input descendants_generating_allowance content integer
  # Art. 5.Tres.2: título de familia numerosa y su categoría especial.
  input large_family_title content boolean
  input large_family_special_category content boolean
  input qualifying_children_count content integer
  # Art. 5.Tres.1 y 2, párrafos segundos: «un grado de discapacidad igual o superior al
  # 65 %».
  input taxpayer_or_descendant_disability_at_least_65 content boolean
  # Art. 5.Tres.3: «su importe será prorrateado entre ellos por partes iguales».
  input taxpayers_sharing_deduction content integer
  # Lectura de la letra b) del número 2: la deducción de familia numerosa de tres o más
  # hijos es 250 euros más 250 por cada hijo. Queda como duda abierta del fragmento.
  internal disability_coefficient content decimal
  internal sharing_share content decimal
  # El apartado 4 declara incompatibles entre sí las deducciones de este apartado: se
  # calculan las dos y el llamador entrega $0 en la que no aplique (art. 77.1.b).
  output two_descendants_family_deduction content money
  output large_family_deduction content money

declaration scope GaliciaFosterCareDeduction:
  # Art. 5.Cuatro: «la cantidad de 300 euros por cada menor en régimen de acogimiento
  # familiar simple, permanente, provisional o preadoptivo, administrativo o judicial».
  input fostered_minors_count content integer
  # Art. 5.Cuatro, párrafo segundo: el acogimiento preadoptivo no da derecho cuando se
  # produce la adopción del menor durante el período impositivo.
  input preadoptive_fostered_minors_adopted_in_period content integer
  # Art. 5.Cuatro, párrafo tercero: prorrateo «por partes iguales» entre los cónyuges o
  # miembros de la pareja de hecho en declaración individual.
  input taxpayers_sharing_deduction content integer
  internal sharing_share content decimal
  output foster_care_deduction content money
```

## Artículo 5.Tres. Las dos deducciones por hijos e hijas

La regla base del número 1 y la del número 2 se encadenan con `label` y `exception` en el orden del
texto: la ausencia de los supuestos legales deja la deducción en `$0` y cada supuesto positivo es
excepción de la anterior. Ninguna condición niega a otra: la letra a) y la letra b) del número 2
son disjuntas por el propio texto («hasta dos hijos/as» frente al «resto de los casos») y el ADR
003 §1.2.5 no deja ningún hueco sin cubrir entre ellas.

```catala
scope GaliciaChildrenFamilyDeduction:
  # Art. 5.Tres.3: prorrateo «por partes iguales» entre los contribuyentes con derecho
  # sobre los mismos descendientes. El número de contribuyentes se acota a 1 antes de
  # dividir: es una precondición del llamador (ADR 003 §4.4) y el cero no puede llegar
  # nunca al denominador.
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 5.Tres.1 y 2, párrafos segundos: el grado de discapacidad igual o superior al
  # 65 % del contribuyente o de alguno de los descendientes con derecho duplica la
  # deducción. El factor se arrastra en `decimal` y se compone con el prorrateo en un
  # único producto: un solo redondeo final (ADR 003 §3.d.1).
  definition disability_coefficient equals
    (if taxpayer_or_descendant_disability_at_least_65 then 2.0 else 1.0)

  # Art. 5.Tres.1: sin dos descendientes que generen el derecho al mínimo por
  # descendientes no hay deducción. La regla base no niega la excepción: es el supuesto
  # que el precepto deja sin derecho.
  label no_two_descendants_art_5_tres_1
  definition two_descendants_family_deduction equals $0

  # Art. 5.Tres.1: «podrá deducir de la cuota íntegra autonómica la cantidad de 250
  # euros». «Dos descendientes» son exactamente dos: el Manual práctico de la AEAT
  # (Renta 2025, deducciones autonómicas de Galicia, «Por familias con dos hijos/as»)
  # dice que la deducción «está pensada para familias con dos hijos». Corregido por el
  # Integrador en la auditoría streaming (el Coder había leído «dos o más»).
  label two_descendants_art_5_tres_1
  exception no_two_descendants_art_5_tres_1
  definition two_descendants_family_deduction
  under condition descendants_generating_allowance = 2
  consequence equals $1.00 * (250.00 * sharing_share * disability_coefficient)

  # Art. 5.Tres.2: «El contribuyente que (…) posea el título de familia numerosa podrá
  # deducir». Sin título no hay deducción, y esa es la regla base de este apartado.
  label no_large_family_title_art_5_tres_2
  definition large_family_deduction equals $0

  # Art. 5.Tres.2.a): «en caso de que se trate de familias de hasta dos hijos/as, 250
  # euros, salvo que disfruten del título de categoría especial, en cuyo caso será de
  # 400 euros». «Familias de hasta dos hijos/as» exige al menos uno: el título de familia
  # numerosa no se expide sin hijos y un contador a 0 o negativo es un dato fuera de
  # dominio que no puede cobrar la cuantía de la letra a) (ADR 003 §4.4). El tramo queda
  # cerrado por abajo y por arriba, de modo que los dos supuestos del número 2 son
  # excluyentes y no hay `Conflict` entre las letras a) y b).
  label up_to_two_children_art_5_tres_2_a
  exception no_large_family_title_art_5_tres_2
  definition large_family_deduction
  under condition
    large_family_title
    and qualifying_children_count >= 1
    and qualifying_children_count <= 2
  consequence equals
    $1.00 * ((if large_family_special_category then 400.00 else 250.00)
             * sharing_share * disability_coefficient)

  # Art. 5.Tres.2.b) y ADR 004 §1: «en el resto de los casos, la deducción se
  # incrementará en 250 euros adicionales por cada hijo/a». El importe es la cuantía de
  # la letra a) que corresponde a la categoría del título más 250 euros por cada hijo
  # que exceda de dos (tres hijos, 500; tres con categoría especial, 650). El incremento
  # se compone en `decimal` antes del prorrateo y de la duplicación: un solo redondeo.
  label rest_of_cases_art_5_tres_2_b
  exception up_to_two_children_art_5_tres_2_a
  definition large_family_deduction
  under condition large_family_title and (qualifying_children_count > 2)
  consequence equals
    $1.00 * (((if large_family_special_category then 400.00 else 250.00)
              + (250.00 * (decimal of (qualifying_children_count - 2))))
             * sharing_share * disability_coefficient)
```

## Artículo 5.Cuatro. Deducción por acogimiento

```catala
scope GaliciaFosterCareDeduction:
  # Art. 5.Cuatro, párrafo tercero: prorrateo «por partes iguales» en la declaración de
  # cada uno de los cónyuges o miembros de la pareja de hecho, si optan por la
  # declaración individual. Fuera de ese supuesto el llamador pasa 1. Se acota a 1 antes
  # de dividir, como en el art. 5.Tres.3 (ADR 003 §4.4).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 5.Cuatro: «la cantidad de 300 euros por cada menor en régimen de acogimiento
  # familiar simple, permanente, provisional o preadoptivo, administrativo o judicial».
  label foster_care_art_5_cuatro
  # Art. 5.Cuatro, párrafo segundo: «No dará lugar a esta deducción el supuesto de
  # acogimiento familiar preadoptivo cuando se produzca la adopción de la menor o del
  # menor durante el período impositivo». La exclusión es por cada menor adoptado (en
  # singular), así que se descuentan los adoptados del número de acogidos; los contadores
  # negativos no tienen sentido legal y se acotan en cero (auditoría streaming).
  definition foster_care_deduction equals
    $1.00 * (300.00
      * (decimal of (Integer.max of (
          (Integer.max of (fostered_minors_count, 0))
          - (Integer.max of (preadoptive_fostered_minors_adopted_in_period, 0)), 0)))
      * sharing_share)
```
