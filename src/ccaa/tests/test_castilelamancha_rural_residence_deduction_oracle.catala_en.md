> Using CastileLaMancha_rural_residence_deduction

# Tests (Oracle) — W2-CM-10 Deducción por residencia habitual en zonas rurales (art. 12 bis)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el
módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md` (BOE-A-2014-1368, commit
`48d5294f256160c6c3bca73b014a17696f623da0`), artículo 12 bis, líneas 457-482, y disposición
adicional segunda, líneas 1184-1192. La interfaz que se prueba es la `catala-metadata` congelada por
el Planner en `docs/wave2_backlog/castilla_la_mancha.json`, con huella
`7b9713bb87c5b15bf05f5b0a2cd2532b3433ab2f85b9bf4bbab8b9903fb5b36e`.

## 0. Texto del artículo (cita literal)

**Artículo 12 bis. Deducción por residencia habitual en zonas rurales.**

1\. Los contribuyentes que teniendo su residencia habitual en alguno de los municipios incluidos en
las zonas a que se refieren los artículos 12 y 13 de la Ley 2/2021, de 7 de mayo, de Medidas
Económicas, Sociales y Tributarias frente a la Despoblación y para el Desarrollo del Medio Rural en
Castilla-La Mancha, cumplan además el requisito de estancia efectiva en el mismo en los términos
previstos en el artículo 5 de la ley antes citada, podrán aplicarse en la cuota íntegra autonómica la
que corresponda de las siguientes deducciones:

a) Por residencia habitual en un municipio incluido en una zona de intensa despoblación:

– Si el municipio tiene una población inferior a 2.000 habitantes: 20 %.

– Si el municipio tiene una población igual o superior a 2.000 e inferior a 5.000 habitantes: 15 %.

b) Por residencia habitual en un municipio incluido en una zona de extrema despoblación:

– Si el municipio tiene una población inferior a 2.000 habitantes: 25 %.

– Si el municipio tiene una población igual o superior a 2.000 e inferior a 5.000 habitantes: 20 %.

c) Por residencia habitual en un municipio incluido en una zona en riesgo de despoblación:

– Si el municipio tiene una población inferior a 2.000 habitantes: 15 %.

– Si el municipio tiene una población igual o superior a 2.000 e inferior a 5.000 habitantes: 10 %.

2\. El incumplimiento de cualquiera de los requisitos indicados en el apartado anterior dará lugar a
la integración de las cantidades deducidas en la cuota íntegra autonómica del ejercicio en que se
produzca el incumplimiento, con los correspondientes intereses de demora.

Disposición adicional segunda (población que se toma como dato), líneas 1184-1186, cita literal:

```text
A efectos de aplicación de las deducciones previstas en los artículos 12 bis, 12 ter y 12 quater se tomará como población de los municipios la que, conforme a su respectivo padrón municipal, tuvieran a 1 de enero de cada año.
```

## 1. Convenciones con las que se fijan los valores esperados

1. **La deducción es un único producto `decimal` convertido a `money` una sola vez** (ADR 003 §3.c.1
   y §3.d.1): `porcentaje × cuota íntegra autonómica`. El porcentaje entra como fracción del literal
   `%` (`20%` = 0,20). Ningún caso de este fichero encadena dos productos ni dos divisiones sobre
   `money`, así que el redondeo es único y al céntimo más próximo, **la mitad al alza** (§3.d.1).
2. **Sobre qué se aplica el porcentaje: la cuota íntegra autonómica.** El precepto no nombra la base
   («podrán aplicarse en la cuota íntegra autonómica la que corresponda de las siguientes
   deducciones: […] 20 %»); la lectura congelada —un porcentaje **de la cuota íntegra autonómica**—
   es la del Manual de Renta 2025 (nota del ticket y `open_doubts` D-CM-01 del Planner). Todos los
   casos pasan `regional_gross_tax` con ese significado.
3. **Desigualdades** (ADR 003 §1.1 y §1.2). El propio precepto cierra los dos extremos de la segunda
   franja, de modo que no hay nada que interpretar:
   - «inferior a 2.000 habitantes» → `municipality_population < 2000`: **1.999 entra y 2.000 no**.
   - «igual o superior a 2.000 e inferior a 5.000 habitantes» → `municipality_population >= 2000` y
     `< 5000`: **2.000 entra y 5.000 no**.
   - Por encima de la segunda franja el precepto no fija porcentaje alguno: un municipio de 5.000 o
     más habitantes de una zona de despoblación **no tiene deducción** (§5, §6 y §7). Es la lectura
     literal del cierre superior «e inferior a 5.000» y del artículo 12 ter.a), que dice
     expresamente «y que la población del mismo sea inferior a 5.000 habitantes» para la deducción
     vecina.
4. **La población es un número entero de habitantes del padrón** (disposición adicional segunda): el
   llamador entrega `municipality_population` ya resuelto y con el padrón a 1 de enero del año de
   devengo. Por eso las fronteras se prueban en habitantes exactos (1.999 / 2.000 / 2.001 y 4.999 /
   5.000 / 5.001), sin céntimos: no hay `u − 0,01` que probar sobre un entero.
5. **La clasificación de la zona es del llamador y exactamente una de las tres es cierta** (contrato
   de la `catala-metadata`). Cada caso enciende **una sola** bandera y las otras dos van en `false`.
   Los casos con dos banderas a la vez están fuera del contrato del llamador y no se asertan aquí: la
   `catala-metadata` congelada no declara `label` ni `exception` que ordene ese supuesto.
6. **El suelo `$0` se aplica a cada sumando por separado** (ADR 003 §4.1: toda deducción en cuota es
   una minoración y su importe nunca es negativo): `own_deduction` y
   `joint_filing_other_spouse_deduction` se acotan cada uno en `$0` **antes** de sumarse (§8 y §9).
7. **La suma de la tributación conjunta no se recalcula**: `joint_filing_other_spouse_deduction` es
   la deducción que ya corresponde al otro cónyuge, calculada por el llamador (manual de Renta 2025,
   comentario de la `catala-metadata`), y vale `$0` cuando los dos cónyuges residen en la misma zona.
   Este fichero no vuelve a aplicar porcentaje sobre ella.
8. **Lo que este ticket no tiene**, y por eso no se prueba aquí (queda anotado para la auditoría
   *streaming*):
   - **No hay escala autonómica ni base liquidable**: los tramos del art. 13 bis y la coherencia de la
     columna «cuota íntegra» del cuadro del BOE son del oráculo de `W2-CM-01`
     (`src/ccaa/tests/test_castilelamancha_scale_oracle.catala_en.md`). Aquí la cuota íntegra
     autonómica entra como dato (`regional_gross_tax`).
   - **No hay listas ni divisores** (`edge_classes` del ticket: solo `negative_money` y
     `zero_divisor_fields: []`): ni `empty_and_singleton_list` ni `zero_divisor` tienen evidencia que
     aportar.
   - **No hay fechas**: el *scope* no recibe ninguna, así que `boundary_dates` tampoco procede.
   - **No hay `label` ni `exception`**: el art. 12 bis.1 es una escalera de porcentajes sobre datos
     del llamador, sin supuestos en conflicto. El art. 12 bis.2 (integración de lo deducido con
     intereses de demora cuando se incumplen los requisitos) es una regularización del llamador y no
     se modela en el cálculo del ejercicio.

## 2. Cálculo a mano de los seis porcentajes del art. 12 bis.1

Con la cuota de control del ADR 007 §9, `regional_gross_tax = $2,207.00`:

| Zona | Población | Letra | Porcentaje | Producto exacto | Esperado |
| :--- | ---: | :--- | ---: | ---: | ---: |
| intensa | 1.500 | a), guion 1.º | 20 % | 2.207,00 × 0,20 = 441,4000 | `$441.40` |
| intensa | 3.500 | a), guion 2.º | 15 % | 2.207,00 × 0,15 = 331,0500 | `$331.05` |
| extrema | 1.500 | b), guion 1.º | 25 % | 2.207,00 × 0,25 = 551,7500 | `$551.75` |
| extrema | 3.500 | b), guion 2.º | 20 % | 2.207,00 × 0,20 = 441,4000 | `$441.40` |
| riesgo | 1.500 | c), guion 1.º | 15 % | 2.207,00 × 0,15 = 331,0500 | `$331.05` |
| riesgo | 3.500 | c), guion 2.º | 10 % | 2.207,00 × 0,10 = 220,7000 | `$220.70` |

La primera fila es el caso de control del ADR 007 §9 y los seis productos son exactos al céntimo, así
que la tabla no depende del redondeo. Los porcentajes se discriminan entre sí sin ambigüedad: 25 %
solo aparece en la zona de extrema despoblación y 10 % solo en la de riesgo.

## 3. Fronteras de la población: 2.000 y 5.000 habitantes

Con `$2,207.00` de cuota íntegra autonómica, el porcentaje cambia en cada frontera:

| Población | Zona intensa (20 % → 15 %) | Zona extrema (25 % → 20 %) | Zona riesgo (15 % → 10 %) |
| ---: | ---: | ---: | ---: |
| 1.999 (u − 1) | 20 % → `$441.40` | 25 % → `$551.75` | 15 % → `$331.05` |
| 2.000 (u) | 15 % → `$331.05` | 20 % → `$441.40` | 10 % → `$220.70` |
| 2.001 (u + 1) | 15 % → `$331.05` | 20 % → `$441.40` | 10 % → `$220.70` |

| Población | Zona intensa (15 % → sin deducción) | Zona extrema (20 % → sin deducción) | Zona riesgo (10 % → sin deducción) |
| ---: | ---: | ---: | ---: |
| 4.999 (u − 1) | 15 % → `$331.05` | 20 % → `$441.40` | 10 % → `$220.70` |
| 5.000 (u) | sin porcentaje → `$0.00` | sin porcentaje → `$0.00` | sin porcentaje → `$0.00` |
| 5.001 (u + 1) | sin porcentaje → `$0.00` | sin porcentaje → `$0.00` | sin porcentaje → `$0.00` |

Las dos columnas laterales de la segunda tabla (extrema y riesgo a 5.001) se prueban en un solo caso
por columna, porque a partir de 5.000 el resultado ya no depende del porcentaje: no hay porcentaje.

## 4. Céntimos, importes grandes y redondeo único

| Cuota íntegra | Zona / población | Porcentaje | Producto exacto | Esperado |
| ---: | :--- | ---: | ---: | ---: |
| `$1,234.56` | extrema / 1.500 | 25 % | 308,6400 | `$308.64` |
| `$1,234.56` | intensa / 1.500 | 20 % | 246,9120 → 246,91 | `$246.91` |
| `$1,234.56` | riesgo / 3.500 | 10 % | 123,4560 → 123,46 | `$123.46` |
| `$9,999.99` | extrema / 1.500 | 25 % | 2.499,9975 → 2.500,00 | `$2,500.00` |
| `$9,999.99` | riesgo / 3.500 | 10 % | 999,9990 → 1.000,00 | `$1,000.00` |
| `$100,000.00` | extrema / 1.500 | 25 % | 25.000,0000 | `$25,000.00` |
| `$100,000.00` | riesgo / 3.500 | 10 % | 10.000,0000 | `$10,000.00` |

Las cuatro filas con fracción de céntimo (246,9120 · 123,4560 · 2.499,9975 · 999,9990) son las que
prueban que el redondeo es **único y al final**: redondear dos veces o truncar daría 246,91 → 246,91
(sin diferencia), pero 2.499,9975 truncado daría `$2,499.99` y 999,9990 truncado `$999.99`.

## 5. `$0` en `$0` y en `$0.01`

| Cuota íntegra | Zona / población | Porcentaje | Producto exacto | Esperado |
| ---: | :--- | ---: | ---: | ---: |
| `$0.00` | intensa / 1.500 | 20 % | 0,0000 | `$0.00` |
| `$0.01` | intensa / 1.500 | 20 % | 0,0020 → 0,00 | `$0.00` |
| `$0.10` | intensa / 1.500 | 20 % | 0,0200 | `$0.02` |
| `$0.10` | extrema / 1.500 | 25 % | 0,0250 → 0,03 (mitad al alza) | `$0.03` |

La última fila es la que discrimina la dirección del redondeo de `money` (ADR 003 §3.d.1: al céntimo
más próximo, mitad **alejándose de cero**): truncar daría `$0.02`.

## 6. Importes negativos (`negative_money`) y el suelo `$0` de cada sumando

| Cuota íntegra | Otro cónyuge | Zona / población | Cálculo | Esperado |
| ---: | ---: | :--- | :--- | ---: |
| `-$2,207.00` | `$0.00` | intensa / 1.500 | max(0; −441,40) = 0 | `$0.00` |
| `-$2,207.00` | `$0.00` | extrema / 1.500 | max(0; −551,75) = 0 | `$0.00` |
| `-$0.01` | `$0.00` | riesgo / 1.500 | max(0; −0,0015) = 0 | `$0.00` |
| `$2,207.00` | `-$100.00` | intensa / 1.500 | 441,40 + max(0; −100,00) = 441,40 | `$441.40` |
| `-$2,207.00` | `$100.00` | intensa / 1.500 | max(0; −441,40) + 100,00 = 100,00 | `$100.00` |
| `-$2,207.00` | `-$100.00` | extrema / 1.500 | 0 + 0 = 0 | `$0.00` |

Las filas 4 y 5 fijan que el suelo es de **cada sumando** y no de la suma (ADR 003 §4.1): acotar la
suma daría `$341.40` en la fila 4 (441,40 − 100,00) y `$0.00` en la fila 5 (max(0; −441,40 + 100,00)),
que no es lo que dice la regla.

## 7. Caso que fija la exclusión del cuarto supuesto del Manual (ADR 007 §9)

Un municipio de 1.500 habitantes de una «zona rural intermedia con predominio de la actividad
agrícola» (letra D) del Manual de Renta 2025) llega al *scope* con las tres banderas en `false`, porque
el art. 12 bis.1 no lo regula: `$0.00`. El 15 % que el Manual publica para ese supuesto serían
`0,15 × 2.207,00 = 331,05`, importe que el modelo no produce y no debe producir.

## 8. Tributación conjunta: suma de las deducciones de los dos cónyuges

| Cuota íntegra | Otro cónyuge | Zona / población | Cálculo | Esperado |
| ---: | ---: | :--- | :--- | ---: |
| `$2,207.00` | `$100.00` | intensa / 1.500 | 441,40 + 100,00 | `$541.40` |
| `$2,207.00` | `$551.75` | extrema / 1.500 | 551,75 + 551,75 | `$1,103.50` |
| `$2,207.00` | `$0.00` | riesgo / 1.500 | 331,05 + 0 | `$331.05` |
| `$1,234.56` | `$100.00` | extrema / 1.500 | 308,64 + 100,00 | `$408.64` |
| `$2,207.00` | `$331.05` | ninguna / 1.500 | 0 + 331,05 | `$331.05` |

La última fila es la de un cónyuge sin derecho (los tres booleanos en `false`) cuyo consorte sí lo
tiene: el *scope* no aporta nada y la deducción de la declaración es la que trae el llamador.

## 9. Caso de control del ADR 007 §9 — regla general del art. 12 bis.1.a)

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Control_Intense_Below_2000_441_40:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Control_Intense_Below_2000_441_40:
  # Caso de control del ADR 007 §9: zona de intensa despoblación, 1.500 habitantes (< 2.000) →
  # 20 % × 2.207,00 = 441,40.
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $441.40
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Intense_Interval_331_05:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Intense_Interval_331_05:
  # Art. 12 bis.1.a), guion 2.º: 3.500 habitantes (>= 2.000 y < 5.000) → 15 % × 2.207,00 = 331,05.
  definition result.municipality_population equals 3500
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $331.05
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Extreme_Below_2000_551_75:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Extreme_Below_2000_551_75:
  # Art. 12 bis.1.b), guion 1.º: 1.500 habitantes → 25 % × 2.207,00 = 551,75.
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals true
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $551.75
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Extreme_Interval_441_40:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Extreme_Interval_441_40:
  # Art. 12 bis.1.b), guion 2.º: 3.500 habitantes → 20 % × 2.207,00 = 441,40.
  definition result.municipality_population equals 3500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals true
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $441.40
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Risk_Below_2000_331_05:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Risk_Below_2000_331_05:
  # Art. 12 bis.1.c), guion 1.º: 1.500 habitantes → 15 % × 2.207,00 = 331,05.
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals true
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $331.05
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Risk_Interval_220_70:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Risk_Interval_220_70:
  # Art. 12 bis.1.c), guion 2.º: 3.500 habitantes → 10 % × 2.207,00 = 220,70.
  definition result.municipality_population equals 3500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals true
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $220.70
```

## 10. Frontera de 2.000 habitantes (u − 1, u, u + 1)

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Population_1999_Intense_441_40:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Population_1999_Intense_441_40:
  # u − 1 de la frontera de 2.000: «inferior a 2.000 habitantes» → 20 % × 2.207,00 = 441,40.
  definition result.municipality_population equals 1999
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $441.40
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Population_2000_Intense_331_05:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Population_2000_Intense_331_05:
  # u de la frontera: «igual o superior a 2.000» → guion 2.º, 15 % × 2.207,00 = 331,05.
  definition result.municipality_population equals 2000
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $331.05
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Population_2001_Intense_331_05:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Population_2001_Intense_331_05:
  # u + 1: sigue en el guion 2.º, 15 % × 2.207,00 = 331,05.
  definition result.municipality_population equals 2001
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $331.05
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Population_1999_Extreme_551_75:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Population_1999_Extreme_551_75:
  # Extrema despoblación, u − 1: 25 % × 2.207,00 = 551,75.
  definition result.municipality_population equals 1999
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals true
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $551.75
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Population_2000_Extreme_441_40:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Population_2000_Extreme_441_40:
  # Extrema despoblación, u exacta: 20 % × 2.207,00 = 441,40 (no el 25 % del tramo inferior).
  definition result.municipality_population equals 2000
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals true
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $441.40
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Population_2001_Extreme_441_40:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Population_2001_Extreme_441_40:
  # Extrema despoblación, u + 1: 20 % × 2.207,00 = 441,40.
  definition result.municipality_population equals 2001
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals true
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $441.40
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Population_1999_Risk_331_05:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Population_1999_Risk_331_05:
  # Riesgo de despoblación, u − 1: 15 % × 2.207,00 = 331,05.
  definition result.municipality_population equals 1999
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals true
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $331.05
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Population_2000_Risk_220_70:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Population_2000_Risk_220_70:
  # Riesgo de despoblación, u exacta: 10 % × 2.207,00 = 220,70.
  definition result.municipality_population equals 2000
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals true
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $220.70
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Population_2001_Risk_220_70:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Population_2001_Risk_220_70:
  # Riesgo de despoblación, u + 1: 10 % × 2.207,00 = 220,70.
  definition result.municipality_population equals 2001
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals true
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $220.70
```

## 11. Frontera de 5.000 habitantes (u − 1, u, u + 1)

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Population_4999_Intense_331_05:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Population_4999_Intense_331_05:
  # u − 1 de la frontera de 5.000: sigue «inferior a 5.000» → 15 % × 2.207,00 = 331,05.
  definition result.municipality_population equals 4999
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $331.05
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Population_5000_Intense_0_00:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Population_5000_Intense_0_00:
  # u de la frontera de 5.000: «inferior a 5.000» lo excluye y el art. 12 bis.1 no fija porcentaje
  # para 5.000 o más habitantes → 0,00.
  definition result.municipality_population equals 5000
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Population_5001_Intense_0_00:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Population_5001_Intense_0_00:
  # u + 1: fuera de los dos guiones del art. 12 bis.1.a) → 0,00.
  definition result.municipality_population equals 5001
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Population_4999_Extreme_441_40:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Population_4999_Extreme_441_40:
  # Extrema despoblación, u − 1 de 5.000: 20 % × 2.207,00 = 441,40.
  definition result.municipality_population equals 4999
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals true
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $441.40
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Population_5000_Extreme_0_00:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Population_5000_Extreme_0_00:
  # Extrema despoblación, u de 5.000: sin porcentaje en el art. 12 bis.1.b) → 0,00.
  definition result.municipality_population equals 5000
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals true
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Population_4999_Risk_220_70:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Population_4999_Risk_220_70:
  # Riesgo de despoblación, u − 1 de 5.000: 10 % × 2.207,00 = 220,70.
  definition result.municipality_population equals 4999
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals true
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $220.70
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Population_5000_Risk_0_00:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Population_5000_Risk_0_00:
  # Riesgo de despoblación, u de 5.000: sin porcentaje en el art. 12 bis.1.c) → 0,00.
  definition result.municipality_population equals 5000
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals true
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Population_5001_Risk_0_00:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Population_5001_Risk_0_00:
  # u + 1 de 5.000: fuera de los dos guiones del art. 12 bis.1.c) → 0,00.
  definition result.municipality_population equals 5001
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals true
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $0.00
```

## 12. Poblaciones extremas del dato del padrón

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Population_Zero_441_40:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Population_Zero_441_40:
  # El guion 1.º no tiene suelo: 0 habitantes es «inferior a 2.000» → 20 % × 2.207,00 = 441,40.
  # No se acota la población en 1 porque la disposición adicional segunda remite al padrón y no fija
  # un mínimo legal.
  definition result.municipality_population equals 0
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $441.40
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Population_TenThousand_0_00:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Population_TenThousand_0_00:
  # 10.001 habitantes: muy por encima de la segunda franja, ningún porcentaje → 0,00.
  definition result.municipality_population equals 10001
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $0.00
```

## 13. Sin zona de despoblación: ni la deducción ni el cuarto supuesto del Manual

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_No_Zone_1500_0_00:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_No_Zone_1500_0_00:
  # Caso de exclusión del ADR 007 §9: municipio de 1.500 habitantes de una «zona rural intermedia
  # con predominio de la actividad agrícola» (letra D) del Manual), que el art. 12 bis.1 no regula.
  # Las tres banderas en false → 0,00 (el 15 % del Manual serían 331,05 y no se producen).
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_No_Zone_Huge_Tax_0_00:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_No_Zone_Huge_Tax_0_00:
  # Sin zona no hay deducción por mucha cuota que haya: 0,00 sobre 100.000,00.
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $100,000.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $0.00
```

## 14. Redondeo único al céntimo (un solo producto, una sola conversión)

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Rounding_Extreme_308_64:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Rounding_Extreme_308_64:
  # 1.234,56 × 0,25 = 308,6400 exactos → 308,64.
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals true
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $1,234.56
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $308.64
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Rounding_Intense_246_91:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Rounding_Intense_246_91:
  # 1.234,56 × 0,20 = 246,9120 → 246,91 (tercer decimal 2, baja).
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $1,234.56
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $246.91
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Rounding_Risk_123_46:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Rounding_Risk_123_46:
  # 1.234,56 × 0,10 = 123,4560 → 123,46 (tercer decimal 6, sube).
  definition result.municipality_population equals 3500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals true
  definition result.regional_gross_tax equals $1,234.56
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $123.46
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Rounding_Extreme_2500_00:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Rounding_Extreme_2500_00:
  # 9.999,99 × 0,25 = 2.499,9975 → 2.500,00 (redondeo único al final; truncar daría 2.499,99).
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals true
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $9,999.99
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $2,500.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Rounding_Risk_1000_00:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Rounding_Risk_1000_00:
  # 9.999,99 × 0,10 = 999,9990 → 1.000,00 (truncar daría 999,99).
  definition result.municipality_population equals 3500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals true
  definition result.regional_gross_tax equals $9,999.99
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Large_Tax_Extreme_25000_00:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Large_Tax_Extreme_25000_00:
  # 100.000,00 × 0,25 = 25.000,00 exactos. No hay tope en el art. 12 bis.
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals true
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $100,000.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $25,000.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Large_Tax_Risk_10000_00:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Large_Tax_Risk_10000_00:
  # 100.000,00 × 0,10 = 10.000,00 exactos.
  definition result.municipality_population equals 3500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals true
  definition result.regional_gross_tax equals $100,000.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $10,000.00
```

## 15. `$0` de la base: `$0`, `$0.01` y céntimos

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Tax_Zero_0_00:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Tax_Zero_0_00:
  # Cuota íntegra autonómica 0,00: 0,00 × 0,20 = 0,00.
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $0.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Tax_One_Cent_0_00:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Tax_One_Cent_0_00:
  # 0,01 × 0,20 = 0,0020 → 0,00.
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $0.01
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Tax_Ten_Cents_0_02:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Tax_Ten_Cents_0_02:
  # 0,10 × 0,20 = 0,0200 → 0,02: el porcentaje no se pierde por trabajar con céntimos.
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $0.10
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $0.02
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Tax_Ten_Cents_Half_Up_0_03:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Tax_Ten_Cents_Half_Up_0_03:
  # 0,10 × 0,25 = 0,0250: la mitad exacta se redondea alejándose de cero → 0,03 (ADR 003 §3.d.1).
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals true
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $0.10
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $0.03
```

## 16. `negative_money`: importes negativos y el suelo `$0` de cada sumando

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Negative_Tax_Intense_0_00:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Negative_Tax_Intense_0_00:
  # Cuota íntegra negativa: −2.207,00 × 0,20 = −441,40; una deducción en cuota nunca es negativa
  # (ADR 003 §4.1) → 0,00.
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals -$2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Negative_Tax_Extreme_0_00:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Negative_Tax_Extreme_0_00:
  # −2.207,00 × 0,25 = −551,75, acotado en 0,00.
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals true
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals -$2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Negative_Cent_Risk_0_00:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Negative_Cent_Risk_0_00:
  # −0,01 × 0,15 = −0,0015, acotado en 0,00: el suelo muerde ya en el primer céntimo.
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals true
  definition result.regional_gross_tax equals -$0.01
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Negative_Spouse_Intense_441_40:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Negative_Spouse_Intense_441_40:
  # El sumando del otro cónyuge se acota en 0,00 por separado (ADR 003 §4.1): la deducción es
  # 441,40 + max(0; −100,00) = 441,40 y no 341,40.
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals -$100.00
  assertion result.rural_residence_deduction = $441.40
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Negative_Own_Keeps_Spouse_100_00:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Negative_Own_Keeps_Spouse_100_00:
  # Propia acotada en 0,00 y la del consorte intacta: max(0; −441,40) + 100,00 = 100,00. Acotar la
  # suma daría 0,00, que no es la regla del sumando.
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals -$2,207.00
  definition result.joint_filing_other_spouse_deduction equals $100.00
  assertion result.rural_residence_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Both_Negative_Extreme_0_00:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Both_Negative_Extreme_0_00:
  # Los dos sumandos negativos se acotan por separado: 0,00 + 0,00 = 0,00.
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals true
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals -$2,207.00
  definition result.joint_filing_other_spouse_deduction equals -$100.00
  assertion result.rural_residence_deduction = $0.00
```

## 17. Tributación conjunta: suma de las deducciones de los dos cónyuges

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Joint_Intense_541_40:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Joint_Intense_541_40:
  # 20 % × 2.207,00 = 441,40 más los 100,00 del cónyuge = 541,40.
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $100.00
  assertion result.rural_residence_deduction = $541.40
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Joint_Extreme_1103_50:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Joint_Extreme_1103_50:
  # Los dos cónyuges en zona de extrema despoblación con menos de 2.000 habitantes, cada uno con su
  # 25 % de la misma cuota: 551,75 + 551,75 = 1.103,50.
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals true
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $551.75
  assertion result.rural_residence_deduction = $1,103.50
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Joint_Same_Zone_331_05:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Joint_Same_Zone_331_05:
  # Misma zona para los dos cónyuges: el llamador entrega 0,00 en el otro sumando (la deducción se
  # calcula una sola vez sobre la cuota de la declaración) → 15 % × 2.207,00 = 331,05.
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals true
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  assertion result.rural_residence_deduction = $331.05
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Joint_Rounded_Own_408_64:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Joint_Rounded_Own_408_64:
  # 1.234,56 × 0,25 = 308,64 más 100,00 = 408,64: el importe redondeado se suma, no se redondea
  # otra vez.
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals true
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $1,234.56
  definition result.joint_filing_other_spouse_deduction equals $100.00
  assertion result.rural_residence_deduction = $408.64
```
```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM10_Joint_No_Own_331_05:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_Oracle_CastileLaMancha_W2CM10_Joint_No_Own_331_05:
  # Cónyuge sin derecho (tres booleanos en false): el scope aporta 0,00 y la deducción de la
  # declaración es la del consorte, 331,05.
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $331.05
  assertion result.rural_residence_deduction = $331.05
```
