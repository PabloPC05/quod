> Using Asturias_work_accident_descendants_deduction
> Using Fiscal_types

# Tests (Coder) — W2-AS-18 Descendientes en caso de fallecimiento de progenitor por accidente
# laboral (art. 14 septendecies)

El art. 14 septendecies no tiene umbrales de comparación: el ticket declara `boundary_thresholds`
vacío, porque la deducción no depende de ninguna base imponible ni de ninguna edad. Lo que hay es una
**cuantía fija** de 1.000 euros por descendiente y un **contador** de descendientes con derecho al
mínimo del art. 58 LIRPF, así que las fronteras se prueban en el contador: 0 (nadie), 1 (el primer
descendiente que hace nacer el derecho), 2 (el segundo sumando) y 3 (el tercero), y además un valor
fuera de contrato (−1) que cubre la clase `negative_money` del ticket: una cuenta negativa no puede
producir una deducción negativa (ADR 003 §4.1).

El suelo `$0` se prueba en las dos formas que el backlog exige para las deducciones: con el contador a
0 y con el contador a 1 pero sin el fallecimiento accidental del otro progenitor, que es el otro hecho
del supuesto de hecho del apartado 1. Los 1.000 euros son una cuantía legal, no un umbral, y se
prueban por su valor exacto y por los múltiplos que produce el contador.

Los importes esperados están calculados a mano desde el art. 14 septendecies de la Ley 8/2024 (nuevo
art. 14 septendecies del Decreto Legislativo 2/2014), sin ejecutar el módulo.

## Cuantía por descendiente

```catala
#[test]
declaration scope Test_W2AS18_One_Descendant:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction
scope Test_W2AS18_One_Descendant:
  # Art. 14 septendecies.1: un descendiente que genera derecho al mínimo del art. 58 LIRPF y el
  # fallecimiento del otro progenitor por accidente laboral dan los 1.000 euros del precepto.
  definition result.entitled_descendants equals 1
  definition result.other_parent_death_by_work_accident equals true
  assertion result.work_accident_descendants_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS18_Two_Descendants:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction
scope Test_W2AS18_Two_Descendants:
  # Art. 14 septendecies.1: «1.000 euros por cada uno de los citados descendientes». El segundo
  # descendiente añade un sumando entero: 1.000,00 × 2 = 2.000,00, sin fracción de céntimo.
  definition result.entitled_descendants equals 2
  definition result.other_parent_death_by_work_accident equals true
  assertion result.work_accident_descendants_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2AS18_Three_Descendants:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction
scope Test_W2AS18_Three_Descendants:
  # Art. 14 septendecies.1: el tercer descendiente añade otro sumando entero: 1.000,00 × 3 = 3.000,00.
  # El precepto no fija tope total, así que el importe crece sin acotarse.
  definition result.entitled_descendants equals 3
  definition result.other_parent_death_by_work_accident equals true
  assertion result.work_accident_descendants_deduction = $3,000.00
```

## Suelo `$0`: contador a cero y ausencia del hecho

```catala
#[test]
declaration scope Test_W2AS18_Zero_Descendants:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction
scope Test_W2AS18_Zero_Descendants:
  # Art. 14 septendecies.1: la deducción es «por cada uno de los citados descendientes que generen
  # derecho»; sin ninguno, no hay sumando y la deducción es de 0,00 euros aunque el fallecimiento
  # accidental esté acreditado.
  definition result.entitled_descendants equals 0
  definition result.other_parent_death_by_work_accident equals true
  assertion result.work_accident_descendants_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS18_Zero_Descendants_No_Accident:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction
scope Test_W2AS18_Zero_Descendants_No_Accident:
  # Las dos condiciones del supuesto de hecho fallan a la vez, con el contador a 0: la regla base
  # devuelve 0,00 euros y no se declara ningún conflicto entre excepciones.
  definition result.entitled_descendants equals 0
  definition result.other_parent_death_by_work_accident equals false
  assertion result.work_accident_descendants_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS18_One_Descendant_No_Accident:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction
scope Test_W2AS18_One_Descendant_No_Accident:
  # Art. 14 septendecies.1: el derecho exige que el fallecimiento del otro progenitor se haya
  # producido «como consecuencia de un accidente laboral». Con un descendiente pero sin ese hecho no
  # hay deducción: 0,00 euros, no 1.000,00.
  definition result.entitled_descendants equals 1
  definition result.other_parent_death_by_work_accident equals false
  assertion result.work_accident_descendants_deduction = $0.00
```

## Contador fuera de contrato: clase `negative_money`

```catala
#[test]
declaration scope Test_W2AS18_Negative_Descendants_Count:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction
scope Test_W2AS18_Negative_Descendants_Count:
  # Clase `negative_money` del ticket: `entitled_descendants` es una cuenta de personas y su
  # precondición es entero >= 0. Un valor negativo está fuera de contrato y no puede devolver una
  # deducción negativa (ADR 003 §4.1); el módulo acota el contador en 0 con `Integer.max` y la salida
  # se queda en 0,00 euros, sin inventar un derecho.
  definition result.entitled_descendants equals -1
  definition result.other_parent_death_by_work_accident equals true
  assertion result.work_accident_descendants_deduction = $0.00
  # Integrador (check_boundaries): la salida nunca baja de cero, ni un céntimo.
  assertion result.work_accident_descendants_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2AS18_Negative_Descendants_Count_No_Accident:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction
scope Test_W2AS18_Negative_Descendants_Count_No_Accident:
  # El contador negativo con el fallecimiento accidental sin acreditar: las dos vías de la regla base
  # coinciden en 0,00 euros y el producto acotado no altera el resultado.
  definition result.entitled_descendants equals -2
  definition result.other_parent_death_by_work_accident equals false
  assertion result.work_accident_descendants_deduction = $0.00
```
