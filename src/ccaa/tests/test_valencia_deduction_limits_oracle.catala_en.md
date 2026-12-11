> Using Valencia_deduction_limits
> Using Fiscal_types

# Tests (Oracle) — W2-CV-03 Límites de base liquidable y minoración proporcional de las deducciones (art. 4.Cuatro, Cinco y art. 7)

Oracle ciego del ticket `W2-CV-03` (arts. 4.Cuatro, 4.Cinco y 7 de la Ley 13/1997 de la Comunitat
Valenciana). Todos los valores esperados de este fichero están **deducidos a mano del texto legal y
de la spec congelada**, con la aritmética escrita junto a cada caso; ninguno procede de una ejecución
del módulo (`AGENTS.md` §5.2). El módulo se entrega en paralelo, así que la puerta de este fichero es
`clerk typecheck` —que prueba que los casos encajan con la `catala-metadata` congelada— y el cruce
contra la implementación lo hace la auditoría *streaming*. Si un caso falla, el hallazgo es que el
módulo o la spec están mal y se escala con el cierre JSON: **no se ajusta el caso**.

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`). Spec congelada por el Planner en
`docs/wave2_backlog/comunitat_valenciana.json`, huella
`acb3883e2f9b2580a21ed07a638a02000186280cf798696b56849e8e25f0454c`. La interfaz que se prueba es la
del *scope* `ValenciaDeductionsIncomeLimits`: tres entradas (`general_taxable_base`,
`savings_taxable_base`, `filing_mode`) y seis salidas (los tres pares
`…_income_limit_met` / `…_deduction_coefficient`). Las diez declaraciones `internal` de la spec
(`combined_taxable_base`, los tres suelos, los tres techos y las tres amplitudes) no son accesibles
desde un subscope: sus valores se comprueban **a través de los coeficientes**, que es la única
superficie que el módulo publica.

Convenciones que fijan los valores esperados:

- **Desigualdades (ADR 003 §1.1).** «no podrá ser superior a», «no sea superior a» y «no debe superar»
  son `<=`; «inferior a» es `<`; «comprendida entre X e Y» es el tramo cerrado que abre en X y cierra
  en Y, con el límite perteneciente al tramo inferior (ADR 003 §1.2.3). Con `money` de dos decimales
  no existe ningún importe entre `u - $0.01` y `u`, así que no queda hueco en ninguna frontera.
- **Coeficiente como fracción en `[0, 1]`** (ADR 003 §3.e.2 y notas de redondeo de la spec: «se acota
  en [0, 1] antes de publicarse»). El BOE lo escribe como porcentaje («100 × (1 – …)»); la salida es
  `0.5`, no `50.0`. El cálculo se arrastra íntegro en `decimal` y el único redondeo es el del producto
  final de cada deducción (ADR 003 §3.d.1), que ocurre en otro módulo: aquí el coeficiente se compara
  exacto cuando su expansión decimal termina y se acota por los dos lados cuando es periódica.
- **La suma que decide es la de las dos bases liquidables** («la suma de la base liquidable general y
  de la base liquidable del ahorro»), no la base general aislada. Las bases negativas se conservan y
  no se recortan a `$0` (ADR 003 §4.1; nota del ticket: «una base liquidable negativa hace que los
  límites se cumplan siempre»).
- **El coeficiente multiplica el importe en las deducciones de cuantía fija y el límite en las de
  porcentaje con tope** (ADR 005 §12). Este *scope* sólo publica el coeficiente; el consumidor decide
  qué multiplica. Los casos de frontera de este fichero fijan el coeficiente, no el producto.

## 0. El cuadro del art. 2 — transcripción y coherencia aritmética

El art. 2.1 de la Ley 13/1997 fija la escala autonómica aplicable a la base liquidable general
(`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:132-146`). Se transcribe del **cuerpo del
artículo**: la nota «Téngase en cuenta» que abre otra redacción con efectos desde el 1 de enero de
2027 se excluye (`AGENTS.md` §5.10).

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 12.000 | 8,8 |
| 12.000 | 1.056 | 10.000 | 11,7 |
| 22.000 | 2.226 | 10.000 | 14,6 |
| 32.000 | 3.686 | 10.000 | 17 |
| 42.000 | 5.386 | 10.000 | 19,4 |
| 52.000 | 7.326 | 10.000 | 21,9 |
| 62.000 | 9.516 | 10.000 | 24,4 |
| 72.000 | 11.956 | 28.000 | 26,1 |
| 100.000 | 19.264 | 50.000 | 27,35 |
| 150.000 | 32.939 | 50.000 | 28,35 |
| 200.000 | 47.114 | en adelante | 29,35 |

Coherencia de la columna «Cuota íntegra», que es la prueba aritmética de que **el límite pertenece al
tramo inferior** (ADR 003 §1.2.2): 12.000,00 × 8,80 % = 1.056,00; 10.000,00 × 11,70 % = 1.170,00 y
1.056,00 + 1.170,00 = 2.226,00; 10.000,00 × 14,60 % = 1.460,00 y 2.226,00 + 1.460,00 = 3.686,00;
10.000,00 × 17,00 % = 1.700,00 y 3.686,00 + 1.700,00 = 5.386,00; 10.000,00 × 19,40 % = 1.940,00 y
5.386,00 + 1.940,00 = 7.326,00; 10.000,00 × 21,90 % = 2.190,00 y 7.326,00 + 2.190,00 = 9.516,00;
10.000,00 × 24,40 % = 2.440,00 y 9.516,00 + 2.440,00 = 11.956,00; 28.000,00 × 26,10 % = 7.308,00 y
11.956,00 + 7.308,00 = 19.264,00; 50.000,00 × 27,35 % = 13.675,00 y 19.264,00 + 13.675,00 = 32.939,00;
50.000,00 × 28,35 % = 14.175,00 y 32.939,00 + 14.175,00 = 47.114,00. Las amplitudes encadenan:
0 + 12.000 = 12.000; 12.000 + 10.000 = 22.000; …; 62.000 + 10.000 = 72.000; 72.000 + 28.000 =
100.000; 100.000 + 50.000 = 150.000; 150.000 + 50.000 = 200.000, y el último tramo se cierra con «en
adelante».

La escala **no es la superficie de este ticket** y por eso no aparece en ninguna aserción: la publica
`Valencia_scale` (W2-CV-01) y su cruce se hace allí. Se transcribe aquí por dos razones que sí tocan a
este módulo: (i) el art. 6 confirma que en tributación conjunta rige «la establecida en el artículo
Segundo», es decir, la misma escala y no una duplicada, que es el mismo criterio que el art. 7 aplica a
los importes y límites de las deducciones; y (ii) los umbrales del art. 4.Cuatro y del art. 4.Cinco
**no son tramos de escala** sino umbrales de base liquidable, de modo que se prueban contra
`general_taxable_base` + `savings_taxable_base` y no contra el cuadro del art. 2. Confundir las dos
cosas (leer 30.000,00 o 35.000,00 como límites de un tramo de la escala) es el error que este fichero
impide.

## 1. Los tres escalones del módulo

El texto fija **tres escalones independientes**, cada uno con su techo, su suelo y su amplitud, y cada
uno con umbral distinto en tributación individual y en conjunta (arts. 4.Cuatro y 4.Cinco; letras ac),
ad) y ae) del art. 4.Uno):

| Escalón | Artículo | Individual | Conjunta | Fórmula de la minoración |
| --- | --- | --- | --- | --- |
| General | 4.Cuatro ¶1 y 4.Cinco.1 | techo 30.000,00 · suelo 27.000,00 | techo 47.000,00 · suelo 44.000,00 | `1 − (suma − suelo) / 3.000` |
| Categoría especial | 4.Cuatro ¶2 y 4.Cinco.2 | techo 35.000,00 · suelo 31.000,00 | techo 58.000,00 · suelo 54.000,00 | `1 − (suma − suelo) / 4.000` |
| Renta alta (ac, ad, ae) | 4.Uno ac)/ad)/ae) | techo 60.000,00 · suelo 54.000,00 | techo 78.000,00 · suelo 72.000,00 | `1 − (suma − suelo) / 6.000` |

Regla del módulo, deducida de los tres artículos: por debajo del suelo los importes y límites se
aplican íntegros (coeficiente 1); entre el suelo y el techo se multiplican por el porcentaje de la
fórmula; por encima del techo no hay deducción (coeficiente 0). El suelo pertenece al tramo que abre
en él (la fórmula da 1) y el techo pertenece al tramo que cierra en él (la fórmula da 0), de acuerdo
con ADR 003 §1.2.3; en el techo el límite sigue «cumplido» porque el texto sólo lo niega cuando la
suma «supera» el importe.

Cobertura de las once fronteras del backlog, con el caso de este fichero que la fija en `u - 0,01`,
`u` y `u + 0,01`:

| Umbral | `u - 0,01` | `u` | `u + 0,01` | Escalón · modalidad |
| --- | --- | --- | --- | --- |
| 27.000,00 | 02 | 03 | 04 | general · individual (suelo) |
| 30.000,00 | 07 | 08 | 09 | general · individual (techo) |
| 44.000,00 | 10 | 11 | 12 | general · conjunta (suelo) |
| 47.000,00 | 14 | 15 | 16 | general · conjunta (techo) |
| 31.000,00 | 17 | 18 | 19 | especial · individual (suelo) |
| 35.000,00 | 21 | 22 | 23 | especial · individual (techo) |
| 54.000,00 | 24 | 25 | 26 | especial · conjunta (suelo) |
| 58.000,00 | 28 | 29 | 30 | especial · conjunta (techo) |
| 54.000,00 | 31 | 32 | 33 | renta alta · individual (suelo) |
| 60.000,00 | 35 | 36 | 37 | renta alta · individual (techo) |
| 72.000,00 | 38 | 39 | 40 | renta alta · conjunta (suelo) |
| 78.000,00 | 42 | 43 | 44 | renta alta · conjunta (techo) |

54.000,00 es a la vez suelo de la categoría especial conjunta y suelo de la renta alta individual: son
dos escalones distintos y se prueban en las dos secciones (§5 y §6). Además, el caso 01 fija la base
cero, los casos 05, 06, 13, 20, 27, 34 y 41 fijan un punto interior con coeficiente exacto, y los casos
45 a 53 fijan el art. 7 y la clase `negative_money`.


## 2. Escalón general (art. 4.Cuatro, párrafo primero, y Cinco.1) — tributación individual

### 01. Base combinada cero

Art. 4.Cuatro, párrafo primero: «la suma de la base liquidable general y de la base liquidable
del ahorro no podrá ser superior a los 30.000 euros». Con la suma en `$0.00` el límite se cumple
y el art. 4.Cinco.1, párrafo primero, deja «los importes y límites de deducción» intactos: 100 %.
Los tres escalones se cumplen y los tres coeficientes valen la unidad.

```catala
#[test]
declaration scope Test_Valencia_Limites_General_Individual_Base_Cero:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_General_Individual_Base_Cero:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 1.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 02. Un céntimo por debajo del suelo de minoración (26.999,99)

27.000,00 − 0,01 = 26.999,99 < 27.000,00. El contribuyente está en el párrafo primero del
art. 4.Cinco.1 («sea inferior a 27.000 euros»), así que sus importes y límites no se minoran:
coeficiente 1. La suma tampoco llega a 30.000,00, 31.000,00 ni 54.000,00.

```catala
#[test]
declaration scope Test_Valencia_Limites_General_Individual_Bajo_Suelo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_General_Individual_Bajo_Suelo:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $6,999.99
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 1.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 03. Suelo de la minoración exacto (27.000,00)

27.000,00 pertenece al tramo inferior (ADR 003 §1.2.3: el límite pertenece al tramo que lo
cierra). La fórmula 100 × (1 − (27.000,00 − 27.000,00) / 3.000) da 100 %, que es el mismo
resultado que la regla del párrafo primero: coeficiente 1.

```catala
#[test]
declaration scope Test_Valencia_Limites_General_Individual_Suelo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_General_Individual_Suelo:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 1.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 04. Un céntimo por encima del suelo (27.000,01)

1 − (27.000,01 − 27.000,00) / 3.000 = 1 − 0,01 / 3.000 = 1 − 1/300.000 = 299.999/300.000 =
0,99999666… El límite sigue cumplido (la suma no supera 30.000,00). Como el valor no termina,
se acota por los dos lados en lugar de fijarlo con un literal.

```catala
#[test]
declaration scope Test_Valencia_Limites_General_Individual_Sobre_Suelo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_General_Individual_Sobre_Suelo:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $7,000.01
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient > 0.9999 and result.deduction_amount_coefficient < 1.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 05. Mitad del tramo de minoración (28.500,00)

1 − (28.500,00 − 27.000,00) / 3.000 = 1 − 1.500/3.000 = 1/2 = 0,5. Es el caso de control del
ADR 005 §12 (base liquidable de 28.500 euros → coeficiente 0,5). El coeficiente se publica como
fracción en [0, 1] (ADR 003 §3.e.2), no como porcentaje.

```catala
#[test]
declaration scope Test_Valencia_Limites_General_Individual_Mitad:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_General_Individual_Mitad:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $8,500.00
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = true
  # [Corregido por el Integrador en el cruce: el caso copiaba la aserción del anterior.]
  assertion result.deduction_amount_coefficient = 0.5
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 06. Un tercio del importe (29.000,00)

1 − (29.000,00 − 27.000,00) / 3.000 = 1 − 2.000/3.000 = 1/3 = 0,33333… No termina: se acota
entre 0,3333 y 0,3334, que es el único margen que admite cualquier representación con cuatro o
más decimales de la fracción exacta.

```catala
#[test]
declaration scope Test_Valencia_Limites_General_Individual_Tercio:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_General_Individual_Tercio:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $9,000.00
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient > 0.3333 and result.deduction_amount_coefficient < 0.3334
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 07. Un céntimo por debajo del techo (29.999,99)

1 − (29.999,99 − 27.000,00) / 3.000 = 1 − 2.999,99/3.000 = 0,01/3.000 = 1/300.000 =
0,00000333… El límite aún se cumple y el coeficiente es positivo pero tiende a cero; se acota
en (0, 0,0001).

```catala
#[test]
declaration scope Test_Valencia_Limites_General_Individual_Bajo_Techo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_General_Individual_Bajo_Techo:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $9,999.99
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient > 0.0 and result.deduction_amount_coefficient < 0.0001
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 08. Techo del límite general exacto (30.000,00)

«no podrá ser superior a los 30.000 euros» (ADR 003 §1.1: «no supere» es `<=`), de modo que el
límite se cumple y `general_income_limit_met` sigue siendo cierto. La minoración, en cambio,
llega a su extremo: 100 × (1 − 3.000/3.000) = 0 %, coeficiente 0. El par (límite cumplido,
coeficiente 0) es la lectura literal de los dos apartados y se fija aquí.

```catala
#[test]
declaration scope Test_Valencia_Limites_General_Individual_Techo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_General_Individual_Techo:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 09. Un céntimo por encima del techo (30.000,01)

30.000,01 > 30.000,00: la suma «supera» el límite del párrafo primero del art. 4.Cuatro, la
deducción no se aplica y el coeficiente es 0 (la fórmula daría negativo y se acota en [0, 1]).
El escalón de la categoría especial (31.000,00) y el de renta alta (54.000,00) no se alcanzan.

```catala
#[test]
declaration scope Test_Valencia_Limites_General_Individual_Sobre_Techo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_General_Individual_Sobre_Techo:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $10,000.01
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```


## 3. Escalón general — tributación conjunta (44.000,00 / 47.000,00)

### 10. Conjunta: un céntimo por debajo del suelo (43.999,99)

Art. 4.Cinco.1.b): el suelo de la minoración en conjunta es 44.000,00. 43.999,99 < 44.000,00 →
coeficiente 1. El techo es 47.000,00 (art. 4.Cuatro, párrafo primero) y no 60.000,00: los
umbrales conjuntos son los que fija el BOE para la conjunta, no el doble de los individuales.

```catala
#[test]
declaration scope Test_Valencia_Limites_General_Conjunta_Bajo_Suelo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_General_Conjunta_Bajo_Suelo:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $3,999.99
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 1.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 11. Conjunta: suelo de la minoración exacto (44.000,00)

1 − (44.000,00 − 44.000,00) / 3.000 = 1. El divisor es 3.000 también en la conjunta —el
párrafo b) del art. 4.Cinco.1 lo escribe literalmente—, porque 47.000,00 − 44.000,00 = 3.000.

```catala
#[test]
declaration scope Test_Valencia_Limites_General_Conjunta_Suelo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_General_Conjunta_Suelo:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $4,000.00
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 1.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 12. Conjunta: un céntimo por encima del suelo (44.000,01)

1 − 0,01/3.000 = 299.999/300.000 = 0,99999666…; se acota en (0,9999, 1).

```catala
#[test]
declaration scope Test_Valencia_Limites_General_Conjunta_Sobre_Suelo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_General_Conjunta_Sobre_Suelo:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $4,000.01
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient > 0.9999 and result.deduction_amount_coefficient < 1.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 13. Conjunta: mitad del tramo (45.500,00)

1 − (45.500,00 − 44.000,00) / 3.000 = 1 − 1.500/3.000 = 0,5.

```catala
#[test]
declaration scope Test_Valencia_Limites_General_Conjunta_Mitad:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_General_Conjunta_Mitad:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $5,500.00
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = true
  # [Corregido por el Integrador en el cruce: el caso copiaba la aserción de «un céntimo por encima del suelo».]
  assertion result.deduction_amount_coefficient = 0.5
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 14. Conjunta: un céntimo por debajo del techo (46.999,99)

1 − 2.999,99/3.000 = 1/300.000 = 0,00000333…, acotado en (0, 0,0001).

```catala
#[test]
declaration scope Test_Valencia_Limites_General_Conjunta_Bajo_Techo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_General_Conjunta_Bajo_Techo:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $6,999.99
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient > 0.0 and result.deduction_amount_coefficient < 0.0001
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 15. Conjunta: techo exacto (47.000,00)

47.000,00 no es superior a 47.000,00 → límite cumplido con la minoración en su extremo:
100 × (1 − 3.000/3.000) = 0 %, coeficiente 0.

```catala
#[test]
declaration scope Test_Valencia_Limites_General_Conjunta_Techo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_General_Conjunta_Techo:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $7,000.00
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 16. Conjunta: un céntimo por encima del techo (47.000,01)

47.000,01 > 47.000,00 → límite incumplido y coeficiente 0.

```catala
#[test]
declaration scope Test_Valencia_Limites_General_Conjunta_Sobre_Techo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_General_Conjunta_Sobre_Techo:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $7,000.01
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```


## 4. Categoría especial (art. 4.Cuatro, párrafo segundo, y Cinco.2) — tributación individual

### 17. Categoría especial: un céntimo por debajo de 31.000,00 (30.999,99)

Art. 4.Cuatro, párrafo segundo: para la letra d) de familia numerosa o monoparental de
categoría especial la suma «no podrá ser superior a los 35.000 euros»; el art. 4.Cinco.2 deja
intactos los importes por debajo de 31.000 euros. En 30.999,99 el escalón especial da límite
cumplido y coeficiente 1. La misma base ya supera el umbral general de 30.000,00, y por eso
`general_income_limit_met` es falso y su coeficiente 0: el escalón especial es el que prevalece
para la letra d) de categoría especial (art. 4.Cuatro, párrafo segundo frente al primero).

```catala
#[test]
declaration scope Test_Valencia_Limites_Especial_Individual_Bajo_Suelo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Especial_Individual_Bajo_Suelo:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $10,999.99
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 18. Categoría especial: suelo exacto (31.000,00)

1 − (31.000,00 − 31.000,00) / 4.000 = 1. El divisor es 4.000 porque 35.000,00 − 31.000,00 =
4.000, no 3.000.

```catala
#[test]
declaration scope Test_Valencia_Limites_Especial_Individual_Suelo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Especial_Individual_Suelo:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $11,000.00
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 19. Categoría especial: un céntimo por encima del suelo (31.000,01)

1 − 0,01/4.000 = 1 − 1/400.000 = 399.999/400.000 = 0,9999975, que sí termina y se fija como
literal exacto.

```catala
#[test]
declaration scope Test_Valencia_Limites_Especial_Individual_Sobre_Suelo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Especial_Individual_Sobre_Suelo:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $11,000.01
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = true
  # [Corregido por el Integrador en el cruce: art. 4.Cinco.2.a) es proporcional también en la categoría especial: 1 − 0,01/4.000.]
  assertion result.special_category_deduction_coefficient = 0.9999975
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 20. Categoría especial: primer cuarto del tramo (32.000,00)

1 − (32.000,00 − 31.000,00) / 4.000 = 1 − 1.000/4.000 = 0,75.

```catala
#[test]
declaration scope Test_Valencia_Limites_Especial_Individual_Cuarto:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Especial_Individual_Cuarto:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $12,000.00
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = true
  # [Corregido por el Integrador en el cruce: el caso copiaba la aserción de «un céntimo por encima del suelo».]
  assertion result.special_category_deduction_coefficient = 0.75
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 21. Categoría especial: un céntimo por debajo del techo (34.999,99)

1 − 3.999,99/4.000 = 0,01/4.000 = 1/400.000 = 0,0000025, acotado en (0, 0,0001).

```catala
#[test]
declaration scope Test_Valencia_Limites_Especial_Individual_Bajo_Techo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Especial_Individual_Bajo_Techo:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $14,999.99
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = true
  # [Corregido por el Integrador en el cruce: art. 4.Cinco.2.a) es proporcional también en la categoría especial: 1 − 0,01/4.000.]
  assertion result.special_category_deduction_coefficient = 0.0000025
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 22. Categoría especial: techo exacto (35.000,00)

35.000,00 no es superior a 35.000,00 → límite cumplido; 100 × (1 − 4.000/4.000) = 0 %,
coeficiente 0.

```catala
#[test]
declaration scope Test_Valencia_Limites_Especial_Individual_Techo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Especial_Individual_Techo:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $15,000.00
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 0.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 23. Categoría especial: un céntimo por encima del techo (35.000,01)

35.000,01 > 35.000,00 → límite incumplido, coeficiente 0. El escalón de renta alta (54.000,00)
sigue cumplido con coeficiente 1: los tres escalones son independientes.

```catala
#[test]
declaration scope Test_Valencia_Limites_Especial_Individual_Sobre_Techo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Especial_Individual_Sobre_Techo:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $15,000.01
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = false
  assertion result.special_category_deduction_coefficient = 0.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```


## 5. Categoría especial — tributación conjunta (54.000,00 / 58.000,00)

### 24. Categoría especial conjunta: un céntimo por debajo de 54.000,00 (53.999,99)

Art. 4.Cinco.2, párrafo primero: «inferior a 54.000 euros, en tributación conjunta» →
coeficiente 1; el techo es 58.000,00 (art. 4.Cuatro, párrafo segundo). La misma suma ya excede
el límite general conjunto de 47.000,00 (coeficiente 0 en ese escalón).

```catala
#[test]
declaration scope Test_Valencia_Limites_Especial_Conjunta_Bajo_Suelo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Especial_Conjunta_Bajo_Suelo:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $13,999.99
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 25. Categoría especial conjunta: suelo exacto (54.000,00)

1 − (54.000,00 − 54.000,00) / 4.000 = 1. En 54.000,00 arranca también el escalón de renta
alta individual, pero aquí la modalidad es conjunta y ese escalón tiene su propio suelo de
72.000,00: su coeficiente es 1.

```catala
#[test]
declaration scope Test_Valencia_Limites_Especial_Conjunta_Suelo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Especial_Conjunta_Suelo:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $14,000.00
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 26. Categoría especial conjunta: un céntimo por encima del suelo (54.000,01)

1 − 0,01/4.000 = 399.999/400.000 = 0,9999975 exacto.

```catala
#[test]
declaration scope Test_Valencia_Limites_Especial_Conjunta_Sobre_Suelo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Especial_Conjunta_Sobre_Suelo:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $14,000.01
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = true
  # [Corregido por el Integrador en el cruce: art. 4.Cinco.2.a) es proporcional también en la categoría especial: 1 − 0,01/4.000.]
  assertion result.special_category_deduction_coefficient = 0.9999975
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 27. Categoría especial conjunta: mitad del tramo (56.000,00)

1 − (56.000,00 − 54.000,00) / 4.000 = 1 − 2.000/4.000 = 0,5.

```catala
#[test]
declaration scope Test_Valencia_Limites_Especial_Conjunta_Mitad:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Especial_Conjunta_Mitad:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $16,000.00
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = true
  # [Corregido por el Integrador en el cruce: el caso copiaba la aserción de «un céntimo por encima del suelo».]
  assertion result.special_category_deduction_coefficient = 0.5
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 28. Categoría especial conjunta: un céntimo por debajo del techo (57.999,99)

1 − 3.999,99/4.000 = 1/400.000 = 0,0000025, acotado en (0, 0,0001).

```catala
#[test]
declaration scope Test_Valencia_Limites_Especial_Conjunta_Bajo_Techo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Especial_Conjunta_Bajo_Techo:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $17,999.99
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = true
  # [Corregido por el Integrador en el cruce: art. 4.Cinco.2.a) es proporcional también en la categoría especial: 1 − 0,01/4.000.]
  assertion result.special_category_deduction_coefficient = 0.0000025
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 29. Categoría especial conjunta: techo exacto (58.000,00)

58.000,00 no es superior a 58.000,00 → límite cumplido; 100 × (1 − 4.000/4.000) = 0 %,
coeficiente 0.

```catala
#[test]
declaration scope Test_Valencia_Limites_Especial_Conjunta_Techo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Especial_Conjunta_Techo:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $18,000.00
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 0.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 30. Categoría especial conjunta: un céntimo por encima del techo (58.000,01)

58.000,01 > 58.000,00 → límite incumplido, coeficiente 0.

```catala
#[test]
declaration scope Test_Valencia_Limites_Especial_Conjunta_Sobre_Techo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Especial_Conjunta_Sobre_Techo:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $18,000.01
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = false
  assertion result.special_category_deduction_coefficient = 0.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```


## 6. Letras ac), ad) y ae) — tributación individual (54.000,00 / 60.000,00)

### 31. Renta alta: un céntimo por debajo de 54.000,00 (53.999,99)

Letras ac), ad) y ae) del art. 4.Uno: «no sea superior a 60.000 euros en tributación individual
y a 78.000 euros en caso de tributación conjunta. Los límites de deducción se aplicarán a los
contribuyentes cuya suma … sea inferior a 54.000 euros, en tributación individual». En 53.999,99
el límite se cumple y el coeficiente es 1. Los otros dos escalones ya están agotados (la suma
supera 30.000,00 y 35.000,00): sus coeficientes son 0.

```catala
#[test]
declaration scope Test_Valencia_Limites_Renta_Alta_Individual_Bajo_Suelo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Renta_Alta_Individual_Bajo_Suelo:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $13,999.99
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = false
  assertion result.special_category_deduction_coefficient = 0.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 32. Renta alta: suelo exacto (54.000,00)

1 − (54.000,00 − 54.000,00) / 6.000 = 1. El divisor es 6.000 porque 60.000,00 − 54.000,00 =
6.000.

```catala
#[test]
declaration scope Test_Valencia_Limites_Renta_Alta_Individual_Suelo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Renta_Alta_Individual_Suelo:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $14,000.00
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = false
  assertion result.special_category_deduction_coefficient = 0.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 33. Renta alta: un céntimo por encima del suelo (54.000,01)

1 − 0,01/6.000 = 1 − 1/600.000 = 599.999/600.000 = 0,99999833…, acotado en (0,9999, 1).

```catala
#[test]
declaration scope Test_Valencia_Limites_Renta_Alta_Individual_Sobre_Suelo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Renta_Alta_Individual_Sobre_Suelo:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $14,000.01
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = false
  assertion result.special_category_deduction_coefficient = 0.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient > 0.9999 and result.high_income_deduction_coefficient < 1.0
```

### 34. Renta alta: primer cuarto del tramo (55.500,00)

1 − (55.500,00 − 54.000,00) / 6.000 = 1 − 1.500/6.000 = 0,75.

```catala
#[test]
declaration scope Test_Valencia_Limites_Renta_Alta_Individual_Cuarto:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Renta_Alta_Individual_Cuarto:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $15,500.00
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = false
  assertion result.special_category_deduction_coefficient = 0.0
  assertion result.high_income_limit_met = true
  # [Corregido por el Integrador en el cruce: el caso copiaba la aserción de «un céntimo por encima del suelo».]
  assertion result.high_income_deduction_coefficient = 0.75
```

### 35. Renta alta: un céntimo por debajo del techo (59.999,99)

1 − 5.999,99/6.000 = 0,01/6.000 = 1/600.000 = 0,00000166…, acotado en (0, 0,0001).

```catala
#[test]
declaration scope Test_Valencia_Limites_Renta_Alta_Individual_Bajo_Techo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Renta_Alta_Individual_Bajo_Techo:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $19,999.99
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = false
  assertion result.special_category_deduction_coefficient = 0.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient > 0.0 and result.high_income_deduction_coefficient < 0.0001
```

### 36. Renta alta: techo exacto (60.000,00)

«no sea superior a 60.000 euros» → límite cumplido en 60.000,00; 100 × (1 − 6.000/6.000) = 0 %,
coeficiente 0.

```catala
#[test]
declaration scope Test_Valencia_Limites_Renta_Alta_Individual_Techo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Renta_Alta_Individual_Techo:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = false
  assertion result.special_category_deduction_coefficient = 0.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 0.0
```

### 37. Renta alta: un céntimo por encima del techo (60.000,01)

60.000,01 > 60.000,00 → límite incumplido y coeficiente 0. Con este caso los tres escalones
quedan simultáneamente incumplidos.

```catala
#[test]
declaration scope Test_Valencia_Limites_Renta_Alta_Individual_Sobre_Techo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Renta_Alta_Individual_Sobre_Techo:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $20,000.01
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = false
  assertion result.special_category_deduction_coefficient = 0.0
  assertion result.high_income_limit_met = false
  assertion result.high_income_deduction_coefficient = 0.0
```


## 7. Letras ac), ad) y ae) — tributación conjunta (72.000,00 / 78.000,00)

### 38. Renta alta conjunta: un céntimo por debajo de 72.000,00 (71.999,99)

Letras ac), ad) y ae): «inferior a 72.000 euros, en tributación conjunta» → coeficiente 1; el
techo es 78.000,00.

```catala
#[test]
declaration scope Test_Valencia_Limites_Renta_Alta_Conjunta_Bajo_Suelo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Renta_Alta_Conjunta_Bajo_Suelo:
  definition result.general_taxable_base equals $60,000.00
  definition result.savings_taxable_base equals $11,999.99
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = false
  assertion result.special_category_deduction_coefficient = 0.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 39. Renta alta conjunta: suelo exacto (72.000,00)

1 − (72.000,00 − 72.000,00) / 6.000 = 1.

```catala
#[test]
declaration scope Test_Valencia_Limites_Renta_Alta_Conjunta_Suelo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Renta_Alta_Conjunta_Suelo:
  definition result.general_taxable_base equals $60,000.00
  definition result.savings_taxable_base equals $12,000.00
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = false
  assertion result.special_category_deduction_coefficient = 0.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 40. Renta alta conjunta: un céntimo por encima del suelo (72.000,01)

1 − 0,01/6.000 = 599.999/600.000 = 0,99999833…, acotado en (0,9999, 1).

```catala
#[test]
declaration scope Test_Valencia_Limites_Renta_Alta_Conjunta_Sobre_Suelo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Renta_Alta_Conjunta_Sobre_Suelo:
  definition result.general_taxable_base equals $60,000.00
  definition result.savings_taxable_base equals $12,000.01
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = false
  assertion result.special_category_deduction_coefficient = 0.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient > 0.9999 and result.high_income_deduction_coefficient < 1.0
```

### 41. Renta alta conjunta: mitad del tramo (75.000,00)

1 − (75.000,00 − 72.000,00) / 6.000 = 1 − 3.000/6.000 = 0,5.

```catala
#[test]
declaration scope Test_Valencia_Limites_Renta_Alta_Conjunta_Mitad:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Renta_Alta_Conjunta_Mitad:
  definition result.general_taxable_base equals $60,000.00
  definition result.savings_taxable_base equals $15,000.00
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = false
  assertion result.special_category_deduction_coefficient = 0.0
  assertion result.high_income_limit_met = true
  # [Corregido por el Integrador en el cruce: el caso copiaba la aserción de «un céntimo por encima del suelo».]
  assertion result.high_income_deduction_coefficient = 0.5
```

### 42. Renta alta conjunta: un céntimo por debajo del techo (77.999,99)

1 − 5.999,99/6.000 = 1/600.000 = 0,00000166…, acotado en (0, 0,0001).

```catala
#[test]
declaration scope Test_Valencia_Limites_Renta_Alta_Conjunta_Bajo_Techo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Renta_Alta_Conjunta_Bajo_Techo:
  definition result.general_taxable_base equals $60,000.00
  definition result.savings_taxable_base equals $17,999.99
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = false
  assertion result.special_category_deduction_coefficient = 0.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient > 0.0 and result.high_income_deduction_coefficient < 0.0001
```

### 43. Renta alta conjunta: techo exacto (78.000,00)

78.000,00 no es superior a 78.000,00 → límite cumplido; coeficiente 0.

```catala
#[test]
declaration scope Test_Valencia_Limites_Renta_Alta_Conjunta_Techo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Renta_Alta_Conjunta_Techo:
  definition result.general_taxable_base equals $60,000.00
  definition result.savings_taxable_base equals $18,000.00
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = false
  assertion result.special_category_deduction_coefficient = 0.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 0.0
```

### 44. Renta alta conjunta: un céntimo por encima del techo (78.000,01)

78.000,01 > 78.000,00 → límite incumplido y coeficiente 0.

```catala
#[test]
declaration scope Test_Valencia_Limites_Renta_Alta_Conjunta_Sobre_Techo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Renta_Alta_Conjunta_Sobre_Techo:
  definition result.general_taxable_base equals $60,000.00
  definition result.savings_taxable_base equals $18,000.01
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = false
  assertion result.special_category_deduction_coefficient = 0.0
  assertion result.high_income_limit_met = false
  assertion result.high_income_deduction_coefficient = 0.0
```


## 8. Art. 7: los umbrales son por declaración y no se multiplican

### 45. Art. 7: 30.000,00 en tributación conjunta no agota el límite general

Art. 7: «los importes y límites cuantitativos de las deducciones en la cuota autonómica
establecidos a efectos de la tributación individual se aplicarán en idéntica cuantía en la
tributación conjunta, sin que proceda su elevación o multiplicación». La regla impide duplicar
los umbrales por el número de miembros, no iguala los de la conjunta con los de la individual:
el art. 4.Cuatro fija para la conjunta 47.000,00, 58.000,00 y 78.000,00, y 30.000,00 queda por
debajo de los tres suelos conjuntos (44.000,00, 54.000,00 y 72.000,00). Coeficientes 1.

```catala
#[test]
declaration scope Test_Valencia_Limites_Art_Siete_Conjunta_Treinta_Mil:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Art_Siete_Conjunta_Treinta_Mil:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 1.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 46. Los mismos 40.000,00 en tributación individual

Las mismas bases que el caso siguiente, en individual: 40.000,00 supera 30.000,00 y 35.000,00
(coeficientes 0) y no llega a 54.000,00 (coeficiente 1). Es el contraste que prueba que el
módulo lee `filing_mode` y no aplica un único juego de umbrales.

```catala
#[test]
declaration scope Test_Valencia_Limites_Art_Siete_Individual_Cuarenta_Mil:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Art_Siete_Individual_Cuarenta_Mil:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = false
  assertion result.special_category_deduction_coefficient = 0.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 47. Los mismos 40.000,00 en tributación conjunta

En conjunta los suelos son 44.000,00, 54.000,00 y 72.000,00: 40.000,00 está por debajo de los
tres, de modo que los tres límites se cumplen con coeficiente 1.

```catala
#[test]
declaration scope Test_Valencia_Limites_Art_Siete_Conjunta_Cuarenta_Mil:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Art_Siete_Conjunta_Cuarenta_Mil:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 1.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 48. Conjunta en 60.000,00: sólo el escalón de renta alta sobrevive

60.000,00 > 47.000,00 y > 58.000,00 (escalones general y especial incumplidos, coeficiente 0)
y < 72.000,00 (escalón de renta alta cumplido con coeficiente 1). Si los umbrales conjuntos se
hubieran duplicado, los tres serían ciertos.

```catala
#[test]
declaration scope Test_Valencia_Limites_Art_Siete_Conjunta_Sesenta_Mil:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Art_Siete_Conjunta_Sesenta_Mil:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = false
  assertion result.deduction_amount_coefficient = 0.0
  assertion result.special_category_income_limit_met = false
  assertion result.special_category_deduction_coefficient = 0.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```


## 9. `negative_money`: bases liquidables negativas

### 49. Base general negativa aislada (-10.000,00)

Clase `negative_money`: un importe negativo literal. La suma es −10.000,00, que no supera
ningún umbral, así que los tres límites se cumplen. La fórmula daría 1 − (−37.000/3.000) > 1 y
se acota en 1 (el coeficiente se publica en [0, 1]): coeficiente 1 en los tres escalones.

```catala
#[test]
declaration scope Test_Valencia_Limites_Base_Negativa_Ambas:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Base_Negativa_Ambas:
  definition result.general_taxable_base equals -$10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 1.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 50. Base general negativa compensada con la del ahorro (-1.000,00 + 5.000,00 = 4.000,00)

La suma es 4.000,00: positiva y por debajo de los tres suelos. Coeficientes 1. El signo de la
base general no se recorta (ADR 003 §4.1), la suma es la que decide.

```catala
#[test]
declaration scope Test_Valencia_Limites_Base_Negativa_Compensada:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Base_Negativa_Compensada:
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 1.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 51. Base del ahorro negativa (26.000,00 − 10.000,00 = 16.000,00)

La suma es 16.000,00, por debajo de 27.000,00: coeficientes 1 en los tres escalones.

```catala
#[test]
declaration scope Test_Valencia_Limites_Ahorro_Negativo:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Ahorro_Negativo:
  definition result.general_taxable_base equals $26,000.00
  definition result.savings_taxable_base equals -$10,000.00
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 1.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 52. Base negativa en tributación conjunta (-5.000,00 − 5.000,00 = -10.000,00)

Suma −10.000,00 en conjunta: los tres límites conjuntos se cumplen y los tres coeficientes se
acotan en 1.

```catala
#[test]
declaration scope Test_Valencia_Limites_Base_Negativa_Conjunta:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Base_Negativa_Conjunta:
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals -$5,000.00
  definition result.filing_mode equals Joint
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 1.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

### 53. Una base general por encima del techo compensada con el ahorro (30.000,01 − 13.001,99 = 17.000,00)

La base general supera por sí sola el techo de 30.000,00, pero el art. 4.Cuatro y Cinco miden
«la suma de la base liquidable general y de la base liquidable del ahorro»: 17.000,00 → límites
cumplidos y coeficientes 1 en los tres escalones. El módulo no puede mirar la base general
aislada.

```catala
#[test]
declaration scope Test_Valencia_Limites_Ahorro_Negativo_Oculta_Exceso:
  output result scope Valencia_deduction_limits.ValenciaDeductionsIncomeLimits

scope Test_Valencia_Limites_Ahorro_Negativo_Oculta_Exceso:
  definition result.general_taxable_base equals $30,000.01
  definition result.savings_taxable_base equals -$13,000.01
  definition result.filing_mode equals Individual
  assertion result.general_income_limit_met = true
  assertion result.deduction_amount_coefficient = 1.0
  assertion result.special_category_income_limit_met = true
  assertion result.special_category_deduction_coefficient = 1.0
  assertion result.high_income_limit_met = true
  assertion result.high_income_deduction_coefficient = 1.0
```

## 10. Clases de entrada del ticket

- **`negative_money` — cubierta.** Casos 49 a 53: base general negativa aislada, base general negativa
  compensada con la del ahorro, base del ahorro negativa, las dos negativas en conjunta y una base
  general por encima del techo compensada con un ahorro negativo. El signo no se recorta (ADR 003
  §4.1) y la suma negativa deja los tres límites cumplidos con coeficiente acotado en 1.
- **`zero_divisor` — no aplicable.** El módulo sólo divide por las tres amplitudes legales —3.000,
  4.000 y 6.000 euros—, que son constantes del texto y nunca cero: ni el ticket declara
  `zero_divisor_fields` ni hay una entrada del llamador que pueda anular un denominador. No hay
  cociente por una base que pueda valer cero.
- **`empty_and_singleton_list` — no aplicable.** Las dos bases y la modalidad de tributación son
  escalares; el *scope* no recibe listas.
- **`boundary_dates` — no aplicable.** El *scope* no recibe ni calcula fechas: los umbrales del art.
  4.Cuatro y del art. 4.Cinco son importes, no plazos, y el devengo entra por otros módulos.

Que tres de las cuatro clases no apliquen es una consecuencia del contrato congelado, no una omisión:
si la spec incorpora una entrada de lista o una fecha, este fichero tendrá que crecer con ellas.

## 11. Lectura de los casos y qué se escala

Los casos con coeficiente exacto (`1.0`, `0.5`, `0.75`, `0.9999975`, `0.0`) se comparan por igualdad;
los que tienen expansión decimal periódica —`299.999/300.000`, `1/300.000`, `1/3`, `599.999/600.000` y
`1/600.000`, todos en las fronteras `u ± 0,01` de la minoración— se acotan por los dos lados con el
margen que deja la fracción exacta, que está escrita en el comentario de cada caso. Una
implementación que redondee el coeficiente a cuatro decimales sigue pasando esos casos; una que lo
publique en escala 0–100, que olvide acotarlo en `[0, 1]` o que lea la base general aislada en vez de
la suma, no.

Las tres parejas de salidas son independientes por construcción: un contribuyente de categoría
especial con 32.000,00 euros de suma tiene el escalón general agotado y el especial al 75 % (caso 20),
y uno de 40.000,00 euros en individual tiene los dos primeros agotados y el de renta alta intacto
(caso 46). El consumidor elige el escalón por la letra de la deducción y la categoría de la familia
—art. 4.Cuatro, párrafo primero frente al segundo—, no el módulo: por eso las tres parejas se publican
a la vez y este fichero fija los tres valores en cada caso.
