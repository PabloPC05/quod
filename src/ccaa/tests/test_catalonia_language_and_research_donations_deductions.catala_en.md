> Using Catalonia_language_and_research_donations_deductions

# Tests de frontera — W2-CT-08. Donaciones a entidades que fomentan la lengua catalana o la
# occitana y a entidades de investigación (arts. 612-6 y 612-7)

Los importes esperados están calculados a mano desde el Decreto Legislativo 1/2024, sin ejecutar el
módulo. Cada deducción es el menor de dos o tres importes legales: el porcentaje del donativo (15 % en
el art. 612-6.1, 30 % en el art. 612-7.1), el tope del 10 % de la cuota íntegra autonómica y, solo en
el art. 612-7.1, el límite conjunto del 100 % que deja disponible la base donada menos la deducción
estatal por esos mismos donativos (ADR 005 §8).

**Los dos porcentajes del texto (15 % y 30 %).** No son umbrales contra los que se compare una base,
sino coeficientes que la ley fija: se prueban por el importe que producen y por el céntimo en que el
producto cambia de valor, que es donde se vería un tipo mal copiado o un redondeo de más. El 15 % de
`$0.03` es 0,0045 y da `$0.00`; el de `$0.07` es 0,0105 y da `$0.01`; el de `$0.10` es exactamente
0,015 y redondea a `$0.02` (mitad al alza, ADR 003 §3.d.4). El 30 % de `$0.05` es el mismo 0,015 y da
`$0.02`. Los tres casos fijan el único redondeo de la cadena: si el módulo redondeara dos veces, el
producto grande de `$1,000.00` seguiría dando `$150.00` y `$300.00`, pero el de `$0.10` daría `$0.01`.

**El tope del 10 % de la cuota íntegra autonómica.** Muerde cuando el 10 % de la cuota es menor que
el 15 % o el 30 % del donativo. La frontera se mide en la cuota, con un donativo muy superior al tope
para que el tope sea el que decide: con `$15.04` de cuota el 10 % es 1,504 y da `$1.50`; con `$15.05`
es 1,505 y redondea a `$1.51`; con `$15.06` es 1,506 y da `$1.51`. El caso de cuota `$1,000.00` con
`$10,000.00` donados separa la lectura del tope de la deducción (100,00 euros) de la lectura del tope
de la base, que daría 7.500,00 euros en el art. 612-6.

**El límite conjunto del 100 % del art. 612-7.1 (ADR 005 §8).** Su frontera es la deducción estatal
que deja el remanente justo en el 30 % del donativo: con `$250.00` donados, mientras la deducción
estatal no pase de `$175.00` la deducción autonómica sigue siendo 75,00 euros (el 30 %) y a partir de
`$175.01` manda el remanente, que da 74,99 euros. El caso de control del ADR —250,00 euros donados con
200,00 de deducción estatal— da 50,00 euros, con sus dos vecinos en 50,01 y 49,99. Cuando la deducción
estatal iguala el donativo el límite del 100 % se agota y la deducción es `$0.00`, y si lo supera el
suelo de `combined_rate_limit` la deja también en `$0.00` y no en un importe con signo.

**El importe `$0`.** Se prueba en `$0` y en `$0.01` en las dos deducciones: un céntimo donado da
0,0015 euros con el 15 % y 0,003 con el 30 %, que redondean a `$0.00`.

**Clase de entrada `negative_money` del ticket (ADR 003 §4.1).** Un donativo negativo, una cuota
íntegra negativa y una deducción estatal mayor que el donativo están fuera de dominio de quien llama
(ADR 003 §4.4) y las dos deducciones se acotan en `$0` con `Money.max`, de modo que el resultado es
`$0.00` y nunca un importe negativo.

## Art. 612-6 — donativos a entidades que fomentan la lengua catalana o la occitana

```catala
#[test]
declaration scope Test_W2CT08_Language_Donativo_Cero:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction
scope Test_W2CT08_Language_Donativo_Cero:
  # Importe `$0`: sin donativos no hay deducción. Art. 612-6.1.
  definition result.donations_to_catalan_language_entities equals $0
  definition result.regional_gross_tax equals $1,000.00
  assertion result.language_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT08_Language_Donativo_Un_Centimo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction
scope Test_W2CT08_Language_Donativo_Un_Centimo:
  # El otro extremo del importe `$0`: el 15 % de un céntimo es 0,0015 y redondea a cero, muy por
  # debajo del tope de 100,00 euros. Art. 612-6.1.
  definition result.donations_to_catalan_language_entities equals $0.01
  definition result.regional_gross_tax equals $1,000.00
  assertion result.language_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT08_Language_Cuota_Cero:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction
scope Test_W2CT08_Language_Cuota_Cero:
  # Cuota íntegra autonómica cero: el tope del 10 % es cero y anula la deducción aunque el
  # donativo sea grande. Art. 612-6.1 y art. 73 LIRPF.
  definition result.donations_to_catalan_language_entities equals $1,000.00
  definition result.regional_gross_tax equals $0
  assertion result.language_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT08_Language_Tipo_Quince_Tres_Centimos:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction
scope Test_W2CT08_Language_Tipo_Quince_Tres_Centimos:
  # 15 % de $0.03 = 0,0045, que no llega al medio céntimo: `$0.00`, no `$0.01`. Art. 612-6.1.
  definition result.donations_to_catalan_language_entities equals $0.03
  definition result.regional_gross_tax equals $1,000.00
  assertion result.language_donations_deduction = $0.00
  assertion result.language_donations_deduction != $0.01
```

```catala
#[test]
declaration scope Test_W2CT08_Language_Tipo_Quince_Siete_Centimos:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction
scope Test_W2CT08_Language_Tipo_Quince_Siete_Centimos:
  # 15 % de $0.07 = 0,0105: el primer céntimo de deducción del art. 612-6.1.
  definition result.donations_to_catalan_language_entities equals $0.07
  definition result.regional_gross_tax equals $1,000.00
  assertion result.language_donations_deduction = $0.01
  assertion result.language_donations_deduction != $0.00
```

```catala
#[test]
declaration scope Test_W2CT08_Language_Tipo_Quince_Diez_Centimos:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction
scope Test_W2CT08_Language_Tipo_Quince_Diez_Centimos:
  # 15 % de $0.10 = 0,015 exacto: el único redondeo de la cadena lo lleva a `$0.02` (mitad al
  # alza, ADR 003 §3.d.4). Un módulo que redondeara dos veces daría `$0.01`. Art. 612-6.1.
  definition result.donations_to_catalan_language_entities equals $0.10
  definition result.regional_gross_tax equals $1,000.00
  assertion result.language_donations_deduction = $0.02
  assertion result.language_donations_deduction != $0.01
```

```catala
#[test]
declaration scope Test_W2CT08_Language_Tipo_Quince_Mil_Euros:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction
scope Test_W2CT08_Language_Tipo_Quince_Mil_Euros:
  # El 15 % de 1.000,00 euros sin que el tope muerda (el 10 % de la cuota son 2.000,00). El tipo
  # mal copiado al 14 % daría 140,00 y al 16 % daría 160,00. Art. 612-6.1.
  definition result.donations_to_catalan_language_entities equals $1,000.00
  definition result.regional_gross_tax equals $20,000.00
  assertion result.language_donations_deduction = $150.00
  assertion result.language_donations_deduction != $140.00
  assertion result.language_donations_deduction != $160.00
```

```catala
#[test]
declaration scope Test_W2CT08_Language_Tope_Diez_U_Menos_Un_Centimo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction
scope Test_W2CT08_Language_Tope_Diez_U_Menos_Un_Centimo:
  # Frontera del tope del 10 % de la cuota por debajo: 10 % de $15.04 = 1,504 y el tope muerde
  # sobre un donativo de un millón. Art. 612-6.1.
  definition result.donations_to_catalan_language_entities equals $1,000,000.00
  definition result.regional_gross_tax equals $15.04
  assertion result.language_donations_deduction = $1.50
  assertion result.language_donations_deduction != $1.51
```

```catala
#[test]
declaration scope Test_W2CT08_Language_Tope_Diez_U:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction
scope Test_W2CT08_Language_Tope_Diez_U:
  # Frontera del tope del 10 % en su punto: 10 % de $15.05 = 1,505, que redondea a `$1.51`.
  # Art. 612-6.1.
  definition result.donations_to_catalan_language_entities equals $1,000,000.00
  definition result.regional_gross_tax equals $15.05
  assertion result.language_donations_deduction = $1.51
  assertion result.language_donations_deduction != $1.50
```

```catala
#[test]
declaration scope Test_W2CT08_Language_Tope_Diez_U_Mas_Un_Centimo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction
scope Test_W2CT08_Language_Tope_Diez_U_Mas_Un_Centimo:
  # Frontera del tope del 10 % por arriba: 10 % de $15.06 = 1,506 y da `$1.51`. Art. 612-6.1.
  definition result.donations_to_catalan_language_entities equals $1,000,000.00
  definition result.regional_gross_tax equals $15.06
  assertion result.language_donations_deduction = $1.51
  assertion result.language_donations_deduction != $1.52
```

```catala
#[test]
declaration scope Test_W2CT08_Language_Tope_Muerde:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction
scope Test_W2CT08_Language_Tope_Muerde:
  # El tope acota la deducción (100,00 euros) y no la base: con 10.000,00 euros donados y una
  # cuota de 1.000,00, el 15 % daría 1.500,00. La lectura del tope de la base daría 7.500,00.
  # Art. 612-6.1.
  definition result.donations_to_catalan_language_entities equals $10,000.00
  definition result.regional_gross_tax equals $1,000.00
  assertion result.language_donations_deduction = $100.00
  assertion result.language_donations_deduction != $1,500.00
  assertion result.language_donations_deduction != $7,500.00
```

```catala
#[test]
declaration scope Test_W2CT08_Language_Donativo_Negativo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction
scope Test_W2CT08_Language_Donativo_Negativo:
  # Clase `negative_money`: un donativo negativo está fuera de dominio y la deducción se acota en
  # `$0`, no devuelve un importe con signo (ADR 003 §4.1). Art. 612-6.1.
  definition result.donations_to_catalan_language_entities equals -$500.00
  definition result.regional_gross_tax equals $1,000.00
  assertion result.language_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT08_Language_Cuota_Negativa:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction
scope Test_W2CT08_Language_Cuota_Negativa:
  # Clase `negative_money`: una cuota íntegra negativa deja el tope en cero en lugar de producir
  # una deducción negativa (ADR 003 §4.1). Art. 612-6.1 y art. 73 LIRPF.
  definition result.donations_to_catalan_language_entities equals $1,000.00
  definition result.regional_gross_tax equals -$1,000.00
  assertion result.language_donations_deduction = $0.00
```

## Art. 612-7 — donativos a entidades que fomentan la investigación

```catala
#[test]
declaration scope Test_W2CT08_Research_Donativo_Cero:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction
scope Test_W2CT08_Research_Donativo_Cero:
  # Importe `$0`: sin donativos no hay deducción. Art. 612-7.1.
  definition result.donations_to_research_entities equals $0
  definition result.regional_gross_tax equals $1,000.00
  definition result.state_donations_deduction_for_same_donations equals $0
  assertion result.research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT08_Research_Donativo_Un_Centimo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction
scope Test_W2CT08_Research_Donativo_Un_Centimo:
  # El otro extremo del importe `$0`: el 30 % de un céntimo es 0,003 y redondea a cero, y el
  # límite del 100 % (0,01) tampoco muerde. Art. 612-7.1.
  definition result.donations_to_research_entities equals $0.01
  definition result.regional_gross_tax equals $1,000.00
  definition result.state_donations_deduction_for_same_donations equals $0
  assertion result.research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT08_Research_Tipo_Treinta_Diez_Centimos:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction
scope Test_W2CT08_Research_Tipo_Treinta_Diez_Centimos:
  # 30 % de $0.05 = 0,015 exacto: el único redondeo lo lleva a `$0.02` y ningún tope muerde
  # (el 100 % son 0,05 y el 10 % de la cuota son 100,00). Art. 612-7.1.
  definition result.donations_to_research_entities equals $0.05
  definition result.regional_gross_tax equals $1,000.00
  definition result.state_donations_deduction_for_same_donations equals $0
  assertion result.research_donations_deduction = $0.02
  assertion result.research_donations_deduction != $0.01
```

```catala
#[test]
declaration scope Test_W2CT08_Research_Tipo_Treinta_Mil_Euros:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction
scope Test_W2CT08_Research_Tipo_Treinta_Mil_Euros:
  # El 30 % de 1.000,00 euros sin que muerda ningún tope (el 10 % de la cuota son 2.000,00 y el
  # límite del 100 % es 1.000,00). Un tipo del 20 % daría 200,00 y uno del 40 %, 400,00.
  # Art. 612-7.1.
  definition result.donations_to_research_entities equals $1,000.00
  definition result.regional_gross_tax equals $20,000.00
  definition result.state_donations_deduction_for_same_donations equals $0
  assertion result.research_donations_deduction = $300.00
  assertion result.research_donations_deduction != $200.00
  assertion result.research_donations_deduction != $400.00
```

```catala
#[test]
declaration scope Test_W2CT08_Research_Tope_Diez_U_Menos_Un_Centimo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction
scope Test_W2CT08_Research_Tope_Diez_U_Menos_Un_Centimo:
  # Frontera del tope del 10 % de la cuota por debajo: 10 % de $15.04 = 1,504. Art. 612-7.1.
  definition result.donations_to_research_entities equals $1,000,000.00
  definition result.regional_gross_tax equals $15.04
  definition result.state_donations_deduction_for_same_donations equals $0
  assertion result.research_donations_deduction = $1.50
  assertion result.research_donations_deduction != $1.51
```

```catala
#[test]
declaration scope Test_W2CT08_Research_Tope_Diez_U:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction
scope Test_W2CT08_Research_Tope_Diez_U:
  # Frontera del tope del 10 % en su punto: 10 % de $15.05 = 1,505, que redondea a `$1.51`.
  # Art. 612-7.1.
  definition result.donations_to_research_entities equals $1,000,000.00
  definition result.regional_gross_tax equals $15.05
  definition result.state_donations_deduction_for_same_donations equals $0
  assertion result.research_donations_deduction = $1.51
  assertion result.research_donations_deduction != $1.50
```

```catala
#[test]
declaration scope Test_W2CT08_Research_Tope_Diez_U_Mas_Un_Centimo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction
scope Test_W2CT08_Research_Tope_Diez_U_Mas_Un_Centimo:
  # Frontera del tope del 10 % por arriba: 10 % de $15.06 = 1,506. Art. 612-7.1.
  definition result.donations_to_research_entities equals $1,000,000.00
  definition result.regional_gross_tax equals $15.06
  definition result.state_donations_deduction_for_same_donations equals $0
  assertion result.research_donations_deduction = $1.51
  assertion result.research_donations_deduction != $1.52
```

```catala
#[test]
declaration scope Test_W2CT08_Research_Tope_Diez_Muerde:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction
scope Test_W2CT08_Research_Tope_Diez_Muerde:
  # El tope del 10 % acota la deducción (100,00 euros) y no la base: con 10.000,00 euros donados y
  # una cuota de 1.000,00, el 30 % daría 3.000,00. Art. 612-7.1.
  definition result.donations_to_research_entities equals $10,000.00
  definition result.regional_gross_tax equals $1,000.00
  definition result.state_donations_deduction_for_same_donations equals $0
  assertion result.research_donations_deduction = $100.00
  assertion result.research_donations_deduction != $3,000.00
```

```catala
#[test]
declaration scope Test_W2CT08_Research_Limite_Cien_Aragon_Control:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction
scope Test_W2CT08_Research_Limite_Cien_Aragon_Control:
  # Caso de control del ADR 005 §8: 250,00 euros donados con una deducción estatal de 200,00 por
  # esos mismos donativos. La autonómica (30 % = 75,00) queda en 250,00 − 200,00 = 50,00 euros.
  # Art. 612-7.1, segunda frase.
  definition result.donations_to_research_entities equals $250.00
  definition result.regional_gross_tax equals $1,000.00
  definition result.state_donations_deduction_for_same_donations equals $200.00
  assertion result.research_donations_deduction = $50.00
  assertion result.research_donations_deduction != $75.00
```

```catala
#[test]
declaration scope Test_W2CT08_Research_Limite_Cien_U_Menos_Un_Centimo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction
scope Test_W2CT08_Research_Limite_Cien_U_Menos_Un_Centimo:
  # Un céntimo menos de deducción estatal (199,99): el remanente del 100 % es 50,01 y pasa a ser
  # la deducción, por debajo del 30 % (75,00). Art. 612-7.1, segunda frase.
  definition result.donations_to_research_entities equals $250.00
  definition result.regional_gross_tax equals $1,000.00
  definition result.state_donations_deduction_for_same_donations equals $199.99
  assertion result.research_donations_deduction = $50.01
  assertion result.research_donations_deduction != $50.00
```

```catala
#[test]
declaration scope Test_W2CT08_Research_Limite_Cien_U_Mas_Un_Centimo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction
scope Test_W2CT08_Research_Limite_Cien_U_Mas_Un_Centimo:
  # Un céntimo más de deducción estatal (200,01): el remanente del 100 % es 49,99.
  # Art. 612-7.1, segunda frase.
  definition result.donations_to_research_entities equals $250.00
  definition result.regional_gross_tax equals $1,000.00
  definition result.state_donations_deduction_for_same_donations equals $200.01
  assertion result.research_donations_deduction = $49.99
  assertion result.research_donations_deduction != $50.00
```

```catala
#[test]
declaration scope Test_W2CT08_Research_Limite_Cien_Frontera_Del_Treinta:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction
scope Test_W2CT08_Research_Limite_Cien_Frontera_Del_Treinta:
  # La frontera del límite del 100 % frente al 30 %: con 250,00 donados, mientras la deducción
  # estatal sea 175,00 o menos el remanente (75,00 o más) no acota y manda el 30 %. 250,00 −
  # 175,00 = 75,00 justo en el límite. Art. 612-7.1, segunda frase.
  definition result.donations_to_research_entities equals $250.00
  definition result.regional_gross_tax equals $1,000.00
  definition result.state_donations_deduction_for_same_donations equals $175.00
  assertion result.research_donations_deduction = $75.00
  assertion result.research_donations_deduction != $74.99
```

```catala
#[test]
declaration scope Test_W2CT08_Research_Limite_Cien_Frontera_Del_Treinta_U_Menos_Un_Centimo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction
scope Test_W2CT08_Research_Limite_Cien_Frontera_Del_Treinta_U_Menos_Un_Centimo:
  # Un céntimo menos de deducción estatal (174,99): el remanente es 75,01 y el 30 % (75,00)
  # sigue siendo el menor. Art. 612-7.1, segunda frase.
  definition result.donations_to_research_entities equals $250.00
  definition result.regional_gross_tax equals $1,000.00
  definition result.state_donations_deduction_for_same_donations equals $174.99
  assertion result.research_donations_deduction = $75.00
  assertion result.research_donations_deduction != $75.01
```

```catala
#[test]
declaration scope Test_W2CT08_Research_Limite_Cien_Frontera_Del_Treinta_U_Mas_Un_Centimo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction
scope Test_W2CT08_Research_Limite_Cien_Frontera_Del_Treinta_U_Mas_Un_Centimo:
  # Un céntimo más de deducción estatal (175,01): el remanente es 74,99 y ya acota al 30 %.
  # Art. 612-7.1, segunda frase.
  definition result.donations_to_research_entities equals $250.00
  definition result.regional_gross_tax equals $1,000.00
  definition result.state_donations_deduction_for_same_donations equals $175.01
  assertion result.research_donations_deduction = $74.99
  assertion result.research_donations_deduction != $75.00
```

```catala
#[test]
declaration scope Test_W2CT08_Research_Limite_Cien_Agotado:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction
scope Test_W2CT08_Research_Limite_Cien_Agotado:
  # La deducción estatal iguala el donativo: el límite del 100 % se agota y la autonómica es
  # `$0.00` aunque el 30 % diera 75,00. Art. 612-7.1, segunda frase.
  definition result.donations_to_research_entities equals $250.00
  definition result.regional_gross_tax equals $1,000.00
  definition result.state_donations_deduction_for_same_donations equals $250.00
  assertion result.research_donations_deduction = $0.00
  assertion result.research_donations_deduction != $75.00
```

```catala
#[test]
declaration scope Test_W2CT08_Research_Limite_Cien_Excedido:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction
scope Test_W2CT08_Research_Limite_Cien_Excedido:
  # Una deducción estatal mayor que el donativo deja el remanente en negativo; el suelo de
  # `combined_rate_limit` lo lleva a cero y la deducción es `$0.00`, no un importe con signo
  # (ADR 003 §4.1 y ADR 005 §8). Art. 612-7.1, segunda frase.
  definition result.donations_to_research_entities equals $250.00
  definition result.regional_gross_tax equals $1,000.00
  definition result.state_donations_deduction_for_same_donations equals $250.01
  assertion result.research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT08_Research_Donativo_Negativo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction
scope Test_W2CT08_Research_Donativo_Negativo:
  # Clase `negative_money`: un donativo negativo está fuera de dominio; el 30 % y el límite del
  # 100 % se acotan en cero y la deducción es `$0.00` (ADR 003 §4.1). Art. 612-7.1.
  definition result.donations_to_research_entities equals -$100.00
  definition result.regional_gross_tax equals $1,000.00
  definition result.state_donations_deduction_for_same_donations equals $0
  assertion result.research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT08_Research_Cuota_Negativa:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction
scope Test_W2CT08_Research_Cuota_Negativa:
  # Clase `negative_money`: una cuota íntegra autonómica negativa deja el tope del 10 % en cero
  # (ADR 003 §4.1). Art. 612-7.1 y art. 73 LIRPF.
  definition result.donations_to_research_entities equals $1,000.00
  definition result.regional_gross_tax equals -$1,000.00
  definition result.state_donations_deduction_for_same_donations equals $0
  assertion result.research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT08_Research_Deduccion_Estatal_Negativa:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction
scope Test_W2CT08_Research_Deduccion_Estatal_Negativa:
  # Clase `negative_money`: una deducción estatal negativa no amplía el límite del 100 % más allá
  # del importe donado, porque el remanente se acota en el propio donativo: 250,00 + 10,00 del
  # signo quedarían en 260,00, y el módulo devuelve el 30 % (75,00) sin pasar de 250,00.
  # Art. 612-7.1, segunda frase y ADR 005 §8.
  definition result.donations_to_research_entities equals $250.00
  definition result.regional_gross_tax equals $1,000.00
  definition result.state_donations_deduction_for_same_donations equals -$10.00
  assertion result.research_donations_deduction = $75.00
  assertion result.research_donations_deduction != $78.00
```
