> Module Madrid_housing_lease_deductions

# W2-M-07 — Deducción por arrendamiento de vivienda habitual y por gastos derivados del arrendamiento de viviendas (arts. 8 y 8 bis)

Texto literal copiado sin modificar de `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`
(`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2010, de 21 de octubre, del Consejo de Gobierno, por
el que se aprueba el Texto Refundido de las Disposiciones Legales de la Comunidad de Madrid en
materia de tributos cedidos por el Estado. Se copia la redacción vigente en 2026 y se omiten las
notas `<small>` de consolidación (historial de reformas), que no forman parte del texto articulado.
La última modificación de los dos artículos es la del art. único.3 de la Ley 5/2024, de 20 de
noviembre (art. 8) y la del art. único.12 de la Ley 13/2023, de 15 de diciembre (art. 8 bis), y el
fichero no contiene texto posterior en el cuerpo (`sources/README.md`).

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-07`, huella
`aff187ad7b9ce3f3c768a9ea22122e5cd9d978d3d233531af7d11c25ebab1317`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration scope MadridPrimaryResidenceLeaseDeduction:
  # Art. 8: 30 % de las cantidades satisfechas, con un máximo de 1.237,20
  # euros, para menores de cuarenta años y solo si lo abonado supera el 20 %
  # de la base imponible (suma de la general y la del ahorro).
  input taxpayer_age content integer
  input rent_amounts_paid content money
  input general_tax_base content money
  input savings_tax_base content money
  # Art. 18.1: límites de base imponible de la deducción del art. 8.
  input articles_6_7_8_income_limit_met content boolean
  input family_unit_income_limit_met content boolean
  internal rent_over_twenty_percent content boolean
  internal deduction_amount content decimal
  output primary_residence_lease_deduction content money

declaration scope MadridLeaseExpensesDeduction:
  # Art. 8 bis: 10 % de los gastos satisfechos, con un límite de 154,65 euros
  # anuales.
  input lease_expenses_amount content money
  internal deduction_amount content decimal
  output lease_expenses_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **«Menores de cuarenta años» es `taxpayer_age < 40`.** La tabla de `docs/ADR/003-convenciones-de-modelado.md`
   §1.1 traduce «menor de N años» al operador estricto: 40 años exactos quedan fuera y 39 dentro.
   El anclaje temporal de la edad no es opcional (ADR 003 §1.3): el llamador calcula `taxpayer_age`
   con `Fiscal_types.CompletedAge` a la **fecha de devengo** del impuesto, que es la que fija el
   art. 61.3.ª LIRPF para los mínimos personales y familiares. El *scope* recibe la edad cumplida y
   no reconstruye la fecha, porque la `catala-metadata` congelada del ticket no lleva fecha de
   nacimiento.
2. **La comparación con el 20 % se hace en `decimal` (ADR 003 §3.a).** El párrafo segundo del art. 8
   dice que «solo se tendrá derecho a la deducción cuando las cantidades abonadas … superen el 20 por
   ciento de la base imponible». `money * decimal` redondea a céntimos antes de comparar y desplaza el
   umbral: con una base de 1.000,03 euros el 20 % exacto es 200,006 y el producto en `money` daría
   200,01, de modo que 200,01 euros abonados cumplirían el requisito en `decimal` y no lo cumplirían
   en `money`. Los dos importes se convierten con `decimal of` y el porcentaje se escribe `20%`.
3. **Un solo redondeo (ADR 003 §3.c.1 y §3.d.1).** Cada deducción es una sola magnitud —«el 30 por
   ciento … de las cantidades» y «el 10 por ciento de las cantidades»—, así que el porcentaje se
   compone en `decimal` sobre el importe satisfecho y la conversión a `money` se hace **una sola vez**
   con `$1.00 * …`. El porcentaje y el tope no se encadenan sobre `money`: dos productos o divisiones
   consecutivos redondearían dos veces y se apartarían del céntimo que la AEAT obtiene redondeando una
   única vez al final.
4. **Los topes se aplican con `Money.min` sobre `money` (ADR 003 §3.b)**, después de la conversión y
   nunca antes: el tope del art. 8 es «un máximo de deducción» y el del art. 8 bis «un límite de
   deducción», es decir, cotas del importe ya expresado en euros con dos decimales. El segundo
   argumento de `Money.min` va entre paréntesis (`docs/CATALA_1X_SPEC.md` §6).
5. **Los límites de base imponible del art. 18.1 no se recalculan aquí.** Llegan como los booleanos
   `articles_6_7_8_income_limit_met` (párrafo primero: 26.414,22 euros en tributación individual y
   37.322,20 en conjunta) y `family_unit_income_limit_met` (párrafo tercero: 61.860 euros de suma de
   las bases imponibles de todos los miembros de la unidad familiar) de
   `Madrid_deduction_limits.MadridDeductionsIncomeLimits`, ticket W2-M-17. El *scope* los exige como
   requisito de la deducción y no inventa el cálculo, que el precepto remite a una base que se forma
   fuera de este artículo.
6. **El art. 8 bis no tiene límite de base imponible.** El art. 18.1 solo somete a límite las
   deducciones de los arts. 4, 6, 7 y 8 —y el art. 18.2 las de los arts. 10 a 13 bis—, de modo que el
   *scope* de los gastos derivados del arrendamiento no recibe ningún booleano de límite: su único
   requisito cuantitativo es el tope de 154,65 euros.
7. **Los importes negativos no se acotan (ADR 003 §4.1).** Una base imponible general negativa es un
   supuesto legal (arts. 48.a y 50.3 LIRPF) y se conserva con su signo: con una base negativa el 20 %
   es negativo, el requisito «superen el 20 por ciento» se cumple y la deducción es el 30 % de lo
   abonado con su tope. Una cantidad satisfecha negativa —nadie paga un arrendamiento negativo— es un
   dato fuera de dominio y el *scope* no la corrige ni la enmascara (ADR 003 §4.4): la precondición
   «importe ≥ 0» es del llamador y se documenta al lado de cada entrada.
8. **La base del art. 8 bis es la suma de los cuatro conceptos del precepto.** Los «gastos de
   conservación y reparación, la formalización de contratos de arrendamiento, primas de seguros por
   daños e impagos y la obtención de certificados de eficiencia energética» entran agregados en
   `lease_expenses_amount`, que es la única entrada de importe de la spec congelada: el desglose por
   concepto no cambia el porcentaje ni el tope y no aporta ninguna condición propia.
9. **El art. 18.4.c) no es una condición de cálculo.** La exigencia del resguardo del depósito de la
   fianza en la Agencia de Vivienda Social —o de la copia de la denuncia por no haberlo recibido— es
   un requisito de justificación documental, no un dato que module el importe: el *scope* calcula la
   deducción y el requisito queda en el expediente del contribuyente (`sources/` no contiene ningún
   dato que lo resuelva).
10. **Ninguna condición negativa.** Los requisitos del art. 8 se exigen juntos en una sola excepción
    de la regla general «sin derecho no hay deducción», de modo que no se usa un `not` para esquivar
    un `Conflict` (`AGENTS.md` §1.2): no hay dos supuestos legales que puedan concurrir sobre la misma
    salida, y los cuatro requisitos del art. 8 —edad, 20 %, y los dos límites del art. 18.1— son
    acumulativos.

## Artículo 8. Deducción por arrendamiento de vivienda habitual.

Los contribuyentes menores de cuarenta años podrán deducir el 30 por ciento, con un máximo de deducción de 1.237,20 euros, de las cantidades que hayan satisfecho en el período impositivo por el arrendamiento de su vivienda habitual. Solo se tendrá derecho a la deducción cuando las cantidades abonadas por el arrendamiento de la vivienda habitual superen el 20 por ciento de la base imponible, entendiendo como tal la suma de la base imponible general y la del ahorro del contribuyente.

El párrafo primero fija el porcentaje —el 30 por ciento—, el tope —1.237,20 euros— y la edad —menores
de cuarenta años—, y el párrafo segundo añade el requisito cuantitativo de que lo abonado supere el 20
por ciento de la base imponible del contribuyente, que es la suma de la base imponible general (art. 48
LIRPF) y la del ahorro (art. 49 LIRPF) y entra en el *scope* como dos entradas separadas. Los dos
límites del art. 18.1 llegan como booleanos del ticket W2-M-17. La vivienda habitual y la condición
de arrendatario no se modelan: `sources/` no contiene el concepto de vivienda habitual del art. 41 bis
RIRPF y el *scope* recibe directamente las cantidades satisfechas por ese arrendamiento.

```catala
scope MadridPrimaryResidenceLeaseDeduction:
  # Art. 8, párrafo segundo: «Solo se tendrá derecho a la deducción cuando las cantidades abonadas por
  # el arrendamiento de la vivienda habitual superen el 20 por ciento de la base imponible,
  # entendiendo como tal la suma de la base imponible general y la del ahorro del contribuyente». Los
  # dos importes se comparan en `decimal` porque `money * decimal` redondearía a céntimos antes de
  # comparar y desplazaría el umbral (ADR 003 §3.a). Una base imponible general negativa se conserva
  # con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1).
  definition rent_over_twenty_percent equals
    decimal of rent_amounts_paid
      > (decimal of (general_tax_base + savings_tax_base)) * 20%

  # Art. 8, párrafo primero: «el 30 por ciento … de las cantidades que hayan satisfecho en el período
  # impositivo por el arrendamiento de su vivienda habitual». El producto se queda en `decimal` hasta
  # la única conversión a `money` de la salida (ADR 003 §3.c.1 y §3.d.1).
  definition deduction_amount equals 30% * decimal of rent_amounts_paid

  # Regla general del art. 8: sin los requisitos del precepto no hay deducción.
  label no_right_to_primary_residence_lease_deduction_art_8
  definition primary_residence_lease_deduction equals $0

  # Art. 8, párrafos primero y segundo, y art. 18.1, párrafos primero y tercero. Los cuatro requisitos
  # son acumulativos: «menores de cuarenta años» (párrafo primero), «superen el 20 por ciento de la
  # base imponible» (párrafo segundo), la base imponible del contribuyente dentro de los 26.414,22
  # euros individuales o 37.322,20 conjuntos y la suma de las bases de la unidad familiar sin superar
  # 61.860 euros (párrafos primero y tercero del art. 18.1, que llegan resueltos de W2-M-17). No hay
  # condición negativa: la excepción es el supuesto con derecho y la regla general, el sin derecho
  # (AGENTS.md §1.2).
  label primary_residence_lease_deduction_art_8
  exception no_right_to_primary_residence_lease_deduction_art_8
  definition primary_residence_lease_deduction
  under condition
    taxpayer_age < 40
    and rent_over_twenty_percent
    and articles_6_7_8_income_limit_met
    and family_unit_income_limit_met
  # «con un máximo de deducción de 1.237,20 euros»: el tope se aplica al importe ya expresado en euros
  # con dos decimales, con un único redondeo en la conversión de la cadena en `decimal` (ADR 003 §3.b
  # y §3.d.1).
  # Una deducción en cuota no puede ser negativa (ADR 003 §4.1, regla de las
  # deducciones): una cantidad satisfecha negativa no genera minoración alguna.
  consequence equals
    Money.max of $0, (Money.min of $1,237.20, ($1.00 * deduction_amount))
```

## Artículo 8 bis. Deducción por gastos derivados del arrendamiento de viviendas.

Los contribuyentes que tengan inmuebles arrendados como vivienda podrán deducirse el 10 por ciento de las cantidades satisfechas en el ejercicio por gastos de conservación y reparación, la formalización de contratos de arrendamiento, primas de seguros por daños e impagos y la obtención de certificados de eficiencia energética vinculados con tales arrendamientos, con un límite de deducción de 154,65 euros anuales.

El precepto fija un porcentaje —el 10 por ciento—, un tope —154,65 euros anuales— y los cuatro
conceptos que forman la base, que entran agregados en `lease_expenses_amount` (nota 8). La condición
de tener inmuebles arrendados como vivienda no se modela: el *scope* recibe ya las cantidades
satisfechas por esos gastos, y el art. 18.1 no somete esta deducción a límite de base imponible
(nota 6).

```catala
scope MadridLeaseExpensesDeduction:
  # Art. 8 bis: «el 10 por ciento de las cantidades satisfechas en el ejercicio por gastos de
  # conservación y reparación, la formalización de contratos de arrendamiento, primas de seguros por
  # daños e impagos y la obtención de certificados de eficiencia energética vinculados con tales
  # arrendamientos». El producto se queda en `decimal` hasta la única conversión a `money` de la
  # salida (ADR 003 §3.c.1 y §3.d.1).
  definition deduction_amount equals 10% * decimal of lease_expenses_amount

  # Art. 8 bis: «con un límite de deducción de 154,65 euros anuales». El tope se aplica con
  # `Money.min` sobre el importe ya convertido (ADR 003 §3.b).
  definition lease_expenses_deduction equals
    Money.max of $0, (Money.min of $154.65, ($1.00 * deduction_amount))
```
