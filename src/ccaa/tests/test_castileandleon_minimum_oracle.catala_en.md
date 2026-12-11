> Using CastileAndLeon_minimum
> Using Minimo_personal
> Using Fiscal_types

# Tests (Oracle) — W2-CL-02 Mínimo personal y familiar autonómico (art. 1 bis)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado, no
desde la implementación (`AGENTS.md` §5.2). Fuentes:

1. Castilla y León: `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md` (BOCL-h-2013-90254,
   commit `fc8b325b6bc25f43f1be19f97fd7af0dec512274`), artículo 1 bis completo, líneas 128-174.
2. LIRPF: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, artículos 57 a 61 (líneas 2116-2229).

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`74b758fc613db0dca80627620719936406d9478b6953c8c39fcc2c58d3aeaf6e`.

El artículo 1 bis **sustituye** las cuantías de los arts. 57 a 60 LIRPF, no las incrementa (apartados
1 a 4: «Se establecen los siguientes importes para el mínimo … regulado en el artículo …»), y no toca
sus supuestos: los requisitos de derecho al mínimo los depura `Minimo_personal` (W1-11) y este módulo
solo cambia los importes. Las cuantías que se comprueban aquí son, literalmente, las del art. 1 bis:

| Art. 1 bis | Cuantía | Supuesto |
| :--- | :--- | :--- |
| Uno.a) | 5.550,00 | «El mínimo del contribuyente será, con carácter general, de 5.550 euros anuales» |
| Uno.b) | + 1.150,00 | «Cuando el contribuyente tenga una edad superior a 65 años» |
| Uno.b) | + 1.400,00 | «Si la edad es superior a 75 años» (aumento **adicional**) |
| Dos.a) 1.º a 4.º | 2.400 / 2.700 / 4.000 / 4.500 | primero, segundo, tercero y «cuarto y siguientes» |
| Dos.b) | + 2.800,00 | art. 58.2 LIRPF (menor de tres años o ventana de adopción o acogimiento) |
| Tres.a) | 1.150,00 | mínimo por ascendientes del art. 59.1 LIRPF |
| Tres.b) | + 1.400,00 | art. 59.2 LIRPF («mayor de 75 años»), línea 154 del fijado |
| Cuatro.a) | 3.000 / 9.000 | discapacidad del contribuyente; 9.000 con grado «igual o superior al 65 por ciento» |
| Cuatro.a), párrafo 3.º | + 3.000,00 | párrafo segundo del art. 60.1 LIRPF |
| Cuatro.b) | 3.000 / 9.000 | por cada ascendiente o descendiente con discapacidad |
| Cuatro.b), párrafo 3.º | + 3.000,00 | párrafo segundo del art. 60.2 LIRPF |

Convenciones aplicadas, todas de ADR ya aceptados:

- «edad superior a 65/75 años» y «mayor de 75 años» son `completed_age >= N` (ADR 002, integrado en
  ADR 003 §1.3): quien cumple 65 o 75 años **en la fecha de devengo** ya tiene derecho al aumento, y
  en el segundo escalón se **suman** los dos aumentos porque el texto dice «adicionalmente».
- «menor de tres años» es `completed_age < 3` (ADR 003 §1.3): el mismo día en que el descendiente
  cumple tres años deja de sumar los 2.800 €.
- La edad se computa a la fecha de devengo (art. 61.3.ª LIRPF). Los aniversarios que no existen en el
  año de la referencia se recortan al último día del mes (`Fiscal_types.CompletedAge`, ADR 001 y ADR
  003 §2.2): un nacido el 29 de febrero cumple el 28 de febrero en los años no bisiestos.
- El prorrateo del art. 61.1.ª se arrastra en `decimal` y se convierte a `money` **una sola vez**, al
  sumar (ADR 003 §3.c.1 y §3.d.1, y la cabecera de `Minimo_personal`: «la conversión a `money` es
  única»). Los casos en que redondear cada fracción daría otra cifra llevan escritas las dos.
- Fallecimiento de descendiente o ascendiente: art. 61.4.ª LIRPF, «la cuantía será de 2.400 euros
  anuales o 1.150 euros anuales por ese descendiente o ascendiente, respectivamente», que sustituye
  la cuantía del art. 1 bis (ADR 004 §4 y nota 3 del ticket: la norma autonómica no fija cuantía
  propia para el fallecimiento). El art. 61.4.ª **no** alcanza al mínimo por discapacidad de esa
  persona, que se computa íntegro (nota 3 del ticket y art. 60.2, que es otro mínimo distinto del de
  los arts. 58 y 59).
- La condición de persona con discapacidad es el 33 % del art. 60.3 LIRPF y el grado igual o superior
  al 65 % es su escalón superior: ambas fronteras llegan al módulo como
  `Fiscal_types.DisabilityLevel` (`None` / `Between33And65` / `AtLeast65`), de modo que la frontera
  del 33 % se prueba en `None` frente a `Between33And65` y la del 65 % en `Between33And65` frente a
  `AtLeast65`. El aumento por gastos de asistencia del párrafo segundo de los arts. 60.1 y 60.2 se
  devenga por la doble condición —necesitar ayuda de terceras personas o movilidad reducida, **o**
  acreditar el 65 por ciento— y presupone que haya mínimo por discapacidad: sin grado acreditado no
  hay «persona con discapacidad» y no se suma nada.

Los umbrales de este ticket son **años y porcentajes**, no importes: ninguno de los cinco `scope`
recibe un importe (reciben fechas, listas, un booleano y un grado de discapacidad), así que no hay
aquí un trío «u − 0,01 / u / u + 0,01» sobre una entrada monetaria. La frontera se prueba en los
valores exactos declarados por el backlog —65 y 75 años, tres años, 33 % y 65 %— con el año anterior,
el año exacto y el siguiente (ADR 003 §1.1 y §1.3), y la frontera **de céntimo** se prueba donde este
módulo la tiene: en el cociente del prorrateo, que es el único sitio donde un importe legal se parte.
El **ordinal** de los descendientes es el de la lista que aporta el llamador (`Minimo_personal` no
reordena, nota 2 de su cabecera), de modo que cada lista se escribe de mayor a menor edad y el ordinal
coincide con el orden natural.

**La escala autonómica (art. 1) queda fuera de este fichero.** La tabla del art. 1, sus límites —el
límite pertenece al tramo inferior, ADR 003 §1.2.2— y la coherencia de su columna «Cuota íntegra» son
el objeto de `W2-CL-01` (`test_castileandleon_scale_oracle.catala_en.md`). El art. 1 bis no contiene
ninguna tabla de tramos ni columna de cuota íntegra: sus importes son cuantías fijas.

## Texto fijado — mínimo del contribuyente (art. 1 bis.Uno, líneas 130-135)

1\. Se establecen los siguientes importes para el mínimo del contribuyente regulado en el artículo 57 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio:

a) El mínimo del contribuyente será, con carácter general, de 5.550 euros anuales.

b) Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.150 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.400 euros anuales.

## Texto fijado — mínimo por descendientes (art. 1 bis.Dos, líneas 137-148)

2\. Se establecen los siguientes importes para el mínimo por descendientes regulado en el artículo 58 de la Ley 35/2006, de 28 de noviembre:

a) En los supuestos previstos en el apartado 1 del artículo 58 de la Ley 35/2006, de 28 de noviembre:

– 2.400 euros anuales por el primer descendiente.

– 2.700 euros anuales por el segundo.

– 4.000 euros anuales por el tercero.

– 4.500 euros anuales por el cuarto y siguientes.

b) En el supuesto contemplado en el apartado 2 del artículo 58 de la Ley 35/2006, de 28 de noviembre, el mínimo a que se refiere el apartado a) anterior se aumentará en 2.800 euros anuales.

## Texto fijado — mínimo por ascendientes (art. 1 bis.Tres, líneas 150-154)

3\. Se establecen los siguientes importes para el mínimo por ascendientes regulado en el artículo 59 de la Ley 35/2006, de 28 de noviembre:

a) En el supuesto previsto en el apartado 1 del artículo 59 de la Ley 35/2006, de 28 de noviembre, 1.150 euros anuales.

b) En el supuesto previsto en el apartado 2 del artículo 59 de la Ley 35/2006, de 28 de noviembre, el mínimo a que se refiere el apartado a) anterior se aumentará en 1.400 euros anuales.

## Texto fijado — mínimo por discapacidad (art. 1 bis.Cuatro, líneas 156-172)

4\. Se establecen los siguientes importes para el mínimo por discapacidad regulado en el artículo 60 de la Ley 35/2006, de 28 de noviembre:

a) En los supuestos previstos en el apartado 1 del artículo 60 de la Ley 35/2006, de 28 de noviembre:

– 3.000 euros anuales cuando el contribuyente sea una persona con discapacidad.

– 9.000 euros anuales cuando el contribuyente sea una persona con discapacidad y acredite un grado de discapacidad igual o superior al 65 por ciento.

– En el supuesto previsto en el párrafo segundo del apartado 1 del artículo 60 de la Ley 35/2006, de 28 de noviembre, los mínimos regulados en este apartado se aumentarán en 3.000 euros anuales.

b) En los supuestos previstos en el apartado 2 del artículo 60 de la Ley 35/2006, de 28 de noviembre:

– 3.000 euros anuales por ascendientes o descendientes con discapacidad.

– 9.000 euros anuales cuando los ascendientes o descendientes sean personas con discapacidad y acrediten un grado de discapacidad igual o superior al 65 por ciento.

– En el supuesto previsto en el párrafo segundo del apartado 2 del artículo 60 de la Ley 35/2006, de 28 de noviembre, los mínimos regulados en este apartado se aumentarán en 3.000 euros anuales.

## Dudas abiertas que estos casos dejan ver

1. **El bloque de líneas del ticket para ascendientes termina antes de la letra b) del art. 1
   bis.Tres.** El ticket fija `minimo_ascendientes` en
   `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:148-153`, que acaba en la letra a)
   (1.150 €). La letra b) está en la **línea 154** del mismo fichero y añade 1.400 € cuando el
   ascendiente es mayor de 75 años (art. 59.2 LIRPF): un ascendiente de 78 años suma
   1.150 + 1.400 = 2.550 €. La `catala-metadata` congelada remite a «las cuantías del art.
   1 bis.Tres» —que incluyen las dos letras—, así que los casos de abajo se calculan con los 2.550 €
   y el hallazgo, si la implementación devolviera 1.150, sería que el texto literal entregado al Coder
   se cortó antes de la letra b).
2. **La nota de redondeo del ticket contradice ADR 003 §3.c.1.** `rounding_notes` dice que el
   prorrateo del art. 61.1.ª «se convierte a `money` una sola vez por descendiente o ascendiente»,
   mientras que ADR 003 §3.c.1 y la cabecera de `Minimo_personal` («la conversión a `money` es
   única») convierten una sola vez **al sumar**. La diferencia es de un céntimo y solo aparece cuando
   se acumulan varias fracciones periódicas: dos ascendientes de 1.150 € compartidos por tres
   contribuyentes son 2.300 / 3 = 766,666… → **766,67** con un solo redondeo final, y
   383,33 + 383,33 = 766,66 redondeando cada parte. Los casos se calculan con el ADR, que es la norma
   que manda (`AGENTS.md` §5.4) y la que ya aplica la Oleada 1.

## Art. 1 bis.Uno — mínimo del contribuyente (umbrales de 65 y 75 años)

Escalera de importes: hasta 64 años 5.550; de 65 a 74, 5.550 + 1.150 = 6.700; de 75 en adelante,
5.550 + 1.150 + 1.400 = 8.100.

```catala
#[test]
declaration scope Test_W2CL02_Oracle_Uno_Age_0:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Oracle_Uno_Age_0:
  # Frontera inferior: edad 0 (nace el 1 de junio del propio ejercicio). Mínimo
  # general del art. 1 bis.Uno.a): 5.550.
  definition result.taxpayer_birth_date equals |2026-06-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,550
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Uno_Age_64:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Oracle_Uno_Age_64:
  # u-1 del umbral de 65 años: nacido en 1962, cumple 64 el 1 de enero de 2026.
  # 64 no es «superior a 65»: sin aumento, 5.550.
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,550
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Uno_Age_65:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Oracle_Uno_Age_65:
  # u del umbral de 65 años: con 65 cumplidos ya se tiene «edad superior a 65
  # años» (ADR 002). 5.550 + 1.150 = 6.700.
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Uno_Age_66:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Oracle_Uno_Age_66:
  # u+1 del umbral de 65 años: sigue en el primer aumento y aún no toca el de 75.
  # 5.550 + 1.150 = 6.700.
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Uno_Age_74:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Oracle_Uno_Age_74:
  # u-1 del umbral de 75 años: 74 años ya superan los 65 y no llegan a los 75.
  # 5.550 + 1.150 = 6.700 (sin los 1.400).
  definition result.taxpayer_birth_date equals |1952-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Uno_Age_75:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Oracle_Uno_Age_75:
  # u del umbral de 75 años: el segundo aumento es «adicional», no sustitutivo,
  # así que se suman los dos. 5.550 + 1.150 + 1.400 = 8.100.
  definition result.taxpayer_birth_date equals |1951-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,100
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Uno_Age_76:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Oracle_Uno_Age_76:
  # u+1 del umbral de 75 años: se mantienen los dos aumentos.
  # 5.550 + 1.150 + 1.400 = 8.100.
  definition result.taxpayer_birth_date equals |1950-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,100
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Uno_Age_100:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Oracle_Uno_Age_100:
  # Techo de la escalera: no hay escalón por encima de los 75 años, así que un
  # centenario repite los 8.100. 5.550 + 1.150 + 1.400 = 8.100.
  definition result.taxpayer_birth_date equals |1926-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,100
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Uno_Birthday_On_Accrual_65:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Oracle_Uno_Birthday_On_Accrual_65:
  # boundary_dates: el 65.º aniversario cae en el mismo día del devengo, que es fin
  # de mes. La edad es 65, no 64 (ADR 001): 5.550 + 1.150 = 6.700.
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Uno_Birthday_Day_Before_65:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Oracle_Uno_Birthday_Day_Before_65:
  # boundary_dates: el devengo es el día anterior al 65.º aniversario, así que ese
  # día tiene 64 años. Sin aumento: 5.550.
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-30|
  assertion result.regional_taxpayer_personal_allowance = $5,550
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Uno_Birthday_On_Accrual_75:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Oracle_Uno_Birthday_On_Accrual_75:
  # boundary_dates: el 75.º aniversario cae en el devengo del ejercicio. Los dos
  # aumentos: 5.550 + 1.150 + 1.400 = 8.100.
  definition result.taxpayer_birth_date equals |1951-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,100
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Uno_Leap_Birth_Clipped_2026:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Oracle_Uno_Leap_Birth_Clipped_2026:
  # boundary_dates: nacido el 29 de febrero de 1952; en 2026 (no bisiesto) el
  # aniversario se recorta al 28 de febrero y ese día cumple 74 años (ADR 001).
  # Más de 65 y menos de 75: 5.550 + 1.150 = 6.700.
  definition result.taxpayer_birth_date equals |1952-02-29|
  definition result.accrual_date equals |2026-02-28|
  assertion result.regional_taxpayer_personal_allowance = $6,700
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Uno_Leap_Birth_74_2027:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Oracle_Uno_Leap_Birth_74_2027:
  # boundary_dates: el día anterior al aniversario recortado al 28 de febrero de
  # 2027: 74 años. 5.550 + 1.150 = 6.700.
  definition result.taxpayer_birth_date equals |1952-02-29|
  definition result.accrual_date equals |2027-02-27|
  assertion result.regional_taxpayer_personal_allowance = $6,700
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Uno_Leap_Birth_75_2027:
  output result scope CastileAndLeon_minimum.CastileAndLeonTaxpayerAllowance
scope Test_W2CL02_Oracle_Uno_Leap_Birth_75_2027:
  # boundary_dates: el mismo nacido el 29 de febrero de 1952, con el devengo en el
  # aniversario recortado de 2027: 75 años. Los dos aumentos:
  # 5.550 + 1.150 + 1.400 = 8.100.
  definition result.taxpayer_birth_date equals |1952-02-29|
  definition result.accrual_date equals |2027-02-28|
  assertion result.regional_taxpayer_personal_allowance = $8,100
```

## Art. 1 bis.Dos — mínimo por descendientes (ordinales y umbral de tres años)

Cuantías por ordinal del art. 1 bis.Dos.a) —2.400, 2.700, 4.000 y 4.500 «por el cuarto y
siguientes»— más el aumento de 2.800 del art. 1 bis.Dos.b) cuando el descendiente es menor de tres
años o está en la ventana de adopción o acogimiento del art. 58.2 LIRPF, párrafo segundo.

```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_No_Descendants:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_No_Descendants:
  # empty_and_singleton_list: lista vacía, no hay mínimo por descendientes. $0.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals []
  assertion result.regional_descendants_allowance = $0
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Single_First_Position:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Single_First_Position:
  # empty_and_singleton_list: un solo descendiente, de 10 años. Primer puesto del
  # art. 1 bis.Dos.a): 2.400.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Two_Descendants:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Two_Descendants:
  # Ordinales primero y segundo (edades 10 y 8): 2.400 + 2.700 = 5.100.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,100
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Three_Descendants:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Three_Descendants:
  # Los tres primeros ordinales (edades 10, 8 y 6):
  # 2.400 + 2.700 + 4.000 = 9.100.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $9,100
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Four_Descendants:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Four_Descendants:
  # Los cuatro ordinales (edades 10, 8, 6 y 4):
  # 2.400 + 2.700 + 4.000 + 4.500 = 13.600.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2022-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $13,600
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Fifth_And_Following:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Fifth_And_Following:
  # «4.500 euros anuales por el cuarto y siguientes»: el quinto repite 4.500.
  # 2.400 + 2.700 + 4.000 + 4.500 + 4.500 = 18.100 (edades 10, 9, 8, 7 y 6).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2017-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2019-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $18,100
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Under_Three_2:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Under_Three_2:
  # u-1 del umbral de tres años: cumple 2 años el 1 de enero de 2026.
  # 2.400 + 2.800 = 5.200.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,200
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Under_Three_3_Exact:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Under_Three_3_Exact:
  # u del umbral de tres años: los cumple el mismo día del devengo, y «menor de
  # tres años» es `completed_age < 3` (ADR 003 §1.3). Sin aumento: 2.400.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2023-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Under_Three_4:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Under_Three_4:
  # u+1 del umbral de tres años: cuatro años. 2.400, sin aumento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2022-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Leap_Birth_Two:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Leap_Birth_Two:
  # boundary_dates: nacido el 29 de febrero de 2024; en 2026 el aniversario se
  # recorta al 28 de febrero y ese día cumple 2 años (ADR 001). Sigue siendo menor
  # de tres: 2.400 + 2.800 = 5.200.
  definition result.accrual_date equals |2026-02-28|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,200
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Month_End_Third_Birthday:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Month_End_Third_Birthday:
  # boundary_dates: devengo de fin de mes (28 de febrero) que es el tercer
  # aniversario del descendiente. Ya no es menor de tres años: 2.400.
  definition result.accrual_date equals |2026-02-28|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2023-02-28| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Adoption_Window_Ten:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Adoption_Window_Ten:
  # Art. 58.2, párrafo segundo, LIRPF y ADR 004 §5: en la ventana de adopción o
  # acogimiento el aumento se practica «con independencia de la edad del menor».
  # Descendiente de 10 años con la ventana abierta: 2.400 + 2.800 = 5.200.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,200
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Adoption_And_Under_Three_Once:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Adoption_And_Under_Three_Once:
  # El aumento es uno solo aunque el menor tenga además menos de tres años y esté
  # en la ventana de acogimiento: 2.400 + 2.800 = 5.200, no 8.000.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,200
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Fourth_Under_Three:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Fourth_Under_Three:
  # El aumento del art. 1 bis.Dos.b) se suma a la cuantía de cualquier ordinal:
  # el cuarto (edad 2) vale 4.500 + 2.800 = 7.300.
  # 2.400 + 2.700 + 4.000 + 7.300 = 16.400.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $16,400
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Prorated_Half:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Prorated_Half:
  # Art. 61.1.ª: dos contribuyentes con derecho al mínimo de cada hijo.
  # 2.400 / 2 + 2.700 / 2 = 1.200 + 1.350 = 2.550.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_descendants_allowance = $2,550
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Prorated_Thirds:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Prorated_Thirds:
  # Art. 61.1.ª: los tres hijos se reparten entre tres contribuyentes.
  # (2.400 + 2.700 + 4.000) / 3 = 9.100 / 3 = 3.033,333... -> 3.033,33.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_descendants_allowance = $3,033.33
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Single_Final_Rounding:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Single_Final_Rounding:
  # Art. 61.1.ª con dos fracciones periódicas (el cuarto y el quinto, ambos de dos
  # años y ambos compartidos por tres contribuyentes). Los dos son «cuarto y
  # siguientes» con el aumento del art. 1 bis.Dos.b), así que cada uno vale
  # 4.500 + 2.800 = 7.300:
  # 2.400 + 2.700 + 4.000 + 7.300 / 3 + 7.300 / 3
  #   = 9.100 + 4.866,666... = 13.966,666... -> 13.966,67.
  # Redondear cada fracción por separado daría 2.433,33 + 2.433,33 = 4.866,66 y un
  # total de 13.966,66 (ADR 003 §3.c.1: un solo redondeo, al sumar).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_descendants_allowance = $13,966.67
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Zero_Divisor:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Zero_Divisor:
  # zero_divisor: `taxpayers_sharing_minimum` en 0 está fuera de contrato (entero
  # >= 1, nota 3 de Minimo_personal y ADR 003 §4.4), y el divisor se blinda con
  # `Integer.max of (n, 1)`: el mínimo del hijo no se reparte, 2.400.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  assertion result.regional_descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Negative_Income:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Negative_Income:
  # negative_money: el umbral de rentas del art. 58.1 LIRPF ya lo depuró
  # `Minimo_personal`, así que una renta negativa del hijo no altera la cuantía del
  # art. 1 bis.Dos.a): 2.400.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: -$1,234.56 -- files_declaration: true -- declaration_income: -$1.00 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Death_Ten:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Death_Ten:
  # Art. 61.4.ª: fallecido el descendiente dentro del periodo impositivo, «la
  # cuantía será de 2.400 euros anuales ... por ese descendiente», que sustituye la
  # del art. 1 bis.Dos.a) del primer puesto.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-15| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Death_Prevails_Over_Under_Three:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Death_Prevails_Over_Under_Three:
  # La cadena del art. 61.4.ª se impone al aumento del art. 1 bis.Dos.b): un
  # descendiente de dos años fallecido en el ejercicio vale 2.400, no 5.200 (la
  # norma común empieza «No obstante lo dispuesto en el apartado anterior» y habla
  # de «la cuantía», que es la del apartado a) más su aumento).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-15| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Death_Fourth_Position:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Death_Fourth_Position:
  # El fallecimiento sustituye también la cuantía del «cuarto y siguientes»:
  # 2.400 + 2.700 + 4.000 + 2.400 = 11.500 (y no 13.600).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2022-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-15| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $11,500
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Dos_Death_Prorated:
  output result scope CastileAndLeon_minimum.CastileAndLeonDescendantsAllowance
scope Test_W2CL02_Oracle_Dos_Death_Prorated:
  # El art. 61.4.ª fija «la cuantía» y el art. 61.1.ª sigue prorrateando «su
  # importe»: 2.400 / 2 = 1.200.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-15| -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_descendants_allowance = $1,200
```

## Art. 1 bis.Tres — mínimo por ascendientes (umbral de 75 años)

Cuantía del art. 1 bis.Tres.a) —1.150 € por ascendiente— más el aumento de 1.400 € del art.
1 bis.Tres.b) cuando el ascendiente es mayor de 75 años (art. 59.2 LIRPF). La lista llega depurada por
`Minimo_personal` con el requisito de edad del art. 59.1 (mayor de 65 años o discapacidad) y la
convivencia del art. 61.5.ª, así que el único umbral de edad que aplica este módulo es el de 75 años.

```catala
#[test]
declaration scope Test_W2CL02_Oracle_Tres_No_Ascendants:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Oracle_Tres_No_Ascendants:
  # empty_and_singleton_list: lista vacía, no hay mínimo por ascendientes. $0.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_ascendants_allowance = $0
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Tres_Single_70:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Oracle_Tres_Single_70:
  # empty_and_singleton_list: un solo ascendiente de 70 años. Cuantía del art.
  # 1 bis.Tres.a): 1.150, sin el aumento del art. 59.2.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Tres_Age_74:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Oracle_Tres_Age_74:
  # u-1 del umbral de 75 años: 74 años cumplidos. Sin aumento: 1.150.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Tres_Age_75:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Oracle_Tres_Age_75:
  # u del umbral de 75 años: «mayor de 75 años» es `completed_age >= 75` (ADR 002).
  # 1.150 + 1.400 = 2.550.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,550
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Tres_Age_76:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Oracle_Tres_Age_76:
  # u+1 del umbral de 75 años: 1.150 + 1.400 = 2.550. El art. 59.2 tiene un solo
  # escalón, no dos como el art. 57.2 del contribuyente.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,550
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Tres_Birthday_On_Accrual_75:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Oracle_Tres_Birthday_On_Accrual_75:
  # boundary_dates: el 75.º aniversario cae en el devengo, que es fin de mes. La
  # edad es 75 y el aumento ya procede: 1.150 + 1.400 = 2.550.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,550
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Tres_Birthday_Day_Before_75:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Oracle_Tres_Birthday_Day_Before_75:
  # boundary_dates: el devengo es el día anterior al 75.º aniversario: 74 años.
  # Sin aumento: 1.150.
  definition result.accrual_date equals |2026-12-30|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Tres_Leap_Birth_75:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Oracle_Tres_Leap_Birth_75:
  # boundary_dates: nacido el 29 de febrero de 1952; el aniversario de 2027 se
  # recorta al 28 de febrero y ese día cumple 75 años (ADR 001).
  # 1.150 + 1.400 = 2.550.
  definition result.accrual_date equals |2027-02-28|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2027-01-01| -- end: |2027-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,550
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Tres_Two_Ascendants:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Oracle_Tres_Two_Ascendants:
  # Un ascendiente de 70 años y otro de 78: 1.150 + (1.150 + 1.400) = 3.700.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Ascendant { -- ascendant_birth_date: |1948-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $3,700
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Tres_Prorated_Half:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Oracle_Tres_Prorated_Half:
  # Art. 61.1.ª: el ascendiente se reparte entre dos hermanos. 1.150 / 2 = 575.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_ascendants_allowance = $575
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Tres_Single_Final_Rounding:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Oracle_Tres_Single_Final_Rounding:
  # Art. 61.1.ª con dos fracciones periódicas (dos ascendientes de 70 años
  # compartidos por tres hermanos cada uno):
  # 1.150 / 3 + 1.150 / 3 = 2.300 / 3 = 766,666... -> 766,67.
  # Redondear cada fracción daría 383,33 + 383,33 = 766,66 (ADR 003 §3.c.1: un
  # solo redondeo, al sumar).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
       Minimo_personal.Ascendant { -- ascendant_birth_date: |1957-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_ascendants_allowance = $766.67
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Tres_Zero_Divisor:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Oracle_Tres_Zero_Divisor:
  # zero_divisor: `taxpayers_sharing_minimum` en 0, acotado a 1 antes de dividir
  # (nota 3 de Minimo_personal): 1.150.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  assertion result.regional_ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Tres_Negative_Income:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Oracle_Tres_Negative_Income:
  # negative_money: el umbral de 8.000 euros del art. 59.1 lo depuró
  # `Minimo_personal`, así que una renta negativa del ascendiente no altera la
  # cuantía: 1.150.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: -$1,234.56 -- files_declaration: true -- declaration_income: -$1.00 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Tres_Death_Prevails_Over_75:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Oracle_Tres_Death_Prevails_Over_75:
  # La cadena del art. 61.4.ª se impone al aumento del art. 59.2: un ascendiente
  # de 76 años fallecido en el ejercicio vale 1.150, no 2.550.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Present content |2026-03-15| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Tres_Death_Prorated:
  output result scope CastileAndLeon_minimum.CastileAndLeonAscendantsAllowance
scope Test_W2CL02_Oracle_Tres_Death_Prorated:
  # Art. 61.4.ª con el prorrateo del art. 61.1.ª: 1.150 / 2 = 575.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Present content |2026-03-15| -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_ascendants_allowance = $575
```

## Art. 1 bis.Cuatro — mínimo por discapacidad (umbrales de 33 % y 65 %)

Discapacidad del contribuyente: 3.000 € con grado igual o superior al 33 % y 9.000 € cuando acredite
un grado igual o superior al 65 %; más 3.000 € «en concepto de gastos de asistencia» cuando acredite
necesitar ayuda de terceras personas o movilidad reducida **o** un grado igual o superior al 65 %
(art. 60.1, párrafo segundo, LIRPF). Por cada descendiente o ascendiente con discapacidad, las mismas
cuantías (3.000 / 9.000) y el mismo aumento (3.000).

```catala
#[test]
declaration scope Test_W2CL02_Oracle_Cuatro_No_Disability:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Oracle_Cuatro_No_Disability:
  # Frontera del 33 %: `None` no es persona con discapacidad (art. 60.3 LIRPF), así
  # que no hay mínimo por discapacidad del contribuyente. Con las dos listas
  # vacías (empty_and_singleton_list), los tres mínimos son $0.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_descendants_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
  assertion result.regional_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Cuatro_Contributor_Between33:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Oracle_Cuatro_Contributor_Between33:
  # Grado igual o superior al 33 % sin llegar al 65 %, sin ayuda ni movilidad
  # reducida: 3.000 del art. 1 bis.Cuatro.a), primer guion.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $3,000
  assertion result.regional_disability_allowance = $3,000
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Cuatro_Contributor_AtLeast65_No_Assistance:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Oracle_Cuatro_Contributor_AtLeast65_No_Assistance:
  # Frontera del 65 %: el grado igual o superior al 65 % da 9.000 y además devenga
  # por sí solo el aumento de 3.000 del párrafo segundo del art. 60.1 LIRPF («o un
  # grado de discapacidad igual o superior al 65 por ciento»), aunque el llamador
  # diga que no necesita ayuda: 9.000 + 3.000 = 12.000.
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $12,000
  assertion result.regional_disability_allowance = $12,000
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Cuatro_Contributor_Between33_Assistance:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Oracle_Cuatro_Contributor_Between33_Assistance:
  # Grado entre el 33 % y el 65 % que acredita necesitar ayuda de terceras personas
  # o movilidad reducida: 3.000 + 3.000 = 6.000.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $6,000
  assertion result.regional_disability_allowance = $6,000
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Cuatro_Contributor_AtLeast65_Assistance_Once:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Oracle_Cuatro_Contributor_AtLeast65_Assistance_Once:
  # Las dos condiciones del párrafo segundo del art. 60.1 LIRPF son alternativas,
  # no acumulativas: 9.000 + 3.000 = 12.000, no 15.000.
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $12,000
  assertion result.regional_disability_allowance = $12,000
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Cuatro_Contributor_None_Assistance:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Oracle_Cuatro_Contributor_None_Assistance:
  # El aumento «en concepto de gastos de asistencia» presupone que haya mínimo por
  # discapacidad: sin grado acreditado no hay persona con discapacidad y no se suma
  # nada. $0, no $3,000.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Cuatro_Descendant_Between33:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Oracle_Cuatro_Descendant_Between33:
  # empty_and_singleton_list: un solo descendiente con grado entre el 33 % y el
  # 65 %, sin ayuda: 3.000 del art. 1 bis.Cuatro.b). Contribuyente sin discapacidad.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_descendants_disability_allowance = $3,000
  assertion result.regional_disability_allowance = $3,000
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Cuatro_Descendant_AtLeast65_No_Assistance:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Oracle_Cuatro_Descendant_AtLeast65_No_Assistance:
  # Descendiente con grado igual o superior al 65 %: 9.000 más los 3.000 del
  # párrafo segundo del art. 60.2 LIRPF, que el grado devenga por sí solo: 12.000.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $12,000
  assertion result.regional_disability_allowance = $12,000
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Cuatro_Descendant_Between33_Assistance:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Oracle_Cuatro_Descendant_Between33_Assistance:
  # Descendiente con grado entre el 33 % y el 65 % que necesita ayuda de terceras
  # personas o tiene movilidad reducida: 3.000 + 3.000 = 6.000.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $6,000
  assertion result.regional_disability_allowance = $6,000
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Cuatro_Two_Descendant_Levels:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Oracle_Cuatro_Two_Descendant_Levels:
  # Dos descendientes con discapacidad, uno en cada escalón:
  # 3.000 (33 %) + (9.000 + 3.000) (65 %) = 15.000.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $15,000
  assertion result.regional_disability_allowance = $15,000
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Cuatro_Descendant_No_Disability:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Oracle_Cuatro_Descendant_No_Disability:
  # Un descendiente que genera el mínimo por descendientes pero no es persona con
  # discapacidad no aporta nada al mínimo por discapacidad del art. 60.2 LIRPF: $0.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $0
  assertion result.regional_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Cuatro_Descendant_Prorated_Half:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Oracle_Cuatro_Descendant_Prorated_Half:
  # Art. 61.1.ª aplicado al mínimo por discapacidad del descendiente:
  # 3.000 / 2 = 1.500.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $1,500
  assertion result.regional_disability_allowance = $1,500
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Cuatro_Descendant_Zero_Divisor:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Oracle_Cuatro_Descendant_Zero_Divisor:
  # zero_divisor: prorrateo del mínimo por discapacidad con
  # `taxpayers_sharing_minimum` en 0, acotado a 1: 3.000.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $3,000
  assertion result.regional_disability_allowance = $3,000
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Cuatro_Descendant_Death_Keeps_Disability:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Oracle_Cuatro_Descendant_Death_Keeps_Disability:
  # El art. 61.4.ª sustituye solo «la cuantía» del mínimo por descendientes y
  # ascendientes: el mínimo por discapacidad del descendiente fallecido se computa
  # íntegro con su grado (3.000), no con los 2.400 del art. 61.4.ª.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-15| -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $3,000
  assertion result.regional_disability_allowance = $3,000
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Cuatro_Ascendant_AtLeast65_Assistance:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Oracle_Cuatro_Ascendant_AtLeast65_Assistance:
  # empty_and_singleton_list: un ascendiente con grado igual o superior al 65 % y
  # ayuda de terceras personas: 9.000 + 3.000 = 12.000 (el aumento es único).
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_disability_allowance = $12,000
  assertion result.regional_disability_allowance = $12,000
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Cuatro_Ascendant_No_Disability:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Oracle_Cuatro_Ascendant_No_Disability:
  # Un ascendiente sin grado acreditado no aporta mínimo por discapacidad: $0, por
  # mucha ayuda que necesite (el aumento presupone el mínimo del art. 60.2 LIRPF).
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_disability_allowance = $0
  assertion result.regional_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Cuatro_Ascendant_Prorated_Thirds:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Oracle_Cuatro_Ascendant_Prorated_Thirds:
  # Dos ascendientes con grado igual o superior al 65 % y sin ayuda, compartidos por
  # tres hermanos cada uno: (12.000 + 12.000) / 3 = 8.000.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
       Minimo_personal.Ascendant { -- ascendant_birth_date: |1948-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_ascendants_disability_allowance = $8,000
  assertion result.regional_disability_allowance = $8,000
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Cuatro_Total_Sums_Three_Minima:
  output result scope CastileAndLeon_minimum.CastileAndLeonDisabilityAllowance
scope Test_W2CL02_Oracle_Cuatro_Total_Sums_Three_Minima:
  # Art. 60, primer párrafo, LIRPF: «El mínimo por discapacidad será la suma del
  # mínimo por discapacidad del contribuyente y del mínimo por discapacidad de
  # ascendientes y descendientes».
  # Contribuyente con grado >= 65 % sin ayuda: 9.000 + 3.000 = 12.000.
  # Un descendiente con grado entre el 33 % y el 65 % sin ayuda: 3.000.
  # Un ascendiente con grado >= 65 % sin ayuda: 9.000 + 3.000 = 12.000.
  # Total: 12.000 + 3.000 + 12.000 = 27.000.
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1948-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_contributor_disability_allowance = $12,000
  assertion result.regional_descendants_disability_allowance = $3,000
  assertion result.regional_ascendants_disability_allowance = $12,000
  assertion result.regional_disability_allowance = $27,000
```

## Art. 56.3 LIRPF — suma del mínimo personal y familiar autonómico

`CastileAndLeonPersonalAndFamilyAllowance` suma los cuatro mínimos del artículo 1 bis: es la
«modulación autonómica» de los importes del art. 56.3 LIRPF, que la Comunidad aprueba en uso de la
Ley 22/2009. Los cuatro sumandos son salidas de los otros cuatro `scope`, ya no negativas, así que la
suma no necesita suelo propio (ADR 003 §4.1 aplica el suelo a cada deducción y a cada sumando en su
`scope`, no a esta suma).

```catala
#[test]
declaration scope Test_W2CL02_Oracle_Sum_All_Zero:
  output result scope CastileAndLeon_minimum.CastileAndLeonPersonalAndFamilyAllowance
scope Test_W2CL02_Oracle_Sum_All_Zero:
  # Suelo: los cuatro mínimos a $0 dan $0.
  definition result.regional_taxpayer_personal_allowance equals $0
  definition result.regional_descendants_allowance equals $0
  definition result.regional_ascendants_allowance equals $0
  definition result.regional_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $0
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Sum_One_Cent:
  output result scope CastileAndLeon_minimum.CastileAndLeonPersonalAndFamilyAllowance
scope Test_W2CL02_Oracle_Sum_One_Cent:
  # Frontera superior de $0: un céntimo en uno de los sumandos es un céntimo en el
  # total, sin que ningún suelo lo absorba.
  definition result.regional_taxpayer_personal_allowance equals $0.01
  definition result.regional_descendants_allowance equals $0
  definition result.regional_ascendants_allowance equals $0
  definition result.regional_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $0.01
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Sum_Typical:
  output result scope CastileAndLeon_minimum.CastileAndLeonPersonalAndFamilyAllowance
scope Test_W2CL02_Oracle_Sum_Typical:
  # Contribuyente de 67 años (5.550 + 1.150 = 6.700), dos hijos
  # (2.400 + 2.700 = 5.100), un ascendiente de 70 años (1.150) y el contribuyente
  # con discapacidad del 33 % sin ayuda (3.000):
  # 6.700 + 5.100 + 1.150 + 3.000 = 15.950.
  definition result.regional_taxpayer_personal_allowance equals $6,700
  definition result.regional_descendants_allowance equals $5,100
  definition result.regional_ascendants_allowance equals $1,150
  definition result.regional_disability_allowance equals $3,000
  assertion result.regional_personal_and_family_allowance = $15,950
```
```catala
#[test]
declaration scope Test_W2CL02_Oracle_Sum_Maximum_Ladder:
  output result scope CastileAndLeon_minimum.CastileAndLeonPersonalAndFamilyAllowance
scope Test_W2CL02_Oracle_Sum_Maximum_Ladder:
  # Techo de cada escalón encadenado: contribuyente de 78 años
  # (5.550 + 1.150 + 1.400 = 8.100), cinco descendientes
  # (2.400 + 2.700 + 4.000 + 4.500 + 4.500 = 18.100), dos ascendientes
  # (1.150 + 2.550 = 3.700) y discapacidad del contribuyente con grado >= 65 %
  # (9.000 + 3.000 = 12.000): 8.100 + 18.100 + 3.700 + 12.000 = 41.900.
  definition result.regional_taxpayer_personal_allowance equals $8,100
  definition result.regional_descendants_allowance equals $18,100
  definition result.regional_ascendants_allowance equals $3,700
  definition result.regional_disability_allowance equals $12,000
  assertion result.regional_personal_and_family_allowance = $41,900
```
