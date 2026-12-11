> Using CastileLaMancha_donations_deductions

# Tests de frontera — W2-CM-08. Deducciones por donaciones: cooperación internacional (art. 10), investigación y desarrollo (art. 11) y patrimonio cultural (art. 11 bis)

Los artículos fijan dos umbrales de frontera —el 15 por 100 de la base y el 10 por 100 que la acota—
y cada uno se prueba en sus tres puntos, además de las dos bases de la deducción en `$0` y `$0.01`.

- **15 por 100 (art. 10.1, 11.1 y 11 bis.1 a 11 bis.3).** Es un tipo, no un umbral con dos ramas: su
  frontera es el céntimo del producto, de modo que los tres puntos son las bases cuyo 15 por 100 cae
  un céntimo por debajo de 15,00 euros (99,96 → 14,99), exactamente en 15,00 (100,00) y un céntimo
  por encima (100,04 → 15,01).
- **10 por 100 (art. 10.4, 11.1 y 11 bis.4).** En los arts. 10.4 y 11 bis.4 el tope recae sobre la
  *base* de la deducción y se mide contra la base liquidable, así que los tres puntos son la base
  liquidable cuyo 10 por 100 deja un tope un céntimo por debajo, exactamente igual y un céntimo por
  encima de la base donada. A un céntimo de distancia los tres importes de la deducción no se
  distinguen —el propio tope redondea al céntimo y el 15 por 100 de un céntimo es 0,15 céntimos, que
  el redondeo absorbe—, de modo que la frontera se discrimina además con un caso en que el tope
  muerde de verdad y el importe se reduce a la mitad. En el art. 11.1 el tope recae sobre el importe
  de la deducción y se mide contra la cuota íntegra autonómica: allí el 10 por 100 de la cuota se
  mueve un céntimo por cada diez céntimos de cuota, y los tres puntos sí devuelven tres importes
  distintos.

Las entradas de los tres contratos son:

- `donations_amount` (arts. 10 y 11): art. 10.1, la donación dineraria a fundaciones, ONG,
  asociaciones de ayuda a personas con discapacidad y otras entidades sin fines lucrativos de los
  arts. 2 y 3 de la Ley 49/2002 inscritas en los registros de Castilla-La Mancha; art. 11.1, la
  donación dineraria a la Administración de la Junta y sus organismos o a entidades sin fines
  lucrativos con fines de investigación, desarrollo científico e innovación empresarial. En los dos
  casos llega ya calificada por el llamador.
- `general_taxable_base` y `savings_taxable_base`: art. 10.4 y art. 11 bis.4, «la base liquidable del
  contribuyente», que el Manual de Renta 2025 identifica con la base liquidable general y la del
  ahorro.
- `regional_gross_tax`: art. 11.1, «dicha cuota», es decir la cuota íntegra autonómica del art. 73
  LIRPF que publica W2-CM-01.
- `cultural_goods_donations_amount`, `conservation_amounts_paid` y
  `cultural_patronage_donations_amount`: art. 11 bis.1, 11 bis.2 y 11 bis.3, las tres bases del
  artículo.
- `cultural_patronage_tax_credit_applied`: art. 11 bis.5, el hecho del llamador de que el crédito
  fiscal de la Ley de Mecenazgo Cultural de Castilla-La Mancha se haya aplicado y esté vigente.

Clase de entrada del ticket: `negative_money` —las donaciones, las tres bases del art. 11 bis y las
bases liquidables en negativo, que no pueden convertirse en una minoración negativa ni restar de otra
base (ADR 003 §4.1)—. El módulo no divide ni prorratea, así que no hay divisor que proteger: los
ceros que colapsan los productos y los topes se cubren en las secciones de `$0` y `$0.01`.

Los importes esperados están calculados a mano desde los arts. 10, 11 y 11 bis de la Ley 8/2013, sin
ejecutar el módulo: `15 % × min(donación; 10 % × (base general + base del ahorro))` en el art. 10,
`min(15 % × donación; 10 % × cuota íntegra autonómica)` en el art. 11 y `15 % × min(suma de las tres
bases; 10 % × (base general + base del ahorro))` en el art. 11 bis, con un solo producto y un solo
redondeo al céntimo (ADR 003 §3.d.1).

## Art. 10: la base de la deducción en cero y en un céntimo

```catala
#[test]
declaration scope Test_W2CM08_Cooperacion_Sin_Donaciones:
  # Art. 10.1: sin donaciones no hay base de la deducción, por mucha base liquidable que haya.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction
scope Test_W2CM08_Cooperacion_Sin_Donaciones:
  definition result.donations_amount equals $0
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0
  # $0.00 × 15 % = $0.00 frente a un tope de 10.000,00.
  assertion result.development_cooperation_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM08_Cooperacion_Un_Centimo:
  # El 15 % de un céntimo son 0,0015 euros: no llega al céntimo y la deducción es cero.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction
scope Test_W2CM08_Cooperacion_Un_Centimo:
  definition result.donations_amount equals $0.01
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0
  assertion result.development_cooperation_donations_deduction = $0.00
```

## Art. 10: el tope del 10 por 100 de la base liquidable en cero y en un céntimo

```catala
#[test]
declaration scope Test_W2CM08_Cooperacion_Base_Cero:
  # Sin base liquidable el 10 por 100 del art. 10.4 es $0, de modo que el tope anula una deducción
  # que sin él valdría 150,00 euros.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction
scope Test_W2CM08_Cooperacion_Base_Cero:
  definition result.donations_amount equals $1,000.00
  definition result.general_taxable_base equals $0
  definition result.savings_taxable_base equals $0
  assertion result.development_cooperation_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM08_Cooperacion_Base_Un_Centimo:
  # El 10 % de un céntimo de base liquidable son 0,001 euros: el tope se redondea a cero y la
  # deducción queda en $0.00.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction
scope Test_W2CM08_Cooperacion_Base_Un_Centimo:
  definition result.donations_amount equals $1,000.00
  definition result.general_taxable_base equals $0
  definition result.savings_taxable_base equals $0.01
  assertion result.development_cooperation_donations_deduction = $0.00
```

## Art. 10: el 15 por 100 de las donaciones

```catala
#[test]
declaration scope Test_W2CM08_Cooperacion_Quince_U_Menos:
  # u-0.01: 99,96 × 15 % = 14,994 → 14,99, un céntimo por debajo del 15 % exacto de 100 euros.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction
scope Test_W2CM08_Cooperacion_Quince_U_Menos:
  definition result.donations_amount equals $99.96
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0
  assertion result.development_cooperation_donations_deduction = $14.99
```

```catala
#[test]
declaration scope Test_W2CM08_Cooperacion_Quince_U:
  # u: 100,00 × 15 % = 15,00 exactos; el tope de 10.000,00 no interviene.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction
scope Test_W2CM08_Cooperacion_Quince_U:
  definition result.donations_amount equals $100.00
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0
  assertion result.development_cooperation_donations_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2CM08_Cooperacion_Quince_U_Mas:
  # u+0.01: 100,04 × 15 % = 15,006 → 15,01.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction
scope Test_W2CM08_Cooperacion_Quince_U_Mas:
  definition result.donations_amount equals $100.04
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0
  assertion result.development_cooperation_donations_deduction = $15.01
```

## Art. 10.4: el tope del 10 por 100 de la base liquidable

```catala
#[test]
declaration scope Test_W2CM08_Cooperacion_Diez_U_Menos:
  # u-0.01: una base liquidable de 99.999,90 deja un tope de 9.999,99, un céntimo por debajo de los
  # 10.000,00 donados. El 15 % de 9.999,99 son 1.499,9985, que el redondeo al céntimo lleva a
  # 1.500,00: a un céntimo de distancia el tipo no discrimina la base, solo el tope la acota.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction
scope Test_W2CM08_Cooperacion_Diez_U_Menos:
  definition result.donations_amount equals $10,000.00
  definition result.general_taxable_base equals $99,999.90
  definition result.savings_taxable_base equals $0
  assertion result.development_cooperation_donations_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CM08_Cooperacion_Diez_U:
  # u: la base liquidable de 100.000,00 deja un tope de 10.000,00, exactamente igual a la donación;
  # «no podrá exceder» es `<=` (ADR 003 §1.1), así que la base de la deducción es la donación entera
  # y la deducción es 10.000,00 × 15 % = 1.500,00.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction
scope Test_W2CM08_Cooperacion_Diez_U:
  definition result.donations_amount equals $10,000.00
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0
  assertion result.development_cooperation_donations_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CM08_Cooperacion_Diez_U_Mas:
  # u+0.01: un tope de 10.000,01 (base liquidable de 100.000,10) supera la donación, de modo que no
  # recorta nada y la deducción sigue siendo el 15 % de los 10.000,00 donados.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction
scope Test_W2CM08_Cooperacion_Diez_U_Mas:
  definition result.donations_amount equals $10,000.00
  definition result.general_taxable_base equals $100,000.10
  definition result.savings_taxable_base equals $0
  assertion result.development_cooperation_donations_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CM08_Cooperacion_Diez_Tope_Muerde:
  # Con 20.000,00 donados y una base liquidable de 100.000,00, el tope del art. 10.4 recorta la base
  # a 10.000,00 y la deducción a 1.500,00 en lugar de los 3.000,00 que daría el 15 % de la donación
  # entera. Es la prueba de que el tope se aplica sobre la base y no sobre el importe ya calculado.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction
scope Test_W2CM08_Cooperacion_Diez_Tope_Muerde:
  definition result.donations_amount equals $20,000.00
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0
  assertion result.development_cooperation_donations_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CM08_Cooperacion_Base_Solo_Ahorro:
  # «La base liquidable del contribuyente» es la general y la del ahorro: con la general a cero y
  # 100.000,00 en el ahorro el tope sigue siendo 10.000,00 y la deducción 1.500,00.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction
scope Test_W2CM08_Cooperacion_Base_Solo_Ahorro:
  definition result.donations_amount equals $20,000.00
  definition result.general_taxable_base equals $0
  definition result.savings_taxable_base equals $100,000.00
  assertion result.development_cooperation_donations_deduction = $1,500.00
```

## Art. 10: clase `negative_money`

```catala
#[test]
declaration scope Test_W2CM08_Cooperacion_Donacion_Negativa:
  # Una donación negativa está fuera de dominio del llamador (ADR 003 §4.4) y no puede restar de la
  # cuota: la deducción queda en $0.00.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction
scope Test_W2CM08_Cooperacion_Donacion_Negativa:
  definition result.donations_amount equals -$1,000.00
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0
  assertion result.development_cooperation_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM08_Cooperacion_Base_Negativa:
  # Una base liquidable negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1),
  # pero el 10 por 100 de una base negativa no puede ser un tope negativo: el tope se acota en $0 y
  # la deducción también.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction
scope Test_W2CM08_Cooperacion_Base_Negativa:
  definition result.donations_amount equals $1,000.00
  definition result.general_taxable_base equals -$50,000.00
  definition result.savings_taxable_base equals $0
  assertion result.development_cooperation_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM08_Cooperacion_Dos_Negativas:
  # Donación y base liquidable en negativo: ninguna de las dos produce una minoración negativa.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction
scope Test_W2CM08_Cooperacion_Dos_Negativas:
  definition result.donations_amount equals -$1,000.00
  definition result.general_taxable_base equals -$50,000.00
  definition result.savings_taxable_base equals $0
  assertion result.development_cooperation_donations_deduction = $0.00
```

## Art. 11: la base de la deducción en cero y en un céntimo

```catala
#[test]
declaration scope Test_W2CM08_Investigacion_Sin_Donaciones:
  # Art. 11.1: sin donaciones no hay base de la deducción, por mucha cuota íntegra que haya.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction
scope Test_W2CM08_Investigacion_Sin_Donaciones:
  definition result.donations_amount equals $0
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM08_Investigacion_Un_Centimo:
  # El 15 % de un céntimo son 0,0015 euros: la deducción es cero.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction
scope Test_W2CM08_Investigacion_Un_Centimo:
  definition result.donations_amount equals $0.01
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $0.00
```

## Art. 11: el límite del 10 por 100 de la cuota en cero y en un céntimo

```catala
#[test]
declaration scope Test_W2CM08_Investigacion_Cuota_Cero:
  # Sin cuota íntegra autonómica el 10 por 100 del art. 11.1 es $0 y el límite anula una deducción
  # que sin él valdría 150,00 euros.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction
scope Test_W2CM08_Investigacion_Cuota_Cero:
  definition result.donations_amount equals $1,000.00
  definition result.regional_gross_tax equals $0
  assertion result.research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM08_Investigacion_Cuota_Un_Centimo:
  # El 10 % de un céntimo de cuota son 0,001 euros: el límite se redondea a cero y la deducción
  # también.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction
scope Test_W2CM08_Investigacion_Cuota_Un_Centimo:
  definition result.donations_amount equals $1,000.00
  definition result.regional_gross_tax equals $0.01
  assertion result.research_donations_deduction = $0.00
```

## Art. 11: el 15 por 100 de las donaciones

```catala
#[test]
declaration scope Test_W2CM08_Investigacion_Quince_U_Menos:
  # u-0.01: 99,96 × 15 % = 14,994 → 14,99.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction
scope Test_W2CM08_Investigacion_Quince_U_Menos:
  definition result.donations_amount equals $99.96
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $14.99
```

```catala
#[test]
declaration scope Test_W2CM08_Investigacion_Quince_U:
  # u: 100,00 × 15 % = 15,00 exactos; el límite de 10.000,00 no interviene.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction
scope Test_W2CM08_Investigacion_Quince_U:
  definition result.donations_amount equals $100.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2CM08_Investigacion_Quince_U_Mas:
  # u+0.01: 100,04 × 15 % = 15,006 → 15,01.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction
scope Test_W2CM08_Investigacion_Quince_U_Mas:
  definition result.donations_amount equals $100.04
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $15.01
```

## Art. 11.1: el límite del 10 por 100 de la cuota íntegra autonómica

```catala
#[test]
declaration scope Test_W2CM08_Investigacion_Diez_U_Menos:
  # u-0.01: una cuota de 99.999,90 deja un límite de 9.999,99, un céntimo por debajo de los
  # 10.000,05 que vale el 15 % de 66.667,00 donados. El límite muerde y la deducción es 9.999,99.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction
scope Test_W2CM08_Investigacion_Diez_U_Menos:
  definition result.donations_amount equals $66,667.00
  definition result.regional_gross_tax equals $99,999.90
  assertion result.research_donations_deduction = $9,999.99
```

```catala
#[test]
declaration scope Test_W2CM08_Investigacion_Diez_U:
  # u: la cuota de 100.000,00 deja un límite de 10.000,00, un céntimo por debajo del 15 % de la
  # donación, de modo que la deducción es el límite.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction
scope Test_W2CM08_Investigacion_Diez_U:
  definition result.donations_amount equals $66,667.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_W2CM08_Investigacion_Diez_U_Mas:
  # u+0.01: una cuota de 100.000,10 deja un límite de 10.000,01, ahora por encima del céntimo
  # anterior, y la deducción lo sigue: es el límite el que manda, no el 15 % de la donación.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction
scope Test_W2CM08_Investigacion_Diez_U_Mas:
  definition result.donations_amount equals $66,667.00
  definition result.regional_gross_tax equals $100,000.10
  assertion result.research_donations_deduction = $10,000.01
```

```catala
#[test]
declaration scope Test_W2CM08_Investigacion_Diez_Tope_Muerde:
  # Con 200.000,00 donados el 15 % son 30.000,00 y el límite de una cuota de 100.000,00 lo deja en
  # 10.000,00: el tope recae sobre el importe de la deducción.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction
scope Test_W2CM08_Investigacion_Diez_Tope_Muerde:
  definition result.donations_amount equals $200,000.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $10,000.00
```

## Art. 11: clase `negative_money`

```catala
#[test]
declaration scope Test_W2CM08_Investigacion_Cuota_Negativa:
  # Una cuota íntegra negativa está fuera de dominio del llamador (ADR 003 §4.4): el límite se acota
  # en $0 y la deducción también (ADR 003 §4.1).
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction
scope Test_W2CM08_Investigacion_Cuota_Negativa:
  definition result.donations_amount equals $1,000.00
  definition result.regional_gross_tax equals -$10,000.00
  assertion result.research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM08_Investigacion_Donacion_Negativa:
  # El 15 % de una donación negativa es negativo: el suelo en $0 impide que reste de la cuota.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction
scope Test_W2CM08_Investigacion_Donacion_Negativa:
  definition result.donations_amount equals -$1,000.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $0.00
```

## Art. 11 bis: las tres bases en cero y en un céntimo

```catala
#[test]
declaration scope Test_W2CM08_Patrimonio_Sin_Bases:
  # Art. 11 bis.1 a 11 bis.3: sin donaciones, sin cantidades de conservación y sin donaciones para
  # fines culturales no hay base de la deducción.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction
scope Test_W2CM08_Patrimonio_Sin_Bases:
  definition result.cultural_goods_donations_amount equals $0
  definition result.conservation_amounts_paid equals $0
  definition result.cultural_patronage_donations_amount equals $0
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM08_Patrimonio_Tres_Bases_Un_Centimo:
  # El 15 % de un céntimo son 0,0015 euros: la deducción es cero.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction
scope Test_W2CM08_Patrimonio_Tres_Bases_Un_Centimo:
  definition result.cultural_goods_donations_amount equals $0.01
  definition result.conservation_amounts_paid equals $0
  definition result.cultural_patronage_donations_amount equals $0
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $0.00
```

## Art. 11 bis: el tope del 10 por 100 de la base liquidable en cero y en un céntimo

```catala
#[test]
declaration scope Test_W2CM08_Patrimonio_Base_Cero:
  # Sin base liquidable el tope del art. 11 bis.4 es $0 y anula una deducción que sin él valdría
  # 150,00 euros.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction
scope Test_W2CM08_Patrimonio_Base_Cero:
  definition result.cultural_goods_donations_amount equals $1,000.00
  definition result.conservation_amounts_paid equals $0
  definition result.cultural_patronage_donations_amount equals $0
  definition result.general_taxable_base equals $0
  definition result.savings_taxable_base equals $0
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM08_Patrimonio_Base_Un_Centimo:
  # El 10 % de un céntimo de base liquidable son 0,001 euros: el tope se redondea a cero.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction
scope Test_W2CM08_Patrimonio_Base_Un_Centimo:
  definition result.cultural_goods_donations_amount equals $1,000.00
  definition result.conservation_amounts_paid equals $0
  definition result.cultural_patronage_donations_amount equals $0
  definition result.general_taxable_base equals $0
  definition result.savings_taxable_base equals $0.01
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $0.00
```

## Art. 11 bis: el 15 por 100 de las tres bases

```catala
#[test]
declaration scope Test_W2CM08_Patrimonio_Quince_U_Menos:
  # u-0.01: 99,96 × 15 % = 14,994 → 14,99.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction
scope Test_W2CM08_Patrimonio_Quince_U_Menos:
  definition result.cultural_goods_donations_amount equals $99.96
  definition result.conservation_amounts_paid equals $0
  definition result.cultural_patronage_donations_amount equals $0
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $14.99
```

```catala
#[test]
declaration scope Test_W2CM08_Patrimonio_Quince_U:
  # u: 100,00 × 15 % = 15,00 exactos; el tope de 10.000,00 no interviene.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction
scope Test_W2CM08_Patrimonio_Quince_U:
  definition result.cultural_goods_donations_amount equals $100.00
  definition result.conservation_amounts_paid equals $0
  definition result.cultural_patronage_donations_amount equals $0
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2CM08_Patrimonio_Quince_U_Mas:
  # u+0.01: 100,04 × 15 % = 15,006 → 15,01.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction
scope Test_W2CM08_Patrimonio_Quince_U_Mas:
  definition result.cultural_goods_donations_amount equals $100.04
  definition result.conservation_amounts_paid equals $0
  definition result.cultural_patronage_donations_amount equals $0
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $15.01
```

```catala
#[test]
declaration scope Test_W2CM08_Patrimonio_Suma_Tres_Bases:
  # Art. 11 bis: las tres bases se suman y el 15 % se aplica a la suma. 2.000,00 + 2.000,00 +
  # 2.000,00 = 6.000,00 y su 15 % son 900,00, con un tope de 10.000,00 que no muerde.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction
scope Test_W2CM08_Patrimonio_Suma_Tres_Bases:
  definition result.cultural_goods_donations_amount equals $2,000.00
  definition result.conservation_amounts_paid equals $2,000.00
  definition result.cultural_patronage_donations_amount equals $2,000.00
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $900.00
```

## Art. 11 bis.4: el tope del 10 por 100 sobre la suma de las tres bases

```catala
#[test]
declaration scope Test_W2CM08_Patrimonio_Diez_U_Menos:
  # u-0.01: una base liquidable de 99.999,90 deja un tope de 9.999,99, un céntimo por debajo de los
  # 20.000,00 de base donada. El 15 % de 9.999,99 son 1.499,9985, que el redondeo lleva a 1.500,00.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction
scope Test_W2CM08_Patrimonio_Diez_U_Menos:
  definition result.cultural_goods_donations_amount equals $20,000.00
  definition result.conservation_amounts_paid equals $0
  definition result.cultural_patronage_donations_amount equals $0
  definition result.general_taxable_base equals $99,999.90
  definition result.savings_taxable_base equals $0
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CM08_Patrimonio_Diez_U:
  # u: la base liquidable de 100.000,00 deja un tope de 10.000,00 y la base de 20.000,00 lo supera,
  # así que la deducción es el 15 % del tope: 1.500,00.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction
scope Test_W2CM08_Patrimonio_Diez_U:
  definition result.cultural_goods_donations_amount equals $20,000.00
  definition result.conservation_amounts_paid equals $0
  definition result.cultural_patronage_donations_amount equals $0
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CM08_Patrimonio_Diez_U_Mas:
  # u+0.01: un tope de 10.000,01 (base liquidable de 100.000,10) sigue por debajo de la base donada
  # y el 15 % del tope son 1.500,0015, que el redondeo lleva a 1.500,00.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction
scope Test_W2CM08_Patrimonio_Diez_U_Mas:
  definition result.cultural_goods_donations_amount equals $20,000.00
  definition result.conservation_amounts_paid equals $0
  definition result.cultural_patronage_donations_amount equals $0
  definition result.general_taxable_base equals $100,000.10
  definition result.savings_taxable_base equals $0
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CM08_Patrimonio_Diez_Suma_Capada:
  # Art. 11 bis.4: el tope se comprueba sobre la suma, no base a base. Con 10.000,00 en cada uno de
  # los tres apartados la suma es 30.000,00 y el tope de una base liquidable de 100.000,00 la deja
  # en 10.000,00: la deducción es 1.500,00 y no los 4.500,00 de aplicar el 15 % a cada base por
  # separado.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction
scope Test_W2CM08_Patrimonio_Diez_Suma_Capada:
  definition result.cultural_goods_donations_amount equals $10,000.00
  definition result.conservation_amounts_paid equals $10,000.00
  definition result.cultural_patronage_donations_amount equals $10,000.00
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $1,500.00
```

## Art. 11 bis.5: incompatibilidad con el crédito fiscal de la Ley de Mecenazgo Cultural

```catala
#[test]
declaration scope Test_W2CM08_Patrimonio_Credito_Aplicado:
  # Art. 11 bis.5: aplicado y vigente el crédito fiscal de la Ley de Mecenazgo Cultural, la deducción
  # del artículo es cero aunque haya 10.000,00 de base donada y base liquidable bastante.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction
scope Test_W2CM08_Patrimonio_Credito_Aplicado:
  definition result.cultural_goods_donations_amount equals $10,000.00
  definition result.conservation_amounts_paid equals $0
  definition result.cultural_patronage_donations_amount equals $0
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0
  definition result.cultural_patronage_tax_credit_applied equals true
  assertion result.cultural_heritage_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM08_Patrimonio_Credito_Aplicado_Sin_Bases:
  # Las dos ramas de la incompatibilidad en el límite: sin bases y con el crédito aplicado la
  # deducción es cero por las dos razones.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction
scope Test_W2CM08_Patrimonio_Credito_Aplicado_Sin_Bases:
  definition result.cultural_goods_donations_amount equals $0
  definition result.conservation_amounts_paid equals $0
  definition result.cultural_patronage_donations_amount equals $0
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0
  definition result.cultural_patronage_tax_credit_applied equals true
  assertion result.cultural_heritage_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM08_Patrimonio_Credito_No_Aplicado:
  # Sin el crédito aplicado la deducción se concede: 10.000,00 × 15 % = 1.500,00.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction
scope Test_W2CM08_Patrimonio_Credito_No_Aplicado:
  definition result.cultural_goods_donations_amount equals $10,000.00
  definition result.conservation_amounts_paid equals $0
  definition result.cultural_patronage_donations_amount equals $0
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $1,500.00
```

## Art. 11 bis: clase `negative_money`

```catala
#[test]
declaration scope Test_W2CM08_Patrimonio_Base_Negativa_No_Resta:
  # Una base negativa está fuera de dominio del llamador (ADR 003 §4.4) y se suma con su signo, porque
  # el suelo en $0 del ADR 003 §4.1 recae sobre la deducción y no sobre la base: la suma algebraica es
  # −1.000,00 + 2.000,00 + 0,00 = 1.000,00, no excede del tope (10 % × 100.000,00 = 10.000,00) y la
  # deducción es el 15 % de 1.000,00 = 150,00.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction
scope Test_W2CM08_Patrimonio_Base_Negativa_No_Resta:
  definition result.cultural_goods_donations_amount equals -$1,000.00
  definition result.conservation_amounts_paid equals $2,000.00
  definition result.cultural_patronage_donations_amount equals $0
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM08_Patrimonio_Tres_Bases_Negativas:
  # Las tres bases en negativo: suma algebraica −1.750,00, el tope no muerde y el 15 % daría −262,50,
  # de modo que el suelo en $0 de la salida (ADR 003 §4.1) deja la deducción en $0.
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction
scope Test_W2CM08_Patrimonio_Tres_Bases_Negativas:
  definition result.cultural_goods_donations_amount equals -$1,000.00
  definition result.conservation_amounts_paid equals -$500.00
  definition result.cultural_patronage_donations_amount equals -$250.00
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM08_Patrimonio_Base_Liquidable_Negativa:
  # Una base liquidable negativa no genera un tope negativo: el tope se acota en $0 y la deducción
  # queda en cero (ADR 003 §4.1).
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction
scope Test_W2CM08_Patrimonio_Base_Liquidable_Negativa:
  definition result.cultural_goods_donations_amount equals $1,000.00
  definition result.conservation_amounts_paid equals $0
  definition result.cultural_patronage_donations_amount equals $0
  definition result.general_taxable_base equals -$50,000.00
  definition result.savings_taxable_base equals $0
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $0.00
```
