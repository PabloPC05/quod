> Using Madrid_studies_deductions

# Tests (Oracle) — W2-M-13 Intereses de préstamos a estudios de Grado, Máster y Doctorado y estudios cursados por jóvenes menores de 30 años (arts. 12 bis y 12 ter)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado
de la Comunidad de Madrid (`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, norma
`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`), artículos 12 bis y 12 ter,
con el contraste de los requisitos formales del art. 18.4 e) y f) y la comprobación de que el
art. 18.2 no les impone puerta de base imponible. No se ha leído ni ejecutado el módulo del Coder ni
sus tests: si algún caso falla, el hallazgo es que la implementación (o la `catala-metadata`
congelada) no reproduce el BOE, y se escala con el cierre JSON.

## Texto de partida (cita literal)

- Art. 12 bis.1: «Los contribuyentes podrán deducir el importe de los intereses pagados en el
  período impositivo correspondientes a préstamos obtenidos para cursar estudios universitarios en
  cualquiera de los tres ciclos a que se refiere el artículo 9 de la Ley Orgánica 2/2023, de 22 de
  marzo, del Sistema Universitario. Asimismo, serán deducibles los intereses satisfechos por
  préstamos obtenidos para la realización de estudios que permitan la obtención de un título propio
  de Máster de la entidad que lo organice, siempre que dicha entidad imparta también formación que
  permita la obtención de un título oficial de los que se regulan en el artículo 8 de la Ley
  Orgánica 2/2023.»
- Art. 12 bis.2: «La deducción será aplicable por quien resulte obligado a satisfacer tales
  intereses siempre que el préstamo se haya concedido para la realización de los estudios por el
  propio contribuyente, su cónyuge o cualquiera de los descendientes por los que tenga derecho a
  aplicar el mínimo por descendientes a que se refiere el artículo 58 de la Ley 35/2006, de 28 de
  noviembre, o a los que satisfaga anualidades por alimentos que gocen de la aplicación de las
  especialidades a que se refieren los artículos 64 y 75 de la misma Ley.»
- Art. 12 bis.3: «Sólo serán deducibles los intereses satisfechos por préstamos concedidos por
  entidades de crédito a las que se refiere el artículo 1 de la Ley 10/2014, de 26 de junio, de
  ordenación, supervisión y solvencia de entidades de crédito, sin perjuicio de que la concesión del
  préstamo haya sido gestionada a través de programas u organismos públicos.»
- Art. 12 ter.1: «Los contribuyentes menores de 30 años que realicen una actividad por cuenta propia
  o ajena por la que estén dados de alta en el régimen correspondiente de la Seguridad Social o
  mutualidad, al menos, durante 300 días dentro del periodo impositivo, que cursen estudios
  universitarios oficiales de Grado, del primer ciclo a que se refiere el artículo 9 de la Ley
  Orgánica 2/2023, de 22 de marzo, del Sistema Universitario o en los ciclos formativos de grado
  superior de formación profesional, podrán aplicarse una deducción del 50 por 100 de las cuantías
  que abonen correspondientes a la matrícula con un límite de 400 euros en el período impositivo en
  el que concurran estas circunstancias.»
- Art. 12 ter.2: «Será necesario para la aplicación de la deducción la matriculación en el curso
  completo al que se refieran los estudios cursados y la concurrencia en el mismo ejercicio de al
  menos 5 meses de la realización de la actividad con la formación recibida.»
- Art. 12 ter.3: «No se podrá aplicar la deducción cuando la actividad se desarrolle mediante un
  contrato de formación.»
- Art. 18.4 e): «Los contribuyentes que pretendan aplicar la deducción establecida en el artículo
  12 bis deberán haber hecho constar en el contrato de préstamo o crédito suscrito el destino de los
  fondos y haber acreditado dicho destino mediante los justificantes oportunos.»
- Art. 18.4 f): «Los contribuyentes que pretendan aplicar la deducción establecida en el artículo
  12 ter deberán estar en posesión de los correspondientes justificantes acreditativos del pago de
  las matrículas correspondientes a los conceptos objeto de deducción y de la documentación
  justificativa de la matriculación en el curso completo al que se refieran los estudios cursados y
  del período que comprende el curso realizado.»
- Art. 18.2: «Solo tendrán derecho a la aplicación de las deducciones establecidas en los artículos
  10, 10 bis, 10 ter, 11, 11 bis, 13, y 13 bis aquellos contribuyentes cuya base imponible, …». Los
  arts. 12 bis y 12 ter **no** están en esa lista: la puerta de base imponible del art. 18.2 no les
  aplica, y por eso ninguno de los dos `scope` recibe booleano de límite de base imponible. Los dos
  preceptos solo arrastran el requisito documental del art. 18.4, que es del llamador.

## Contraste con el Manual práctico de Renta 2025 (ADR 004 §6)

- **Art. 12 bis.** El Manual práctico de Renta 2025, Parte 2, deducciones autonómicas, Comunidad de
  Madrid, «Por el pago de intereses de préstamos a estudios de Grado, Máster y Doctorado»
  (`.../irpf-2025-deducciones-autonomicas/comunidad-madrid/pago-intereses-prestamos-estudios.html`),
  describe la deducción como «el importe de los intereses satisfechos durante el período
  correspondientes a préstamos obtenidos para cursar estudios universitarios en cualquiera de los
  tres ciclos (Grado, Máster Universitario y Doctorado)», **sin porcentaje y sin tope**, y con la
  única precisión de que las referencias del art. 12 bis a la Ley Orgánica 6/2001 «han de entenderse
  hechas al artículo 9 de la Ley Orgánica 2/2023, de 22 de marzo, que mantiene los tres ciclos de
  las enseñanzas oficiales (Grado, Máster Universitario y Doctorado)». Añade dos condiciones que el
  BOE ya tiene (entidad de crédito del art. 1 de la Ley 10/2014 y acreditación del destino del
  préstamo) y **ningún tope ni porcentaje adicional**. Los casos del art. 12 bis se calculan, por
  tanto, con suma pura y sin recorte.
- **Art. 12 ter.** El Manual de Renta 2025 **no puede** contenerlo: el precepto se añade por la
  disposición final 1.4 de la Ley 6/2025, de 23 de diciembre (presupuestos de la Comunidad de Madrid
  para 2026) y la deducción se aplica en períodos que se inicien a partir del 1 de enero de 2026,
  mientras que el Manual de 2025 liquida el ejercicio 2025. No hay ejemplo oficial con el que
  contrastar el 50 % ni el tope de 400 euros, así que los valores de este fichero se calculan desde
  el BOE y la ausencia de contraste se anota en el cierre (ADR 004 §6: se contrasta lo que existe y
  se documenta lo que no).

## Cuentas a mano

### Art. 12 bis — «el importe de los intereses»

La deducción es el **total** de los intereses, al 100 %: no hay porcentaje que aplicar ni tope que
recortar. La cadena es una suma de importes que la ley nombra, así que es exacta en `money` y no
tiene redondeo alguno (ADR 003 §3.b). El único recorte es el suelo en `$0` del ADR 003 §4.1, que se
aplica **después** de sumar: la spec congelada declara `interest_total` en `decimal`, es decir, una
suma única, y el importe negativo de un préstamo aislado (dato fuera de dominio, ADR 003 §4.4) no
puede rebajar la deducción por debajo de cero.

| Caso | Cadena exacta | `money` |
| :--- | :--- | ---: |
| lista vacía | no hay términos que sumar | $0 |
| un préstamo de 0,00 | 0,00 | $0 |
| un préstamo de 1.250,00 al 100 % | 1.250,00 | $1,250.00 |
| un préstamo de 1.250,00 de entidad no de crédito | excluido por el art. 12 bis.3: 0 | $0 |
| 1.000,00 de crédito + 500,00 que no lo es | 1.000,00 | $1,000.00 |
| 200,00 + 300,00, los dos sin entidad de crédito | 0 (ninguno pasa el filtro) | $0 |
| 300,00 + 700,00 + 200,00 (contribuyente, cónyuge, descendiente) | 1.200,00 | $1,200.00 |
| 100.000,00 | 100.000,00 (no hay tope que lo recorte) | $100,000.00 |
| 0,01 + 0,02 | 0,03 | $0.03 |
| 0,01 | 0,01 | $0.01 |
| −0,01 | −0,01 → suelo en $0 | $0 |
| −100,00 | −100,00 → suelo en $0 | $0 |
| 100,00 − 300,00 | −200,00 → suelo en $0 | $0 |
| 1.000,00 − 300,00 | 700,00 (la suma se hace antes del suelo) | $700.00 |

Un módulo que aplicara un porcentaje (el 25 % del art. 12 del mismo texto, o el 50 % del art. 12 ter)
daría 312,50 y 625,00 en el caso de 1.250,00 y 25.000,00 en el de 100.000,00: los tres casos lo
discriminan. Un módulo que aplicara los topes del art. 12 (1.031 euros) o del art. 12 ter (400 euros)
se vería en el caso de 100.000,00.

### Art. 12 ter — 50 % con tope de 400,00

La cadena es un solo producto (`0,50 × matrícula`), comparado con el tope en `decimal` y convertido
a `money` una sola vez (ADR 003 §3.a, §3.c.1 y §3.d.1; ADR 004 §7 para el mismo criterio de
redondeo único). Aquí no hay dos operaciones encadenadas sobre `money`, así que el riesgo de doble
redondeo es nulo y lo que el céntimo discrimina es **la regla de redondeo**: la mitad exacta va al
alza (ADR 003 §3), no al par (redondeo bancario, que daría 0,04 en 0,045 y 0,02 en 0,025) ni a la
baja (truncamiento, que daría 0,00 en 0,005).

| Matrícula | 50 % exacto | Después del tope | `money` | Qué discrimina |
| ---: | ---: | ---: | ---: | :--- |
| 0,00 | 0 | 0 | $0 | sin base no hay deducción |
| 0,01 | 0,005 | 0,005 | **$0.01** | mitad exacta al alza (bancario daría 0,00) |
| 0,02 | 0,010 | 0,010 | $0.01 | un céntimo justo por encima |
| 0,03 | 0,015 | 0,015 | **$0.02** | mitad exacta al alza |
| 0,05 | 0,025 | 0,025 | **$0.03** | mitad exacta al alza (bancario daría 0,02) |
| 0,07 | 0,035 | 0,035 | **$0.04** | mitad exacta al alza (bancario daría 0,04 solo por paridad) |
| 0,09 | 0,045 | 0,045 | **$0.05** | mitad exacta al alza (bancario daría 0,04) |
| 0,11 | 0,055 | 0,055 | **$0.06** | mitad exacta al alza (bancario daría 0,06) |
| 0,99 | 0,495 | 0,495 | **$0.50** | mitad exacta al alza (0,495 no cae en el tope) |
| 1,01 | 0,505 | 0,505 | **$0.51** | mitad exacta al alza (bancario daría 0,50) |
| 399,99 | 199,995 | 199,995 | **$200.00** | mitad exacta al alza, lejos del tope |
| 600,00 | 300,000 | 300,000 | $300.00 | tope no aplica |
| 799,96 | 399,980 | 399,980 | $399.98 | por debajo del tope sin redondeo |
| 799,97 | 399,985 | 399,985 | **$399.99** | mitad exacta al alza, un céntimo por debajo del tope |
| 799,98 | 399,990 | 399,990 | $399.99 | **u−0,01** del tope en la salida |
| 799,99 | 399,995 | 399,995 | **$400.00** | el redondeo llega al tope sin que el tope muerda |
| 800,00 | 400,000 | 400,000 | $400.00 | **u** exacto del tope (400,00 ÷ 0,50 = 800,00) |
| 800,01 | 400,005 | 400,000 | $400.00 | el tope recorta 0,005 |
| 800,02 | 400,010 | 400,000 | $400.00 | **u+0,01**: el tope recorta 0,01 (teórico 400,01) |
| 20.000,00 | 10.000,000 | 400,000 | $400.00 | el tope recorta 9.600,00 |

El tope se alcanza con una matrícula de **800,00 euros exactos** (400,00 ÷ 0,50) y el primer importe
de dos decimales cuyo 50 % queda por encima del tope es 800,01 (400,005). El orden entre el tope y
el redondeo no discrimina en esta magnitud —el 50 % de una entrada de dos decimales nunca cae a más
de medio céntimo del tope—, así que las fronteras se ponen en la matrícula y en el céntimo donde el
redondeo cambia, que es lo que el céntimo sí distingue.

## Fronteras de los umbrales del backlog

| Umbral | Valor inferior | `u` | Valor superior |
| :--- | :--- | :--- | :--- |
| $400.00 | matrícula 799,98 → 399,990 → $399.99 | matrícula 800,00 → 400,000 → $400.00 | matrícula 800,02 → 400,010 → $400.00 (el tope recorta) |
| 50 % | matrícula 0,01 → 0,005 → $0.01 (el 50 % de un céntimo ya se redondea al alza) | — | matrícula 0,02 → 0,010 → $0.01 (el producto cambia de céntimo redondeado) |
| 30 años | 29 años (y 0 años): deduce | — | 30 y 31 años: $0 |
| 300 días | 299 días: $0 | 300 días: deduce | 301 días: deduce |
| 5 meses | sin entrada en la `catala-metadata` congelada: no hay dónde probarlo (duda del cierre) | — | — |

Los tres umbrales en euros y porcentaje se prueban además muy por encima del tope (20.000,00) y en
el importe que el BOE no acota (100.000,00 en el art. 12 bis).

## Clases de entrada del ticket

| Clase declarada | Evidencia en este fichero |
| :--- | :--- |
| `empty_and_singleton_list` | `study_loans equals []` (`Loans_Empty_List`) y listas de un solo préstamo (`Loans_Singleton_Zero`, `Loans_Singleton_Credit_Entity`, `Loans_Singleton_Not_Credit_Entity`, `Loans_One_Cent`, `Loans_Minus_One_Cent`, `Loans_Negative_Single`), además de listas de dos y de tres préstamos. |

`negative_money`, `zero_divisor` y `boundary_dates` no son clases que el ticket declare: el contrato
no recibe ninguna fecha y ninguno de los dos `scope` divide por un dato del llamador, así que no se
inventan casos con esas etiquetas. Aun así se prueban importes negativos en los dos `scope`
(`Loans_Minus_One_Cent`, `Loans_Negative_Single`, `Loans_Negative_Net`, `Loans_Negative_Mixed_Net`,
`Fees_Negative`, `Fees_Minus_One_Cent`) y días de alta negativos (`Days_Negative`), porque el suelo
en $0 del ADR 003 §4.1 es justo donde una deducción podría aumentar la cuota.

## Cadena de excepciones

La `catala-metadata` congelada no declara ningún `label`: ni el art. 12 bis ni el art. 12 ter tienen
supuestos que se excluyan entre sí, sino **condiciones acumulativas**. El art. 12 ter.1 y 12 ter.2
encadenan tres requisitos que deben cumplirse a la vez —edad, días de alta y matriculación en el
curso completo— y el art. 12 ter.3 añade una exclusión (contrato de formación). El orden lógico que
el texto impone, y que los casos fijan, es:

1. **Art. 12 bis.3 (el filtro del préstamo):** un préstamo que no sea de entidad de crédito no suma,
   aunque el contribuyente lo esté pagando. Es un filtro por elemento de la lista, no una exclusión
   del `scope`.
2. **Art. 12 bis.2 (quién puede deducir):** el préstamo debe ser para los estudios del contribuyente,
   de su cónyuge o de un descendiente con derecho al mínimo del art. 58 LIRPF. El contrato no recibe
   el parentesco, así que es precondición del llamador (duda del cierre).
3. **Art. 12 ter.1 (edad, días de alta y tipo de estudios):** con `taxpayer_age < 30` y
   `social_security_registered_days >= 300`; el tipo de estudios también es del llamador.
4. **Art. 12 ter.2 (matriculación en el curso completo):** es condición necesaria, no un supuesto que
   module el importe: sin ella la salida es $0, no una deducción reducida.
5. **Art. 12 ter.1 (el tope):** se aplica al 50 % ya calculado, en `decimal`, antes de la conversión
   única a `money`.
6. **Suelo en $0 (ADR 003 §4.1):** va al final, sobre la deducción ya compuesta; una matrícula o unos
   intereses negativos dan $0, nunca un importe negativo que aumentaría la cuota.

## Escala autonómica y columna «cuota íntegra»

El prompt del rol pide también los tramos de la escala autonómica en sus límites y la coherencia de
la columna «cuota íntegra» del cuadro del BOE, pero los arts. 12 bis y 12 ter no contienen escala ni
cuota íntegra: la escala de Madrid es el art. 1 y su ticket es W2-M-01
(`Madrid_regional_gross_tax`), ya cubierto en `test_madrid_regional_gross_tax_oracle.catala_en.md`.
Aquí no se duplica ni se inventa.

Los dos `internal` de la spec (`interest_total` y `deduction_amount`) no son aseverables desde un
scope de test: `clerk typecheck` responde que no son salidas declaradas del `scope`. Por eso el
total, el porcentaje y el tope se fijan por la **salida** de cada escenario.

## Casos — Art. 12 bis (MadridStudiesLoanInterestDeduction)

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Loans_Empty_List:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction
scope Test_Oracle_Madrid_W2M13_Loans_Empty_List:
  # empty_and_singleton_list: sin préstamos no hay intereses que deducir. El art. 12 bis no tiene
  # cuantía fija, así que la lista vacía da $0 y no un importe inventado.
  definition result.study_loans equals
      []
  assertion result.studies_loan_interest_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Loans_Singleton_Zero:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction
scope Test_Oracle_Madrid_W2M13_Loans_Singleton_Zero:
  # empty_and_singleton_list: un solo préstamo de entidad de crédito con 0,00 de intereses. La suma
  # de un término nulo es 0 y el suelo no cambia nada.
  definition result.study_loans equals
      [Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $0.00 -- granted_by_credit_entity: true }]
  assertion result.studies_loan_interest_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Loans_Singleton_Credit_Entity:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction
scope Test_Oracle_Madrid_W2M13_Loans_Singleton_Credit_Entity:
  # Art. 12 bis.1: el importe de los intereses, al 100 %. 1.250,00 × 1 = 1.250,00. Un módulo que
  # aplicara el 25 % del art. 12 daría $312.50 y uno que aplicara el 50 % del art. 12 ter, $625.00.
  definition result.study_loans equals
      [Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $1,250.00 -- granted_by_credit_entity: true }]
  assertion result.studies_loan_interest_deduction = $1,250.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Loans_Singleton_Not_Credit_Entity:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction
scope Test_Oracle_Madrid_W2M13_Loans_Singleton_Not_Credit_Entity:
  # Art. 12 bis.3: solo son deducibles los intereses de préstamos concedidos por entidades de
  # crédito. Un préstamo de 1.250,00 que no lo sea no suma: $0, no $1,250.00.
  definition result.study_loans equals
      [Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $1,250.00 -- granted_by_credit_entity: false }]
  assertion result.studies_loan_interest_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Loans_Not_Credit_Does_Not_Add:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction
scope Test_Oracle_Madrid_W2M13_Loans_Not_Credit_Does_Not_Add:
  # El filtro del art. 12 bis.3 es por elemento: 1.000,00 de una entidad de crédito más 500,00 de
  # un prestamista que no lo es dan 1.000,00, no 1.500,00.
  definition result.study_loans equals
      [Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $1,000.00 -- granted_by_credit_entity: true }
      ; Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $500.00 -- granted_by_credit_entity: false }]
  assertion result.studies_loan_interest_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Loans_Only_Not_Credit_Two:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction
scope Test_Oracle_Madrid_W2M13_Loans_Only_Not_Credit_Two:
  # Dos préstamos y ninguno de entidad de crédito: 0 + 0 = 0, aunque el total satisfecho sea 500,00.
  definition result.study_loans equals
      [Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $200.00 -- granted_by_credit_entity: false }
      ; Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $300.00 -- granted_by_credit_entity: false }]
  assertion result.studies_loan_interest_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Loans_Three_Beneficiaries:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction
scope Test_Oracle_Madrid_W2M13_Loans_Three_Beneficiaries:
  # Art. 12 bis.2: préstamos para los estudios del propio contribuyente, de su cónyuge y de un
  # descendiente con derecho al mínimo. 300,00 + 700,00 + 200,00 = 1.200,00, sin tope que lo recorte.
  definition result.study_loans equals
      [Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $300.00 -- granted_by_credit_entity: true }
      ; Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $700.00 -- granted_by_credit_entity: true }
      ; Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $200.00 -- granted_by_credit_entity: true }]
  assertion result.studies_loan_interest_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Loans_No_Cap_One_Hundred_Thousand:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction
scope Test_Oracle_Madrid_W2M13_Loans_No_Cap_One_Hundred_Thousand:
  # El art. 12 bis no fija tope: 100.000,00 de intereses dan $100,000.00. Un módulo que importara
  # el límite de 1.031 euros del art. 12 o el de 400 euros del art. 12 ter devolvería otro importe.
  definition result.study_loans equals
      [Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $100,000.00 -- granted_by_credit_entity: true }]
  assertion result.studies_loan_interest_deduction = $100,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Loans_Cents_Add_Up:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction
scope Test_Oracle_Madrid_W2M13_Loans_Cents_Add_Up:
  # La suma de dos importes legales es exacta (ADR 003 §3.b): 0,01 + 0,02 = 0,03, sin arrastre.
  definition result.study_loans equals
      [Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $0.01 -- granted_by_credit_entity: true }
      ; Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $0.02 -- granted_by_credit_entity: true }]
  assertion result.studies_loan_interest_deduction = $0.03
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Loans_One_Cent:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction
scope Test_Oracle_Madrid_W2M13_Loans_One_Cent:
  # Frontera superior del suelo en $0: un céntimo de intereses ya se deduce entero.
  definition result.study_loans equals
      [Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $0.01 -- granted_by_credit_entity: true }]
  assertion result.studies_loan_interest_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Loans_Minus_One_Cent:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction
scope Test_Oracle_Madrid_W2M13_Loans_Minus_One_Cent:
  # Frontera inferior del suelo en $0 (ADR 003 §4.1): un céntimo negativo no puede aumentar la cuota.
  definition result.study_loans equals
      [Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: -$0.01 -- granted_by_credit_entity: true }]
  assertion result.studies_loan_interest_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Loans_Negative_Single:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction
scope Test_Oracle_Madrid_W2M13_Loans_Negative_Single:
  # Intereses negativos fuera de dominio (ADR 003 §4.4): la deducción se acota en $0, nunca en −100,00.
  definition result.study_loans equals
      [Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: -$100.00 -- granted_by_credit_entity: true }]
  assertion result.studies_loan_interest_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Loans_Negative_Net:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction
scope Test_Oracle_Madrid_W2M13_Loans_Negative_Net:
  # **Recálculo de auditoría (Oleada 2A).** El Oracle esperaba $0 con una suma única: 100,00 − 300,00
  # = −200,00 y el suelo en $0 sobre el total. La auditoría decide acotar cada interés en `0.00` antes
  # de sumarlo (ADR 003 §4.1), que es la alternativa que el propio cierre del Oracle calculaba:
  # 100,00 + 0,00 = $100.00.
  definition result.study_loans equals
      [Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $100.00 -- granted_by_credit_entity: true }
      ; Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: -$300.00 -- granted_by_credit_entity: true }]
  assertion result.studies_loan_interest_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Loans_Negative_Mixed_Net:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction
scope Test_Oracle_Madrid_W2M13_Loans_Negative_Mixed_Net:
  # **Recálculo de auditoría (Oleada 2A)**, con el total positivo: el Oracle esperaba $700.00 con la
  # suma única 1.000,00 − 300,00. Con cada interés acotado en `0.00` la deducción es 1.000,00 + 0,00 =
  # $1,000.00, la otra alternativa que dejaba escrita el cierre.
  definition result.study_loans equals
      [Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $1,000.00 -- granted_by_credit_entity: true }
      ; Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: -$300.00 -- granted_by_credit_entity: true }]
  assertion result.studies_loan_interest_deduction = $1,000.00
```

## Casos — Art. 12 ter, base y tope (MadridYoungStudiesDeduction)

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_Zero:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_Zero:
  # Frontera inferior del 50 %: matrícula 0,00 con todos los requisitos cumplidos. 0,50 × 0 = 0.
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $0.00
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_One_Cent:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_One_Cent:
  # 0,50 × 0,01 = 0,005: mitad exacta de céntimo, al alza → $0.01. Un truncamiento daría $0.00 y el
  # redondeo bancario también.
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $0.01
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_Two_Cents:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_Two_Cents:
  # 0,50 × 0,02 = 0,010 → $0.01 (u+0,01 del céntimo anterior: el producto cambia de céntimo).
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $0.02
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_Three_Cents:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_Three_Cents:
  # 0,50 × 0,03 = 0,015 → $0.02 (mitad exacta al alza).
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $0.03
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_Five_Cents:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_Five_Cents:
  # 0,50 × 0,05 = 0,025 → $0.03. El redondeo bancario daría 0,02 y el truncamiento, 0,02.
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $0.05
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $0.03
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_Seven_Cents:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_Seven_Cents:
  # 0,50 × 0,07 = 0,035 → $0.04 (mitad exacta al alza).
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $0.07
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $0.04
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_Nine_Cents:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_Nine_Cents:
  # 0,50 × 0,09 = 0,045 → $0.05. Es el céntimo que separa la media al alza del redondeo bancario
  # (0,04): el dígito anterior al 5 es par, así que el bancario baja.
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $0.09
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $0.05
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_Eleven_Cents:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_Eleven_Cents:
  # 0,50 × 0,11 = 0,055 → $0.06 (mitad exacta al alza).
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $0.11
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $0.06
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_Ninety_Nine_Cents:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_Ninety_Nine_Cents:
  # 0,50 × 0,99 = 0,495 → $0.50 (mitad exacta al alza; el truncamiento daría $0.49).
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $0.99
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $0.50
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_One_Oh_One:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_One_Oh_One:
  # 0,50 × 1,01 = 0,505 → $0.51: el arrastre de la centésima se conserva hasta el redondeo único.
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $1.01
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $0.51
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_Three_Ninety_Nine_Ninety_Nine:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_Three_Ninety_Nine_Ninety_Nine:
  # 0,50 × 399,99 = 199,995 → $200.00 (mitad exacta al alza, muy por debajo del tope).
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $399.99
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_Six_Hundred:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_Six_Hundred:
  # 0,50 × 600,00 = 300,00: el tope de 400,00 no aplica (300,00 < 400,00).
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $600.00
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_Seven_Ninety_Nine_Ninety_Six:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_Seven_Ninety_Nine_Ninety_Six:
  # 0,50 × 799,96 = 399,98: dos céntimos por debajo del tope y sin redondeo de mitad.
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $799.96
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $399.98
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_Seven_Ninety_Nine_Ninety_Seven:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_Seven_Ninety_Nine_Ninety_Seven:
  # 0,50 × 799,97 = 399,985 → $399.99: mitad exacta al alza, un céntimo por debajo del tope.
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $799.97
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $399.99
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_Cap_Below:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_Cap_Below:
  # u−0,01 del tope de 400,00 en la salida: 0,50 × 799,98 = 399,99, sin que el tope muerda.
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $799.98
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $399.99
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_Cap_Reached_By_Rounding:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_Cap_Reached_By_Rounding:
  # 0,50 × 799,99 = 399,995 → $400.00: el tope exacto se alcanza por redondeo y no recorta nada
  # (399,995 < 400,00 en decimal, así que el tope no muerde; si acotara antes de redondear, daría
  # lo mismo, pero un truncamiento daría $399.99).
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $799.99
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_Cap_Exact:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_Cap_Exact:
  # u exacto del tope: 0,50 × 800,00 = 400,000 = 400,00 (400,00 ÷ 0,50 = 800,00).
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $800.00
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_Cap_Above_Half_Cent:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_Cap_Above_Half_Cent:
  # u+0,01 de la matrícula: 0,50 × 800,01 = 400,005, que el tope de 400,00 recorta a $400.00.
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $800.01
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_Cap_Above_One_Cent:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_Cap_Above_One_Cent:
  # El primer importe de dos decimales cuyo 50 % supera el tope en un céntimo entero:
  # 0,50 × 800,02 = 400,01 → $400.00 (el tope recorta 0,01).
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $800.02
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_Wide_Above_Cap:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_Wide_Above_Cap:
  # Muy por encima del tope: 0,50 × 20.000,00 = 10.000,00, recortado a $400.00 (recorta 9.600,00).
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $20,000.00
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_Negative:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_Negative:
  # Matrícula negativa (fuera de dominio, ADR 003 §4.4): 0,50 × −100,00 = −50,00, acotado en $0.
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals -$100.00
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Fees_Minus_One_Cent:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Fees_Minus_One_Cent:
  # Frontera inferior del suelo en $0 (ADR 003 §4.1): 0,50 × −0,01 = −0,005, que no puede aumentar
  # la cuota.
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals -$0.01
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $0
```

## Casos — Art. 12 ter, edad de 30 años

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Age_Zero:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Age_Zero:
  # El texto no fija edad mínima: «menores de 30 años» no tiene tope inferior y el contrato no
  # recibe otra condición de edad. 0,50 × 200,00 = 100,00.
  definition result.taxpayer_age equals 0
  definition result.registration_fees_paid equals $200.00
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Age_Twenty_Nine:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Age_Twenty_Nine:
  # u−1 del umbral de edad: 29 años es «menor de 30» → 0,50 × 200,00 = $100.00.
  definition result.taxpayer_age equals 29
  definition result.registration_fees_paid equals $200.00
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Age_Thirty:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Age_Thirty:
  # u del umbral: 30 años ya no es «menor de 30» (ADR 003 §1.1: «menor de N» es `< N`), así que la
  # deducción es $0 aunque la matrícula sea de 200,00.
  definition result.taxpayer_age equals 30
  definition result.registration_fees_paid equals $200.00
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Age_Thirty_One:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Age_Thirty_One:
  # u+1 del umbral: 31 años tampoco. Con el de 29 del caso anterior, fija que el corte es 30 y no
  # 35 ni 25 (los del art. 12 y del art. 10 del mismo texto).
  definition result.taxpayer_age equals 31
  definition result.registration_fees_paid equals $200.00
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $0
```

## Casos — Art. 12 ter, 300 días de alta

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Days_Zero:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Days_Zero:
  # Frontera inferior del umbral de 300 días: 0 días de alta no llega al mínimo → $0.
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $200.00
  definition result.social_security_registered_days equals 0
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Days_Two_Ninety_Nine:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Days_Two_Ninety_Nine:
  # u−1 del umbral de días: 299 no llega a «al menos 300» → $0.
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $200.00
  definition result.social_security_registered_days equals 299
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Days_Three_Hundred:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Days_Three_Hundred:
  # u del umbral: «al menos, durante 300 días» es «igual o superior a 300» (ADR 003 §1.1), así que
  # 300 días entra: 0,50 × 200,00 = $100.00.
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $200.00
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Days_Three_Hundred_One:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Days_Three_Hundred_One:
  # u+1 del umbral: 301 días entra igual; el mínimo no es un intervalo cerrado por arriba.
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $200.00
  definition result.social_security_registered_days equals 301
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Days_Negative:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Days_Negative:
  # Días negativos (fuera de dominio, ADR 003 §4.4): no alcanzan los 300 y la salida es $0.
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $200.00
  definition result.social_security_registered_days equals -1
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $0
```

## Casos — Art. 12 ter, acumulación de los tres requisitos

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Full_Course_False:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Full_Course_False:
  # Art. 12 ter.2: «Será necesario … la matriculación en el curso completo». Con matrícula de
  # 800,00 —el importe del tope exacto— y edad y días cumplidos, la falta de curso completo da $0.
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $800.00
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals false
  assertion result.young_studies_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Age_Excludes_Cap_Amount:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Age_Excludes_Cap_Amount:
  # La misma matrícula de 800,00 con 30 años: solo falla la edad y la salida sigue siendo $0. El
  # trío de casos con este importe fija que las tres condiciones son acumulativas.
  definition result.taxpayer_age equals 30
  definition result.registration_fees_paid equals $800.00
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_Days_Exclude_Cap_Amount:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_Days_Exclude_Cap_Amount:
  # La misma matrícula de 800,00 con 299 días: solo fallan los días → $0.
  definition result.taxpayer_age equals 29
  definition result.registration_fees_paid equals $800.00
  definition result.social_security_registered_days equals 299
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_All_Requirements_Fail:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_All_Requirements_Fail:
  # Los tres requisitos incumplidos a la vez: 30 años, 299 días y sin curso completo → $0. Como no
  # hay `label`, el orden en que se nieguen es indiferente y no puede haber `Conflict`.
  definition result.taxpayer_age equals 30
  definition result.registration_fees_paid equals $800.00
  definition result.social_security_registered_days equals 299
  definition result.full_course_enrolled equals false
  assertion result.young_studies_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M13_All_Requirements_Met_Cap_Amount:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction
scope Test_Oracle_Madrid_W2M13_All_Requirements_Met_Cap_Amount:
  # El cuarto caso del cuarteto, con los tres requisitos cumplidos: 0,50 × 800,00 = 400,00 = $400.00.
  # Es el contraste que separa el $0 de los tres casos anteriores de una condición bien leída.
  definition result.taxpayer_age equals 25
  definition result.registration_fees_paid equals $800.00
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  assertion result.young_studies_deduction = $400.00
```

## Cierre del Oracle

Cobertura de las clases de entrada: `empty_and_singleton_list` con `study_loans equals []`
(`Loans_Empty_List`), con listas de un solo préstamo de entidad de crédito y de prestamista que no
lo es, y con listas de dos y de tres. `negative_money`, `zero_divisor` y `boundary_dates` no son
clases declaradas por el ticket, pero se prueban importes negativos en los dos `scope` y días
negativos, porque el suelo en $0 del ADR 003 §4.1 y el filtro del art. 12 bis.3 son justo donde el
céntimo discrimina.

Los umbrales del backlog: 400,00 euros en `u−0,01` (799,98 → $399.99), `u` (800,00 → $400.00) y
`u+0,01` (800,02 → $400.00, con el tope recortando), más 799,99 (el redondeo alcanza el tope) y
20.000,00; el 50 % en el céntimo donde el producto cambia de valor redondeado (0,01, 0,02, 0,03,
0,05, 0,07, 0,09, 0,11, 0,99 y 1,01); los 30 años en 0, 29, 30 y 31; los 300 días en 0, 299, 300,
301 y −1. El umbral de 5 meses no tiene entrada en la `catala-metadata` congelada y queda como duda
del cierre, no como caso inventado.

El art. 12 bis no tiene tope ni porcentaje: sus casos son sumas exactas en las que el 100 % y la
ausencia de límite se distinguen de cualquier porcentaje o tope importado de otro artículo. El
art. 12 ter encadena un único producto con el tope en `decimal` y el redondeo único, y las mitades
exactas del fichero (0,005; 0,015; 0,025; 0,035; 0,045; 0,055; 0,495; 0,505; 199,995; 399,985 y
399,995) van al alza hacia $0.01, $0.02, $0.03, $0.04, $0.05, $0.06, $0.50, $0.51, $200.00, $399.99
y $400.00. El truncamiento falla en todas; el redondeo bancario, en 0,005, 0,025, 0,045, 0,505 y
399,985, que son los cinco casos que separan la regla del ADR 003 §3 de la del lenguaje de enfrente.
