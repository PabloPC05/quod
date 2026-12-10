> Module Galicia_birth_deduction
> Using Fiscal_types

# Decreto Legislativo 1/2011 (Galicia) — Artículo 5.Dos. Deducción por nacimiento o adopción de hijos

Deducción de la cuota íntegra autonómica gallega por cada hijo nacido o adoptado en el período
impositivo, con la cuantía base escalonada por la base imponible total menos los mínimos personal y
familiar, el incremento del 20 % de los residentes en municipios pequeños o fusionados, la
duplicación por discapacidad del hijo y el reparto entre los progenitores.

Texto literal copiado sin modificar de `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (norma
`CCAA_GALICIA` del `sources/MANIFEST.json`, commit `0cf377100bb14930bea220ecc7128940ffb15f5a`).

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **El `scope` se invoca por cada hijo que cumpla la convivencia.** El art. 5.Dos.1 exige que el
   hijo «conviva con el contribuyente en la fecha de devengo del impuesto» y el art. 5.Uno deja la
   práctica de la deducción condicionada «a la justificación documental adecuada y suficiente del
   supuesto de hecho». La convivencia, la fecha de devengo (art. 61.3.ª LIRPF) y la justificación
   son precondiciones del llamador: el módulo recibe ya resuelto el dato de cada hijo y no
   reclasifica a nadie (ADR 003 §4.4).
2. **Los dos tramos de renta son exhaustivos y contiguos.** El art. 5.Dos.1.a) concede 300 euros
   con base «mayor o igual de 22.000,01 euros» y el 1.b) 360 euros con base «menor o igual a
   22.000 euros». Como `money` tiene exactamente dos decimales no existe ninguna base entre 22.000 y
   22.000,01, así que las dos condiciones cubren todo el dominio sin hueco y sin solape (ADR 003
   §1.2 y §1.1: «igual o superior» es `>=` e «igual o inferior» es `<=`).
3. **El techo de 31.000 euros solo existe en los dos períodos siguientes.** El art. 5.Dos.2.a)
   acota su tramo superior con «comprendida entre 22.000,01 y 31.000 euros» —extremos cerrados,
   ADR 003 §1.2—, de modo que por encima de 31.000 euros no hay deducción en los períodos 1 y 2. El
   art. 5.Dos.1.a) no fija techo alguno para el período del nacimiento o adopción: allí los 300
   euros no tienen límite superior. El apartado 2 llega como `periods_since_birth_or_adoption`
   (0 = período del nacimiento o adopción; 1 y 2 = los dos siguientes); el módulo no calcula plazos,
   la fecha del hecho la aporta el llamador.
4. **El parto múltiple solo incrementa el tramo superior del apartado 1.** La frase «En caso de
   parto múltiple, esta deducción ascenderá a 360 euros por cada hijo» está únicamente en la letra
   a) del apartado 1: el art. 5.Dos.2.a), que el legislador redacta de nuevo, no la reproduce, y el
   apartado 2 fija sus cuantías «según las siguientes cuantías y límites de renta». Se aplica por
   tanto la letra del texto y no se extiende el incremento a los dos períodos siguientes. La
   deducción es por cada hijo, así que el llamador invoca el `scope` una vez por cada nacido.
5. **El ordinal del hijo lo aporta el llamador.** «El segundo hijo» y «el tercer hijo o siguientes»
   del art. 5.Dos.1.b) y 2.b) fijan una cuantía distinta por la posición del hijo entre los que
   generan el derecho, pero ni el art. 5.Dos ni el art. 58.1 LIRPF dicen cómo se ordenan: el módulo
   recibe `child_position_among_qualifying_children` ya contado por el llamador, igual que hace
   `Galicia_minimum` con el ordinal de los descendientes.
6. **Discapacidad del hijo (apartado 4).** «Un grado de discapacidad igual o superior al 33 %» es,
   en los términos del art. 60.3 LIRPF, ser persona con discapacidad: `Fiscal_types.DisabilityLevel`
   distinto de `None` (`Between33And65` y `AtLeast65`). La duplicación alcanza a «las cuantías
   fijadas por esta deducción», es decir a la cuantía base ya incrementada por el último párrafo del
   apartado 1.
7. **Incremento del 20 %, duplicación y prorrateo en un solo redondeo.** El incremento del último
   párrafo del apartado 1, la duplicación del apartado 4 y el reparto «por partes iguales» del
   apartado 3 se componen en `decimal` —`increment_coefficient` y `sharing_share`— y se aplican a la
   cuantía base con un único producto que se convierte a `money` una sola vez, con `$1.00 * …`
   (AGENTS.md §5.4 y ADR 003 §3.c.1 y §3.d.1). Dividir la cuantía en `money` y luego incrementarla
   redondearía dos veces: con 360 euros, el incremento del 20 % y siete declarantes, la cadena
   correcta da 61,71 euros y la de dos redondeos daría 61,72.
8. **Divisor acotado a 1.** `taxpayers_sharing_deduction` es el número de declaraciones entre las
   que se reparte la deducción —«los hijos convivan con ambos progenitores» son dos— y su dominio
   es 1 o más; una entrada a 0 es un error del llamador (ADR 003 §4.4) que el módulo blinda con
   `Integer.max` para no dividir por cero, no un supuesto regulado con un resultado propio.
9. **Las cuantías fijas no son umbrales de comparación.** Los 300, 360, 1.200 y 2.400 euros, el
   20 % del incremento y la duplicación del apartado 4 son importes y coeficientes que el texto
   fija, no fronteras que se puedan cruzar: no llevan tests en `u - 0,01`, `u` y `u + 0,01` porque no
   existe ningún valor de la base imponible que cambie de lado al mover un céntimo. Se prueban por
   su valor exacto (300, 360, 1.200 y 2.400 euros; 360 × 1,2 = 432 con el incremento; el doble con
   discapacidad). Los únicos umbrales con céntimos del artículo son 22.000, 22.000,01 y 31.000
   euros, y son los que llevan las tres pruebas de frontera.

## Artículo 5.Dos. Deducción por nacimiento o adopción de hijos.

Dos. Deducción por nacimiento o adopción de hijos.

1\. El contribuyente podrá deducir de la cuota íntegra autonómica por cada hijo nacido o adoptado en el período impositivo, que conviva con el contribuyente en la fecha de devengo del impuesto, la siguiente cuantía:

a) 300 euros, siempre que la base imponible total menos los mínimos personal y familiar para los efectos del IRPF sea mayor o igual de 22.000,01 euros. En caso de parto múltiple, esta deducción ascenderá a 360 euros por cada hijo.

b) 360 euros, siempre que la base imponible total menos los mínimos personal y familiar para los efectos del IRPF sea menor o igual a 22.000 euros. Esta cuantía será de 1.200 euros si se trata del segundo hijo y de 2.400 si se trata del tercer hijo o siguientes.

La cuantía se incrementará en un 20 % para los contribuyentes residentes en municipios de menos de 5.000 habitantes y en los resultantes de procedimientos de la fusión o incorporación.

2\. La deducción se extenderá a los dos períodos impositivos siguientes al nacimiento o adopción, siempre que el hijo nacido o adoptado conviva con el contribuyente en la fecha de devengo del impuesto que corresponda a cada uno de ellos, según las siguientes cuantías y límites de renta:

a) 300 euros, siempre que la base imponible total menos los mínimos personal y familiar para los efectos del IRPF esté comprendida entre 22.000,01 y 31.000 euros.

b) 360 euros, siempre que la base imponible total menos los mínimos personal y familiar para los efectos del IRPF sea menor o igual a 22.000 euros. Esta cuantía será de 1.200 euros si se trata del segundo hijo y de 2.400 si se trata del tercer hijo o siguientes.

3\. Cuando, en el período impositivo de nacimiento o adopción, o en los dos siguientes, los hijos convivan con ambos progenitores la deducción se practicará por partes iguales en la declaración de cada uno de ellos.

4\. Las cuantías fijadas por esta deducción se duplicarán en el caso de que el nacido o adoptado tenga reconocido un grado de discapacidad igual o superior al 33 %.

## El `scope` del ticket

```catala-metadata
declaration scope GaliciaBirthOrAdoptionDeduction:
  # Art. 5.Dos.1: «por cada hijo nacido o adoptado en el período impositivo». 0 es el
  # período del nacimiento o adopción; 1 y 2, los dos períodos siguientes (apartado 2).
  input periods_since_birth_or_adoption content integer
  # Art. 5.Dos.1.a): «En caso de parto múltiple, esta deducción ascenderá a 360 euros
  # por cada hijo».
  input multiple_birth content boolean
  # Art. 5.Dos.1.b): «Esta cuantía será de 1.200 euros si se trata del segundo hijo y de
  # 2.400 si se trata del tercer hijo o siguientes».
  input child_position_among_qualifying_children content integer
  # Art. 5.Dos.1: «la base imponible total menos los mínimos personal y familiar para los
  # efectos del IRPF».
  input tax_base_minus_personal_and_family_allowance content money
  # Art. 5.Dos.1, último párrafo: residentes en municipios de menos de 5.000 habitantes y
  # en los resultantes de procedimientos de la fusión o incorporación.
  input municipality_population content integer
  input municipality_from_merger_or_incorporation content boolean
  # Art. 5.Dos.3: «la deducción se practicará por partes iguales en la declaración de
  # cada uno de ellos».
  input taxpayers_sharing_deduction content integer
  # Art. 5.Dos.4: «se duplicarán en el caso de que el nacido o adoptado tenga reconocido
  # un grado de discapacidad igual o superior al 33 %».
  input child_disability_level content Fiscal_types.DisabilityLevel
  internal base_deduction_amount content money
  # Incremento del 20 % (último párrafo), duplicación por discapacidad (apartado 4) y
  # prorrateo entre progenitores (apartado 3) en un solo coeficiente `decimal`: un único
  # producto y un único redondeo final (ADR 003 §3.d.1).
  internal increment_coefficient content decimal
  internal sharing_share content decimal
  output birth_or_adoption_deduction content money
```

## Artículo 5.Dos.1 y 2. Cuantía base de la deducción

Las reglas se encadenan en el orden de prelación del texto —apartado 1, apartado 2—: la cuantía del
tramo superior (300 euros) es la regla general, el parto múltiple la incrementa en el período del
nacimiento, el tramo inferior (360 euros) sustituye a la cuantía con su escalón por ordinal del hijo
y, por último, el techo de 31.000 euros del apartado 2 deja la deducción en cero. Cada regla que
puede concurrir con la anterior lleva su `label` y la siguiente es su `exception`, sin condiciones
negativas que silencien el conflicto (AGENTS.md §1.2 y ADR 003 §4.3).

```catala
scope GaliciaBirthOrAdoptionDeduction:
  # Art. 5.Dos.1.a) y 2.a): 300 euros con base imponible total menos los mínimos «mayor o
  # igual de 22.000,01 euros». Es la regla general porque cubre el tramo superior en los
  # tres períodos; el apartado 2 la acota por arriba más abajo, como excepción.
  label amount_art_5_dos_uno_a
  definition base_deduction_amount
  under condition tax_base_minus_personal_and_family_allowance >= $22,000.01
  consequence equals $300

  # Art. 5.Dos.1.a), segundo inciso: «En caso de parto múltiple, esta deducción ascenderá
  # a 360 euros por cada hijo». La frase solo aparece en la letra a) del apartado 1 (nota
  # 4 de la cabecera): el apartado 2 no la reproduce.
  label multiple_birth_amount_art_5_dos_uno_a
  exception amount_art_5_dos_uno_a
  definition base_deduction_amount
  under condition
    multiple_birth
    and periods_since_birth_or_adoption = 0
    and tax_base_minus_personal_and_family_allowance >= $22,000.01
  consequence equals $360

  # Art. 5.Dos.1.b) y 2.b): 360 euros con base «menor o igual a 22.000 euros».
  label amount_art_5_dos_uno_b
  exception multiple_birth_amount_art_5_dos_uno_a
  definition base_deduction_amount
  under condition tax_base_minus_personal_and_family_allowance <= $22,000
  consequence equals $360

  # Art. 5.Dos.1.b) y 2.b), segundo inciso: «Esta cuantía será de 1.200 euros si se trata
  # del segundo hijo». «Esta cuantía» sustituye a los 360 euros del tramo inferior.
  label second_child_amount_art_5_dos_uno_b
  exception amount_art_5_dos_uno_b
  definition base_deduction_amount
  under condition
    tax_base_minus_personal_and_family_allowance <= $22,000
    and child_position_among_qualifying_children >= 2
  consequence equals $1,200

  # Art. 5.Dos.1.b) y 2.b), segundo inciso: «y de 2.400 si se trata del tercer hijo o
  # siguientes».
  label third_or_later_child_amount_art_5_dos_uno_b
  exception second_child_amount_art_5_dos_uno_b
  definition base_deduction_amount
  under condition
    tax_base_minus_personal_and_family_allowance <= $22,000
    and child_position_among_qualifying_children >= 3
  consequence equals $2,400

  # Art. 5.Dos.2.a): en los dos períodos siguientes la letra a) acota su tramo con «esté
  # comprendida entre 22.000,01 y 31.000 euros» —extremos cerrados, ADR 003 §1.2—, de modo
  # que por encima de 31.000 euros no hay deducción. El apartado 1 no tiene techo, así que
  # la condición exige que se esté en uno de los dos períodos siguientes.
  label income_limit_art_5_dos_dos
  exception third_or_later_child_amount_art_5_dos_uno_b
  definition base_deduction_amount
  under condition
    periods_since_birth_or_adoption >= 1
    and tax_base_minus_personal_and_family_allowance > $31,000
  consequence equals $0

  # Art. 5.Dos.2: «La deducción se extenderá a los dos períodos impositivos siguientes al
  # nacimiento o adopción»: a partir del tercer período siguiente (y con un índice
  # negativo, fuera de dominio) no hay deducción. Añadido por el Integrador en la
  # auditoría streaming (el Oracle lo detectó); encadenado para no crear excepciones
  # hermanas.
  label beyond_two_following_periods_art_5_dos_dos
  exception income_limit_art_5_dos_dos
  definition base_deduction_amount
  under condition
    periods_since_birth_or_adoption > 2 or periods_since_birth_or_adoption < 0
  consequence equals $0
```

## Artículo 5.Dos.1, último párrafo, 5.Dos.3 y 5.Dos.4. Incremento, reparto y duplicación

```catala
scope GaliciaBirthOrAdoptionDeduction:
  # Art. 5.Dos.1, último párrafo: «La cuantía se incrementará en un 20 % para los
  # contribuyentes residentes en municipios de menos de 5.000 habitantes y en los
  # resultantes de procedimientos de la fusión o incorporación». «Menos de 5.000
  # habitantes» es `population < 5000` (ADR 003 §1.1) y los dos supuestos del párrafo son
  # alternativos: basta residir en un municipio fusionado, sin límite de población.
  # Art. 5.Dos.4: «Las cuantías fijadas por esta deducción se duplicarán» —grado igual o
  # superior al 33 %, que es `DisabilityLevel` distinto de `None` (nota 6)—. Los dos
  # factores son multiplicativos y exactos en `decimal`: componen el coeficiente sin
  # redondear nada (nota 7).
  definition increment_coefficient equals
    (if municipality_population < 5000
        or municipality_from_merger_or_incorporation
     then 1.0 + 20%
     else 1.0)
    * (if child_disability_level != None then 2.0 else 1.0)

  # Art. 5.Dos.3: «la deducción se practicará por partes iguales en la declaración de cada
  # uno de ellos». El reparto es una fracción en `decimal` que se aplica antes del único
  # redondeo (ADR 003 §3.c.1) y el divisor se acota a 1 para no dividir por cero si el
  # llamador incumple la precondición de la nota 8.
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # La deducción es un solo producto: cuantía base legal en `money`, convertida a
  # `decimal`, por el coeficiente del incremento y la duplicación, por la fracción del
  # reparto, y una única conversión a `money` al final (AGENTS.md §5.4 y ADR 003 §3.d.1).
  definition birth_or_adoption_deduction equals
    $1.00 * (decimal of base_deduction_amount * increment_coefficient * sharing_share)
```
