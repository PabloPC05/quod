> Module Galicia_isd_multiplier_coefficient
> Using Isd_state_tariff_and_tax

# W5-ISD-GA-06 — Coeficiente multiplicador gallego del patrimonio preexistente y cuota tributaria de la donación

Texto literal copiado sin modificar de `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (Decreto
Legislativo 1/2011, de 28 de julio, texto consolidado fijado en `sources/MANIFEST.json`, commit
`0cf377100bb14930bea220ecc7128940ffb15f5a`), de `sources/isd_29_1987/2026/BOE-A-1987-28141.md` (Ley
29/1987, de 18 de diciembre, commit `ecc4d995586c21893790b4a1b83594d88cdb9b58`) y de
`sources/aux/2026/BOE-A-2009-20375.md` (Ley 22/2009, de 18 de diciembre, commit
`52f471acaaa29b4edb7a2f2d197186acfdeebf6e`). Ninguno de los preceptos que este módulo transcribe
—los artículos 6.Dos, 10 y 11 del texto gallego y los artículos 22.2 del ISD y 48 de la Ley
22/2009— figura entre los que `sources/README.md` declara con reforma de efectos 1 de enero de 2027,
así que la redacción fijada en `2026/` es la vigente durante el ejercicio 2026.

Dos *scope* reparten el art. 10. `GaliciaIsdMultiplierCoefficient` elige de la tabla el coeficiente
multiplicador que corresponde al grupo de parentesco y al patrimonio preexistente.
`GaliciaIsdDonationTaxLiability` lo aplica a la cuota íntegra, que llega calculada del módulo de la
tarifa autonómica (`Galicia_isd_tariff`, `W5-ISD-GA-05`), y publica la cuota tributaria, que es el
punto único de salida de la capa gallega de la donación. La interfaz es la spec congelada por el
Planner; el cuerpo solo añade la tabla del art. 10 y el producto que la aplica.

## 1. Texto literal del BOE

### Artículo 10. Cuota tributaria. (Decreto Legislativo 1/2011, de Galicia)

###### Artículo 10. Cuota tributaria.

La cuota tributaria por el impuesto sobre sucesiones y donaciones se obtendrá aplicando a la cuota íntegra el coeficiente multiplicador que corresponda de los que se indican a continuación, establecidos en función del patrimonio preexistente del contribuyente y del grupo, según el grado de parentesco señalado en el artículo 6.dos del presente texto refundido:

|  |  |  |  |
| --- | --- | --- | --- |
| Patrimonio preexistente – Euros | I y II | III | IV |
| De 0 a 402.678,11 | 1 | 1,5882 | 2 |
| De más de 402.678,11 a 2.007.380,43 | 1 | 1,6676 | 2,1 |
| De más de 2.007.380,43 a 4.020.770,98 | 1 | 1,7471 | 2,2 |
| Más de 4.020.770,98 | 1 | 1,9059 | 2,4 |

### Artículo 11. Deducciones en la cuota tributaria. (Decreto Legislativo 1/2011, de Galicia)

###### Artículo 11. Deducciones en la cuota tributaria.

En las adquisiciones mortis causa por sujetos pasivos incluidos en el Grupo I del artículo 6.Dos del presente texto refundido, incluidas las cantidades percibidas por las personas beneficiarias de seguros sobre la vida, se practicará una deducción del 99 % del importe de la cuota.

### Artículo 6. Dos. Reducción por parentesco. (Decreto Legislativo 1/2011, de Galicia)

Dos. Reducción por parentesco.

En las adquisiciones por causa de muerte, incluidas las de los beneficiarios de pólizas de seguros de vida, por razón de parentesco con el causante, se aplicará la reducción que corresponda de las incluidas en los siguientes grupos:

a) Grupo I: adquisiciones por descendientes y adoptados menores de 21 años, 1.000.000 de euros, más 100.000 euros por cada año menos de 21 que tenga el causahabiente, con límite de 1.500.000 euros.

b) Grupo II: adquisiciones por descendientes y adoptados de 21 años o más, cónyuges, ascendientes y adoptantes, 1.000.000 euros.

c) Grupo III: adquisiciones por colaterales de segundo y tercero grado y ascendientes y descendientes por afinidad: 25.000 euros.

d) Grupo IV: en las adquisiciones por colaterales de cuarto grado, grados más distantes y extraños, no habrá lugar a reducción.

### Artículo 48.1 de la Ley 22/2009, de 18 de diciembre, de financiación de las Comunidades Autónomas

b) Tarifa del impuesto.

c) Cuantías y coeficientes del patrimonio preexistente.

d) Deducciones y bonificaciones de la cuota.

Las deducciones y bonificaciones aprobadas por las Comunidades Autónomas resultarán, en todo caso, compatibles con las deducciones y bonificaciones establecidas en la normativa estatal reguladora del impuesto y no podrán suponer una modificación de las mismas. Estas deducciones y bonificaciones autonómicas se aplicarán con posterioridad a las reguladas por la normativa del Estado.

### Artículo 22.2 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones

2\. Si la Comunidad Autónoma no hubiese aprobado el coeficiente o la cuantía de los tramos a que se refiere el apartado anterior, o no resultase aplicable a los sujetos pasivos la normativa propia de la Comunidad, se aplicará el que corresponda de los que se indican a continuación, establecidos en función del patrimonio preexistente del contribuyente y del grupo, según el grado de parentesco, señalado en el artículo 20:

|  |  |  |  |
| --- | --- | --- | --- |
| Patrimonio preexistente – Euros | Grupos del artículo 20 | Grupos del artículo 20 | Grupos del artículo 20 |
| Patrimonio preexistente – Euros | I y II | III | IV |
| De 0 a 402.678,11 .......................................... | 1,0000 | 1,5882 | 2,0000 |
| De más de 402.678,11 a 2.007.380,43...... | 1,0500 | 1,6676 | 2,1000 |
| De más de 2.007.380,43 a 4.020.770,98... | 1,1000 | 1,7471 | 2,2000 |
| Más de 4.020.770,98...................................... | 1,2000 | 1,9059 | 2,4000 |

## 2. Qué calcula el módulo

La tabla del art. 10 es de doble entrada: cuatro tramos de patrimonio preexistente —de `$0` a
`$402,678.11`, hasta `$2,007,380.43`, hasta `$4,020,770.98` y el resto— y tres columnas de
coeficiente, la de los grupos I y II, la del III y la del IV. El coeficiente se lee con dos datos
que el llamador acredita: el grupo de parentesco del art. 6.Dos y el patrimonio preexistente ya
valorado conforme al Impuesto sobre el Patrimonio, que es el mismo dato que consume el art. 22.3 del
ISD y que no se recalcula aquí (`ADR 003` §4.2). Los grupos del art. 6.Dos gallego son los mismos
cuatro del art. 20.2 de la Ley 29/1987 —solo cambian las cuantías de la reducción, que en la donación
no se aplican—, así que el módulo reutiliza la enumeración
`Isd_state_tariff_and_tax.IsdRelationshipGroup` en vez de declarar otra paralela (`ADR 012` §8).

### 2.1 Los grupos I y II mantienen el coeficiente 1 en los cuatro tramos

La tabla estatal del art. 22.2 de la Ley 29/1987 sube el coeficiente de esos dos grupos de `1,0000` a
`1,2000` conforme crece el patrimonio preexistente; la gallega repite `1` en los cuatro tramos. La
consecuencia es directa: en los grupos I y II la cuota tributaria coincide con la cuota íntegra. No
es un atajo del módulo sino una igualdad que los tests fijan punto a punto, tramo a tramo. El
coeficiente se escribe `1.0000` porque la tabla lo publica con cuatro decimales y el módulo no
redondea el tipo (`ADR 003` §3.e.3).

En las columnas III y IV la tabla gallega coincide coeficiente a coeficiente con la estatal: los
mismos `1,5882`, `1,6676`, `1,7471` y `1,9059`, y los mismos `2,0000`, `2,1000`, `2,2000` y `2,4000`,
sobre los mismos tres límites de patrimonio preexistente. La diferencia entre las dos normas está,
pues, solo en los grupos I y II.

### 2.2 El límite del tramo pertenece al tramo inferior

El texto reparte los tramos con «De 0 a 402.678,11» y «De más de 402.678,11 a 2.007.380,43»: el
patrimonio exactamente igual al límite se queda en el tramo de abajo (`ADR 003` §1.2). Por eso los
tres límites de la tabla —`$402,678.11`, `$2,007,380.43` y `$4,020,770.98`— se comparan con `<=` y se
prueban en `$u - 0.01`, `$u` y `$u + 0.01`. El primer tramo no tiene suelo: un patrimonio preexistente
negativo es un dato fuera de dominio del llamador (`ADR 003` §4.4) que cae en ese primer tramo porque
es menor que su límite superior, y el módulo no lo corrige.

### 2.3 La regla de reducción del exceso del art. 22.2 estatal no se traslada

El párrafo segundo del art. 22.2 de la Ley 29/1987 reduce la cuota cuando el salto de coeficiente
supera la diferencia entre el patrimonio preexistente y el techo del tramo inferior. El art. 10
gallego no contiene esa cláusula: publica la tabla y nada más. El módulo no la importa (`ADR 012`
§9), de modo que la cuota tributaria es el producto del coeficiente por la cuota íntegra, sin
reducción alguna. En los grupos I y II la cuestión no llega a plantearse porque el coeficiente no
cambia de tramo; en el III y el IV el salto existe y la cuota sube con él, que es lo que el texto
fijado manda.

### 2.4 La competencia autonómica y la cuota que queda fuera del módulo

La Ley 22/2009 atribuye a las Comunidades Autónomas las «Cuantías y coeficientes del patrimonio
preexistente» (art. 48.1.c) y ordena que sus deducciones y bonificaciones se apliquen con
posterioridad a las del Estado (art. 48.1.d). La tabla gallega sustituye en la donación a la estatal
del art. 22.2. La deducción del 99 % del art. 11 del texto gallego, que sí opera sobre la cuota,
alcanza solo a las adquisiciones mortis causa del Grupo I: en el texto fijado no hay ninguna
deducción ni bonificación de cuota aplicable a la donación, y el módulo no inventa ninguna (`ADR 012`
§8).

## 3. Redondeo y aritmética

1. El coeficiente es un `decimal` que la tabla publica con cuatro decimales (`1,0000` a `2,4000`); no
   se redondea y no se convierte a `money` (`ADR 003` §3.e.2 y §3.e.3).
2. La cuota tributaria es un solo producto `gross_tax * multiplier_coefficient`, de modo que hay una
   única conversión a importe y un solo redondeo al céntimo (`ADR 003` §3.c.1 y §3.d). El módulo no
   declara ningún `internal` de tipo `money` entre dos operaciones.
3. No se acota a `$0` la cuota tributaria: el art. 10 no contiene ninguna cláusula de no negatividad
   y el importe de la deuda es una de las magnitudes que `ADR 012` §11.3 deja sin recorte (`ADR 003`
   §4.1). Un patrimonio preexistente negativo cae en el primer tramo, y una cuota íntegra negativa
   —dato fuera de dominio del llamador— conserva su signo en el producto.

## 4. Fuera de alcance

- La base liquidable y la cuota íntegra: las calcula el módulo de la tarifa autonómica
  (`Galicia_isd_tariff`, `W5-ISD-GA-05`) y este los recibe como entradas.
- La valoración del patrimonio preexistente (art. 22.3 de la Ley 29/1987 y Ley 19/1991 del Impuesto
  sobre el Patrimonio): entra como hecho acreditado del llamador con su contrato al lado del `input`.
- La deducción del 99 % del art. 11: opera sobre la cuota de las adquisiciones mortis causa del
  Grupo I, no sobre la donación.
- La regla de reducción del exceso del art. 22.2 de la Ley 29/1987, que el texto gallego no recoge.
- Los aspectos de gestión y liquidación del art. 48.2 de la Ley 22/2009.

## 5. Implementación

La interfaz es la `catala-metadata` congelada por el Planner, completa y sin cambios (huella
`e7b8e7c37461d0003e969282795591c41dea8e74560adfe56c15ee69933934d0`). El bloque `catala` solo la
implementa.

```catala-metadata
# Art. 10 del Decreto Legislativo 1/2011 (Galicia): coeficiente multiplicador autonómico y
# cuota tributaria de la donación. La tabla gallega mantiene el coeficiente 1 en los grupos I y
# II, de modo que la cuota tributaria coincide con la íntegra en esos grupos.
declaration scope GaliciaIsdMultiplierCoefficient:
  # Art. 10: «establecidos en función del patrimonio preexistente del contribuyente y del grupo,
  # según el grado de parentesco señalado en el artículo 6.dos de este texto refundido».
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input preexisting_wealth content money
  internal applicable_coefficient content decimal
  output multiplier_coefficient content decimal

declaration scope GaliciaIsdDonationTaxLiability:
  # Art. 10: «La cuota tributaria por el impuesto sobre sucesiones y donaciones se obtendrá
  # aplicando a la cuota íntegra el coeficiente multiplicador que corresponda». La cuota íntegra
  # llega del módulo de la tarifa autonómica (`W5-ISD-GA-05`).
  input gross_tax content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input preexisting_wealth content money
  coefficient_scope scope GaliciaIsdMultiplierCoefficient
  output multiplier_coefficient content decimal
  output tax_liability content money
```

```catala
scope GaliciaIsdMultiplierCoefficient:
  # Art. 10: «establecidos en función del patrimonio preexistente del contribuyente y del grupo,
  # según el grado de parentesco señalado en el artículo 6.dos». La tabla tiene cuatro tramos de
  # patrimonio preexistente y tres columnas de coeficiente. El importe exactamente igual a un
  # límite se queda en el tramo inferior, porque el siguiente empieza con «De más de» (ADR 003
  # §1.2); el último tramo («Más de 4.020.770,98») no tiene techo.
  definition applicable_coefficient equals
    match relationship_group with pattern
    # Grupos I y II: el texto publica `1` en los cuatro tramos, así que la cuota tributaria
    # coincide con la íntegra en estos dos grupos.
    -- GroupI: 1.0000
    -- GroupII: 1.0000
    # Grupo III: 1,5882 hasta 402.678,11; 1,6676 hasta 2.007.380,43; 1,7471 hasta 4.020.770,98;
    # 1,9059 en adelante.
    -- GroupIII: (if preexisting_wealth <= $402,678.11 then 1.5882
                  else if preexisting_wealth <= $2,007,380.43 then 1.6676
                  else if preexisting_wealth <= $4,020,770.98 then 1.7471
                  else 1.9059)
    # Grupo IV: 2 hasta 402.678,11; 2,1 hasta 2.007.380,43; 2,2 hasta 4.020.770,98; 2,4 en
    # adelante.
    -- GroupIV: (if preexisting_wealth <= $402,678.11 then 2.0000
                 else if preexisting_wealth <= $2,007,380.43 then 2.1000
                 else if preexisting_wealth <= $4,020,770.98 then 2.2000
                 else 2.4000)

  # Art. 10: el coeficiente es el de la tabla. No se redondea ni se acota: es un tipo de cuatro
  # decimales (ADR 003 §3.e.3).
  definition multiplier_coefficient equals applicable_coefficient

scope GaliciaIsdDonationTaxLiability:
  # Art. 10: el coeficiente se lee con el mismo grupo y el mismo patrimonio preexistente que la
  # cuota tributaria, sin recalcular ninguno de los dos.
  definition coefficient_scope.relationship_group equals relationship_group
  definition coefficient_scope.preexisting_wealth equals preexisting_wealth

  # Art. 10: el coeficiente que corresponda según la tabla, publicado también en el scope de
  # cierre para que el llamador pueda contrastarlo con la cuota.
  definition multiplier_coefficient equals coefficient_scope.multiplier_coefficient

  # Art. 10: «La cuota tributaria [...] se obtendrá aplicando a la cuota íntegra el coeficiente
  # multiplicador que corresponda». Un solo producto sobre `money` con el tipo en `decimal`: un
  # único redondeo al céntimo (ADR 003 §3.c.1 y §3.d) y sin el suelo en `$0` que el art. 10 no
  # declara (ADR 012 §11.3).
  definition tax_liability equals gross_tax * multiplier_coefficient
```

## 6. Fronteras probadas

Las fronteras del texto son los tres límites de la tabla del art. 10 —`$402,678.11`,
`$2,007,380.43` y `$4,020,770.98`— y el suelo `$0`. Cada límite `u` se prueba en `u - $0.01`, `u` y
`u + $0.01`, y el suelo en `$0` y `$0.01`, en las dos columnas que cambian de coeficiente (III y IV);
en `u = $0` no se evalúa `u - $0.01` porque el punto inferior sería un importe negativo, que no es un
patrimonio preexistente. La columna de los grupos I y II se prueba en los cuatro tramos, porque su
coeficiente constante es una afirmación del texto que hay que fijar. Los importes esperados están
calculados a mano desde la tabla del BOE en `src/ccaa/tests/test_galicia_isd_multiplier_coefficient.catala_en.md`.
