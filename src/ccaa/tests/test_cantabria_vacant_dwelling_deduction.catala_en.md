> Using Cantabria_vacant_dwelling_deduction

# Tests de frontera — W2-CB-13. Deducción por el arrendamiento de viviendas vacías (art. 2.17)

Los cuatro umbrales del art. 2.17 —el año de vacancia previa del apartado 1, los tres años de
duración efectiva del apartado 4.a), el precio mensual de 1.000 euros del apartado 4.c) y el máximo
de tres viviendas del apartado 4.d)— son requisitos que el llamador entrega ya depurados en la lista
de inmuebles (ADR 003 §4.2 y §4.4): el `scope` recibe solo los inmuebles que los cumplen y no ve la
fecha del contrato anterior, la del contrato de arrendamiento, el precio ni el número de viviendas
del titular. Cada test deja escrito, en su comentario, qué valor del umbral representa el inmueble
que entrega o el que deja fuera, de modo que la frontera queda fijada en el contrato aunque el
cómputo no viva aquí, como ya hace el ticket W2-CB-04 con los suyos.

El importe sí se calcula en este `scope`: 500 euros por inmueble, prorrateados por el porcentaje de
participación del apartado 3 y convertidos a `money` una sola vez (ADR 003 §3.d.1). Por eso el
umbral monetario propio de la deducción es el de la cuantía fija y su prorrateo, y se prueba en los
dos céntimos de su frontera inferior —el suelo en `$0` en `$0` y en `$0.01` (ADR 003 §4.1)— y en la
fracción de participación, acotada en `[0, 1]` (ADR 003 §3.e.2).

Las dos clases de entrada del ticket se cubren así: `negative_money`, con una fracción de
participación negativa que el acotado lleva a cero sin restar del importe de los demás inmuebles; y
`empty_and_singleton_list`, con la lista de inmuebles vacía y con la lista de un solo inmueble.

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo.

## Art. 2.17.4.c). Precio mensual de 1.000 euros

```catala
#[test]
declaration scope Test_W2CB13_Precio_999_99:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_W2CB13_Precio_999_99:
  # Art. 2.17.4.c), frontera por debajo: el precio mensual del alquiler con anejos es $999.99 y el
  # llamador incluye el inmueble porque «no supere 1.000 euros» es `<=` (ADR 003 §1.1). Una vivienda
  # en plena propiedad: 500 euros por la fracción 1,0 son $500.00.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 }]
  assertion result.vacant_dwelling_rental_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2CB13_Precio_1000_00:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_W2CB13_Precio_1000_00:
  # Art. 2.17.4.c), el umbral exacto: un precio mensual de $1,000.00 sí entra, porque el texto prohíbe
  # superarlo y no alcanzarlo (ADR 003 §1.1). La deducción es la cuantía íntegra de $500.00.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 }]
  assertion result.vacant_dwelling_rental_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2CB13_Precio_1000_01:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_W2CB13_Precio_1000_01:
  # Art. 2.17.4.c), frontera por encima: un precio mensual de $1,000.01 supera el límite, así que el
  # inmueble no devenga la deducción y el llamador no lo entrega; sin inmuebles la deducción es
  # $0.00.
  definition result.qualifying_vacant_dwellings equals
      []
  assertion result.vacant_dwelling_rental_deduction = $0.00
```

## Art. 2.17.4.a). Duración efectiva de tres años

```catala
#[test]
declaration scope Test_W2CB13_Contrato_Dos_Anos_Once_Meses:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_W2CB13_Contrato_Dos_Anos_Once_Meses:
  # Art. 2.17.4.a), frontera por debajo: un contrato de dos años y once meses que no reúne la
  # excepción del párrafo segundo —no hay nuevo contrato dentro de los seis meses siguientes ni la
  # suma de los dos períodos alcanza los tres años— no devenga la deducción y el llamador no entrega
  # el inmueble. La deducción es 0,00.
  definition result.qualifying_vacant_dwellings equals
      []
  assertion result.vacant_dwelling_rental_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB13_Contrato_Tres_Anos:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_W2CB13_Contrato_Tres_Anos:
  # Art. 2.17.4.a), el umbral exacto: «una duración efectiva de al menos tres años» incluye los tres
  # años cumplidos. El inmueble entra en la lista y aporta 500,00.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 }]
  assertion result.vacant_dwelling_rental_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2CB13_Contrato_Tres_Anos_Y_Una_Excepcion_Seis_Meses:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_W2CB13_Contrato_Tres_Anos_Y_Una_Excepcion_Seis_Meses:
  # Art. 2.17.4.a), frontera por encima y párrafo segundo: un primer contrato de año y medio y un
  # segundo contrato que empieza dentro de los seis meses siguientes y dura otro año y medio suman
  # tres años, de modo que el derecho no se pierde. El inmueble entra y aporta 500,00.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 }]
  assertion result.vacant_dwelling_rental_deduction = $500.00
```

## Art. 2.17.1. Vivienda vacía durante al menos un año

```catala
#[test]
declaration scope Test_W2CB13_Vacancia_Once_Meses:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_W2CB13_Vacancia_Once_Meses:
  # Art. 2.17.1, frontera por debajo: la vivienda llevaba vacía once meses al celebrarse el contrato
  # y no alcanza el año anterior que exige el precepto, así que el llamador no entrega el inmueble y
  # la deducción es 0,00.
  definition result.qualifying_vacant_dwellings equals
      []
  assertion result.vacant_dwelling_rental_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB13_Vacancia_Un_Ano:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_W2CB13_Vacancia_Un_Ano:
  # Art. 2.17.1, el umbral exacto: «durante al menos un año anterior a la celebración de un contrato»
  # incluye el año cumplido de vacancia, con el inmueble deshabitado y sin afectación a actividades
  # económicas según el apartado 2. Entra en la lista y aporta 500,00.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 }]
  assertion result.vacant_dwelling_rental_deduction = $500.00
```

## Art. 2.17.4.d). Máximo de tres viviendas

```catala
#[test]
declaration scope Test_W2CB13_Dos_Viviendas:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_W2CB13_Dos_Viviendas:
  # Art. 2.17.4.d), por debajo del límite: un titular de dos viviendas entra en la deducción y sus
  # dos inmuebles en plena propiedad aportan 500 euros cada uno, 1.000,00.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 };
       Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 }]
  assertion result.vacant_dwelling_rental_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2CB13_Tres_Viviendas:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_W2CB13_Tres_Viviendas:
  # Art. 2.17.4.d), el umbral exacto: «un máximo de tres viviendas» admite las tres, y la deducción
  # es de 500 euros por cada una, 1.500,00 en total, sin tope agregado (decisión 2 del módulo).
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 };
       Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 };
       Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 }]
  assertion result.vacant_dwelling_rental_deduction = $1,500.00
```

## Art. 2.17.3. Prorrateo por el porcentaje de participación

```catala
#[test]
declaration scope Test_W2CB13_Prorrateo_Mitad:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_W2CB13_Prorrateo_Mitad:
  # Art. 2.17.3: «El importe de la deducción se prorrateará en función del porcentaje de
  # participación en la propiedad del inmueble». Con el 50 por 100, 500 euros por 0,5 son 250,00.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.5 }]
  assertion result.vacant_dwelling_rental_deduction = $250.00
```
```catala
#[test]
declaration scope Test_W2CB13_Prorrateo_Treinta_Por_Ciento:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_W2CB13_Prorrateo_Treinta_Por_Ciento:
  # Art. 2.17.3, con un porcentaje que no es la mitad: 500 euros por 0,3 son 150,00. El apartado 1
  # nombra por igual al propietario y al usufructuario y el apartado 3 no los distingue (decisión 3).
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.3 }]
  assertion result.vacant_dwelling_rental_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CB13_Prorrateo_Varias_Viviendas:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_W2CB13_Prorrateo_Varias_Viviendas:
  # Art. 2.17.1 y 2.17.3: el prorrateo es por inmueble y los importes se suman: 500,00 en plena
  # propiedad, 250,00 al 50 por 100 y 125,00 al 25 por 100 son 875,00.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 };
       Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.5 };
       Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.25 }]
  assertion result.vacant_dwelling_rental_deduction = $875.00
```
```catala
#[test]
declaration scope Test_W2CB13_Prorrateo_Cero:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_W2CB13_Prorrateo_Cero:
  # Art. 2.17.3 y ADR 003 §4.1: una participación nula es el suelo de la deducción en `$0` —la
  # frontera inferior se prueba en `$0`—, así que el inmueble aporta 0,00.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.0 }]
  assertion result.vacant_dwelling_rental_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB13_Prorrateo_Un_Centimo:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_W2CB13_Prorrateo_Un_Centimo:
  # Art. 2.17.3 y ADR 003 §4.1: la misma frontera inferior de la deducción un céntimo por encima del
  # suelo. Una participación de 0,00002 sobre 500 euros son 0,01 euros, el primer importe positivo
  # que puede publicar la deducción.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.00002 }]
  assertion result.vacant_dwelling_rental_deduction = $0.01
```
```catala
#[test]
declaration scope Test_W2CB13_Prorrateo_Por_Encima_De_Uno:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_W2CB13_Prorrateo_Por_Encima_De_Uno:
  # Art. 2.17.3 y ADR 003 §3.e.2: una fracción de 1,5 es un dato fuera de dominio que se acota en 1,
  # de modo que el inmueble aporta la cuantía íntegra de 500,00 y no 750,00.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.5 }]
  assertion result.vacant_dwelling_rental_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2CB13_Prorrateo_Negativo:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_W2CB13_Prorrateo_Negativo:
  # Art. 2.17.3 y ADR 003 §4.1, clase `negative_money`: una participación negativa de −0,5 es un
  # dato fuera de dominio; la aritmética daría -$250.00 y el suelo en `$0` de cada sumando la lleva a
  # $0.00, para que la deducción no suba la cuota íntegra autonómica en lugar de bajarla.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: -0.5 }]
  assertion result.vacant_dwelling_rental_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB13_Prorrateo_Negativo_No_Resta_A_Los_Demas:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_W2CB13_Prorrateo_Negativo_No_Resta_A_Los_Demas:
  # Art. 2.17.3 y ADR 003 §4.1, clase `negative_money`: el suelo se aplica a cada sumando, así que
  # un inmueble con participación negativa no minora el importe del otro y la deducción es 500,00.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 1.0 };
       Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: -0.5 }]
  assertion result.vacant_dwelling_rental_deduction = $500.00
```

## Lista vacía y redondeo único

```catala
#[test]
declaration scope Test_W2CB13_Sin_Viviendas:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_W2CB13_Sin_Viviendas:
  # Art. 2.17.1 y ADR 003 §4.1, clase `empty_and_singleton_list`: sin inmuebles con derecho a la
  # deducción la suma vacía vale cero y la deducción es 0,00.
  definition result.qualifying_vacant_dwellings equals
      []
  assertion result.vacant_dwelling_rental_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB13_Redondeo_Unico_Tres_Viviendas:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_W2CB13_Redondeo_Unico_Tres_Viviendas:
  # ADR 003 §3.d.1 y decisión 4 del módulo, clase `empty_and_singleton_list` por el lado de tres
  # elementos: un tercio de 500 euros son 166,66665 en `decimal`, y la suma de los tres inmuebles
  # —499,99995— se convierte a `money` una sola vez y da 500,00. Redondear inmueble a inmueble daría
  # 166,67 × 3 = 500,01.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.3333333 };
       Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.3333333 };
       Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.3333333 }]
  assertion result.vacant_dwelling_rental_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2CB13_Redondeo_Unico_Un_Tercio:
  output result scope Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingRentalDeduction
scope Test_W2CB13_Redondeo_Unico_Un_Tercio:
  # ADR 003 §3.d.1: una sola vivienda con un tercio de participación aporta 166,66665, que la única
  # conversión de la cadena a `money` redondea al céntimo más próximo, 166,67.
  definition result.qualifying_vacant_dwellings equals
      [Cantabria_vacant_dwelling_deduction.CantabriaVacantDwellingLease { -- ownership_share: 0.3333333 }]
  assertion result.vacant_dwelling_rental_deduction = $166.67
```
