> Using Catalonia_minimum

# Tests (Oracle) — W2-CT-02 Mínimo personal y familiar autonómico: cuantía general del contribuyente (art. 611-2)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado, no
desde la implementación. Fuentes:

1. Cataluña: `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (BOE-A-2024-6951, commit
   `af00db0c3136bc6b6758ca2cd20807994b70f6c2`), artículo 611-2 completo.
2. LIRPF: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, artículos 56.3, 57, 58, 59, 60 y 61.

Spec congelada por el Planner (huella `23c9cf332a77d8f95fc7b3c0660d945732bb91c64118f831e8ef528b58e9a68d`).

El art. 611-2 es una sola frase y fija **solo la cuantía general**: «Artículo 611-2. Mínimo del
contribuyente. El importe del mínimo personal del contribuyente es, con carácter general, de 5.550
euros anuales.»

El art. 57 LIRPF, que el art. 56.3 manda aplicar con los importes que apruebe la Comunidad, dice:
«1. El mínimo del contribuyente será, con carácter general, de 5.550 euros anuales. 2. Cuando el
contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.150 euros anuales. Si la
edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.400 euros anuales.»

De ahí salen las tres únicas cuantías del ticket, sumadas a mano:

| Edad cumplida a la fecha de devengo | Cálculo | Mínimo del contribuyente |
| :--- | :--- | ---: |
| 0 a 64 | 5.550,00 | **5.550,00** |
| 65 a 74 | 5.550,00 + 1.150,00 | **6.700,00** |
| 75 o más | 5.550,00 + 1.150,00 + 1.400,00 | **8.100,00** |

Convenciones aplicadas, todas de ADR ya aceptados:

- «edad superior a 65 años» y «superior a 75 años» son `completed_age >= 65` y `completed_age >= 75`
  (ADR 002, integrado en ADR 003 §1.3): quien cumple 65 o 75 años **el mismo día del devengo** ya
  tiene derecho al aumento. Los cuatro puntos de frontera de cada umbral (`u-1 día`, `u`, `u+1 día`
  y un valor holgado por arriba) están en las dos secciones siguientes.
- La edad se computa a la fecha de devengo (art. 61.3.ª LIRPF: «la situación existente en la fecha
  de devengo del Impuesto»). El *scope* recibe las dos fechas y la calcula él (ADR 003 §1.3, segunda
  mitad), así que los casos de los umbrales y los del devengo acortado mueven la fecha de devengo
  —incluido el devengo por fallecimiento de los arts. 12.2 y 13.2— para probar la frontera en el día,
  no solo en el año.
- Una fecha de devengo no es el 31 de diciembre solo cuando el período se acorta por fallecimiento
  (arts. 13.1 y 13.2 LIRPF); el art. 57.2 no distingue y la edad se mide igual.
- 29 de febrero: el aniversario se recorta al último día del mes cuando el día no existe en el año
  de la fecha de referencia (ADR 001, «Devengo y edad», con el art. 5.1 del Código Civil). Quien nace
  un 29 de febrero cumple en el 28 de febrero de los años no bisiestos.
- Los dos aumentos del art. 57.2 **se acumulan** («se aumentará adicionalmente en 1.400 euros»), no
  se sustituyen: a partir de 75 años se suman los 1.150 y los 1.400. No hay `label`/`exception` que
  encadenar en este precepto —el art. 611-2 no introduce ningún supuesto que prevalezca sobre el
  art. 57.2, y el art. 61.4.ª no toca el mínimo del contribuyente, solo el de descendientes y
  ascendientes fallecidos—, así que el caso que fija la lectura acumulada es `..._Age_76_Additive`.
- CATALUÑA NO FIJA CUANTÍA PROPIA PARA LOS ARTS. 58, 59 Y 60 LIRPF. El segundo *scope* no recalcula
  los mínimos por descendientes, ascendientes y discapacidad: recibe de `Minimo_personal` (W1-11) los
  importes estatales ya depurados y prorrateados (art. 56.3 LIRPF, ADR 004 §4 y ADR 005 §11, que
  confirma con el cuadro de mínimos 2025 de la AEAT: «igual que los mínimos estatales») y los suma.
- La suma final es una suma de importes legales en `money`, sin cadena en `decimal` y sin prorrateo
  propio (`rounding_notes` del ticket): no hay ninguna operación que redondear en el art. 611-2.

## Clases de entrada del ticket

El ticket declara una sola clase, `boundary_dates`, y aquí están sus evidencias:

- Fines de mes: `|2026-12-31|` (devengo general, art. 12.2), `|2026-06-30|` y `|2026-01-31|`
  (devengos acortados por fallecimiento, art. 13.2) y `|2026-02-28|` (fin de febrero no bisiesto).
- 29 de febrero de año bisiesto: `|2024-02-29|` como fecha de devengo y `|1960-02-29|`,
  `|1948-02-29|` y `|1952-02-29|` como fechas de nacimiento.

No hay `negative_money`, `zero_divisor` ni `empty_and_singleton_list` porque el módulo no las admite
ni las necesita: las tres cuantías del art. 57 son fijas y positivas, el *scope* no recibe ningún
importe de entrada en el art. 611-2 y no hace ninguna división, y la spec congelada no tiene listas.
Un `taxpayer_birth_date` posterior a `accrual_date` (edad negativa) es un dato fuera de dominio y una
precondición del llamador, no un supuesto regulado (ADR 003 §4.4): no se prueba como caso.

## Nota sobre el art. 611-1 (escala autonómica), que no es de este ticket

Este ticket no modela la escala: el art. 611-1 es de `Catalonia_scale` (W2-CT-01) y aquí no se afirma
nada sobre él. Como el prompt de cierre pide comprobar la coherencia de la columna «Cuota íntegra» del
cuadro del BOE, queda comprobada a mano sobre el texto fijado, fila a fila, sin escribir aserciones
sobre un módulo ajeno: cada fila cierra con el producto de su «Resto base liquidable» por su tipo y su
«Base liquidable Hasta» es la suma de los restos anteriores.

| Base liquidable hasta | Cuota del BOE | Cálculo de la cuota | Resto siguiente hasta |
| ---: | ---: | :--- | ---: |
| 12.500,00 | 1.187,50 | 12.500,00 × 9,50 % = 1.187,50 | 12.500 + 9.500 = 22.000 |
| 22.000,00 | 2.375,00 | 1.187,50 + 9.500,00 × 12,50 % = 1.187,50 + 1.187,50 | 22.000 + 11.000 = 33.000 |
| 33.000,00 | 4.135,00 | 2.375,00 + 11.000,00 × 16,00 % = 2.375,00 + 1.760,00 | 33.000 + 20.000 = 53.000 |
| 53.000,00 | 7.935,00 | 4.135,00 + 20.000,00 × 19,00 % = 4.135,00 + 3.800,00 | 53.000 + 37.000 = 90.000 |
| 90.000,00 | 15.890,00 | 7.935,00 + 37.000,00 × 21,50 % = 7.935,00 + 7.955,00 | 90.000 + 30.000 = 120.000 |
| 120.000,00 | 22.940,00 | 15.890,00 + 30.000,00 × 23,50 % = 15.890,00 + 7.050,00 | 120.000 + 55.000 = 175.000 |
| 175.000,00 | 36.415,00 | 22.940,00 + 55.000,00 × 24,50 % = 22.940,00 + 13.475,00 | En adelante, 25,50 % |

Las siete filas cuadran al céntimo y los límites son contiguos («Resto base liquidable» encadena con
la «Base liquidable Hasta» siguiente), de modo que el límite pertenece al tramo inferior (ADR 003
§1.2). Ninguna magnitud de este ticket depende de esa escala.

## Art. 611-2 — cuantía general del mínimo del contribuyente

```catala
#[test]
declaration scope Test_Catalonia_Art611_2_Age_0_General_Amount:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_Catalonia_Art611_2_Age_0_General_Amount:
  # Extremo inferior del dominio de la edad: nacido el mismo día del devengo, 0 años
  # cumplidos. Art. 611-2: «con carácter general, de 5.550 euros anuales» → 5.550,00.
  definition result.taxpayer_birth_date equals |2026-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,550.00
```

## Art. 57.2 LIRPF — umbral de 65 años

«Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.150 euros
anuales». ADR 002: 65 años cumplidos ya devengan el aumento.

```catala
#[test]
declaration scope Test_Catalonia_Art57_2_Age_64:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_Catalonia_Art57_2_Age_64:
  # 64 años cumplidos: 2026 - 1962 = 64 y el aniversario (1 de enero) ya pasó el 31-12.
  # Sin aumento: 5.550,00.
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,550.00
```
```catala
#[test]
declaration scope Test_Catalonia_Art57_2_Age_64_Day_Before_Birthday:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_Catalonia_Art57_2_Age_64_Day_Before_Birthday:
  # u-1 día del umbral: devengo el 31-12-2025 y el 65 cumpleaños al día siguiente
  # (01-01-2026). Ese día todavía tiene 64 años → 5.550,00.
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2025-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,550.00
```
```catala
#[test]
declaration scope Test_Catalonia_Art57_2_Age_65_On_Accrual_Date:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_Catalonia_Art57_2_Age_65_On_Accrual_Date:
  # u del umbral: devengo el día del 65 cumpleaños (31-12-2026). Con 65 años cumplidos
  # el aumento ya se devenga (ADR 002): 5.550,00 + 1.150,00 = 6.700,00.
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700.00
```
```catala
#[test]
declaration scope Test_Catalonia_Art57_2_Age_65_Day_After_Birthday:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_Catalonia_Art57_2_Age_65_Day_After_Birthday:
  # u+1 día: cumplió 65 el 30-12-2026 y el devengo es el 31-12-2026 → 6.700,00.
  definition result.taxpayer_birth_date equals |1961-12-30|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700.00
```

## Art. 57.2 LIRPF — umbral de 75 años

«Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.400 euros anuales».

```catala
#[test]
declaration scope Test_Catalonia_Art57_2_Age_66:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_Catalonia_Art57_2_Age_66:
  # Valor holgado por arriba del umbral de 65: 66 años → sigue en el tramo de 65 a 74.
  # 5.550,00 + 1.150,00 = 6.700,00.
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700.00
```
```catala
#[test]
declaration scope Test_Catalonia_Art57_2_Age_74:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_Catalonia_Art57_2_Age_74:
  # 74 años cumplidos (2026 - 1952 = 74, aniversario de 1 de enero ya pasado): todavía
  # no toca el aumento de 75 → 6.700,00.
  definition result.taxpayer_birth_date equals |1952-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700.00
```
```catala
#[test]
declaration scope Test_Catalonia_Art57_2_Age_74_Day_Before_Birthday:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_Catalonia_Art57_2_Age_74_Day_Before_Birthday:
  # u-1 día del umbral de 75: devengo el 31-12-2025 y los 75 años al día siguiente
  # (01-01-2026) → 6.700,00.
  definition result.taxpayer_birth_date equals |1951-01-01|
  definition result.accrual_date equals |2025-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700.00
```
```catala
#[test]
declaration scope Test_Catalonia_Art57_2_Age_75_On_Accrual_Date:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_Catalonia_Art57_2_Age_75_On_Accrual_Date:
  # u del umbral: 75 años cumplidos el mismo día del devengo (31-12-2026).
  # 5.550,00 + 1.150,00 + 1.400,00 = 8.100,00.
  definition result.taxpayer_birth_date equals |1951-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,100.00
```
```catala
#[test]
declaration scope Test_Catalonia_Art57_2_Age_75_Day_After_Birthday:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_Catalonia_Art57_2_Age_75_Day_After_Birthday:
  # u+1 día: cumplió 75 el 30-12-2026 → 8.100,00.
  definition result.taxpayer_birth_date equals |1951-12-30|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,100.00
```
```catala
#[test]
declaration scope Test_Catalonia_Art57_2_Age_76_Additive:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_Catalonia_Art57_2_Age_76_Additive:
  # «adicionalmente»: a partir de 75 años se acumulan los dos aumentos, no se
  # sustituyen. 5.550,00 + 1.150,00 + 1.400,00 = 8.100,00, y no 6.950,00.
  definition result.taxpayer_birth_date equals |1950-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,100.00
```
```catala
#[test]
declaration scope Test_Catalonia_Art57_2_Age_100_No_Cap:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_Catalonia_Art57_2_Age_100_No_Cap:
  # El texto no fija techo de edad ni tope al aumento: 100 años siguen devengando
  # exactamente las tres cuantías, 8.100,00.
  definition result.taxpayer_birth_date equals |1926-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,100.00
```

## Art. 61.3.ª LIRPF — devengo acortado por fallecimiento, con fecha de fin de mes

La edad se mide a la fecha de devengo, que no siempre es el 31 de diciembre (arts. 12.2 y 13.2
LIRPF). Los casos siguientes llevan la frontera a un día de fin de mes distinto del 31-12.

```catala
#[test]
declaration scope Test_Catalonia_Art61_3_Accrual_June_30_Birthday_That_Day:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_Catalonia_Art61_3_Accrual_June_30_Birthday_That_Day:
  # boundary_dates: devengo el 30-06-2026 (fallecimiento, art. 13.2) y el 65 cumpleaños
  # ese mismo día → 6.700,00.
  definition result.taxpayer_birth_date equals |1961-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion result.regional_taxpayer_personal_allowance = $6,700.00
```
```catala
#[test]
declaration scope Test_Catalonia_Art61_3_Accrual_June_30_Birthday_Next_Day:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_Catalonia_Art61_3_Accrual_June_30_Birthday_Next_Day:
  # Mismo devengo del 30-06-2026, pero el 65 cumpleaños es al día siguiente:
  # 64 años → 5.550,00.
  definition result.taxpayer_birth_date equals |1961-07-01|
  definition result.accrual_date equals |2026-06-30|
  assertion result.regional_taxpayer_personal_allowance = $5,550.00
```
```catala
#[test]
declaration scope Test_Catalonia_Art61_3_Accrual_January_31_Birthday_That_Day:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_Catalonia_Art61_3_Accrual_January_31_Birthday_That_Day:
  # boundary_dates: devengo el 31-01-2026 y el 75 cumpleaños el mismo día → 8.100,00.
  definition result.taxpayer_birth_date equals |1951-01-31|
  definition result.accrual_date equals |2026-01-31|
  assertion result.regional_taxpayer_personal_allowance = $8,100.00
```
```catala
#[test]
declaration scope Test_Catalonia_Art61_3_Accrual_January_31_Birthday_In_March:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_Catalonia_Art61_3_Accrual_January_31_Birthday_In_March:
  # Mismo devengo del 31-01-2026 con nacimiento el 01-03-1951: los 75 años llegan el
  # 01-03-2026, así que el 31-01-2026 tiene 74 → 6.700,00.
  definition result.taxpayer_birth_date equals |1951-03-01|
  definition result.accrual_date equals |2026-01-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700.00
```

## Nacidos el 29 de febrero (ADR 001)

El aniversario se recorta al último día del mes cuando el día no existe en el año de referencia; el
cómputo civil del art. 5.1 del Código Civil es el criterio que ADR 001 fija. Los cuatro casos tienen la
misma fecha de nacimiento en pares para que se vea el salto de un día.

```catala
#[test]
declaration scope Test_Catalonia_Leap_Day_Birth_65_Non_Leap_Year:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_Catalonia_Leap_Day_Birth_65_Non_Leap_Year:
  # Nacido el 29-02-1960: el 65 cumpleaños sería el 29-02-2025, que no existe, y se
  # entiende cumplido el 28-02-2025. Devengo ese día → 65 años → 6.700,00.
  definition result.taxpayer_birth_date equals |1960-02-29|
  definition result.accrual_date equals |2025-02-28|
  assertion result.regional_taxpayer_personal_allowance = $6,700.00
```
```catala
#[test]
declaration scope Test_Catalonia_Leap_Day_Birth_64_Day_Before_Rounded_Anniversary:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_Catalonia_Leap_Day_Birth_64_Day_Before_Rounded_Anniversary:
  # El día anterior al aniversario recortado (27-02-2025): todavía 64 años → 5.550,00.
  definition result.taxpayer_birth_date equals |1960-02-29|
  definition result.accrual_date equals |2025-02-27|
  assertion result.regional_taxpayer_personal_allowance = $5,550.00
```
```catala
#[test]
declaration scope Test_Catalonia_Leap_Day_Birth_64_Leap_Accrual:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_Catalonia_Leap_Day_Birth_64_Leap_Accrual:
  # boundary_dates: devengo el 29-02-2024, bisiesto, y aniversario real ese día. Cumple
  # 64 (1960 + 64 = 2024) → 5.550,00. Un año después ya está en 65 (caso anterior).
  definition result.taxpayer_birth_date equals |1960-02-29|
  definition result.accrual_date equals |2024-02-29|
  assertion result.regional_taxpayer_personal_allowance = $5,550.00
```
```catala
#[test]
declaration scope Test_Catalonia_Leap_Day_Birth_76_Leap_Accrual:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_Catalonia_Leap_Day_Birth_76_Leap_Accrual:
  # boundary_dates: nacido el 29-02-1948 y devengo el 29-02-2024. Los 75 años se
  # cumplieron el 28-02-2023 (recorte del aniversario), así que tiene 76 → 8.100,00.
  definition result.taxpayer_birth_date equals |1948-02-29|
  definition result.accrual_date equals |2024-02-29|
  assertion result.regional_taxpayer_personal_allowance = $8,100.00
```
```catala
#[test]
declaration scope Test_Catalonia_Leap_Day_Birth_74_February_28:
  output result scope Catalonia_minimum.CataloniaTaxpayerAllowance
scope Test_Catalonia_Leap_Day_Birth_74_February_28:
  # boundary_dates: nacido el 29-02-1952 y devengo el 28-02-2026 (año no bisiesto). El
  # 74 cumpleaños (1952 + 74 = 2026) se entiende cumplido ese 28-02-2026 → 6.700,00.
  definition result.taxpayer_birth_date equals |1952-02-29|
  definition result.accrual_date equals |2026-02-28|
  assertion result.regional_taxpayer_personal_allowance = $6,700.00
```

## Art. 56.3 LIRPF — mínimo personal y familiar autonómico (suma de los cuatro mínimos)

«El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos
por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta
Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que …
hayan sido aprobados por la Comunidad Autónoma». Cataluña solo aprueba la cuantía general del mínimo
del contribuyente (art. 611-2), así que los otros tres sumandos llegan de `Minimo_personal` (W1-11) con
sus cuantías estatales ya depuradas y prorrateadas, y aquí solo se suman.

```catala
#[test]
declaration scope Test_Catalonia_Art56_3_Only_Taxpayer:
  output result scope Catalonia_minimum.CataloniaPersonalAndFamilyAllowance
scope Test_Catalonia_Art56_3_Only_Taxpayer:
  # Contribuyente solo, sin descendientes, ascendientes ni discapacidad: los tres mínimos
  # del art. 58, 59 y 60 son $0 y el total es el mínimo del contribuyente, 5.550,00.
  definition result.regional_taxpayer_personal_allowance equals $5,550.00
  definition result.state_descendants_allowance equals $0.00
  definition result.state_ascendants_allowance equals $0.00
  definition result.state_disability_allowance equals $0.00
  assertion result.regional_personal_and_family_allowance = $5,550.00
```
```catala
#[test]
declaration scope Test_Catalonia_Art56_3_One_Descendant:
  output result scope Catalonia_minimum.CataloniaPersonalAndFamilyAllowance
scope Test_Catalonia_Art56_3_One_Descendant:
  # Un descendiente: art. 58.1 LIRPF, 2.400 euros por el primero.
  # 5.550,00 + 2.400,00 = 7.950,00.
  definition result.regional_taxpayer_personal_allowance equals $5,550.00
  definition result.state_descendants_allowance equals $2,400.00
  definition result.state_ascendants_allowance equals $0.00
  definition result.state_disability_allowance equals $0.00
  assertion result.regional_personal_and_family_allowance = $7,950.00
```
```catala
#[test]
declaration scope Test_Catalonia_Art56_3_Two_Descendants_One_Under_Three:
  output result scope Catalonia_minimum.CataloniaPersonalAndFamilyAllowance
scope Test_Catalonia_Art56_3_Two_Descendants_One_Under_Three:
  # Dos descendientes, el primero menor de tres años: art. 58.1 (2.400 + 2.700) y el
  # aumento del art. 58.2 por el menor de tres años (2.800). Llegan ya sumados:
  # 2.400,00 + 2.700,00 + 2.800,00 = 7.900,00. Contribuyente de 67 años (6.700,00).
  # 6.700,00 + 7.900,00 = 14.600,00.
  definition result.regional_taxpayer_personal_allowance equals $6,700.00
  definition result.state_descendants_allowance equals $7,900.00
  definition result.state_ascendants_allowance equals $0.00
  definition result.state_disability_allowance equals $0.00
  assertion result.regional_personal_and_family_allowance = $14,600.00
```
```catala
#[test]
declaration scope Test_Catalonia_Art56_3_One_Ascendant:
  output result scope Catalonia_minimum.CataloniaPersonalAndFamilyAllowance
scope Test_Catalonia_Art56_3_One_Ascendant:
  # Un ascendiente de 66 años: art. 59.1 LIRPF, 1.150 euros (sin el aumento de 75).
  # 5.550,00 + 1.150,00 = 6.700,00.
  definition result.regional_taxpayer_personal_allowance equals $5,550.00
  definition result.state_descendants_allowance equals $0.00
  definition result.state_ascendants_allowance equals $1,150.00
  definition result.state_disability_allowance equals $0.00
  assertion result.regional_personal_and_family_allowance = $6,700.00
```
```catala
#[test]
declaration scope Test_Catalonia_Art56_3_One_Ascendant_Over_75:
  output result scope Catalonia_minimum.CataloniaPersonalAndFamilyAllowance
scope Test_Catalonia_Art56_3_One_Ascendant_Over_75:
  # Ascendiente de 77 años: art. 59.1 y 59.2 LIRPF, 1.150 + 1.400 = 2.550.
  # 5.550,00 + 2.550,00 = 8.100,00.
  definition result.regional_taxpayer_personal_allowance equals $5,550.00
  definition result.state_descendants_allowance equals $0.00
  definition result.state_ascendants_allowance equals $2,550.00
  definition result.state_disability_allowance equals $0.00
  assertion result.regional_personal_and_family_allowance = $8,100.00
```
```catala
#[test]
declaration scope Test_Catalonia_Art56_3_Contributor_Disability_33:
  output result scope Catalonia_minimum.CataloniaPersonalAndFamilyAllowance
scope Test_Catalonia_Art56_3_Contributor_Disability_33:
  # Contribuyente con discapacidad entre el 33 % y el 65 %, sin ayuda de terceras
  # personas: art. 60.1 LIRPF, 3.000 euros. 5.550,00 + 3.000,00 = 8.550,00.
  definition result.regional_taxpayer_personal_allowance equals $5,550.00
  definition result.state_descendants_allowance equals $0.00
  definition result.state_ascendants_allowance equals $0.00
  definition result.state_disability_allowance equals $3,000.00
  assertion result.regional_personal_and_family_allowance = $8,550.00
```
```catala
#[test]
declaration scope Test_Catalonia_Art56_3_Contributor_Disability_At_Least_65_Assistance:
  output result scope Catalonia_minimum.CataloniaPersonalAndFamilyAllowance
scope Test_Catalonia_Art56_3_Contributor_Disability_At_Least_65_Assistance:
  # Grado igual o superior al 65 %: art. 60.1 LIRPF, 9.000 euros, más los 3.000 del
  # párrafo segundo de gastos de asistencia = 12.000,00.
  # 5.550,00 + 12.000,00 = 17.550,00.
  definition result.regional_taxpayer_personal_allowance equals $5,550.00
  definition result.state_descendants_allowance equals $0.00
  definition result.state_ascendants_allowance equals $0.00
  definition result.state_disability_allowance equals $12,000.00
  assertion result.regional_personal_and_family_allowance = $17,550.00
```
```catala
#[test]
declaration scope Test_Catalonia_Art56_3_All_Four_Components:
  output result scope Catalonia_minimum.CataloniaPersonalAndFamilyAllowance
scope Test_Catalonia_Art56_3_All_Four_Components:
  # Contribuyente de 76 años (8.100,00), un descendiente (2.400,00), un ascendiente de
  # 66 años (1.150,00) y discapacidad del contribuyente sin ayuda (3.000,00):
  # 8.100,00 + 2.400,00 + 1.150,00 + 3.000,00 = 14.650,00.
  definition result.regional_taxpayer_personal_allowance equals $8,100.00
  definition result.state_descendants_allowance equals $2,400.00
  definition result.state_ascendants_allowance equals $1,150.00
  definition result.state_disability_allowance equals $3,000.00
  assertion result.regional_personal_and_family_allowance = $14,650.00
```
```catala
#[test]
declaration scope Test_Catalonia_Art56_3_Prorated_Cents:
  output result scope Catalonia_minimum.CataloniaPersonalAndFamilyAllowance
scope Test_Catalonia_Art56_3_Prorated_Cents:
  # El prorrateo del art. 61.1.ª LIRPF entre tres contribuyentes de un mínimo por
  # descendientes de 4.000 euros (art. 58.1, tercer descendiente) deja 1.333,333… y
  # llega ya redondeado como $1,333.33: este módulo no vuelve a redondear la suma.
  # 5.550,00 + 1.333,33 = 6.883,33.
  definition result.regional_taxpayer_personal_allowance equals $5,550.00
  definition result.state_descendants_allowance equals $1,333.33
  definition result.state_ascendants_allowance equals $0.00
  definition result.state_disability_allowance equals $0.00
  assertion result.regional_personal_and_family_allowance = $6,883.33
```

## Cadena completa: fecha de devengo → edad → mínimo del contribuyente → mínimo personal y familiar

Los dos *scope* del ticket encadenados, para que se vea que la edad del art. 61.3.ª y la suma del
art. 56.3 se componen sin recalcular nada en el segundo.

```catala
#[test]
declaration scope Test_Catalonia_Chain_Age_78_Two_Descendants:
  output taxpayer scope Catalonia_minimum.CataloniaTaxpayerAllowance
  output family scope Catalonia_minimum.CataloniaPersonalAndFamilyAllowance
scope Test_Catalonia_Chain_Age_78_Two_Descendants:
  # Nacido el 01-01-1948 y devengo el 31-12-2026: 78 años → 5.550,00 + 1.150,00 +
  # 1.400,00 = 8.100,00. Con dos descendientes (2.400,00 + 2.700,00 = 5.100,00):
  # 8.100,00 + 5.100,00 = 13.200,00.
  definition taxpayer.taxpayer_birth_date equals |1948-01-01|
  definition taxpayer.accrual_date equals |2026-12-31|
  definition family.regional_taxpayer_personal_allowance
    equals taxpayer.regional_taxpayer_personal_allowance
  definition family.state_descendants_allowance equals $5,100.00
  definition family.state_ascendants_allowance equals $0.00
  definition family.state_disability_allowance equals $0.00
  assertion taxpayer.regional_taxpayer_personal_allowance = $8,100.00
  assertion family.regional_personal_and_family_allowance = $13,200.00
```
```catala
#[test]
declaration scope Test_Catalonia_Chain_Age_64_Without_Family:
  output taxpayer scope Catalonia_minimum.CataloniaTaxpayerAllowance
  output family scope Catalonia_minimum.CataloniaPersonalAndFamilyAllowance
scope Test_Catalonia_Chain_Age_64_Without_Family:
  # 64 años (nacido el 01-01-1962), sin mínimos por descendientes, ascendientes ni
  # discapacidad: el mínimo autonómico se queda en la cuantía general, 5.550,00.
  definition taxpayer.taxpayer_birth_date equals |1962-01-01|
  definition taxpayer.accrual_date equals |2026-12-31|
  definition family.regional_taxpayer_personal_allowance
    equals taxpayer.regional_taxpayer_personal_allowance
  definition family.state_descendants_allowance equals $0.00
  definition family.state_ascendants_allowance equals $0.00
  definition family.state_disability_allowance equals $0.00
  assertion taxpayer.regional_taxpayer_personal_allowance = $5,550.00
  assertion family.regional_personal_and_family_allowance = $5,550.00
```
