> Using Catalonia_minimum

# Tests de frontera — W2-CT-02. Mínimo personal y familiar autonómico de Cataluña (art. 611-2)

Los dos umbrales del ticket son los del art. 57.2 LIRPF —«una edad superior a 65 años» y «Si la
edad es superior a 75 años»—, y son comparaciones de edad, no importes con céntimos: el ADR 003
§1.3 los resuelve con los años cumplidos, así que se prueban en `u-1`, `u` y `u+1` (64, 65 y 66;
74, 75 y 76) y, en céntimos de umbral, en la víspera y el día del aniversario, que es donde el
cómputo de la edad cambia de un día para otro. El punto `0` aparece en el importe del mínimo
—nacido el mismo ejercicio— y en la suma del art. 56.3 con los cuatro mínimos a cero.

La clase de entrada del ticket es `boundary_dates`: el devengo del ejercicio cae en fin de mes
(31 de diciembre, art. 12.2 LIRPF) y el período puede acortarse por fallecimiento (art. 13.2), de
modo que se prueban devengos el 27, el 28 y el 31, y un nacimiento el 29 de febrero de un año
bisiesto, cuyo aniversario se recorta al 28 de febrero en los años que no lo son (ADR 001). No hay
división ni producto en este módulo, así que no hay `zero_divisor` que blindar, y los dos `scope`
no reciben ninguna lista: ningún mínimo entra como `list`, entran ya sumados por `Minimo_personal`.

Los importes esperados están calculados a mano desde el art. 611-2 del Decreto Legislativo 1/2024
y los arts. 56.3 y 57 de la Ley 35/2006, sin ejecutar el módulo: 5.550 euros de cuantía general,
5.550 + 1.150 = 6.700 con más de 65 años y 5.550 + 1.150 + 1.400 = 8.100 con más de 75.

```catala
#[test]
declaration scope Test_W2CT02_Coder_Uno_Edad_Cero:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_W2CT02_Coder_Uno_Edad_Cero:
  # Punto 0 del umbral de edad: contribuyente nacido en el propio ejercicio. Art. 611-2:
  # «con carácter general, de 5.550 euros anuales», sin ningún aumento del art. 57.2.
  definition result.taxpayer_birth_date equals |2026-06-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,550
```

```catala
#[test]
declaration scope Test_W2CT02_Coder_Uno_Edad_64:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_W2CT02_Coder_Uno_Edad_64:
  # u-1 del umbral de 65 años: 64 años cumplidos al devengo no alcanzan el aumento de
  # 1.150 euros del art. 57.2 LIRPF, así que el mínimo es la cuantía del art. 611-2.
  definition result.taxpayer_birth_date equals |1962-06-15|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,550
```

```catala
#[test]
declaration scope Test_W2CT02_Coder_Uno_Edad_65:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_W2CT02_Coder_Uno_Edad_65:
  # u del umbral de 65 años: «una edad superior a 65 años» son 65 años cumplidos o más
  # (ADR 002 y ADR 003 §1.3). 5.550 + 1.150 = 6.700 euros.
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700
```

```catala
#[test]
declaration scope Test_W2CT02_Coder_Uno_Edad_66:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_W2CT02_Coder_Uno_Edad_66:
  # u+1 del umbral de 65 años: sigue sin alcanzar los 75, así que el aumento es el de los
  # 65 y nada más.
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700
```

```catala
#[test]
declaration scope Test_W2CT02_Coder_Uno_Edad_74:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_W2CT02_Coder_Uno_Edad_74:
  # u-1 del umbral de 75 años: los 1.400 euros adicionales del art. 57.2, segundo inciso,
  # todavía no se aplican y el mínimo sigue en 5.550 + 1.150 = 6.700 euros.
  definition result.taxpayer_birth_date equals |1952-06-15|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700
```

```catala
#[test]
declaration scope Test_W2CT02_Coder_Uno_Edad_75:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_W2CT02_Coder_Uno_Edad_75:
  # u del umbral de 75 años: «Si la edad es superior a 75 años, el mínimo se aumentará
  # adicionalmente en 1.400 euros anuales». El aumento es adicional y se acumula sobre el de
  # los 65: 5.550 + 1.150 + 1.400 = 8.100 euros.
  definition result.taxpayer_birth_date equals |1951-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,100
```

```catala
#[test]
declaration scope Test_W2CT02_Coder_Uno_Edad_76:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_W2CT02_Coder_Uno_Edad_76:
  # u+1 del umbral de 75 años: el mínimo se queda en los 8.100 euros, sin ningún aumento
  # posterior al de los 75 porque el art. 57.2 no fija ninguno.
  definition result.taxpayer_birth_date equals |1950-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,100
```

```catala
#[test]
declaration scope Test_W2CT02_Coder_Uno_Vespera_Aniversario_65:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_W2CT02_Coder_Uno_Vespera_Aniversario_65:
  # Frontera de un día del umbral de 65 años: nace el 1 de enero de 1962, así que el devengo
  # del 31 de diciembre de 2026 cae un día antes de su sexagésimo quinto aniversario: tiene
  # 64 años cumplidos y no hay aumento.
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,550
```

```catala
#[test]
declaration scope Test_W2CT02_Coder_Uno_Aniversario_65_El_Dia_Del_Devengo:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_W2CT02_Coder_Uno_Aniversario_65_El_Dia_Del_Devengo:
  # El mismo umbral por el otro lado: nace el 31 de diciembre de 1961 y cumple los 65 el
  # propio día del devengo, de modo que el aumento del art. 57.2 ya se aplica.
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700
```

```catala
#[test]
declaration scope Test_W2CT02_Coder_Uno_Vespera_Aniversario_75:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_W2CT02_Coder_Uno_Vespera_Aniversario_75:
  # Frontera de un día del umbral de 75 años: nace el 1 de enero de 1952, así que el devengo
  # del 31 de diciembre de 2026 cae un día antes de su septuagésimo quinto aniversario: 74
  # años cumplidos y sin los 1.400 euros adicionales.
  definition result.taxpayer_birth_date equals |1952-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700
```

```catala
#[test]
declaration scope Test_W2CT02_Coder_Uno_Aniversario_75_El_Dia_Del_Devengo:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_W2CT02_Coder_Uno_Aniversario_75_El_Dia_Del_Devengo:
  # Cumple los 75 el día del devengo: el segundo inciso del art. 57.2 se aplica el mismo
  # día y el mínimo pasa a 8.100 euros.
  definition result.taxpayer_birth_date equals |1951-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,100
```

```catala
#[test]
declaration scope Test_W2CT02_Coder_Uno_Devengo_28_Febrero_Vespera:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_W2CT02_Coder_Uno_Devengo_28_Febrero_Vespera:
  # `boundary_dates`: devengo en fin de mes, por fallecimiento el 27 de febrero de 2026
  # (art. 13.2 LIRPF). El contribuyente nace el 28 de febrero de 1961, así que un día antes
  # de su aniversario tiene 64 años y el mínimo es la cuantía general del art. 611-2.
  definition result.taxpayer_birth_date equals |1961-02-28|
  definition result.accrual_date equals |2026-02-27|
  assertion result.regional_taxpayer_personal_allowance = $5,550
```

```catala
#[test]
declaration scope Test_W2CT02_Coder_Uno_Devengo_28_Febrero_Aniversario:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_W2CT02_Coder_Uno_Devengo_28_Febrero_Aniversario:
  # El día del aniversario, con el devengo en fin de mes (28 de febrero de 2026), ya son 65
  # años cumplidos y el aumento de 1.150 euros se aplica: 6.700 euros.
  definition result.taxpayer_birth_date equals |1961-02-28|
  definition result.accrual_date equals |2026-02-28|
  assertion result.regional_taxpayer_personal_allowance = $6,700
```

```catala
#[test]
declaration scope Test_W2CT02_Coder_Uno_Nacido_29_Febrero:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_W2CT02_Coder_Uno_Nacido_29_Febrero:
  # `boundary_dates`: nacimiento el 29 de febrero de un año bisiesto. El aniversario se
  # recorta al 28 de febrero en los años que no son bisiestos y el cómputo no falla con
  # «ambiguous date computation» (ADR 001 y ADR 003 §2.2): nace el 29-02-1960, tiene 66 años
  # al devengo y le corresponde el aumento de los 65, 6.700 euros.
  definition result.taxpayer_birth_date equals |1960-02-29|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700
```

```catala
#[test]
declaration scope Test_W2CT02_Coder_Uno_Nacido_29_Febrero_Vespera_Aniversario:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_W2CT02_Coder_Uno_Nacido_29_Febrero_Vespera_Aniversario:
  # El día anterior al aniversario recortado: devengo el 27 de febrero de 2026 y nacimiento
  # el 29 de febrero de 1960. Todavía tiene 65 años cumplidos y el aumento es el de los 65,
  # no el de los 75.
  definition result.taxpayer_birth_date equals |1960-02-29|
  definition result.accrual_date equals |2026-02-27|
  assertion result.regional_taxpayer_personal_allowance = $6,700
```

```catala
#[test]
declaration scope Test_W2CT02_Coder_Dos_Suma_Todo_Cero:
  output result scope Catalonia_minimum.CataloniaPersonalAndFamilyAllowance
scope Test_W2CT02_Coder_Dos_Suma_Todo_Cero:
  # Art. 56.3 LIRPF con los cuatro mínimos a cero: el punto `$0` de la suma.
  definition result.regional_taxpayer_personal_allowance equals $0
  definition result.state_descendants_allowance equals $0
  definition result.state_ascendants_allowance equals $0
  definition result.state_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $0
```

```catala
#[test]
declaration scope Test_W2CT02_Coder_Dos_Suma_Caso_General:
  output result scope Catalonia_minimum.CataloniaPersonalAndFamilyAllowance
scope Test_W2CT02_Coder_Dos_Suma_Caso_General:
  # Art. 56.3 LIRPF: 5.550 del mínimo del contribuyente (art. 611-2), 2.400 de un
  # descendiente con la cuantía del art. 61.4.ª (ADR 004 §4), 1.150 de un ascendiente y
  # 3.000 de discapacidad del art. 60. 5.550 + 2.400 + 1.150 + 3.000 = 12.100 euros.
  definition result.regional_taxpayer_personal_allowance equals $5,550
  definition result.state_descendants_allowance equals $2,400
  definition result.state_ascendants_allowance equals $1,150
  definition result.state_disability_allowance equals $3,000
  assertion result.regional_personal_and_family_allowance = $12,100
```

```catala
#[test]
declaration scope Test_W2CT02_Coder_Dos_Suma_Contribuyente_Con_Aumento:
  output result scope Catalonia_minimum.CataloniaPersonalAndFamilyAllowance
scope Test_W2CT02_Coder_Dos_Suma_Contribuyente_Con_Aumento:
  # El mínimo del contribuyente llega con los aumentos por edad ya sumados por
  # `CataloniaTaxpayerAllowance`: 8.100 euros, sin descendientes, ascendientes ni
  # discapacidad, es el mínimo personal y familiar del art. 56.3.
  definition result.regional_taxpayer_personal_allowance equals $8,100
  definition result.state_descendants_allowance equals $0
  definition result.state_ascendants_allowance equals $0
  definition result.state_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $8,100
```

```catala
#[test]
declaration scope Test_W2CT02_Coder_Dos_Suma_Con_Centimos:
  output result scope Catalonia_minimum.CataloniaPersonalAndFamilyAllowance
scope Test_W2CT02_Coder_Dos_Suma_Con_Centimos:
  # La suma es de importes legales en `money` y conserva los céntimos sin redondear nada
  # (ADR 003 §3.c.2): 5.550,00 + 2.503,50 + 1.149,99 + 0,01 = 9.203,50 euros.
  definition result.regional_taxpayer_personal_allowance equals $5,550
  definition result.state_descendants_allowance equals $2,503.50
  definition result.state_ascendants_allowance equals $1,149.99
  definition result.state_disability_allowance equals $0.01
  assertion result.regional_personal_and_family_allowance = $9,203.50
```
