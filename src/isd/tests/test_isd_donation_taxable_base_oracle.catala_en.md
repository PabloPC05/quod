> Using Isd_donation_taxable_base

# Tests (Oracle) — W5-ISD-03 Base imponible de la donación: valor de los bienes, valor de referencia de los inmuebles, cargas y deudas deducibles

Oracle ciego: cada valor esperado de este fichero está deducido a mano del texto legal fijado, sin
ejecutar el módulo y sin haber leído el código del Coder ni sus tests (`AGENTS.md` §2 y §5.2).
Fuente única: `sources/isd_29_1987/2026/BOE-A-1987-28141.md` (BOE-A-1987-28141, commit
`ecc4d995586c21893790b4a1b83594d88cdb9b58`), artículos 9 (líneas 192-210), 12 (256-258), 16
(284-286) y 17 (290-294).

La interfaz que se prueba es la `catala-metadata` recongelada por el ADR 031, con huella
`027afff18bdef58a8b6c9d77e03068f8fd1268cb3156b1cbf9fff4cc76f318be`. Los tres *scopes* del ticket
son `IsdDonationAssetValue`, `IsdDonationDeductibleAmounts` y `IsdDonationTaxableBase`, y todos los
escenarios de este fichero se declaran con el prefijo `Test_W5ISD03_`.

Este fichero aplica dos resoluciones del ADR 031 que cambian esperados y no solo lecturas:
`non_deductible_debt_amount` es **el importe afectado por el párrafo segundo del art. 17** —el de la
deuda garantizada con derechos reales sobre los bienes transmitidos cuando no se ha asumido su pago, y
`$0.00` en los demás casos, incluidos los de deuda sin garantía real (ADR 031 §2.1 y §2.2)—, y ni las
dos minoraciones de los arts. 16 y 17 ni la base del art. 9.1.b) se acotan en `$0`, porque ninguno de
los tres preceptos lo manda y un importe negativo es un dato fuera de dominio del llamador
(ADR 031 §1 y §2.3).

## 0. Texto fijado que se aplica

```text
###### Artículo 9. Base imponible.

1\. Constituye la base imponible del impuesto:

b) En las donaciones y demás transmisiones lucrativas ''inter vivos'' equiparables, el valor neto de los bienes y derechos adquiridos, entendiéndose como tal el valor de los bienes y derechos minorado por las cargas y deudas que fueren deducibles.

2\. A efectos de este impuesto, salvo que resulte de aplicación alguna de las reglas contenidas en los siguientes apartados de este artículo o en los artículos siguientes, se considerará valor de los bienes y derechos su valor de mercado. No obstante, si el valor declarado por los interesados es superior al valor de mercado, esa magnitud se tomará como base imponible.

Se entenderá por valor de mercado el precio más probable por el cual podría venderse, entre partes independientes, un bien libre de cargas.

3\. En el caso de los bienes inmuebles, su valor será el valor de referencia previsto en la normativa reguladora del catastro inmobiliario, a la fecha de devengo del impuesto.

No obstante, si el valor del bien inmueble declarado por los interesados es superior a su valor de referencia, se tomará aquel como base imponible.

Cuando no exista valor de referencia o este no pueda ser certificado por la Dirección General del Catastro, la base imponible, sin perjuicio de la comprobación administrativa, será la mayor de las siguientes magnitudes: el valor declarado por los interesados o el valor de mercado.
```

El art. 9.1.b) manda tomar «el valor neto de los bienes y derechos adquiridos, entendiéndose como tal
el valor de los bienes y derechos minorado por las cargas y deudas que fueren deducibles»: la cadena
que se prueba aquí es valor (arts. 9.2 y 9.3) menos cargas (art. 16) menos deudas (art. 17), sin más
operaciones. El apartado a) es el de las transmisiones «mortis causa» y no se aplica a la donación.

```text
###### Artículo 12. Cargas deducibles.

Del valor de los bienes, únicamente serán deducibles las cargas o gravámenes de naturaleza perpetua, temporal o redimibles que aparezcan directamente establecidos sobre los mismos y disminuyan realmente su capital o valor, como los censos y las pensiones, sin que merezcan tal consideración las cargas que constituyan obligación personal del adquirente ni las que, como las hipotecas y las prendas, no suponen disminución del valor de lo transmitido, sin perjuicio, en su caso, de que las deudas que garanticen puedan ser deducidas si concurren los requisitos establecidos en el artículo siguiente.

###### Artículo 16. Cargas deducibles.

En las donaciones y demás transmisiones lucrativas "inter vivos" equiparables, del valor de los bienes y derechos adquiridos se deducirán las cargas que reúnan los requisitos establecidos en el artículo 12 de esta Ley.

###### Artículo 17. Deudas deducibles.

Del valor de los bienes donados o adquiridos por otro título lucrativo «inter vivos» equiparable, sólo serán deducibles las deudas que estuviesen garantizadas con derechos reales que recaigan sobre los mismos bienes transmitidos, en el caso de que el adquirente haya asumido fehacientemente la obligación de pagar la deuda garantizada.

Si no asumiese fehacientemente esta obligación no será deducible el importe de la deuda, sin perjuicio del derecho del adquirente a la devolución de la porción de la cuota tributaria correspondiente a dicho importe, si acreditase fehacientemente el pago de la deuda por su cuenta dentro del plazo de prescripción del impuesto. Reglamentariamente se regulará la forma de practicar la devolución.
```

## 1. `IsdDonationAssetValue`: la regla del art. 9.2 y las tres ramas del art. 9.3

El art. 9.2 empieza con una cláusula de desplazamiento —«**salvo que resulte de aplicación alguna de
las reglas contenidas en los siguientes apartados de este artículo** o en los artículos siguientes»—,
así que la regla del valor de mercado no convive con la del art. 9.3: cede ante ella. Para un bien
que no es inmueble se aplica el art. 9.2 y para un inmueble se aplica el art. 9.3 entero. Es la única
prelación que este ticket tiene —no hay ningún `label` ni ninguna cadena de `exception` en los
artículos 9, 12, 16 y 17— y se prueba en `Test_W5ISD03_Real_Estate_Reference_200000_Absent`, donde el
valor de mercado (`$500,000.00`) es mayor que el de referencia (`$200,000.00`) y la base sigue siendo
el de referencia.

Las tres ramas del art. 9.3, leídas literalmente:

1. «su valor será el valor de referencia»: si hay valor de referencia certificable, manda él.
2. «si el valor del bien inmueble declarado por los interesados es **superior** a su valor de
   referencia, se tomará aquel»: solo si es estrictamente superior. Igual no lo desplaza.
3. «Cuando no exista valor de referencia o este no pueda ser certificado …, la base imponible … será
   **la mayor** de las siguientes magnitudes: el valor declarado por los interesados o el valor de
   mercado»: un máximo de dos magnitudes, y la ausencia de valor declarado deja el de mercado como
   única magnitud comparable.

Las tres usan la misma noción de «superior» del art. 9.2 («si el valor declarado … es superior al
valor de mercado»), que en este fichero se interpreta como estrictamente mayor: en
`Test_W5ISD03_Asset_Market_250000_Declared_Equal` el declarado iguala al de mercado y la base es la
de mercado, y en `Test_W5ISD03_Asset_Market_250000_Declared_Minus_001` el declarado se queda un
céntimo corto y tampoco desplaza nada. Monotonía: la base nunca baja del valor de mercado declarado
en el art. 9.2 ni del de referencia en el art. 9.3.

### 1.1 Frontera `$0` del art. 9.2 (bienes que no son inmuebles)

| Valor de mercado | Valor declarado | Base imponible esperada | Artículo |
| ---: | ---: | ---: | :--- |
| `$0.00` | ausente | `$0.00` | 9.2, primera frase |
| `$0.00` | `$0.00` | `$0.00` | 9.2, «superior» no se cumple |
| `$0.00` | `$0.01` | `$0.01` | 9.2, segunda frase |
| `$0.01` | ausente | `$0.01` | 9.2, primera frase |
| `$0.01` | `$0.00` | `$0.01` | 9.2, «superior» no se cumple |
| `$0.01` | `$0.01` | `$0.01` | 9.2, igual no desplaza |
| `$0.01` | `$0.02` | `$0.02` | 9.2, segunda frase |

```catala
#[test]
declaration scope Test_W5ISD03_Asset_Market_Zero_Absent_Declared:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Asset_Market_Zero_Absent_Declared:
  definition result.market_value equals $0.00
  definition result.declared_value equals Absent
  definition result.assets_are_real_estate equals false
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $0.00

#[test]
declaration scope Test_W5ISD03_Asset_Market_Zero_Declared_Zero:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Asset_Market_Zero_Declared_Zero:
  definition result.market_value equals $0.00
  definition result.declared_value equals Present content $0.00
  definition result.assets_are_real_estate equals false
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $0.00

#[test]
declaration scope Test_W5ISD03_Asset_Market_Zero_Declared_Plus_001:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Asset_Market_Zero_Declared_Plus_001:
  definition result.market_value equals $0.00
  definition result.declared_value equals Present content $0.01
  definition result.assets_are_real_estate equals false
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $0.01

#[test]
declaration scope Test_W5ISD03_Asset_Market_001_Absent_Declared:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Asset_Market_001_Absent_Declared:
  definition result.market_value equals $0.01
  definition result.declared_value equals Absent
  definition result.assets_are_real_estate equals false
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $0.01

#[test]
declaration scope Test_W5ISD03_Asset_Market_001_Declared_Zero:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Asset_Market_001_Declared_Zero:
  definition result.market_value equals $0.01
  definition result.declared_value equals Present content $0.00
  definition result.assets_are_real_estate equals false
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $0.01

#[test]
declaration scope Test_W5ISD03_Asset_Market_001_Declared_Equal:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Asset_Market_001_Declared_Equal:
  definition result.market_value equals $0.01
  definition result.declared_value equals Present content $0.01
  definition result.assets_are_real_estate equals false
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $0.01

#[test]
declaration scope Test_W5ISD03_Asset_Market_001_Declared_Plus_001:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Asset_Market_001_Declared_Plus_001:
  definition result.market_value equals $0.01
  definition result.declared_value equals Present content $0.02
  definition result.assets_are_real_estate equals false
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $0.02
```

### 1.2 Un valor de mercado con magnitud de donación (`$250,000.00`)

| Valor de mercado | Valor declarado | Base imponible esperada | Artículo |
| ---: | ---: | ---: | :--- |
| `$250,000.00` | ausente | `$250,000.00` | 9.2, primera frase |
| `$250,000.00` | `$249,999.99` | `$250,000.00` | 9.2, no es superior |
| `$250,000.00` | `$250,000.00` | `$250,000.00` | 9.2, igual no desplaza |
| `$250,000.00` | `$250,000.01` | `$250,000.01` | 9.2, segunda frase |

```catala
#[test]
declaration scope Test_W5ISD03_Asset_Market_250000_Absent:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Asset_Market_250000_Absent:
  definition result.market_value equals $250,000.00
  definition result.declared_value equals Absent
  definition result.assets_are_real_estate equals false
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $250,000.00

#[test]
declaration scope Test_W5ISD03_Asset_Market_250000_Declared_Minus_001:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Asset_Market_250000_Declared_Minus_001:
  definition result.market_value equals $250,000.00
  definition result.declared_value equals Present content $249,999.99
  definition result.assets_are_real_estate equals false
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $250,000.00

#[test]
declaration scope Test_W5ISD03_Asset_Market_250000_Declared_Equal:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Asset_Market_250000_Declared_Equal:
  definition result.market_value equals $250,000.00
  definition result.declared_value equals Present content $250,000.00
  definition result.assets_are_real_estate equals false
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $250,000.00

#[test]
declaration scope Test_W5ISD03_Asset_Market_250000_Declared_Plus_001:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Asset_Market_250000_Declared_Plus_001:
  definition result.market_value equals $250,000.00
  definition result.declared_value equals Present content $250,000.01
  definition result.assets_are_real_estate equals false
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $250,000.01
```

### 1.3 Art. 9.3, primera y segunda rama, en su frontera `$0`

Valor de mercado irrelevante (`$500,000.00`): es la rama del art. 9.3 la que decide, no la del 9.2.

| Valor de referencia | Valor declarado | Base imponible esperada | Artículo |
| ---: | ---: | ---: | :--- |
| `$0.00` | ausente | `$0.00` | 9.3, primera frase |
| `$0.00` | `$0.00` | `$0.00` | 9.3, «superior» no se cumple |
| `$0.00` | `$0.01` | `$0.01` | 9.3, párrafo segundo |
| `$0.01` | `$0.00` | `$0.01` | 9.3, «superior» no se cumple |
| `$0.01` | `$0.01` | `$0.01` | 9.3, igual no desplaza |
| `$0.01` | `$0.02` | `$0.02` | 9.3, párrafo segundo |

```catala
#[test]
declaration scope Test_W5ISD03_Real_Estate_Reference_Zero_Absent:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Real_Estate_Reference_Zero_Absent:
  definition result.market_value equals $500,000.00
  definition result.declared_value equals Absent
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Present content $0.00
  assertion result.asset_value = $0.00

#[test]
declaration scope Test_W5ISD03_Real_Estate_Reference_Zero_Declared_Zero:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Real_Estate_Reference_Zero_Declared_Zero:
  definition result.market_value equals $500,000.00
  definition result.declared_value equals Present content $0.00
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Present content $0.00
  assertion result.asset_value = $0.00

#[test]
declaration scope Test_W5ISD03_Real_Estate_Reference_Zero_Declared_Plus_001:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Real_Estate_Reference_Zero_Declared_Plus_001:
  definition result.market_value equals $500,000.00
  definition result.declared_value equals Present content $0.01
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Present content $0.00
  assertion result.asset_value = $0.01

#[test]
declaration scope Test_W5ISD03_Real_Estate_Reference_001_Declared_Zero:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Real_Estate_Reference_001_Declared_Zero:
  definition result.market_value equals $500,000.00
  definition result.declared_value equals Present content $0.00
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Present content $0.01
  assertion result.asset_value = $0.01

#[test]
declaration scope Test_W5ISD03_Real_Estate_Reference_001_Declared_Equal:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Real_Estate_Reference_001_Declared_Equal:
  definition result.market_value equals $500,000.00
  definition result.declared_value equals Present content $0.01
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Present content $0.01
  assertion result.asset_value = $0.01

#[test]
declaration scope Test_W5ISD03_Real_Estate_Reference_001_Declared_Plus_001:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Real_Estate_Reference_001_Declared_Plus_001:
  definition result.market_value equals $500,000.00
  definition result.declared_value equals Present content $0.02
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Present content $0.01
  assertion result.asset_value = $0.02
```

### 1.4 La prelación del art. 9.2 sobre el 9.3, con `$200,000.00` de valor de referencia

El valor de mercado (`$500,000.00`) es mayor que el de referencia (`$200,000.00`). Si el modelo
tomara el mayor de los dos —que es la regla del **tercer** párrafo del art. 9.3, no la del primero—
devolvería `$500,000.00`; el texto fijado manda el de referencia.

| Valor de referencia | Declarado | Base esperada | Artículo |
| ---: | ---: | ---: | :--- |
| `$200,000.00` | ausente | `$200,000.00` | 9.3, primera frase |
| `$200,000.00` | `$199,999.99` | `$200,000.00` | 9.3, no es superior |
| `$200,000.00` | `$200,000.00` | `$200,000.00` | 9.3, igual no desplaza |
| `$200,000.00` | `$200,000.01` | `$200,000.01` | 9.3, párrafo segundo |

```catala
#[test]
declaration scope Test_W5ISD03_Real_Estate_Reference_200000_Absent:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Real_Estate_Reference_200000_Absent:
  definition result.market_value equals $500,000.00
  definition result.declared_value equals Absent
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Present content $200,000.00
  assertion result.asset_value = $200,000.00

#[test]
declaration scope Test_W5ISD03_Real_Estate_Reference_200000_Declared_Minus_001:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Real_Estate_Reference_200000_Declared_Minus_001:
  definition result.market_value equals $500,000.00
  definition result.declared_value equals Present content $199,999.99
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Present content $200,000.00
  assertion result.asset_value = $200,000.00

#[test]
declaration scope Test_W5ISD03_Real_Estate_Reference_200000_Declared_Equal:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Real_Estate_Reference_200000_Declared_Equal:
  definition result.market_value equals $500,000.00
  definition result.declared_value equals Present content $200,000.00
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Present content $200,000.00
  assertion result.asset_value = $200,000.00

#[test]
declaration scope Test_W5ISD03_Real_Estate_Reference_200000_Declared_Plus_001:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Real_Estate_Reference_200000_Declared_Plus_001:
  definition result.market_value equals $500,000.00
  definition result.declared_value equals Present content $200,000.01
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Present content $200,000.00
  assertion result.asset_value = $200,000.01
```

### 1.5 Art. 9.3, tercera rama: la mayor de las dos magnitudes

`cadastral_reference_value` ausente es el caso de «no exista valor de referencia o este no pueda ser
certificado»; entonces la base es `max(declarado, mercado)`. Si no hay valor declarado, la única
magnitud comparable es el de mercado y el máximo es él.

| Valor de mercado | Valor declarado | Base imponible esperada | Cálculo |
| ---: | ---: | ---: | :--- |
| `$0.00` | ausente | `$0.00` | única magnitud |
| `$0.00` | `$0.00` | `$0.00` | `max(0, 0)` |
| `$0.00` | `$0.01` | `$0.01` | `max(0.01, 0)` |
| `$0.01` | `$0.00` | `$0.01` | `max(0, 0.01)` |
| `$0.01` | `$0.01` | `$0.01` | `max(0.01, 0.01)` |
| `$0.01` | `$0.02` | `$0.02` | `max(0.02, 0.01)` |
| `$300,000.00` | ausente | `$300,000.00` | única magnitud |
| `$300,000.00` | `$250,000.00` | `$300,000.00` | `max(250000, 300000)` |
| `$300,000.00` | `$300,000.00` | `$300,000.00` | `max(300000, 300000)` |
| `$300,000.00` | `$300,000.01` | `$300,000.01` | `max(300000.01, 300000)` |

```catala
#[test]
declaration scope Test_W5ISD03_No_Reference_Market_Zero_Absent:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_No_Reference_Market_Zero_Absent:
  definition result.market_value equals $0.00
  definition result.declared_value equals Absent
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $0.00

#[test]
declaration scope Test_W5ISD03_No_Reference_Market_Zero_Declared_Zero:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_No_Reference_Market_Zero_Declared_Zero:
  definition result.market_value equals $0.00
  definition result.declared_value equals Present content $0.00
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $0.00

#[test]
declaration scope Test_W5ISD03_No_Reference_Market_Zero_Declared_Plus_001:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_No_Reference_Market_Zero_Declared_Plus_001:
  definition result.market_value equals $0.00
  definition result.declared_value equals Present content $0.01
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $0.01

#[test]
declaration scope Test_W5ISD03_No_Reference_Market_001_Declared_Zero:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_No_Reference_Market_001_Declared_Zero:
  definition result.market_value equals $0.01
  definition result.declared_value equals Present content $0.00
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $0.01

#[test]
declaration scope Test_W5ISD03_No_Reference_Market_001_Declared_Equal:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_No_Reference_Market_001_Declared_Equal:
  definition result.market_value equals $0.01
  definition result.declared_value equals Present content $0.01
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $0.01

#[test]
declaration scope Test_W5ISD03_No_Reference_Market_001_Declared_Plus_001:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_No_Reference_Market_001_Declared_Plus_001:
  definition result.market_value equals $0.01
  definition result.declared_value equals Present content $0.02
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $0.02

#[test]
declaration scope Test_W5ISD03_No_Reference_Market_Only_Magnitude:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_No_Reference_Market_Only_Magnitude:
  definition result.market_value equals $300,000.00
  definition result.declared_value equals Absent
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $300,000.00

#[test]
declaration scope Test_W5ISD03_No_Reference_Market_Greater_Than_Declared:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_No_Reference_Market_Greater_Than_Declared:
  definition result.market_value equals $300,000.00
  definition result.declared_value equals Present content $250,000.00
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $300,000.00

#[test]
declaration scope Test_W5ISD03_No_Reference_Declared_Equal_Market:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_No_Reference_Declared_Equal_Market:
  definition result.market_value equals $300,000.00
  definition result.declared_value equals Present content $300,000.00
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $300,000.00

#[test]
declaration scope Test_W5ISD03_No_Reference_Declared_Greater_Than_Market:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_No_Reference_Declared_Greater_Than_Market:
  definition result.market_value equals $300,000.00
  definition result.declared_value equals Present content $300,000.01
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $300,000.01
```

### 1.6 Clase `negative_money`: un valor declarado negativo nunca supera al de mercado

Art. 9.2: «si el valor declarado por los interesados es **superior** al valor de mercado». Un importe
negativo no es superior a ningún valor de mercado positivo, así que la base se queda en el valor de
mercado (o en el de referencia, en la rama del art. 9.3) y la regla del máximo del párrafo tercero del
art. 9.3 tampoco la elige. El importe negativo es un error del llamador (ADR 003 §4.4): el scope no
tiene que sanearlo, pero sí tiene que no dejar que rebaje la base.

| Valor de mercado | Valor de referencia | Declarado | Base esperada | Artículo |
| ---: | ---: | ---: | ---: | :--- |
| `$100,000.00` | — (no inmueble) | `-$1,000.00` | `$100,000.00` | 9.2 |
| — (no inmueble) | `$150,000.00` | `-$0.01` | `$150,000.00` | 9.3, primera frase |
| `$150,000.00` | ausente | `-$25,000.00` | `$150,000.00` | 9.3, párrafo tercero |

```catala
#[test]
declaration scope Test_W5ISD03_Negative_Declared_Market_Rule:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Negative_Declared_Market_Rule:
  definition result.market_value equals $100,000.00
  definition result.declared_value equals Present content -$1,000.00
  definition result.assets_are_real_estate equals false
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $100,000.00

#[test]
declaration scope Test_W5ISD03_Negative_Declared_Reference_Rule:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Negative_Declared_Reference_Rule:
  definition result.market_value equals $0.00
  definition result.declared_value equals Present content -$0.01
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Present content $150,000.00
  assertion result.asset_value = $150,000.00

#[test]
declaration scope Test_W5ISD03_Negative_Declared_No_Reference:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_W5ISD03_Negative_Declared_No_Reference:
  definition result.market_value equals $150,000.00
  definition result.declared_value equals Present content -$25,000.00
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $150,000.00
```

## 2. `IsdDonationDeductibleAmounts`: cargas del art. 16 y deudas del art. 17

El art. 16 condiciona la deducción de la carga a que «reúnan los requisitos establecidos en el
artículo 12», y el art. 12 deja fuera las que «constituyan obligación personal del adquirente» y las
que «como las hipotecas y las prendas, no suponen disminución del valor de lo transmitido». Ese juicio
entra como booleano del llamador: si es falso, la carga no se deduce en ninguna cuantía, ni siquiera
parcialmente, porque el art. 16 no prorratea. Por eso la carga no deducible **no** se publica como
importe: el único importe que la spec expone es el de la deuda del art. 17.

El art. 17 exige **dos** condiciones a la vez para deducir la deuda —«sólo serán deducibles las deudas
que estuviesen garantizadas con derechos reales que recaigan sobre los mismos bienes transmitidos, **en
el caso de que** el adquirente haya asumido fehacientemente la obligación de pagar la deuda
garantizada»—, así que basta que falle una para que la deuda no sea deducible.

El párrafo segundo regula **una sola** de las dos: «**Si no asumiese fehacientemente esta
obligación** no será deducible el importe de la deuda, sin perjuicio del derecho del adquirente a la
devolución de la porción de la cuota tributaria correspondiente a dicho importe». «Esta obligación» es
la que el párrafo primero nombra al final —«la obligación de pagar la deuda **garantizada**»—, de modo
que la hipótesis del segundo párrafo exige que la deuda esté garantizada con derechos reales sobre los
mismos bienes transmitidos y que el adquirente no la haya asumido. Fuera de ese supuesto no hay «deuda
garantizada» cuya obligación se pueda incumplir y el derecho de devolución no nace: si la deuda no está
garantizada no se deduce nunca, pero tampoco queda afectada por el párrafo segundo (ADR 031 §2.1).

Por eso `non_deductible_debt_amount` es el **importe afectado** y no «el importe no deducible»: vale el
importe de la deuda en el único caso de deuda garantizada y no asumida, y `$0.00` en todos los demás,
incluidos los dos de deuda sin derecho real. De ahí no se sigue ninguna identidad entre
`deductible_debts` y `non_deductible_debt_amount`: el art. 17 no reparte la deuda en una parte
deducible y otra afectada, condiciona la deducción y abre la devolución en un supuesto concreto
(ADR 031 §2.2), así que ningún esperado de este fichero se obtiene de una suma de salidas.

### 2.1 Frontera `$0` de los tres importes

```catala
#[test]
declaration scope Test_W5ISD03_Deductible_Zero_Amounts:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_W5ISD03_Deductible_Zero_Amounts:
  definition result.charges_amount equals $0.00
  definition result.charges_meet_article_12_requirements equals true
  definition result.debts_amount equals $0.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals true
  definition result.donee_feasibly_assumed_debt_payment equals true
  assertion result.deductible_charges = $0.00
  assertion result.deductible_debts = $0.00
  assertion result.non_deductible_debt_amount = $0.00

#[test]
declaration scope Test_W5ISD03_Deductible_Charges_001_And_Debts_001:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_W5ISD03_Deductible_Charges_001_And_Debts_001:
  definition result.charges_amount equals $0.01
  definition result.charges_meet_article_12_requirements equals true
  definition result.debts_amount equals $0.01
  definition result.debts_secured_by_real_rights_on_donated_assets equals true
  definition result.donee_feasibly_assumed_debt_payment equals true
  assertion result.deductible_charges = $0.01
  assertion result.deductible_debts = $0.01
  assertion result.non_deductible_debt_amount = $0.00
```

### 2.2 Cargas del art. 16 con y sin los requisitos del art. 12

| Carga | Requisitos del art. 12 | Carga deducible esperada | Artículo |
| ---: | :---: | ---: | :--- |
| `$0.01` | no | `$0.00` | 16 |
| `$1,000.00` | no | `$0.00` | 16 y 12 |
| `$1,000.00` | sí | `$1,000.00` | 16 y 12 |

```catala
#[test]
declaration scope Test_W5ISD03_Charges_001_Requirement_Not_Met:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_W5ISD03_Charges_001_Requirement_Not_Met:
  definition result.charges_amount equals $0.01
  definition result.charges_meet_article_12_requirements equals false
  definition result.debts_amount equals $0.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals true
  definition result.donee_feasibly_assumed_debt_payment equals true
  assertion result.deductible_charges = $0.00
  assertion result.deductible_debts = $0.00
  assertion result.non_deductible_debt_amount = $0.00

#[test]
declaration scope Test_W5ISD03_Charges_Without_Article_12_Requirements:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_W5ISD03_Charges_Without_Article_12_Requirements:
  definition result.charges_amount equals $1,000.00
  definition result.charges_meet_article_12_requirements equals false
  definition result.debts_amount equals $0.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals true
  definition result.donee_feasibly_assumed_debt_payment equals true
  assertion result.deductible_charges = $0.00
  assertion result.deductible_debts = $0.00
  assertion result.non_deductible_debt_amount = $0.00

#[test]
declaration scope Test_W5ISD03_Charges_With_Article_12_Requirements:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_W5ISD03_Charges_With_Article_12_Requirements:
  definition result.charges_amount equals $1,000.00
  definition result.charges_meet_article_12_requirements equals true
  definition result.debts_amount equals $0.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals true
  definition result.donee_feasibly_assumed_debt_payment equals true
  assertion result.deductible_charges = $1,000.00
  assertion result.deductible_debts = $0.00
  assertion result.non_deductible_debt_amount = $0.00
```

### 2.3 Deudas del art. 17: las dos condiciones y el importe afectado

| Deuda | Garantizada con derecho real | Asumida fehacientemente | Deducción | Importe afectado | Artículo |
| ---: | :---: | :---: | ---: | ---: | :--- |
| `$5,000.00` | sí | sí | `$5,000.00` | `$0.00` | 17, párrafo primero |
| `$5,000.00` | sí | no | `$0.00` | `$5,000.00` | 17, párrafo segundo |
| `$5,000.00` | no | sí | `$0.00` | `$0.00` | 17, párrafo primero: falta la garantía |
| `$5,000.00` | no | no | `$0.00` | `$0.00` | 17, párrafo primero: el segundo no alcanza |
| `$0.01` | sí | no | `$0.00` | `$0.01` | 17, párrafo segundo |

```catala
#[test]
declaration scope Test_W5ISD03_Debts_Secured_And_Assumed:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_W5ISD03_Debts_Secured_And_Assumed:
  definition result.charges_amount equals $0.00
  definition result.charges_meet_article_12_requirements equals true
  definition result.debts_amount equals $5,000.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals true
  definition result.donee_feasibly_assumed_debt_payment equals true
  assertion result.deductible_charges = $0.00
  assertion result.deductible_debts = $5,000.00
  assertion result.non_deductible_debt_amount = $0.00

#[test]
declaration scope Test_W5ISD03_Debts_Not_Assumed_Gives_Refund_Right:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_W5ISD03_Debts_Not_Assumed_Gives_Refund_Right:
  definition result.charges_amount equals $0.00
  definition result.charges_meet_article_12_requirements equals true
  definition result.debts_amount equals $5,000.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals true
  definition result.donee_feasibly_assumed_debt_payment equals false
  assertion result.deductible_charges = $0.00
  assertion result.deductible_debts = $0.00
  assertion result.non_deductible_debt_amount = $5,000.00

#[test]
declaration scope Test_W5ISD03_Debts_Not_Secured_Not_Deductible:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_W5ISD03_Debts_Not_Secured_Not_Deductible:
  definition result.charges_amount equals $0.00
  definition result.charges_meet_article_12_requirements equals true
  definition result.debts_amount equals $5,000.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals false
  definition result.donee_feasibly_assumed_debt_payment equals true
  assertion result.deductible_charges = $0.00
  assertion result.deductible_debts = $0.00
  assertion result.non_deductible_debt_amount = $0.00

#[test]
declaration scope Test_W5ISD03_Debts_Neither_Secured_Nor_Assumed:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_W5ISD03_Debts_Neither_Secured_Nor_Assumed:
  definition result.charges_amount equals $0.00
  definition result.charges_meet_article_12_requirements equals true
  definition result.debts_amount equals $5,000.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals false
  definition result.donee_feasibly_assumed_debt_payment equals false
  assertion result.deductible_charges = $0.00
  assertion result.deductible_debts = $0.00
  assertion result.non_deductible_debt_amount = $0.00

#[test]
declaration scope Test_W5ISD03_Debts_001_Not_Assumed:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_W5ISD03_Debts_001_Not_Assumed:
  definition result.charges_amount equals $0.00
  definition result.charges_meet_article_12_requirements equals true
  definition result.debts_amount equals $0.01
  definition result.debts_secured_by_real_rights_on_donated_assets equals true
  definition result.donee_feasibly_assumed_debt_payment equals false
  assertion result.deductible_charges = $0.00
  assertion result.deductible_debts = $0.00
  assertion result.non_deductible_debt_amount = $0.01
```

### 2.4 Los dos preceptos a la vez, y la clase `negative_money`

La carga con requisitos del art. 12 se deduce aunque la deuda no; el importe afectado del art. 17 no
se mezcla con las cargas. Un importe de carga negativo es un error del llamador: si además no reúne
los requisitos del art. 12, no se deduce en ninguna cuantía y la respuesta es `$0.00` sea cual sea su
signo.

Si los requisitos del art. 12 **sí** se cumplen, el art. 16 no deja margen: «del valor de los bienes
y derechos adquiridos se deducirán las cargas que reúnan los requisitos» y el precepto no acota el
resultado en `$0` ni en ninguna otra cifra. Una carga de `-$1,000.00` se deduce como `-$1,000.00` y
no como `$0.00`, igual que una deuda deducible negativa se deduce negativa: el signo lo pone el
llamador y el scope no lo corrige (ADR 003 §4.4 y ADR 031 §1 y §2.3). El mismo razonamiento alcanza al
importe afectado del art. 17, que es «el importe de la deuda» y no un importe saneado.

| Carga | Requisitos del art. 12 | Carga deducible esperada | Artículo |
| ---: | :---: | ---: | :--- |
| `-$1,000.00` | no | `$0.00` | 16 y 12 |
| `-$1,000.00` | sí | `-$1,000.00` | 16 |
| `$1,000.00` | sí | `$1,000.00` | 16 |

| Deuda | Garantía real | Asumida | Deuda deducible esperada | Importe afectado esperado | Artículo |
| ---: | :---: | :---: | ---: | ---: | :--- |
| `-$2,000.00` | sí | sí | `-$2,000.00` | `$0.00` | 17, párrafo primero |
| `-$5,000.00` | sí | no | `$0.00` | `-$5,000.00` | 17, párrafo segundo |

```catala
#[test]
declaration scope Test_W5ISD03_Mixed_Charges_Deductible_Debts_Not:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_W5ISD03_Mixed_Charges_Deductible_Debts_Not:
  definition result.charges_amount equals $10,000.00
  definition result.charges_meet_article_12_requirements equals true
  definition result.debts_amount equals $5,000.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals true
  definition result.donee_feasibly_assumed_debt_payment equals false
  assertion result.deductible_charges = $10,000.00
  assertion result.deductible_debts = $0.00
  assertion result.non_deductible_debt_amount = $5,000.00

#[test]
declaration scope Test_W5ISD03_Negative_Charges_Without_Requirements:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_W5ISD03_Negative_Charges_Without_Requirements:
  definition result.charges_amount equals -$1,000.00
  definition result.charges_meet_article_12_requirements equals false
  definition result.debts_amount equals $0.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals true
  definition result.donee_feasibly_assumed_debt_payment equals true
  assertion result.deductible_charges = $0.00
  assertion result.deductible_debts = $0.00
  assertion result.non_deductible_debt_amount = $0.00

#[test]
declaration scope Test_W5ISD03_Negative_Charges_With_Requirements:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_W5ISD03_Negative_Charges_With_Requirements:
  definition result.charges_amount equals -$1,000.00
  definition result.charges_meet_article_12_requirements equals true
  definition result.debts_amount equals $0.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals true
  definition result.donee_feasibly_assumed_debt_payment equals true
  assertion result.deductible_charges = -$1,000.00
  assertion result.deductible_debts = $0.00
  assertion result.non_deductible_debt_amount = $0.00

#[test]
declaration scope Test_W5ISD03_Negative_Debts_Secured_And_Assumed:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_W5ISD03_Negative_Debts_Secured_And_Assumed:
  definition result.charges_amount equals $0.00
  definition result.charges_meet_article_12_requirements equals true
  definition result.debts_amount equals -$2,000.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals true
  definition result.donee_feasibly_assumed_debt_payment equals true
  assertion result.deductible_charges = $0.00
  assertion result.deductible_debts = -$2,000.00
  assertion result.non_deductible_debt_amount = $0.00

#[test]
declaration scope Test_W5ISD03_Negative_Debts_Secured_Not_Assumed:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_W5ISD03_Negative_Debts_Secured_Not_Assumed:
  definition result.charges_amount equals $0.00
  definition result.charges_meet_article_12_requirements equals true
  definition result.debts_amount equals -$5,000.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals true
  definition result.donee_feasibly_assumed_debt_payment equals false
  assertion result.deductible_charges = $0.00
  assertion result.deductible_debts = $0.00
  assertion result.non_deductible_debt_amount = -$5,000.00
```

## 3. `IsdDonationTaxableBase`: «minorado por las cargas y deudas que fueren deducibles»

Art. 9.1.b): «el valor neto de los bienes y derechos adquiridos, entendiéndose como tal el valor de
los bienes y derechos minorado por las cargas y deudas que fueren deducibles». Es una resta de dos
pasos sobre magnitudes que ya vienen cuantificadas: ningún producto y ninguna división, así que no hay
cadena que arrastrar en `decimal` ni redondeo que aplicar (ADR 003 §3.c.2 y §3.d).

El precepto **no** pone suelo en `$0`: ordena una minoración y no dice que la base no pueda resultar
negativa. Acotarla donde la ley no lo manda ocultaría que las cargas y deudas superan el valor del
bien, que es un error del llamador y no una base imponible de cero (ADR 003 §4.1 y §4.4, ADR 031 §1).
Los casos `Test_W5ISD03_Base_Charges_Exceed_Asset_By_001`, `Test_W5ISD03_Base_Charges_One_Cent_Above_Asset`,
`Test_W5ISD03_Base_Negative_Charges_And_Debts` y `Test_W5ISD03_Base_Debts_Exceed_Asset` fijan esa
lectura con la base en negativo.

La otra cara de la misma regla: si la minoración entra en negativo, la base **sube** por encima del
valor de los bienes, porque restar un importe negativo es sumarlo. El art. 9.1.b) no distingue el signo
del sumando y el scope no puede corregirlo sin una cita que no existe (ADR 031 §1 y §2.3).

### 3.1 Frontera `$0` y la base en negativo

| Valor de los bienes | Cargas deducibles | Deudas deducibles | Base esperada | Cálculo |
| ---: | ---: | ---: | ---: | :--- |
| `$0.00` | `$0.00` | `$0.00` | `$0.00` | `0 - 0 - 0` |
| `$0.01` | `$0.00` | `$0.00` | `$0.01` | `0.01 - 0 - 0` |
| `$0.00` | `$0.01` | `$0.00` | `-$0.01` | `0 - 0.01` |
| `$0.01` | `$0.01` | `$0.00` | `$0.00` | `0.01 - 0.01` |
| `$100,000.00` | `$100,000.00` | `$0.00` | `$0.00` | `100000 - 100000` |
| `$100,000.00` | `$99,999.99` | `$0.00` | `$0.01` | `100000 - 99999.99` |
| `$100,000.00` | `$100,000.01` | `$0.00` | `-$0.01` | `100000 - 100000.01` |
| `$0.01` | `$0.00` | `$0.02` | `-$0.01` | `0.01 - 0.02` |
| `$100,000.00` | `-$10,000.00` | `$0.00` | `$110,000.00` | `100000 - (-10000)` |
| `$100,000.00` | `$0.00` | `-$2,000.00` | `$102,000.00` | `100000 - (-2000)` |

```catala
#[test]
declaration scope Test_W5ISD03_Base_Zero:
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_W5ISD03_Base_Zero:
  definition result.asset_value equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  assertion result.taxable_base = $0.00

#[test]
declaration scope Test_W5ISD03_Base_001:
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_W5ISD03_Base_001:
  definition result.asset_value equals $0.01
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  assertion result.taxable_base = $0.01

#[test]
declaration scope Test_W5ISD03_Base_Charges_Exceed_Asset_By_001:
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_W5ISD03_Base_Charges_Exceed_Asset_By_001:
  definition result.asset_value equals $0.00
  definition result.deductible_charges equals $0.01
  definition result.deductible_debts equals $0.00
  assertion result.taxable_base = -$0.01

#[test]
declaration scope Test_W5ISD03_Base_Charges_Equal_Asset_One_Cent:
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_W5ISD03_Base_Charges_Equal_Asset_One_Cent:
  definition result.asset_value equals $0.01
  definition result.deductible_charges equals $0.01
  definition result.deductible_debts equals $0.00
  assertion result.taxable_base = $0.00

#[test]
declaration scope Test_W5ISD03_Base_Charges_Equal_Asset:
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_W5ISD03_Base_Charges_Equal_Asset:
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $100,000.00
  definition result.deductible_debts equals $0.00
  assertion result.taxable_base = $0.00

#[test]
declaration scope Test_W5ISD03_Base_Charges_One_Cent_Below_Asset:
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_W5ISD03_Base_Charges_One_Cent_Below_Asset:
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $99,999.99
  definition result.deductible_debts equals $0.00
  assertion result.taxable_base = $0.01

#[test]
declaration scope Test_W5ISD03_Base_Charges_One_Cent_Above_Asset:
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_W5ISD03_Base_Charges_One_Cent_Above_Asset:
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $100,000.01
  definition result.deductible_debts equals $0.00
  assertion result.taxable_base = -$0.01

#[test]
declaration scope Test_W5ISD03_Base_Debts_Exceed_Asset:
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_W5ISD03_Base_Debts_Exceed_Asset:
  definition result.asset_value equals $0.01
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.02
  assertion result.taxable_base = -$0.01

#[test]
declaration scope Test_W5ISD03_Base_Negative_Charges_Raise_Base:
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_W5ISD03_Base_Negative_Charges_Raise_Base:
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals -$10,000.00
  definition result.deductible_debts equals $0.00
  assertion result.taxable_base = $110,000.00

#[test]
declaration scope Test_W5ISD03_Base_Negative_Debts_Raise_Base:
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_W5ISD03_Base_Negative_Debts_Raise_Base:
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals -$2,000.00
  assertion result.taxable_base = $102,000.00
```

### 3.2 La cadena completa del art. 9.1.b) con magnitudes de donación

| Valor de los bienes | Cargas | Deudas | Base esperada | Cálculo |
| ---: | ---: | ---: | ---: | :--- |
| `$150,000.00` | `$0.00` | `$0.00` | `$150,000.00` | sin minoración |
| `$200,000.00` | `$10,000.00` | `$5,000.00` | `$185,000.00` | `200000 - 10000 - 5000` |
| `$100,000.00` | `$80,000.00` | `$30,000.00` | `-$10,000.00` | `100000 - 80000 - 30000` |
| `$200,000.00` | `-$5,000.00` | `$0.00` | `$205,000.00` | `200000 - (-5000)` |
| `-$0.01` | `$0.00` | `$0.00` | `-$0.01` | valor negativo del llamador |

```catala
#[test]
declaration scope Test_W5ISD03_Base_Without_Deductions:
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_W5ISD03_Base_Without_Deductions:
  definition result.asset_value equals $150,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  assertion result.taxable_base = $150,000.00

#[test]
declaration scope Test_W5ISD03_Base_With_Charges_And_Debts:
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_W5ISD03_Base_With_Charges_And_Debts:
  definition result.asset_value equals $200,000.00
  definition result.deductible_charges equals $10,000.00
  definition result.deductible_debts equals $5,000.00
  assertion result.taxable_base = $185,000.00

#[test]
declaration scope Test_W5ISD03_Base_Negative_Charges_And_Debts:
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_W5ISD03_Base_Negative_Charges_And_Debts:
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $80,000.00
  definition result.deductible_debts equals $30,000.00
  assertion result.taxable_base = -$10,000.00

#[test]
declaration scope Test_W5ISD03_Base_Negative_Asset_Value:
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_W5ISD03_Base_Negative_Asset_Value:
  definition result.asset_value equals -$0.01
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  assertion result.taxable_base = -$0.01
```

## 4. La cadena de los tres scopes, de la valoración a la base imponible

Los tres *scopes* encadenan en el orden del texto: art. 9.2 y 9.3 fijan el valor, los arts. 16 y 17
las deducciones y el art. 9.1.b) resta las dos. Los cinco casos dan la base al céntimo sin ningún
redondeo intermedio; el tercero deja la base en negativo, el cuarto es el de la deuda sin derecho real
—`$0.00` deducible y `$0.00` de importe afectado, que es la corrección del ADR 031 §2.1— y el quinto
sube la base por encima del valor porque la carga deducible es negativa.

```catala
#[test]
declaration scope Test_W5ISD03_Chain_Market_Donation_With_Deductibles:
  output asset scope Isd_donation_taxable_base.IsdDonationAssetValue
  output amounts scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_W5ISD03_Chain_Market_Donation_With_Deductibles:
  definition asset.market_value equals $100,000.00
  definition asset.declared_value equals Absent
  definition asset.assets_are_real_estate equals false
  definition asset.cadastral_reference_value equals Absent
  definition amounts.charges_amount equals $10,000.00
  definition amounts.charges_meet_article_12_requirements equals true
  definition amounts.debts_amount equals $5,000.00
  definition amounts.debts_secured_by_real_rights_on_donated_assets equals true
  definition amounts.donee_feasibly_assumed_debt_payment equals true
  definition result.asset_value equals asset.asset_value
  definition result.deductible_charges equals amounts.deductible_charges
  definition result.deductible_debts equals amounts.deductible_debts
  assertion result.taxable_base = $85,000.00

#[test]
declaration scope Test_W5ISD03_Chain_Real_Estate_Reference_No_Deductibles:
  output asset scope Isd_donation_taxable_base.IsdDonationAssetValue
  output amounts scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_W5ISD03_Chain_Real_Estate_Reference_No_Deductibles:
  definition asset.market_value equals $500,000.00
  definition asset.declared_value equals Absent
  definition asset.assets_are_real_estate equals true
  definition asset.cadastral_reference_value equals Present content $200,000.00
  definition amounts.charges_amount equals $10,000.00
  definition amounts.charges_meet_article_12_requirements equals false
  definition amounts.debts_amount equals $20,000.00
  definition amounts.debts_secured_by_real_rights_on_donated_assets equals true
  definition amounts.donee_feasibly_assumed_debt_payment equals false
  definition result.asset_value equals asset.asset_value
  definition result.deductible_charges equals amounts.deductible_charges
  definition result.deductible_debts equals amounts.deductible_debts
  assertion asset.asset_value = $200,000.00
  assertion amounts.non_deductible_debt_amount = $20,000.00
  assertion result.taxable_base = $200,000.00

#[test]
declaration scope Test_W5ISD03_Chain_No_Reference_Negative_Base:
  output asset scope Isd_donation_taxable_base.IsdDonationAssetValue
  output amounts scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_W5ISD03_Chain_No_Reference_Negative_Base:
  definition asset.market_value equals $100,000.00
  definition asset.declared_value equals Present content $50,000.00
  definition asset.assets_are_real_estate equals true
  definition asset.cadastral_reference_value equals Absent
  definition amounts.charges_amount equals $60,000.00
  definition amounts.charges_meet_article_12_requirements equals true
  definition amounts.debts_amount equals $50,000.00
  definition amounts.debts_secured_by_real_rights_on_donated_assets equals true
  definition amounts.donee_feasibly_assumed_debt_payment equals true
  definition result.asset_value equals asset.asset_value
  definition result.deductible_charges equals amounts.deductible_charges
  definition result.deductible_debts equals amounts.deductible_debts
  assertion asset.asset_value = $100,000.00
  assertion result.taxable_base = -$10,000.00

#[test]
declaration scope Test_W5ISD03_Chain_Not_Secured_No_Affected_Amount:
  output asset scope Isd_donation_taxable_base.IsdDonationAssetValue
  output amounts scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_W5ISD03_Chain_Not_Secured_No_Affected_Amount:
  definition asset.market_value equals $120,000.00
  definition asset.declared_value equals Absent
  definition asset.assets_are_real_estate equals false
  definition asset.cadastral_reference_value equals Absent
  definition amounts.charges_amount equals $20,000.00
  definition amounts.charges_meet_article_12_requirements equals true
  definition amounts.debts_amount equals $30,000.00
  definition amounts.debts_secured_by_real_rights_on_donated_assets equals false
  definition amounts.donee_feasibly_assumed_debt_payment equals false
  definition result.asset_value equals asset.asset_value
  definition result.deductible_charges equals amounts.deductible_charges
  definition result.deductible_debts equals amounts.deductible_debts
  assertion amounts.deductible_debts = $0.00
  assertion amounts.non_deductible_debt_amount = $0.00
  assertion result.taxable_base = $100,000.00

#[test]
declaration scope Test_W5ISD03_Chain_Negative_Charge_Raises_Base:
  output asset scope Isd_donation_taxable_base.IsdDonationAssetValue
  output amounts scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_W5ISD03_Chain_Negative_Charge_Raises_Base:
  definition asset.market_value equals $200,000.00
  definition asset.declared_value equals Absent
  definition asset.assets_are_real_estate equals false
  definition asset.cadastral_reference_value equals Absent
  definition amounts.charges_amount equals -$5,000.00
  definition amounts.charges_meet_article_12_requirements equals true
  definition amounts.debts_amount equals $0.00
  definition amounts.debts_secured_by_real_rights_on_donated_assets equals true
  definition amounts.donee_feasibly_assumed_debt_payment equals true
  definition result.asset_value equals asset.asset_value
  definition result.deductible_charges equals amounts.deductible_charges
  definition result.deductible_debts equals amounts.deductible_debts
  assertion amounts.deductible_charges = -$5,000.00
  assertion result.taxable_base = $205,000.00
```

## 5. Lo que este ticket no tiene

- **Escala y cuota íntegra.** Los artículos 9, 12, 16 y 17 no traen tabla de tramos: la base imponible
  se detiene aquí y la tarifa la pone otro ticket. No hay, por tanto, límites de tramo ni columna
  «cuota íntegra» que contrastar en este fichero.
- **Excepciones y `label`.** Ninguno de los cuatro artículos usa excepciones legales encadenadas: sus
  reglas son condicionales completos. La única prelación del texto es la cláusula «salvo que resulte de
  aplicación alguna de las reglas contenidas en los siguientes apartados» del art. 9.2, que se prueba
  en `Test_W5ISD03_Real_Estate_Reference_200000_Absent`, y la de los dos párrafos del art. 9.3, que se
  prueba en toda la sección 1.5.
- **Umbral en años o porcentajes.** No hay edades ni tipos en estos preceptos; el único umbral del
  backlog es `$0`, cubierto en las secciones 1.1, 1.3, 1.5, 2.1 y 3.1 en `$0.00` y `$0.01`.
- **Divisores.** El ticket declara `zero_divisor_fields` vacío y, en efecto, ninguno de los tres scopes
  divide: no hay cociente que blindar.
