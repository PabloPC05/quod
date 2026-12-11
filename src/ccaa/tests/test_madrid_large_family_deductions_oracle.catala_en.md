> Using Madrid_large_family_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-M-14 Deducción por la obtención de la condición de familia numerosa y para familias con dos o más descendientes e ingresos reducidos (arts. 13 bis y 14)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado
de la Comunidad de Madrid (`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, norma
`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`), artículos 13 bis y 14, y
contrastado con el Manual práctico de Renta 2025 de la AEAT (ADR 004 §6). No se ha leído ni
ejecutado el módulo del Coder ni sus tests: si algún caso falla, el hallazgo es que la
implementación (o la `catala-metadata` congelada) no reproduce el BOE, y se escala con el cierre
JSON.

## Texto de partida (cita literal)

- Art. 13 bis.1: «Los contribuyentes que obtengan la condición de titulares de una familia numerosa
  de categoría general podrán deducir el 50 por ciento de la cuota íntegra autonómica, con el límite
  de 6.186 euros en tributación individual y de 12.372 euros en tributación conjunta. La deducción
  será del 100 por ciento de la cuota íntegra, con el límite de 12.372 euros en tributación
  individual y de 24.744 euros en tributación conjunta, para los que obtengan la condición de
  titulares de una familia numerosa de categoría especial.»
- Art. 13 bis.1, párrafo segundo: «A tal efecto, se considerará que se obtiene la condición de
  titular de una familia numerosa cuando tenga efectos el reconocimiento de dicha condición de
  acuerdo con la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas.»
- Art. 13 bis.2: «La deducción establecida en este artículo podrá aplicarse en el período
  impositivo en que surta efectos el reconocimiento de la condición de familia numerosa de
  categoría general o especial y en los dos siguientes.»
- Art. 14, párrafo primero: «Los contribuyentes que tengan dos o más descendientes que generen a su
  favor el derecho a la aplicación del correspondiente mínimo establecido por la normativa
  reguladora del impuesto y cuya suma de bases imponibles no sea superior a 24.744 euros podrán
  aplicar una deducción del 10 por 100 del importe resultante de minorar la cuota íntegra
  autonómica en el resto de deducciones autonómicas aplicables en la Comunidad de Madrid y la parte
  de deducciones estatales que se apliquen sobre dicha cuota íntegra autonómica.»
- Art. 14, párrafo segundo: «Para calcular la suma de bases imponibles se adicionarán las
  siguientes: a) Las de los contribuyentes que tengan derecho, por los mismos descendientes, a la
  aplicación del mínimo correspondiente tanto si declaran individual como conjuntamente. b) Las de
  los propios descendientes que dan derecho al citado mínimo. A estos efectos, para cada
  contribuyente, se considerará como base imponible a la suma de la base imponible general y del
  ahorro.»
- Art. 18.2 (límite de renta que acompaña al art. 13 bis): «Solo tendrán derecho a la aplicación de
  las deducciones establecidas en los artículos 10, 10 bis, 10 ter, 11, 11 bis, 13, y 13 bis
  aquellos contribuyentes cuya base imponible, entendiendo como tal la suma de la base imponible
  general y la del ahorro, junto con la correspondiente al resto de miembros de su unidad familiar,
  no supere la cantidad en euros resultante de multiplicar por 30.930 el número de miembros de
  dicha unidad familiar.»
- Art. 17 bis.3, párrafo primero (prelación de la deducción por nuevos contribuyentes): «En caso de
  concurrir con otras deducciones autonómicas, esta deducción se aplicará con posterioridad al
  resto de deducciones a las que tenga derecho el contribuyente.»
- Art. 1 (escala autonómica), tabla del BOE, cuyas dos primeras columnas se usan en §5:

  | Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto Base Liquidable – Hasta euros | Tipo aplicable – Porcentaje |
  | --- | --- | --- | --- |
  | 0 | 0 | 13.362,22 | 8,50 |
  | 13.362,22 | 1.135,79 | 5.642,41 | 10,70 |
  | 19.004,63 | 1.739,53 | 16.421,05 | 12,80 |
  | 35.425,68 | 3.841,42 | 21.894,72 | 17,40 |
  | 57.320,40 | 7.651,10 | en adelante | 20,50 |

## Cuentas a mano (regla única de cálculo)

Los dos scopes reciben la cuota íntegra autonómica ya calculada; este ticket no contiene escala.
Lo que sí contiene son tres topes en euros y tres porcentajes, y una sola regla de redondeo: la
cadena se arrastra en `decimal` exacto y se convierte a `money` una sola vez, al céntimo más próximo
y la mitad al alza (ADR 003 §3.d.1 y §3.d.4, ADR 004 §7). En este ticket la cadena tiene **un solo
factor** en cada scope, así que no hay doble redondeo posible; los casos de céntimo discriminan el
criterio de **redondeo frente a truncamiento** y la **mitad exacta**.

| Concepto | Operación | `decimal` exacto | `money` |
| :--- | :--- | ---: | ---: |
| Art. 13 bis, general | 50 % × cuota | cuota ÷ 2 | — |
| Art. 13 bis, especial | 100 % × cuota | cuota | — |
| Art. 14 | 10 % × (cuota − resto autonómicas − estatales) | (cuota − resto) ÷ 10 | — |
| Tope general individual | — | 6.186,00 | $6,186.00 |
| Tope general conjunta | — | 12.372,00 | $12,372.00 |
| Tope especial individual | — | 12.372,00 | $12,372.00 |
| Tope especial conjunta | — | 24.744,00 | $24,744.00 |
| Puerta art. 14 | suma de bases imponibles | 24.744,00 | $24,744.00 |
| Porcentaje art. 13 bis general | «50 por ciento» | 0,5 | — |
| Porcentaje art. 13 bis especial | «100 por ciento» | 1,0 | — |
| Porcentaje art. 14 | «10 por 100» | 0,1 | — |

**Particularidad del 50 %:** la cuota es siempre un número entero de céntimos, de modo que su mitad
es un número entero de céntimos (cuota de céntimos pares) o exactamente medio céntimo (cuota de
céntimos impares). No hay ninguna fracción de céntimo distinta de la mitad, así que en la categoría
general **toda cuota con céntimo impar ejerce la regla de la mitad al alza** y toda cuota con céntimo
par es exacta. Por eso los casos con céntimo impar son los que discriminan: 12.371,99 → 6.185,995 →
$6,186.00 y no $6,185.99; 3,99 → 1,995 → $2.00 y no $1.99; 1.135,79 → 567,895 → $567.90 y no
$567.89; 1.739,53 → 869,765 → $869.77 y no $869.76.

**Particularidad del 10 %:** el producto deja siempre un tercer decimal, que puede ser 0, 5 o
cualquier otra cifra. Los tres puntos de la frontera del redondeo están en §13 (10.000,04 → 1.000,004
→ $1,000.00; 10.000,05 → 1.000,005 → $1,000.01; 10.000,06 → 1.000,006 → $1,000.01).

## Cómo se prueban los cuatro puntos (0, u−0,01, u, u+0,01) de un tope

`u` es un **tope de salida**, no un umbral de entrada: el art. 13 bis no condiciona nada a que un
importe de entrada supere o no 6.186 euros, sino que recorta la deducción al llegar ahí. Por eso:

- los cuatro puntos se recorren sobre la **magnitud de entrada que determina la deducción** (la
  cuota íntegra), eligiendo la cuota que produce exactamente `u−0,01`, `u` y `u+0,01` de deducción
  antes del tope;
- `u−0,01` y `u` son observables en el `output` de la propia combinación (12.371,98 → $6,185.99 y
  12.372,00 → $6,186.00, por debajo o en el tope);
- `u+0,01` del tope **no puede aparecer nunca como salida de esa combinación** —es justo lo que el
  tope recorta— y se observa en la combinación cuya cuota de tope es más holgada: $6,186.01 es la
  salida de la categoría general en **tributación conjunta** con cuota 12.372,02 (tope 12.372,00),
  y $12,372.01 la de la categoría **especial en conjunta** con cuota 12.372,01 (tope 24.744,00);
- `0` se prueba en la cuota cero y en el céntimo (`$0.00` y `$0.01`), y el punto por debajo de cero
  en los casos negativos de §9 y §14 (ADR 003 §4.1).

## 1. Art. 13 bis — categoría general, tributación individual (tope $6,186.00)

| Cuota íntegra | 50 % exacto | Regla aplicada | Esperado |
| ---: | ---: | :--- | ---: |
| 0,00 | 0 | cero × porcentaje | $0.00 |
| 0,01 | 0,005 | mitad al alza | $0.01 |
| 3,99 | 1,995 | mitad al alza | $2.00 |
| 1.000,00 | 500,00 | exacto | $500.00 |
| 12.371,98 | 6.185,99 | exacto, bajo el tope | $6,185.99 |
| 12.371,99 | 6.185,995 | mitad al alza, llega al tope | $6,186.00 |
| 12.372,00 | 6.186,00 | exacto, igual al tope | $6,186.00 |
| 12.372,02 | 6.186,01 | el tope recorta 0,01 | $6,186.00 |
| 18.000,00 | 9.000,00 | el tope recorta 2.814,00 | $6,186.00 |
| 20.000,00 | 10.000,00 | el tope recorta 3.814,00 | $6,186.00 |

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Individual_Zero_Gross_Tax:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Individual_Zero_Gross_Tax:
  # Punto 0: 50 % de una cuota nula es cero, y el suelo en $0 (ADR 003 §4.1) lo deja en cero.
  definition result.regional_gross_tax equals $0.00
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Individual_One_Cent:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Individual_One_Cent:
  # El céntimo inferior útil: 50 % de 0,01 = 0,005, mitad exacta al alza → $0.01 (truncar daría $0.00).
  definition result.regional_gross_tax equals $0.01
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Individual_Half_Cent_Odd_Cents:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Individual_Half_Cent_Odd_Cents:
  # Cuota de céntimo impar: 50 % de 3,99 = 1,995, mitad exacta al alza → $2.00 (truncar daría $1.99).
  definition result.regional_gross_tax equals $3.99
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $2.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Individual_Thousand:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Individual_Thousand:
  # 50 % de 1.000,00 = 500,00, muy por debajo del tope individual de 6.186,00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Individual_Cap_Minus_One_Cent:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Individual_Cap_Minus_One_Cent:
  # u−0,01 del tope: 50 % de 12.371,98 = 6.185,99, justo un céntimo por debajo del tope y sin recorte.
  definition result.regional_gross_tax equals $12,371.98
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $6,185.99
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Individual_Half_Cent_At_Cap:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Individual_Half_Cent_At_Cap:
  # 50 % de 12.371,99 = 6.185,995: la mitad al alza lleva la deducción al tope exacto, 6.186,00.
  # Discrimina redondeo (6.186,00) frente a truncamiento (6.185,99).
  definition result.regional_gross_tax equals $12,371.99
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $6,186.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Individual_Cap_Exact:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Individual_Cap_Exact:
  # u del tope: 50 % de 12.372,00 = 6.186,00, exactamente el límite del art. 13 bis.1.
  definition result.regional_gross_tax equals $12,372.00
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $6,186.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Individual_Cap_Plus_One_Cent:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Individual_Cap_Plus_One_Cent:
  # u+0,01 del tope: 50 % de 12.372,02 = 6.186,01 y «con el límite de 6.186 euros» lo recorta a
  # 6.186,00. El céntimo que sobra no se aplica nunca.
  definition result.regional_gross_tax equals $12,372.02
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $6,186.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Individual_Cap_Clips_Nine_Thousand:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Individual_Cap_Clips_Nine_Thousand:
  # 50 % de 18.000,00 = 9.000,00; el tope individual de 6.186,00 recorta 2.814,00.
  definition result.regional_gross_tax equals $18,000.00
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $6,186.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Individual_Cap_Clips_Ten_Thousand:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Individual_Cap_Clips_Ten_Thousand:
  # 50 % de 20.000,00 = 10.000,00; el tope individual recorta 3.814,00. La misma cuota en conjunta
  # da 10.000,00 y en especial individual 12.372,00 (§6): el tope depende de categoría y modalidad.
  definition result.regional_gross_tax equals $20,000.00
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $6,186.00
```

## 2. Art. 13 bis — categoría general, tributación conjunta (tope $12,372.00)

| Cuota íntegra | 50 % exacto | Regla aplicada | Esperado |
| ---: | ---: | :--- | ---: |
| 0,00 | 0 | cero | $0.00 |
| 10.000,00 | 5.000,00 | exacto | $5,000.00 |
| 12.371,98 | 6.185,99 | exacto | $6,185.99 |
| 12.372,00 | 6.186,00 | exacto | $6,186.00 |
| 12.372,02 | 6.186,01 | exacto, bajo el tope conjunto | $6,186.01 |
| 24.743,98 | 12.371,99 | exacto, bajo el tope | $12,371.99 |
| 24.744,00 | 12.372,00 | exacto, igual al tope | $12,372.00 |
| 24.744,02 | 12.372,01 | el tope recorta 0,01 | $12,372.00 |
| 40.000,00 | 20.000,00 | el tope recorta 7.628,00 | $12,372.00 |
| 18.000,00 | 9.000,00 | exacto, la conjunta admite 12.372 | $9,000.00 |

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Joint_Zero_Gross_Tax:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Joint_Zero_Gross_Tax:
  # Punto 0 con el tope conjunto: cero de cuota, cero de deducción.
  definition result.regional_gross_tax equals $0.00
  definition result.large_family_category equals General
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Joint_Ten_Thousand:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Joint_Ten_Thousand:
  # 50 % de 10.000,00 = 5.000,00. Con la misma cuota en individual serían 5.000,00 también: la
  # frontera entre los dos topes está más arriba (véase el caso de 18.000,00).
  definition result.regional_gross_tax equals $10,000.00
  definition result.large_family_category equals General
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Joint_Six_Thousand_Cap_Minus_One_Cent:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Joint_Six_Thousand_Cap_Minus_One_Cent:
  # El tope individual de 6.186,00 menos un céntimo se alcanza en la categoría general, pero con
  # modalidad conjunta ese importe está holgadamente por debajo del tope de 12.372,00.
  definition result.regional_gross_tax equals $12,371.98
  definition result.large_family_category equals General
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $6,185.99
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Joint_Six_Thousand_Cap_Exact:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Joint_Six_Thousand_Cap_Exact:
  # 50 % de 12.372,00 = 6.186,00: el tope individual no actúa en conjunta.
  definition result.regional_gross_tax equals $12,372.00
  definition result.large_family_category equals General
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $6,186.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Joint_Six_Thousand_Cap_Plus_One_Cent:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Joint_Six_Thousand_Cap_Plus_One_Cent:
  # u+0,01 del tope individual (6.186,01) es una salida legítima en conjunta: 50 % de 12.372,02 =
  # 6.186,01, por debajo del tope conjunto de 12.372,00. Aquí se observa el céntimo que en
  # individual recortaba el tope.
  definition result.regional_gross_tax equals $12,372.02
  definition result.large_family_category equals General
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $6,186.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Joint_Cap_Minus_One_Cent:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Joint_Cap_Minus_One_Cent:
  # u−0,01 del tope conjunto: 50 % de 24.743,98 = 12.371,99, sin recorte.
  definition result.regional_gross_tax equals $24,743.98
  definition result.large_family_category equals General
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $12,371.99
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Joint_Cap_Exact:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Joint_Cap_Exact:
  # u del tope conjunto: 50 % de 24.744,00 = 12.372,00, exactamente «el límite de 12.372 euros en
  # tributación conjunta».
  definition result.regional_gross_tax equals $24,744.00
  definition result.large_family_category equals General
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $12,372.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Joint_Cap_Plus_One_Cent:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Joint_Cap_Plus_One_Cent:
  # u+0,01 del tope conjunto: 50 % de 24.744,02 = 12.372,01 y el tope lo recorta a 12.372,00.
  definition result.regional_gross_tax equals $24,744.02
  definition result.large_family_category equals General
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $12,372.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Joint_Cap_Clips_Forty_Thousand:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Joint_Cap_Clips_Forty_Thousand:
  # 50 % de 40.000,00 = 20.000,00; el tope conjunto recorta 7.628,00.
  definition result.regional_gross_tax equals $40,000.00
  definition result.large_family_category equals General
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $12,372.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Joint_Beats_Individual_Cap:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Joint_Beats_Individual_Cap:
  # Misma cuota (18.000,00) y misma categoría que el caso individual de §1: 50 % = 9.000,00, que
  # la conjunta admite entera y la individual recortaba a 6.186,00. Discrimina filing_mode.
  definition result.regional_gross_tax equals $18,000.00
  definition result.large_family_category equals General
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $9,000.00
```

## 3. Art. 13 bis — categoría especial, tributación individual (tope $12,372.00)

| Cuota íntegra | 100 % exacto | Regla aplicada | Esperado |
| ---: | ---: | :--- | ---: |
| 0,00 | 0 | cero | $0.00 |
| 0,01 | 0,01 | exacto | $0.01 |
| 1.000,00 | 1.000,00 | exacto | $1,000.00 |
| 5.000,00 | 5.000,00 | exacto (la general daría 2.500,00) | $5,000.00 |
| 12.371,99 | 12.371,99 | exacto, bajo el tope | $12,371.99 |
| 12.372,00 | 12.372,00 | exacto, igual al tope | $12,372.00 |
| 12.372,01 | 12.372,01 | el tope recorta 0,01 | $12,372.00 |
| 18.000,00 | 18.000,00 | el tope recorta 5.628,00 | $12,372.00 |
| 30.000,00 | 30.000,00 | el tope recorta 17.628,00 | $12,372.00 |

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Special_Individual_Zero_Gross_Tax:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Special_Individual_Zero_Gross_Tax:
  # Punto 0 en la categoría especial: el 100 % de cero es cero.
  definition result.regional_gross_tax equals $0.00
  definition result.large_family_category equals Special
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Special_Individual_One_Cent:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Special_Individual_One_Cent:
  # El 100 % no tiene fracción: un céntimo de cuota da un céntimo de deducción.
  definition result.regional_gross_tax equals $0.01
  definition result.large_family_category equals Special
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Special_Individual_Thousand_Full:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Special_Individual_Thousand_Full:
  # «La deducción será del 100 por ciento de la cuota íntegra»: 1.000,00 de cuota, 1.000,00 de
  # deducción, el doble de lo que daría la categoría general.
  definition result.regional_gross_tax equals $1,000.00
  definition result.large_family_category equals Special
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Special_Individual_Five_Thousand:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Special_Individual_Five_Thousand:
  # Misma cuota que el caso «general individual» de 5.000,00: la especial da el doble (5.000,00
  # frente a 2.500,00) y ambas quedan por debajo de sus topes. Discrimina la categoría.
  definition result.regional_gross_tax equals $5,000.00
  definition result.large_family_category equals Special
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Special_Individual_Cap_Minus_One_Cent:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Special_Individual_Cap_Minus_One_Cent:
  # u−0,01 del tope especial individual: 12.371,99, sin recorte.
  definition result.regional_gross_tax equals $12,371.99
  definition result.large_family_category equals Special
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $12,371.99
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Special_Individual_Cap_Exact:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Special_Individual_Cap_Exact:
  # u del tope especial individual: 12.372,00.
  definition result.regional_gross_tax equals $12,372.00
  definition result.large_family_category equals Special
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $12,372.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Special_Individual_Cap_Plus_One_Cent:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Special_Individual_Cap_Plus_One_Cent:
  # u+0,01 del tope especial individual: 12.372,01 de cuota, recortado a 12.372,00.
  definition result.regional_gross_tax equals $12,372.01
  definition result.large_family_category equals Special
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $12,372.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Special_Individual_Cap_Clips_Eighteen_Thousand:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Special_Individual_Cap_Clips_Eighteen_Thousand:
  # 100 % de 18.000,00 sin tope serían 18.000,00; el tope especial individual recorta 5.628,00.
  definition result.regional_gross_tax equals $18,000.00
  definition result.large_family_category equals Special
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $12,372.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Special_Individual_Cap_Clips_Thirty_Thousand:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Special_Individual_Cap_Clips_Thirty_Thousand:
  # 100 % de 30.000,00; el tope recorta 17.628,00. La misma cuota en conjunta no se recorta.
  definition result.regional_gross_tax equals $30,000.00
  definition result.large_family_category equals Special
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $12,372.00
```

## 4. Art. 13 bis — categoría especial, tributación conjunta (tope $24,744.00)

| Cuota íntegra | 100 % exacto | Regla aplicada | Esperado |
| ---: | ---: | :--- | ---: |
| 0,00 | 0 | cero | $0.00 |
| 18.000,00 | 18.000,00 | exacto, bajo el tope | $18,000.00 |
| 12.371,99 | 12.371,99 | exacto | $12,371.99 |
| 12.372,00 | 12.372,00 | exacto | $12,372.00 |
| 12.372,01 | 12.372,01 | exacto, bajo el tope conjunto | $12,372.01 |
| 24.743,99 | 24.743,99 | exacto, bajo el tope | $24,743.99 |
| 24.744,00 | 24.744,00 | exacto, igual al tope | $24,744.00 |
| 24.744,01 | 24.744,01 | el tope recorta 0,01 | $24,744.00 |
| 100.000,00 | 100.000,00 | el tope recorta 75.256,00 | $24,744.00 |
| 3.841,42 | 3.841,42 | exacto (columna del art. 1) | $3,841.42 |

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Special_Joint_Zero_Gross_Tax:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Special_Joint_Zero_Gross_Tax:
  # Punto 0 con el tope más alto de la norma (24.744,00).
  definition result.regional_gross_tax equals $0.00
  definition result.large_family_category equals Special
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Special_Joint_Manual_Example_Eighteen_Thousand:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Special_Joint_Manual_Example_Eighteen_Thousand:
  # Escenario del Manual práctico de Renta 2025 (ADR 004 §6): unidad familiar con título de
  # categoría especial y cuota íntegra autonómica conjunta de 18.000,00. El 100 % son 18.000,00 y
  # el límite de 24.744,00 en conjunta no limita.
  definition result.regional_gross_tax equals $18,000.00
  definition result.large_family_category equals Special
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $18,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Special_Joint_Twelve_Thousand_Cap_Minus_One_Cent:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Special_Joint_Twelve_Thousand_Cap_Minus_One_Cent:
  # 12.371,99 es el tope especial individual menos un céntimo: en conjunta queda holgadamente
  # por debajo del tope de 24.744,00.
  definition result.regional_gross_tax equals $12,371.99
  definition result.large_family_category equals Special
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $12,371.99
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Special_Joint_Twelve_Thousand_Cap_Exact:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Special_Joint_Twelve_Thousand_Cap_Exact:
  # 12.372,00: exactamente el tope especial individual, que no actúa en conjunta.
  definition result.regional_gross_tax equals $12,372.00
  definition result.large_family_category equals Special
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $12,372.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Special_Joint_Twelve_Thousand_Cap_Plus_One_Cent:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Special_Joint_Twelve_Thousand_Cap_Plus_One_Cent:
  # u+0,01 del tope especial individual (12.372,01) sí se aplica en conjunta: el tope conjunto de
  # 24.744,00 está muy por encima. Aquí la salida es el céntimo que en individual se recortaba.
  definition result.regional_gross_tax equals $12,372.01
  definition result.large_family_category equals Special
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $12,372.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Special_Joint_Cap_Minus_One_Cent:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Special_Joint_Cap_Minus_One_Cent:
  # u−0,01 del tope especial conjunto: 24.743,99, sin recorte.
  definition result.regional_gross_tax equals $24,743.99
  definition result.large_family_category equals Special
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $24,743.99
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Special_Joint_Cap_Exact:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Special_Joint_Cap_Exact:
  # u del tope especial conjunto: 24.744,00, el límite más alto que fija el art. 13 bis.1.
  definition result.regional_gross_tax equals $24,744.00
  definition result.large_family_category equals Special
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $24,744.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Special_Joint_Cap_Plus_One_Cent:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Special_Joint_Cap_Plus_One_Cent:
  # u+0,01 del tope especial conjunto: 24.744,01 de cuota recortados a 24.744,00.
  definition result.regional_gross_tax equals $24,744.01
  definition result.large_family_category equals Special
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $24,744.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Special_Joint_Cap_Clips_Hundred_Thousand:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Special_Joint_Cap_Clips_Hundred_Thousand:
  # 100 % de 100.000,00; el tope especial conjunto recorta 75.256,00. Es el recorte más grande
  # que admite el artículo.
  definition result.regional_gross_tax equals $100,000.00
  definition result.large_family_category equals Special
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $24,744.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Special_Joint_Scale_Row_Limit_Three:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Special_Joint_Scale_Row_Limit_Three:
  # Cuota íntegra de la columna del art. 1 en la base liquidable de 35.425,68 (véase §5): 3.841,42
  # de cuota, 3.841,42 de deducción al 100 %.
  definition result.regional_gross_tax equals $3,841.42
  definition result.large_family_category equals Special
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $3,841.42
```

## 5. Coherencia de la columna «cuota íntegra» del art. 1

La escala autonómica es el art. 1 y su ticket es W2-M-01 (`Madrid_regional_gross_tax`): este
fichero no duplica sus tramos ni decide la pertenencia del límite al tramo inferior (ADR 003 §1.2),
que ya se prueba allí. Lo que sí comprueba es que la cuota íntegra que consume el art. 13 bis es la
de la columna del BOE, aritmética a aritmética:

| Fila del art. 1 | Comprobación de la columna | Cuota publicada | Coincide |
| :--- | :--- | ---: | :--- |
| hasta 13.362,22 al 8,50 % | 13.362,22 × 0,085 = 1.135,7887 | 1.135,79 | sí, 1.135,79 |
| hasta 19.004,63 | 1.135,79 + 5.642,41 × 0,107 = 1.135,79 + 603,73787 = 1.739,52787 | 1.739,53 | sí, 1.739,53 |
| hasta 35.425,68 | 1.739,53 + 16.421,05 × 0,128 = 1.739,53 + 2.101,8944 = 3.841,4244 | 3.841,42 | sí, 3.841,42 |
| hasta 57.320,40 | 3.841,42 + 21.894,72 × 0,174 = 3.841,42 + 3.809,68128 = 7.651,10128 | 7.651,10 | sí, 7.651,10 |

Las cuatro cuotas publicadas son importes legales exactos, así que se pasan tal cual al art. 13 bis;
no hay ninguna derivación propia que pueda desviarse. Los casos de §1 (§1.135,79 → $567.90 y
§1.739,53 → $869.77) y de §4 (3.841,42) usan esas cifras.

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Individual_Scale_Row_Limit_One:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Individual_Scale_Row_Limit_One:
  # Cuota de la columna del art. 1 en la base liquidable de 13.362,22: 1.135,79. El 50 % es
  # 567,895, mitad exacta al alza → $567.90 (truncar daría $567.89).
  definition result.regional_gross_tax equals $1,135.79
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $567.90
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Individual_Scale_Row_Limit_Two:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Individual_Scale_Row_Limit_Two:
  # Cuota del art. 1 en la base liquidable de 19.004,63: 1.739,53. El 50 % es 869,765, mitad
  # exacta al alza → $869.77 (truncar daría $869.76).
  definition result.regional_gross_tax equals $1,739.53
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $869.77
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Individual_Scale_Row_Limit_Four:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Individual_Scale_Row_Limit_Four:
  # Cuota del art. 1 en la base liquidable de 57.320,40: 7.651,10. El 50 % es 3.825,55 exacto
  # (céntimo par) y queda bajo el tope de 6.186,00, así que no hay recorte ni redondeo.
  definition result.regional_gross_tax equals $7,651.10
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $3,825.55
```

## 6. La tabla de las cuatro combinaciones (categoría × modalidad)

Con la misma cuota de 18.000,00 euros el resultado legal cambia en las cuatro casillas, porque
cambian a la vez el porcentaje y el tope. Es el caso que fija que el límite se elige **por categoría
y por modalidad**, y no con un único tope:

| Categoría | Modalidad | 18.000,00 × porcentaje | Tope | Esperado |
| :--- | :--- | ---: | ---: | ---: |
| General | Individual | 9.000,00 | 6.186,00 | $6,186.00 (§1) |
| General | Conjunta | 9.000,00 | 12.372,00 | $9,000.00 (§2) |
| Especial | Individual | 18.000,00 | 12.372,00 | $12,372.00 (§3) |
| Especial | Conjunta | 18.000,00 | 24.744,00 | $18,000.00 (§4) |

Y con la misma categoría y modalidad, el porcentaje solo se ve cuando el tope no actúa: cuota
5.000,00 en general individual daría 2.500,00 y en especial individual da 5.000,00 (§3).

## 7. Por qué el 50 %, el 100 % y el 10 % no tienen «años» ni lista de entrada

`50%`, `100%` y `10%` son **coeficientes de la norma**, no cotas de una magnitud de entrada: la ley
no condiciona ningún resultado a superar o no un porcentaje, y ninguna entrada del contrato es un
porcentaje. Su frontera se prueba donde sí se observa: en el céntimo del producto (§1 y §13) y en la
identidad del 100 % (un céntimo de cuota da un céntimo de deducción, §3). Las entradas no monetarias
del contrato son `large_family_category` (enumeración de dos constructores: se prueban los dos, en
las dos modalidades de §1 a §4), `filing_mode` (`Individual` y `Joint`, §1 a §4) y
`entitled_descendants_count`, un entero, cuya frontera se prueba en 0, 1, 2 y 3 en §10.

No hay listas, ni fechas, ni divisores en este contrato: la `catala-metadata` congelada no declara
ningún campo `list`, `date` ni un entero que haga de divisor, así que las clases
`empty_and_singleton_list`, `boundary_dates` y `zero_divisor` no tienen evidencia posible. El ticket
declara una sola edge class, `negative_money`, cubierta en §9 y §14.

## 8. Los dos requisitos que no están en este contrato

El art. 13 bis tiene dos condiciones de derecho que la `catala-metadata` congelada **no recibe como
entrada**, y por tanto este fichero no puede aseverarlas: el límite de renta del art. 18.2 (la suma
de bases imponibles, incluida la del resto de miembros de la unidad familiar, no puede superar
30.930 euros por miembro) y la ventana de tres años del art. 13 bis.2 (el período en que surte
efectos el reconocimiento y los dos siguientes).

Ambas son puertas del llamador y no un cálculo del scope:

- el límite del art. 18.2 lo publica el ticket W2-M-17 (`Madrid_deduction_limits`), que devuelve
  `articles_10_to_13_bis_income_limit_met` para exactamente esta deducción;
- la ventana del art. 13 bis.2 se representa pasando `large_family_category` solo cuando el título
  está en vigor en el período: la enumeración no tiene un tercer constructor «sin derecho», así que
  el llamador que la pasa afirma las dos cosas a la vez.

Los escenarios de este fichero se leen, por tanto, con la puerta del art. 18.2 ya cruzada. Queda
anotado en el cierre JSON para que la auditoría compruebe que el módulo no la duplica ni la olvida
en el contrato.

## 9. Clase `negative_money` y suelo en $0 del art. 13 bis

La cuota íntegra no puede ser negativa en la realidad, pero la clase de entrada `negative_money` del
ticket exige evidencia de un importe negativo literal, y el ADR 003 §4.1 fija que **toda deducción
en cuota se acota en $0**: si una entrada fuera de dominio diera un resultado negativo, la salida es
cero, no un importe negativo. Los dos escenarios fijan ese comportamiento en la frontera
(−1.000,00 y −0,01) y el suelo en $0 en el punto 0 (§1).

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_General_Individual_Negative_Gross_Tax:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_General_Individual_Negative_Gross_Tax:
  # negative_money: cuota −1.000,00. El 50 % sería −500,00 y el ADR 003 §4.1 lo acota en $0.00.
  definition result.regional_gross_tax equals -$1,000.00
  definition result.large_family_category equals General
  definition result.filing_mode equals Individual
  assertion result.large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Special_Joint_Negative_One_Cent:
  output result scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Special_Joint_Negative_One_Cent:
  # negative_money en el céntimo: cuota −0,01 con el 100 %. El suelo en $0 no distingue el signo
  # del porcentaje, así que el resultado es $0.00 y no −$0.01.
  definition result.regional_gross_tax equals -$0.01
  definition result.large_family_category equals Special
  definition result.filing_mode equals Joint
  assertion result.large_family_deduction = $0.00
```

## 10. Art. 14 — puerta de los dos descendientes

«Los contribuyentes que tengan **dos o más** descendientes que generen a su favor el derecho a la
aplicación del correspondiente mínimo»: la puerta es `entitled_descendants_count >= 2` y el punto
«exactamente dos» la cruza. Con la misma cuota (1.000,00), la misma base (10.000,00) y las mismas
deducciones (ninguna), el único cambio es el número de descendientes:

| `entitled_descendants_count` | ¿Dos o más? | 10 % de 1.000,00 | Esperado |
| ---: | :--- | ---: | ---: |
| 0 | no | — | $0.00 |
| 1 | no | — | $0.00 |
| 2 | sí | 100,00 | $100.00 |
| 3 | sí | 100,00 | $100.00 |

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Descendants_Zero:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Descendants_Zero:
  # Sin descendientes no hay familia con dos o más: la puerta del art. 14 no se cruza.
  definition result.regional_gross_tax equals $1,000.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 0
  assertion result.low_income_large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Descendants_One:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Descendants_One:
  # Un solo descendiente no cumple «dos o más», aunque la base imponible esté muy por debajo del
  # límite: $0.00 y no 100,00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 1
  assertion result.low_income_large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Descendants_Two:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Descendants_Two:
  # u de la puerta de descendientes: exactamente dos, el mínimo que exige el art. 14. Deducción
  # 10 % × 1.000,00 = 100,00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Descendants_Three:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Descendants_Three:
  # u+1 de la puerta de descendientes: el porcentaje no cambia con el número de hijos (el texto no
  # fija ninguna escala por descendiente), así que sigue siendo 100,00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 3
  assertion result.low_income_large_family_deduction = $100.00
```

## 11. Art. 14 — puerta de la suma de bases imponibles (24.744 euros)

«Cuya suma de bases imponibles **no sea superior a 24.744 euros**»: el operador es `<=` (ADR 003
§1.1, «no supere»), el límite exacto entra y un céntimo más queda fuera. La suma es la base
imponible general más la del ahorro (art. 14, párrafo segundo, último inciso). La cuota se mantiene
fija en 2.474,17 —la que corresponde al límite por la columna del art. 1: 1.739,53 + 5.739,37 ×
12,8 % = 2.474,16936— para aislar la puerta de la base: todos los casos darían 247,42 si la puerta
se cruzara, de modo que la única diferencia entre filas es la base imponible.

| Base general | Base ahorro | Suma | ¿<= 24.744? | 10 % de 2.474,17 | Esperado |
| ---: | ---: | ---: | :--- | ---: | ---: |
| 24.743,99 | 0,00 | 24.743,99 | sí (u−0,01) | 247,417 | $247.42 |
| 24.744,00 | 0,00 | 24.744,00 | sí (u) | 247,417 | $247.42 |
| 24.744,01 | 0,00 | 24.744,01 | no (u+0,01) | — | $0.00 |
| 20.000,00 | 4.743,99 | 24.743,99 | sí (u−0,01) | 247,417 | $247.42 |
| 20.000,00 | 4.744,00 | 24.744,00 | sí (u) | 247,417 | $247.42 |
| 20.000,00 | 4.744,01 | 24.744,01 | no (u+0,01) | — | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Gate_Minus_One_Cent:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Gate_Minus_One_Cent:
  # u−0,01 de los 24.744,00: 24.743,99 pasa la puerta. 10 % de 2.474,17 = 247,417 → $247.42.
  definition result.regional_gross_tax equals $2,474.17
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $24,743.99
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $247.42
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Gate_Exact:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Gate_Exact:
  # u de los 24.744,00: «no sea superior a» incluye el valor exacto, así que 24.744,00 pasa y la
  # deducción es 247,42. Si el módulo usara < el caso quedaría en $0.00.
  definition result.regional_gross_tax equals $2,474.17
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $24,744.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $247.42
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Gate_Plus_One_Cent:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Gate_Plus_One_Cent:
  # u+0,01 de los 24.744,00: 24.744,01 supera el límite y no hay deducción, aunque la cuota y las
  # deducciones previas sean idénticas a las del caso anterior.
  definition result.regional_gross_tax equals $2,474.17
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $24,744.01
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Gate_Split_Minus_One_Cent:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Gate_Split_Minus_One_Cent:
  # La suma se forma con las dos bases: 20.000,00 + 4.743,99 = 24.743,99 (u−0,01) y pasa.
  definition result.regional_gross_tax equals $2,474.17
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $4,743.99
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $247.42
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Gate_Split_Exact:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Gate_Split_Exact:
  # 20.000,00 + 4.744,00 = 24.744,00 (u): el límite pertenece al supuesto que sí deduce.
  definition result.regional_gross_tax equals $2,474.17
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $4,744.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $247.42
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Gate_Split_Plus_One_Cent:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Gate_Split_Plus_One_Cent:
  # 20.000,00 + 4.744,01 = 24.744,01 (u+0,01): fuera. El céntimo está en la base del ahorro para
  # probar que la puerta suma las dos bases y no solo la general.
  definition result.regional_gross_tax equals $2,474.17
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $4,744.01
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $0.00
```

## 12. Art. 14 — la minoración de la cuota íntegra

«El importe resultante de minorar la cuota íntegra autonómica en el resto de deducciones
autonómicas aplicables en la Comunidad de Madrid y la parte de deducciones estatales que se apliquen
sobre dicha cuota íntegra autonómica». La base es, por tanto, una **resta de importes legales** en
`money` (ADR 003 §3.b), exacta y sin redondeo, y el 10 % se aplica después, una sola vez. Los
escenarios separan las dos minoraciones y su suma:

| Cuota | Resto autonómicas | Estatales sobre la cuota | Base | 10 % | Esperado |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 10.000,00 | 0,00 | 0,00 | 10.000,00 | 1.000,00 | $1,000.00 |
| 10.000,00 | 2.000,00 | 500,00 | 7.500,00 | 750,00 | $750.00 |
| 10.000,00 | 3.000,00 | 1.000,00 | 6.000,00 | 600,00 | $600.00 |
| 10.000,00 | 0,00 | 5.000,00 | 5.000,00 | 500,00 | $500.00 |
| 10.000,00 | 4.500,00 | 5.000,00 | 500,00 | 50,00 | $50.00 |
| 1.000,00 | 1.500,00 | 0,00 | −500,00 → 0 | 0 | $0.00 |
| 1.000,00 | 900,00 | 200,00 | −100,00 → 0 | 0 | $0.00 |
| 1.000,00 | 1.000,00 | 0,00 | 0,00 | 0 | $0.00 |
| 0,00 | 0,00 | 0,00 | 0,00 | 0 | $0.00 |

Las cuatro filas con resultado $0.00 son el suelo del ADR 004 §3: cuando las deducciones autonómicas
superan la cuota íntegra, el art. 14 no genera una deducción negativa. Es el caso que el ADR 004 §3
pide expresamente («base del art. 14 de Madrid con deducciones que superan la cuota —debe quedar en
$0—»).

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_No_Minoration:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_No_Minoration:
  # Sin otras deducciones: 10 % de 10.000,00 = 1.000,00.
  definition result.regional_gross_tax equals $10,000.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Minus_Other_And_State:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Minus_Other_And_State:
  # 10.000,00 − 2.000,00 − 500,00 = 7.500,00; el 10 % es 750,00. Separar los dos sumandos
  # impide que una minoración se aplique dos veces o se ignore.
  definition result.regional_gross_tax equals $10,000.00
  definition result.other_regional_deductions equals $2,000.00
  definition result.state_deductions_against_regional_gross_tax equals $500.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $750.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Minus_Other_And_State_Large:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Minus_Other_And_State_Large:
  # 10.000,00 − 3.000,00 − 1.000,00 = 6.000,00 → 600,00. La deducción es sobre la cuota ya
  # minorada, no sobre la cuota íntegra (que daría 1.000,00).
  definition result.regional_gross_tax equals $10,000.00
  definition result.other_regional_deductions equals $3,000.00
  definition result.state_deductions_against_regional_gross_tax equals $1,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Minus_State_Only:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Minus_State_Only:
  # Solo la parte de deducciones estatales que se aplican sobre la cuota íntegra autonómica:
  # 10.000,00 − 5.000,00 = 5.000,00 → 500,00.
  definition result.regional_gross_tax equals $10,000.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $5,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Minoration_Leaves_Five_Hundred:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Minoration_Leaves_Five_Hundred:
  # 10.000,00 − 4.500,00 − 5.000,00 = 500,00 → 50,00. Las dos minoraciones se suman antes de
  # aplicar el 10 %.
  definition result.regional_gross_tax equals $10,000.00
  definition result.other_regional_deductions equals $4,500.00
  definition result.state_deductions_against_regional_gross_tax equals $5,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Floor_Other_Exceeds_Gross_Tax:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Floor_Other_Exceeds_Gross_Tax:
  # ADR 004 §3 y ADR 003 §4.1: 1.000,00 − 1.500,00 = −500,00 se acota en 0 y la deducción es
  # $0.00, no −$50.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.other_regional_deductions equals $1,500.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Floor_Other_And_State_Exceed:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Floor_Other_And_State_Exceed:
  # 1.000,00 − 900,00 − 200,00 = −100,00 → $0.00. Es la frontera del suelo por el otro lado: la
  # suma de las dos minoraciones supera la cuota por cien euros.
  definition result.regional_gross_tax equals $1,000.00
  definition result.other_regional_deductions equals $900.00
  definition result.state_deductions_against_regional_gross_tax equals $200.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Floor_Other_Equals_Gross_Tax:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Floor_Other_Equals_Gross_Tax:
  # Caso exactamente en el suelo: 1.000,00 − 1.000,00 = 0,00. La deducción es $0.00 y no un
  # negativo, y el 10 % de cero es cero.
  definition result.regional_gross_tax equals $1,000.00
  definition result.other_regional_deductions equals $1,000.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Zero_Gross_Tax:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Zero_Gross_Tax:
  # Punto 0 de la magnitud: cuota cero, base cero. La puerta de descendientes se cruza (dos) y la
  # de la base también (0,00 <= 24.744,00), pero el 10 % de cero es cero.
  definition result.regional_gross_tax equals $0.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $0.00
```

## 13. Art. 14 — redondeo único al céntimo (ADR 003 §3.d.1 y ADR 004 §7)

El 10 % deja un tercer decimal, y ese tercer decimal es la única fuente de fracción del contrato.
Los siete casos recorren los tres puntos del céntimo: por debajo de la mitad (0,004 → $0.00), la
mitad exacta (0,005 → $0.01, al alza) y por encima de la mitad (0,006 → $0.01), en la escala del
céntimo y en la de los miles de euros.

| Cuota | 10 % exacto | Regla aplicada | Esperado |
| ---: | ---: | :--- | ---: |
| 10.000,04 | 1.000,004 | por debajo de la mitad | $1,000.00 |
| 10.000,05 | 1.000,005 | mitad exacta al alza | $1,000.01 |
| 10.000,06 | 1.000,006 | por encima de la mitad | $1,000.01 |
| 10.000,15 | 1.000,015 | mitad exacta al alza | $1,000.02 |
| 0,04 | 0,004 | por debajo de la mitad | $0.00 |
| 0,05 | 0,005 | mitad exacta al alza | $0.01 |
| 0,15 | 0,015 | mitad exacta al alza | $0.02 |

Un módulo que truncara daría $1,000.00, $1,000.00 y $1,000.01 en las tres primeras filas, y $0.00 y
$0.01 en las tres últimas: los cinco céntimos de diferencia son la evidencia del redondeo.

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Rounding_Below_Half:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Rounding_Below_Half:
  # 10 % de 10.000,04 = 1.000,004: el tercer decimal es 4, se queda en $1,000.00.
  definition result.regional_gross_tax equals $10,000.04
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Rounding_Exact_Half:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Rounding_Exact_Half:
  # 10 % de 10.000,05 = 1.000,005: mitad exacta de céntimo al alza → $1,000.01. Con truncamiento
  # o con redondeo al par saldría $1,000.00.
  definition result.regional_gross_tax equals $10,000.05
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $1,000.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Rounding_Above_Half:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Rounding_Above_Half:
  # 10 % de 10.000,06 = 1.000,006: el tercer decimal es 6 → $1,000.01.
  definition result.regional_gross_tax equals $10,000.06
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $1,000.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Rounding_Half_On_The_Tens:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Rounding_Half_On_The_Tens:
  # 10 % de 10.000,15 = 1.000,015: la mitad exacta también cuando el céntimo de la cuota es 15.
  definition result.regional_gross_tax equals $10,000.15
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $1,000.02
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Rounding_Four_Cents:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Rounding_Four_Cents:
  # 10 % de 0,04 = 0,004 → $0.00, en la escala del céntimo.
  definition result.regional_gross_tax equals $0.04
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Rounding_Five_Cents:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Rounding_Five_Cents:
  # 10 % de 0,05 = 0,005, mitad exacta al alza → $0.01. Es la misma frontera que en §1 con el 50 %.
  definition result.regional_gross_tax equals $0.05
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Rounding_Fifteen_Cents:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Rounding_Fifteen_Cents:
  # 10 % de 0,15 = 0,015 → $0.02.
  definition result.regional_gross_tax equals $0.15
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $0.02
```

## 14. Art. 14 — clase `negative_money` y bases negativas

Cuatro evidencias de importe negativo literal: una cuota negativa (−1.000,00 y −0,01), que el suelo
del ADR 004 §3 reduce a $0.00, y una base imponible general negativa. La base negativa no es una
situación regulada (una base imponible no puede serlo), y el scope no la corrige: entra en la suma
tal cual (ADR 003 §4.4), de modo que **hace bajar la suma** frente a una base cero. Los dos
escenarios de −1.000,00 con bases totales 25.000,00 (fuera) y 0,00 (dentro) fijan que la puerta
compara la suma y no solo la base general.

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Negative_Gross_Tax:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Negative_Gross_Tax:
  # negative_money: cuota −1.000,00. La minoración da −1.000,00, se acota en 0 y no hay deducción.
  definition result.regional_gross_tax equals -$1,000.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Negative_One_Cent_Gross_Tax:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Negative_One_Cent_Gross_Tax:
  # negative_money en el céntimo: cuota −0,01. El 10 % sería −0,001 y el suelo lo deja en $0.00.
  definition result.regional_gross_tax equals -$0.01
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Negative_Base_Over_Gate:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Negative_Base_Over_Gate:
  # negative_money en la base imponible: −1.000,00 + 26.000,00 = 25.000,00, por encima de 24.744,00.
  # La base negativa reduce la suma pero no lo suficiente: la puerta no se cruza y la deducción es
  # $0.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $26,000.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Low_Income_Negative_Base_Under_Gate:
  output result scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Low_Income_Negative_Base_Under_Gate:
  # −1.000,00 + 1.000,00 = 0,00: la suma está por debajo del límite y la deducción se calcula con
  # la cuota, no con la base: 10 % × 1.000,00 = $100.00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.other_regional_deductions equals $0.00
  definition result.state_deductions_against_regional_gross_tax equals $0.00
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.entitled_descendants_count equals 2
  assertion result.low_income_large_family_deduction = $100.00
```

## 15. Cadena art. 13 bis → art. 14 («la última deducción», ADR 004 §3)

El art. 14 resta «el resto de deducciones autonómicas», y la del art. 13 bis es una de ellas. La
cadena se escribe con dos subscopes en el mismo test: la salida del art. 13 bis entra como
`other_regional_deductions` del art. 14, que es exactamente el contrato que fija el ADR 004 §3.

| Cuota | Categoría y modalidad | Art. 13 bis | Resto autonómicas | Estatales | Base del art. 14 | 10 % | Esperado |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 20.000,00 | general individual | 6.186,00 (tope) | 6.186,00 | 0,00 | 13.814,00 | 1.381,40 | $1,381.40 |
| 10.000,00 | general conjunta | 5.000,00 | 5.000,00 | 0,00 | 5.000,00 | 500,00 | $500.00 |
| 30.000,00 | especial individual | 12.372,00 (tope) | 12.372,00 | 1.000,00 | 16.628,00 | 1.662,80 | $1,662.80 |

En el primer caso el art. 13 bis ya está recortado por el tope de 6.186,00: restar la deducción
aplicada y no el 50 % teórico (10.000,00) cambia la base del art. 14 en 3.814,00 euros y la
deducción en 381,40.

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Chain_General_Individual_Twenty_Thousand:
  output large_family scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
  output deduction scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Chain_General_Individual_Twenty_Thousand:
  # Art. 13 bis: 50 % de 20.000,00 = 10.000,00, recortado al tope individual de 6.186,00.
  definition large_family.regional_gross_tax equals $20,000.00
  definition large_family.large_family_category equals General
  definition large_family.filing_mode equals Individual
  # Art. 14 sobre la cuota ya minorada: 20.000,00 − 6.186,00 = 13.814,00 → 1.381,40.
  definition deduction.regional_gross_tax equals $20,000.00
  definition deduction.other_regional_deductions equals large_family.large_family_deduction
  definition deduction.state_deductions_against_regional_gross_tax equals $0.00
  definition deduction.general_tax_base equals $10,000.00
  definition deduction.savings_tax_base equals $0.00
  definition deduction.entitled_descendants_count equals 2
  assertion large_family.large_family_deduction = $6,186.00
  assertion deduction.low_income_large_family_deduction = $1,381.40
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Chain_General_Joint_Ten_Thousand:
  output large_family scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
  output deduction scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Chain_General_Joint_Ten_Thousand:
  # Art. 13 bis en conjunta: 50 % de 10.000,00 = 5.000,00, sin recorte.
  definition large_family.regional_gross_tax equals $10,000.00
  definition large_family.large_family_category equals General
  definition large_family.filing_mode equals Joint
  # Art. 14: 10.000,00 − 5.000,00 = 5.000,00 → 500,00.
  definition deduction.regional_gross_tax equals $10,000.00
  definition deduction.other_regional_deductions equals large_family.large_family_deduction
  definition deduction.state_deductions_against_regional_gross_tax equals $0.00
  definition deduction.general_tax_base equals $10,000.00
  definition deduction.savings_tax_base equals $0.00
  definition deduction.entitled_descendants_count equals 2
  assertion large_family.large_family_deduction = $5,000.00
  assertion deduction.low_income_large_family_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M14_Chain_Special_Individual_Thirty_Thousand:
  output large_family scope Madrid_large_family_deductions.MadridLargeFamilyDeduction
  output deduction scope Madrid_large_family_deductions.MadridLowIncomeLargeFamilyDeduction
scope Test_Oracle_Madrid_W2M14_Chain_Special_Individual_Thirty_Thousand:
  # Art. 13 bis especial individual: 100 % de 30.000,00 recortado al tope de 12.372,00.
  definition large_family.regional_gross_tax equals $30,000.00
  definition large_family.large_family_category equals Special
  definition large_family.filing_mode equals Individual
  # Art. 14: 30.000,00 − 12.372,00 − 1.000,00 = 16.628,00 → 1.662,80. Con el tope especial
  # conjunto (24.744,00) el art. 13 bis no se recortaría, pero la modalidad es individual.
  definition deduction.regional_gross_tax equals $30,000.00
  definition deduction.other_regional_deductions equals large_family.large_family_deduction
  definition deduction.state_deductions_against_regional_gross_tax equals $1,000.00
  definition deduction.general_tax_base equals $10,000.00
  definition deduction.savings_tax_base equals $0.00
  definition deduction.entitled_descendants_count equals 2
  assertion large_family.large_family_deduction = $12,372.00
  assertion deduction.low_income_large_family_deduction = $1,662.80
```

## 16. Contraste con el Manual práctico de Renta 2025 (ADR 004 §6)

Los tres topes y los tres porcentajes tienen lectura administrativa publicada, y coinciden con el
BOE; no hay tope ni porcentaje adicional que el Manual añada a estos dos artículos:

| Concepto | Manual práctico de Renta 2025 | BOE (art. 13 bis.1 y art. 14) | Coincide |
| :--- | :--- | :--- | :--- |
| General, individual | «El 50 por 100 de la cuota íntegra autonómica, para los que obtengan la condición de titulares de una familia numerosa de categoría general», límite 6.186 euros | 50 %, límite 6.186 | sí |
| General, conjunta | límite 12.372 euros | límite 12.372 | sí |
| Especial, individual | 100 %, límite 12.372 euros | 100 %, límite 12.372 | sí |
| Especial, conjunta | límite 24.744 euros | límite 24.744 | sí |
| Art. 14 | «una deducción del 10% del importe resultante de minorar la cuota íntegra autonómica en el resto de deducciones autonómicas aplicables en la Comunidad de Madrid … y la parte de deducciones estatales», con la suma de bases «no superior a 24.744 euros» | 10 %, 24.744 | sí |
| Límite de renta del art. 13 bis | el Manual cita «Arts. 13 bis y 18.2» y exige que la suma de bases no supere «30.930 × número de miembros» | art. 18.2, párrafo primero | sí, y queda fuera de este scope (W2-M-17) |

El Manual añade dos precisiones de **orden** que el texto no repite pero que el BOE sí tiene:

1. «a excepción de la deducción "Por inversiones de nuevos contribuyentes procedentes del
   extranjero", que se aplicará en el último lugar», que es el art. 17 bis.3: «esta deducción se
   aplicará con posterioridad al resto de deducciones». Por tanto, el `other_regional_deductions`
   que recibe el art. 14 **no debe incluir** la deducción del art. 17 bis. Queda como duda abierta
   en el cierre.
2. Que el límite del art. 18.2 debe cumplirse «tanto en el periodo impositivo en que surta efectos
   el reconocimiento … como en cada uno de los dos ejercicios siguientes», que es el art. 13 bis.2 y
   el propio art. 18.2.

No se localiza en el Manual ningún ejemplo numérico de la deducción del art. 13 bis ni del art. 14
con cuota y límites a la vez, así que el contraste es de enumeración de importes y porcentajes, no de
casilla al céntimo. Los escenarios de §1 a §4 y de §11 usan cuotas que el Manual sugiere (unidad
familiar con título de categoría especial y cuota conjunta de 18.000,00 → 18.000,00, sin recorte por
el límite de 24.744,00).

## 17. Resumen de cobertura

- **Umbrales del ticket, con sus cuatro puntos:** $6,186.00 (§1 y §2), $12,372.00 (§2, §3 y §4),
  $24,744.00 (§4 y §11); 50 % (§1 y §2, con el céntimo par e impar), 100 % (§3 y §4) y 10 % (§11 y
  §13). Cada tope se prueba en `0`, `u−0,01`, `u` y `u+0,01` sobre la magnitud de entrada que lo
  determina, y el `u+0,01` se observa como salida en la combinación de tope más holgado (véase
  «Cómo se prueban los cuatro puntos»).
- **Clases de entrada:** `negative_money` en §9 (art. 13 bis) y §14 (art. 14). `zero_divisor`,
  `empty_and_singleton_list` y `boundary_dates` no son aplicables: el contrato congelado no declara
  divisores, listas ni fechas.
- **Escala autonómica:** fuera de alcance (W2-M-01); se comprueba la coherencia de su columna
  «Cuota íntegra» en §5 y se consumen sus cuatro importes publicados.
- **Cadena de deducciones:** §15, con la del art. 13 bis como «resto de deducciones autonómicas» del
  art. 14 (ADR 004 §3).
