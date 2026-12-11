> Using Murcia_single_parent_family_deduction

# Tests de frontera — W2-MU-14. Deducción por familia monoparental (art. 1.Dieciséis de Murcia)

El único umbral del ticket que se mide sobre un importe es el de 35.240 euros del apartado 5, y se
prueba en sus tres puntos —35.239,99, 35.240,00 y 35.240,01 euros— sobre la suma que manda el texto:
base imponible general más base imponible del ahorro más anualidades por alimentos exentas. «Excedan
de 35.240 euros» es `>` y el derecho se conserva con `<=` (ADR 003 §1.1), así que el importe exacto
da los 303,00 euros y el céntimo siguiente los retira. Como la suma tiene tres sumandos, cada frontera
se prueba además con el importe repartido entre los tres conceptos, que es como llega de la Oleada 1
(W1-13) más las anualidades del llamador. El `$0` se prueba en `$0.00` y en `$0.01`.

Los otros dos umbrales del ticket no son importes que el módulo compare: el techo de 8.000 euros de
rentas de los descendientes (apartados 2.a, 2.b y 4) y los 183 días de convivencia del apartado 6
llegan como hechos acreditados del llamador, en los booleanos `dependent_descendants_income_limit_met`
y `single_parent_family` de la `catala-metadata` congelada, porque el *scope* no recibe ni rentas del
descendiente ni fechas de convivencia (ADR 003 §4.2). Se prueban por sus dos ramas, y cada rama se
anota en el caso con el importe o el número de días que representa: `$8,000.00` exactos —«no sean
superiores a 8.000 euros» es `<=`, así que el importe exacto conserva el derecho— frente a `$7,999.99`
y `$8,000.01`; y 183 días exactos —«durante al menos 183 días al año» es `>=`, así que el día exacto
conserva la convivencia— frente a 182 y 184 días.

La clase de entrada `negative_money` se cubre con una base imponible general negativa: el apartado 5
suma la base con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1) y la base negativa no recorta la
suma ni la deducción. El ticket no declara `zero_divisor` ni listas, porque el módulo no divide por
ningún divisor del llamador ni recorre ninguna lista.

Los importes esperados están calculados a mano desde el art. 1.Dieciséis, sin ejecutar el módulo: la
cuantía legal es 303,00 euros y la deducción es 0,00 euros en cuanto falta cualquiera de los tres
requisitos del apartado 1, del apartado 2 o del apartado 5.

## 1. Art. 1.Dieciséis.5 — frontera de 35.240 euros

```catala
#[test]
declaration scope Test_W2MU14_Limite_u_menos_0_01:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction

scope Test_W2MU14_Limite_u_menos_0_01:
  # `u - 0.01` del umbral de 35.240 euros: la suma se queda en 35.239,99 euros y el derecho se
  # conserva. La base imponible general se compara en `money` contra `money` (ADR 003 §3.b).
  # -- single_parent_family: true (no convive con persona ajena a los descendientes)
  definition result.single_parent_family equals true
  # -- dependent_descendants_income_limit_met: true (rentas anuales del descendiente de $7,999.99)
  definition result.dependent_descendants_income_limit_met equals true
  # -- general_tax_base: $35,239.99
  definition result.general_tax_base equals $35,239.99
  # -- savings_tax_base: $0.00
  definition result.savings_tax_base equals $0.00
  # -- exempt_food_annuities: $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_W2MU14_Limite_u:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction

scope Test_W2MU14_Limite_u:
  # `u` del umbral: 35.240,00 euros exactos. «Excedan de 35.240 euros» es `>` (ADR 003 §1.1): el
  # importe exacto no excede y la deducción es la cuantía íntegra de 303,00 euros.
  # -- single_parent_family: true
  definition result.single_parent_family equals true
  # -- dependent_descendants_income_limit_met: true (rentas anuales del descendiente de $7,999.99)
  definition result.dependent_descendants_income_limit_met equals true
  # -- general_tax_base: $35,240.00
  definition result.general_tax_base equals $35,240.00
  # -- savings_tax_base: $0.00
  definition result.savings_tax_base equals $0.00
  # -- exempt_food_annuities: $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_W2MU14_Limite_u_mas_0_01:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction

scope Test_W2MU14_Limite_u_mas_0_01:
  # `u + 0.01` del umbral: 35.240,01 euros ya exceden del límite y el apartado 5 retira el derecho,
  # por mucho que se cumplan los requisitos del apartado 1 y del apartado 2.
  # -- single_parent_family: true
  definition result.single_parent_family equals true
  # -- dependent_descendants_income_limit_met: true (rentas anuales del descendiente de $7,999.99)
  definition result.dependent_descendants_income_limit_met equals true
  # -- general_tax_base: $35,240.01
  definition result.general_tax_base equals $35,240.01
  # -- savings_tax_base: $0.00
  definition result.savings_tax_base equals $0.00
  # -- exempt_food_annuities: $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

## 2. Art. 1.Dieciséis.5 — la suma de los tres conceptos

```catala
#[test]
declaration scope Test_W2MU14_Limite_Repartido_u:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction

scope Test_W2MU14_Limite_Repartido_u:
  # `u` con la suma repartida entre los tres conceptos del apartado 5: 14.000,00 + 14.000,00 +
  # 7.240,00 = 35.240,00 euros. Las anualidades por alimentos exentas son las percibidas por los
  # hijos que conviven y dan derecho a la deducción.
  # -- single_parent_family: true
  definition result.single_parent_family equals true
  # -- dependent_descendants_income_limit_met: true (rentas anuales del descendiente de $7,999.99)
  definition result.dependent_descendants_income_limit_met equals true
  # -- general_tax_base: $14,000.00
  definition result.general_tax_base equals $14,000.00
  # -- savings_tax_base: $14,000.00 (base imponible del ahorro)
  definition result.savings_tax_base equals $14,000.00
  # -- exempt_food_annuities: $7,240.00
  definition result.exempt_food_annuities equals $7,240.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_W2MU14_Limite_Repartido_u_mas_0_01:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction

scope Test_W2MU14_Limite_Repartido_u_mas_0_01:
  # `u + 0.01` con la suma repartida: 20.000,00 + 10.000,00 + 5.240,01 = 35.240,01 euros. El céntimo
  # que excede puede venir de cualquiera de los tres sumandos.
  # -- single_parent_family: true
  definition result.single_parent_family equals true
  # -- dependent_descendants_income_limit_met: true (rentas anuales del descendiente de $7,999.99)
  definition result.dependent_descendants_income_limit_met equals true
  # -- general_tax_base: $20,000.00
  definition result.general_tax_base equals $20,000.00
  # -- savings_tax_base: $10,000.00 (base imponible del ahorro)
  definition result.savings_tax_base equals $10,000.00
  # -- exempt_food_annuities: $5,240.01
  definition result.exempt_food_annuities equals $5,240.01
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU14_Anualidades_Llevan_Al_Limite:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction

scope Test_W2MU14_Anualidades_Llevan_Al_Limite:
  # Las anualidades por alimentos exentas son un sumando del apartado 5 y no un dato accesorio: con
  # una base general de 30.000,00 euros el límite se cumple gracias a unas anualidades de 5.240,00
  # (suma 35.240,00) y se pierde con 5.240,01 (suma 35.240,01). Aquí, el punto `u`.
  # -- single_parent_family: true
  definition result.single_parent_family equals true
  # -- dependent_descendants_income_limit_met: true (rentas anuales del descendiente de $7,999.99)
  definition result.dependent_descendants_income_limit_met equals true
  # -- general_tax_base: $30,000.00
  definition result.general_tax_base equals $30,000.00
  # -- savings_tax_base: $0.00
  definition result.savings_tax_base equals $0.00
  # -- exempt_food_annuities: $5,240.00
  definition result.exempt_food_annuities equals $5,240.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_W2MU14_Anualidades_Pasan_El_Limite:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction

scope Test_W2MU14_Anualidades_Pasan_El_Limite:
  # El mismo caso con 5.240,01 euros de anualidades: la suma llega a 35.240,01 y el apartado 5
  # retira el derecho.
  # -- single_parent_family: true
  definition result.single_parent_family equals true
  # -- dependent_descendants_income_limit_met: true (rentas anuales del descendiente de $7,999.99)
  definition result.dependent_descendants_income_limit_met equals true
  # -- general_tax_base: $30,000.00
  definition result.general_tax_base equals $30,000.00
  # -- savings_tax_base: $0.00
  definition result.savings_tax_base equals $0.00
  # -- exempt_food_annuities: $5,240.01
  definition result.exempt_food_annuities equals $5,240.01
  assertion result.single_parent_family_deduction = $0.00
```

## 3. El `$0` del umbral y de la base

```catala
#[test]
declaration scope Test_W2MU14_Base_Cero:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction

scope Test_W2MU14_Base_Cero:
  # Las tres magnitudes del apartado 5 en `$0.00`: la suma no excede el límite y la deducción es la
  # cuantía íntegra.
  # -- single_parent_family: true
  definition result.single_parent_family equals true
  # -- dependent_descendants_income_limit_met: true (rentas anuales del descendiente de $7,999.99)
  definition result.dependent_descendants_income_limit_met equals true
  # -- general_tax_base: $0.00
  definition result.general_tax_base equals $0.00
  # -- savings_tax_base: $0.00
  definition result.savings_tax_base equals $0.00
  # -- exempt_food_annuities: $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_W2MU14_Base_Cero_Mas_Un_Centimo:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction

scope Test_W2MU14_Base_Cero_Mas_Un_Centimo:
  # El céntimo siguiente al `$0` de las tres magnitudes: 0,01 + 0,00 + 0,00 = 0,01 euros, muy por
  # debajo del límite, así que la deducción sigue siendo íntegra.
  # -- single_parent_family: true
  definition result.single_parent_family equals true
  # -- dependent_descendants_income_limit_met: true (rentas anuales del descendiente de $7,999.99)
  definition result.dependent_descendants_income_limit_met equals true
  # -- general_tax_base: $0.01
  definition result.general_tax_base equals $0.01
  # -- savings_tax_base: $0.00
  definition result.savings_tax_base equals $0.00
  # -- exempt_food_annuities: $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $303.00
```

## 4. Clase `negative_money` — base imponible general negativa

```catala
#[test]
declaration scope Test_W2MU14_Base_General_Negativa:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction

scope Test_W2MU14_Base_General_Negativa:
  # Una base imponible general negativa se conserva con su signo al sumarla (arts. 48.a y 50.3
  # LIRPF, ADR 003 §4.1): -1.000,00 + 0,00 + 0,00 = -1.000,00 euros, la suma no excede el límite del
  # apartado 5 y el derecho se conserva. La base negativa no se recorta a `$0`.
  # -- single_parent_family: true
  definition result.single_parent_family equals true
  # -- dependent_descendants_income_limit_met: true (rentas anuales del descendiente de $7,999.99)
  definition result.dependent_descendants_income_limit_met equals true
  # -- general_tax_base: -$1,000.00 (base imponible general negativa)
  definition result.general_tax_base equals -$1,000.00
  # -- savings_tax_base: $0.00
  definition result.savings_tax_base equals $0.00
  # -- exempt_food_annuities: $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_W2MU14_Base_General_Negativa_En_El_Limite:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction

scope Test_W2MU14_Base_General_Negativa_En_El_Limite:
  # La base negativa consume parte del margen del apartado 5 y no lo amplía: -1.000,00 + 36.239,99 +
  # 0,00 = 35.239,99 euros, dentro del límite. Con 36.240,00 la suma sería 35.240,00 y también; el
  # signo solo se conserva, no se recorta.
  # -- single_parent_family: true
  definition result.single_parent_family equals true
  # -- dependent_descendants_income_limit_met: true (rentas anuales del descendiente de $7,999.99)
  definition result.dependent_descendants_income_limit_met equals true
  # -- general_tax_base: -$1,000.00 (base imponible general negativa)
  definition result.general_tax_base equals -$1,000.00
  # -- savings_tax_base: $36,239.99
  definition result.savings_tax_base equals $36,239.99
  # -- exempt_food_annuities: $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $303.00
```

## 5. Apartado 1 — sin familia monoparental no hay deducción

```catala
#[test]
declaration scope Test_W2MU14_Sin_Familia_Monoparental:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction

scope Test_W2MU14_Sin_Familia_Monoparental:
  # Art. 1.Dieciséis.1: el derecho nace de tener descendientes a cargo sin convivir con otras
  # personas ajenas a ellos, salvo los ascendientes del art. 59 LIRPF. El llamador califica el
  # supuesto y aquí lo niega: la deducción es $0.00 aunque las bases no lleguen al límite.
  # -- single_parent_family: false (convive con una persona ajena a los descendientes)
  definition result.single_parent_family equals false
  # -- dependent_descendants_income_limit_met: true (rentas anuales del descendiente de $7,999.99)
  definition result.dependent_descendants_income_limit_met equals true
  # -- general_tax_base: $20,000.00
  definition result.general_tax_base equals $20,000.00
  # -- savings_tax_base: $0.00
  definition result.savings_tax_base equals $0.00
  # -- exempt_food_annuities: $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU14_Familia_Monoparental_Con_Ascendientes_Del_Art_59:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction

scope Test_W2MU14_Familia_Monoparental_Con_Ascendientes_Del_Art_59:
  # La salvedad del apartado 1: convive con ascendientes, pero generan el derecho al mínimo por
  # ascendientes del art. 59 LIRPF, así que la condición de familia monoparental se mantiene.
  # -- single_parent_family: true (convive solo con ascendientes que generan el mínimo del art. 59)
  definition result.single_parent_family equals true
  # -- dependent_descendants_income_limit_met: true (rentas anuales del descendiente de $7,999.99)
  definition result.dependent_descendants_income_limit_met equals true
  # -- general_tax_base: $25,000.00
  definition result.general_tax_base equals $25,000.00
  # -- savings_tax_base: $0.00
  definition result.savings_tax_base equals $0.00
  # -- exempt_food_annuities: $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $303.00
```

## 6. Apartados 2 y 4 — techo de 8.000 euros de rentas de los descendientes

```catala
#[test]
declaration scope Test_W2MU14_Rentas_Descendiente_u_menos_0_01:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction

scope Test_W2MU14_Rentas_Descendiente_u_menos_0_01:
  # `u - 0.01` del techo de rentas del apartado 2.a): el descendiente tiene `$7,999.99` de rentas
  # anuales excluidas las exentas, por debajo de los 8.000 euros, y el derecho se conserva.
  # -- single_parent_family: true
  definition result.single_parent_family equals true
  # -- dependent_descendants_income_limit_met: true (rentas anuales del descendiente de $7,999.99)
  definition result.dependent_descendants_income_limit_met equals true
  # -- general_tax_base: $20,000.00
  definition result.general_tax_base equals $20,000.00
  # -- savings_tax_base: $0.00
  definition result.savings_tax_base equals $0.00
  # -- exempt_food_annuities: $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_W2MU14_Rentas_Descendiente_u:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction

scope Test_W2MU14_Rentas_Descendiente_u:
  # `u` del techo: `$8,000.00` exactos de rentas. «No tengan rentas anuales […] superiores a
  # 8.000 euros» es `<=` (ADR 003 §1.1): el importe exacto no es superior y el derecho se conserva.
  # -- single_parent_family: true
  definition result.single_parent_family equals true
  # -- dependent_descendants_income_limit_met: true (rentas anuales del descendiente de $8,000.00)
  definition result.dependent_descendants_income_limit_met equals true
  # -- general_tax_base: $20,000.00
  definition result.general_tax_base equals $20,000.00
  # -- savings_tax_base: $0.00
  definition result.savings_tax_base equals $0.00
  # -- exempt_food_annuities: $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_W2MU14_Rentas_Descendiente_u_mas_0_01:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction

scope Test_W2MU14_Rentas_Descendiente_u_mas_0_01:
  # `u + 0.01` del techo: `$8,000.01` de rentas del descendiente ya son «superiores a 8.000
  # euros» y el descendiente deja de dar derecho (apartados 2.a, 2.b y 4): la deducción es $0.00.
  # -- single_parent_family: true
  definition result.single_parent_family equals true
  # -- dependent_descendants_income_limit_met: false (rentas anuales del descendiente de $8,000.01)
  definition result.dependent_descendants_income_limit_met equals false
  # -- general_tax_base: $20,000.00
  definition result.general_tax_base equals $20,000.00
  # -- savings_tax_base: $0.00
  definition result.savings_tax_base equals $0.00
  # -- exempt_food_annuities: $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

## 7. Apartado 6 — cómputo de 183 días de convivencia

```catala
#[test]
declaration scope Test_W2MU14_Convivencia_u_menos_1:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction

scope Test_W2MU14_Convivencia_u_menos_1:
  # `u - 0.01` del umbral de 183 días: la situación familiar se altera dentro del ejercicio y la
  # convivencia solo duró 182 días, por debajo de los 183 que exige el apartado 6, así que no se
  # entiende producida y el llamador niega la condición de familia monoparental.
  # -- single_parent_family: false (convivencia de 182 días, menos de 183)
  definition result.single_parent_family equals false
  # -- dependent_descendants_income_limit_met: true (rentas anuales del descendiente de $7,999.99)
  definition result.dependent_descendants_income_limit_met equals true
  # -- general_tax_base: $20,000.00
  definition result.general_tax_base equals $20,000.00
  # -- savings_tax_base: $0.00
  definition result.savings_tax_base equals $0.00
  # -- exempt_food_annuities: $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU14_Convivencia_u:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction

scope Test_W2MU14_Convivencia_u:
  # `u` del umbral: 183 días exactos de convivencia. «Durante al menos 183 días al año» es `>=`
  # (ADR 003 §1.1), así que el día exacto basta y la deducción es íntegra.
  # -- single_parent_family: true (convivencia de 183 días)
  definition result.single_parent_family equals true
  # -- dependent_descendants_income_limit_met: true (rentas anuales del descendiente de $7,999.99)
  definition result.dependent_descendants_income_limit_met equals true
  # -- general_tax_base: $20,000.00
  definition result.general_tax_base equals $20,000.00
  # -- savings_tax_base: $0.00
  definition result.savings_tax_base equals $0.00
  # -- exempt_food_annuities: $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_W2MU14_Convivencia_u_mas_1:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction

scope Test_W2MU14_Convivencia_u_mas_1:
  # `u + 0.01` del umbral: 184 días de convivencia, por encima de los 183 exigidos, y el derecho se
  # conserva.
  # -- single_parent_family: true (convivencia de 184 días)
  definition result.single_parent_family equals true
  # -- dependent_descendants_income_limit_met: true (rentas anuales del descendiente de $7,999.99)
  definition result.dependent_descendants_income_limit_met equals true
  # -- general_tax_base: $20,000.00
  definition result.general_tax_base equals $20,000.00
  # -- savings_tax_base: $0.00
  definition result.savings_tax_base equals $0.00
  # -- exempt_food_annuities: $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $303.00
```

## 8. Concurrencia de los tres requisitos

```catala
#[test]
declaration scope Test_W2MU14_Todos_Los_Requisitos:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction

scope Test_W2MU14_Todos_Los_Requisitos:
  # El supuesto completo del art. 1.Dieciséis: familia monoparental, descendientes por debajo de los
  # 8.000 euros de rentas y suma de bases y anualidades exentas dentro del límite. La deducción es
  # la cuantía única de 303,00 euros, no una cuantía por descendiente.
  # -- single_parent_family: true
  definition result.single_parent_family equals true
  # -- dependent_descendants_income_limit_met: true (rentas anuales del descendiente de $7,999.99)
  definition result.dependent_descendants_income_limit_met equals true
  # -- general_tax_base: $20,000.00
  definition result.general_tax_base equals $20,000.00
  # -- savings_tax_base: $2,000.00 (base imponible del ahorro)
  definition result.savings_tax_base equals $2,000.00
  # -- exempt_food_annuities: $1,000.00
  definition result.exempt_food_annuities equals $1,000.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_W2MU14_Falta_Un_Requisito:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction

scope Test_W2MU14_Falta_Un_Requisito:
  # Los tres requisitos son conjuntos: si falla uno solo —aquí las rentas de los descendientes—, la
  # deducción es $0.00 aunque los otros dos se cumplan.
  # -- single_parent_family: true
  definition result.single_parent_family equals true
  # -- dependent_descendants_income_limit_met: false (rentas anuales del descendiente de $8,000.01)
  definition result.dependent_descendants_income_limit_met equals false
  # -- general_tax_base: $20,000.00
  definition result.general_tax_base equals $20,000.00
  # -- savings_tax_base: $2,000.00 (base imponible del ahorro)
  definition result.savings_tax_base equals $2,000.00
  # -- exempt_food_annuities: $1,000.00
  definition result.exempt_food_annuities equals $1,000.00
  assertion result.single_parent_family_deduction = $0.00
```
