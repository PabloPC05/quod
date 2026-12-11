> Module Catalonia_birth_and_foster_deductions
> Using Fiscal_types

# W2-CT-03 — Deducción por nacimiento o adopción de un hijo o de una hija o por acogimiento (art. 612-1)

Deducción catalana de la cuota íntegra autonómica por nacimiento o adopción de un hijo o de una
hija y por acogimiento familiar de personas menores de edad (art. 612-1 del Decreto Legislativo
1/2024, libro sexto del Código tributario de Catalunya). El módulo fija las tres cuantías del
apartado 1 —300 euros en la declaración conjunta de los progenitores, 150 euros por progenitor en
la declaración individual y 300 euros en la declaración del progenitor de una familia
monoparental—, las aplica por cada hijo o menor que genera la deducción y publica por separado la
rama del nacimiento o adopción y la del acogimiento.

Texto literal copiado sin modificar de `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (norma
`CCAA_CATALUNA` del `sources/MANIFEST.json`, commit `af00db0c3136bc6b6758ca2cd20807994b70f6c2`),
líneas 252 a 264: el artículo entero, con el apartado 1 y sus letras a), b) y c), el apartado 2
(acogimiento familiar de personas menores de edad) y el apartado 3 (incompatibilidad entre la
deducción por adopción y la deducción por acogimiento). Se omite la nota `<small>` de consolidación
que el BOE intercala al final del artículo —la del art. 3.2 del Decreto-ley 5/2025, de 25 de
marzo, con efectos de 1 de enero de 2025—, que es historial de reformas y no texto articulado. El
artículo no aparece entre los preceptos con redacción de 2027 del cuerpo fijado (`sources/README.md`,
riesgo de Cataluña: solo el art. 684-2) y es idéntico en la instantánea `pre2027` de la comunidad.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Cuantías fijas, no umbrales de comparación.** Los 300 euros de las letras a) y c) y los 150
   euros de la letra b) son sumandos de la deducción, no cotas contra las que se compare una base:
   no hay operador de desigualdad que elegir en la tabla §1.1 del
   `docs/ADR/003-convenciones-de-modelado.md` ni frontera de céntimo que desplazar, y por eso el
   ticket no declara `boundary_thresholds`. Los tests fijan el importe exacto de cada supuesto y
   sus dos céntimos vecinos, que es donde se vería un redondeo o una cuantía mal copiada.
2. **Prelación de las tres letras del apartado 1 con `label`/`exception`.** La letra b) es la
   regla general de la declaración individual (150 euros por progenitor) y la letra c) es su
   excepción (300 euros), porque el progenitor de una familia monoparental declara individualmente:
   se encadenan en ese orden y nunca con una condición negativa sobre la regla general
   (`AGENTS.md` §1.2). La letra a) es una regla base propia con la condición complementaria
   —«declaración conjunta de los progenitores»—, de modo que las tres ramas son disjuntas y no hay
   `Conflict` que silenciar: una declaración conjunta no puede ser, a la vez, la declaración
   individual de uno de los progenitores.
3. **La cuantía es por cada hijo o persona acogida.** El texto reformado por el Decreto-ley 5/2025
   fija las cuantías «en los siguientes términos» sin repetir «por cada hijo», y el ADR 005 §11
   confirma la lectura congelada: la deducción se aplica por cada hijo (el Manual de ayuda de Renta
   pide el «número de hijos» en la casilla). La lectura contraria —una sola cuantía por
   declaración— queda como duda abierta en el cierre del ticket, pendiente de contraste con Renta
   WEB, y no se da por resuelta aquí.
4. **El acogimiento del apartado 2 es la misma deducción con las mismas cuantías.** El apartado 3
   declara la deducción por adopción incompatible con la de acogimiento, y esa incompatibilidad no
   deja elección al contribuyente: la misma persona menor de edad no puede generar las dos. Por eso
   no se modela con `label`/`exception` ni como elección del llamador, sino como requisito del
   supuesto: la entrada `fostered_minors_not_adopted_in_period` cuenta solo los menores acogidos que
   no se hayan adoptado en el período, y el adoptado en el período entra únicamente por
   `children_born_or_adopted_in_period`. El contrato se documenta en el comentario de las dos
   entradas (ADR 004 §2).
5. **Un solo producto sobre `money`, sin cadena que arrastrar.** La cuantía legal por hijo ya está
   en `money` y el número de hijos es un entero, así que la deducción es un único producto sin
   división posterior: no hay magnitud compuesta que arrastrar en `decimal` y convertir una sola vez
   (ADR 003 §3.c.1 y §3.d.1). La letra b) ya reparte los 300 euros de la conjunta entre los dos
   progenitores, de modo que tampoco hay prorrateo que aplicar después.
6. **Una deducción en cuota nunca es negativa.** El número de hijos y el de menores acogidos son
   datos del llamador (enteros ≥ 0) y un valor negativo es un error de quien llama, no un supuesto
   regulado (ADR 003 §4.4); aun así los dos contadores se acotan en 0 con `Integer.max of (…, 0)`
   para que el importe de la deducción no herede el signo (ADR 003 §4.1). El cero es el suelo
   legal: sin hijos ni menores acogidos no hay deducción.
7. **Nada más entra como dato.** La norma no remite a ningún índice, acta ni magnitud de otro
   impuesto, así que el módulo no recibe bases, cuotas ni límites de renta: el ámbito subjetivo del
   art. 612-1 es el de los contribuyentes del impuesto y no lleva límite de base imponible.

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cataluna.json`, ticket
`W2-CT-03`, huella `b5f7859a18fd05b94af43fb702cf181d27d0e72533c5fba2430cac5e0fbf7345`). No se
modifica sin pasar por el Planner, y el Coder la reproduce completa y sin cambios.

```catala-metadata
declaration scope CataloniaBirthOrAdoptionDeduction:
  # Art. 612-1.1 del Decreto Legislativo 1/2024: 300 euros en la declaración conjunta de
  # los progenitores (letra a), 150 euros para cada progenitor en la declaración individual
  # (letra b) y 300 euros en la declaración del progenitor de una familia monoparental
  # (letra c).
  input filing_mode content Fiscal_types.FilingMode
  input single_parent_family content boolean
  # Art. 612-1.1 y 2: hijos e hijas nacidos, adoptados o acogidos en el período impositivo.
  input children_born_or_adopted_in_period content integer
  # Art. 612-1.2 y 3: menores en acogimiento familiar, excluidos los adoptados en el
  # período, porque «la deducción por adopción es incompatible con la deducción por
  # acogimiento».
  input fostered_minors_not_adopted_in_period content integer
  # Cuantías del apartado 1, en `money` y sin prorrateo posterior: la letra b) ya reparte
  # los 300 euros de la conjunta entre los dos progenitores.
  internal joint_declaration_amount content money
  internal individual_declaration_amount content money
  internal single_parent_family_amount content money
  internal amount_per_child content money
  internal children_generating_deduction content integer
  output birth_or_adoption_deduction content money
  output foster_care_deduction content money
```

## Artículo 612-1. Deducción por nacimiento o adopción de un hijo o de una hija o por acogimiento.

1\. Los contribuyentes pueden aplicarse una deducción por nacimiento o adopción de un hijo o de una hija, en los siguientes términos:

a) En la declaración conjunta de los progenitores, la deducción es de 300 euros.

b) En la declaración individual, la deducción de cada uno de los progenitores es de 150 euros.

c) En la declaración del progenitor o progenitora de una familia monoparental, la deducción es de 300 euros.

2\. La misma deducción es aplicable en caso de acogimiento familiar de personas menores de edad. El acogimiento debe haberse acordado de conformidad con lo que establece la Ley 14/2010, de 27 de mayo, de los derechos y las oportunidades en la infancia y la adolescencia.

3\. La deducción por adopción es incompatible con la deducción por acogimiento.

Las tres cuantías del apartado 1 dependen de la modalidad de tributación y, en la declaración
individual, de si el contribuyente es el progenitor de una familia monoparental; el número de hijos
o de menores acogidos multiplica la cuantía que resulte. El apartado 2 no añade ninguna cuantía
propia: extiende el apartado 1 al acogimiento familiar de personas menores de edad, de modo que el
acogido en el período usa la misma tabla de importes. El apartado 3 impide que una misma persona
adoptada en el período compute además como acogida, y ese requisito entra en el contrato de la
entrada de los menores acogidos.

```catala
scope CataloniaBirthOrAdoptionDeduction:
  # Art. 612-1.1.a): «En la declaración conjunta de los progenitores, la deducción es de
  # 300 euros».
  definition joint_declaration_amount equals $300

  # Art. 612-1.1.b): «En la declaración individual, la deducción de cada uno de los
  # progenitores es de 150 euros».
  definition individual_declaration_amount equals $150

  # Art. 612-1.1.c): «En la declaración del progenitor o progenitora de una familia
  # monoparental, la deducción es de 300 euros».
  definition single_parent_family_amount equals $300

  # La cuantía del apartado 1 se aplica por cada hijo o hija (ADR 005 §11). Un contador
  # negativo es un error de quien llama (ADR 003 §4.4), pero el importe de una deducción en
  # cuota nunca es negativo (ADR 003 §4.1), así que se acota en 0 y no propaga el signo.
  definition children_generating_deduction equals
    Integer.max of (children_born_or_adopted_in_period, 0)

  # Art. 612-1.1.a): regla base de la declaración conjunta de los progenitores, con su
  # condición propia y complementaria de la letra b): una declaración conjunta no es la
  # declaración individual de uno de los progenitores, así que las ramas no se solapan.
  label joint_declaration_art_612_1_1_a
  definition amount_per_child
  under condition filing_mode = Joint
  consequence equals joint_declaration_amount

  # Art. 612-1.1.b): regla general de la declaración individual, 150 euros por progenitor.
  label individual_declaration_art_612_1_1_b
  definition amount_per_child
  under condition filing_mode = Individual
  consequence equals individual_declaration_amount

  # Art. 612-1.1.c): excepción de la letra b) —el progenitor de una familia monoparental
  # declara individualmente y la letra c) le devuelve la cuantía entera—, encadenada en el
  # orden del texto y sin condición negativa sobre la regla general (AGENTS.md §1.2). La
  # modalidad individual forma parte del supuesto de la letra c) y no es un atajo: la
  # declaración de una familia monoparental no tiene otro progenitor con quien presentarla
  # conjuntamente.
  label single_parent_family_art_612_1_1_c
  exception individual_declaration_art_612_1_1_b
  definition amount_per_child
  under condition single_parent_family and filing_mode = Individual
  consequence equals single_parent_family_amount

  # Art. 612-1.1 y 2: la cuantía por hijo del apartado 1 en la rama del nacimiento o
  # adopción. Un único producto sobre `money` y ninguna división posterior: no hay cadena
  # compuesta que arrastrar en `decimal` (ADR 003 §3.c.1 y §3.d.1).
  definition birth_or_adoption_deduction equals
    amount_per_child * (decimal of children_generating_deduction)

  # Art. 612-1.2: el acogimiento familiar de personas menores de edad genera la misma
  # deducción con las mismas cuantías. El acotado en 0 protege el signo del importe
  # (ADR 003 §4.1) y la entrada ya excluye a los adoptados en el período, porque las dos
  # deducciones son incompatibles (art. 612-1.3).
  definition foster_care_deduction equals
    amount_per_child
    * (decimal of (Integer.max of (fostered_minors_not_adopted_in_period, 0)))
```
