> Module CastileLaMancha_rural_residence_deduction
> Using Fiscal_types

# W2-CM-10 — Deducción por residencia habitual en zonas rurales (art. 12 bis)

El art. 12 bis devuelve al contribuyente una parte de la cuota íntegra autonómica cuando tiene su
residencia habitual —y acredita la estancia efectiva del art. 5 de la Ley 2/2021— en un municipio
de los delimitados como zona de despoblación. La cuantía no es una cifra fija: es una tabla de seis
porcentajes que cruza dos datos, la clase de zona (intensa, extrema o en riesgo de despoblación) y
la población del municipio, con dos escalones por clase (por debajo de 2.000 habitantes y desde
2.000 hasta por debajo de 5.000). Ni por encima de 5.000 habitantes ni sin ninguna de las tres
clases hay porcentaje en el precepto, y en los dos casos la deducción vale cero euros.

Texto copiado sin modificar de la norma fijada `CCAA_CASTILLA_LA_MANCHA` del `sources/MANIFEST.json`
(`sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md`, `BOE-A-2014-1368`, commit
`48d5294f256160c6c3bca73b014a17696f623da0`), líneas 457 a 479. Se omiten las dos notas `<small>`
de consolidación que acompañan al precepto en la fuente —el historial de reformas, que fecha la
redacción vigente con efectos desde el período impositivo iniciado el 1 de enero de 2022 y su
introducción por la Ley 2/2021—: son comentarios del editor y no texto articulado (`sources/README.md`),
y su forma de cita Markdown (`> <small>…`) choca con la directiva `>` con que Catala marca el módulo
y sus dependencias, igual que en `Aragon_investment_deductions`. El cuerpo del artículo se copia
byte a byte. La aplicación del importe a la cuota líquida autonómica y su suma con el resto de
deducciones de la comunidad son del ticket de cierre.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Solo se modelan las tres letras del precepto.** El Manual de Renta 2025 publica un cuarto
   supuesto —zonas rurales intermedias con predominio de la actividad agrícola, al 15 %— que no está
   en el texto fijado: el apartado 1 remite solo a los arts. 12 y 13 de la Ley 2/2021 y ni la
   definición de esa zona ni su porcentaje están en `sources/`, así que no entra en el modelo
   (ADR 007 §9). Un municipio de 1.500 habitantes de esa clase llega con los tres booleanos en
   `false` y la deducción es `$0.00`; el 15 % que el Manual publica para ese caso el módulo no lo
   produce y no debe producirlo.
2. **Cada escalón de población se lee con la desigualdad que el texto usa.** El primer escalón exige
   `< 2000` habitantes y el segundo `>= 2000 and < 5000` (ADR 003 §1.1), de modo que 2.000
   habitantes ya cobra el porcentaje del escalón alto y 5.000 no cobra ninguno. Un padrón negativo
   es un dato fuera de dominio del llamador y cae en el primer escalón por la propia comparación,
   sin corrección alguna (ADR 003 §4.4).
3. **La clasificación del municipio y su padrón los aporta el llamador.** Qué municipios delimitan
   las zonas de intensa y extrema despoblación (art. 12 de la Ley 2/2021) y las de riesgo (art. 13),
   la estancia efectiva del art. 5 y la población del padrón a 1 de enero del año de devengo son
   hechos que el llamador resuelve contra la norma vigente y el padrón (ADR 003 §4.2; la disposición
   adicional segunda de la Ley 8/2013, líneas 1186-1188 de `sources/`, fija qué padrón se toma). El
   `scope` recibe las tres clases como booleanos de los que exactamente uno es cierto: la exclusión
   mutua es precondición del llamador y no se enmascara (ADR 003 §4.4).
4. **Un solo redondeo (ADR 003 §3.d.1).** El porcentaje se aplica sobre la cuota en `decimal` y la
   conversión a `money` es la única de la cadena: no hay ningún producto ni división encadenados
   sobre `money` que redondeen a céntimos antes de tiempo.
5. **Suelo en `$0` en cada sumando por separado (ADR 003 §4.1).** Una cuota íntegra autonómica
   negativa o un importe negativo del cónyuge son datos fuera de dominio del llamador: cada uno baja
   hasta cero antes de sumarse, así que la deducción nunca es negativa.
6. **La tributación conjunta suma, no repite.** El Manual de Renta 2025 resuelve que, cuando un
   cónyuge reside en una zona que origina derecho y el otro no, o cuando residen en zonas rurales
   distintas, la deducción es la suma de las de cada contribuyente; cuando ambos residen en la misma
   zona la deducción se calcula una sola vez sobre la cuota de la declaración y el importe del
   cónyuge llega en `$0`. El `scope` recibe por eso el importe ya calculado del otro cónyuge y lo
   suma, en lugar de multiplicar por un contador de contribuyentes.
7. **El art. 12 bis.2 no entra en el cálculo del ejercicio.** La integración en la cuota íntegra
   autonómica de lo deducido cuando se incumple algún requisito, con intereses de demora, es una
   regularización de un ejercicio posterior que el llamador resuelve: el módulo calcula el derecho
   del período en que se cumplen los requisitos.

## Texto literal

### Artículo 12 bis. Deducción por residencia habitual en zonas rurales.

1\. Los contribuyentes que teniendo su residencia habitual en alguno de los municipios incluidos en las zonas a que se refieren los artículos 12 y 13 de la Ley 2/2021, de 7 de mayo, de Medidas Económicas, Sociales y Tributarias frente a la Despoblación y para el Desarrollo del Medio Rural en Castilla-La Mancha, cumplan además el requisito de estancia efectiva en el mismo en los términos previstos en el artículo 5 de la ley antes citada, podrán aplicarse en la cuota íntegra autonómica la que corresponda de las siguientes deducciones:

a) Por residencia habitual en un municipio incluido en una zona de intensa despoblación:

– Si el municipio tiene una población inferior a 2.000 habitantes: 20 %.

– Si el municipio tiene una población igual o superior a 2.000 e inferior a 5.000 habitantes: 15 %.

b) Por residencia habitual en un municipio incluido en una zona de extrema despoblación:

– Si el municipio tiene una población inferior a 2.000 habitantes: 25 %.

– Si el municipio tiene una población igual o superior a 2.000 e inferior a 5.000 habitantes: 20 %.

c) Por residencia habitual en un municipio incluido en una zona en riesgo de despoblación:

– Si el municipio tiene una población inferior a 2.000 habitantes: 15 %.

– Si el municipio tiene una población igual o superior a 2.000 e inferior a 5.000 habitantes: 10 %.

2\. El incumplimiento de cualquiera de los requisitos indicados en el apartado anterior dará lugar a la integración de las cantidades deducidas en la cuota íntegra autonómica del ejercicio en que se produzca el incumplimiento, con los correspondientes intereses de demora.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/castilla_la_mancha.json`, ticket
`W2-CM-10`, huella `7b9713bb87c5b15bf05f5b0a2cd2532b3433ab2f85b9bf4bbab8b9903fb5b36e`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CastileLaManchaRuralResidenceDeduction:
  # Art. 12 bis.1: la deducción es un porcentaje de la cuota íntegra autonómica que depende de la
  # zona de despoblación y de la población del municipio de residencia habitual (padrón a 1 de
  # enero del año de devengo, párrafo final del art. 9.2 por remisión del art. 12 bis).
  input municipality_population content integer
  # Art. 12 bis.1.a) a c): zonas de intensa despoblación y de extrema despoblación (art. 12 de la
  # Ley 2/2021) y zonas en riesgo de despoblación (art. 13 de la misma ley). Exactamente una de
  # las tres es cierta: la clasificación es del llamador.
  input intense_depopulation_zone content boolean
  input extreme_depopulation_zone content boolean
  input depopulation_risk_zone content boolean
  # Art. 73 LIRPF: cuota íntegra autonómica sobre la que se aplica el porcentaje (Manual de
  # Renta 2025: «El 20 por 100 de la cuota íntegra autonómica, si el municipio tiene una
  # población inferior a 2.000 habitantes»).
  input regional_gross_tax content money
  # Manual de Renta 2025: en tributación conjunta, cuando un cónyuge reside en una zona que
  # origina derecho y el otro no, o cuando residen en zonas rurales diferentes, la deducción es
  # la suma de las que correspondan a cada contribuyente. $0 cuando ambos residen en la misma
  # zona, porque entonces la deducción se calcula una sola vez sobre la cuota de la declaración.
  input joint_filing_other_spouse_deduction content money
  internal deduction_percentage content decimal
  internal own_deduction content money
  output rural_residence_deduction content money
```

## Contrato de las entradas

```text
-- municipality_population: habitantes del padrón del municipio de residencia habitual a 1 de enero del año de devengo (disposición adicional segunda de la Ley 8/2013, líneas 1186-1188 de sources/; art. 9.2 LIRPF por remisión del art. 12 bis). El módulo lo compara con 2.000 y con 5.000.
-- intense_depopulation_zone: cierto si el municipio figura en una zona de intensa despoblación (art. 12 de la Ley 2/2021, remitido por el art. 12 bis.1; esa ley no está fijada en sources/, así que la delimitación es del llamador).
-- extreme_depopulation_zone: cierto si el municipio figura en una zona de extrema despoblación (art. 12 de la Ley 2/2021, remitido por el art. 12 bis.1).
-- depopulation_risk_zone: cierto si el municipio figura en una zona en riesgo de despoblación (art. 13 de la Ley 2/2021, remitido por el art. 12 bis.1).
-- regional_gross_tax: cuota íntegra autonómica del art. 73 LIRPF, base sobre la que se aplica el porcentaje (Manual de Renta 2025: «El 20 por 100 de la cuota íntegra autonómica»).
-- joint_filing_other_spouse_deduction: importe que corresponde al otro cónyuge en tributación conjunta, ya calculado por el llamador con este mismo scope; $0 cuando ambos residen en la misma zona (Manual de Renta 2025).
```

## Implementación

```catala
scope CastileLaManchaRuralResidenceDeduction:
  # Art. 12 bis.1.a) a c): la tabla de los seis porcentajes, cada escalón leído con la desigualdad
  # que escribe su letra (ADR 003 §1.1) —menos de 2.000 habitantes es `< 2000`, y desde 2.000 hasta
  # menos de 5.000 es `>= 2000 and < 5000`—, y cada rama repite la clase de zona en lugar de anidar
  # un `else` sobre la población, para que ninguna condición niegue a otra letra. Las tres clases
  # llegan del llamador y exactamente una es cierta (ADR 003 §4.4). Sin ninguna de ellas, o con
  # 5.000 habitantes o más, el precepto no fija porcentaje alguno: la tabla devuelve 0,00 y la
  # deducción queda en `$0`, incluido el cuarto supuesto del Manual, que no se modela (ADR 007 §9).
  definition deduction_percentage equals
    (if intense_depopulation_zone
        and municipality_population < 2000 then 20%
     else if intense_depopulation_zone
        and municipality_population >= 2000
        and municipality_population < 5000 then 15%
     else if extreme_depopulation_zone
        and municipality_population < 2000 then 25%
     else if extreme_depopulation_zone
        and municipality_population >= 2000
        and municipality_population < 5000 then 20%
     else if depopulation_risk_zone
        and municipality_population < 2000 then 15%
     else if depopulation_risk_zone
        and municipality_population >= 2000
        and municipality_population < 5000 then 10%
     else 0.00)

  # Art. 12 bis.1: el porcentaje se aplica sobre la cuota íntegra autonómica. Un porcentaje nulo
  # —sin clase de zona o con un padrón de 5.000 habitantes o más— no da derecho a nada, así que la
  # deducción propia se declara con su `label` y el supuesto sin derecho se encadena como
  # `exception`, sin negar ninguna condición en la regla general (AGENTS.md §1.2 y ADR 003 §4.3).
  # La cadena se compone en `decimal` sobre la cuota acotada en `$0` —una cuota íntegra autonómica
  # negativa es un dato fuera de dominio del llamador (ADR 003 §4.1)— y la conversión a `money` es
  # la única de la cadena (ADR 003 §3.d.1).
  label own_deduction_art_12_bis
  exception no_right_to_own_deduction_art_12_bis
  definition own_deduction
  under condition deduction_percentage > 0.00
  consequence equals
    $1.00 * ((decimal of (Money.max of $0, (regional_gross_tax))) * deduction_percentage)

  # Art. 12 bis.1: sin clase de zona ni escalón de población aplicable no hay deducción; el importe
  # nulo es la consecuencia del supuesto, no un valor por defecto del cálculo.
  label no_right_to_own_deduction_art_12_bis
  definition own_deduction equals $0

  # Manual de Renta 2025: en tributación conjunta la deducción es la suma de la de cada
  # contribuyente —zonas distintas, o una con derecho y la otra sin él—, y el importe del otro
  # cónyuge entra ya calculado por el llamador; ambos en la misma zona llegan como `$0` porque la
  # deducción se calcula una sola vez sobre la cuota de la declaración. Cada sumando lleva su propio
  # suelo en `$0` (ADR 003 §4.1) y la suma de dos importes en `money` no vuelve a redondear.
  definition rural_residence_deduction equals
    own_deduction + (Money.max of $0, (joint_filing_other_spouse_deduction))
```
