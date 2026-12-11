> Using CastileAndLeon_tax_liability

# Tests (Coder) — W2-CL-15. Ajuste del mínimo del art. 56.3 y cuota líquida autonómica del art. 77

Los dos artículos del ticket son restas y sumas sobre importes que ya llegan redondeados, así que
los casos se agrupan por lo que cada uno fija: la estructura del art. 77.1 y el reparto del 50 por
ciento entre la cuota estatal y la autonómica, el medio céntimo del art. 77.1.a), la lista de
deducciones autonómicas en sus tres formas —vacía, de un solo importe y con un importe negativo—,
el suelo del art. 77.2 y el ajuste del art. 56.3.

Los importes esperados están calculados a mano desde la escala del art. 1 del Decreto Legislativo
1/2013 y el redondeo de `money` de `src/core/fiscal_types.catala_en.md` §4, sin ejecutar el módulo:

- `escala_general(20.000,00) = 12.450,00 × 9 % + 7.550,00 × 12 % = 1.120,50 + 906,00 = 2.026,50`
  (el cierre de la columna «Cuota íntegra» del primer tramo es 1.120,50).
- `escala_general(5.550,00) = 499,50` y `escala_general(7.950,00) = 715,50`, los dos mínimos
  autonómicos que se prueban.
- `escala_general(15.000,00) = 1.120,50 + 2.550,00 × 12 % = 1.426,50` y
  `escala_general(5.000,00) = 450,00`, los tramos que necesita el art. 75.
- `escala_general(1.980,00) = 178,20`, el incremento del art. 75.
- La escala del ahorro del art. 76 LIRPF sobre `10.000,00` da `6.000,00 × 9,5 % + 4.000,00 × 10,5 %
  = 570,00 + 420,00 = 990,00`.
- La base `20.000,00` con el mínimo a cero da una cuota íntegra general de `2.026,50` y del ahorro
  de `0,00`, que es la cuota sobre la que se prueban todas las restas del art. 77.

**Frontera de `$0` del art. 77.2.** El suelo se prueba en el `$0,00` exacto —la cuota líquida queda
en cero sin que la excepción cambie el importe—, un céntimo por encima (`$0,01`) y un céntimo por
debajo (`−$0,01`), que es el único punto en que la excepción del apartado 2 actúa. El punto inferior
de la frontera no es una cuota líquida negativa, sino el supuesto que el propio apartado 2 recorta.

**Medio céntimo del art. 77.1.a).** `0,01 × 50 % = 0,005` se redondea a `$0,01` —al céntimo más
próximo, alejándose de cero—, de modo que una deducción de un céntimo minora la cuota en un céntimo
y no en cero; `0,03 × 50 % = 0,015` da `$0,02` y no `$0,01`.

**Clases de entrada del ticket.** `empty_and_singleton_list`: `regional_deductions` se prueba
vacía y con un solo importe. `negative_money`: el agregado del art. 68, la deducción autonómica y
la base liquidable general se prueban negativos.

**Reparto del 50 por ciento.** El test de estructura fija que la minoración es la mitad del agregado
y no el agregado entero: 1.000,00 euros de deducciones del art. 68.2 a 68.5 restan 500,00 euros a la
cuota íntegra autonómica, porque el otro 50 por ciento lo resta el art. 67.1.b) a la cuota íntegra
estatal en `State_deductions.StateNetTaxLiability` (W1-16). El módulo no consume esa salida ni le
pasa la suya.

## 1. Art. 77.1 — estructura y reparto del 50 por ciento

```catala
#[test]
declaration scope Test_W2CL15_Coder_Cuota_Liquida_Estructura_Art_77_1:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_W2CL15_Coder_Cuota_Liquida_Estructura_Art_77_1:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_general_gross_tax = $2,026.50
  assertion result.regional_savings_gross_tax = $0.00
  # 2.026,50 − 500,00 (la mitad de 1.000,00, no los 1.000,00) − 300,00.
  assertion result.regional_net_tax_liability = $1,226.50
```

## 2. Art. 77.1.a) — medio céntimo

```catala
#[test]
declaration scope Test_W2CL15_Coder_Medio_Centimo_Art_77_1_a:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_W2CL15_Coder_Medio_Centimo_Art_77_1_a:
  # 1 céntimo de deducción: 0,01 × 50 % = 0,005 → 0,01, no 0,00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,026.49

#[test]
declaration scope Test_W2CL15_Coder_Medio_Centimo_En_La_Cuota:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_W2CL15_Coder_Medio_Centimo_En_La_Cuota:
  # Base de 0,11 euros: la escala da 0,11 × 9 % = 0,0099 → 0,01 de cuota íntegra. Con un
  # céntimo de deducción del art. 68, la mitad es 0,005 → 0,01 y la cuota líquida queda en
  # cero; si la mitad se truncara a 0,00 quedaría un céntimo de cuota.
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
declaration scope Test_W2CL15_Coder_Medio_Centimo_Al_Alza_Art_77_1_a:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_W2CL15_Coder_Medio_Centimo_Al_Alza_Art_77_1_a:
  # 3 céntimos de deducción: 0,03 × 50 % = 0,015 → 0,02, ni 0,00 ni 0,03.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.03
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,026.48
```

## 3. Art. 77.1.b) — lista vacía, lista de un solo importe y lista de dos

```catala
#[test]
declaration scope Test_W2CL15_Coder_Lista_Vacia_Deducciones_Autonomicas:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_W2CL15_Coder_Lista_Vacia_Deducciones_Autonomicas:
  # Sin deducciones autonómicas ni del art. 68 la cuota líquida es la íntegra.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,026.50

#[test]
declaration scope Test_W2CL15_Coder_Lista_Unitaria_Deduccion_Autonomica:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_W2CL15_Coder_Lista_Unitaria_Deduccion_Autonomica:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$1,000.00]
  assertion result.regional_net_tax_liability = $1,026.50

#[test]
declaration scope Test_W2CL15_Coder_Lista_De_Dos_Deducciones_Se_Suma:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_W2CL15_Coder_Lista_De_Dos_Deducciones_Se_Suma:
  # El art. 77.1.b) resta «el importe de las deducciones»: 250,00 + 750,00 = 1.000,00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$250.00; $750.00]
  assertion result.regional_net_tax_liability = $1,026.50
```

## 4. Art. 77.2 — suelo en `$0`

```catala
#[test]
declaration scope Test_W2CL15_Coder_Suelo_Cero_Art_77_2:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_W2CL15_Coder_Suelo_Cero_Art_77_2:
  # 4.053,00 × 50 % = 2.026,50 exactos: el resultado es cero y la excepción del
  # apartado 2 no cambia el importe.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $4,053.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_W2CL15_Coder_Suelo_Cero_Un_Centimo_Por_Encima:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_W2CL15_Coder_Suelo_Cero_Un_Centimo_Por_Encima:
  # 4.052,98 × 50 % = 2.026,49: queda un céntimo de cuota líquida.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $4,052.98
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_W2CL15_Coder_Suelo_Cero_Por_Debajo:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_W2CL15_Coder_Suelo_Cero_Por_Debajo:
  # 4.053,02 × 50 % = 2.026,51: la cuota íntegra no llega y el apartado 2 la deja en cero.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $4,053.02
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_W2CL15_Coder_Deducciones_Superan_La_Cuota:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_W2CL15_Coder_Deducciones_Superan_La_Cuota:
  # 2.026,50 − 0,00 − 3.000,00 = −973,50 → 0,00 por el apartado 2.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$3,000.00]
  assertion result.regional_net_tax_liability = $0.00
```

## 5. Fuera de dominio: ninguna deducción sube la cuota (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_W2CL15_Coder_Agregado_Negativo_No_Sube_La_Cuota:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_W2CL15_Coder_Agregado_Negativo_No_Sube_La_Cuota:
  # Un agregado del art. 68 negativo daría una mitad negativa que sumaría a la cuota:
  # se acota en cero y la cuota líquida queda en la íntegra.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.regional_deductions equals [-$500.00]
  assertion result.regional_net_tax_liability = $2,026.50

#[test]
declaration scope Test_W2CL15_Coder_Deduccion_Autonomica_Negativa_No_Resta:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_W2CL15_Coder_Deduccion_Autonomica_Negativa_No_Resta:
  # La lista se acota por sumando: el −500,00 no resta de los 100,00 del otro elemento
  # ni de la cuota.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$500.00; $100.00]
  assertion result.regional_net_tax_liability = $1,926.50

#[test]
declaration scope Test_W2CL15_Coder_Base_Liquidable_Negativa:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_W2CL15_Coder_Base_Liquidable_Negativa:
  # Una base liquidable general negativa (arts. 48.a y 50.3 LIRPF) no se grava: cuota
  # íntegra cero y cuota líquida cero.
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
declaration scope Test_W2CL15_Coder_Ajuste_Cero_Art_56_3:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_W2CL15_Coder_Ajuste_Cero_Art_56_3:
  # El mínimo del contribuyente del art. 1 bis.Uno.a) del Decreto Legislativo 1/2013 es
  # 5.550,00 euros, los mismos que fija el art. 57.1 LIRPF, así que con esa única
  # composición el ajuste del art. 56.3 es cero y la cuota íntegra general es
  # 2.026,50 − 499,50 = 1.527,00 (art. 74.1.2.º).
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $1,527.00
  assertion result.regional_net_tax_liability = $1,527.00

#[test]
declaration scope Test_W2CL15_Coder_Ajuste_Positivo_Art_56_3:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_W2CL15_Coder_Ajuste_Positivo_Art_56_3:
  # Mínimo del contribuyente más el primer descendiente del art. 1 bis.Dos.a): 5.550,00 +
  # 2.400,00 = 7.950,00 autonómicos frente a 5.550,00 estatales. El ajuste es +2.400,00 y
  # la cuota íntegra general es 2.026,50 − 715,50 = 1.311,00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $7,950.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $2,400.00
  assertion result.regional_general_gross_tax = $1,311.00
  assertion result.regional_net_tax_liability = $1,311.00

#[test]
declaration scope Test_W2CL15_Coder_Ajuste_Negativo_Art_56_3:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_W2CL15_Coder_Ajuste_Negativo_Art_56_3:
  # El art. 56.3 admite también la disminución («incrementados o disminuidos»), y el ajuste
  # lleva el signo. Las cuantías del art. 1 bis reproducen hoy las estatales, así que este par
  # no es observable con el mínimo de Castilla y León: el caso fija que el módulo no recorta el
  # signo del campo.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $7,950.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = -$2,400.00
  assertion result.regional_general_gross_tax = $1,527.00
  assertion result.regional_net_tax_liability = $1,527.00
```

## 7. Art. 73 — las dos cuotas íntegras, y el art. 75

```catala
#[test]
declaration scope Test_W2CL15_Coder_Base_Del_Ahorro:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_W2CL15_Coder_Base_Del_Ahorro:
  # Sin base liquidable general, la cuota íntegra es la del ahorro: 6.000,00 × 9,5 % +
  # 4.000,00 × 10,5 % = 990,00.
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
declaration scope Test_W2CL15_Coder_Las_Dos_Bases_Se_Suma_Art_73:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_W2CL15_Coder_Las_Dos_Bases_Se_Suma_Art_73:
  # Art. 73: 2.026,50 (general) + 990,00 (ahorro) = 3.016,50, y el art. 77 resta
  # 500,00 + 300,00 = 800,00 sobre la suma de las dos cuotas.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_general_gross_tax = $2,026.50
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_net_tax_liability = $2,216.50

#[test]
declaration scope Test_W2CL15_Coder_Anualidades_Art_75:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_W2CL15_Coder_Anualidades_Art_75:
  # Art. 75 LIRPF: escala separada sobre 5.000,00 (450,00) y sobre el resto de la base,
  # 15.000,00 (1.426,50), menos la escala sobre el mínimo incrementado en 1.980,00 euros
  # (178,20): 450,00 + 1.426,50 − 178,20 = 1.698,30.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,698.30
  assertion result.regional_net_tax_liability = $1,698.30

#[test]
declaration scope Test_W2CL15_Coder_Anualidades_Sin_Derecho_Al_Minimo_Por_Descendientes:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_W2CL15_Coder_Anualidades_Sin_Derecho_Al_Minimo_Por_Descendientes:
  # El art. 75 solo se aplica «sin derecho a la aplicación por estos últimos del mínimo por
  # descendientes»: si los hijos tienen derecho, la escala se aplica de una sola vez a la base
  # liquidable general y la cuota es 2.026,50.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,026.50
  assertion result.regional_net_tax_liability = $2,026.50
```
