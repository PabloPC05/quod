> Using CastileAndLeon_donations_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CL-13 Deducciones por donaciones a espacios naturales, a fundaciones de Castilla y León y para el fomento de la investigación (art. 9.d, 9.e y 9.f)

**Oracle ciego.** Todos los valores esperados de este fichero están deducidos a mano desde el texto
legal fijado y desde la spec congelada, con la aritmética escrita al lado de cada caso, y no proceden
de ninguna ejecución del módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests:
si un caso falla, el hallazgo es que el módulo o la especificación están mal, y se escala con el
cierre JSON del ticket; **no se ajusta el caso**.

Texto fijado: `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md` (BOCL-h-2013-90254, commit
`fc8b325b6bc25f43f1be19f97fd7af0dec512274`), artículo 9, párrafo introductorio (línea 428) y letras
d) a f) (líneas 446, 448 y 450); y artículo 10, apartados 1 (línea 474), 2.h) y 2.i) (líneas 492-493),
3.b) (línea 502) y 4.b) (línea 512). Spec congelada por el Planner en
`docs/wave2_backlog/castilla_y_leon.json`, huella
`6644a72c98c2050bc6211853a48535ea0dea8136c51e8c156289281775289c94`.

## 0. Texto de los preceptos (cita literal)

**Artículo 9. Deducciones para la recuperación del patrimonio cultural y natural, por donaciones a
fundaciones y para el fomento de la investigación, el desarrollo y la innovación y para el fomento de
la movilidad sostenible** (párrafo introductorio y letras d) a f), líneas 428, 446, 448 y 450):

```text
Los contribuyentes podrán deducirse el 15 % de las siguientes cantidades:

d) Las cantidades donadas para la recuperación, conservación o mejora de espacios naturales y lugares integrados en la Red Natura 2000, ubicados en el territorio de Castilla y León cuando se realicen a favor de las administraciones públicas así como de las entidades o instituciones dependientes de las mismas.

e) Las cantidades donadas a fundaciones inscritas en el Registro de Fundaciones de Castilla y León, en cuyos estatutos se prevea, para el cumplimiento de sus fines, la realización de actividades culturales, asistenciales o ecológicas.

f) Las cantidades donadas a las Universidades públicas de la Comunidad y las cantidades donadas a las fundaciones y otras instituciones cuya actividad principal sea la investigación, el desarrollo y la innovación empresarial para la financiación de proyectos desarrollados en Castilla y León con alguna de estas finalidades.
```

**Artículo 10. Normas comunes en la aplicación de las deducciones** (apartados 1, 2.h), 2.i), 3.b) y
4.b), líneas 474, 492, 493, 502 y 512):

```text
1\. Las deducciones reguladas en este capítulo, salvo las previstas en los artículos 3, 4, artículo 7 (apartado 2 y 3), artículo 8 y artículo 9 [letras f) y g)], no serán de aplicación a los contribuyentes cuya base imponible total, menos el mínimo personal y familiar, supere la cuantía de 18.900 euros en tributación individual o 31.500 euros en el caso de tributación conjunta.

h) La base imponible total es igual a la base imponible general más la base imponible del ahorro.

i) El mínimo personal y familiar será el establecido por la normativa estatal del Impuesto sobre la Renta de las Personas Físicas.

b) La suma de las bases de las deducciones previstas en las letras a) a f) del artículo 9 no podrá exceder del 10 por 100 de la base liquidable del contribuyente.

b) El contribuyente que se aplique las deducciones reguladas en las letras c), d) y e) del artículo 9 deberá estar en posesión de la justificación documental a que se refiere la Ley 49/2002, de 23 de diciembre, de Régimen Fiscal de las Entidades sin Fines Lucrativos y de los Incentivos Fiscales al Mecenazgo.
```

## 1. Cómo se deducen los valores esperados

La única superficie que cada scope publica es su deducción (`natural_space_donation_deduction`,
`foundation_donation_deduction`, `research_donation_deduction`); las magnitudes `internal` de la spec
congelada (`coefficient`, `income_limit_met`, `requirements_met`) no son accesibles desde un subscope,
así que se comprueban **a través de la salida**, que es la única que el consumidor ve.

Del texto se deducen dos operaciones por letra y una puerta común de renta para las letras d) y e):

1. **El 15 % del importe donado** («Los contribuyentes podrán deducirse el 15 %», art. 9). El tipo es
   una fracción exacta, `0.15` en `decimal` (`docs/CATALA_1X_SPEC.md` §2), y el producto se compone en
   `decimal` y se convierte a `money` **una sola vez** (ADR 003 §3.d.1).
2. **La deducción nunca es negativa** (ADR 003 §4.1, regla de las deducciones de la Oleada 2): una
   cantidad donada negativa —entrada fuera de dominio— produce una minoración de cuota que la ley no
   permite, y la salida se acota en `$0.00`.
3. **El límite de renta del art. 10.1 solo alcanza a las letras d) y e).** El precepto excluye
   expresamente «artículo 9 [letras f) y g)]», de modo que la letra f) se aplica con independencia de
   las bases; las letras d) y e) quedan sin efecto cuando
   `general_tax_base + savings_tax_base - state_personal_and_family_allowance > 18.900` en tributación
   individual o `> 31.500` en conjunta. Dos precisiones que fija el propio texto:
   - la base que se compara es la **base imponible total**, que el art. 10.2.h) define como general más
     ahorro: se **suma antes de comparar**, y una base del ahorro negativa minora la suma;
   - se resta el **mínimo personal y familiar** (art. 10.2.i): el umbral se mide sobre la base
     minorada, no sobre la base bruta.
4. **«supere la cuantía de 18.900 euros»** es `> 18.900,00` (ADR 003 §1.1, fila «supere U»): el valor
   exacto **conserva** el derecho a la deducción, y un céntimo por encima lo pierde.

Con `s = general_tax_base + savings_tax_base - state_personal_and_family_allowance`, la deducción es:

```
                ⎧ $0.00   si los requisitos de la letra no concurren            (donation_requirements_met = false)
  deducción =   ⎨ $0.00   si la letra es d) o e) y s supera el umbral de la modalidad de tributación
                ⎩ max( redondeo_al_céntimo(0.15 × importe donado), $0.00 )     en otro caso
```

El redondeo al céntimo de `money` es **al más próximo y mitad al alza** (ADR 003 §3.d.1: la AEAT
arrastra la cadena exacta y redondea una sola vez), y el suelo se aplica después. `0.15 × D` con `D`
de dos decimales tiene como mucho cuatro decimales, de modo que el medio céntimo exacto **sí** se
alcanza (con importes de céntimos pares no múltiplos de 20: `0,10`, `0,30`, `0,50`, `0,70`), y por eso
los casos 06 a 09 discriminan el redondeo mitad al alza frente al truncamiento.

**Cadena de excepciones: ninguna.** Ni el art. 9.d) a f) ni los apartados del art. 10 que los alcanzan
contienen supuestos de prelación entre sí: las tres letras son compatibles y acumulables (cada una con
su propio importe donado y su propio 15 %), y la única relación entre ellas es el límite **conjunto**
del art. 10.3.b), que no es una exclusión de una letra sobre otra. Los dos hechos del llamador
(`donation_requirements_met` e `income_limit_met`) son puertas que dejan la deducción en `$0.00`, no
excepciones encadenadas: cuando concurren las dos, el resultado es el mismo `$0.00` y no hay conflicto
que resolver (caso 22).

**Escala autonómica: no es la superficie de este ticket.** El art. 9 no transcribe ningún cuadro de
tramos ni una columna «cuota íntegra»; los tramos de Castilla y León y la coherencia de esa columna se
prueban en `CastileAndLeon_scale` (W2-CL-01). Aquí el único porcentaje es el 15 % del art. 9, que es el
tipo de la deducción y no un umbral con tope.

**El límite conjunto del 10 % (art. 10.3.b) no llega a estos scopes.** La `catala-metadata` congelada
no declara ninguna entrada ni salida para él: se aplica en la capa de integración sobre «la suma de las
bases de las deducciones previstas en las letras a) a f) del artículo 9» frente al 10 por 100 de la
base liquidable, y por eso este fichero no puede probarlo (duda D-1 del cierre).

Las clases `empty_and_singleton_list` y `boundary_dates` no pertenecen a este ticket: la interfaz no
recibe listas ni fechas. La clase `negative_money` del backlog se cubre en los casos 42 a 48, y
`zero_divisor` no aplica: la spec no declara ningún divisor y `zero_divisor_fields` está vacío.

## 2. El 15 % y el redondeo al céntimo (casos 01 a 17)

Todos los casos de esta sección usan el scope de la letra d) con los requisitos cumplidos
(`donation_requirements_met = true`) y el límite de renta holgado (`general_tax_base = $0.00`,
`savings_tax_base = $0.00`, `state_personal_and_family_allowance = $0.00`, modalidad `Individual`:
`0,00 + 0,00 − 0,00 = 0,00 ≤ 18.900,00`), de modo que lo único que varía es el importe donado y el caso
aísla el tipo del 15 % y su redondeo.

| # | Importe donado | 15 % exacto | Redondeo mitad al alza | Esperado | Qué discrimina |
| ---: | ---: | ---: | ---: | ---: | :--- |
| 01 | 0,00 | 0,0000 | 0,00 | $0.00 | suelo con donación nula |
| 02 | 0,01 | 0,0015 | 0,00 | $0.00 | el céntimo más pequeño no da deducción |
| 03 | 0,03 | 0,0045 | 0,00 | $0.00 | por debajo del medio céntimo |
| 04 | 0,04 | 0,0060 | 0,01 | $0.01 | primer céntimo de deducción |
| 05 | 0,05 | 0,0075 | 0,01 | $0.01 | 0,75 céntimos → 1 |
| 06 | 0,10 | 0,0150 | 0,02 | $0.02 | **medio céntimo exacto**: truncar daría 0,01 |
| 07 | 0,30 | 0,0450 | 0,05 | $0.05 | **medio céntimo exacto**: truncar daría 0,04 |
| 08 | 0,50 | 0,0750 | 0,08 | $0.08 | **medio céntimo exacto**: truncar daría 0,07 |
| 09 | 0,70 | 0,1050 | 0,11 | $0.11 | **medio céntimo exacto**: truncar daría 0,10 |
| 10 | 1,00 | 0,1500 | 0,15 | $0.15 | sin fracción |
| 11 | 100,00 | 15,0000 | 15,00 | $15.00 | sin fracción |
| 12 | 1.000,00 | 150,0000 | 150,00 | $150.00 | sin fracción, escala humana |
| 13 | 1.000,05 | 150,0075 | 150,01 | $150.01 | fracción de céntimo al alza |
| 14 | 1.234,10 | 185,1150 | 185,12 | $185.12 | medio céntimo exacto con importe grande |
| 15 | 2.222,22 | 333,3330 | 333,33 | $333.33 | fracción de céntimo a la baja |
| 16 | 66.666,66 | 9.999,9990 | 10.000,00 | $10,000.00 | una décima de céntimo que cambia el millar |
| 17 | 100.000,00 | 15.000,0000 | 15.000,00 | $15,000.00 | sin ningún tope dentro del scope |

### 01. 0,15 × 0,00 = 0,0000 → $0.00. Donación nula: ni deducción ni resta de cuota.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Donacion_Cero:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Donacion_Cero:
  # 0,15 × 0,00 = 0,0000 → $0.00. Donación nula: ni deducción ni resta de cuota.
  definition result.donated_amounts equals $0.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.00
```

### 02. 0,15 × 0,01 = 0,0015 → 0,15 céntimos → $0.00.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Un_Centimo_De_Donacion:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Un_Centimo_De_Donacion:
  # 0,15 × 0,01 = 0,0015 → 0,15 céntimos → $0.00.
  definition result.donated_amounts equals $0.01
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.00
```

### 03. 0,15 × 0,03 = 0,0045 → 0,45 céntimos → $0.00 (por debajo del medio céntimo).

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Tres_Centimos_De_Donacion:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Tres_Centimos_De_Donacion:
  # 0,15 × 0,03 = 0,0045 → 0,45 céntimos → $0.00 (por debajo del medio céntimo).
  definition result.donated_amounts equals $0.03
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.00
```

### 04. 0,15 × 0,04 = 0,006 → 0,6 céntimos → $0.01: primer céntimo de deducción.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Cuatro_Centimos_De_Donacion:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Cuatro_Centimos_De_Donacion:
  # 0,15 × 0,04 = 0,006 → 0,6 céntimos → $0.01: primer céntimo de deducción.
  definition result.donated_amounts equals $0.04
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.01
```

### 05. 0,15 × 0,05 = 0,0075 → 0,75 céntimos → $0.01.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Cinco_Centimos_De_Donacion:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Cinco_Centimos_De_Donacion:
  # 0,15 × 0,05 = 0,0075 → 0,75 céntimos → $0.01.
  definition result.donated_amounts equals $0.05
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.01
```

### 06. 0,15 × 0,10 = 0,015 → 1,5 céntimos, medio céntimo exacto: mitad al alza → $0.02.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Diez_Centimos_Medio_Centimo_Al_Alza:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Diez_Centimos_Medio_Centimo_Al_Alza:
  # 0,15 × 0,10 = 0,015 → 1,5 céntimos, medio céntimo exacto: mitad al alza → $0.02.
  # Truncar daría $0.01 (ADR 003 §3.d.1).
  definition result.donated_amounts equals $0.10
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.02
```

### 07. 0,15 × 0,30 = 0,045 → 4,5 céntimos → mitad al alza → $0.05 (truncar daría $0.04).

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Treinta_Centimos_Medio_Centimo_Al_Alza:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Treinta_Centimos_Medio_Centimo_Al_Alza:
  # 0,15 × 0,30 = 0,045 → 4,5 céntimos → mitad al alza → $0.05 (truncar daría $0.04).
  definition result.donated_amounts equals $0.30
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.05
```

### 08. 0,15 × 0,50 = 0,075 → 7,5 céntimos → mitad al alza → $0.08 (truncar daría $0.07).

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Cincuenta_Centimos_Medio_Centimo_Al_Alza:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Cincuenta_Centimos_Medio_Centimo_Al_Alza:
  # 0,15 × 0,50 = 0,075 → 7,5 céntimos → mitad al alza → $0.08 (truncar daría $0.07).
  definition result.donated_amounts equals $0.50
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.08
```

### 09. 0,15 × 0,70 = 0,105 → 10,5 céntimos → mitad al alza → $0.11 (truncar daría $0.10).

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Setenta_Centimos_Medio_Centimo_Al_Alza:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Setenta_Centimos_Medio_Centimo_Al_Alza:
  # 0,15 × 0,70 = 0,105 → 10,5 céntimos → mitad al alza → $0.11 (truncar daría $0.10).
  definition result.donated_amounts equals $0.70
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.11
```

### 10. 0,15 × 1,00 = 0,15 → $0.15, sin fracción de céntimo.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Un_Euro_De_Donacion:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Un_Euro_De_Donacion:
  # 0,15 × 1,00 = 0,15 → $0.15, sin fracción de céntimo.
  definition result.donated_amounts equals $1.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.15
```

### 11. 0,15 × 100,00 = 15,00 → $15.00, sin fracción de céntimo.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Cien_Euros_De_Donacion:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Cien_Euros_De_Donacion:
  # 0,15 × 100,00 = 15,00 → $15.00, sin fracción de céntimo.
  definition result.donated_amounts equals $100.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $15.00
```

### 12. 0,15 × 1.000,00 = 150,00 → $150.00, sin fracción de céntimo.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Mil_Euros_De_Donacion:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Mil_Euros_De_Donacion:
  # 0,15 × 1.000,00 = 150,00 → $150.00, sin fracción de céntimo.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $150.00
```

### 13. 0,15 × 1.000,05 = 150,0075 → 15.000,75 céntimos → $150.01.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Mil_Euros_Y_Cinco_Centimos:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Mil_Euros_Y_Cinco_Centimos:
  # 0,15 × 1.000,05 = 150,0075 → 15.000,75 céntimos → $150.01.
  definition result.donated_amounts equals $1,000.05
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $150.01
```

### 14. 0,15 × 1.234,10 = 185,115 → 18.511,5 céntimos, medio céntimo → $185.12.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Mil_Doscientos_Treinta_Y_Cuatro_Con_Diez:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Mil_Doscientos_Treinta_Y_Cuatro_Con_Diez:
  # 0,15 × 1.234,10 = 185,115 → 18.511,5 céntimos, medio céntimo → $185.12.
  definition result.donated_amounts equals $1,234.10
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $185.12
```

### 15. 0,15 × 2.222,22 = 333,333 → 33.333,3 céntimos → $333.33 (a la baja).

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Dos_Mil_Doscientos_Veintidos_Con_Veintidos:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Dos_Mil_Doscientos_Veintidos_Con_Veintidos:
  # 0,15 × 2.222,22 = 333,333 → 33.333,3 céntimos → $333.33 (a la baja).
  definition result.donated_amounts equals $2,222.22
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $333.33
```

### 16. 0,15 × 66.666,66 = 9.999,999 → 999.999,9 céntimos → $10,000.00: una décima de

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Sesenta_Y_Seis_Mil_Con_Sesenta_Y_Seis:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Sesenta_Y_Seis_Mil_Con_Sesenta_Y_Seis:
  # 0,15 × 66.666,66 = 9.999,999 → 999.999,9 céntimos → $10,000.00: una décima de
  # céntimo cambia el millar de la deducción.
  definition result.donated_amounts equals $66,666.66
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $10,000.00
```

### 17. 0,15 × 100.000,00 = 15.000,00 → $15,000.00. El art. 9.d) no tiene tope propio:

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Cien_Mil_Euros_De_Donacion:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Cien_Mil_Euros_De_Donacion:
  # 0,15 × 100.000,00 = 15.000,00 → $15,000.00. El art. 9.d) no tiene tope propio:
  # el único límite es el conjunto del art. 10.3.b), que vive fuera de este scope.
  definition result.donated_amounts equals $100,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $15,000.00
```

## 3. La puerta de requisitos de la letra (casos 18 a 22)

`donation_requirements_met` es el hecho acreditado del llamador: en la letra d) que la donación se
hace a favor de las administraciones públicas o de las entidades dependientes de las mismas y para la
recuperación, conservación o mejora de espacios de la Red Natura 2000 en Castilla y León; en la letra
e) que la fundación está inscrita en el Registro de Fundaciones de Castilla y León y prevé en sus
estatutos actividades culturales, asistenciales o ecológicas, con la justificación documental del
art. 10.4.b). En los dos casos, si no concurre, el art. 9 no concede la deducción y la salida es
`$0.00` aunque el importe donado y la renta permitan el cálculo.

### 18. Control de la letra d): 0,15 × 1.000,00 = 150,00 → $150.00.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Espacios_Naturales_Requisitos_Cumplidos:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Espacios_Naturales_Requisitos_Cumplidos:
  # Control de la letra d): 0,15 × 1.000,00 = 150,00 → $150.00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $150.00
```

### 19. Sin los requisitos del art. 9.d) no hay deducción: $0.00, aunque 0,15 × 1.000,00 = 150,00.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Espacios_Naturales_Sin_Requisitos:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Espacios_Naturales_Sin_Requisitos:
  # Sin los requisitos del art. 9.d) no hay deducción: $0.00, aunque 0,15 × 1.000,00 = 150,00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.00
```

### 20. Control de la letra e): 0,15 × 1.000,00 = 150,00 → $150.00.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Fundaciones_Requisitos_Cumplidos:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonFoundationDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Fundaciones_Requisitos_Cumplidos:
  # Control de la letra e): 0,15 × 1.000,00 = 150,00 → $150.00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.foundation_donation_deduction = $150.00
```

### 21. Sin la inscripción registral, los fines estatutarios o la justificación del art. 10.4.b):

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Fundaciones_Sin_Requisitos:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonFoundationDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Fundaciones_Sin_Requisitos:
  # Sin la inscripción registral, los fines estatutarios o la justificación del art. 10.4.b):
  # $0.00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.foundation_donation_deduction = $0.00
```

### 22. Las dos puertas cerradas a la vez: base 50.000,00 supera 18.900,00 y los requisitos no

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Espacios_Naturales_Sin_Requisitos_Y_Sin_Renta:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Espacios_Naturales_Sin_Requisitos_Y_Sin_Renta:
  # Las dos puertas cerradas a la vez: base 50.000,00 supera 18.900,00 y los requisitos no
  # concurren. Los dos hechos apuntan al mismo $0.00 y no hay conflicto que encadenar.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals false
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.00
```

## 4. Frontera del art. 10.1 en tributación individual: $18,900.00 (casos 23 a 30)

`s = general_tax_base + savings_tax_base − state_personal_and_family_allowance`; con modalidad
`Individual` el umbral es `s > 18.900,00` (el valor exacto conserva el derecho, ADR 003 §1.1). El
importe donado es siempre `$1,000.00` —la deducción plena de `$150.00`— para que el caso aísle la
puerta de renta.

| # | Letra | General | Ahorro | Mínimo | `s` | ¿Supera 18.900,00? | Esperado |
| ---: | :--- | ---: | ---: | ---: | ---: | :--- | ---: |
| 23 | d) | 18.899,99 | 0,00 | 0,00 | 18.899,99 | no (`u − 0,01`) | $150.00 |
| 24 | d) | 18.900,00 | 0,00 | 0,00 | 18.900,00 | no (`u`) | $150.00 |
| 25 | d) | 18.900,01 | 0,00 | 0,00 | 18.900,01 | sí (`u + 0,01`) | $0.00 |
| 26 | e) | 10.000,00 | 8.900,00 | 0,00 | 18.900,00 | no: suma exacta | $150.00 |
| 27 | e) | 10.000,00 | 8.900,01 | 0,00 | 18.900,01 | sí: suma exacta + céntimo | $0.00 |
| 28 | d) | 20.000,00 | 0,00 | 1.100,00 | 18.900,00 | no: el mínimo minora | $150.00 |
| 29 | d) | 20.000,00 | 0,00 | 1.099,99 | 18.900,01 | sí: el mínimo minora un céntimo menos | $0.00 |
| 30 | d) | 5.000,00 | 0,00 | 5.550,00 | −550,00 | no: base minorada negativa | $150.00 |

### 23. u − 0,01 del umbral individual: 18.900,00 − 0,00 − 0,00 = 18.899,99 ≤ 18.900,00, luego

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Individual_Bajo_18900:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Individual_Bajo_18900:
  # u − 0,01 del umbral individual: 18.900,00 − 0,00 − 0,00 = 18.899,99 ≤ 18.900,00, luego
  # el art. 10.1 no excluye: 0,15 × 1.000,00 = $150.00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $18,899.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $150.00
```

### 24. u del umbral individual: «supere la cuantía de 18.900 euros» deja dentro el valor exacto

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Individual_En_18900:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Individual_En_18900:
  # u del umbral individual: «supere la cuantía de 18.900 euros» deja dentro el valor exacto
  # (ADR 003 §1.1), así que la deducción es la plena: $150.00 y no $0.00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $18,900.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $150.00
```

### 25. u + 0,01: 18.900,01 supera la cuantía y el art. 10.1 deja la deducción en $0.00.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Individual_Sobre_18900:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Individual_Sobre_18900:
  # u + 0,01: 18.900,01 supera la cuantía y el art. 10.1 deja la deducción en $0.00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $18,900.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.00
```

### 26. Art. 10.2.h): base imponible total = general + ahorro = 10.000,00 + 8.900,00 = 18.900,00;

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Fundaciones_Suma_De_Bases_En_18900:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonFoundationDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Fundaciones_Suma_De_Bases_En_18900:
  # Art. 10.2.h): base imponible total = general + ahorro = 10.000,00 + 8.900,00 = 18.900,00;
  # ni una base ni la otra supera el umbral por separado, y la suma tampoco → $150.00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $8,900.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.foundation_donation_deduction = $150.00
```

### 27. Misma pareja con un céntimo más en el ahorro: 10.000,00 + 8.900,01 = 18.900,01 → $0.00.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Fundaciones_Suma_De_Bases_Sobre_18900:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonFoundationDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Fundaciones_Suma_De_Bases_Sobre_18900:
  # Misma pareja con un céntimo más en el ahorro: 10.000,00 + 8.900,01 = 18.900,01 → $0.00.
  # El caso separa «sumar antes de comparar» de «comparar la base general sola».
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $8,900.01
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.foundation_donation_deduction = $0.00
```

### 28. Art. 10.1 y 10.2.i): 20.000,00 − 1.100,00 = 18.900,00 no supera el umbral → $150.00.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Minimo_Minora_Hasta_18900:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Minimo_Minora_Hasta_18900:
  # Art. 10.1 y 10.2.i): 20.000,00 − 1.100,00 = 18.900,00 no supera el umbral → $150.00.
  # Con la base bruta el contribuyente estaría fuera; el mínimo personal y familiar lo deja dentro.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $1,100.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $150.00
```

### 29. 20.000,00 − 1.099,99 = 18.900,01 supera el umbral → $0.00.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Minimo_Minora_Un_Centimo_Menos:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Minimo_Minora_Un_Centimo_Menos:
  # 20.000,00 − 1.099,99 = 18.900,01 supera el umbral → $0.00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $1,099.99
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.00
```

### 30. 5.000,00 − 5.550,00 = −550,00: la base minorada es negativa y no «supera» 18.900,00, así

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Minimo_Mayor_Que_La_Base:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Minimo_Mayor_Que_La_Base:
  # 5.000,00 − 5.550,00 = −550,00: la base minorada es negativa y no «supera» 18.900,00, así
  # que el art. 10.1 no excluye y la deducción es la plena → $150.00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $150.00
```

## 5. Frontera del art. 10.1 en tributación conjunta: $31,500.00 (casos 31 a 36)

| # | Letra | General | Ahorro | Mínimo | `s` | Modalidad | ¿Supera su umbral? | Esperado |
| ---: | :--- | ---: | ---: | ---: | ---: | :--- | :--- | ---: |
| 31 | e) | 31.499,99 | 0,00 | 0,00 | 31.499,99 | Joint | no (`u − 0,01`) | $150.00 |
| 32 | e) | 31.500,00 | 0,00 | 0,00 | 31.500,00 | Joint | no (`u`) | $150.00 |
| 33 | e) | 31.500,01 | 0,00 | 0,00 | 31.500,01 | Joint | sí (`u + 0,01`) | $0.00 |
| 34 | e) | 25.000,00 | 0,00 | 0,00 | 25.000,00 | Joint | no: por debajo de 31.500 | $150.00 |
| 35 | e) | 25.000,00 | 0,00 | 0,00 | 25.000,00 | Individual | sí: supera 18.900 | $0.00 |
| 36 | d) | 20.000,00 | 11.500,00 | 0,00 | 31.500,00 | Joint | no: suma exacta | $150.00 |

Los casos 34 y 35 son el mismo contribuyente con las mismas bases y solo cambia la modalidad: la
opción por la tributación conjunta (arts. 83 y 84 LIRPF) multiplica por 5/3 el umbral y es la única
razón por la que la deducción pasa de `$0.00` a `$150.00`.

### 31. u − 0,01 del umbral conjunto: 31.499,99 ≤ 31.500,00 → 0,15 × 1.000,00 = $150.00.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Conjunta_Bajo_31500:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonFoundationDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Conjunta_Bajo_31500:
  # u − 0,01 del umbral conjunto: 31.499,99 ≤ 31.500,00 → 0,15 × 1.000,00 = $150.00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $31,499.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.foundation_donation_deduction = $150.00
```

### 32. u del umbral conjunto: 31.500,00 no supera la cuantía → $150.00.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Conjunta_En_31500:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonFoundationDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Conjunta_En_31500:
  # u del umbral conjunto: 31.500,00 no supera la cuantía → $150.00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $31,500.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.foundation_donation_deduction = $150.00
```

### 33. u + 0,01: 31.500,01 supera el umbral conjunto → $0.00.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Conjunta_Sobre_31500:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonFoundationDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Conjunta_Sobre_31500:
  # u + 0,01: 31.500,01 supera el umbral conjunto → $0.00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $31,500.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.foundation_donation_deduction = $0.00
```

### 34. 25.000,00 con modalidad conjunta: por debajo de 31.500,00 → $150.00.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Conjunta_Veinticinco_Mil:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonFoundationDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Conjunta_Veinticinco_Mil:
  # 25.000,00 con modalidad conjunta: por debajo de 31.500,00 → $150.00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.foundation_donation_deduction = $150.00
```

### 35. Las mismas bases con modalidad individual: 25.000,00 > 18.900,00 → $0.00. La modalidad

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Individual_Veinticinco_Mil:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonFoundationDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Individual_Veinticinco_Mil:
  # Las mismas bases con modalidad individual: 25.000,00 > 18.900,00 → $0.00. La modalidad
  # de tributación es la que decide, no la cuantía.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.foundation_donation_deduction = $0.00
```

### 36. 20.000,00 + 11.500,00 = 31.500,00 = umbral conjunto exacto → $150.00 (art. 10.2.h).

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Conjunta_Suma_De_Bases_En_31500:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Conjunta_Suma_De_Bases_En_31500:
  # 20.000,00 + 11.500,00 = 31.500,00 = umbral conjunto exacto → $150.00 (art. 10.2.h).
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $11,500.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.natural_space_donation_deduction = $150.00
```

## 6. La letra f) queda fuera del límite de renta (casos 37 a 41)

El art. 10.1 excluye expresamente «artículo 9 [letras f) y g)]» de la comprobación de bases, y por eso
el scope `CastileAndLeonResearchDonationDeduction` **no recibe** `general_tax_base`,
`savings_tax_base`, `state_personal_and_family_allowance` ni `filing_mode`: no hay ningún umbral de
renta que probar en la letra f) y su deducción es el 15 % del importe donado sin más puertas que los
requisitos de la propia letra. Que la `catala-metadata` congelada no declare esas entradas es la
comprobación de que la exclusión del art. 10.1 está bien leída.

### 37. 0,15 × 1.000,00 = 150,00 → $150.00, sin ninguna comprobación de bases.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Investigacion_Mil_Euros:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonResearchDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Investigacion_Mil_Euros:
  # 0,15 × 1.000,00 = 150,00 → $150.00, sin ninguna comprobación de bases.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  assertion result.research_donation_deduction = $150.00
```

### 38. 0,15 × 1.000,05 = 150,0075 → $150.01.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Investigacion_Mil_Euros_Y_Cinco_Centimos:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonResearchDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Investigacion_Mil_Euros_Y_Cinco_Centimos:
  # 0,15 × 1.000,05 = 150,0075 → $150.01.
  definition result.donated_amounts equals $1,000.05
  definition result.donation_requirements_met equals true
  assertion result.research_donation_deduction = $150.01
```

### 39. 0,15 × 0,10 = 0,015 → medio céntimo al alza → $0.02.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Investigacion_Diez_Centimos:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonResearchDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Investigacion_Diez_Centimos:
  # 0,15 × 0,10 = 0,015 → medio céntimo al alza → $0.02.
  definition result.donated_amounts equals $0.10
  definition result.donation_requirements_met equals true
  assertion result.research_donation_deduction = $0.02
```

### 40. 0,15 × 10.000,00 = 1.500,00 → $1,500.00. La letra f) no tiene tope propio ni límite de

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Investigacion_Diez_Mil_Euros:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonResearchDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Investigacion_Diez_Mil_Euros:
  # 0,15 × 10.000,00 = 1.500,00 → $1,500.00. La letra f) no tiene tope propio ni límite de
  # renta; el conjunto del art. 10.3.b) se aplica fuera de este scope.
  definition result.donated_amounts equals $10,000.00
  definition result.donation_requirements_met equals true
  assertion result.research_donation_deduction = $1,500.00
```

### 41. Si la donación no se destina a las universidades públicas de la Comunidad ni a entidades

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Investigacion_Sin_Requisitos:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonResearchDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Investigacion_Sin_Requisitos:
  # Si la donación no se destina a las universidades públicas de la Comunidad ni a entidades
  # cuya actividad principal sea la investigación, el desarrollo y la innovación para proyectos
  # desarrollados en Castilla y León (art. 9.f), no hay deducción: $0.00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals false
  assertion result.research_donation_deduction = $0.00
```

## 7. Clase de entrada `negative_money` (casos 42 a 48)

Una cantidad donada negativa, una base negativa y un mínimo negativo son entradas fuera de dominio que
el texto no regula. La regla de las deducciones de la Oleada 2 (ADR 003 §4.1) acota la **deducción** en
`$0.00` —no puede restar cuota—, mientras que el signo de las **bases** se conserva (ADR 003 §4.1,
párrafo de las bases de los arts. 48.a y 50.3): una base negativa no supera ningún umbral y por tanto
no quita el derecho, y una base del ahorro negativa minora la suma del art. 10.2.h).

| # | Letra | Donación | General | Ahorro | Mínimo | Cálculo a mano | Esperado |
| ---: | :--- | ---: | ---: | ---: | ---: | :--- | ---: |
| 42 | d) | −1.000,00 | 0,00 | 0,00 | 0,00 | 0,15 × (−1.000,00) = −150,00 → suelo | $0.00 |
| 43 | e) | −0,05 | 0,00 | 0,00 | 0,00 | 0,15 × (−0,05) = −0,0075 → suelo | $0.00 |
| 44 | f) | −2.000,00 | — | — | — | 0,15 × (−2.000,00) = −300,00 → suelo | $0.00 |
| 45 | d) | 1.000,00 | −10.000,00 | 0,00 | 0,00 | −10.000,00 ≤ 18.900,00: no excluye | $150.00 |
| 46 | d) | 1.000,00 | 20.000,00 | −1.100,00 | 0,00 | 20.000,00 − 1.100,00 = 18.900,00 | $150.00 |
| 47 | e) | 1.000,00 | 18.000,00 | 0,00 | −1.000,00 | 18.000,00 + 1.000,00 = 19.000,00 > 18.900,00 | $0.00 |
| 48 | d) | −1.000,00 | 50.000,00 | 0,00 | 0,00 | dos motivos: suelo y renta | $0.00 |

### 42. 0,15 × (−1.000,00) = −150,00: la deducción es una minoración de cuota y su importe nunca es

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Espacios_Naturales_Donacion_Negativa:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Espacios_Naturales_Donacion_Negativa:
  # 0,15 × (−1.000,00) = −150,00: la deducción es una minoración de cuota y su importe nunca es
  # negativo (ADR 003 §4.1) → $0.00, no −$150.00.
  definition result.donated_amounts equals -$1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.00
```

### 43. 0,15 × (−0,05) = −0,0075 → el suelo muerde también en el céntimo: $0.00.

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Fundaciones_Donacion_Negativa_Minima:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonFoundationDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Fundaciones_Donacion_Negativa_Minima:
  # 0,15 × (−0,05) = −0,0075 → el suelo muerde también en el céntimo: $0.00.
  definition result.donated_amounts equals -$0.05
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.foundation_donation_deduction = $0.00
```

### 44. 0,15 × (−2.000,00) = −300,00 → suelo en $0.00. La letra f) no tiene bases que consultar,

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Investigacion_Donacion_Negativa:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonResearchDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Investigacion_Donacion_Negativa:
  # 0,15 × (−2.000,00) = −300,00 → suelo en $0.00. La letra f) no tiene bases que consultar,
  # de modo que el suelo es la única regla en juego.
  definition result.donated_amounts equals -$2,000.00
  definition result.donation_requirements_met equals true
  assertion result.research_donation_deduction = $0.00
```

### 45. Base general −10.000,00: el signo de la base se conserva (ADR 003 §4.1) y una base negativa

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Base_General_Negativa:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Base_General_Negativa:
  # Base general −10.000,00: el signo de la base se conserva (ADR 003 §4.1) y una base negativa
  # no «supera» 18.900,00, así que el art. 10.1 no excluye y la deducción es la plena: $150.00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $150.00
```

### 46. Art. 10.2.h) con ahorro negativo: 20.000,00 + (−1.100,00) = 18.900,00, exactamente en el

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Base_Del_Ahorro_Negativa:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Base_Del_Ahorro_Negativa:
  # Art. 10.2.h) con ahorro negativo: 20.000,00 + (−1.100,00) = 18.900,00, exactamente en el
  # umbral → $150.00. Recortar el ahorro en $0 habría dado 20.000,00 y un $0.00 equivocado.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals -$1,100.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $150.00
```

### 47. Un mínimo personal y familiar negativo (entrada fuera de dominio) aumenta la base minorada:

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Minimo_Negativo_Saca_Del_Umbral:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonFoundationDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Minimo_Negativo_Saca_Del_Umbral:
  # Un mínimo personal y familiar negativo (entrada fuera de dominio) aumenta la base minorada:
  # 18.000,00 − (−1.000,00) = 19.000,00 > 18.900,00 → $0.00. El caso fija el signo de la resta
  # del art. 10.1.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals -$1,000.00
  definition result.filing_mode equals Individual
  assertion result.foundation_donation_deduction = $0.00
```

### 48. Las dos puertas cerradas (base 50.000,00 y donación negativa): el resultado es $0.00 por

```catala
#[test]
declaration scope Test_Oracle_CastillaYLeon_W2CL13_Donacion_Negativa_Y_Sin_Renta:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction

scope Test_Oracle_CastillaYLeon_W2CL13_Donacion_Negativa_Y_Sin_Renta:
  # Las dos puertas cerradas (base 50.000,00 y donación negativa): el resultado es $0.00 por
  # el suelo del ADR 003 §4.1 y por el art. 10.1 a la vez, y el scope no tiene que elegir.
  definition result.donated_amounts equals -$1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.00
```

## 8. Fronteras cubiertas y resumen para el cruce

| `u − 0,01` | `u` | `u + 0,01` | Umbral | Casos |
| --- | --- | --- | --- | --- |
| `$18,899.99` | `$18,900.00` | `$18,900.01` | art. 10.1, tributación individual | 23 · 24 · 25 |
| `$31,499.99` | `$31,500.00` | `$31,500.01` | art. 10.1, tributación conjunta | 31 · 32 · 33 |
| `$0.00` | `$0.01` | — | suelo de la deducción y del importe donado | 01 · 02 |
| `$0.03` | `$0.04` | `$0.05` | primer céntimo de deducción del 15 % | 03 · 04 · 05 |
| — | `$0.10` · `$0.30` · `$0.50` · `$0.70` | — | medio céntimo exacto del 15 % (mitad al alza) | 06 · 07 · 08 · 09 |
| `$66,666.66` | — | — | décima de céntimo que completa el millar | 16 |

El umbral del 15 % que declara el backlog **no es un importe con tope**: es el tipo del art. 9, y por
eso sus tres puntos se prueban sobre el producto (casos 01 a 17) y no sobre un límite. Los dos umbrales
en euros se prueban con la base minorada, que es lo que el art. 10.1 ordena comparar, y cada frontera
tiene su caso en las dos modalidades de tributación.

| # | Letra | Donación | General | Ahorro | Mínimo | Modalidad | Requisitos | Cálculo a mano | Esperado |
| ---: | :--- | ---: | ---: | ---: | ---: | :--- | :--- | :--- | ---: |
| 01 | d) | $0.00 | $0.00 | $0.00 | $0.00 | Individual | sí | 0,15 × 0,00 = 0,0000 | $0.00 |
| 02 | d) | $0.01 | $0.00 | $0.00 | $0.00 | Individual | sí | 0,0015 | $0.00 |
| 03 | d) | $0.03 | $0.00 | $0.00 | $0.00 | Individual | sí | 0,0045 | $0.00 |
| 04 | d) | $0.04 | $0.00 | $0.00 | $0.00 | Individual | sí | 0,006 | $0.01 |
| 05 | d) | $0.05 | $0.00 | $0.00 | $0.00 | Individual | sí | 0,0075 | $0.01 |
| 06 | d) | $0.10 | $0.00 | $0.00 | $0.00 | Individual | sí | 0,015 (mitad al alza) | $0.02 |
| 07 | d) | $0.30 | $0.00 | $0.00 | $0.00 | Individual | sí | 0,045 (mitad al alza) | $0.05 |
| 08 | d) | $0.50 | $0.00 | $0.00 | $0.00 | Individual | sí | 0,075 (mitad al alza) | $0.08 |
| 09 | d) | $0.70 | $0.00 | $0.00 | $0.00 | Individual | sí | 0,105 (mitad al alza) | $0.11 |
| 10 | d) | $1.00 | $0.00 | $0.00 | $0.00 | Individual | sí | 0,15 | $0.15 |
| 11 | d) | $100.00 | $0.00 | $0.00 | $0.00 | Individual | sí | 15,00 | $15.00 |
| 12 | d) | $1,000.00 | $0.00 | $0.00 | $0.00 | Individual | sí | 150,00 | $150.00 |
| 13 | d) | $1,000.05 | $0.00 | $0.00 | $0.00 | Individual | sí | 150,0075 | $150.01 |
| 14 | d) | $1,234.10 | $0.00 | $0.00 | $0.00 | Individual | sí | 185,115 | $185.12 |
| 15 | d) | $2,222.22 | $0.00 | $0.00 | $0.00 | Individual | sí | 333,333 | $333.33 |
| 16 | d) | $66,666.66 | $0.00 | $0.00 | $0.00 | Individual | sí | 9.999,999 | $10,000.00 |
| 17 | d) | $100,000.00 | $0.00 | $0.00 | $0.00 | Individual | sí | 15.000,00 | $15,000.00 |
| 18 | d) | $1,000.00 | $0.00 | $0.00 | $0.00 | Individual | sí | 150,00 | $150.00 |
| 19 | d) | $1,000.00 | $0.00 | $0.00 | $0.00 | Individual | no | sin derecho | $0.00 |
| 20 | e) | $1,000.00 | $0.00 | $0.00 | $0.00 | Individual | sí | 150,00 | $150.00 |
| 21 | e) | $1,000.00 | $0.00 | $0.00 | $0.00 | Individual | no | sin derecho | $0.00 |
| 22 | d) | $1,000.00 | $50,000.00 | $0.00 | $0.00 | Individual | no | dos puertas cerradas | $0.00 |
| 23 | d) | $1,000.00 | $18,899.99 | $0.00 | $0.00 | Individual | sí | 18.899,99 ≤ 18.900 | $150.00 |
| 24 | d) | $1,000.00 | $18,900.00 | $0.00 | $0.00 | Individual | sí | 18.900,00 ≤ 18.900 | $150.00 |
| 25 | d) | $1,000.00 | $18,900.01 | $0.00 | $0.00 | Individual | sí | 18.900,01 > 18.900 | $0.00 |
| 26 | e) | $1,000.00 | $10,000.00 | $8,900.00 | $0.00 | Individual | sí | 18.900,00 = umbral | $150.00 |
| 27 | e) | $1,000.00 | $10,000.00 | $8,900.01 | $0.00 | Individual | sí | 18.900,01 > umbral | $0.00 |
| 28 | d) | $1,000.00 | $20,000.00 | $0.00 | $1,100.00 | Individual | sí | 20.000 − 1.100 = 18.900 | $150.00 |
| 29 | d) | $1,000.00 | $20,000.00 | $0.00 | $1,099.99 | Individual | sí | 18.900,01 > umbral | $0.00 |
| 30 | d) | $1,000.00 | $5,000.00 | $0.00 | $5,550.00 | Individual | sí | −550,00 ≤ umbral | $150.00 |
| 31 | e) | $1,000.00 | $31,499.99 | $0.00 | $0.00 | Joint | sí | 31.499,99 ≤ 31.500 | $150.00 |
| 32 | e) | $1,000.00 | $31,500.00 | $0.00 | $0.00 | Joint | sí | 31.500,00 ≤ 31.500 | $150.00 |
| 33 | e) | $1,000.00 | $31,500.01 | $0.00 | $0.00 | Joint | sí | 31.500,01 > 31.500 | $0.00 |
| 34 | e) | $1,000.00 | $25,000.00 | $0.00 | $0.00 | Joint | sí | 25.000 ≤ 31.500 | $150.00 |
| 35 | e) | $1,000.00 | $25,000.00 | $0.00 | $0.00 | Individual | sí | 25.000 > 18.900 | $0.00 |
| 36 | d) | $1,000.00 | $20,000.00 | $11,500.00 | $0.00 | Joint | sí | 31.500,00 = umbral | $150.00 |
| 37 | f) | $1,000.00 | — | — | — | — | sí | 150,00 | $150.00 |
| 38 | f) | $1,000.05 | — | — | — | — | sí | 150,0075 | $150.01 |
| 39 | f) | $0.10 | — | — | — | — | sí | 0,015 (mitad al alza) | $0.02 |
| 40 | f) | $10,000.00 | — | — | — | — | sí | 1.500,00 | $1,500.00 |
| 41 | f) | $1,000.00 | — | — | — | — | no | sin derecho | $0.00 |
| 42 | d) | -$1,000.00 | $0.00 | $0.00 | $0.00 | Individual | sí | −150,00 → suelo | $0.00 |
| 43 | e) | -$0.05 | $0.00 | $0.00 | $0.00 | Individual | sí | −0,0075 → suelo | $0.00 |
| 44 | f) | -$2,000.00 | — | — | — | — | sí | −300,00 → suelo | $0.00 |
| 45 | d) | $1,000.00 | -$10,000.00 | $0.00 | $0.00 | Individual | sí | base negativa no excluye | $150.00 |
| 46 | d) | $1,000.00 | $20,000.00 | -$1,100.00 | $0.00 | Individual | sí | 18.900,00 = umbral | $150.00 |
| 47 | e) | $1,000.00 | $18,000.00 | $0.00 | -$1,000.00 | Individual | sí | 19.000,00 > 18.900 | $0.00 |
| 48 | d) | -$1,000.00 | $50,000.00 | $0.00 | $0.00 | Individual | sí | suelo y renta | $0.00 |
