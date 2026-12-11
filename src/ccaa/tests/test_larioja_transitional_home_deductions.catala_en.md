> Using LaRioja_transitional_home_deductions
> Using Fiscal_types

# Tests de frontera — W2-LR-14. Deducciones transitorias por rehabilitación y por adquisición o construcción de vivienda habitual (DT 1.ª a y b, DT 2.ª)

El ticket fija dos umbrales en dinero y uno en edad. El de 9.040 euros es la base máxima de la
disposición transitoria segunda 2 y se prueba en sus tres puntos sobre las dos magnitudes que lo
comparan: la cantidad satisfecha, que se acota en él, y la base estatal de la disposición transitoria
decimoctava, que se le resta. El de 1.800 euros es el límite de la base liquidable del ahorro del
apartado 2.º de las dos letras, que el *scope* no compara: lo resuelve `LaRiojaDeductionsIncomeLimits`
(W2-LR-03) y aquí llega como `income_limit_met`, de modo que sus tres puntos se prueban sobre ese
booleano, con los importes de la base del ahorro escritos en el comentario de cada caso. El umbral de
36 años de la disposición transitoria segunda 4 —«no haya cumplido los 36 años de edad a la
finalización del periodo impositivo»— se prueba en años cumplidos a la fecha de devengo.

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `$9,040.00` | DT 2.ª 2, base máxima | cantidad satisfecha, con la base estatal en `$0.00` | 632,80 € al 7 % en 9.039,99 € (= 632,7993), en 9.040,00 € y en 9.040,01 € (ya acotada) |
| `$9,040.00` | DT 2.ª 2, base máxima | cantidad que se resta de 9.040 euros | base de 8.847,00 € con 193,00 € restados; de 0,01 € con 9.039,99 €; de 0,00 € con 9.040,00 € y con 9.040,01 € |
| `$1,800.00` | DT 1.ª a) 2.º y b) 2.º, base del ahorro | `income_limit_met` de W2-LR-03 | 7 % / 5 % con ahorro de $1,799.99 y de $1,800.00 (no supera); 5 % / 3 % con $1,800.01 |
| `36` años | DT 2.ª 4, consideración de joven | edad cumplida a la fecha de devengo | queda en el 2 % / sin derecho con 36 años cumplidos el mismo día del devengo; mantiene el 5 % con 35 años y un día antes |
| `$0` y `$0.01` | DT 1.ª a) y b) | cantidad satisfecha | `$0.00` en los dos: el 5 % de un céntimo son 0,0005 euros |

Los importes esperados están calculados a mano desde los dos preceptos, con una sola conversión a
`money` por deducción (ADR 003 §3.d.1):

- letra a): `tipo × min(cantidades satisfechas; max(0; 9.040,00 − max(0; base estatal)))`, con el tipo
  elegido por la cadena de excepciones —2 % el resto de contribuyentes, 5 % los jóvenes y 7 % los
  jóvenes con el límite de renta cumplido— y suelo en cero en la base máxima, en la base de la
  deducción y en el resultado.
- letra b): `tipo × min(cantidades satisfechas; max(0; 9.040,00 − max(0; base estatal)))`, con el tipo
  —3 % los jóvenes y 5 % los jóvenes con el límite de renta cumplido— y `$0.00` sin menos de 36 años.
- la base máxima se acota en cero porque una diferencia negativa no genera base y la base estatal que
  se resta no admite signo (ADR 003 §4.1): ninguna de las dos puede elevar el tope por encima de los
  9.040 euros del precepto.

Las tres clases de entrada del ticket se cubren así:

- `negative_money`: una cantidad satisfecha negativa en los dos *scope* —la base se acota en cero y la
  deducción es `$0.00`— y una base estatal negativa en la letra a), que se acota en `$0` antes de la
  resta para que el tope no crezca por encima de 9.040 euros (ADR 003 §4.1).
- `zero_divisor`: la base estatal de la disposición transitoria decimoctava vale `$0.00` —nada que
  restar de los 9.040 euros— y `$9,040.00` —la base máxima se queda en cero—. El módulo no divide por
  nada; las dos bases de la disposición transitoria segunda 2 son las magnitudes que hay que blindar y
  se acotan en `$0` antes y después de la resta.
- `boundary_dates`: las fechas de devengo `|2026-12-31|`, `|2028-02-29|` —fin de mes y 29 de febrero
  bisiesto, los dos extremos del cómputo de años— y el 28 de febrero de un año bisiesto, en el que el
  aniversario de quien nació un 29 de febrero todavía no ha llegado (ADR 003, divergencia D-2).

## 1. Frontera de la base máxima de la disposición transitoria segunda 2: 9.040,00 euros

```catala
#[test]
declaration scope Test_W2LR14_Coder_Rehabilitacion_Base_Umbral_Menos_Un_Centimo:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction

scope Test_W2LR14_Coder_Rehabilitacion_Base_Umbral_Menos_Un_Centimo:
  # 9.039,99 euros de cantidad satisfecha, con la base estatal en cero: un céntimo por debajo de la
  # base máxima del 7 %, que son 0,07 × 9.039,99 = 632,7993 euros, redondeados a 632,80.
  definition result.amounts_satisfied equals $9,039.99
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $632.80
  assertion result.transitional_rehabilitation_deduction_base = $9,039.99
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Rehabilitacion_Base_En_El_Umbral:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction

scope Test_W2LR14_Coder_Rehabilitacion_Base_En_El_Umbral:
  # 9.040,00 euros exactos: la base máxima de la disposición transitoria segunda 2 se alcanza justo y
  # el 7 % son 632,80 euros exactos.
  definition result.amounts_satisfied equals $9,040.00
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $632.80
  assertion result.transitional_rehabilitation_deduction_base = $9,040.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Rehabilitacion_Base_Umbral_Mas_Un_Centimo:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction

scope Test_W2LR14_Coder_Rehabilitacion_Base_Umbral_Mas_Un_Centimo:
  # 9.040,01 euros: la base se acota en 9.040,00 antes de aplicar el 7 %, así que la deducción no
  # crece y la base consumida que se publica para la letra d) sigue en 9.040,00 euros.
  definition result.amounts_satisfied equals $9,040.01
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $632.80
  assertion result.transitional_rehabilitation_deduction_base = $9,040.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Rehabilitacion_Base_Muy_Por_Encima_Del_Umbral:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction

scope Test_W2LR14_Coder_Rehabilitacion_Base_Muy_Por_Encima_Del_Umbral:
  # 20.000,00 euros: el 7 % serían 1.400,00 euros, pero la base máxima los deja en 632,80. Fija que
  # el tope de la base no es cosmético.
  definition result.amounts_satisfied equals $20,000.00
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $632.80
  assertion result.transitional_rehabilitation_deduction_base = $9,040.00
```

## 2. La base que se resta de los 9.040 euros: base estatal de la disposición transitoria decimoctava

```catala
#[test]
declaration scope Test_W2LR14_Coder_Resta_Base_Estatal_Por_Encima_Del_Umbral:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction

scope Test_W2LR14_Coder_Resta_Base_Estatal_Por_Encima_Del_Umbral:
  # Base estatal de 9.039,99 euros: la base máxima se queda en 0,01 euros y el 5 % son 0,0005 euros,
  # que no llegan al céntimo. La base consumida que se publica para la letra d) es ese céntimo.
  definition result.amounts_satisfied equals $20,000.00
  definition result.state_home_investment_deduction_base equals $9,039.99
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $0.00
  assertion result.transitional_rehabilitation_deduction_base = $0.01
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Resta_Base_Estatal_En_El_Umbral:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction

scope Test_W2LR14_Coder_Resta_Base_Estatal_En_El_Umbral:
  # Base estatal de 9.040,00 euros exactos: la diferencia es cero, no hay base y la deducción es cero
  # sin que la regla del «resto de contribuyentes» llegue a aplicarse.
  definition result.amounts_satisfied equals $20,000.00
  definition result.state_home_investment_deduction_base equals $9,040.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $0.00
  assertion result.transitional_rehabilitation_deduction_base = $0.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Resta_Base_Estatal_Umbral_Mas_Un_Centimo:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction

scope Test_W2LR14_Coder_Resta_Base_Estatal_Umbral_Mas_Un_Centimo:
  # Base estatal de 9.040,01 euros: la diferencia sería negativa y no genera base («no se tendrá en
  # cuenta»), así que la base máxima, la base consumida y la deducción se quedan en cero.
  definition result.amounts_satisfied equals $20,000.00
  definition result.state_home_investment_deduction_base equals $9,040.01
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $0.00
  assertion result.transitional_rehabilitation_deduction_base = $0.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Resta_Base_Estatal_De_Cero:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction

scope Test_W2LR14_Coder_Resta_Base_Estatal_De_Cero:
  # Base estatal de 0,00 euros —nada que restar de los 9.040 euros, el caso de quien no practica la
  # deducción estatal del régimen transitorio—: el 5 % de 1.000,00 euros son 50,00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $50.00
  assertion result.transitional_rehabilitation_deduction_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Resta_Base_Estatal_Parcial:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction

scope Test_W2LR14_Coder_Resta_Base_Estatal_Parcial:
  # Base estatal de 193,00 euros: la base máxima queda en 9.040,00 − 193,00 = 8.847,00 euros y el 5 %
  # de 8.847,00 son 442,35. Es el caso corriente de quien practica las dos deducciones.
  definition result.amounts_satisfied equals $20,000.00
  definition result.state_home_investment_deduction_base equals $193.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $442.35
  assertion result.transitional_rehabilitation_deduction_base = $8,847.00
```

## 3. Los tres tipos de la letra a): 2 %, 5 % y 7 %

```catala
#[test]
declaration scope Test_W2LR14_Coder_Rehabilitacion_Resto_De_Contribuyentes_Dos_Por_Ciento:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction

scope Test_W2LR14_Coder_Rehabilitacion_Resto_De_Contribuyentes_Dos_Por_Ciento:
  # 36 años cumplidos el mismo día del devengo —nacido el 31 de diciembre de 1990 y devengo el 31 de
  # diciembre de 2026—: no es «joven» (DT 2.ª 4), así que le corresponde el 2 % del «resto de
  # contribuyentes» del apartado 3.º y no el 7 % de los jóvenes, aunque cumpla el límite de renta.
  definition result.amounts_satisfied equals $1,000.00
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $20.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Rehabilitacion_Jovenes_Cinco_Por_Ciento:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction

scope Test_W2LR14_Coder_Rehabilitacion_Jovenes_Cinco_Por_Ciento:
  # 35 años cumplidos y el límite de base liquidable incumplido: el joven aplica el 5 % del apartado
  # 1.º, que no depende de la renta. 0,05 × 1.000,00 = 50,00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Rehabilitacion_Jovenes_Con_Limite_Siete_Por_Ciento:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction

scope Test_W2LR14_Coder_Rehabilitacion_Jovenes_Con_Limite_Siete_Por_Ciento:
  # Joven con el límite de la letra común cumplido: el 7 % del apartado 2.º sustituye al 5 %.
  # 0,07 × 1.000,00 = 70,00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $70.00
```

## 4. Frontera de los 36 años de la disposición transitoria segunda 4

```catala
#[test]
declaration scope Test_W2LR14_Coder_Rehabilitacion_Un_Dia_Antes_De_Los_36:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction

scope Test_W2LR14_Coder_Rehabilitacion_Un_Dia_Antes_De_Los_36:
  # Nacido el 31 de diciembre de 1990 y devengo el 30 de diciembre de 2026: todavía no ha cumplido los
  # 36 años, así que es joven y aplica el 5 %.
  definition result.amounts_satisfied equals $1,000.00
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-30|
  definition result.filing_mode equals Individual
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Rehabilitacion_Nacido_Un_29_De_Febrero_Antes_Del_Aniversario:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction

scope Test_W2LR14_Coder_Rehabilitacion_Nacido_Un_29_De_Febrero_Antes_Del_Aniversario:
  # Nacido el 29 de febrero de 1992 y devengo el 28 de febrero de 2028 —año bisiesto, donde el
  # aniversario es el 29—: 35 años cumplidos, luego es joven y aplica el 5 %.
  definition result.amounts_satisfied equals $1,000.00
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2028-02-28|
  definition result.filing_mode equals Individual
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Rehabilitacion_Nacido_Un_29_De_Febrero_En_El_Aniversario:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction

scope Test_W2LR14_Coder_Rehabilitacion_Nacido_Un_29_De_Febrero_En_El_Aniversario:
  # El mismo contribuyente con el devengo el 29 de febrero de 2028: cumple los 36 años ese día y pasa
  # al 2 % del «resto de contribuyentes».
  definition result.amounts_satisfied equals $1,000.00
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2028-02-29|
  definition result.filing_mode equals Individual
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $20.00
```

## 5. Suelo en `$0`: cantidad satisfecha de cero y de un céntimo

```catala
#[test]
declaration scope Test_W2LR14_Coder_Rehabilitacion_Suelo_En_Cero:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction

scope Test_W2LR14_Coder_Rehabilitacion_Suelo_En_Cero:
  # Cantidad satisfecha de 0,00 euros: el 7 % es 0,00 y la base consumida también.
  definition result.amounts_satisfied equals $0.00
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $0.00
  assertion result.transitional_rehabilitation_deduction_base = $0.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Rehabilitacion_Suelo_En_Un_Centimo:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction

scope Test_W2LR14_Coder_Rehabilitacion_Suelo_En_Un_Centimo:
  # Cantidad satisfecha de 0,01 euros al 5 %: 0,0005 euros, que se redondean a 0,00. La base consumida
  # sí es el céntimo satisfecho.
  definition result.amounts_satisfied equals $0.01
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $0.00
  assertion result.transitional_rehabilitation_deduction_base = $0.01
```

## 6. Clase de entrada `negative_money`

```catala
#[test]
declaration scope Test_W2LR14_Coder_Rehabilitacion_Cantidad_Negativa:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction

scope Test_W2LR14_Coder_Rehabilitacion_Cantidad_Negativa:
  # Cantidad satisfecha de -1.000,00 euros —dato fuera de contrato del llamador—: el suelo en `$0` de
  # la base de la deducción impide una deducción negativa que aumentaría la cuota (ADR 003 §4.1).
  definition result.amounts_satisfied equals -$1,000.00
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $0.00
  assertion result.transitional_rehabilitation_deduction_base = $0.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Rehabilitacion_Base_Estatal_Negativa:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction

scope Test_W2LR14_Coder_Rehabilitacion_Base_Estatal_Negativa:
  # Base estatal de -1.000,00 euros: la base que se resta se acota en `$0` antes de la resta, de modo
  # que el tope no crece por encima de los 9.040 euros del precepto. El 5 % de 1.000,00 son 50,00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.state_home_investment_deduction_base equals -$1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $50.00
  assertion result.transitional_rehabilitation_deduction_base = $1,000.00
```

## 7. Letra b): el 3 %, el 5 % y la ausencia de derecho

```catala
#[test]
declaration scope Test_W2LR14_Coder_Adquisicion_Jovenes_Tres_Por_Ciento:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction

scope Test_W2LR14_Coder_Adquisicion_Jovenes_Tres_Por_Ciento:
  # 35 años cumplidos y límite de base liquidable incumplido: el 3 % del apartado 1.º de la letra b),
  # que no depende de la renta. 0,03 × 1.000,00 = 30,00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.income_limit_met equals false
  assertion result.transitional_acquisition_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Adquisicion_Jovenes_Con_Limite_Cinco_Por_Ciento:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction

scope Test_W2LR14_Coder_Adquisicion_Jovenes_Con_Limite_Cinco_Por_Ciento:
  # Joven con el límite de la letra común cumplido: el 5 % del apartado 2.º. 0,05 × 1.000,00 = 50,00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Adquisicion_Sin_Menos_De_36_Anos:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction

scope Test_W2LR14_Coder_Adquisicion_Sin_Menos_De_36_Anos:
  # 36 años cumplidos el mismo día del devengo: la letra b) es una deducción «para los jóvenes», de
  # modo que sin ese requisito no hay derecho aunque se cumpla el límite de renta.
  definition result.amounts_satisfied equals $1,000.00
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $0.00
```

## 8. Frontera del límite de la base liquidable del ahorro: 1.800,00 euros

El *scope* no compara esta magnitud: `income_limit_met` llega resuelto de `LaRiojaDeductionsIncomeLimits`
(W2-LR-03), que es quien aplica «siempre que la base liquidable del ahorro ... no supere los 1.800
euros» con `<=`. Los tres casos dejan escritos los importes del ahorro para que el cruce con W2-LR-03
se pueda seguir de un vistazo.

```catala
#[test]
declaration scope Test_W2LR14_Coder_Adquisicion_Ahorro_Umbral_Menos_Un_Centimo:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction

scope Test_W2LR14_Coder_Adquisicion_Ahorro_Umbral_Menos_Un_Centimo:
  # Base liquidable del ahorro de $1,799.99: no supera los $1,800.00 del apartado 2.º, así que
  # `income_limit_met` es cierto y el joven aplica el 5 %.
  definition result.amounts_satisfied equals $1,000.00
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Adquisicion_Ahorro_En_El_Umbral:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction

scope Test_W2LR14_Coder_Adquisicion_Ahorro_En_El_Umbral:
  # Base liquidable del ahorro de $1,800.00 exactos: «no supere» deja el valor exacto dentro (ADR 003
  # §1.1), así que `income_limit_met` es cierto y el tipo es el 5 %.
  definition result.amounts_satisfied equals $1,000.00
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Adquisicion_Ahorro_Umbral_Mas_Un_Centimo:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction

scope Test_W2LR14_Coder_Adquisicion_Ahorro_Umbral_Mas_Un_Centimo:
  # Base liquidable del ahorro de $1,800.01: supera el umbral, `income_limit_met` es falso y el joven
  # se queda en el 3 % del apartado 1.º. 0,03 × 1.000,00 = 30,00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.income_limit_met equals false
  assertion result.transitional_acquisition_deduction = $30.00
```

## 9. Base máxima y suelo de la letra b)

```catala
#[test]
declaration scope Test_W2LR14_Coder_Adquisicion_Base_Umbral_Menos_Un_Centimo:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction

scope Test_W2LR14_Coder_Adquisicion_Base_Umbral_Menos_Un_Centimo:
  # 9.039,99 euros de cantidad satisfecha: 0,05 × 9.039,99 = 451,9995, que se redondean a 452,00. En
  # el umbral y por encima el resultado es el mismo porque la base se acota en 9.040,00 (el 5 % de
  # 9.040,00 son 452,00 exactos).
  definition result.amounts_satisfied equals $9,039.99
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $452.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Adquisicion_Base_En_El_Umbral:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction

scope Test_W2LR14_Coder_Adquisicion_Base_En_El_Umbral:
  # 9.040,00 euros exactos: el 5 % son 452,00 euros y la base máxima del precepto se alcanza justo.
  definition result.amounts_satisfied equals $9,040.00
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $452.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Adquisicion_Base_Umbral_Mas_Un_Centimo:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction

scope Test_W2LR14_Coder_Adquisicion_Base_Umbral_Mas_Un_Centimo:
  # 9.040,01 euros: la base se acota antes del porcentaje, así que la deducción no crece.
  definition result.amounts_satisfied equals $9,040.01
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $452.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Adquisicion_Base_Maxima_Con_Base_Estatal_Parcial:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction

scope Test_W2LR14_Coder_Adquisicion_Base_Maxima_Con_Base_Estatal_Parcial:
  # Base estatal de 4.040,00 euros: la base máxima queda en 5.000,00 y el 5 % son 250,00, no los
  # 1.000,00 que saldrían sin el tope. Fija que la resta de la disposición transitoria segunda 2 muerde
  # también en la letra b), que el precepto nombra expresamente.
  definition result.amounts_satisfied equals $20,000.00
  definition result.state_home_investment_deduction_base equals $4,040.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Adquisicion_Base_Maxima_Agotada:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction

scope Test_W2LR14_Coder_Adquisicion_Base_Maxima_Agotada:
  # Base estatal de 9.040,00 euros exactos: no queda base máxima y la deducción es cero aunque se
  # satisfagan 20.000,00 euros.
  definition result.amounts_satisfied equals $20,000.00
  definition result.state_home_investment_deduction_base equals $9,040.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Adquisicion_Suelo_En_Cero:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction

scope Test_W2LR14_Coder_Adquisicion_Suelo_En_Cero:
  # Cantidad satisfecha de 0,00 euros: el 5 % es 0,00.
  definition result.amounts_satisfied equals $0.00
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Adquisicion_Suelo_En_Un_Centimo:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction

scope Test_W2LR14_Coder_Adquisicion_Suelo_En_Un_Centimo:
  # Cantidad satisfecha de 0,01 euros: 0,05 × 0,01 = 0,0005 euros, que se redondean a 0,00.
  definition result.amounts_satisfied equals $0.01
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR14_Coder_Adquisicion_Cantidad_Negativa:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction

scope Test_W2LR14_Coder_Adquisicion_Cantidad_Negativa:
  # Cantidad satisfecha de -1.000,00 euros —dato fuera de contrato del llamador—: la base se acota en
  # `$0` y la deducción no puede ser negativa (ADR 003 §4.1).
  definition result.amounts_satisfied equals -$1,000.00
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $0.00
```
