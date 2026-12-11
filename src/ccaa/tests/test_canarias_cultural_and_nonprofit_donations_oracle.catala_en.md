> Using Canarias_cultural_and_nonprofit_donations

# Tests (Oracle) — W2-CA-05 Donaciones para fines culturales, deportivos, investigación o docencia (art. 4 bis) y donaciones a entidades sin ánimo de lucro (art. 4 ter)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo
es que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del
ticket.

Norma fijada: `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (BOC-j-2009-90008, commit
`7951aeec6dd13c96af46133e271ba20e790e01e2`), artículo **4 bis** (líneas 158-186), artículo
**4 ter** (líneas 188-205) y artículo **5** (líneas 207-217). La interfaz que se prueba es la
`catala-metadata` congelada por el Planner en `docs/wave2_backlog/canarias.json`, con huella
`e05b206b8eff43f037452050adeff61c319d89217151a5154ccc1ff5c0e62dd9`.

## 0. Texto fijado (cita literal)

### Artículo 4 bis (líneas 158-186)

```text
###### Artículo 4 bis. Deducción por donaciones y aportaciones para fines culturales, deportivos, investigación o docencia.

Los contribuyentes podrán deducir el 15 por 100, con el límite del 5 por 100 de la cuota íntegra autonómica, de las donaciones y aportaciones efectuadas para los destinatarios y finalidades que se indican a continuación:

a) Las donaciones dinerarias efectuadas a la Administración pública de la Comunidad Autónoma de Canarias, corporaciones locales canarias y a las entidades públicas de carácter cultural, deportivo o de investigación que dependan de las mismas, siempre que se destinen a la financiación de programas de gasto o actuaciones que tengan por objeto la promoción de cualquier actividad cultural, deportiva o de investigación distinta de las descritas en los artículos 3 y 4.

La base máxima de deducción, a estos efectos, será de 50.000 euros por periodo impositivo.

b) Las donaciones dinerarias efectuadas a empresas culturales con fondos propios inferiores a 300.000 euros, cuya actividad sea la cinematografía, las artes escénicas, la música, la pintura y otras artes visuales o audiovisuales o la edición, siempre que se destinen al desarrollo de su actividad.

La base máxima de deducción, a estos efectos, será de 3.000 euros por periodo impositivo.

c) Las donaciones dinerarias efectuadas a empresas científicas con fondos propios inferiores a 300.000 euros, cuya actividad principal sea la investigación, siempre que se destinen al desarrollo de su actividad.

La base máxima de deducción, a estos efectos, será de 3.000 euros por periodo impositivo.

d) Las donaciones dinerarias efectuadas a las universidades públicas y privadas, a los centros de investigación y a los centros superiores de enseñanzas artísticas de la Comunidad Autónoma de Canarias, cuando se destinen a la financiación de programas de gasto o actuaciones que tengan por objeto actividades de investigación o docencia.

La base máxima de deducción, a estos efectos, será de 50.000 euros por periodo impositivo.

e) Las donaciones dinerarias efectuadas a las universidades públicas de la Comunidad Autónoma de Canarias y a los centros públicos de enseñanzas artísticas superiores de la citada comunidad con destino a la financiación de programas de gasto o actuaciones para el fomento del acceso a la educación superior.

La base máxima de deducción, a estos efectos, será de 50.000 euros por periodo impositivo.

f) Las aportaciones de capital efectuadas a empresas de base tecnológica creadas o desarrolladas a partir de patentes o de resultados generados por proyectos de investigación realizados en universidades canarias.

La base máxima de la deducción, a estos efectos, será de 50.000 euros por periodo impositivo.
```

### Artículo 4 ter (líneas 188-205)

```text
###### Artículo 4 ter. Deducción por donaciones a entidades sin ánimo de lucro.

1\. Los contribuyentes podrán aplicar en la cuota autonómica una deducción adicional a la prevista en el artículo 68.3 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, por los donativos, donaciones y aportaciones a las entidades a quienes se refiere la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, de acuerdo con la siguiente escala:

| Base de deducción importe hasta | Porcentaje de deducción |
| --- | --- |
| 150 euros. | 20 |
| Resto base de deducción. | 15 |

Si en los dos periodos impositivos inmediatos anteriores se hubieran realizado donativos, donaciones o aportaciones con derecho a deducción en favor de una misma entidad por importe igual o superior, en cada uno de ellos, al del ejercicio anterior, el porcentaje de deducción aplicable a la base de la deducción en favor de esa misma entidad que exceda de 150 euros será el 17,5%.

2\. La base de la deducción a la que se refiere este artículo no podrá exceder del 10% de la base liquidable del contribuyente. La base de la deducción será la definida en la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo.

3\. La deducción a la que se refiere el presente artículo será incompatible con las previstas en los artículos 3 y 4 bis de esta ley cuando la misma se aplique sobre las cantidades aportadas a los mismos beneficiarios perceptores de los donativos, donaciones y aportaciones que originan la aplicación de aquella.
```

### Artículo 5 (líneas 207-217)

```text
###### Artículo 5. Requisitos para la aplicación de las deducciones anteriores.

La aplicación por el contribuyente de las deducciones previstas en los artículos 3, 4 y 4-bis de este texto refundido exigirá el cumplimiento de los requisitos siguientes:

a) Obtener de la entidad donataria certificación en la que figure, además del número de identificación fiscal y de los datos de identificación personal del donante y de la entidad donataria, fecha y destino del donativo, y su importe, cuando este sea dinerario. Tratándose de donaciones no dinerarias, deberá acreditarse el valor de los bienes donados, mediante certificación expedida por la empresa de base tecnológica beneficiaria, así como los datos identificativos del documento público u otro documento auténtico acreditativo de la entrega del bien o derecho donado.

b) En el caso de la deducción regulada en el artículo 4-bis, cuando el destinatario de la donación sea una entidad o universidad canaria de naturaleza pública, en la certificación expedida a la que se refiere la letra anterior se le incorporará la identificación del proyecto de interés cultural, deportivo investigación o docente. Cuando el donatario tenga naturaleza privada, deberá constar una certificación adicional, expedida por la consejería competente, en la que se haga constar que el citado proyecto es de interés cultural, deportivo de investigación o docente.

c) Constar en la certificación señalada en la letra a) anterior la mención expresa de que la donación se haya efectuado de manera irrevocable y de que la misma se ha aceptado. La revocación de la donación determinará la obligación de ingresar las cuotas correspondientes a los beneficios disfrutados en el periodo impositivo del ejercicio en el que dicha revocación se produzca, sin perjuicio de los intereses de demora que procedan.
```

## 1. Interfaz probada

| Scope | Entradas | Internos | Salida |
| :--- | :--- | :--- | :--- |
| `CanariasCulturalDonationsDeduction` (art. 4 bis) | `public_administration_donation_base` (letra a), `cultural_company_donation_base` (b), `scientific_company_donation_base` (c), `university_or_research_donation_base` (d), `higher_education_access_donation_base` (e), `technology_based_capital_contribution_base` (f), `regional_gross_tax` | `limited_donation_bases`, `cultural_deduction_before_limit`, `quota_limit` | `cultural_donations_deduction` |
| `CanariasNonProfitDonationsDeduction` (art. 4 ter) | `donation_recipients` (lista de `CanariasDonationRecipient`), `general_taxable_base`, `savings_taxable_base` | `recipient_base_sum`, `contributor_taxable_base`, `deduction_base_limit`, `base_scale_factor`, `donations_deduction_before_limit` | `non_profit_donations_deduction` |

`CanariasDonationRecipient` aporta `deduction_base` (`money`) y
`repeated_donation_to_same_entity` (`boolean`). Ningún caso de este fichero define un `internal`:
los internos son de la implementación y aquí solo se juzga la salida publicada. No hay ninguna
entrada de fecha, así que la clase `boundary_dates` no tiene campo sobre el que ejercerse (tampoco
está entre las `edge_classes` del ticket).

## 2. Convenciones con las que se calculan los esperados

1. **«con el límite del 5 por 100» y «no podrá exceder del 10%» → `<=`** (ADR 003 §1.1, fila «no
   supere / no exceda»): el valor exacto del límite **no recorta** nada. `15 % × base = 5 % × cuota`
   devuelve la deducción íntegra, y `base = 10 % × base liquidable` no genera `base_scale_factor`.
2. **«hasta 150 euros» en la cabecera de la escala del art. 4 ter.1 → el límite pertenece al tramo
   inferior** (ADR 003 §1.2, regla 2 para tablas de escala): 150,00 exactos van íntegros al 20 % y
   el 15 % (o el 17,5 %) arranca en 150,01. La coherencia de la tabla se comprueba por su propia
   identidad de cierre: `20 % × 150,00 = 30,00`, que es la cuota del primer tramo (§11, caso `At`).
   Esta escala **no tiene columna «cuota íntegra»** que contrastar más allá de esa identidad, a
   diferencia de las escalas de los arts. 63.1, 65 y 66.1 LIRPF.
3. **«por importe igual o superior … al del ejercicio anterior»** (art. 4 ter.1, párrafo segundo) es
   el hecho `repeated_donation_to_same_entity` del llamador: la norma no da ninguna cifra que
   comparar dentro del módulo, solo la condición. Cuando es `true`, el 17,5 % **sustituye** al 15 %
   «en favor de esa misma entidad que exceda de 150 euros»; no se suma. Es por entidad: dos
   entidades pueden tener tipos de resto distintos en el mismo *scope* (§12, caso mixto).
4. **La escala del art. 4 ter.1 es por entidad y no una bolsa única del contribuyente**: «la base de
   la deducción en favor de **esa misma entidad**», y la escala se aplica a «la base de la deducción
   … definida en la Ley 49/2002», que es el importe del donativo a esa entidad. Los 150 euros del
   tramo del 20 % se repiten por cada entidad (§11, caso de dos entidades de 150,00).
5. **«La base liquidable del contribuyente» es la suma de la general y la del ahorro** (ADR 006 §5,
   arts. 50 y 51 LIRPF): `contributor_taxable_base = general_taxable_base + savings_taxable_base`,
   sumada **algebraicamente** (una base negativa compensa a la otra, §16). El 10 % se compara en
   `decimal` (ADR 003 §3.a) y el resultado se convierte a `money` una sola vez, porque el límite es
   un importe legal.
6. **Un solo redondeo por resultado legal** (ADR 003 §3.c.1 y §3.d, y la `rounding_notes` del
   ticket): el porcentaje, el prorrateo del exceso y el tope se componen en `decimal` y se convierten
   a `money` **una sola vez**, en el último paso. Dos casos están construidos para que encadenar los
   productos en `money` cambie el resultado en céntimos visibles: el del art. 4 bis con seis bases de
   149,90 (§10, `134,91` frente a `134,94`) y el del art. 4 ter con dos entidades de 149,97 (§14,
   `59,99` frente a `59,98`). Si fallan, el hallazgo es el encadenamiento de redondeos, no la
   aritmética.
7. **Suelo en `$0` en cada deducción y en cada sumando por separado** (ADR 003 §4.1, regla de las
   deducciones en cuota): cada base del art. 4 bis se acota en `Money.max of $0, (…)` **antes** de
   sumarse, de modo que una donación negativa no compensa a las demás (§8, caso de base negativa); y
   la salida de los dos *scope* es `Money.max of $0, (…)`, de modo que un 5 % negativo de la cuota o
   una base liquidable negativa no devuelven una deducción negativa (§8 y §16).
8. **Fracciones que prorratean, acotadas en `[0, 1]`** (ADR 003 §3.e.2): `base_scale_factor` es `1`
   cuando la base no excede del 10 % de la base liquidable y, cuando lo excede, el cociente
   `deduction_base_limit ÷ recipient_base_sum`, con el divisor a salvo de cero (§15, lista de
   entidades con base `$0.00`). Una base liquidable negativa deja el factor en `0` y la deducción en
   `$0.00` (§16).
9. **Divisores a salvo de cero** (`zero_divisor`): `recipient_base_sum` a `$0.00`, que es el divisor
   del `base_scale_factor`, no puede producir un conflicto ni un cociente; la deducción de una
   entidad sin base es `$0.00` (§15).
10. **Art. 4 ter.3 no es una excepción dentro de ningún *scope*.** Compara dos deducciones distintas
    («las previstas en los artículos 3 y 4 bis») sobre «las cantidades aportadas a los mismos
    beneficiarios perceptores»: los dos *scope* publican su importe legal completo y el llamador
    entrega `$0` en la que no aplique (ADR 004 §2 y el `incompatibilities` del fragmento del
    backlog). §17 lo fija con el mismo donativo en los dos *scope*.

## 3. Aritmética a mano de los dos *scope*

**`CanariasCulturalDonationsDeduction` (art. 4 bis).** Con
`c_x = max(0, min(máximo_x, base_x))` y los máximos `50.000` en a), d), e) y f) y `3.000` en b) y c):

```text
bases   = c_a + c_b + c_c + c_d + c_e + c_f              (money, cada sumando acotado en 0)
bruta   = 0,15 × bases                                   (decimal)
tope    = 5 % × regional_gross_tax                       (money, importe legal)
salida  = max(0, min(bruta, tope))
```

**`CanariasNonProfitDonationsDeduction` (art. 4 ter).** Con `S = Σ deduction_base` y
`L = 10 % × (general_taxable_base + savings_taxable_base)`:

```text
factor  = 1                si S <= L
factor  = L / S            si S >  L                     (divisor protegido si S = 0)
b_i     = max(0, deduction_base_i) × factor              (decimal)
salida  = max(0, Σ_i [0,20 × min(b_i, 150) + t_i × max(b_i − 150, 0)])
          con t_i = 17,5 % si repeated_donation_to_same_entity_i, 15 % si no
```

Los dos importes intermedios que la ley nombra (`tope` del 5 % y `L` del 10 %) son importes legales
y por eso se redondean a céntimos; todo lo demás se arrastra en `decimal`.

## 4. Art. 4 bis — suma vacía y lista de un solo elemento (`empty_and_singleton_list`)

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_Suma_Vacia:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_Suma_Vacia:
  # Lista vacía de bases: las seis letras a 0,00. Suma 0,00 → 15 % × 0,00 = 0,00; el 5 % de
  # 50.000,00 son 2.500,00 y no recorta. Salida 0,00.
  definition result.public_administration_donation_base equals $0.00
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $50,000.00
  assertion result.cultural_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_Lista_Unitaria:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_Lista_Unitaria:
  # Lista de un solo elemento: solo la letra a) con 1.000,00. 15 % × 1.000,00 = 150,00; tope
  # 5 % × 100.000,00 = 5.000,00. Salida 150,00.
  definition result.public_administration_donation_base equals $1,000.00
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.cultural_donations_deduction = $150.00
```

## 5. Art. 4 bis.b) y c) — frontera de la base máxima de 3.000,00

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_LetraB_Base_2999_99:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_LetraB_Base_2999_99:
  # u − 0,01 del máximo de la letra b): 2.999,99 no se acota. 0,15 × 2.999,99 = 449,9985 →
  # 450,00 al céntimo. Tope 5 % × 50.000,00 = 2.500,00, no recorta. Salida 450,00.
  definition result.public_administration_donation_base equals $0.00
  definition result.cultural_company_donation_base equals $2,999.99
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $50,000.00
  assertion result.cultural_donations_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_LetraB_Base_3000_00:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_LetraB_Base_3000_00:
  # u del máximo de la letra b): la base es exactamente 3.000,00 y no se recorta. 0,15 × 3.000,00
  # = 450,00. Tope 2.500,00. Salida 450,00.
  definition result.public_administration_donation_base equals $0.00
  definition result.cultural_company_donation_base equals $3,000.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $50,000.00
  assertion result.cultural_donations_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_LetraB_Base_3000_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_LetraB_Base_3000_01:
  # u + 0,01 del máximo de la letra b): 3.000,01 se acota a 3.000,00 («La base máxima de
  # deducción … será de 3.000 euros»). 0,15 × 3.000,00 = 450,00; sin acotar serían 450,00 con
  # 15 céntimos de base perdida. Tope 2.500,00. Salida 450,00.
  definition result.public_administration_donation_base equals $0.00
  definition result.cultural_company_donation_base equals $3,000.01
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $50,000.00
  assertion result.cultural_donations_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_LetraB_Base_Muy_Por_Encima:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_LetraB_Base_Muy_Por_Encima:
  # La base máxima no es un aviso: con 6.000,00 la letra b) solo aporta 3.000,00 y la deducción
  # es 0,15 × 3.000,00 = 450,00. Sin acotar serían 900,00. Tope 2.500,00. Salida 450,00.
  definition result.public_administration_donation_base equals $0.00
  definition result.cultural_company_donation_base equals $6,000.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $50,000.00
  assertion result.cultural_donations_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_LetraC_Base_3000_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_LetraC_Base_3000_01:
  # La letra c) repite el máximo de 3.000,00 pero es una base distinta: 3.000,01 se acota a
  # 3.000,00 y la deducción es 0,15 × 3.000,00 = 450,00. Tope 2.500,00. Salida 450,00.
  definition result.public_administration_donation_base equals $0.00
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $3,000.01
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $50,000.00
  assertion result.cultural_donations_deduction = $450.00
```

## 6. Art. 4 bis.a), d), e) y f) — frontera de la base máxima de 50.000,00

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_LetraA_Base_49999_99:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_LetraA_Base_49999_99:
  # u − 0,01 del máximo de la letra a): 49.999,99 no se acota. 0,15 × 49.999,99 = 7.499,9985 →
  # 7.500,00 al céntimo. Tope 5 % × 2.000.000,00 = 100.000,00. Salida 7.500,00.
  definition result.public_administration_donation_base equals $49,999.99
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $2,000,000.00
  assertion result.cultural_donations_deduction = $7,500.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_LetraA_Base_50000_00:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_LetraA_Base_50000_00:
  # u del máximo de la letra a): 50.000,00 exactos, sin acotar. 0,15 × 50.000,00 = 7.500,00.
  # Tope 100.000,00. Salida 7.500,00.
  definition result.public_administration_donation_base equals $50,000.00
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $2,000,000.00
  assertion result.cultural_donations_deduction = $7,500.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_LetraA_Base_50000_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_LetraA_Base_50000_01:
  # u + 0,01 del máximo de la letra a): 50.000,01 se acota a 50.000,00. 0,15 × 50.000,00 =
  # 7.500,00. Tope 100.000,00. Salida 7.500,00.
  definition result.public_administration_donation_base equals $50,000.01
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $2,000,000.00
  assertion result.cultural_donations_deduction = $7,500.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_LetraD_Base_Muy_Por_Encima:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_LetraD_Base_Muy_Por_Encima:
  # Letra d) con 70.000,00: se acota a 50.000,00 y aporta 0,15 × 50.000,00 = 7.500,00. Sin
  # acotar serían 10.500,00. Tope 5 % × 2.000.000,00 = 100.000,00. Salida 7.500,00.
  definition result.public_administration_donation_base equals $0.00
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $70,000.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $2,000,000.00
  assertion result.cultural_donations_deduction = $7,500.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_LetrasE_F_En_Su_Maximo:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_LetrasE_F_En_Su_Maximo:
  # Letras e) y f) en su máximo de 50.000,00 cada una: bases 100.000,00; 0,15 × 100.000,00 =
  # 15.000,00. Tope 5 % × 2.000.000,00 = 100.000,00. Salida 15.000,00.
  definition result.public_administration_donation_base equals $0.00
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $50,000.00
  definition result.technology_based_capital_contribution_base equals $50,000.00
  definition result.regional_gross_tax equals $2,000,000.00
  assertion result.cultural_donations_deduction = $15,000.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_Seis_Letras_En_Su_Maximo:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_Seis_Letras_En_Su_Maximo:
  # Las seis bases en su máximo: 50.000,00 × 4 (a, d, e, f) + 3.000,00 × 2 (b, c) = 206.000,00.
  # 0,15 × 206.000,00 = 30.900,00. El tope es 5 % × 618.000,00 = 30.900,00, exactamente igual a
  # la deducción: «no podrá exceder» es <= (ADR 003 §1.1) y no recorta nada. Salida 30.900,00.
  definition result.public_administration_donation_base equals $50,000.00
  definition result.cultural_company_donation_base equals $3,000.00
  definition result.scientific_company_donation_base equals $3,000.00
  definition result.university_or_research_donation_base equals $50,000.00
  definition result.higher_education_access_donation_base equals $50,000.00
  definition result.technology_based_capital_contribution_base equals $50,000.00
  definition result.regional_gross_tax equals $618,000.00
  assertion result.cultural_donations_deduction = $30,900.00
```

## 7. Art. 4 bis — frontera del límite del 5 % de la cuota íntegra autonómica

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_Tope_Por_Debajo:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_Tope_Por_Debajo:
  # Deducción bruta 0,15 × 10.000,00 = 1.500,00. Tope 5 % × 29.999,00 = 1.499,95, que es menor:
  # se aplica el tope. Salida 1.499,95.
  definition result.public_administration_donation_base equals $10,000.00
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $29,999.00
  assertion result.cultural_donations_deduction = $1,499.95
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_Tope_Exacto:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_Tope_Exacto:
  # Deducción bruta 0,15 × 10.000,00 = 1.500,00 y tope 5 % × 30.000,00 = 1.500,00: coinciden, y
  # «no podrá exceder» deja pasar el valor exacto (ADR 003 §1.1). Salida 1.500,00.
  definition result.public_administration_donation_base equals $10,000.00
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $30,000.00
  assertion result.cultural_donations_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_Tope_Por_Encima:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_Tope_Por_Encima:
  # Tope 5 % × 30.001,00 = 1.500,05, mayor que la deducción bruta 1.500,00: no recorta. Salida
  # 1.500,00.
  definition result.public_administration_donation_base equals $10,000.00
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $30,001.00
  assertion result.cultural_donations_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_Tope_Recorta:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_Tope_Recorta:
  # Deducción bruta 0,15 × 10.000,00 = 1.500,00 con tope 5 % × 20.000,00 = 1.000,00. Salida
  # 1.000,00 (sin tope serían 1.500,00).
  definition result.public_administration_donation_base equals $10,000.00
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $20,000.00
  assertion result.cultural_donations_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_Tope_Redondeo_A_Centimos:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_Tope_Redondeo_A_Centimos:
  # El tope es un importe legal y se redondea a céntimos: 5 % × 12.345,67 = 617,2835 → 617,28.
  # Es menor que la deducción bruta 1.500,00, así que la salida es el tope: 617,28.
  definition result.public_administration_donation_base equals $10,000.00
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $12,345.67
  assertion result.cultural_donations_deduction = $617.28
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_Cuota_Cero:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_Cuota_Cero:
  # Cuota íntegra autonómica 0,00: el 5 % es 0,00 y el tope deja la deducción en 0,00 aunque la
  # base sea 10.000,00 (bruta 1.500,00).
  definition result.public_administration_donation_base equals $10,000.00
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $0.00
  assertion result.cultural_donations_deduction = $0.00
```

## 8. Art. 4 bis — base y cuota negativas (`negative_money`)

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_Base_Negativa:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_Base_Negativa:
  # Importe negativo literal en la letra a): −1.000,00. La deducción es una minoración en cuota y
  # cada sumando se acota en 0 por separado (ADR 003 §4.1), de modo que la letra a) aporta 0,00 y
  # NO compensa a la letra b), que aporta 2.000,00. Suma 2.000,00 → 0,15 × 2.000,00 = 300,00.
  # Tope 5 % × 100.000,00 = 5.000,00. Salida 300,00 (con compensación de signos serían 150,00).
  definition result.public_administration_donation_base equals -$1,000.00
  definition result.cultural_company_donation_base equals $2,000.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.cultural_donations_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_Cuota_Negativa:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_Cuota_Negativa:
  # Importe negativo literal en la cuota: −5.000,00 → 5 % = −250,00. La deducción no puede ser
  # negativa (ADR 003 §4.1): suelo en 0,00. Salida 0,00.
  definition result.public_administration_donation_base equals $1,000.00
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals -$5,000.00
  assertion result.cultural_donations_deduction = $0.00
```

## 9. Art. 4 bis — el 15 % del artículo y sus céntimos

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_Quince_Por_Ciento_Redondeo:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_Quince_Por_Ciento_Redondeo:
  # «podrán deducir el 15 por 100»: 0,15 × 1.234,57 = 185,1855 → 185,19 al céntimo más próximo
  # (ADR 003 §3.d, se redondea y no se trunca). Tope 5 % × 100.000,00 = 5.000,00. Salida 185,19.
  definition result.public_administration_donation_base equals $1,234.57
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.cultural_donations_deduction = $185.19
```

## 10. Art. 4 bis — un solo redondeo por resultado legal (ADR 003 §3.c.1)

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4bis_Redondeo_Unico_Seis_Letras:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4bis_Redondeo_Unico_Seis_Letras:
  # Seis bases de 149,90, ninguna acotada: suma 6 × 149,90 = 899,40 y 0,15 × 899,40 = 134,91
  # exactos. El 15 % se aplica una sola vez sobre la base agregada (ADR 003 §3.c.1 y la nota de
  # redondeo del ticket). Encadenando seis productos en `money` saldría 6 × 22,49 = 134,94: si
  # este caso falla, el hallazgo es el encadenamiento, no la aritmética. Tope 5 % × 100.000,00 =
  # 5.000,00. Salida 134,91.
  definition result.public_administration_donation_base equals $149.90
  definition result.cultural_company_donation_base equals $149.90
  definition result.scientific_company_donation_base equals $149.90
  definition result.university_or_research_donation_base equals $149.90
  definition result.higher_education_access_donation_base equals $149.90
  definition result.technology_based_capital_contribution_base equals $149.90
  definition result.regional_gross_tax equals $100,000.00
  assertion result.cultural_donations_deduction = $134.91
```

## 11. Art. 4 ter — la escala del apartado 1 y su umbral de 150,00

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Base_0_00:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Base_0_00:
  # Donativo de 0,00: primer tramo 0,20 × 0,00 = 0,00 y no hay resto. Límite 10 % × (20.000,00 +
  # 0,00) = 2.000,00, que no recorta. Salida 0,00. Es también la evidencia de base nula para el
  # divisor (clase zero_divisor): la única entidad tiene deduction_base $0.00.
  definition result.donation_recipients equals [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $0.00 -- repeated_donation_to_same_entity: false }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Base_0_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Base_0_01:
  # Frontera inferior del importe: donativo de 0,01. 0,20 × 0,01 = 0,002 → 0,00 al céntimo.
  # Límite 2.000,00. Salida 0,00.
  definition result.donation_recipients equals [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $0.01 -- repeated_donation_to_same_entity: false }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Base_149_99:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Base_149_99:
  # u − 0,01 del umbral de 150: 0,20 × 149,99 = 29,998 → 30,00. Límite 10 % × 100.000,00 =
  # 10.000,00. Salida 30,00.
  definition result.donation_recipients equals [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $149.99 -- repeated_donation_to_same_entity: false }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Base_150_00:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Base_150_00:
  # u del umbral de 150: la fila «150 euros. | 20» cierra el primer tramo y el límite pertenece al
  # tramo inferior (ADR 003 §1.2), así que 150,00 van íntegros al 20 %: 0,20 × 150,00 = 30,00. Es
  # además la identidad de cierre de la tabla del art. 4 ter.1. Límite 10.000,00. Salida 30,00.
  definition result.donation_recipients equals [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $150.00 -- repeated_donation_to_same_entity: false }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Base_150_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Base_150_01:
  # u + 0,01 del umbral de 150: 0,20 × 150,00 + 0,15 × 0,01 = 30,00 + 0,0015 = 30,0015 → 30,00.
  # Límite 10.000,00. Salida 30,00.
  definition result.donation_recipients equals [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $150.01 -- repeated_donation_to_same_entity: false }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Base_300_00:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Base_300_00:
  # Composición de la escala: 0,20 × 150,00 = 30,00 y el resto («Resto base de deducción», 15 %)
  # 0,15 × 150,00 = 22,50. Total 52,50. Límite 10.000,00. Salida 52,50.
  definition result.donation_recipients equals [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $300.00 -- repeated_donation_to_same_entity: false }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $52.50
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Dos_Entidades_150_00_Cada_Una:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Dos_Entidades_150_00_Cada_Una:
  # El tramo del 20 % es «en favor de esa misma entidad»: cada entidad tiene sus 150 euros.
  # Entidad 1: 0,20 × 150,00 = 30,00. Entidad 2: 0,20 × 150,00 = 30,00. Total 60,00. Con una
  # bolsa única por contribuyente serían 30,00 + 0,15 × 150,00 = 52,50. Límite 10 % ×
  # 100.000,00 = 10.000,00. Salida 60,00.
  definition result.donation_recipients equals [
    Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $150.00 -- repeated_donation_to_same_entity: false };
    Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $150.00 -- repeated_donation_to_same_entity: false }
  ]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $60.00
```

## 12. Art. 4 ter.1, párrafo segundo — el 17,5 % de la donación reiterada

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Reiterada_3000_00:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Reiterada_3000_00:
  # Donación reiterada de 3.000,00: el exceso de 150 va al 17,5 %. 0,20 × 150,00 = 30,00 y
  # 0,175 × 2.850,00 = 498,75. Total 528,75. Límite 10 % × 100.000,00 = 10.000,00. Salida 528,75.
  definition result.donation_recipients equals [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $3,000.00 -- repeated_donation_to_same_entity: true }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $528.75
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_No_Reiterada_3000_00:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_No_Reiterada_3000_00:
  # El mismo donativo de 3.000,00 sin reiteración: el exceso va al 15 %. 0,20 × 150,00 = 30,00 y
  # 0,15 × 2.850,00 = 427,50. Total 457,50. Límite 10.000,00. Salida 457,50. El par con el caso
  # anterior aísla el efecto del 17,5 % (72,50 de diferencia).
  definition result.donation_recipients equals [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $3,000.00 -- repeated_donation_to_same_entity: false }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $457.50
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Reiterada_150_00:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Reiterada_150_00:
  # Donación reiterada de 150,00 exactos: el 17,5 % grava «la base … que exceda de 150 euros» y no
  # hay exceso. 0,20 × 150,00 = 30,00. Límite 10.000,00. Salida 30,00.
  definition result.donation_recipients equals [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $150.00 -- repeated_donation_to_same_entity: true }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Reiterada_150_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Reiterada_150_01:
  # Donación reiterada de 150,01: 0,20 × 150,00 + 0,175 × 0,01 = 30,00 + 0,00175 = 30,00175 →
  # 30,00. Límite 10.000,00. Salida 30,00.
  definition result.donation_recipients equals [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $150.01 -- repeated_donation_to_same_entity: true }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Reiterada_1000_00:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Reiterada_1000_00:
  # Donación reiterada de 1.000,00: 0,20 × 150,00 = 30,00 y 0,175 × 850,00 = 148,75. Total
  # 178,75. Límite 10.000,00. Salida 178,75.
  definition result.donation_recipients equals [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $1,000.00 -- repeated_donation_to_same_entity: true }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $178.75
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Reiterada_Y_No_Reiterada:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Reiterada_Y_No_Reiterada:
  # Dos entidades con bases distintas y tipos de resto distintos, que es lo que permiten «esa misma
  # entidad». Entidad reiterada de 1.000,00: 30,00 + 0,175 × 850,00 = 178,75. Entidad nueva de
  # 500,00: 30,00 + 0,15 × 350,00 = 82,50. Total 261,25. Límite 10 % × 100.000,00 = 10.000,00.
  # Salida 261,25.
  definition result.donation_recipients equals [
    Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $1,000.00 -- repeated_donation_to_same_entity: true };
    Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $500.00 -- repeated_donation_to_same_entity: false }
  ]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $261.25
```

## 13. Art. 4 ter.2 — frontera del límite del 10 % de la base liquidable

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Limite_No_Recorta:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Limite_No_Recorta:
  # Base liquidable 20.000,00 + 5.000,00 = 25.000,00 → límite 10 % = 2.500,00. Donativo 2.000,00
  # no lo excede: factor 1. 0,20 × 150,00 = 30,00 y 0,15 × 1.850,00 = 277,50. Total 307,50.
  # Salida 307,50.
  definition result.donation_recipients equals [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $2,000.00 -- repeated_donation_to_same_entity: false }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $5,000.00
  assertion result.non_profit_donations_deduction = $307.50
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Limite_Exacto:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Limite_Exacto:
  # Donativo 2.500,00 exactamente igual al 10 % de 25.000,00: «no podrá exceder» es <= (ADR 003
  # §1.1) y no hay recorte, factor 1. 0,20 × 150,00 = 30,00 y 0,15 × 2.350,00 = 352,50. Total
  # 382,50. Salida 382,50.
  definition result.donation_recipients equals [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $2,500.00 -- repeated_donation_to_same_entity: false }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $5,000.00
  assertion result.non_profit_donations_deduction = $382.50
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Limite_Recorta:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Limite_Recorta:
  # Caso de control del ADR 006 §5: donativo 3.000,00 con base liquidable 20.000,00 + 5.000,00 =
  # 25.000,00 → límite 2.500,00 y factor 2.500 ÷ 3.000 = 5/6, así que la base acotada es 2.500,00.
  # 0,20 × 150,00 + 0,15 × 2.350,00 = 30,00 + 352,50 = 382,50. Sin el límite serían 457,50.
  # Salida 382,50.
  definition result.donation_recipients equals [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $3,000.00 -- repeated_donation_to_same_entity: false }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $5,000.00
  assertion result.non_profit_donations_deduction = $382.50
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Limite_Con_Base_Del_Ahorro:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Limite_Con_Base_Del_Ahorro:
  # La base liquidable es la suma de la general y la del ahorro (ADR 006 §5). Donativo 2.400,00 con
  # base 20.000,00 + 5.000,00 = 25.000,00: el límite es 2.500,00 y no recorta → 0,20 × 150,00 +
  # 0,15 × 2.250,00 = 30,00 + 337,50 = 367,50. Salida 367,50. El caso siguiente repite el donativo
  # sin base del ahorro y da 307,50: si el módulo ignorara la base del ahorro, los dos darían
  # 307,50.
  definition result.donation_recipients equals [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $2,400.00 -- repeated_donation_to_same_entity: false }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $5,000.00
  assertion result.non_profit_donations_deduction = $367.50
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Limite_Sin_Base_Del_Ahorro:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Limite_Sin_Base_Del_Ahorro:
  # Mismo donativo de 2.400,00 con base liquidable 20.000,00 + 0,00 = 20.000,00 → límite 2.000,00
  # y factor 2.000 ÷ 2.400 = 5/6, base acotada 2.000,00. 0,20 × 150,00 + 0,15 × 1.850,00 =
  # 30,00 + 277,50 = 307,50. Salida 307,50.
  definition result.donation_recipients equals [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $2,400.00 -- repeated_donation_to_same_entity: false }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $307.50
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Limite_Reparte_Entre_Dos_Entidades:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Limite_Reparte_Entre_Dos_Entidades:
  # Dos entidades de 1.000,00 con base liquidable 10.000,00 → límite 1.000,00 y factor 1.000 ÷
  # 2.000 = 0,5. Cada base acotada es 500,00 y cada entidad conserva su tramo del 20 %: 0,20 ×
  # 150,00 + 0,15 × 350,00 = 30,00 + 52,50 = 82,50 por entidad. Total 165,00. Salida 165,00.
  definition result.donation_recipients equals [
    Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $1,000.00 -- repeated_donation_to_same_entity: false };
    Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $1,000.00 -- repeated_donation_to_same_entity: false }
  ]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $165.00
```

## 14. Art. 4 ter — un solo redondeo por resultado legal (ADR 003 §3.c.1)

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Redondeo_Unico_Dos_Entidades:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Redondeo_Unico_Dos_Entidades:
  # Dos entidades de 149,97, no reiteradas: 0,20 × 149,97 = 29,994 por entidad, y el total es
  # 2 × 29,994 = 59,988 → 59,99 al céntimo, porque la suma se hace en `decimal` y se convierte a
  # `money` una sola vez (ADR 003 §3.c.1 y la nota de redondeo del ticket). Encadenando el
  # redondeo por entidad saldría 2 × 29,99 = 59,98: si este caso falla, el hallazgo es el
  # encadenamiento. Límite 10 % × 100.000,00 = 10.000,00. Salida 59,99.
  definition result.donation_recipients equals [
    Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $149.97 -- repeated_donation_to_same_entity: false };
    Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $149.97 -- repeated_donation_to_same_entity: false }
  ]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $59.99
```

## 15. Art. 4 ter — lista vacía, lista de un elemento y divisor a cero

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Lista_Vacia:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Lista_Vacia:
  # Lista vacía de entidades (`empty_and_singleton_list`): no hay base que deducir. El límite
  # 10 % × 25.000,00 = 2.500,00 es irrelevante sin entidades. Salida 0,00 y sin cociente ni
  # conflicto por el divisor vacío.
  definition result.donation_recipients equals []
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $5,000.00
  assertion result.non_profit_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Lista_Unitaria:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Lista_Unitaria:
  # Lista de un solo elemento (`empty_and_singleton_list`): una entidad de 1.000,00 no reiterada.
  # 0,20 × 150,00 + 0,15 × 850,00 = 30,00 + 127,50 = 157,50. Límite 10 % × 20.000,00 = 2.000,00,
  # que no recorta. Salida 157,50.
  definition result.donation_recipients equals [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $1,000.00 -- repeated_donation_to_same_entity: false }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $157.50
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Divisor_Base_Suma_Cero:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Divisor_Base_Suma_Cero:
  # Clase `zero_divisor`: dos entidades con deduction_base 0,00 dejan recipient_base_sum en 0,00,
  # que es el divisor del base_scale_factor. El límite es 10 % × 20.000,00 = 2.000,00 y hay que
  # blindar el cociente (ADR 003 §3.e.2): la deducción es 0,00 y el *scope* no falla.
  definition result.donation_recipients equals [
    Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $0.00 -- repeated_donation_to_same_entity: true };
    Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $0.00 -- repeated_donation_to_same_entity: false }
  ]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $0.00
```

## 16. Art. 4 ter — importes y bases negativas (`negative_money`)

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Base_Negativa:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Base_Negativa:
  # Importe negativo literal: donativo de −1.000,00. La deducción en cuota no puede ser negativa
  # (ADR 003 §4.1) y no hay tramo del 20 % sobre una base negativa. Salida 0,00.
  definition result.donation_recipients equals [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: -$1,000.00 -- repeated_donation_to_same_entity: false }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter_Bases_Liquidables_Negativas:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter_Bases_Liquidables_Negativas:
  # Importes negativos literales en las dos bases liquidables: −5.000,00 + 0,00 = −5.000,00 y el
  # 10 % es −500,00. El factor que prorratea se acota en [0, 1] (ADR 003 §3.e.2), así que la base
  # acotada es 0,00 y la deducción no puede ser negativa (ADR 003 §4.1): salida 0,00.
  definition result.donation_recipients equals [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $1,000.00 -- repeated_donation_to_same_entity: false }]
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $0.00
```

## 17. Art. 4 ter.3 — la incompatibilidad es del llamador, no un `Conflict`

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter3_Art4bis_Sobre_El_Mismo_Donativo:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter3_Art4bis_Sobre_El_Mismo_Donativo:
  # Art. 4 ter.3: la deducción del art. 4 ter es incompatible con la del art. 4 bis «cuando la
  # misma se aplique sobre las cantidades aportadas a los mismos beneficiarios perceptores». Es
  # una regla entre deducciones, no dentro de un *scope*: el art. 4 bis publica su importe íntegro
  # sobre el donativo de 1.000,00, 0,15 × 1.000,00 = 150,00, con tope 5 % × 100.000,00 = 5.000,00,
  # y el llamador entrega 0,00 en la que no aplique (ADR 004 §2). Salida 150,00, sin excepción ni
  # `Conflict`.
  definition result.public_administration_donation_base equals $1,000.00
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.cultural_donations_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CA05_Oracle_Art4ter3_Art4ter_Sobre_El_Mismo_Donativo:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction
scope Test_W2CA05_Oracle_Art4ter3_Art4ter_Sobre_El_Mismo_Donativo:
  # La otra mitad del par anterior, con el mismo donativo de 1.000,00: el art. 4 ter publica su
  # importe íntegro, 0,20 × 150,00 + 0,15 × 850,00 = 157,50, y no elige. Los dos *scope* dan su
  # importe legal a la vez y el llamador resuelve la incompatibilidad del art. 4 ter.3. Salida
  # 157,50, sin `Conflict`.
  definition result.donation_recipients equals [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient { -- deduction_base: $1,000.00 -- repeated_donation_to_same_entity: false }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $157.50
```

## 18. Cobertura de los umbrales y de las clases de entrada

| Umbral del BOE | Artículo | Casos |
| :--- | :--- | :--- |
| `$150.00` | art. 4 ter.1, «Base de deducción importe hasta 150 euros» y «que exceda de 150 euros» | §11 `149,99` / `150,00` / `150,01`; §12 con reiteración en `150,00` y `150,01` |
| `$3,000.00` | art. 4 bis.b) y c) | §5 `2.999,99` / `3.000,00` / `3.000,01` (b), `3.000,01` (c) y `6.000,00` (b) |
| `$50,000.00` | art. 4 bis.a), d), e) y f) | §6 `49.999,99` / `50.000,00` / `50.000,01` (a), `70.000,00` (d), máximos de e) y f), suma de las seis |
| `20 %` | art. 4 ter.1, primer tramo | §11 `0,00`, `0,01`, `149,99`, `150,00`, `150,01`, `300,00`, dos entidades de `150,00` |
| `15 %` | art. 4 bis (chapeau) y art. 4 ter.1, «Resto base de deducción» | §9, §10 y §11 `300,00`; §12 como tipo del resto no reiterado |
| `17,5 %` | art. 4 ter.1, párrafo segundo | §12 `150,00`, `150,01`, `1.000,00`, `3.000,00` y el par reiterada / no reiterada |
| `10 %` | art. 4 ter.2 | §13 límite por encima, exacto y por debajo, y el reparto entre dos entidades |
| `5 %` | art. 4 bis (chapeau) | §7 tope por debajo, exacto, por encima, recortando y con redondeo; §6 con el tope igual a la deducción |

| Clase de entrada | Evidencia |
| :--- | :--- |
| `empty_and_singleton_list` | §4 suma vacía y lista unitaria de bases; §15 `donation_recipients equals []` y lista de una sola entidad |
| `negative_money` | §8 `-$1,000.00` (base) y `-$5,000.00` (cuota íntegra); §16 `-$1,000.00` (donativo) y `-$5,000.00` (base liquidable) |
| `zero_divisor` | §15 dos entidades con `deduction_base: $0.00` (divisor `recipient_base_sum` a cero, protegido) y §11 base `$0.00` |

No hay `boundary_dates`: la `catala-metadata` congelada no recibe ninguna fecha (los arts. 4 bis y
4 ter se resuelven sobre importes y sobre la cuota íntegra autonómica que entrega el llamador), y la
clase tampoco está entre las `edge_classes` del ticket.

## 19. Lo que la interfaz congelada no permite probar

- **Art. 4 bis.b) y c): «empresas culturales / científicas con fondos propios inferiores a 300.000
  euros»** es un requisito de la deducción que la `catala-metadata` no recibe, y el umbral de
  300.000 euros no está en `boundary_thresholds`. Aquí se prueba la base máxima de 3.000 euros
  suponiendo acreditado el requisito, que es lo que el llamador tiene que verificar (duda abierta
  del cierre JSON).
- **Art. 5.a), b) y c)**: certificación de la entidad donataria, identificación del proyecto de
  interés cultural, deportivo, de investigación o docente y mención de irrevocabilidad no tienen
  campo en la interfaz; se presuponen acreditados.
- **El 5 % «sobre la cuota resultante de la tributación conjunta»** aparece en el comentario de la
  spec congelada, pero no en el texto fijado, que dice solo «el límite del 5 por 100 de la cuota
  íntegra autonómica»; la interfaz recibe un único `regional_gross_tax` y es sobre él sobre el que
  se aplica el 5 % en todos los casos de este fichero.
