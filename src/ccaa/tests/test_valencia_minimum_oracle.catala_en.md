> Using Valencia_minimum
> Using Minimo_personal
> Using Fiscal_types

# Tests (Oracle) — W2-CV-02 Mínimo personal y familiar autonómico (art. 2 bis)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado, no
desde la implementación (`AGENTS.md` §5.2). Fuentes:

1. Comunitat Valenciana: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`
   (BOE-A-1998-8202, commit `fe91e63d31181f172770bac1a8323c7060837d8b`), artículo 2 bis completo,
   líneas 194-238 del texto fijado.
2. LIRPF: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, artículos 56.3, 58.2, 60 y 61
   (arts. 61.1.ª a 61.5.ª en las líneas 2204-2229).

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`040428047ee090d26570c821af0efa8f174667d436359b1197450fbda9e23b09`.

El artículo 2 bis **sustituye** las cuantías de los arts. 57 a 60 LIRPF, no las incrementa (apartados
1 a 4: «Se establecen los siguientes importes para el mínimo … regulado en el artículo …»), y no
toca sus supuestos: los requisitos de derecho al mínimo los depura `Minimo_personal` (W1-11) y este
módulo solo cambia los importes. Las cuantías que se comprueban aquí son, literalmente del art. 2 bis
de la Ley 13/1997:

| Art. 2 bis | Cuantía | Supuesto |
| :--- | :--- | :--- |
| 1.a) | 6.105 € | «El mínimo del contribuyente será, con carácter general, de 6.105 euros anuales» |
| 1.b) | + 1.265 € | «Cuando el contribuyente tenga una edad superior a 65 años» |
| 1.b) | + 1.540 € | «si la edad es superior a 75 años» (aumento **adicional**) |
| 2.a) 1.º a 4.º | 2.640 / 2.970 / 4.400 / 4.950 € | primero, segundo, tercero y «cuarto y siguientes» |
| 2.b) | + 3.080 € | art. 58.2 LIRPF (menor de tres años, adopción o acogimiento) |
| 3.a) | 1.265 € | mínimo por ascendientes |
| 3.b) | + 1.540 € | art. 59.2 LIRPF («mayor de 75 años») |
| 4, párrafo 1.º | 3.300 / 9.900 € | discapacidad del contribuyente; 9.900 con grado «igual o superior al 65 %» |
| 4, párrafo 3.º | + 3.300 € | párrafo segundo del art. 60.1 LIRPF |
| 4.b) | 3.300 / 9.900 € | por cada ascendiente o descendiente con discapacidad |
| 4.b), párrafo 3.º | + 3.300 € | párrafo segundo del art. 60.2 LIRPF |

Convenciones aplicadas, todas de ADR ya aceptados:

- «edad superior a 65/75 años» y «mayor de 75 años» son `completed_age >= N` (ADR 002, integrado en
  ADR 003 §1.3): quien cumple 65 o 75 años **en la fecha de devengo** ya tiene derecho al aumento,
  y en el segundo escalón se **suman** los dos aumentos porque el texto dice «adicionalmente».
- «menor de tres años» es `completed_age < 3` (ADR 003 §1.3): el mismo día en que el descendiente
  cumple tres años deja de sumar los 3.080 €.
- La edad se computa a la fecha de devengo (art. 61.3.ª LIRPF). Los aniversarios que no existen en
  el año de la referencia se recortan al último día del mes (`Fiscal_types.CompletedAge`, ADR 001 y
  ADR 003 §2.2): un nacido el 29 de febrero cumple el 28 de febrero en los años no bisiestos.
- El prorrateo del art. 61.1.ª se arrastra en `decimal` y se convierte a `money` **una sola vez**,
  al final (ADR 003 §3.c.1 y §3.d.1). Por eso los casos de dos o más contribuyentes se calculan
  sumando las fracciones exactas y redondeando el total, no cada fracción; los casos en que las dos
  cadenas difieren llevan escritas las dos cifras.
- Fallecimiento de descendiente o ascendiente: art. 61.4.ª LIRPF, «la cuantía será de 2.400 euros
  anuales o 1.150 euros anuales por ese descendiente o ascendiente, respectivamente», que sustituye
  la cuantía del art. 2 bis (ADR 004 §4 y nota 3 del ticket: la Ley 13/1997 no fija cuantía propia
  para el fallecimiento). El art. 61.4.ª **no** alcanza al mínimo por discapacidad de esa persona,
  que se computa íntegro con el grado que tuviera (ADR 004 §4).
- La condición de persona con discapacidad es el 33 % del art. 60.3 LIRPF y el grado igual o
  superior al 65 % es su escalón superior: ambas fronteras llegan al módulo como
  `Fiscal_types.DisabilityLevel` (`None` / `Between33And65` / `AtLeast65`), de modo que la frontera
  del 33 % se prueba en `None` frente a `Between33And65` y la del 65 % en `Between33And65` frente a
  `AtLeast65`. El aumento por gastos de asistencia del párrafo segundo de los arts. 60.1 y 60.2 se
  devenga por la doble condición —necesitar ayuda de terceras personas o movilidad reducida, **o**
  acreditar el 65 por ciento— y presupone que haya mínimo por discapacidad: sin grado acreditado no
  hay «persona con discapacidad» y no se suma nada.

Los umbrales de este ticket son **años y porcentajes**, no importes: no hay por tanto un trío
«u − 0,01 / u / u + 0,01» sobre una entrada monetaria, porque ninguno de los cinco `scope` recibe un
importe (reciben fechas, listas, un booleano y un grado de discapacidad). La frontera se prueba en
los valores exactos declarados por el backlog —65 y 75 años, 33 % y 65 %— con el año anterior, el
año exacto y el siguiente (ADR 003 §1.1 y §1.3), y la frontera **de céntimo** se prueba donde este
módulo la tiene: en el cociente del prorrateo, que es el único sitio donde un importe legal se parte
(4.400 / 3 = 1.466,6666… → 1.466,67, no 1.466,66). El **ordinal** de los descendientes es el de la
lista que aporta el llamador (`Minimo_personal` no reordena, nota 2 de su cabecera), de modo que
cada lista se escribe de mayor a menor edad y el ordinal coincide con el orden natural.

**La escala autonómica (art. 2) queda fuera de este fichero.** El ticket es el mínimo personal y
familiar (art. 2 bis); la tabla de la escala del art. 2, sus límites —el límite pertenece al tramo
inferior, ADR 003 §1.2.2— y la coherencia de su columna «Cuota íntegra» son el objeto de `W2-CV-01`
(`test_valencia_scale_oracle.catala_en.md`), que ya los fija límite a límite. Duplicar aquí esa
tabla añadiría casos del mismo precepto en dos ramas y rompería el contrato de un ticket por
artículo (`AGENTS.md` §5.3). El art. 2 bis no contiene ninguna tabla de tramos ni columna de cuota
íntegra: sus importes son cuantías fijas.

## Art. 61.1.ª — el denominador del prorrateo

`zero_divisor`. El número de contribuyentes con derecho al mínimo de una persona (art. 61.1.ª) es el
divisor del prorrateo, y la clase de entrada lo lleva a cero. Se declara una vez, para que el cero
sea el mismo dato en todos los tests y se vea el valor que recibe el módulo:

```catala
declaration scope Test_W2CV02_Oracle_Zero_Sharing_Minimum:
  output taxpayers_sharing_minimum content integer
```
```catala
scope Test_W2CV02_Oracle_Zero_Sharing_Minimum:
  # Art. 61.1.ª: «Cuando dos o más contribuyentes tengan derecho a la aplicación del
  # mínimo por descendientes, ascendientes o discapacidad, respecto de los mismos
  # ascendientes o descendientes, su importe se prorrateará entre ellos por partes
  # iguales». Con cero contribuyentes no hay reparto que hacer: el denominador es una
  # precondición del llamador (entero >= 1, nota 2 de Minimo_personal) y el módulo no
  # lo corrige ni inventa un resultado (ADR 003 §4.4). Por eso este caso declara el
  # cero y no afirma ninguna cuantía.
  definition taxpayers_sharing_minimum equals 0
```

## Art. 2 bis.1 — mínimo del contribuyente (umbrales de 65 y 75 años)

«a) El mínimo del contribuyente será, con carácter general, de 6.105 euros anuales. b) Cuando el
contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.265 euros anuales; si
la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.540 euros anuales.»

Escalera de importes: hasta 64 años 6.105; de 65 a 74, 6.105 + 1.265 = 7.370; de 75 en adelante,
6.105 + 1.265 + 1.540 = 8.910.

```catala
#[test]
declaration scope Test_W2CV02_Oracle_Uno_General_Age_0:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Oracle_Uno_General_Age_0:
  # Frontera inferior: edad 0 (nace el 1 de junio del propio ejercicio). Mínimo
  # general del art. 2 bis.1.a): 6.105.
  definition result.taxpayer_birth_date equals |2026-06-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,105
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Uno_Age_64:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Oracle_Uno_Age_64:
  # u-1 del umbral de 65 años: nacido en 1962, cumple 64 el 1 de enero de 2026.
  # 64 no es «superior a 65»: sin aumento, 6.105.
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,105
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Uno_Age_65:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Oracle_Uno_Age_65:
  # u del umbral de 65 años: con 65 cumplidos ya se tiene «edad superior a 65
  # años» (ADR 002). 6.105 + 1.265 = 7.370.
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $7,370
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Uno_Age_66:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Oracle_Uno_Age_66:
  # u+1 del umbral de 65 años: sigue en el primer aumento y aún no toca el de 75.
  # 6.105 + 1.265 = 7.370.
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $7,370
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Uno_Age_74:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Oracle_Uno_Age_74:
  # u-1 del umbral de 75 años: 74 años ya superan los 65 y no llegan a los 75.
  # 6.105 + 1.265 = 7.370 (sin los 1.540).
  definition result.taxpayer_birth_date equals |1952-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $7,370
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Uno_Age_75:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Oracle_Uno_Age_75:
  # u del umbral de 75 años: el segundo aumento es «adicional», no sustitutivo,
  # así que se suman los dos. 6.105 + 1.265 + 1.540 = 8.910.
  definition result.taxpayer_birth_date equals |1951-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,910
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Uno_Age_76:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Oracle_Uno_Age_76:
  # u+1 del umbral de 75 años: se mantienen los dos aumentos. 6.105 + 1.265 +
  # 1.540 = 8.910.
  definition result.taxpayer_birth_date equals |1950-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,910
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Uno_Birthday_On_Accrual_65:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Oracle_Uno_Birthday_On_Accrual_65:
  # boundary_dates: el 65.º aniversario cae en el mismo día del devengo, que es fin
  # de mes. La edad es 65, no 64 (ADR 001): 6.105 + 1.265 = 7.370.
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $7,370
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Uno_Birthday_Day_Before_65:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Oracle_Uno_Birthday_Day_Before_65:
  # boundary_dates: el devengo es el día anterior al 65.º aniversario, así que ese
  # día tiene 64 años. Sin aumento: 6.105.
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-30|
  assertion result.regional_taxpayer_personal_allowance = $6,105
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Uno_Birthday_On_Accrual_75:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Oracle_Uno_Birthday_On_Accrual_75:
  # boundary_dates: el 75.º aniversario cae en el devengo del ejercicio. Los dos
  # aumentos: 6.105 + 1.265 + 1.540 = 8.910.
  definition result.taxpayer_birth_date equals |1951-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,910
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Uno_Leap_Birth_Age_74:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Oracle_Uno_Leap_Birth_Age_74:
  # boundary_dates: nacido el 29 de febrero de 1952; en 2026 (no bisiesto) el
  # aniversario se recorta al 28 de febrero y ese día cumple 74 años (ADR 001).
  # Más de 65 y menos de 75: 6.105 + 1.265 = 7.370.
  definition result.taxpayer_birth_date equals |1952-02-29|
  definition result.accrual_date equals |2026-02-28|
  assertion result.regional_taxpayer_personal_allowance = $7,370
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Uno_Leap_Birth_Age_73:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Oracle_Uno_Leap_Birth_Age_73:
  # boundary_dates: el día anterior al aniversario recortado al 28 de febrero:
  # 73 años. 73 supera el umbral de 65 (por eso no vale 6.105) y no llega al de
  # 75: 6.105 + 1.265 = 7.370.
  definition result.taxpayer_birth_date equals |1952-02-29|
  definition result.accrual_date equals |2026-02-27|
  assertion result.regional_taxpayer_personal_allowance = $7,370
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Uno_Leap_Birth_Age_75:
  output result scope Valencia_minimum.ValenciaTaxpayerAllowance
scope Test_W2CV02_Oracle_Uno_Leap_Birth_Age_75:
  # boundary_dates: el mismo nacido el 29 de febrero de 1952, con el devengo en el
  # aniversario recortado de 2027: 75 años. Los dos aumentos:
  # 6.105 + 1.265 + 1.540 = 8.910.
  definition result.taxpayer_birth_date equals |1952-02-29|
  definition result.accrual_date equals |2027-02-28|
  assertion result.regional_taxpayer_personal_allowance = $8,910
```

## Art. 2 bis.2 — mínimo por descendientes (ordinales y umbral de tres años)

«a) En los supuestos previstos en el apartado 1 del artículo 58 de la Ley 35/2006, de 28 de
noviembre: – 2.640 euros anuales por el primer descendiente. – 2.970 euros anuales por el segundo. –
4.400 euros anuales por el tercero. – 4.950 euros anuales por el cuarto y siguientes. b) En el
supuesto contemplado en el apartado 2 del artículo 58 de la Ley 35/2006, de 28 de noviembre, el
mínimo a que se refiere el apartado a anterior se aumentará en 3.080 euros anuales.»

```catala
#[test]
declaration scope Test_W2CV02_Oracle_Dos_No_Descendants:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Dos_No_Descendants:
  # empty_and_singleton_list: lista vacía, no hay mínimo por descendientes. $0.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals []
  assertion result.regional_descendants_allowance = $0
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Dos_Single_First_Position:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Dos_Single_First_Position:
  # empty_and_singleton_list: un solo descendiente, de 10 años. Primer puesto del
  # art. 2 bis.2.a): 2.640.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,640
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Dos_Two_Descendants:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Dos_Two_Descendants:
  # Ordinales primero y segundo (edades 10 y 8): 2.640 + 2.970 = 5.610.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,610
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Dos_Three_Descendants:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Dos_Three_Descendants:
  # Los tres primeros ordinales del art. 2 bis.2.a) (edades 10, 8 y 6):
  # 2.640 + 2.970 + 4.400 = 10.010.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $10,010
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Dos_Four_Descendants:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Dos_Four_Descendants:
  # Los cuatro ordinales (edades 10, 8, 6 y 4):
  # 2.640 + 2.970 + 4.400 + 4.950 = 14.960.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2022-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $14,960
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Dos_Fifth_And_Following:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Dos_Fifth_And_Following:
  # «4.950 euros anuales por el cuarto y siguientes»: el quinto repite 4.950.
  # 2.640 + 2.970 + 4.400 + 4.950 + 4.950 = 19.910 (edades 10, 9, 8, 7 y 6).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2017-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2019-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $19,910
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Dos_Under_Three_2:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Dos_Under_Three_2:
  # u-1 del umbral de tres años: cumple 2 años el 1 de enero de 2026.
  # 2.640 + 3.080 = 5.720.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,720
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Dos_Under_Three_3_Exact:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Dos_Under_Three_3_Exact:
  # u del umbral de tres años: los cumple el mismo día del devengo, y «menor de
  # tres años» es `completed_age < 3` (ADR 003 §1.3). Sin aumento: 2.640.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2023-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,640
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Dos_Under_Three_4:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Dos_Under_Three_4:
  # u+1 del umbral de tres años: cuatro años. 2.640, sin aumento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2022-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,640
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Dos_Leap_Birth_Two:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Dos_Leap_Birth_Two:
  # boundary_dates: nacido el 29 de febrero de 2024; en 2026 el aniversario se
  # recorta al 28 de febrero y ese día cumple 2 años (ADR 001). Sigue siendo menor
  # de tres: 2.640 + 3.080 = 5.720.
  definition result.accrual_date equals |2026-02-28|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,720
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Dos_Month_End_Third_Birthday:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Dos_Month_End_Third_Birthday:
  # boundary_dates: devengo de fin de mes (28 de febrero) que es el tercer
  # aniversario del descendiente. Ya no es menor de tres años: 2.640.
  definition result.accrual_date equals |2026-02-28|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2023-02-28| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,640
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Dos_Adoption_Window_Ten:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Dos_Adoption_Window_Ten:
  # Art. 58.2, párrafo segundo, LIRPF y ADR 004 §5: en la ventana de adopción o
  # acogimiento el aumento se practica «con independencia de la edad del menor».
  # Descendiente de 10 años con la ventana abierta: 2.640 + 3.080 = 5.720.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,720
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Dos_Adoption_And_Under_Three_Once:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Dos_Adoption_And_Under_Three_Once:
  # El aumento es uno solo aunque el menor tenga además menos de tres años y esté
  # en la ventana de acogimiento: 2.640 + 3.080 = 5.720, no 8.800.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,720
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Dos_Prorated_First_Of_Two:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Dos_Prorated_First_Of_Two:
  # Art. 61.1.ª: un descendiente de 10 años compartido por dos contribuyentes.
  # 2.640 / 2 = 1.320 exacto.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_descendants_allowance = $1,320
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Dos_Prorated_Three_Of_Three:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Dos_Prorated_Three_Of_Three:
  # Los tres descendientes compartidos por tres contribuyentes (edades 10, 8 y 6):
  # 2.640/3 = 880 + 2.970/3 = 990 + 4.400/3 = 1.466,6666… = 3.336,6666…, que
  # redondeado una sola vez al final (ADR 003 §3.c.1) da 3.336,67.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_descendants_allowance = $3,336.67
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Dos_Prorated_Third_Fraction:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Dos_Prorated_Third_Fraction:
  # Frontera de céntimo del cociente aislada: solo la tercera fracción tiene
  # céntimos. 4.400 / 3 = 1.466,6666… → 1.466,67, no 1.466,66 (el redondeo de
  # `money` va al céntimo más próximo, ADR 003 §3.d). Total: 2.640 + 2.970 +
  # 1.466,6666… = 7.076,6666… → 7.076,67.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_descendants_allowance = $7,076.67
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Dos_Prorated_Single_Rounding:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Dos_Prorated_Single_Rounding:
  # El prorrateo se arrastra en `decimal` y se redondea una sola vez al final
  # (ADR 003 §3.c.1 y §3.d.1): 2.640/3 = 880 + 2.970/7 = 424,2857… +
  # 4.400/3 = 1.466,6666… = 2.770,9523… → 2.770,95. Redondear cada fracción daría
  # 880,00 + 424,29 + 1.466,67 = 2.770,96: un céntimo de diferencia.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_descendants_allowance = $2,770.95
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Dos_Prorated_Under_Three_Single_Rounding:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Dos_Prorated_Under_Three_Single_Rounding:
  # El aumento del art. 2 bis.2.b) entra en el importe de esa persona antes de
  # prorratear: tercer descendiente de 2 años = 4.400 + 3.080 = 7.480, y
  # 7.480/3 = 2.493,3333…. Con 2.640/7 = 377,1428… y 2.970/3 = 990:
  # 377,1428… + 990 + 2.493,3333… = 3.860,4761… → 3.860,48. Redondeando cada
  # fracción saldría 377,14 + 990,00 + 2.493,33 = 3.860,47.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_descendants_allowance = $3,860.48
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Art61_4_Descendant_Deceased:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Art61_4_Descendant_Deceased:
  # Art. 61.4.ª LIRPF y ADR 004 §4: por el descendiente fallecido «la cuantía será
  # de 2.400 euros anuales», que sustituye el ordinal del art. 2 bis.2.a). Muere el
  # 15 de marzo con 10 años: 2.400, no 2.640.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-15| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Art61_4_Descendant_Deceased_Under_Three:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Art61_4_Descendant_Deceased_Under_Three:
  # Fallecido con dos años: el art. 61.4.ª fija la cuantía en 2.400 y no admite el
  # aumento del art. 2 bis.2.b) (Minimo_personal, nota 4). 2.400, no 5.720.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-05-10| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Art61_4_Alive_And_Deceased:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Art61_4_Alive_And_Deceased:
  # El ordinal lo fija la posición en la lista (nota 2 de Minimo_personal) y el
  # art. 61.4.ª sustituye solo el importe de esa persona: primer descendiente vivo
  # de 10 años (2.640) + segundo fallecido el 1 de julio (2.400) = 5.040.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-07-01| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,040
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Dos_Negative_Income_In_List:
  output result scope Valencia_minimum.ValenciaDescendantsAllowance
scope Test_W2CV02_Oracle_Dos_Negative_Income_In_List:
  # negative_money: la lista llega ya depurada por Minimo_personal, así que una
  # renta negativa es un dato fuera de dominio del llamador; el módulo sustituye
  # cuantías y no la usa para nada, de modo que el mínimo sigue siendo el ordinal
  # del art. 2 bis.2.a).1.º: 2.640 (no se minora ni se convierte en $0).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: -$1,000.00 -- files_declaration: false -- declaration_income: -$500.00 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,640
```

## Art. 2 bis.3 — mínimo por ascendientes (umbral de 75 años)

«a) En el supuesto previsto en el apartado 1 del artículo 59 de la Ley 35/2006, de 28 de noviembre,
1.265 euros anuales. b) En el supuesto previsto en el apartado 2 del artículo 59 de la Ley 35/2006,
de 28 de noviembre, el mínimo a que se refiere el apartado a anterior se aumentará en 1.540 euros
anuales.»

```catala
#[test]
declaration scope Test_W2CV02_Oracle_Tres_No_Ascendants:
  output result scope Valencia_minimum.ValenciaAscendantsAllowance
scope Test_W2CV02_Oracle_Tres_No_Ascendants:
  # empty_and_singleton_list: lista vacía, no hay mínimo por ascendientes. $0.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_ascendants_allowance = $0
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Tres_Single_70:
  output result scope Valencia_minimum.ValenciaAscendantsAllowance
scope Test_W2CV02_Oracle_Tres_Single_70:
  # empty_and_singleton_list: un solo ascendiente de 70 años (nace en 1956).
  # Art. 2 bis.3.a): 1.265.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,265
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Tres_Age_74:
  output result scope Valencia_minimum.ValenciaAscendantsAllowance
scope Test_W2CV02_Oracle_Tres_Age_74:
  # u-1 del umbral de 75 años: nacido en 1952. El aumento del art. 59.2 LIRPF no
  # se devenga: 1.265.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,265
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Tres_Age_75:
  output result scope Valencia_minimum.ValenciaAscendantsAllowance
scope Test_W2CV02_Oracle_Tres_Age_75:
  # u del umbral de 75 años: «mayor de 75 años» son 75 cumplidos o más (ADR 002).
  # 1.265 + 1.540 = 2.805.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,805
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Tres_Age_76:
  output result scope Valencia_minimum.ValenciaAscendantsAllowance
scope Test_W2CV02_Oracle_Tres_Age_76:
  # u+1 del umbral de 75 años: se mantiene el aumento. 1.265 + 1.540 = 2.805.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,805
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Tres_Leap_Birth_74:
  output result scope Valencia_minimum.ValenciaAscendantsAllowance
scope Test_W2CV02_Oracle_Tres_Leap_Birth_74:
  # boundary_dates: nacido el 29 de febrero de 1952; en 2026 el aniversario se
  # recorta al 28 de febrero y ese día cumple 74 años (ADR 001). Sin aumento:
  # 1.265.
  definition result.accrual_date equals |2026-02-28|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,265
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Tres_Leap_Birth_75:
  output result scope Valencia_minimum.ValenciaAscendantsAllowance
scope Test_W2CV02_Oracle_Tres_Leap_Birth_75:
  # boundary_dates: el mismo nacido el 29 de febrero de 1952 con el devengo en el
  # aniversario recortado de 2027: 75 años, así que ya lleva el aumento.
  # 1.265 + 1.540 = 2.805.
  definition result.accrual_date equals |2027-02-28|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2027-01-01| -- end: |2027-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,805
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Tres_Prorated_75_Of_Two:
  output result scope Valencia_minimum.ValenciaAscendantsAllowance
scope Test_W2CV02_Oracle_Tres_Prorated_75_Of_Two:
  # Art. 61.1.ª: un ascendiente de 80 años compartido por dos contribuyentes.
  # 2.805 / 2 = 1.402,50 exacto.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_ascendants_allowance = $1,402.50
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Tres_Prorated_75_Of_Three:
  output result scope Valencia_minimum.ValenciaAscendantsAllowance
scope Test_W2CV02_Oracle_Tres_Prorated_75_Of_Three:
  # Un ascendiente de 80 años compartido por tres contribuyentes:
  # 2.805 / 3 = 935 exacto.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_ascendants_allowance = $935
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Tres_Prorated_Single_Rounding:
  output result scope Valencia_minimum.ValenciaAscendantsAllowance
scope Test_W2CV02_Oracle_Tres_Prorated_Single_Rounding:
  # Dos ascendientes de 70 años, cada uno compartido por tres contribuyentes:
  # 1.265/3 = 421,6666… dos veces = 843,3333… → 843,33 con el único redondeo
  # final (ADR 003 §3.c.1). Redondear cada fracción daría 421,67 + 421,67 =
  # 843,34.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
       Minimo_personal.Ascendant { -- ascendant_birth_date: |1954-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_ascendants_allowance = $843.33
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Art61_4_Ascendant_Deceased:
  output result scope Valencia_minimum.ValenciaAscendantsAllowance
scope Test_W2CV02_Oracle_Art61_4_Ascendant_Deceased:
  # Art. 61.4.ª LIRPF y ADR 004 §4: por el ascendiente fallecido «la cuantía será
  # de 1.150 euros anuales», que sustituye la del art. 2 bis.3. Muere el 1 de julio
  # con 86 años: 1.150, no 2.805.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1940-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-07-01| } -- death_date: Present content |2026-07-01| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150
```

## Art. 2 bis.4 — mínimo por discapacidad (umbrales de 33 % y 65 %)

«– 3.300 euros anuales cuando el contribuyente sea una persona con discapacidad. – 9.900 euros
anuales cuando el contribuyente sea una persona con discapacidad y acredite un grado de discapacidad
igual o superior al 65 %. – En el supuesto previsto en el párrafo segundo del apartado 1 del artículo
60 de la Ley 35/2006, de 28 de noviembre, los mínimos regulados en este apartado se aumentarán en
3.300 euros anuales. b) En los supuestos previstos en el apartado 2 del artículo 60 de la Ley
35/2006, de 28 de noviembre: – 3.300 euros anuales por ascendientes o descendientes con
discapacidad. – 9.900 euros anuales cuando los ascendientes o descendientes sean personas con
discapacidad y acrediten un grado de discapacidad igual o superior al 65 %. – En el supuesto previsto
en el párrafo segundo del apartado 2 del artículo 60 de la Ley 35/2006, de 28 de noviembre, los
mínimos regulados en este apartado se aumentarán en 3.300 euros anuales.»

El párrafo segundo del art. 60.1 y del art. 60.2 LIRPF concede el aumento «cuando acredite necesitar
ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65
por ciento»: la condición es disyuntiva, de modo que el grado del 65 % ya lo devenga sin necesidad
del booleano de asistencia, y cuando concurren los dos no se cobra dos veces.

```catala
#[test]
declaration scope Test_W2CV02_Oracle_Cuatro_No_Disability:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Oracle_Cuatro_No_Disability:
  # Frontera inferior: sin discapacidad del contribuyente y con las dos listas
  # vacías (empty_and_singleton_list). Los cuatro mínimos a $0.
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
declaration scope Test_W2CV02_Oracle_Cuatro_No_Grade_With_Assistance:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Oracle_Cuatro_No_Grade_With_Assistance:
  # Sin grado acreditado no hay «persona con discapacidad» (art. 60.3 LIRPF), así
  # que la asistencia no devenga nada: $0, no 3.300.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Cuatro_Contributor_33:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Oracle_Cuatro_Contributor_33:
  # u del umbral del 33 % (art. 60.3 LIRPF: «igual o superior al 33 por ciento»).
  # Sin ayuda de terceras personas: 3.300.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $3,300
  assertion result.regional_descendants_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
  assertion result.regional_disability_allowance = $3,300
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Cuatro_Contributor_33_Assistance:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Oracle_Cuatro_Contributor_33_Assistance:
  # El párrafo segundo del art. 60.1 por su primera rama (ayuda de terceras
  # personas o movilidad reducida): 3.300 + 3.300 = 6.600.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $6,600
  assertion result.regional_disability_allowance = $6,600
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Cuatro_Contributor_65:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Oracle_Cuatro_Contributor_65:
  # u del umbral del 65 %: 9.900. El párrafo segundo se devenga por su segunda
  # rama («o un grado … igual o superior al 65 por ciento»), así que se suma 3.300
  # aunque el booleano de asistencia sea falso: 9.900 + 3.300 = 13.200.
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $13,200
  assertion result.regional_disability_allowance = $13,200
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Cuatro_Contributor_65_Assistance_No_Double:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Oracle_Cuatro_Contributor_65_Assistance_No_Double:
  # Con grado del 65 % y además ayuda de terceras personas el aumento se suma una
  # sola vez: 9.900 + 3.300 = 13.200, no 16.500.
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $13,200
  assertion result.regional_disability_allowance = $13,200
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Cuatro_Descendant_33:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Oracle_Cuatro_Descendant_33:
  # empty_and_singleton_list: un descendiente con el 33 % sin asistencia.
  # Art. 2 bis.4.b), primer guion: 3.300.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_descendants_disability_allowance = $3,300
  assertion result.regional_disability_allowance = $3,300
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Cuatro_Descendant_33_Assistance:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Oracle_Cuatro_Descendant_33_Assistance:
  # Párrafo segundo del art. 60.2 por la rama de la asistencia:
  # 3.300 + 3.300 = 6.600.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $6,600
  assertion result.regional_disability_allowance = $6,600
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Cuatro_Descendant_65:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Oracle_Cuatro_Descendant_65:
  # 65 % del descendiente: 9.900 + 3.300 (párrafo segundo del art. 60.2, segunda
  # rama, sin necesidad de la asistencia) = 13.200.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $13,200
  assertion result.regional_disability_allowance = $13,200
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Cuatro_Descendant_Without_Grade_Ignored:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Oracle_Cuatro_Descendant_Without_Grade_Ignored:
  # Un descendiente sin grado acreditado no suma aunque el booleano de asistencia
  # esté a cierto (no es «persona con discapacidad», art. 60.3 LIRPF); el otro, con
  # el 33 %, aporta 3.300. Total: 3.300, no 3.300 + 3.300.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $3,300
  assertion result.regional_disability_allowance = $3,300
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Cuatro_Descendant_Prorated_Of_Two:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Oracle_Cuatro_Descendant_Prorated_Of_Two:
  # Art. 61.1.ª sobre el mínimo por discapacidad de un descendiente con el 65 %
  # compartido por dos contribuyentes: 13.200 / 2 = 6.600 exacto.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $6,600
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Cuatro_Descendant_Prorated_Single_Rounding:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Oracle_Cuatro_Descendant_Prorated_Single_Rounding:
  # Dos descendientes con el 33 % y ayuda de terceras personas (3.300 + 3.300 =
  # 6.600 cada uno), cada uno compartido por siete contribuyentes:
  # 6.600/7 = 942,8571… dos veces = 1.885,7142… → 1.885,71 con el único redondeo
  # final (ADR 003 §3.c.1). Redondeando cada fracción daría 942,86 + 942,86 =
  # 1.885,72.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $1,885.71
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Cuatro_Ascendant_33:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Oracle_Cuatro_Ascendant_33:
  # empty_and_singleton_list: un ascendiente con el 33 % sin asistencia, y la
  # lista de descendientes vacía. Art. 2 bis.4.b): 3.300.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_disability_allowance = $3,300
  assertion result.regional_disability_allowance = $3,300
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Cuatro_Ascendant_65:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Oracle_Cuatro_Ascendant_65:
  # Ascendiente con el 65 %: 9.900 + 3.300 = 13.200.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-01-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_disability_allowance = $13,200
  assertion result.regional_disability_allowance = $13,200
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Cuatro_Ascendant_Prorated_Of_Three:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Oracle_Cuatro_Ascendant_Prorated_Of_Three:
  # Ascendiente con el 33 % compartido por tres contribuyentes:
  # 3.300 / 3 = 1.100 exacto.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_ascendants_disability_allowance = $1,100
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Cuatro_Deceased_Descendant_Disability:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Oracle_Cuatro_Deceased_Descendant_Disability:
  # ADR 004 §4: el art. 61.4.ª sustituye la cuantía del mínimo por descendientes,
  # no la del mínimo por discapacidad de esa persona, que se computa íntegro con el
  # grado que tuviera: 3.300, no 2.400 ni $0.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-15| -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $3,300
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Cuatro_Total_Three_Components:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Oracle_Cuatro_Total_Three_Components:
  # El mínimo por discapacidad es «la suma del mínimo por discapacidad del
  # contribuyente y del mínimo por discapacidad de ascendientes y descendientes»
  # (art. 60 LIRPF, párrafo primero): contribuyente sin grado (0) + descendiente
  # con el 33 % (3.300) + ascendiente con el 33 % y asistencia (3.300 + 3.300 =
  # 6.600) = 9.900.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_descendants_disability_allowance = $3,300
  assertion result.regional_ascendants_disability_allowance = $6,600
  assertion result.regional_disability_allowance = $9,900
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Cuatro_Total_Contributor_And_Descendants:
  output result scope Valencia_minimum.ValenciaDisabilityAllowance
scope Test_W2CV02_Oracle_Cuatro_Total_Contributor_And_Descendants:
  # Contribuyente con el 65 % (9.900 + 3.300 = 13.200) y un descendiente con el
  # 33 % sin asistencia (3.300): 13.200 + 3.300 = 16.500.
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $13,200
  assertion result.regional_descendants_disability_allowance = $3,300
  assertion result.regional_ascendants_disability_allowance = $0
  assertion result.regional_disability_allowance = $16,500
```

## Art. 56.3 LIRPF — suma del mínimo personal y familiar autonómico

«El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos
por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de
esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes
que … hayan sido aprobados por la Comunidad Autónoma.»

```catala
#[test]
declaration scope Test_W2CV02_Oracle_Art56_3_Sum_General:
  output result scope Valencia_minimum.ValenciaPersonalAndFamilyAllowance
scope Test_W2CV02_Oracle_Art56_3_Sum_General:
  # Contribuyente de 40 años (6.105), un descendiente de 10 años (2.640), un
  # ascendiente de 70 años (1.265) y una discapacidad del 33 % sin asistencia
  # (3.300): 6.105 + 2.640 + 1.265 + 3.300 = 13.310.
  definition result.regional_taxpayer_personal_allowance equals $6,105
  definition result.regional_descendants_allowance equals $2,640
  definition result.regional_ascendants_allowance equals $1,265
  definition result.regional_disability_allowance equals $3,300
  assertion result.regional_personal_and_family_allowance = $13,310
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Art56_3_Sum_Zero:
  output result scope Valencia_minimum.ValenciaPersonalAndFamilyAllowance
scope Test_W2CV02_Oracle_Art56_3_Sum_Zero:
  # Frontera inferior: los cuatro mínimos a 0. La suma no inventa un importe: $0.
  definition result.regional_taxpayer_personal_allowance equals $0
  definition result.regional_descendants_allowance equals $0
  definition result.regional_ascendants_allowance equals $0
  definition result.regional_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $0
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Art56_3_Sum_Maximums:
  output result scope Valencia_minimum.ValenciaPersonalAndFamilyAllowance
scope Test_W2CV02_Oracle_Art56_3_Sum_Maximums:
  # Suma de los importes máximos del módulo: contribuyente de 75 años o más
  # (6.105 + 1.265 + 1.540 = 8.910), cinco descendientes (2.640 + 2.970 + 4.400 +
  # 4.950 + 4.950 = 19.910), un ascendiente de 75 años o más (1.265 + 1.540 =
  # 2.805) y la discapacidad del 65 % del contribuyente (9.900 + 3.300 = 13.200):
  # 8.910 + 19.910 + 2.805 + 13.200 = 44.825.
  definition result.regional_taxpayer_personal_allowance equals $8,910
  definition result.regional_descendants_allowance equals $19,910
  definition result.regional_ascendants_allowance equals $2,805
  definition result.regional_disability_allowance equals $13,200
  assertion result.regional_personal_and_family_allowance = $44,825
```
```catala
#[test]
declaration scope Test_W2CV02_Oracle_Art56_3_Sum_Prorated_Amounts:
  output result scope Valencia_minimum.ValenciaPersonalAndFamilyAllowance
scope Test_W2CV02_Oracle_Art56_3_Sum_Prorated_Amounts:
  # Los cuatro mínimos ya prorrateados y redondeados de los casos de este fichero
  # (8.910 del contribuyente, 2.770,95 de los descendientes, 843,33 de los
  # ascendientes y 1.885,71 de la discapacidad): la suma de importes en `money` es
  # exacta, 8.910,00 + 2.770,95 + 843,33 + 1.885,71 = 14.409,99.
  definition result.regional_taxpayer_personal_allowance equals $8,910
  definition result.regional_descendants_allowance equals $2,770.95
  definition result.regional_ascendants_allowance equals $843.33
  definition result.regional_disability_allowance equals $1,885.71
  assertion result.regional_personal_and_family_allowance = $14,409.99
```
