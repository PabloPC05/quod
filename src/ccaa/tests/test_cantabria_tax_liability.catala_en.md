> Using Cantabria_tax_liability

# Tests (Coder) — W2-CB-18. Cuota íntegra del art. 73 y cuota líquida autonómica del art. 77 LIRPF

El módulo es un cierre de restas y sumas sobre importes que ya llegan redondeados, así que los casos
se agrupan por lo que cada uno fija: la estructura del art. 77.1 y el reparto del 50 por ciento entre
la cuota estatal y la autonómica, el medio céntimo del art. 77.1.a), la lista de deducciones
autonómicas en sus dos extremos, el suelo del art. 77.2, el ajuste del art. 56.3 y el encadenado del
art. 73 con la escala del art. 1 del Decreto Legislativo 62/2008.

Los importes esperados están calculados a mano desde la escala del art. 1 del Decreto Legislativo
62/2008 y el redondeo de `money` de `src/core/fiscal_types.catala_en.md` §4, sin ejecutar el módulo:

- `escala_general(20.000,00) = 1.875,00`: 13.000,00 × 8,50 % = 1.105,00 y 7.000,00 × 11,00 % =
  770,00. Los dos productos cierran al céntimo, que es la comprobación aritmética de la columna
  «Cuota íntegra» de la tabla del art. 1 (`docs/ADR/003-convenciones-de-modelado.md` §1.2).
- `escala_general(6.000,00) = 510,00`, `escala_general(5.550,00) = 471,75`, `escala_general(5.000,00)
  = 425,00` y `escala_general(1.980,00) = 168,30`, las cuotas del mínimo que el art. 74.1.2.º resta a
  la cuota de la base y las que fija la especialidad del art. 75.
- `escala_general(15.000,00) = 1.105,00 + 2.000,00 × 11,00 % = 1.325,00`, el resto de la base del
  art. 75.
- La escala del ahorro del art. 76 sobre 10.000,00 da `6.000,00 × 9,50 % + 4.000,00 × 10,50 % =
  570,00 + 420,00 = 990,00`.
- Con el mínimo autonómico a cero la cuota íntegra general de una base de 20.000,00 es 1.875,00, que
  es la cuota sobre la que se prueban todas las restas del art. 77.

**Frontera de `$0` del art. 77.2.** El suelo se prueba en el `$0,00` exacto —la cuota líquida queda
en cero sin que la excepción cambie el importe—, un céntimo por encima (`$0,01`) y un céntimo por
debajo (`−$0,01`), que es el único punto en que la excepción del apartado 2 actúa. El punto inferior
de la frontera no es una cuota líquida negativa, sino el supuesto que el propio apartado 2 recorta.

**Medio céntimo del art. 77.1.a).** `0,01 × 50 % = 0,005` se redondea a `$0,01` —al céntimo más
próximo, alejándose de cero—, de modo que una deducción de un céntimo minora la cuota en un céntimo y
no en cero; `0,03 × 50 % = 0,015` da `$0,02` y no `$0,01`, que es lo que distinguiría un redondeo al
par.

**Clases de entrada del ticket.** `empty_and_singleton_list`: `regional_deductions` se prueba vacía y
con un solo importe. `negative_money`: el agregado del art. 68, la deducción autonómica y la base
liquidable general se prueban negativos.

**Reparto del 50 por ciento.** El test de estructura fija que la minoración es la mitad del agregado y
no el agregado entero: 1.000,00 euros de deducciones del art. 68.2 a 68.5 restan 500,00 euros a la
cuota íntegra autonómica, porque el otro 50 por ciento lo resta el art. 67.1.b) a la cuota íntegra
estatal en `State_deductions.StateNetTaxLiability` (W1-16). El módulo no consume esa salida ni le pasa
la suya.

**Ajuste del art. 56.3.** Cantabria no aprueba importes propios de mínimo —el Decreto Legislativo
62/2008 solo regula la escala (art. 1) y las deducciones (art. 2)—, así que el caso real es el de las
dos entradas iguales y ajuste `$0,00`. Los otros dos casos fijan que el ajuste es la diferencia con su
signo y sin recorte, para que el día que la Comunidad module el mínimo el cierre no cambie.

## 1. Art. 77.1 — estructura y reparto del 50 por ciento

```catala
#[test]
declaration scope Test_W2CB18_Coder_Cuota_Liquida_Estructura_Art_77_1:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_W2CB18_Coder_Cuota_Liquida_Estructura_Art_77_1:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $1,875.00
  assertion result.regional_savings_gross_tax = $0.00
  # 1.875,00 − 500,00 (la mitad de 1.000,00, no los 1.000,00) − 300,00.
  assertion result.regional_net_tax_liability = $1,075.00
```

## 2. Art. 77.1.a) — medio céntimo

```catala
#[test]
declaration scope Test_W2CB18_Coder_Medio_Centimo_Art_77_1_a:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_W2CB18_Coder_Medio_Centimo_Art_77_1_a:
  # 1 céntimo de deducción: 0,01 × 50 % = 0,005 → 0,01, no 0,00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,874.99

#[test]
declaration scope Test_W2CB18_Coder_Medio_Centimo_En_La_Cuota:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_W2CB18_Coder_Medio_Centimo_En_La_Cuota:
  # Base de 0,11 euros: la escala da 0,11 × 8,50 % = 0,00935 → 0,01 de cuota íntegra. Con un
  # céntimo de deducción del art. 68, la mitad es 0,005 → 0,01 y la cuota líquida queda en cero; si
  # la mitad se truncara a 0,00 quedaría un céntimo de cuota.
  definition result.general_taxable_base equals $0.11
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.01
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_W2CB18_Coder_Medio_Centimo_Al_Alza_Art_77_1_a:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_W2CB18_Coder_Medio_Centimo_Al_Alza_Art_77_1_a:
  # 3 céntimos de deducción: 0,03 × 50 % = 0,015 → 0,02, ni 0,01 ni 0,03.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.03
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,874.98
```

## 3. Art. 77.1.b) — lista vacía y lista de un solo importe

```catala
#[test]
declaration scope Test_W2CB18_Coder_Lista_Vacia_Deducciones_Autonomicas:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_W2CB18_Coder_Lista_Vacia_Deducciones_Autonomicas:
  # Sin deducciones autonómicas ni del art. 68 la cuota líquida es la íntegra.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,875.00

#[test]
declaration scope Test_W2CB18_Coder_Lista_Unitaria_Deduccion_Autonomica:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_W2CB18_Coder_Lista_Unitaria_Deduccion_Autonomica:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$1,000.00]
  assertion result.regional_net_tax_liability = $875.00
```

## 4. Art. 77.2 — la frontera del suelo en `$0`

```catala
#[test]
declaration scope Test_W2CB18_Coder_Suelo_Cero_Art_77_2:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_W2CB18_Coder_Suelo_Cero_Art_77_2:
  # 3.750,00 × 50 % = 1.875,00 exactos: el resultado es cero y la excepción del apartado 2 no
  # cambia el importe.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $3,750.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_W2CB18_Coder_Suelo_Cero_Un_Centimo_Por_Encima:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_W2CB18_Coder_Suelo_Cero_Un_Centimo_Por_Encima:
  # 3.749,98 × 50 % = 1.874,99: queda un céntimo de cuota líquida.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $3,749.98
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_W2CB18_Coder_Suelo_Cero_Por_Debajo:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_W2CB18_Coder_Suelo_Cero_Por_Debajo:
  # 3.750,02 × 50 % = 1.875,01: la cuota íntegra no llega y el apartado 2 deja la cuota en cero.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $3,750.02
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_W2CB18_Coder_Deducciones_Superan_La_Cuota:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_W2CB18_Coder_Deducciones_Superan_La_Cuota:
  # 1.875,00 − 2.000,00 − 300,00 = −425,00 → 0,00 por el apartado 2.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $4,000.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_net_tax_liability = $0.00
```

## 5. Fuera de dominio: ninguna deducción sube la cuota (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_W2CB18_Coder_Agregado_Negativo_No_Sube_La_Cuota:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_W2CB18_Coder_Agregado_Negativo_No_Sube_La_Cuota:
  # Un agregado del art. 68 negativo daría una mitad negativa que sumaría a la cuota: se acota en
  # cero y la cuota líquida queda en la íntegra.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.regional_deductions equals [-$500.00]
  assertion result.regional_net_tax_liability = $1,875.00

#[test]
declaration scope Test_W2CB18_Coder_Deduccion_Autonomica_Negativa_No_Resta:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_W2CB18_Coder_Deduccion_Autonomica_Negativa_No_Resta:
  # La lista se acota por sumando: el −500,00 no resta de los 100,00 del otro elemento ni de la
  # cuota.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$500.00; $100.00]
  assertion result.regional_net_tax_liability = $1,775.00

#[test]
declaration scope Test_W2CB18_Coder_Base_Liquidable_Negativa:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_W2CB18_Coder_Base_Liquidable_Negativa:
  # Una base liquidable general negativa (arts. 48.a y 50.3 LIRPF) no se grava: cuota íntegra cero y
  # cuota líquida cero.
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00
```

## 6. Art. 56.3 — ajuste del mínimo personal y familiar

```catala
#[test]
declaration scope Test_W2CB18_Coder_Ajuste_Cero_Art_56_3:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_W2CB18_Coder_Ajuste_Cero_Art_56_3:
  # El caso de Cantabria: el Decreto Legislativo 62/2008 no aprueba importes propios de mínimo, así
  # que el mínimo autonómico es el estatal (5.550,00) y el ajuste es cero. La cuota íntegra general
  # es 1.875,00 − 471,75 = 1.403,25 (art. 74.1.2.º).
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $1,403.25
  assertion result.regional_net_tax_liability = $1,403.25

#[test]
declaration scope Test_W2CB18_Coder_Ajuste_Positivo_Art_56_3:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_W2CB18_Coder_Ajuste_Positivo_Art_56_3:
  # Si la Comunidad aprobara un mínimo de 6.000,00 frente a los 5.550,00 estatales, el ajuste sería
  # +450,00 («incrementados [...] en los importes que [...] hayan sido aprobados») y la cuota íntegra
  # general 1.875,00 − 510,00 = 1.365,00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $6,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $450.00
  assertion result.regional_general_gross_tax = $1,365.00
  assertion result.regional_net_tax_liability = $1,365.00

#[test]
declaration scope Test_W2CB18_Coder_Ajuste_Negativo_Art_56_3:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_W2CB18_Coder_Ajuste_Negativo_Art_56_3:
  # El art. 56.3 admite también la disminución: con el mínimo autonómico por debajo del estatal el
  # ajuste es −1.000,00 y la cuota íntegra general es 1.875,00 − 425,00 = 1.450,00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,000.00
  definition result.state_personal_and_family_allowance equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = -$1,000.00
  assertion result.regional_general_gross_tax = $1,450.00
  assertion result.regional_net_tax_liability = $1,450.00
```

## 7. Art. 73 — las dos cuotas íntegras y el encadenado con la escala, y art. 75

```catala
#[test]
declaration scope Test_W2CB18_Coder_Base_Del_Ahorro:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_W2CB18_Coder_Base_Del_Ahorro:
  # Sin base liquidable general, la cuota íntegra es la del ahorro: 6.000,00 × 9,50 % + 4.000,00 ×
  # 10,50 % = 570,00 + 420,00 = 990,00.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_net_tax_liability = $990.00

#[test]
declaration scope Test_W2CB18_Coder_Las_Dos_Cuotas_Art_73:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_W2CB18_Coder_Las_Dos_Cuotas_Art_73:
  # Art. 73: la cuota íntegra autonómica es la suma de las dos cuantías, 1.875,00 + 990,00 =
  # 2.865,00, y el art. 77.1 la disminuye una sola vez.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $200.00
  definition result.regional_deductions equals [$100.00]
  assertion result.regional_general_gross_tax = $1,875.00
  assertion result.regional_savings_gross_tax = $990.00
  # 2.865,00 − 100,00 (la mitad de 200,00) − 100,00.
  assertion result.regional_net_tax_liability = $2,665.00

#[test]
declaration scope Test_W2CB18_Coder_Anualidades_Art_75:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_W2CB18_Coder_Anualidades_Art_75:
  # Art. 75 LIRPF: escala separada sobre 5.000,00 (425,00) y sobre el resto de la base, 15.000,00
  # (1.325,00), menos la escala sobre el mínimo incrementado en 1.980,00 euros (168,30):
  # 425,00 + 1.325,00 − 168,30 = 1.581,70.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,581.70
  assertion result.regional_net_tax_liability = $1,581.70
```
