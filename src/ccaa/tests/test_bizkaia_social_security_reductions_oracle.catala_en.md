> Using Bizkaia_social_security_reductions

# Tests (Oracle) — W2-BI-13 Reducciones por aportaciones y contribuciones a sistemas de previsión social (Bizkaia, arts. 70, 71 y 72)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la `catala-metadata` congelada no reproducen la Norma Foral 13/2013, y se escala con
el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/bizkaia/NF-13-2013.md` (texto derivado del PDF oficial
`sources/ccaa/2026/bizkaia/NF-13-2013_consolidada_2026-01-01.pdf`, SHA-256 `2b7cc6bf5473…`,
consolidado a 2026-01-01; `source_kind: foral_official_pdf`, ADR 008), **artículos 70, 71 y 72**:
líneas 1991-2085 (`sistemas_70`), 2087-2119 (`limites_71`) y 2121-2151 (`discapacidad_72`). La
interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/bizkaia.json`, con huella
`782e38e70878f0e1e26a51f832dc6081b6268185d666064cf647edb7877570d1`.

## 0. Los párrafos que fijan la aritmética (cita literal)

**Art. 71.1.** 1. Sin perjuicio de los límites financieros establecidos en su normativa específica, los límites de las reducciones por aportaciones y contribuciones a sistemas de previsión social serán los siguientes:

**Art. 71.1.a).** a) 5.000 euros anuales para la suma de las aportaciones realizadas a sistemas de previsión social a que se refiere el artículo anterior y distintos de los previstos en las letras siguientes realizadas por los socios, partícipes, mutualistas o asegurados.

**Art. 71.1.b).** b) 8.000 euros anuales para la suma de las contribuciones empresariales realizadas por los socios protectores, promotores de planes de pensiones de empleo a que se refieren los números 2.º y 3.º del apartado 1 del artículo anterior, mutualidades de previsión social que actúen como instrumento de previsión social empresarial, tomador en los planes de previsión social empresarial o seguros colectivos de dependencia a favor de las personas socias, partícipes, aseguradas o mutualistas e imputadas a las mismas, así como de las aportaciones efectuadas por dichas personas socias, partícipes, aseguradas o mutualistas a los referidos sistemas de previsión social, sean estas aportaciones acordadas en negociación colectiva, deriven del reglamento del plan en el caso de personas socias trabajadoras o de trabajo de sociedades cooperativas y laborales o resulten de una decisión de la persona trabajadora.

**Art. 71.1.c).** c) 4.000 euros anuales para la suma de las aportaciones realizadas a sistemas de previsión social de empleo en los que las y los partícipes o socios y socias de número sean personas trabajadoras por cuenta propia o autónomas.

**Art. 71.1.d).** d) No obstante lo establecido en las letras a), b) y c) anteriores de este apartado 1, y respetando los límites establecidos en las mismas, el límite conjunto de las reducciones por aportaciones y contribuciones empresariales a sistemas de previsión social será de 10.000 euros anuales, con preferencia para las realizadas a sistemas de empleo.

**Art. 71.2.** 2. Los límites establecidos en el apartado anterior, se aplicarán de forma independiente e individual a cada mutualista, partícipe, o asegurado o socio integrado en la unidad familiar.

**Art. 71.3, párrafo primero.** 3. Las personas socias, partícipes, mutualistas o aseguradas que hubieran efectuado aportaciones a los sistemas de previsión social a que se refiere el apartado 1 del artículo anterior, podrán reducir en los cinco ejercicios siguientes las cantidades aportadas que no hubieran podido ser objeto de reducción en la base imponible general por exceder de los límites máximos previstos en las letras a) y c) del apartado 1 de este artículo, respetando los respectivos límites y siempre que en el ejercicio en que se reduzcan no se encuentren en situación de jubilación.

**Art. 71.3, párrafo segundo.** Del mismo modo se podrá proceder tanto en los supuestos de exceso de aportaciones y contribuciones empresariales respecto del límite establecido en la letra b) del apartado 1 de este artículo, como en el caso de que resulte de aplicación el límite conjunto a que se refiere la letra d) de dicho apartado.

**Art. 71.4.** 4. A los efectos de lo establecido en el presente artículo, cuando en el período impositivo concurran aportaciones y contribuciones empresariales, se aplicará en primer lugar la reducción correspondiente a las aportaciones y contribuciones a sistemas de empleo y a continuación la correspondiente a las aportaciones a sistemas distintos de los de empleo, siendo de aplicación, en todo caso, los límites establecidos en las letras a), b), c) y d) del apartado 1.

**Art. 70.3.** 3. Con independencia de las reducciones realizadas de acuerdo con los límites a que se refiere el artículo siguiente de esta Norma Foral, los contribuyentes cuyo cónyuge o pareja de hecho, no obtenga rentas a integrar en la base imponible general, o las obtenga en cuantía inferior a 8.000 euros anuales, podrán reducir en la base imponible general las aportaciones realizadas a los sistemas de previsión social previstos en este artículo de los que sea socio, partícipe, mutualista o titular dicho cónyuge o pareja de hecho, con el límite máximo de 2.400 euros anuales.

**Art. 72.1.** 1. Las aportaciones realizadas a sistemas de previsión social a que se refiere el artículo 70 de esta Norma Foral a favor de personas con discapacidad física o sensorial con una grado igual o superior al 65 por 100, psíquica igual o superior al 33 por 100, así como de personas que en el marco de lo dispuesto en el Título XI del Código Civil, se encuentren sujetos a curatela con facultades de representación, podrán ser objeto de reducción en la base imponible general con los siguientes límites máximos:

**Art. 72.1.a).** a) Las aportaciones anuales realizadas a favor de personas con discapacidad, con el límite de 8.000 euros por cada persona aportante. Ello sin perjuicio de las aportaciones que puedan realizar a sus propios sistemas de previsión social, de acuerdo con los límites establecidos en el artículo 71 de esta Norma Foral.

**Art. 72.1.b).** b) Las aportaciones anuales realizadas por las propias personas con discapacidad, con el límite de 24.250 euros.

**Art. 72.1, párrafo cuarto.** El conjunto de las reducciones practicadas por todas las personas que realicen aportaciones a favor de una misma persona con discapacidad, incluidas las de la propia persona con discapacidad, no podrá exceder de 24.250 euros anuales. A estos efectos, cuando concurran varias aportaciones a favor de la persona con discapacidad, habrán de ser objeto de reducción, las aportaciones realizadas por la propia persona con discapacidad, y sólo si las mismas no alcanzaran el límite de 24.250 euros señalado, podrán ser objeto de reducción las aportaciones realizadas por otras personas a su favor en la base imponible general de éstas, de forma proporcional, sin que, en ningún caso, el conjunto de las reducciones practicadas por todas las personas que realizan aportaciones a favor de una misma persona con discapacidad pueda exceder de 24.250 euros.

## 1. Reglas de traducción aplicadas (ADR 003)

| Fórmula del BOE | Regla que se prueba | Fuente |
| :--- | :--- | :--- |
| «5.000 euros anuales para la suma de las aportaciones» (art. 71.1.a) | `min(aportaciones propias, $5,000.00)`, con el importe acotado en `$0` por abajo | lectura literal del art. 71.1.a) y ADR 003 §4.1 |
| «8.000 euros anuales para la suma de las contribuciones empresariales» (art. 71.1.b) | `min(contribuciones empresariales imputadas, $8,000.00)` | lectura literal del art. 71.1.b) |
| «4.000 euros anuales para la suma de las aportaciones realizadas a sistemas de previsión social de empleo en los que las y los partícipes … sean personas trabajadoras por cuenta propia o autónomas» (art. 71.1.c) | `min(aportaciones de autónomo a sistemas de empleo, $4,000.00)` | lectura literal del art. 71.1.c) |
| «el límite conjunto de las reducciones … será de 10.000 euros anuales, con preferencia para las realizadas a sistemas de empleo» (art. 71.1.d) con el orden del art. 71.4 | el tope de `$10,000.00` acota la **suma** de las tres letras, y los sistemas de empleo lo consumen antes que la letra a) | lectura literal del art. 71.1.d) y del art. 71.4 |
| «Con independencia de las reducciones realizadas de acuerdo con los límites a que se refiere el artículo siguiente … con el límite máximo de 2.400 euros anuales» (art. 70.3) | las aportaciones a favor del cónyuge tienen su propio tope de `$2,400.00` y **no** consumen los del art. 71 | lectura literal del art. 70.3 |
| «podrán reducir en los cinco ejercicios siguientes las cantidades aportadas que no hubieran podido ser objeto de reducción …, respetando los respectivos límites» (art. 71.3) | el exceso arrastrado se suma a la reducción del ejercicio dentro de los mismos límites del art. 71.1, incluido el conjunto de `$10,000.00` | lectura literal del art. 71.3, párrafos primero y segundo |
| «con el límite de 8.000 euros por cada persona aportante» (art. 72.1.a) | `min(aportaciones de terceros, $8,000.00)` | lectura literal del art. 72.1.a) |
| «con el límite de 24.250 euros» (art. 72.1.b) y «no podrá exceder de 24.250 euros anuales» (párrafo cuarto) | la propia persona con discapacidad reduce hasta `$24,250.00` y el conjunto por beneficiario es `$24,250.00`, agotado primero por ella | lectura literal del art. 72.1 |
| toda reducción, sumando a sumando | suelo en `$0` antes de sumar: un importe negativo no puede comer la reducción de otro sumando | ADR 003 §4.1 |
| el art. 72 y el art. 71 | dos salidas independientes: las aportaciones a favor de la persona con discapacidad no consumen los límites del art. 71, ni al revés | «Ello sin perjuicio de las aportaciones que puedan realizar a sus propios sistemas de previsión social, de acuerdo con los límites establecidos en el artículo 71» (art. 72.1.a) |

### 1.1 La interfaz congelada, campo a campo

| Campo de `BizkaiaSocialSecurityReduction` | Precepto | Tope que se le aplica |
| :--- | :--- | :--- |
| `individual_contributions` | arts. 70.1.1.º a 70.1.7.º y 71.1.a) | `$5,000.00` |
| `employer_contributions` | arts. 70.1.2.º, 70.1.3.º, 70.1.6.º y 71.1.b) | `$8,000.00` |
| `self_employed_employment_system_contributions` | art. 71.1.c) | `$4,000.00` |
| `spouse_contributions` | art. 70.3 | `$2,400.00`, fuera del art. 71 |
| `prior_years_excess` | art. 71.3 | los del art. 71.1 |
| `disability_system_contributions_by_third_parties` | art. 72.1.a) | `$8,000.00` por aportante y `$24,250.00` conjuntos |
| `disability_system_own_contributions` | art. 72.1.b) | `$24,250.00`, que agota el conjunto |
| `joint_limit_available` (interno) | art. 71.1.d) | capacidad del tope conjunto que deja libre el empleo |
| `social_security_reduction` (salida) | arts. 70 y 71 | — |
| `disabled_person_reduction` (salida) | art. 72 | — |

La escala autonómica y la columna «cuota íntegra» del BOE **no intervienen** en este ticket: los
arts. 70 a 72 reducen la base imponible general y la cuota la calculan otros módulos
(`Bizkaia_scale`, `Bizkaia_tax_liability`). Los únicos «tramos» serían los de la escala, que aquí no
hay; los cinco umbrales del ticket son topes de importe, no límites de tramo, y la regla de ADR 003
§1.2 (el límite pertenece al tramo inferior) no tiene nada que acotar en este fichero.

### 1.2 Cómo se combinan los cuatro límites del artículo 71

El art. 71.1.d) no añade un quinto tope independiente: dice «No obstante lo establecido en las letras
a), b) y c) anteriores de este apartado 1, y respetando los límites establecidos en las mismas, el
límite conjunto de las reducciones por aportaciones y contribuciones empresariales a sistemas de
previsión social será de 10.000 euros anuales, con preferencia para las realizadas a sistemas de
empleo». Leído con el art. 71.4 —que ordena aplicar «en primer lugar la reducción correspondiente a
las aportaciones y contribuciones a sistemas de empleo y a continuación la correspondiente a las
aportaciones a sistemas distintos de los de empleo»—, el tope de 10.000 € es una capacidad compartida
que los sistemas de empleo agotan primero. Si el tope conjunto no incluyera la letra a), el orden del
art. 71.4 no decidiría nada, y el párrafo segundo del art. 71.3 (que menciona expresamente el
«límite conjunto a que se refiere la letra d)» al hablar del exceso arrastrado) tampoco tendría
sentido. Por eso estos tests esperan:

```
  reducción del art. 71 = min( $10,000.00 ,
                               min(aportaciones propias, $5,000.00)
                             + min(contribuciones empresariales, $8,000.00)
                             + min(aportaciones de autónomo, $4,000.00)
                             + exceso arrastrado que quepa )
```

La lectura alternativa —que el 10.000 € solo acote las letras b) y c) y que la letra a) viva fuera—
daría 13.000,00 en `Test_Oracle_Bizkaia_W2BI13_Joint_Preference_Employment` y 10.000,01 en
`Test_Oracle_Bizkaia_W2BI13_Joint_Above_10000_01`. Se deja abierta en el cierre JSON; los tres casos
de frontera del tope conjunto (`..._Joint_Below_9999_99`, `..._Joint_At_10000_00` y
`..._Joint_Above_10000_01`) están construidos para dar el mismo valor con las dos lecturas, y solo el
de la preferencia las separa.

### 1.3 El art. 70.3 va fuera de los límites del art. 71

El art. 70.3 abre con «Con independencia de las reducciones realizadas de acuerdo con los límites a
que se refiere el artículo siguiente de esta Norma Foral»: las aportaciones a favor del cónyuge o
pareja de hecho que no obtiene rentas (o las obtiene por menos de 8.000 € anuales) se reducen con su
propio tope de 2.400 € y **no** consumen la capacidad de las letras a) a d) del art. 71.1. La
aritmética que se prueba es `min(spouse_contributions, $2,400.00)` sumado **después** de aplicar los
límites del art. 71. El caso `..._Spouse_Independent_From_Art_71` lo aísla: 10.000,00 del art. 71
(tope conjunto agotado) más 2.400,00 del art. 70.3 dan 12.400,00.

Los 8.000 € del art. 70.3 (rentas del cónyuge) no son el umbral de frontera de este fichero: el que
se prueba en `..._Employer_At_8000_00` y sus vecinos es el **límite de la letra b)** del art. 71.1.
La renta del cónyuge es una precondición del llamador porque la spec congelada no le da campo (ver la
duda abierta en el cierre JSON).

### 1.4 El exceso de ejercicios anteriores (art. 71.3)

El art. 71.3 permite reducir en los cinco ejercicios siguientes «las cantidades aportadas que no
hubieran podido ser objeto de reducción … por exceder de los límites máximos previstos en las letras
a) y c) del apartado 1 …, respetando los respectivos límites», y el párrafo segundo extiende la regla
al exceso de la letra b) y al que resulte de aplicar el límite conjunto de la letra d). El scope
recibe todo eso en un único campo, `prior_years_excess`, **sin** la procedencia a)/b)/c)/d) que el
precepto distingue: el reparto por letras es una precondición del llamador y no se puede probar aquí.
Por eso los casos del exceso pinchan solo las combinaciones en las que cualquier lectura coincide:
solo y por debajo de todos los topes (1.000,00 → 1.000,00) y sumado a una reducción de empleo de
8.000,00 frente al tope conjunto de 10.000,00 (u − 0,01, u y u + 0,01).

### 1.5 La cadena de excepciones de este ticket

El texto hace prevalecer tres cosas, y las tres se prueban como precedencia de **resultado** (qué
importe sale), no como `label`, porque cada una decide campos de salida distintos y no hay dos reglas
que puedan definir el mismo campo a la vez:

1. **Art. 71.4 con el art. 71.1.d).** Los sistemas de empleo se reducen primero, así que son ellos los
   que agotan el tope conjunto: `..._Joint_Preference_Employment` (8.000,00 de empleo + 5.000,00 de
   aportaciones propias → 10.000,00 y no 13.000,00) y `..._Joint_Both_Employment_Letters`.
2. **Art. 72.1, párrafo cuarto.** «habrán de ser objeto de reducción, las aportaciones realizadas por
   la propia persona con discapacidad, y sólo si las mismas no alcanzaran el límite de 24.250 euros
   señalado, podrán ser objeto de reducción las aportaciones realizadas por otras personas»: la
   propia persona agota el conjunto y desplaza a los terceros
   (`..._Disabled_Own_Exhausts_Joint_24250_00`).
3. **Art. 70.3, primera frase.** Las aportaciones a favor del cónyuge prevalecen sobre los límites del
   art. 71 y se suman aparte (`..._Spouse_Independent_From_Art_71`).

Las demás condiciones del precepto no llegan al scope porque la spec no les da campo y son
precondiciones del llamador: la jubilación del art. 70.5 y del art. 71.3, la prestación en forma de
capital del art. 70.6, la renta del cónyuge inferior a 8.000 € del art. 70.3, los grados de
discapacidad del 65 por 100 y del 33 por 100 y la curatela del art. 72.1, y el requisito de
proporcionalidad de las aportaciones propias del empresario individual del art. 71.1.b). Ninguna de
ellas se puede probar desde la interfaz congelada; se dejan como dudas en el cierre JSON en vez de
inventar casos que la spec no puede expresar.

## 2. Las cuentas a mano

Con las siete entradas de la spec, la aritmética que se deduce del texto es esta:

```
  art. 71  = min( $10,000.00 ,
                  min(max(individual_contributions, $0.00), $5,000.00)
                + min(max(employer_contributions, $0.00), $8,000.00)
                + min(max(self_employed_employment_system_contributions, $0.00), $4,000.00)
                + exceso arrastrado que quepa )                    # art. 71.3
                + min(max(spouse_contributions, $0.00), $2,400.00)  # art. 70.3, fuera del tope

  art. 72  = min( $24,250.00 ,
                  min(max(disability_system_own_contributions, $0.00), $24,250.00)
                + min(max(disability_system_contributions_by_third_parties, $0.00), $8,000.00) )
```

Los sistemas de empleo (letras b y c) consumen el tope conjunto antes que la letra a) y, dentro del
art. 72, la propia persona con discapacidad consume el conjunto antes que los terceros. No hay
productos ni divisiones: todo es suma y acotación, así que no hay redondeo que arrastrar (ADR 003
§3.d) y el suelo se aplica a cada sumando por separado (ADR 003 §4.1).

## 3. Los casos

### 3.1 Art. 71.1.a) — frontera de $5,000.00 en las aportaciones propias

Las aportaciones propias del art. 70.1 —socios de entidades de previsión social voluntaria,
partícipes de planes de pensiones, mutualistas y primas de planes de previsión asegurados—
tienen el tope de la letra a). Los casos van de u − 0,01 a u + 0,01, más `$0` y el primer
céntimo.

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Individual_Below_4999_99:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Individual_Below_4999_99:
  # Art. 71.1.a): «5.000 euros anuales para la suma de las aportaciones». Aportaciones propias
  # 4.999,99 < 5.000,00 → caben íntegras: 4.999,99. u − 0,01 de la frontera.
  definition result.individual_contributions equals $4,999.99
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $4,999.99
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Individual_At_5000_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Individual_At_5000_00:
  # Art. 71.1.a): el valor exacto del límite también cabe (el tope es un máximo, no una puerta
  # que se cierre). 5.000,00 → 5.000,00. u de la frontera.
  definition result.individual_contributions equals $5,000.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $5,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Individual_Above_5000_01:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Individual_Above_5000_01:
  # Art. 71.1.a): 5.000,01 excede el límite en un céntimo y la reducción se queda en el tope:
  # 5.000,01 → 5.000,00. u + 0,01 de la frontera.
  definition result.individual_contributions equals $5,000.01
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $5,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Individual_Zero_0_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Individual_Zero_0_00:
  # Art. 70.1: sin aportaciones no hay reducción; el suelo de $0 no puede convertirse en una
  # reducción negativa (ADR 003 §4.1). 0,00 → 0,00.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Individual_First_Cent_0_01:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Individual_First_Cent_0_01:
  # Art. 71.1.a): el primer céntimo de aportación se reduce íntegro (0,01 ≤ 5.000,00) y el suelo
  # solo actúa en cero. 0,01 → 0,01.
  definition result.individual_contributions equals $0.01
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.01
  assertion result.disabled_person_reduction = $0.00
```

### 3.2 Art. 71.1.b) — frontera de $8,000.00 en las contribuciones empresariales

Las contribuciones del promotor, del socio protector, del tomador de un plan de previsión
social empresarial o del seguro colectivo de dependencia —imputadas al partícipe— tienen el
tope de la letra b).

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Employer_Below_7999_99:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Employer_Below_7999_99:
  # Art. 71.1.b): «8.000 euros anuales para la suma de las contribuciones empresariales».
  # 7.999,99 < 8.000,00 → íntegras: 7.999,99, y por debajo del tope conjunto de 10.000,00.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $7,999.99
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $7,999.99
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Employer_At_8000_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Employer_At_8000_00:
  # Art. 71.1.b): el límite exacto de 8.000,00 cabe y no lo recorta el tope conjunto de 10.000,00
  # del art. 71.1.d), que aún tiene 2.000,00 libres. 8.000,00 → 8.000,00.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $8,000.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $8,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Employer_Above_8000_01:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Employer_Above_8000_01:
  # Art. 71.1.b): 8.000,01 → la letra b) solo admite 8.000,00, y el tope conjunto de 10.000,00 no
  # amplía la letra b) («respetando los límites establecidos en las mismas»). → 8.000,00.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $8,000.01
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $8,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Employer_First_Cent_0_01:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Employer_First_Cent_0_01:
  # Art. 71.1.b): primer céntimo de contribución empresarial: 0,01 → 0,01 (el suelo de $0 por
  # sumando no borra un importe positivo, ADR 003 §4.1).
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.01
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.01
  assertion result.disabled_person_reduction = $0.00
```

### 3.3 Art. 71.1.c) — frontera de $4,000.00 en las aportaciones del autónomo a sistemas de empleo

La letra c) acota las aportaciones del trabajador por cuenta propia o autónomo a los sistemas
de previsión social de empleo, incluidos los de quien carece de trabajadores a su cargo.

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_SelfEmployed_Below_3999_99:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_SelfEmployed_Below_3999_99:
  # Art. 71.1.c): «4.000 euros anuales para la suma de las aportaciones realizadas a sistemas de
  # previsión social de empleo en los que las y los partícipes … sean personas trabajadoras por
  # cuenta propia o autónomas». 3.999,99 → 3.999,99.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $3,999.99
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $3,999.99
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_SelfEmployed_At_4000_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_SelfEmployed_At_4000_00:
  # Art. 71.1.c): límite exacto 4.000,00 → 4.000,00; el tope conjunto de 10.000,00 del art.
  # 71.1.d) no lo recorta porque hay 6.000,00 sin usar.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $4,000.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $4,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_SelfEmployed_Above_4000_01:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_SelfEmployed_Above_4000_01:
  # Art. 71.1.c): 4.000,01 → tope de la letra c) → 4.000,00. El párrafo segundo de la letra c)
  # (autónomos sin trabajadores a su cargo) deja el límite donde está; no lo amplía.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $4,000.01
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $4,000.00
  assertion result.disabled_person_reduction = $0.00
```

### 3.4 Art. 71.1.d) y 71.4 — frontera de $10,000.00 del límite conjunto

El tope conjunto de la letra d) es el que ata las tres letras entre sí. Los tres primeros
casos lo pinchan en u − 0,01, u y u + 0,01 con una reducción de empleo de 8.000,00 ya dentro;
los cuatro siguientes prueban que el tope se respeta por encima de los dos límites a la vez
(con el literal $10,000.01), la preferencia del art. 71.4 y que también se respeta cuando
concurren las dos letras de empleo.

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Joint_Below_9999_99:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Joint_Below_9999_99:
  # Art. 71.1.d) + 71.4: 8.000,00 de contribuciones empresariales (letra b) y 1.999,99 de
  # aportaciones propias (letra a) → 9.999,99 < 10.000,00, cabe todo: 8.000,00 + 1.999,99 =
  # 9.999,99. u − 0,01 del tope conjunto.
  definition result.individual_contributions equals $1,999.99
  definition result.employer_contributions equals $8,000.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $9,999.99
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Joint_At_10000_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Joint_At_10000_00:
  # Art. 71.1.d): 8.000,00 + 2.000,00 = 10.000,00 exactos → 10.000,00. u del tope conjunto, y
  # la letra a) no llega a su propio tope de 5.000,00, así que el único límite que actúa es el
  # conjunto.
  definition result.individual_contributions equals $2,000.00
  definition result.employer_contributions equals $8,000.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $10,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Joint_Above_10000_01:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Joint_Above_10000_01:
  # Art. 71.1.d): 8.000,00 + 2.000,01 = 10.000,01 → el tope conjunto deja fuera el último
  # céntimo: 10.000,00. u + 0,01.
  definition result.individual_contributions equals $2,000.01
  definition result.employer_contributions equals $8,000.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $10,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Employer_Literal_Above_Joint_10000_01:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Employer_Literal_Above_Joint_10000_01:
  # Art. 71.1.b) con el art. 71.1.d): contribuciones empresariales de 10.000,01, por encima de los
  # dos topes. Actúa primero la letra b) (8.000,00) y el conjunto de 10.000,00 ya no recorta nada
  # porque 8.000,00 < 10.000,00 → 8.000,00. Es el literal $10,000.01 del umbral conjunto.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $10,000.01
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $8,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Joint_Preference_Employment:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Joint_Preference_Employment:
  # Art. 71.1.d) con la preferencia del art. 71.4: 8.000,00 de sistemas de empleo se reducen
  # primero y agotan 8.000,00 del tope conjunto; quedan 2.000,00 para las aportaciones propias,
  # aunque su letra a) permitiría 5.000,00. 8.000,00 + 5.000,00 = 13.000,00 de derecho →
  # 10.000,00 de reducción.
  definition result.individual_contributions equals $5,000.00
  definition result.employer_contributions equals $8,000.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $10,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Joint_Both_Employment_Letters:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Joint_Both_Employment_Letters:
  # Art. 71.1.b) + c) + d): 8.000,00 de contribuciones empresariales y 4.000,00 de aportaciones
  # de autónomo a sistemas de empleo suman 12.000,00; cada letra respeta su tope (8.000,00 y
  # 4.000,00) pero el conjunto no puede pasar de 10.000,00 → 10.000,00.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $8,000.00
  definition result.self_employed_employment_system_contributions equals $4,000.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $10,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Joint_Employment_Only_9000:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Joint_Employment_Only_9000:
  # Art. 71.1.b) + c): 8.000,00 + 1.000,00 = 9.000,00, por debajo del conjunto de 10.000,00 y
  # sin aportaciones propias que la letra a) recorte → 9.000,00.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $8,000.00
  definition result.self_employed_employment_system_contributions equals $1,000.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $9,000.00
  assertion result.disabled_person_reduction = $0.00
```

### 3.5 Art. 70.3 — tope de $2,400.00 de las aportaciones a favor del cónyuge

El tope del art. 70.3 no es un umbral del backlog, pero sí un límite en dinero del texto y se
prueba con sus tres literales; el último caso fija su independencia respecto del art. 71.

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Spouse_Below_2399_99:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Spouse_Below_2399_99:
  # Art. 70.3: «con el límite máximo de 2.400 euros anuales» para las aportaciones a los sistemas
  # de los que sea socio el cónyuge. 2.399,99 → 2.399,99 (u − 0,01).
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $2,399.99
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $2,399.99
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Spouse_At_2400_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Spouse_At_2400_00:
  # Art. 70.3: límite exacto 2.400,00 → 2.400,00 (u). Es un tope propio del art. 70.3 y no lo
  # reparte con los del art. 71.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $2,400.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $2,400.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Spouse_Above_2400_01:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Spouse_Above_2400_01:
  # Art. 70.3: 2.400,01 → 2.400,00 (u + 0,01): el exceso no se reduce ni se arrastra por este
  # camino (el art. 71.3 lo prevé para el exceso del art. 71, no para el del art. 70.3).
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $2,400.01
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $2,400.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Spouse_Independent_From_Art_71:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Spouse_Independent_From_Art_71:
  # Art. 70.3, primera frase: las aportaciones a favor del cónyuge se reducen «con independencia
  # de las reducciones realizadas de acuerdo con los límites a que se refiere el artículo
  # siguiente». La reducción del art. 71 es 8.000,00 + 5.000,00 = 13.000,00 → tope conjunto
  # 10.000,00; los 2.400,00 del art. 70.3 se suman aparte: 10.000,00 + 2.400,00 = 12.400,00.
  definition result.individual_contributions equals $5,000.00
  definition result.employer_contributions equals $8,000.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $2,400.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $12,400.00
  assertion result.disabled_person_reduction = $0.00
```

### 3.6 Suelo en $0 y clase de entrada `negative_money`

El ticket declara la clase `negative_money` (`edge_classes_strict: true`). La evidencia es un
importe negativo literal en cada uno de los cuatro campos que se suman, más el caso de un
negativo junto a un positivo que no debe comer su reducción.

Las otras tres clases cerradas de `check_boundaries.py` no aplican a esta interfaz: no hay
listas (`empty_and_singleton_list`), ni fechas (`boundary_dates`), ni ningún campo que se use
como divisor con nombre de base, período, meses o miembros (`zero_divisor`). El scope no
divide por nada: todas sus operaciones son sumas y acotaciones.

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Negative_Individual_0_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Negative_Individual_0_00:
  # Clase de entrada negative_money: aportaciones propias de −1.000,00. Una aportación negativa
  # no es una aportación del art. 70.1 y no puede restar base: cada sumando se acota en $0
  # (ADR 003 §4.1) → 0,00.
  definition result.individual_contributions equals -$1,000.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Negative_Individual_Does_Not_Eat_Employer:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Negative_Individual_Does_Not_Eat_Employer:
  # negative_money: −1.000,00 de aportaciones propias junto a 8.000,00 de contribuciones
  # empresariales. El suelo se aplica a cada sumando por separado, no solo al total: si se
  # sumara antes de acotar saldrían 7.000,00; el esperado es 8.000,00 + 0,00 = 8.000,00.
  definition result.individual_contributions equals -$1,000.00
  definition result.employer_contributions equals $8,000.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $8,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Negative_Spouse_0_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Negative_Spouse_0_00:
  # negative_money en el art. 70.3: −500,00 a favor del cónyuge → el tope de 2.400,00 se aplica
  # sobre el importe acotado en $0 → 0,00.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals -$500.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Negative_Prior_Years_Excess_0_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Negative_Prior_Years_Excess_0_00:
  # negative_money en el art. 71.3: un «exceso» negativo no es una cantidad pendiente de
  # reducir; se acota en $0 → 0,00.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals -$500.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Negative_Disabled_Third_Parties_0_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Negative_Disabled_Third_Parties_0_00:
  # negative_money en el art. 72.1.a): aportaciones de terceros de −100,00 a favor de la persona
  # con discapacidad → 0,00, y el conjunto del art. 72.1 tampoco puede quedar por debajo de
  # cero.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals -$100.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_All_Zero_0_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_All_Zero_0_00:
  # Sin ninguna aportación (las siete entradas a 0,00) las dos reducciones son 0,00: el suelo
  # de $0 de ADR 003 §4.1 y la ausencia de divisores evitan cualquier importe negativo.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

### 3.7 Art. 72 — fronteras de $8,000.00 por aportante y de $24,250.00 conjunta

La letra a) acota lo que aportan los terceros por ser persona aportante; la letra b) lo que
aporta la propia persona con discapacidad; el párrafo cuarto fija el conjunto por beneficiario
y el orden en que se agota (primero ella, después los terceros, y de forma proporcional entre
ellos).

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Disabled_Own_Below_24249_99:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Disabled_Own_Below_24249_99:
  # Art. 72.1.b): «Las aportaciones anuales realizadas por las propias personas con discapacidad,
  # con el límite de 24.250 euros». 24.249,99 → 24.249,99 (u − 0,01).
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $24,249.99
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $24,249.99
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Disabled_Own_At_24250_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Disabled_Own_At_24250_00:
  # Art. 72.1.b): límite exacto 24.250,00 → 24.250,00 (u). Es a la vez el tope propio de la
  # letra b) y el conjunto por beneficiario del párrafo cuarto.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $24,250.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $24,250.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Disabled_Own_Above_24250_01:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Disabled_Own_Above_24250_01:
  # Art. 72.1.b): 24.250,01 → 24.250,00 (u + 0,01); el exceso puede ir a los cinco ejercicios
  # siguientes (art. 72.2), pero no a la base de este ejercicio.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $24,250.01
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $24,250.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Disabled_Third_Below_7999_99:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Disabled_Third_Below_7999_99:
  # Art. 72.1.a): «con el límite de 8.000 euros por cada persona aportante». 7.999,99 → 7.999,99
  # (u − 0,01) y por debajo del conjunto de 24.250,00 del párrafo cuarto.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $7,999.99
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $7,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Disabled_Third_At_8000_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Disabled_Third_At_8000_00:
  # Art. 72.1.a): límite exacto 8.000,00 → 8.000,00 (u); el conjunto de 24.250,00 aún admite
  # otros 16.250,00.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $8,000.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $8,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Disabled_Third_Above_8000_01:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Disabled_Third_Above_8000_01:
  # Art. 72.1.a): 8.000,01 → 8.000,00 (u + 0,01). El límite es por persona aportante, así que la
  # letra a) no lo amplía con el margen del conjunto de 24.250,00.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $8,000.01
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $8,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Disabled_Own_Exhausts_Joint_24250_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Disabled_Own_Exhausts_Joint_24250_00:
  # Art. 72.1, párrafo cuarto: «habrán de ser objeto de reducción, las aportaciones realizadas por
  # la propia persona con discapacidad, y sólo si las mismas no alcanzaran el límite de 24.250
  # euros señalado, podrán ser objeto de reducción las aportaciones realizadas por otras
  # personas». La propia persona aporta 24.250,00 y agota el conjunto: 24.250,00 + 0,00 de los
  # terceros = 24.250,00.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $8,000.00
  definition result.disability_system_own_contributions equals $24,250.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $24,250.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Disabled_Joint_Below_24249_99:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Disabled_Joint_Below_24249_99:
  # Art. 72.1, párrafo cuarto: propias 20.000,00 y de terceros 4.249,99 → 20.000,00 + 4.249,99 =
  # 24.249,99 < 24.250,00 → cabe todo: 24.249,99. u − 0,01 del conjunto por beneficiario.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $4,249.99
  definition result.disability_system_own_contributions equals $20,000.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $24,249.99
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Disabled_Joint_At_24250_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Disabled_Joint_At_24250_00:
  # Art. 72.1, párrafo cuarto: 20.000,00 + 4.250,00 = 24.250,00 exactos → 24.250,00 (u).
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $4,250.00
  definition result.disability_system_own_contributions equals $20,000.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $24,250.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Disabled_Joint_Above_24250_01:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Disabled_Joint_Above_24250_01:
  # Art. 72.1, párrafo cuarto: 20.000,00 + 4.250,01 = 24.250,01 → «sin que, en ningún caso, el
  # conjunto … pueda exceder de 24.250 euros»: 24.250,00 (u + 0,01).
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $4,250.01
  definition result.disability_system_own_contributions equals $20,000.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $24,250.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Disabled_Third_First_Cent_0_01:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Disabled_Third_First_Cent_0_01:
  # Art. 72.1.a): primer céntimo de aportación de un tercero: 0,01 → 0,01 (el suelo de $0 no borra
  # un importe positivo, ADR 003 §4.1).
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.01
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Disabled_Independent_From_Art_71:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Disabled_Independent_From_Art_71:
  # Art. 72.1.a): las aportaciones a favor de la persona con discapacidad se reducen «sin
  # perjuicio de las aportaciones que puedan realizar a sus propios sistemas de previsión social,
  # de acuerdo con los límites establecidos en el artículo 71». Con 5.000,00 de aportaciones
  # propias y 8.000,00 de contribuciones empresariales, el art. 71 da 10.000,00 (tope conjunto)
  # y el art. 72 da 24.250,00 más: las dos salidas son independientes.
  definition result.individual_contributions equals $5,000.00
  definition result.employer_contributions equals $8,000.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $24,250.00
  assertion result.social_security_reduction = $10,000.00
  assertion result.disabled_person_reduction = $24,250.00
```

### 3.8 Art. 71.3 — el exceso de ejercicios anteriores dentro de los mismos límites

El exceso arrastrado se reduce en los cinco ejercicios siguientes «respetando los respectivos
límites»: no crea capacidad nueva y compite con las aportaciones del ejercicio corriente por
el tope conjunto de la letra d).

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Prior_Excess_Alone_1000_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Prior_Excess_Alone_1000_00:
  # Art. 71.3: las cantidades aportadas en ejercicios anteriores que no cupieron «podrán reducir
  # en los cinco ejercicios siguientes …, respetando los respectivos límites». 1.000,00 cabe en
  # cualquiera de los límites del art. 71.1 → 1.000,00.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $1,000.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $1,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Prior_Excess_Joint_Below_9999_99:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Prior_Excess_Joint_Below_9999_99:
  # Art. 71.3 con el art. 71.1.d): 8.000,00 de contribuciones empresariales y 1.999,99 de exceso
  # arrastrado → 9.999,99 < 10.000,00 → 9.999,99. u − 0,01 del tope conjunto con el exceso
  # dentro.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $8,000.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $1,999.99
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $9,999.99
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Prior_Excess_Joint_At_10000_00:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Prior_Excess_Joint_At_10000_00:
  # Art. 71.3: 8.000,00 + 2.000,00 de exceso = 10.000,00 exactos → 10.000,00 (u). El exceso
  # consume la capacidad que deja el ejercicio corriente, no una capacidad nueva.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $8,000.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $2,000.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $10,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI13_Prior_Excess_Joint_Above_10000_01:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_Oracle_Bizkaia_W2BI13_Prior_Excess_Joint_Above_10000_01:
  # Art. 71.3: 8.000,00 + 2.000,01 = 10.000,01 → el tope conjunto del art. 71.1.d) se aplica
  # también al exceso arrastrado («respetando los respectivos límites») → 10.000,00 (u + 0,01).
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $8,000.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $2,000.01
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $10,000.00
  assertion result.disabled_person_reduction = $0.00
```
