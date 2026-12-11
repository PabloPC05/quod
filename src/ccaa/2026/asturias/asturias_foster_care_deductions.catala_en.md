> Module Asturias_foster_care_deductions
> Using Fiscal_types

# W2-AS-05 — Acogimiento no remunerado de mayores de 65 años y acogimiento familiar de menores (arts. 3 y 13)

Dos deducciones del Principado de Asturias con la misma estructura: una cuantía fija por cada
persona acogida, un umbral legal en días de convivencia durante el período impositivo y un
prorrateo por partes iguales entre los contribuyentes que comparten el derecho. El art. 3 concede
500 euros por cada persona mayor de 65 años en régimen de acogimiento sin contraprestación que
conviva con el contribuyente más de 183 días al año, con un límite de base imponible que depende de
la modalidad de tributación. El art. 13 concede 500 euros por cada menor en acogimiento familiar sin
finalidad preadoptiva con 183 días de convivencia y 250 euros cuando la convivencia pasa de 90 días
sin llegar a 183, sin ningún límite de renta.

Texto literal copiado sin modificar de `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (Decreto
Legislativo 2/2015, de 11 de diciembre, por el que se aprueba el Texto Refundido de las Disposiciones
Legales del Principado de Asturias en materia de tributos cedidos por el Estado; norma `CCAA_ASTURIAS`
del `sources/MANIFEST.json`, commit `f5bc52e42410dd553485148208fe2b952c8d15cc`): artículos 3 y 13
completos, que son las líneas 257 a 273 y 417 a 423 del fichero. Se omiten las notas `<small>` de
consolidación de los preceptos contiguos (historial de reformas) y se conserva la del art. 3, que el
BOE intercala como cierre del artículo. La redacción transcrita es la vigente en 2026: la última
modificación de los dos artículos es la del art. 38.1 y 38.8 de la Ley 10/2022, de 30 de diciembre,
con efectos desde el 1 de enero de 2023, y el fichero no contiene texto posterior en el cuerpo para
ninguno de los dos (`sources/README.md`).

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **«Más de 183 días» del art. 3.1 es `> 183`; los 183 días del art. 13.1 son `>= 183`.** Los dos
   preceptos escriben el umbral de forma distinta y por eso el modelo los trata de forma distinta:
   el art. 3.1 exige una convivencia que exceda los 183 días (tabla §1.1 del
   `docs/ADR/003-convenciones-de-modelado.md`: «más de» es `>`), de modo que con 183 días exactos no
   hay deducción por acogimiento no remunerado, mientras que el art. 13.1 nombra los 183 días como
   condición de la convivencia que concede los 500 euros y no les añade ningún «más de», así que con
   183 días exactos sí hay derecho. La misma asimetría se reproduce en el tramo reducido: «superior a
   90 e inferior a 183 días» es `> 90 and < 183`, de modo que 90 días exactos no dan los 250 euros y
   183 exactos ya dan los 500.
2. **Las exclusiones del art. 3.2 y el documento del art. 3.5 son hechos del llamador.** Ni la
   percepción de ayudas o subvenciones del Principado por causa del acogimiento, ni el parentesco de
   consanguinidad o afinidad de grado igual o inferior al tercero, ni la posesión del documento
   acreditativo expedido por la Consejería competente son magnitudes que el módulo pueda calcular:
   entran resueltas en `fostered_elderly_cohabitation_days`, que solo lleva las personas que ya
   cumplen el art. 3.2 y el art. 3.5 (contrato documentado en el comentario de la entrada, ADR 004
   §2). No se modelan con `not` ni con `label`/`exception` porque no compiten con ninguna regla que
   conceda la misma deducción (`AGENTS.md` §1.2): delimitan el perímetro de personas con derecho.
   Lo mismo vale para la exclusión de los acogimientos con finalidad preadoptiva del art. 13.1, que
   el llamador aplica al construir `fostered_minors_cohabitation_days`.
3. **El art. 3.3 limita la deducción por acogimiento no remunerado y solo esa.** «Base imponible» es
   la suma de la base imponible general y de la del ahorro (arts. 48 y 50 LIRPF), de ahí las dos
   entradas `general_tax_base` y `savings_tax_base`; el límite es de 26.000 euros en individual y de
   37.000 en conjunta, y el precepto lo enuncia como una condición del derecho —«no resulte
   superior»—, que es `<=` (ADR 003 §1.1). El art. 13 no tiene límite de base imponible y por eso su
   *scope* no recibe bases.
4. **El prorrateo no cambia el importe total, solo su reparto.** El art. 3.4 reparte «por partes
   iguales entre los contribuyentes que convivan con el acogido» y el art. 13.2 «entre los
   contribuyentes con derecho» que declaren individualmente. En los dos casos el divisor llega en
   `taxpayers_sharing_deduction`, acotado a 1 con `Integer.max of (…, 1)` para que un valor fuera de
   contrato no lleve el cero al denominador (ADR 003 §4.4 y clase `zero_divisor` del ticket), y la
   parte se compone en `decimal` para que la conversión a `money` sea única (ADR 003 §3.d.1). En el
   art. 3.4 el divisor son los contribuyentes que conviven con la persona acogida, y el límite del
   art. 3.3 deja después en cero a los que no lo cumplen; en el art. 13.2 el divisor son los
   contribuyentes con derecho que declaran individualmente, de modo que una declaración conjunta
   pasa `taxpayers_sharing_deduction = 1` —el *scope* no recibe la modalidad porque el art. 13 no la
   usa para nada más—.
5. **Un solo redondeo.** La cuantía legal, el número de personas con derecho y la parte de cada
   contribuyente se componen en `decimal` y el único producto sobre `money` redondea una sola vez al
   céntimo (ADR 003 §3.c.1 y §3.d.1): dos personas acogidas repartidas entre tres contribuyentes dan
   333,33 euros y no 333,34, que es lo que saldría de redondear cada parte antes de sumarlas.
6. **La deducción nunca es negativa y el suelo `$0` es de cada sumando.** El número de personas con
   derecho se acota en 0 y la deducción se acota en `$0` con `Money.max` (ADR 003 §4.1); una lista
   vacía de días da `$0` sin regla aparte porque la suma de una lista vacía es cero. Una base
   imponible negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): el límite se
   cumple igual y el importe no se recorta.

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/asturias.json`, ticket `W2-AS-05`,
huella `f8321e809ca74b0ee6b38e229e271ee943700133a2f0e769e65403c282e4b426`) se reproduce aquí
completa y sin cambios. No se modifica sin pasar por el Planner.

```catala-metadata
declaration scope AsturiasNonRemuneratedFosterCareDeduction:
  # Art. 3.1: 500 euros por cada persona mayor de 65 años que conviva con el contribuyente
  # durante más de 183 días al año en régimen de acogimiento sin contraprestación.
  # Art. 3.2: no hay deducción si el acogedor o el acogido perciben ayudas del Principado
  # por causa del acogimiento ni si media parentesco de consanguinidad o afinidad de grado
  # igual o inferior al tercero; ambos hechos los acredita el llamador y llegan filtrados en
  # `fostered_elderly_cohabitation_days`.
  # Art. 3.3: base imponible no superior a 26.000 euros en individual ni a 37.000 en
  # conjunta. Art. 3.4: prorrateo por partes iguales entre los contribuyentes que convivan
  # con el acogido.
  input fostered_elderly_cohabitation_days content list of integer
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal entitled_persons content integer
  internal sharing_share content decimal
  output non_remunerated_foster_care_deduction content money

declaration scope AsturiasFamilyFosterCareDeduction:
  # Art. 13.1: 500 euros por cada menor en régimen de acogimiento familiar, con exclusión
  # de los que tengan finalidad preadoptiva, si convive con él 183 días durante el período
  # impositivo; 250 euros si el tiempo de convivencia es superior a 90 e inferior a 183
  # días. Art. 13.2: prorrateo por partes iguales entre los contribuyentes con derecho.
  input fostered_minors_cohabitation_days content list of integer
  input taxpayers_sharing_deduction content integer
  internal amount_per_minor content list of decimal
  internal sharing_share content decimal
  output family_foster_care_deduction content money
```

## Artículo 3. Deducción por acogimiento no remunerado de mayores de 65 años.

1\. El contribuyente podrá deducir 500 euros por cada persona mayor de 65 años que conviva con él durante más de 183 días al año en régimen de acogimiento sin contraprestación.

2\. La presente deducción no será de aplicación cuando:

a) El acogedor o acogido perciban ayudas o subvenciones del Principado de Asturias por causa del acogimiento.

b) El acogido esté ligado al contribuyente por un vínculo de parentesco de consanguinidad o de afinidad de grado igual o inferior al tercero.

3\. Sólo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 26.000 euros en tributación individual ni a 37.000 euros en tributación conjunta.

4\. Cuando el sujeto acogido conviva con más de un contribuyente, el importe de la deducción se prorrateará por partes iguales entre los contribuyentes que convivan con el acogido y se aplicará únicamente en la declaración de aquéllos que cumplan las condiciones establecidas para ser beneficiarios de la misma.

5\. El contribuyente que desee gozar de la deducción deberá estar en posesión del documento acreditativo del correspondiente acogimiento no remunerado, expedido por la Consejería competente en materia de asuntos sociales.

- <small>Se modifica por el art. 38.1 de la Ley 10/2022, de 30 de diciembre. [Ref. BOE-A-2023-3293](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-3293)</small>

El apartado 1 fija la cuantía —500 euros por cada persona acogida— y la condición de la convivencia
—más de 183 días al año—; el apartado 2 excluye dos supuestos que el llamador acredita; el apartado
3 somete el derecho al límite de base imponible según la modalidad; el apartado 4 reparte el importe
por partes iguales; y el apartado 5 exige el documento acreditativo, requisito formal que tampoco
altera el cálculo.

```catala
scope AsturiasNonRemuneratedFosterCareDeduction:
  # Art. 3.1: personas acogidas que generan la deducción. El llamador entrega un elemento por
  # persona mayor de 65 años con los días de convivencia del ejercicio y ya ha comprobado el
  # art. 3.2 —ni el acogedor ni el acogido perciben ayudas o subvenciones del Principado por
  # causa del acogimiento, y no media parentesco de consanguinidad o afinidad de grado igual o
  # inferior al tercero— y el art. 3.5 —documento acreditativo expedido por la Consejería
  # competente—, que son hechos del llamador (ADR 004 §2). De la lista solo se lee la
  # condición de los días: «más de 183 días» es `> 183` (ADR 003 §1.1), de modo que los 183
  # exactos no dan derecho. Un número de días negativo queda fuera sin regla aparte.
  definition entitled_persons equals
    number of
      (list of cohabitation_days among fostered_elderly_cohabitation_days such that
         cohabitation_days > 183)

  # Art. 3.3: «la base imponible no resulte superior a 26.000 euros en tributación individual
  # ni a 37.000 euros en tributación conjunta». La base imponible es la suma de la general y
  # la del ahorro (arts. 48 y 50 LIRPF) y «no resulte superior» es `<=` (ADR 003 §1.1): los
  # 26.000,00 euros exactos en individual y los 37.000,00 en conjunta dan derecho. Una base
  # negativa se conserva con su signo (ADR 003 §4.1) y cumple el límite.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $26,000.00
    else (general_tax_base + savings_tax_base) <= $37,000.00

  # Art. 3.4: «el importe de la deducción se prorrateará por partes iguales entre los
  # contribuyentes que convivan con el acogido». El divisor es una precondición del llamador
  # (entero >= 1) y se acota a 1 para que un valor fuera de contrato no divida por cero
  # (ADR 003 §4.4 y clase `zero_divisor` del ticket); con un divisor mayor o igual que 1 la
  # fracción queda ya dentro de [0, 1] (ADR 003 §3.e.2).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 3.3: sin base imponible dentro del límite de la modalidad no hay derecho a la
  # deducción. Es la regla general del `scope` y el derecho es su única `exception`, con la
  # condición positiva del precepto (AGENTS.md §1.2).
  label no_right_to_non_remunerated_foster_care_deduction_art_3_3
  definition non_remunerated_foster_care_deduction equals $0

  # Arts. 3.1 y 3.4: 500 euros por cada persona con derecho, repartidos por partes iguales.
  # El contador de personas se acota en 0 (precondición entero >= 0), la cuantía legal, el
  # contador y la parte se componen en `decimal` y el único producto sobre `money` redondea
  # una sola vez al céntimo (ADR 003 §3.c.1 y §3.d.1). El suelo `$0` es el del importe final
  # (ADR 003 §4.1).
  label non_remunerated_foster_care_deduction_art_3_1
  exception no_right_to_non_remunerated_foster_care_deduction_art_3_3
  definition non_remunerated_foster_care_deduction
  under condition income_limit_met
  consequence equals
    Money.max of $0,
      ($500.00
       * (decimal of (Integer.max of (entitled_persons, 0))
          * sharing_share))
```

## Artículo 13. Deducción por acogimiento familiar de menores.

1\. El contribuyente podrá aplicar una deducción de 500 euros por cada menor en régimen de acogimiento familiar, con exclusión de aquéllos que tengan finalidad preadoptiva, siempre que conviva con el menor 183 días durante el período impositivo. Si el tiempo de convivencia durante el período impositivo fuera superior a 90 e inferior a 183 días, el importe de la deducción por cada menor acogido será de 250 euros.

2\. Cuando exista más de un contribuyente con derecho a la aplicación de la deducción y éstos realicen declaración individual del impuesto, la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos.

- <small>Se modifica por el art. 38.8 de la Ley 10/2022, de 30 de diciembre. [Ref. BOE-A-2023-3293](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-3293)</small>

El apartado 1 fija dos cuantías por cada menor acogido según los días de convivencia —500 euros con
183 días o más, 250 euros en el tramo intermedio— y excluye los acogimientos con finalidad
preadoptiva, exclusión que el llamador aplica al construir la lista; el apartado 2 reparte el
importe por partes iguales entre los contribuyentes con derecho que declaran individualmente. El
artículo no tiene límite de base imponible.

```catala
scope AsturiasFamilyFosterCareDeduction:
  # Art. 13.1: cuantía que aporta cada menor acogido. El llamador entrega un elemento por menor
  # en régimen de acogimiento familiar sin finalidad preadoptiva, con los días de convivencia
  # del período impositivo (ADR 004 §2). Con 183 días o más la deducción es de 500 euros —el
  # precepto nombra esos días como condición de la convivencia y no les añade ningún «más de»,
  # así que los 183 exactos sí dan derecho, a diferencia del art. 3.1—; en el tramo «superior a
  # 90 e inferior a 183 días» la cuantía es de 250 euros, de modo que 90 días exactos no dan
  # nada y 183 exactos ya están en la cuantía plena (ADR 003 §1.1). El importe se deja en
  # `decimal` para que la suma y el prorrateo redondeen una sola vez al final (ADR 003 §3.d.1).
  definition amount_per_minor equals
    map each cohabitation_days among fostered_minors_cohabitation_days to
      (if cohabitation_days >= 183 then decimal of $500.00
       else if cohabitation_days > 90 then decimal of $250.00
       else 0.0)

  # Art. 13.2: «la deducción se prorrateará por partes iguales en la declaración de cada uno de
  # ellos». El divisor son los contribuyentes con derecho que declaran individualmente, de modo
  # que una declaración conjunta pasa 1; es una precondición del llamador (entero >= 1) y se
  # acota a 1 para que un valor fuera de contrato no divida por cero (ADR 003 §4.4 y clase
  # `zero_divisor` del ticket). Con un divisor mayor o igual que 1 la fracción queda ya dentro
  # de [0, 1] (ADR 003 §3.e.2).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 13.1 y 13.2: suma de las cuantías de los menores acogidos, repartida por partes
  # iguales. La suma y el reparto se arrastran en `decimal` y la conversión a `money` es única,
  # al final (ADR 003 §3.c.1 y §3.d.1): dos menores de 183 días entre tres contribuyentes dan
  # 333,33 euros y no 333,34. Una lista vacía da `$0.00` sin regla aparte porque la suma de una
  # lista vacía es cero, y el suelo `$0` protege el signo (ADR 003 §4.1).
  definition family_foster_care_deduction equals
    Money.max of $0,
      ($1.00 * ((Decimal.sum of amount_per_minor) * sharing_share))
```
