> Using Canarias_primary_residence_rent_deductions
> Using Fiscal_types

# Tests (Coder) — W2-CA-08 Deducciones por el alquiler de la vivienda habitual y por el
# arrendamiento vinculado a la dación en pago

Umbrales del ticket, cada uno en `u - 0,01`, `u` y `u + 0,01`:

- **46.455,00 euros** del art. 15.1.a) y del art. 15 bis en tributación individual: 46.454,99, 46.455,00
  y 46.455,01, medidos sobre la suma de las bases imponibles general y del ahorro del art. 17.
- **61.770,00 euros**, que es el umbral anterior incrementado en los 15.315,00 euros del párrafo segundo,
  en tributación conjunta: 61.769,99, 61.770,00 y 61.770,01. El caso de 61.770,00 euros en individual
  fija que el incremento es de la conjunta.
- **740,00 euros**, el tope general del art. 15.1: el umbral se lee en la propia deducción, porque el
  precepto no compara ninguna base con el tope sino que recorta el 24 % de lo satisfecho. 739,99 euros
  salen de un alquiler de 3.083,29, 740,00 de 3.083,33 y 740,01 de 3.083,38, que el tope deja en
  740,00.
- **760,00 euros**, el tope del párrafo cuarto: 759,99 euros salen de 3.166,62 con 39 años, 760,00 de
  3.166,67 y 760,01 de 3.166,71, que el máximo deja en 760,00.
- **1.200,00 euros** del art. 15 bis: 1.199,99 salen de 4.799,96, 1.200,00 de 4.800,00 y 1.200,01 de
  4.800,04, que el máximo deja en 1.200,00.
- **10 %** del art. 15.1.b): con 10.000,00 euros de renta el umbral son 1.000,00, probado en 999,99,
  1.000,00 y 1.000,01.
- **40 años** y **75 años** del párrafo cuarto, en 39, 40, 41 y 74, 75, 76 años cumplidos.
- **24 %** y **25 %** con dos casos de porcentaje exacto (240,00 sobre 1.000,00 y 300,00 sobre 1.200,00).

El `$0` se prueba en `$0,00` y `$0,01` sobre las cantidades satisfechas, que es la única magnitud de la
que puede ser cero la base de la deducción, y en `$0,00` sobre las bases imponibles del art. 17.

Clases de entrada del ticket: `negative_money`, con alquileres y bases imponibles negativas -las bases
se conservan con su signo (ADR 003 §4.1) y la deducción se acota en `$0`-; `zero_divisor`, con la base
imponible general y la del ahorro a `$0,00`, que es el caso en que la renta del art. 17 y el umbral del
10 % se anulan (el módulo no divide por ninguna entrada, así que no hay otro divisor que blindar);
`boundary_dates`, con las dos fronteras de la edad del párrafo cuarto ancladas a la fecha de devengo
por `Fiscal_types.CompletedAge` (art. 61.3.ª LIRPF, ADR 001): el nacimiento del |1986-03-01| da 39 años
y el del |1986-02-28| da 40 con el devengo en el |2026-02-28|, último día de un febrero no bisiesto. El
módulo no recibe ninguna fecha —la spec congelada publica la edad ya cumplida (`taxpayer_completed_age`)—
y el plazo de un año de la vivienda habitual del art. 15.1 es un hecho acreditado del llamador que no
llega al contrato.

Los importes esperados están calculados a mano desde los arts. 15, 15 bis y 17, con la aritmética de
`money` documentada en `src/core/fiscal_types.catala_en.md` §4 (dos decimales, redondeo alejándose de
cero en cada operación) y un solo redondeo por importe legal (ADR 003 §3.d.1).

## Artículo 15.1.a) — nivel de renta

```catala
#[test]
declaration scope Test_W2CA08_Art15_Renta_46454_99:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Renta_46454_99:
  # Art. 15.1.a) en tributación individual, frontera inferior: la renta del art. 17 es $46,454.99
  # ($40,000.00 + $6,454.99), un céntimo por debajo del umbral de $46,455.00, así que da derecho. El
  # alquiler de $5,000.00 supera el 10 % de la renta ($4,645.499) y el 24 % son $1,200.00, que el
  # tope de $740.00 deja en $740.00.
  definition result.rent_paid equals $5,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,454.99
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $740.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Renta_46455_00:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Renta_46455_00:
  # Art. 15.1.a): «no hayan obtenido rentas superiores a 46.455 euros» es `<=` (ADR 003 §1.1), así
  # que la renta de $46,455.00 exactos da derecho: 24 % de $5,000.00 = $1,200.00, con el tope de
  # $740.00.
  definition result.rent_paid equals $5,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $740.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Renta_46455_01:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Renta_46455_01:
  # Art. 15.1.a), frontera superior: una renta de $46,455.01 ya es «rentas superiores a 46.455» y la
  # deducción es cero aunque el alquiler y la edad cumplan.
  definition result.rent_paid equals $5,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.01
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Renta_Conjunta_61769_99:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Renta_Conjunta_61769_99:
  # Art. 15.1.a), párrafo segundo: en tributación conjunta el umbral es $46,455.00 + $15,315.00 =
  # $61,770.00. Frontera `u - 0,01` del incremento del párrafo segundo: $46,455.00 + $15,314.99 =
  # $61,769.99 da derecho; el alquiler de $7,000.00 supera el 10 % ($6,176.999) y el 24 % son
  # $1,680.00, que el tope deja en $740.00.
  definition result.rent_paid equals $7,000.00
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $15,314.99
  definition result.filing_mode equals Joint
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $740.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Renta_Conjunta_61770_00:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Renta_Conjunta_61770_00:
  # Art. 15.1.a), párrafo segundo: una renta de $61,770.00 exactos en conjunta da derecho (`<=`,
  # ADR 003 §1.1); son $46,455.00 + $15,315.00.
  definition result.rent_paid equals $7,000.00
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $15,315.00
  definition result.filing_mode equals Joint
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $740.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Renta_Conjunta_61770_01:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Renta_Conjunta_61770_01:
  # Art. 15.1.a), párrafo segundo, frontera superior: $46,455.00 + $15,315.01 = $61,770.01 supera el
  # umbral incrementado en un céntimo y la deducción es cero.
  definition result.rent_paid equals $7,000.00
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $15,315.01
  definition result.filing_mode equals Joint
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Renta_Individual_61770:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Renta_Individual_61770:
  # Art. 15.1.a): los mismos 61.770,00 euros en tributación individual quedan muy por encima de
  # 46.455,00 y no dan derecho. Es el test que fija que el incremento de 15.315,00 euros es de la
  # tributación conjunta y no un tope común.
  definition result.rent_paid equals $7,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $0.00
```
## Artículo 15.1.b) — exceso del 10 % de la renta neta de subvenciones

```catala
#[test]
declaration scope Test_W2CA08_Art15_Renta_Subvenciones_Sin:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Renta_Subvenciones_Sin:
  # Art. 15.1.b): con 10.000,00 de renta el 10 % son 1.000,00 y un alquiler de 950,00 no los excede;
  # sin subvenciones no hay deducción.
  definition result.rent_paid equals $950.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Renta_Subvenciones_Con:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Renta_Subvenciones_Con:
  # Art. 15.1.b): las subvenciones percibidas por el arrendatario se descuentan de las rentas, así
  # que la renta neta son 9.000,00, su 10 % son 900,00 y el alquiler de 950,00 sí los excede:
  # 24 % de 950,00 = 228,00.
  definition result.rent_paid equals $950.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $1,000.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $228.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Diez_999_99:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Diez_999_99:
  # Art. 15.1.b), frontera inferior: con 10.000,00 de renta el umbral del 10 % son 1.000,00 y un
  # alquiler de 999,99 no lo excede.
  definition result.rent_paid equals $999.99
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Diez_1000_00:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Diez_1000_00:
  # Art. 15.1.b): «excedan del 10%» es `>` estricto (ADR 003 §1.1), así que un alquiler de 1.000,00
  # euros no supera el 10 % de la renta y no da derecho.
  definition result.rent_paid equals $1,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Diez_1000_01:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Diez_1000_01:
  # Art. 15.1.b), frontera superior: 1.000,01 euros ya exceden el 10 % de 10.000,00 y la deducción es
  # el 24 % de 1.000,01 = 240,0024, que se redondea a 240,00 una sola vez (ADR 003 §3.d.1).
  definition result.rent_paid equals $1,000.01
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $240.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Diez_Sobre_Renta_Neta_Negativa:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Diez_Sobre_Renta_Neta_Negativa:
  # Art. 15.1.b), lectura literal sin suelo (nota 4): si las subvenciones (2.000,00) exceden las
  # rentas (1.000,00), la renta neta es -1.000,00, su 10 % es -100,00 y cualquier alquiler lo excede.
  # Con 100,00 de alquiler la deducción son 24,00 euros.
  definition result.rent_paid equals $100.00
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $2,000.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $24.00
```
## Artículo 15.1 — topes de 740,00 y 760,00 euros y edad

```catala
#[test]
declaration scope Test_W2CA08_Art15_Tope_740_739_99:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Tope_740_739_99:
  # Art. 15.1, párrafo primero, frontera inferior del tope de 740,00: el 24 % de 3.083,29 son
  # 739,9896 euros y la deducción es 739,99.
  definition result.rent_paid equals $3,083.29
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $739.99
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Tope_740_740_00:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Tope_740_740_00:
  # Art. 15.1, párrafo primero: el 24 % de 3.083,33 son 739,9992 euros, que redondean a 740,00,
  # exactamente el tope.
  definition result.rent_paid equals $3,083.33
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $740.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Tope_740_740_01:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Tope_740_740_01:
  # Art. 15.1, párrafo primero, frontera superior: el 24 % de $3,083.38 son $740.01 (740,0112) y el
  # tope los deja en $740.00.
  definition result.rent_paid equals $3,083.38
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $740.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Tope_760_759_99:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Tope_760_759_99:
  # Art. 15.1, párrafo cuarto, frontera inferior del tope incrementado: con 39 años cumplidos el
  # máximo son 760,00 y el 24 % de 3.166,62 son 759,9888 euros.
  definition result.rent_paid equals $3,166.62
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 39
  assertion result.primary_residence_rent_deduction = $759.99
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Tope_760_760_00:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Tope_760_760_00:
  # Art. 15.1, párrafo cuarto: con 39 años el 24 % de 3.166,67 son 760,0008 euros, que redondean a
  # 760,00, el tope incrementado.
  definition result.rent_paid equals $3,166.67
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 39
  assertion result.primary_residence_rent_deduction = $760.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Tope_760_760_01:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Tope_760_760_01:
  # Art. 15.1, párrafo cuarto, frontera superior: el 24 % de $3,166.71 son $760.01 (760,0104) y el
  # máximo de $760.00 los recorta.
  definition result.rent_paid equals $3,166.71
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 39
  assertion result.primary_residence_rent_deduction = $760.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Edad_39:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Edad_39:
  # Art. 15.1, párrafo cuarto: 39 años cumplidos, «una edad inferior a 40 años» (`< 40`, ADR 003 §1.1).
  # Con un alquiler de 4.000,00 el 24 % son 960,00 y el tope es el único que discrimina. La edad se
  # obtiene de la fecha de nacimiento con `Fiscal_types.CompletedAge` (art. 61.3.ª LIRPF, ADR 001):
  # nacido el |1986-03-01| y devengo el |2026-02-28| —fin de febrero, año no bisiesto—, el aniversario
  # no ha llegado y los años completos son 2026 − 1986 − 1 = 39.
  definition result.rent_paid equals $4,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: |1986-03-01|
      -- reference_date: |2026-02-28|
    }).completed_age
  assertion result.primary_residence_rent_deduction = $760.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Edad_40:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Edad_40:
  # Art. 15.1, párrafo cuarto, frontera: 40 años cumplidos ya no dan el máximo de 760,00.
  # Con un alquiler de 4.000,00 el 24 % son 960,00 y el tope es el único que discrimina. Mismo devengo
  # que el caso anterior y un día de nacimiento anterior: nacido el |1986-02-28| el aniversario cae en
  # el propio |2026-02-28| y los años completos son 2026 − 1986 = 40.
  definition result.rent_paid equals $4,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: |1986-02-28|
      -- reference_date: |2026-02-28|
    }).completed_age
  assertion result.primary_residence_rent_deduction = $740.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Edad_41:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Edad_41:
  # Art. 15.1, párrafo cuarto: 41 años, tope general de 740,00.
  # Con un alquiler de 4.000,00 el 24 % son 960,00 y el tope es el único que discrimina.
  definition result.rent_paid equals $4,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 41
  assertion result.primary_residence_rent_deduction = $740.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Edad_74:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Edad_74:
  # Art. 15.1, párrafo cuarto: 74 años, un año por debajo del umbral de 75.
  # Con un alquiler de 4.000,00 el 24 % son 960,00 y el tope es el único que discrimina.
  definition result.rent_paid equals $4,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 74
  assertion result.primary_residence_rent_deduction = $740.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Edad_75:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Edad_75:
  # Art. 15.1, párrafo cuarto, frontera: «una edad igual o superior a 75 años» es `>= 75` (ADR 002 y ADR 003 §1.1).
  # Con un alquiler de 4.000,00 el 24 % son 960,00 y el tope es el único que discrimina.
  definition result.rent_paid equals $4,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 75
  assertion result.primary_residence_rent_deduction = $760.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Edad_76:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Edad_76:
  # Art. 15.1, párrafo cuarto: 76 años, tope incrementado.
  # Con un alquiler de 4.000,00 el 24 % son 960,00 y el tope es el único que discrimina.
  definition result.rent_paid equals $4,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 76
  assertion result.primary_residence_rent_deduction = $760.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Edad_39_Sin_Requisitos:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Edad_39_Sin_Requisitos:
  # Art. 15.1, párrafo cuarto: el máximo de 760,00 exige «cumple los anteriores requisitos». Con 39
  # años pero un alquiler de 100,00 que no excede el 10 % de 10.000,00, la deducción es cero y no 760.
  definition result.rent_paid equals $100.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 39
  assertion result.primary_residence_rent_deduction = $0.00
```
## Artículo 15.1 — `$0`, céntimo y clases de entrada

```catala
#[test]
declaration scope Test_W2CA08_Art15_Alquiler_0:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Alquiler_0:
  # El $0 de la magnitud: sin alquiler satisfecho no hay base, y la renta del art. 17 también es
  # cero, así que el 10 % es 0,00 y el alquiler no lo excede.
  definition result.rent_paid equals $0.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Alquiler_0_01:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Alquiler_0_01:
  # El $0,01 de la magnitud: con renta cero, 0,01 euros sí exceden el 10 % (0,00), pero el 24 % de
  # un céntimo son 0,0024 euros, que no llegan a un céntimo de deducción.
  definition result.rent_paid equals $0.01
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Alquiler_Negativo:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Alquiler_Negativo:
  # Clase `negative_money`: un alquiler negativo junto a una base imponible general también negativa
  # pasa los dos requisitos -el 10 % de -40.000,00 es -4.000,00- y el importe se acota en $0, porque
  # una deducción en cuota nunca es negativa (ADR 003 §4.1).
  definition result.rent_paid equals -$1,000.00
  definition result.general_tax_base equals -$40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Base_General_Negativa:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Base_General_Negativa:
  # Clase `negative_money` y ADR 003 §4.1: una base imponible general negativa se conserva con su
  # signo para comparar y cumple el límite del art. 15.1.a). El 10 % de -40.000,00 es -4.000,00, así
  # que el alquiler de 3.000,00 lo excede y la deducción es el 24 % de 3.000,00 = 720,00.
  definition result.rent_paid equals $3,000.00
  definition result.general_tax_base equals -$40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $720.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15_Base_Negativa_Con_Ahorro:
  output result scope Canarias_primary_residence_rent_deductions.CanariasPrimaryResidenceRentDeduction
scope Test_W2CA08_Art15_Base_Negativa_Con_Ahorro:
  # Art. 17: las dos bases se suman con su signo, así que -42.000,00 + 1.000,00 = -41.000,00 cumple
  # el umbral; el 10 % es -4.100,00, el alquiler de 3.000,00 lo excede y la deducción son 720,00.
  definition result.rent_paid equals $3,000.00
  definition result.general_tax_base equals -$42,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.housing_subsidies_received equals $0.00
  definition result.taxpayer_completed_age equals 50
  assertion result.primary_residence_rent_deduction = $720.00
```
## Artículo 15 bis — nivel de renta, 25 % y tope de 1.200,00 euros

```catala
#[test]
declaration scope Test_W2CA08_Art15bis_Renta_46454_99:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_W2CA08_Art15bis_Renta_46454_99:
  # Art. 15 bis, nivel de renta, frontera inferior: 46.454,99 euros dan derecho y el 25 % de 4.000,00
  # son 1.000,00.
  definition result.rent_paid equals $4,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,454.99
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15bis_Renta_46455_00:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_W2CA08_Art15bis_Renta_46455_00:
  # Art. 15 bis: «con un nivel de renta no superior a 46.455 euros» es `<=` (ADR 003 §1.1).
  definition result.rent_paid equals $4,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15bis_Renta_46455_01:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_W2CA08_Art15bis_Renta_46455_01:
  # Art. 15 bis, frontera superior: 46.455,01 euros ya son renta superior al umbral y la deducción es
  # cero.
  definition result.rent_paid equals $4,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.01
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15bis_Renta_Conjunta_61769_99:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_W2CA08_Art15bis_Renta_Conjunta_61769_99:
  # Art. 15 bis, párrafo final: en tributación conjunta el nivel de renta sube 15.315,00 euros hasta
  # 61.770,00. Con 61.769,99 da derecho.
  definition result.rent_paid equals $4,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,769.99
  definition result.filing_mode equals Joint
  assertion result.deed_in_lieu_rent_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15bis_Renta_Conjunta_61770_00:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_W2CA08_Art15bis_Renta_Conjunta_61770_00:
  # Art. 15 bis, párrafo final: 61.770,00 euros exactos en conjunta dan derecho (`<=`).
  definition result.rent_paid equals $4,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.00
  definition result.filing_mode equals Joint
  assertion result.deed_in_lieu_rent_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15bis_Renta_Conjunta_61770_01:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_W2CA08_Art15bis_Renta_Conjunta_61770_01:
  # Art. 15 bis, párrafo final, frontera superior: 61.770,01 euros en conjunta no dan derecho.
  definition result.rent_paid equals $4,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.01
  definition result.filing_mode equals Joint
  assertion result.deed_in_lieu_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15bis_Tope_1199_99:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_W2CA08_Art15bis_Tope_1199_99:
  # Art. 15 bis, frontera inferior del tope de 1.200,00: el 25 % de 4.799,96 son 1.199,99 euros.
  definition result.rent_paid equals $4,799.96
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $1,199.99
```
```catala
#[test]
declaration scope Test_W2CA08_Art15bis_Tope_1200_00:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_W2CA08_Art15bis_Tope_1200_00:
  # Art. 15 bis: el 25 % de 4.800,00 son 1.200,00 euros, exactamente el máximo anual.
  definition result.rent_paid equals $4,800.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15bis_Tope_1200_01:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_W2CA08_Art15bis_Tope_1200_01:
  # Art. 15 bis, frontera superior: el 25 % de $4,800.04 son $1,200.01 y el máximo de $1,200.00 los
  # recorta.
  definition result.rent_paid equals $4,800.04
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15bis_Tope_Conjunta:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_W2CA08_Art15bis_Tope_Conjunta:
  # Art. 15 bis: el tope de 1.200,00 euros es por contribuyente y no se dobla en tributación conjunta;
  # cada contribuyente aplica su límite individual. Un alquiler de 9.600,00 al 25 % son 2.400,00 y el
  # tope los deja en 1.200,00.
  definition result.rent_paid equals $9,600.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.deed_in_lieu_rent_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15bis_Veinticinco_Por_Ciento:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_W2CA08_Art15bis_Veinticinco_Por_Ciento:
  # Art. 15 bis: el 25 % de 1.200,00 son 300,00 euros, sin que el tope intervenga.
  definition result.rent_paid equals $1,200.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15bis_Alquiler_0:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_W2CA08_Art15bis_Alquiler_0:
  # El $0 de la magnitud: sin cantidades satisfechas no hay deducción.
  definition result.rent_paid equals $0.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15bis_Alquiler_0_01:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_W2CA08_Art15bis_Alquiler_0_01:
  # El $0,01 de la magnitud: el 25 % de un céntimo son 0,0025 euros, que no llegan a un céntimo.
  definition result.rent_paid equals $0.01
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CA08_Art15bis_Alquiler_Negativo:
  output result scope Canarias_primary_residence_rent_deductions.CanariasDeedInLieuRentDeduction
scope Test_W2CA08_Art15bis_Alquiler_Negativo:
  # Clase `negative_money`: un alquiler negativo cumple el nivel de renta y el importe se acota en $0
  # (ADR 003 §4.1).
  definition result.rent_paid equals -$1,000.00
  definition result.general_tax_base equals -$40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.deed_in_lieu_rent_deduction = $0.00
```
