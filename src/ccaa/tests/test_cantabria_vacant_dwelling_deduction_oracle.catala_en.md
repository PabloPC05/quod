> Using Cantabria_vacant_dwelling_deduction

# Tests (Oracle) — W2-CB-13 Deducción por el arrendamiento de viviendas vacías (art. 2.17)

**Oracle ciego.** Todos los valores esperados de este fichero están deducidos a mano desde el texto
legal fijado, con la aritmética escrita al lado de cada caso, y no proceden de ninguna ejecución del
módulo (`AGENTS.md` §2 y §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el
hallazgo es que la implementación o la especificación congelada no reproducen el BOE, y se escala con
el cierre JSON del ticket, no se ajusta el caso.

Texto fijado: `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (BOCT-c-2008-90028, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), art. 2.17 (líneas 432-449). La interfaz que se prueba es
la `catala-metadata` congelada por el Planner (huella
`9a028d93d135960ea06ea880891fef9d191266de3daf6a74b2b2ce20e00aaf61`):

- `CantabriaVacantDwellingLease` (estructura): `ownership_share content decimal`.
- `CantabriaVacantDwellingRentalDeduction`:
  `qualifying_vacant_dwellings content list of CantabriaVacantDwellingLease`,
  `internal deduction_amount content decimal`,
  `output vacant_dwelling_rental_deduction content money`.

## 0. Texto del precepto (cita literal)

**Art. 2.17, apartados 1 a 4:**

```text
17\. Deducción por el arrendamiento de viviendas vacías.

1\. Los contribuyentes propietarios o usufructuarios de viviendas vacías, durante al menos un año anterior a la celebración de un contrato de arrendamiento de vivienda sujeto a la Ley 29/1994, de 24 de noviembre, de Arrendamientos Urbanos, podrán deducir en la cuota íntegra autonómica 500 euros por cada uno de los bienes inmuebles destinados al arrendamiento de una vivienda.

2\. A estos efectos, se entenderá que una vivienda se encuentra vacía cuando no esté habitada, arrendada, en uso, ni afecta a actividades económicas.

3\. El importe de la deducción se prorrateará en función del porcentaje de participación en la propiedad del inmueble.

4\. Para aplicar esta deducción deberán cumplirse los siguientes requisitos:

a) El contrato de arrendamiento deberá tener una duración efectiva de al menos tres años. No obstante, no se perderá el derecho a la deducción en caso de que el contrato de arrendamiento tenga una duración inferior a tres años cuando dicho inmueble pase a estar en situación de expectativa de alquiler y vuelva a ser objeto de un nuevo contrato de arrendamiento de vivienda dentro del plazo de seis meses desde la finalización del anterior contrato, siempre que la suma de los periodos de duración de ambos contratos de arrendamiento sea de al menos tres años.

b) El arrendatario de la vivienda no podrá ser el cónyuge ni un pariente, por consanguinidad o por afinidad, hasta el tercer grado inclusive, del contribuyente.

c) Que el precio mensual del alquiler de la vivienda incluidos sus anejos no supere 1.000 euros.

d) Sólo podrán aplicar esta deducción los contribuyentes titulares de un máximo de tres viviendas.
```

## 1. Reglas de traducción aplicadas

| Fórmula del BOE | Operador / cálculo | Fuente |
| :--- | :--- | :--- |
| «podrán deducir en la cuota íntegra autonómica 500 euros por cada uno de los bienes inmuebles destinados al arrendamiento de una vivienda» (art. 2.17.1) | `500,00` por cada elemento de `qualifying_vacant_dwellings` que entre en la lista; la cuantía es lineal en el número de inmuebles y **no hay tope agregado**, porque el precepto dice «por cada uno» y no fija máximo de importe | lectura literal |
| «El importe de la deducción se prorrateará en función del porcentaje de participación en la propiedad del inmueble» (art. 2.17.3) | `500 × ownership_share` por inmueble, con la fracción en `[0, 1]` | ADR 003 §3.e.2 y §4.1 |
| «Un elemento por inmueble que cumpla los requisitos del apartado 4 y el límite de tres viviendas por contribuyente» (spec congelada) y «titulares de un máximo de tres viviendas» (art. 2.17.4.d) | el límite es una **precondición del llamador**: la lista solo lleva inmuebles con derecho y un máximo de tres. El *scope* no lo recuenta ni recorta la lista | ADR 003 §4.4 y `docs/wave2_backlog/cantabria.json`, `notes` |
| Los requisitos del art. 2.17.4.a) a d) (un año vacía, tres años de contrato o la excepción de los seis meses, arrendatario no pariente, precio mensual ≤ 1.000 euros, máximo de tres viviendas) | llegan ya resueltos por el llamador: el contrato congelado **no declara ni una entrada** para ellos | ADR 003 §4.2 y §4.4 |
| Redondeo | la cadena `500 × ownership_share` se arrastra en `decimal` y se convierte a `money` **una sola vez**, al céntimo más próximo y mitad al alza | ADR 003 §3.c.1, §3.d.1 y §3.d.4 |
| Suelo de la deducción | toda deducción en cuota se acota en `$0` y el suelo se aplica a **cada inmueble por separado**, de modo que una fracción fuera de dominio no resta de otro inmueble | ADR 003 §4.1 |

### 1.1 Lo que este ticket no tiene

1. **No hay escala.** El art. 2.17 no trae tramos, tipos ni columna «cuota íntegra»: es una cuantía
   fija de 500 euros por inmueble prorrateada por la fracción de propiedad. La comprobación de la
   columna «cuota íntegra» del cuadro del BOE (ADR 003 §1.2) **no se aplica** aquí; en su lugar se
   comprueban las fronteras de la fracción, el cierre exacto del producto y el redondeo al céntimo.
2. **No hay `label` ni `exception`.** La `catala-metadata` congelada no publica ninguno y el precepto
   no contiene supuestos excluyentes entre sí: los cuatro requisitos del apartado 4 son cumulativos y
   los verifica el llamador, así que no hay cadena de excepciones que probar dentro del *scope*.
3. **No hay fechas ni importes comparados con umbral.** El contrato no declara ninguna entrada
   `date` ni ningún `money` de entrada: los umbrales «un año» y «tres años» de los apartados 1 y 4.a)
   y los 1.000 euros del apartado 4.c) no son expresables con esta interfaz. Se registran como duda en
   `docs/ticket_reports/W2-CB-13__oracle.json` y no se inventan como aserción.
4. **La única entrada es una fracción.** `ownership_share` es un `decimal` y por eso las fronteras se
   prueban sobre la fracción (`0`, `0,00001`, `0,99998`, `1`, `1,5`, `−0,5`) y sobre el **importe de
   salida** en los tres puntos del umbral de 1.000 euros del backlog ($999.99, $1,000.00, $1,000.01),
   que aquí solo pueden alcanzarse combinando inmuebles.

## 2. Aritmética a mano

Base legal: `500,00` euros por inmueble (art. 2.17.1). Producto exacto `500 × fracción` en `decimal`,
una sola conversión a `money` al final (ADR 003 §3.d.1), mitad al alza.

### 2.1 Lista vacía, lista de un elemento y cuota de propiedad

| Caso | `ownership_share` por inmueble | Producto exacto | Salida |
| :--- | :--- | ---: | ---: |
| §3.1 | lista vacía `[]` | `0` | `0,00` |
| §3.2 | `[0,25]` | `125,00` | `125,00` |
| §3.3 | `[1,0]` | `500,00` | `500,00` |
| §4.1 | `[0,5]` | `250,00` | `250,00` |
| §4.2 | `[0,0]` | `500 × 0 = 0` | `0,00` |
| §4.3 | `[1,5]` | acotada a `1`: `500 × 1 = 500` | `500,00` |
| §4.4 | `[−0,5]` | acotada a `0`: `0` | `0,00` |
| §4.5 | `[−0,5; 1,0]` | `max(0, −250) + 500 = 0 + 500 = 500` | `500,00` |
| §4.6 | `[0,5; 0,25]` | `250 + 125 = 375` | `375,00` |
| §4.7 | `[1,0; 0,99998]` | `500 + 499,99 = 999,99` | `999,99` |
| §4.8 | `[1,0; 1,0; 0,00002]` | `500 + 500 + 0,01 = 1.000,01` | `1.000,01` |

### 2.2 El límite de tres viviendas del art. 2.17.4.d)

| Caso | Inmuebles al 100 % | Producto exacto | Salida | Lectura |
| :--- | ---: | ---: | ---: | :--- |
| §5.1 | 1 | `500 × 1` | `500,00` | un inmueble |
| §5.2 | 2 | `500 × 2` | `1.000,00` | dos inmuebles |
| §5.3 | 3 | `500 × 3` | `1.500,00` | **u** del «máximo de tres» |
| §5.4 | 4 | `500 × 4` | `2.000,00` | fuera de dominio del llamador: fija que el *scope* no tiene tope agregado |

El «máximo de tres viviendas» es un requisito del **titular** que el llamador verifica antes de
construir la lista (`docs/wave2_backlog/cantabria.json`, `notes`), no un tope sobre el importe: el
art. 2.17.1 dice «500 euros por cada uno de los bienes inmuebles» y no pone cifra máxima de deducción.
Por eso §5.3 fija el valor exacto del umbral y §5.4 deja constancia de que el módulo no recorta; un
módulo que se quedara con los tres primeros inmuebles fallaría §5.4, y el hallazgo sería que la
implementación incumple el contrato de `input` (ADR 003 §4.4: las precondiciones son del llamador y no
se enmascaran).

### 2.3 Redondeo: un solo paso, al céntimo, mitad al alza

| Caso | `ownership_share` por inmueble | Producto exacto | Redondeo a céntimos | Salida |
| :--- | :--- | ---: | :--- | ---: |
| §6.1 | `[0,00001]` | `500 × 0,00001 = 0,005` | mitad al alza | `0,01` |
| §6.2 | `[0,00002]` | `0,01` exacto | sin redondeo | `0,01` |
| §6.3 | `[0,333335]` | `166,6675` | `166,67` (truncar daría `166,66`) | `166,67` |
| §6.4 | `[0,333335; 0,333335]` | `333,335` | `333,34` | `333,34` |
| §6.5 | `[0,333333; 0,333333]` | `333,333` | `333,33` | `333,33` |

Los tres casos que discriminan el cálculo son §6.3, §6.4 y §6.5:

- **§6.3** fija el lado del empate: `166,6675` va a `166,67`, no a `166,66`. Es el céntimo que separa
  el redondeo del truncamiento en una sola operación (ADR 003 §3.e.1: se redondea, no se trunca).
- **§6.4** fija el redondeo en la **suma**: `333,335 → 333,34`. Redondear inmueble a inmueble da lo
  mismo aquí (`166,67 + 166,67 = 333,34`), así que el caso comprueba que la mitad exacta sube.
- **§6.5** es el caso que separa las dos lecturas del redondeo: la suma exacta `333,333` se redondea
  a `333,33`, mientras que redondear cada inmueble por separado (`166,67 + 166,67`) daría `333,34`.
  El valor esperado es `333,33` porque ADR 003 §3.d.1 manda calcular toda magnitud compuesta por más
  de una operación en `decimal` y convertir a `money` **una sola vez**, y porque la propia metadata
  congelada declara `internal deduction_amount content decimal` y publica un único `output money`. La
  nota de redondeo del ticket («convertido a `money` una sola vez por cada inmueble») se lee en
  conflicto con esa regla y queda abierta como duda en el cierre JSON.

## 3. Lista vacía y lista de un solo elemento (`empty_and_singleton_list`)

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB13_Empty_List:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_Oracle_Cantabria_W2CB13_Empty_List:
  # Clase de entrada «empty_and_singleton_list», extremo inferior: sin ningún inmueble que cumpla el
  # art. 2.17.4 no hay «por cada uno de los bienes inmuebles» que retribuir.
  # Cálculo: 500 × 0 inmuebles = 0,00.
  definition result.qualifying_vacant_dwellings equals
      []
  assertion result.vacant_dwelling_rental_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB13_Singleton_Quarter_Ownership:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_Oracle_Cantabria_W2CB13_Singleton_Quarter_Ownership:
  # Clase «empty_and_singleton_list», extremo superior: un solo inmueble en copropiedad al 25 %.
  # Art. 2.17.1 y .3: 500 euros prorrateados por la participación en la propiedad.
  # Cálculo: 500 × 0,25 = 125,00 exactos.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.25 }]
  assertion result.vacant_dwelling_rental_deduction = $125.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB13_Singleton_Full_Ownership:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_Oracle_Cantabria_W2CB13_Singleton_Full_Ownership:
  # Art. 2.17.1: «500 euros por cada uno de los bienes inmuebles» cuando el contribuyente es
  # propietario del 100 %. El porcentaje de participación de la fracción vale 1.
  # Cálculo: 500 × 1 = 500,00.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 }]
  assertion result.vacant_dwelling_rental_deduction = $500.00
```

## 4. Fronteras de la fracción de propiedad y suelo por inmueble

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB13_Half_Ownership:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_Oracle_Cantabria_W2CB13_Half_Ownership:
  # Art. 2.17.3 con el caso que el Manual de Renta 2025 pone como ejemplo de prorrateo: el 50 % de
  # participación deja la deducción en la mitad.
  # Cálculo: 500 × 0,5 = 250,00 exactos.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.5 }]
  assertion result.vacant_dwelling_rental_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB13_Zero_Ownership_Share:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_Oracle_Cantabria_W2CB13_Zero_Ownership_Share:
  # Cuota de participación cero: 500 × 0 = 0. El art. 2.17.3 prorratea «en función del porcentaje de
  # participación», y quien no participa no tiene porcentaje que aplicar. Es también el extremo
  # inferior del suelo de la deducción (ADR 003 §4.1) en un único sumando.
  # Cálculo: 500 × 0 = 0,00.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.0 }]
  assertion result.vacant_dwelling_rental_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB13_Share_Above_One_Clamped:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_Oracle_Cantabria_W2CB13_Share_Above_One_Clamped:
  # Frontera superior de la fracción: un 1,5 no es un porcentaje de participación posible. La
  # fracción se acota en [0, 1] (ADR 003 §3.e.2) y el prorrateo no puede deducir más de la cuantía
  # del inmueble entero.
  # Cálculo: min(1, 1,5) = 1 → 500 × 1 = 500,00 (no 750,00).
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.5 }]
  assertion result.vacant_dwelling_rental_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB13_Share_Negative_Floor:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_Oracle_Cantabria_W2CB13_Share_Negative_Floor:
  # Clase de entrada «negative_money» con el único sumando: 500 × (−0,5) = −250,00, que una deducción
  # en cuota no puede ser (ADR 003 §4.1). La fracción se acota en [0, 1] (§3.e.2) y la salida en $0.
  # Cálculo: max(0, −250,00) = 0,00.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: -0.5 }]
  assertion result.vacant_dwelling_rental_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB13_Negative_Share_Does_Not_Reduce_Other_Lease:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_Oracle_Cantabria_W2CB13_Negative_Share_Does_Not_Reduce_Other_Lease:
  # Clase «negative_money» con signos mezclados: el suelo se aplica a cada inmueble por separado
  # (ADR 003 §4.1), así que la participación negativa no resta de la deducción del otro inmueble.
  # Cálculo: max(0, 500 × −0,5) + max(0, 500 × 1) = 0 + 500 = 500,00.
  # Si el módulo sumara las fracciones y acotara después, daría 250,00: el caso fija cuál de las dos
  # lecturas manda.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: -0.5 };
       Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 }]
  assertion result.vacant_dwelling_rental_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB13_Two_Dwellings_Half_And_Quarter:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_Oracle_Cantabria_W2CB13_Two_Dwellings_Half_And_Quarter:
  # Art. 2.17.1 y .3: la cuantía es por inmueble y cada uno se prorratea por su propia participación.
  # Cálculo: 500 × 0,5 + 500 × 0,25 = 250,00 + 125,00 = 375,00.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.5 };
       Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.25 }]
  assertion result.vacant_dwelling_rental_deduction = $375.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB13_Two_Dwellings_Just_Below_One_Thousand:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_Oracle_Cantabria_W2CB13_Two_Dwellings_Just_Below_One_Thousand:
  # Frontera inferior del umbral de 1.000 euros por el lado de la salida: un inmueble entero y otro
  # prácticamente entero. El art. 2.17.4.c) limita el precio del alquiler, no la deducción, así que
  # este caso no decide la elegibilidad: fija que la suma de dos prorrateos cierra al céntimo.
  # Cálculo: 500 × 1 + 500 × 0,99998 = 500,00 + 499,99 = 999,99.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 };
       Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.99998 }]
  assertion result.vacant_dwelling_rental_deduction = $999.99
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB13_Three_Dwellings_Just_Above_One_Thousand:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_Oracle_Cantabria_W2CB13_Three_Dwellings_Just_Above_One_Thousand:
  # Frontera superior del umbral de 1.000 euros por el lado de la salida, con el máximo de tres
  # viviendas del art. 2.17.4.d) respetado: dos inmuebles enteros y una participación mínima.
  # Cálculo: 500 × 1 + 500 × 1 + 500 × 0,00002 = 500,00 + 500,00 + 0,01 = 1.000,01.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 };
       Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 };
       Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.00002 }]
  assertion result.vacant_dwelling_rental_deduction = $1,000.01
```

## 5. El límite de tres viviendas del art. 2.17.4.d)

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB13_Two_Dwellings_Full_Ownership:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_Oracle_Cantabria_W2CB13_Two_Dwellings_Full_Ownership:
  # Dos inmuebles al 100 %: valor exacto del umbral de 1.000 euros de deducción que el backlog
  # declara, alcanzado con dos cuantías de 500 euros.
  # Cálculo: 500 × 1 + 500 × 1 = 1.000,00. No hay tope agregado en el art. 2.17.1.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 };
       Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 }]
  assertion result.vacant_dwelling_rental_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB13_Three_Dwellings_Full_Ownership:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_Oracle_Cantabria_W2CB13_Three_Dwellings_Full_Ownership:
  # Valor exacto del umbral «tres viviendas» del art. 2.17.4.d): el titular de exactamente tres
  # viviendas «no supera» el máximo y las tres deducen (ADR 003 §1.1, fila «no supere U»).
  # Cálculo: 500 × 3 = 1.500,00.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 };
       Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 };
       Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 }]
  assertion result.vacant_dwelling_rental_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB13_Four_Dwellings_No_Aggregate_Cap:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_Oracle_Cantabria_W2CB13_Four_Dwellings_No_Aggregate_Cap:
  # u + 1 del umbral «tres viviendas»: cuatro inmuebles. El límite del art. 2.17.4.d) es un
  # requisito del titular que verifica el llamador (ADR 003 §4.4 y las «notes» del ticket), de modo
  # que el scope no lo recuenta ni recorta la lista, y el art. 2.17.1 no fija ningún tope de importe
  # («500 euros por cada uno de los bienes inmuebles»).
  # Cálculo: 500 × 4 = 2.000,00.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 };
       Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 };
       Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 };
       Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 }]
  assertion result.vacant_dwelling_rental_deduction = $2,000.00
```

## 6. Redondeo de la cadena y del producto

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB13_Subcent_Positive_Rounds_Up:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_Oracle_Cantabria_W2CB13_Subcent_Positive_Rounds_Up:
  # Extremo inferior absoluto de la salida positiva: 500 × 0,00001 = 0,005, exactamente medio
  # céntimo. Se redondea al céntimo más próximo con la mitad al alza (ADR 003 §3.d.1): 0,01, no 0,00.
  # Cálculo: 0,005 → 0,01.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.00001 }]
  assertion result.vacant_dwelling_rental_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB13_Minimum_Positive_Cent:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_Oracle_Cantabria_W2CB13_Minimum_Positive_Cent:
  # El céntimo exacto, sin redondeo de por medio: 500 × 0,00002 = 0,01. Es el otro extremo de la
  # frontera inferior de $0 del §3 de `AGENTS.md` frente al caso §4.2 (cuota cero → $0,00).
  # Cálculo: 0,01 exacto.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.00002 }]
  assertion result.vacant_dwelling_rental_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB13_Half_Cent_Rounds_Up_Not_Truncates:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_Oracle_Cantabria_W2CB13_Half_Cent_Rounds_Up_Not_Truncates:
  # 500 × 0,333335 = 166,6675. El céntimo sobrante (0,0075) es más de medio céntimo, así que sube:
  # 166,67. Truncar daría 166,66, y `Decimal.truncate` / `integer of` truncan en unidades, no en
  # céntimos (ADR 003 §3.e.6): aquí no se trunca porque §3.e.1 solo lo admite con evidencia oficial
  # expresa, como el art. 80.2.
  # Cálculo: 166,6675 → 166,67.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.333335 }]
  assertion result.vacant_dwelling_rental_deduction = $166.67
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB13_Two_Thirds_Exact_Half_Sums_Up:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_Oracle_Cantabria_W2CB13_Two_Thirds_Exact_Half_Sums_Up:
  # Dos inmuebles con la misma fracción: 166,6675 + 166,6675 = 333,335 exactos, medio céntimo otra
  # vez, y la mitad sube: 333,34. Las dos lecturas del redondeo coinciden en este caso, que fija el
  # lado del empate en la suma.
  # Cálculo: 333,335 → 333,34.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.333335 };
       Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.333335 }]
  assertion result.vacant_dwelling_rental_deduction = $333.34
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB13_Single_Rounding_Across_Two_Leases:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_Oracle_Cantabria_W2CB13_Single_Rounding_Across_Two_Leases:
  # El caso que separa las dos lecturas del redondeo. Suma exacta: 166,6665 + 166,6665 = 333,333.
  # ADR 003 §3.d.1 manda arrastrar la cadena en `decimal` y convertir a `money` una sola vez, y la
  # metadata congelada declara `internal deduction_amount content decimal` con un único `output
  # money`: 333,333 → 333,33. Redondear inmueble a inmueble daría 166,67 + 166,67 = 333,34, que es
  # el redondeo por operación que la AEAT no aplica (§3.d, contraste c02: 18.698,63 frente a
  # 18.698,68). Si el módulo devuelve 333,34, la discrepancia es de redondeo y se escala.
  # Cálculo: 333,333 → 333,33.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.333333 };
       Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.333333 }]
  assertion result.vacant_dwelling_rental_deduction = $333.33
```
