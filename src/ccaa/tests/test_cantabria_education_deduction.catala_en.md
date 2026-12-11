> Using Cantabria_education_deduction
> Using Fiscal_types

# Tests de frontera — W2-CB-07. Deducción por gastos de educación: libros de texto e idiomas (art. 2.13 [Sic])

El art. 2.13 [Sic] tiene dos tipos —el 100 por ciento de los libros de texto y el 15 por cien de la
enseñanza de idiomas extraescolar— y un solo umbral en dinero, el tope conjunto de 200 euros por
unidad familiar del párrafo cuarto. Cada frontera se prueba en los tres puntos:

| Umbral | Precepto | Casos |
| :--- | :--- | :--- |
| `$200.00` | art. 2.13 [Sic], párrafo cuarto, «no podrá ser superior a 200 euros por unidad familiar» | `$199.99`, `$200.00`, `$200.01` sobre la suma de los dos sumandos |
| 100 % | art. 2.13 [Sic], párrafo segundo, primer guion | `$99.99`, `$100.00`, `$100.01` de libros, más `$0` y `$0.01` |
| 15 % | art. 2.13 [Sic], párrafo segundo, segundo guion | `$0.09`, `$0.10`, `$0.11` de idiomas, más `$100.00` |

El 100 por ciento es el tipo unitario: el importe satisfecho entra en la suma tal cual, sin producto,
así que sus tres fronteras se miden sobre el importe en libros y comprueban que la deducción es el
gasto y no una fracción de él. El 15 por ciento se mide en el céntimo en que el producto cambia de
valor (`15 % × $0.09 = $0.0135`, `15 % × $0.10 = $0.015`, `15 % × $0.11 = $0.0165`), que es donde el
redondeo único de la cadena decide.

El tope de 200 euros se mide sobre la **suma** de las dos deducciones y no sobre cada una: las tres
fronteras se alcanzan repartiendo el gasto entre libros e idiomas (`$150.00` de libros más `15 %` de
`$333.26`, `$333.30` y `$333.34` de idiomas dan `$199.99`, `$200.00` y `$200.01` antes del tope), y se
comprueba además que el techo es uno solo para las dos deducciones y no uno por cada una.

Las dos clases de entrada del ticket se cubren así: `negative_money`, con importes negativos en cada
sumando por separado —que el suelo de `$0` deja en cero en lugar de restar del otro sumando— y en los
dos a la vez; y `empty_and_singleton_list`, con la base en `$0`, que es el caso vacío de la deducción.

Los importes esperados están calculados a mano desde el art. 2.13 [Sic], sin ejecutar el módulo. La
cadena es `min(200; 100 % × libros + 15 % × idiomas) × fracción`, compuesta entera en `decimal` y
convertida a `money` una sola vez, con el redondeo al céntimo alejándose de cero (ADR 003 §3.c.1,
§3.d.1 y §4.1, y `src/core/fiscal_types.catala_en.md` §4).

## Art. 2.13 [Sic], párrafo cuarto — el tope conjunto de 200 euros

```catala
#[test]
declaration scope Test_W2CB07_Tope_199_99:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Tope_199_99:
  # Frontera inferior del tope: la suma de las dos deducciones es 199,99 euros y el techo todavía
  # no muerde.
  definition result.textbook_expenses_paid equals $100.00
  definition result.extracurricular_language_expenses_paid equals $666.60
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $199.99
```

```catala
#[test]
declaration scope Test_W2CB07_Tope_200_00:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Tope_200_00:
  # El tope exacto: 100,00 de libros más el 15 % de 666,67 euros —10,0005, que se redondea con el
  # resto de la cadena— dan 200,0005 y el techo deja la deducción en 200,00.
  definition result.textbook_expenses_paid equals $100.00
  definition result.extracurricular_language_expenses_paid equals $666.67
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CB07_Tope_200_01:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Tope_200_01:
  # Un céntimo por encima del tope: el 15 % de 666,74 euros son 10,011 y la suma 200,011, que el
  # techo recorta a 200,00. La deducción no pasa nunca de 200 euros por unidad familiar.
  definition result.textbook_expenses_paid equals $100.00
  definition result.extracurricular_language_expenses_paid equals $666.74
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CB07_Tope_Suma_199_99:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Tope_Suma_199_99:
  # La frontera del tope medida sobre la suma repartida entre las dos deducciones: 150,00 de libros
  # más el 15 % de 333,26 euros (49,989) son 199,989, que redondeado al céntimo es 199,99. Si el
  # tope se aplicara a cada deducción por separado también saldría 199,99: este caso fija el punto
  # por debajo del techo.
  definition result.textbook_expenses_paid equals $150.00
  definition result.extracurricular_language_expenses_paid equals $333.26
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $199.99
```

```catala
#[test]
declaration scope Test_W2CB07_Tope_Suma_200_00:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Tope_Suma_200_00:
  # La suma llega exactamente al techo con una fracción de céntimo: 150,00 + 49,995 = 199,995, que
  # la única conversión a `money` redondea a 200,00 medio céntimo al alza (alejándose de cero).
  definition result.textbook_expenses_paid equals $150.00
  definition result.extracurricular_language_expenses_paid equals $333.30
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CB07_Tope_Suma_200_01:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Tope_Suma_200_01:
  # Un céntimo por encima del techo por la vía de los idiomas: 150,00 + 50,001 = 200,001 y el tope
  # deja la deducción en 200,00.
  definition result.textbook_expenses_paid equals $150.00
  definition result.extracurricular_language_expenses_paid equals $333.34
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CB07_Tope_Conjunto_De_Las_Dos_Deducciones:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Tope_Conjunto_De_Las_Dos_Deducciones:
  # «La suma de las dos deducciones anteriores no podrá ser superior a 200 euros»: 400,00 de libros
  # más el 15 % de 1.333,34 euros (200,001) son 600,001 y el techo es uno solo, de 200,00. Un tope
  # por cada deducción daría 400,00.
  definition result.textbook_expenses_paid equals $400.00
  definition result.extracurricular_language_expenses_paid equals $1,333.34
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $200.00
```

## Art. 2.13 [Sic], párrafo segundo, primer guion — el 100 por ciento de los libros de texto

```catala
#[test]
declaration scope Test_W2CB07_Libros_99_99:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Libros_99_99:
  # Frontera inferior del 100 por ciento: el importe satisfecho por libros entra en la deducción sin
  # merma, 99,99 euros.
  definition result.textbook_expenses_paid equals $99.99
  definition result.extracurricular_language_expenses_paid equals $0
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $99.99
```

```catala
#[test]
declaration scope Test_W2CB07_Libros_100_00:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Libros_100_00:
  # El tipo exacto del precepto sobre 100,00 euros de libros: la deducción es el gasto entero,
  # 100,00, y no el 100 por cien de una base ya minorada.
  definition result.textbook_expenses_paid equals $100.00
  definition result.extracurricular_language_expenses_paid equals $0
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CB07_Libros_100_01:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Libros_100_01:
  # Frontera superior del 100 por ciento: un céntimo más de gasto en libros da un céntimo más de
  # deducción, 100,01, porque no hay tope por hijo ni producto que redondear.
  definition result.textbook_expenses_paid equals $100.01
  definition result.extracurricular_language_expenses_paid equals $0
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $100.01
```

```catala
#[test]
declaration scope Test_W2CB07_Libros_Cero:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Libros_Cero:
  # El caso vacío de la deducción, clase `empty_and_singleton_list`: sin gastos la deducción es
  # 0,00.
  definition result.textbook_expenses_paid equals $0
  definition result.extracurricular_language_expenses_paid equals $0
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB07_Libros_Cero_Con_Un_Centimo:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Libros_Cero_Con_Un_Centimo:
  # El céntimo siguiente al caso vacío: un céntimo de libros da un céntimo de deducción, 0,01.
  definition result.textbook_expenses_paid equals $0.01
  definition result.extracurricular_language_expenses_paid equals $0
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $0.01
```

## Art. 2.13 [Sic], párrafo segundo, segundo guion — el 15 por cien de los idiomas

```catala
#[test]
declaration scope Test_W2CB07_Idiomas_0_09:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Idiomas_0_09:
  # Frontera inferior del 15 por ciento en el céntimo: 15 % de 0,09 euros son 0,0135, que redondeado
  # es 0,01. La deducción de idiomas no llega todavía a dos centavos.
  definition result.textbook_expenses_paid equals $0
  definition result.extracurricular_language_expenses_paid equals $0.09
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2CB07_Idiomas_0_10:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Idiomas_0_10:
  # El punto en que el producto cae justo en el medio céntimo: 15 % de 0,10 euros son 0,015, que la
  # conversión a `money` redondea a 0,02 alejándose de cero.
  definition result.textbook_expenses_paid equals $0
  definition result.extracurricular_language_expenses_paid equals $0.10
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $0.02
```

```catala
#[test]
declaration scope Test_W2CB07_Idiomas_0_11:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Idiomas_0_11:
  # Un céntimo por encima del medio céntimo: 15 % de 0,11 euros son 0,0165, que redondeado es 0,02.
  definition result.textbook_expenses_paid equals $0
  definition result.extracurricular_language_expenses_paid equals $0.11
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $0.02
```

```catala
#[test]
declaration scope Test_W2CB07_Idiomas_100_00:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Idiomas_100_00:
  # El tipo del precepto sobre una base redonda: el 15 por cien de 100,00 euros son 15,00 de
  # deducción, sin tope ni prorrateo que los altere.
  definition result.textbook_expenses_paid equals $0
  definition result.extracurricular_language_expenses_paid equals $100.00
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2CB07_Idiomas_Redondeo_Unico_De_La_Suma:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Idiomas_Redondeo_Unico_De_La_Suma:
  # El redondeo es uno solo para toda la cadena: 0,03 de libros más el 15 % de 0,11 euros (0,0165)
  # suman 0,0465, que se redondea a 0,05 al pasar a `money`. Redondear el sumando de idiomas antes
  # de sumar daría 0,03 + 0,02 = 0,05 aquí, pero la cadena del módulo no redondea dos veces
  # (ADR 003 §3.c.1).
  definition result.textbook_expenses_paid equals $0.03
  definition result.extracurricular_language_expenses_paid equals $0.11
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $0.05
```

## Art. 2.13 [Sic], párrafo cuarto — el prorrateo por mitad

```catala
#[test]
declaration scope Test_W2CB07_Prorrateo_Mitad_Sin_Tope:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Prorrateo_Mitad_Sin_Tope:
  # Declaración individual de cada progenitor: la mitad de una deducción de 120,00 euros son 60,00.
  definition result.textbook_expenses_paid equals $120.00
  definition result.extracurricular_language_expenses_paid equals $0
  definition result.prorated_share equals 0.5
  assertion result.education_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2CB07_Prorrateo_Mitad_Con_Tope:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Prorrateo_Mitad_Con_Tope:
  # El tope es de la unidad familiar y el reparto llega después: 1.000,00 de libros se recortan a
  # 200,00 y el progenitor que tributa individualmente deduce la mitad, 100,00.
  definition result.textbook_expenses_paid equals $1,000.00
  definition result.extracurricular_language_expenses_paid equals $0
  definition result.prorated_share equals 0.5
  assertion result.education_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CB07_Prorrateo_Mitad_Centimo_Impar:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Prorrateo_Mitad_Centimo_Impar:
  # La mitad de 0,11 euros son 0,055 y la única conversión a `money` redondea el medio céntimo a
  # 0,06 alejándose de cero: el redondeo va al final de la cadena y no en cada factor.
  definition result.textbook_expenses_paid equals $0.11
  definition result.extracurricular_language_expenses_paid equals $0
  definition result.prorated_share equals 0.5
  assertion result.education_deduction = $0.06
```

```catala
#[test]
declaration scope Test_W2CB07_Prorrateo_Fraccion_Cero:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Prorrateo_Fraccion_Cero:
  # Fracción nula: sin parte atribuida a este declarante no hay deducción, aunque haya gasto.
  definition result.textbook_expenses_paid equals $200.00
  definition result.extracurricular_language_expenses_paid equals $0
  definition result.prorated_share equals 0.0
  assertion result.education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB07_Prorrateo_Fraccion_Entera:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Prorrateo_Fraccion_Entera:
  # Tributación conjunta: la fracción es 1 y la deducción llega entera al tope de 200,00.
  definition result.textbook_expenses_paid equals $250.00
  definition result.extracurricular_language_expenses_paid equals $0
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CB07_Prorrateo_Fraccion_Por_Encima_De_Uno:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Prorrateo_Fraccion_Por_Encima_De_Uno:
  # Dato fuera de dominio: una fracción de 1,5 se acota en 1 (ADR 003 §4.4) y la deducción se queda
  # en los 200,00 de su tope en lugar de ascender a 300,00.
  definition result.textbook_expenses_paid equals $200.00
  definition result.extracurricular_language_expenses_paid equals $0
  definition result.prorated_share equals 1.5
  assertion result.education_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CB07_Prorrateo_Fraccion_Negativa:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Prorrateo_Fraccion_Negativa:
  # Fracción negativa: se acota en 0 (ADR 003 §4.4) y la deducción se queda en 0,00 en lugar de
  # volverse negativa.
  definition result.textbook_expenses_paid equals $200.00
  definition result.extracurricular_language_expenses_paid equals $0
  definition result.prorated_share equals -0.25
  assertion result.education_deduction = $0.00
```

## Clase `negative_money` — el suelo de `$0` en cada sumando

```catala
#[test]
declaration scope Test_W2CB07_Negativo_En_Libros:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Negativo_En_Libros:
  # Un importe negativo de libros es un dato fuera de dominio: aporta 0,00 a la suma en lugar de
  # restar, y sin idiomas la deducción se queda en 0,00.
  definition result.textbook_expenses_paid equals -$50.00
  definition result.extracurricular_language_expenses_paid equals $0
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB07_Negativo_En_Libros_No_Resta_De_Los_Idiomas:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Negativo_En_Libros_No_Resta_De_Los_Idiomas:
  # El suelo es por sumando: con 50,00 euros negativos de libros y el 15 % de 100,00 euros de
  # idiomas la deducción es 15,00 y no 15,00 − 50,00.
  definition result.textbook_expenses_paid equals -$50.00
  definition result.extracurricular_language_expenses_paid equals $100.00
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2CB07_Negativo_En_Idiomas_No_Resta_De_Los_Libros:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Negativo_En_Idiomas_No_Resta_De_Los_Libros:
  # Al contrario: 100,00 euros de libros y 100,00 euros negativos de idiomas dejan la deducción en
  # 100,00, porque el 15 % de un importe negativo se acota en 0 antes de sumar (ADR 003 §4.1).
  definition result.textbook_expenses_paid equals $100.00
  definition result.extracurricular_language_expenses_paid equals -$100.00
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CB07_Negativo_En_Los_Dos_Sumandos:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_W2CB07_Negativo_En_Los_Dos_Sumandos:
  # Los dos sumandos negativos: la deducción es 0,00 y nunca negativa.
  definition result.textbook_expenses_paid equals -$1.00
  definition result.extracurricular_language_expenses_paid equals -$1.00
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $0.00
```
