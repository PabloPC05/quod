> Using Iva_base_special_rules

# Tests (Oracle) — W4-IVA-02 Base imponible: reglas especiales de la contraprestación no dineraria, el precio único, el autoconsumo, la vinculación, las comisiones, el oro y la divisa (art. 79)

Oracle ciego del ticket `W4-IVA-02` (art. 79 de la Ley 37/1992, del Impuesto sobre el Valor
Añadido). Los valores esperados de este fichero están deducidos **a mano** del texto fijado, con la
aritmética escrita junto a cada caso, y no proceden de ninguna ejecución del módulo (`AGENTS.md`
§5.2): no se ha abierto ni el módulo `src/iva/2026/iva_base_special_rules.catala_en.md` ni los
tests del Coder. Texto fijado: `sources/liva_37_1992/2026/BOE-A-1992-28740.md` (BOE-A-1992-28740,
commit `0867881142a53c353d9a33b19995bfa3eec1d349`) [LIVA_37_1992], artículo 79 completo, con la
remisión de su apartado doce al artículo 78. La interfaz que se prueba es la `catala-metadata`
congelada en `docs/wave4_backlog/iva_nucleo.json`, con huella
`4e8e260718ea225904cd0a8c808b252b270d1453d3ccd765cbd1bddacc460189`; su lectura de detalle, donde el
texto no fija un resultado, es la del `docs/ADR/022-dudas-oracle-iva-nucleo.md` §1 y la del apartado
«Dudas del mismo lote que este ADR no cambia».

Los siete *scopes* del ticket, cada uno con su precepto:

| *Scope* | Apartado del art. 79 |
| :--- | :--- |
| `IvaNonMonetaryConsideration` | apartado uno |
| `IvaMixedOperationSplit` | apartado dos |
| `IvaSelfConsumptionBase` | apartados tres y cuatro |
| `IvaLinkedPartyBase` | apartado cinco |
| `IvaCommissionBase` | apartados seis a nueve |
| `IvaInvestmentGoldSuppliedBase` | apartado diez |
| `IvaForeignCurrencyBase` | apartado once |

## 1. El texto que fija las reglas especiales (art. 79 LIVA)

Artículo 79, copiado literalmente del texto fijado. Las notas de consolidación del BOE se copian sin
el `>` inicial con que las marca el fichero de `sources/`, porque Catala lee cualquier `>` inicial
como directiva de módulo.

###### Artículo 79. Base imponible. Reglas especiales.

Uno. En las operaciones cuya contraprestación no consista en dinero se considerará como base imponible el importe, expresado en dinero, que se hubiera acordado entre las partes.

Salvo que se acredite lo contrario, la base imponible coincidirá con los importes que resulten de aplicar las reglas previstas en los apartados tres y cuatro siguientes.

No obstante, si la contraprestación consistiera parcialmente en dinero, se considerará base imponible el resultado de añadir al importe, expresado en dinero, acordado entre las partes, por la parte no dineraria de la contraprestación, el importe de la parte dineraria de la misma, siempre que dicho resultado fuere superior al determinado por aplicación de lo dispuesto en los párrafos anteriores.

Dos. Cuando en una misma operación y por precio único se entreguen bienes o se presten servicios de diversa naturaleza, incluso en los supuestos de transmisión de la totalidad o parte de un patrimonio empresarial, la base imponible correspondiente a cada uno de ellos se determinará en proporción al valor de mercado de los bienes entregados o de los servicios prestados.

Lo dispuesto en el párrafo anterior no se aplicará cuando dichos bienes o servicios constituyan el objeto de prestaciones accesorias de otra principal sujeta al impuesto.

Tres. En los supuestos de autoconsumo y de transferencia de bienes, comprendidos en el artículo 9, números 1.º y 3.º, de esta Ley, serán de aplicación las siguientes reglas para la determinación de la base imponible:

1.ª Si los bienes fuesen entregados en el mismo estado en que fueron adquiridos sin haber sido sometidos a proceso alguno de fabricación, elaboración o transformación por el propio sujeto pasivo, o por su cuenta, la base imponible será la que se hubiese fijado en la operación por la que se adquirieron dichos bienes.

Tratándose de bienes importados, la base imponible será la que hubiera prevalecido para la liquidación del impuesto a la importación de los mismos.

2.ª Si los bienes entregados se hubiesen sometido a procesos de elaboración o transformación por el transmitente o por su cuenta, la base imponible será el coste de los bienes o servicios utilizados por el sujeto pasivo para la obtención de dichos bienes, incluidos los gastos de personal efectuados con la misma finalidad.

3.ª No obstante, si el valor de los bienes entregados hubiese experimentado alteraciones como consecuencia de su utilización, deterioro, obsolescencia, envilecimiento, revalorización o cualquier otra causa, se considerará como base imponible el valor de los bienes en el momento en que se efectúe la entrega.

A los efectos de lo dispuesto en la regla 3.ª precedente, se presumirá que ha tenido lugar un deterioro total cuando las operaciones a que se refiere el presente apartado Tres tengan por objeto bienes adquiridos por entidades sin fines lucrativos definidas de acuerdo con lo dispuesto en el artículo 2 de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, siempre que se destinen por las mismas a los fines de interés general que desarrollen de acuerdo con lo dispuesto por el artículo 3, apartado 1.º, de dicha Ley.

Cuatro. En los casos de autoconsumo de servicios, se considerará como base imponible el coste de prestación de los servicios incluida, en su caso, la amortización de los bienes cedidos.

Cinco. Cuando exista vinculación entre las partes que intervengan en una operación, su base imponible será su valor normal de mercado.

La vinculación podrá probarse por cualquiera de los medios admitidos en derecho. Se considerará que existe vinculación en los siguientes supuestos:

a) En el caso de que una de las partes intervinientes sea un sujeto pasivo del Impuesto sobre Sociedades o un contribuyente del Impuesto sobre la Renta de las Personas Físicas o del Impuesto sobre la Renta de No Residentes, cuando así se deduzca de las normas reguladoras de dichos Impuestos que sean de aplicación.

b) En las operaciones realizadas entre los sujetos pasivos y las personas ligadas a ellos por relaciones de carácter laboral o administrativo.

c) En las operaciones realizadas entre el sujeto pasivo y su cónyuge o sus parientes consanguíneos hasta el tercer grado inclusive.

d) En las operaciones realizadas entre una entidad sin fines lucrativos a las que se refiere el artículo 2 de la Ley 49/2002, de 23 de diciembre, sobre Régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo y sus fundadores, asociados, patronos, representantes estatutarios, miembros de los órganos de gobierno, los cónyuges o parientes hasta el tercer grado inclusive de cualquiera de ellos.

e) En las operaciones realizadas entre una entidad que sea empresario o profesional y cualquiera de sus socios, asociados, miembros o partícipes.

Esta regla de valoración únicamente será aplicable cuando se cumplan los siguientes requisitos:

a) Que el destinatario de la operación no tenga derecho a deducir totalmente el impuesto correspondiente a la misma y la contraprestación pactada sea inferior a la que correspondería en condiciones de libre competencia.

b) Cuando el empresario profesional que realice la entrega de bienes o prestación de servicios determine sus deducciones aplicando la regla de prorrata y, tratándose de una operación que no genere el derecho a la deducción, la contraprestación pactada sea inferior al valor normal de mercado.

c) Cuando el empresario o profesional que realice la entrega de bienes o prestación de servicios determine sus deducciones aplicando la regla de prorrata y, tratándose de una operación que genere el derecho a la deducción, la contraprestación pactada sea superior al valor normal de mercado.

A los efectos de esta Ley, se entenderá por valor normal de mercado aquel que, para adquirir los bienes o servicios en cuestión en ese mismo momento, un destinatario, en la misma fase de comercialización en la que se efectúe la entrega de bienes o prestación de servicios, debería pagar en el territorio de aplicación del Impuesto en condiciones de libre competencia a un proveedor independiente.

Cuando no exista entrega de bienes o prestación de servicios comparable, se entenderá por valor de mercado:

a) Con respecto a las entregas de bienes, un importe igual o superior al precio de adquisición de dichos bienes o bienes similares o, a falta de precio de compra, a su precio de coste, determinado en el momento de su entrega.

b) Con respecto a las prestaciones de servicios, la totalidad de los costes que su prestación le suponga al empresario o profesional.

A efectos de los dos párrafos anteriores, será de aplicación, en cuanto proceda, lo dispuesto en el artículo 16 del texto refundido de la Ley del Impuesto sobre Sociedades, aprobado por el Real Decreto Legislativo 4/2004, de 5 de marzo.

Seis. En las transmisiones de bienes del comitente al comisionista en virtud de contratos de comisión de venta en los que el comisionista actúe en nombre propio, la base imponible estará constituida por la contraprestación convenida por el comisionista menos el importe de la comisión.

Siete. En las transmisiones de bienes del comisionista al comitente, en virtud de contratos de comisión de compra en los que el comisionista haya actuado en nombre propio, la base imponible estará constituida por la contraprestación convenida por el comisionista más el importe de la comisión.

Ocho. En las prestaciones de servicios realizadas por cuenta de tercero, cuando quien presta los servicios actúe en nombre propio, la base imponible de la operación realizada entre el comitente y el comisionista estará constituida por la contraprestación del servicio concertada por el comisionista menos el importe de la comisión.

Nueve. En las adquisiciones de servicios realizadas por cuenta de terceros, cuando quien adquiera los servicios actúe en nombre propio, la base imponible de la operación realizada entre el comisionista y el comitente estará constituida por la contraprestación del servicio convenida por el comisionista más el importe de la comisión.

Diez. En las entregas de bienes o prestaciones de servicios que no tengan por objeto o resultado oro de inversión y en las que se emplee oro aportado por el destinatario de la operación cuya adquisición o importación hubiese estado exenta por aplicación de la exención prevista en el apartado uno, número 1.º del artículo 140 bis de esta Ley o de su equivalente en la legislación de otro Estado miembro de la Comunidad, la base imponible resultará de añadir al importe total de la contraprestación, el valor de mercado de dicho oro, determinado en la fecha de devengo del Impuesto.

Once. En las operaciones cuya contraprestación se hubiese fijado en moneda o divisa distintas de las españolas, se aplicará el tipo de cambio vendedor, fijado por el Banco de España, que esté vigente en el momento del devengo.

Doce. En la base imponible de las operaciones a que se refieren los apartados anteriores, en cuanto proceda, deberán incluirse o excluirse los gastos o componentes comprendidos, respectivamente, en los apartados dos y tres del artículo anterior.

<small>Se modifica el apartado 3.3ª por la disposición final 3.1 de la Ley 7/2022, de 8 de abril. [Ref. BOE-A-2022-5809#df-3](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-5809)</small>

<small>Se modifica el apartado 1 por el art. 1.17 de la Ley 28/2014, de 27 de noviembre. [Ref. BOE-A-2014-12329](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12329).</small>

<small>Se modifica el apartado 5 por el art. 3.2 de la Ley 36/2006, de 29 de noviembre. [Ref. BOE-A-2006-20843](https://www.boe.es/buscar/doc.php?id=BOE-A-2006-20843).</small>

<small>Se añade el apartado 10 y se renumeran los anteriores 10 y 11 como 11 y 12 por el art. 5.4 de la Ley 24/2001, de 27 de diciembre. [Ref. BOE-A-2001-24965](https://www.boe.es/buscar/doc.php?id=BOE-A-2001-24965).</small>

<small>Redactado el apartado 79.3.1ª conforme a la correción de errores publicada en BOE núm. 33, de 8 de febrero de 1993. [Ref. BOE-A-1993-3297](https://www.boe.es/buscar/doc.php?id=BOE-A-1993-3297)</small>

## 2. La regla que se deduce de ese texto

- **Apartado uno.** La base es «el importe, expresado en dinero, que se hubiera acordado entre las
  partes» (párrafo primero), salvo que no se acredite, en cuyo caso «coincidirá con los importes que
  resulten de aplicar las reglas previstas en los apartados tres y cuatro» (párrafo segundo). Y «si
  la contraprestación consistiera parcialmente en dinero», la base es la suma de la parte no
  dineraria y la dineraria «siempre que dicho resultado fuere superior al determinado por aplicación
  de lo dispuesto en los párrafos anteriores» (párrafo tercero). Es decir:
  `base = max( base de los párrafos primero y segundo , (acordado + parte dineraria) )`, y el
  párrafo tercero solo se encadena cuando existe parte dineraria (`monetary_part_amount > $0`,
  ADR 022, dudas del mismo lote, punto 1).
- **Apartado dos.** «La base imponible correspondiente a cada uno de ellos se determinará en
  proporción al valor de mercado de los bienes entregados o de los servicios prestados»: cada base
  es el precio único multiplicado por su proporción en el valor de mercado total. El párrafo segundo
  excluye el reparto cuando los bienes o servicios son accesorios de otra operación principal.
- **Apartados tres y cuatro.** Tres reglas para el autoconsumo y la transferencia de bienes —el
  valor de la operación de adquisición, el coste de obtención con los gastos de personal, y el valor
  en el momento de la entrega— más el coste de prestación de los servicios con la amortización de los
  bienes cedidos.
- **Apartado cinco.** La base es el «valor normal de mercado» cuando hay vinculación **y** concurre
  alguna de las tres condiciones de las letras a), b) y c); en otro caso la base es la contraprestación
  pactada.
- **Apartados seis a nueve.** La base es la contraprestación convenida por el comisionista, con la
  comisión restada o sumada según la operación.
- **Apartado diez.** A la contraprestación total se le añade el valor de mercado del oro de inversión
  aportado por el destinatario cuya adquisición o importación estuvo exenta.
- **Apartado once.** La contraprestación en divisa se convierte al tipo de cambio vendedor del Banco
  de España vigente en el devengo.

## 3. Convenciones con las que se calculan los esperados

- **Un solo redondeo por importe legal (ADR 003 §3.c.1 y §3.d.1).** El artículo no tiene ninguna
  magnitud de más de un paso salvo dos: la proporción del apartado dos y la conversión del apartado
  once. En las dos, el cociente o el tipo se compone en `decimal` y se aplica **una sola vez**, con un
  único redondeo al céntimo. Los casos que separan las dos lecturas están marcados en su tabla.
- **Redondeo al céntimo más próximo, mitad alejándose de cero** (`src/core/fiscal_types.catala_en.md`
  §4). El caso de `$0.05 × 0,50 = $0,025` del apartado dos y el de `$10,00 × 0,1005 = $1,005` del
  apartado once lo aíslan: el truncamiento daría `$0.02` y `$1.00`, y el redondeo al par también
  `$0.02` y `$1.00`.
- **El signo se conserva y no hay suelo de `$0` (ADR 003 §4.1).** El artículo 79 no dice en ningún
  momento que la base «no pueda ser negativa», al contrario que los arts. 20, 50 y 64 LIRPF, así que
  un importe negativo del llamador atraviesa la regla y se ve en la salida. Los casos de importe
  negativo literal están en los apartados uno, tres, cinco, seis, diez y once.
- **`Money.max` para el párrafo tercero del apartado uno (ADR 003 §3.b).** La base de los dos
  primeros párrafos y la suma con la parte dineraria son los dos importes legales, y la comparación
  «siempre que dicho resultado fuere superior» es exactamente un máximo sobre `money`: sin producto
  ni división, sin redondeo.
- **«Inferior» y «superior» del apartado cinco son estrictos.** La letra a) exige que la
  contraprestación «sea inferior», la b) «inferior» y la c) «superior»: el valor exactamente igual al
  valor normal de mercado no cumple ninguna de las tres y la base se queda en la contraprestación
  pactada. Los casos de igualdad de la tabla del apartado cinco lo fijan.
- **La accesoriedad es una puerta, no un sumando (ADR 022 §1.1 y §1.3).** `split_applies` publica si
  el reparto rige, y con la accesoriedad no rige aunque los valores de mercado permitan calcular el
  cociente: las dos bases son `$0.00` y el precio se grava con la operación principal.
- **La suma de valores de mercado nula no se reparte por otra vía (ADR 022 §1.2).** Con
  `goods_market_value` y `services_market_value` en `$0.00` el reparto sigue rigiendo
  (`split_applies = true`) y las dos bases valen `$0.00`, sin mitades, sin base residual y sin
  atribuir el precio a la parte con más valor. Un precio único positivo en ese supuesto es error del
  llamador (ADR 003 §4.4) y el módulo no lo corrige.
- **El artículo no tiene escala ni columna «cuota íntegra».** No hay tramos que cerrar, ni `label` /
  `exception` que encadenar fuera de la prelación de los tres párrafos del apartado uno, ni fechas ni
  listas en las entradas. Las clases de entrada declaradas por el ticket —`negative_money` y
  `zero_divisor`— son las que se cubren en las secciones 11 y 12.

## 4. Apartado uno: contraprestación no dineraria o parcialmente dineraria

| # | `agreed_amount_in_money` | `value_by_self_consumption_rules` | `monetary_part_amount` | acreditado | Párrafo que decide | Cálculo a mano | Esperado |
| :-- | ---: | ---: | ---: | :--- | :--- | :--- | ---: |
| 1 | 10.000,00 | 8.000,00 | 0,00 | sí | primero | parte dineraria nula: la base es el importe acordado | 10.000,00 |
| 2 | 10.000,00 | 8.000,00 | 0,00 | no | segundo | parte dineraria nula y sin acreditar: mandan los apartados tres y cuatro | 8.000,00 |
| 3 | 1.000,00 | 1.200,00 | 500,00 | sí | tercero | 1.000,00 + 500,00 = 1.500,00, superior a 1.000,00 | 1.500,00 |
| 4 | 1.000,00 | 1.800,00 | 500,00 | no | segundo | 1.000,00 + 500,00 = 1.500,00, no superior a 1.800,00 | 1.800,00 |
| 5 | 1.000,00 | 1.500,00 | 500,00 | no | segundo | 1.500,00 = 1.500,00: la igualdad no es «superior» | 1.500,00 |
| 6 | 0,00 | 0,00 | 0,00 | sí | primero | frontera inferior del umbral `$0` | 0,00 |
| 7 | 0,01 | 0,00 | 0,00 | sí | primero | céntimo por encima del umbral `$0` | 0,01 |
| 8 | −1.234,56 | 0,00 | 0,00 | sí | primero | el importe negativo conserva su signo (ADR 003 §4.1) | −1.234,56 |
| 9 | −1.000,00 | 0,00 | 200,00 | sí | tercero | −1.000,00 + 200,00 = −800,00, superior a −1.000,00 | −800,00 |
| 10 | 2.000,00 | 0,00 | 1.000,00 | sí | tercero | 2.000,00 + 1.000,00 = 3.000,00, superior a 2.000,00 | 3.000,00 |

Los casos 1 y 2 son la pareja que fija la prelación del párrafo segundo: la misma operación, con la
misma parte dineraria nula, cambia de base según se acredite o no el importe acordado. Los casos 3, 4
y 5 recorren la prelación del párrafo tercero con el resultado superior, no superior e igual, y el
caso 2 es el que separa las dos lecturas: si el párrafo tercero se encadenara siempre y no solo
cuando hay parte dineraria, daría 10.000,00 en lugar de 8.000,00.

```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Uno_Non_Monetary_Accredited_Agreed_Amount:
  output result scope Iva_base_special_rules.IvaNonMonetaryConsideration

scope Test_Oracle_Iva_Base_Special_Rules_Art79Uno_Non_Monetary_Accredited_Agreed_Amount:
  # Art. 79.uno, párrafo primero: «se considerará como base imponible el importe, expresado en
  # dinero, que se hubiera acordado entre las partes». Contraprestación enteramente no dineraria
  # (parte dineraria $0.00) e importe acordado acreditado: la base es el importe acordado.
  definition result.agreed_amount_in_money equals $10,000.00
  definition result.value_by_self_consumption_rules equals $8,000.00
  definition result.monetary_part_amount equals $0.00
  definition result.agreed_amount_is_accredited equals true
  assertion result.taxable_base = $10,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Uno_Not_Accredited_Self_Consumption_Value:
  output result scope Iva_base_special_rules.IvaNonMonetaryConsideration

scope Test_Oracle_Iva_Base_Special_Rules_Art79Uno_Not_Accredited_Self_Consumption_Value:
  # Art. 79.uno, párrafo segundo: «Salvo que se acredite lo contrario, la base imponible
  # coincidirá con los importes que resulten de aplicar las reglas previstas en los apartados
  # tres y cuatro siguientes». Parte dineraria nula y sin acreditar el importe acordado: base
  # $8,000.00 y no $10,000.00, porque sin parte dineraria el párrafo tercero no se encadena
  # (ADR 022, dudas del mismo lote, punto 1).
  definition result.agreed_amount_in_money equals $10,000.00
  definition result.value_by_self_consumption_rules equals $8,000.00
  definition result.monetary_part_amount equals $0.00
  definition result.agreed_amount_is_accredited equals false
  assertion result.taxable_base = $8,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Uno_Partial_Monetary_Sum_Is_Higher:
  output result scope Iva_base_special_rules.IvaNonMonetaryConsideration

scope Test_Oracle_Iva_Base_Special_Rules_Art79Uno_Partial_Monetary_Sum_Is_Higher:
  # Art. 79.uno, párrafo tercero: «se considerará base imponible el resultado de añadir al
  # importe ... por la parte no dineraria de la contraprestación, el importe de la parte dineraria
  # de la misma, siempre que dicho resultado fuere superior». 1.000,00 + 500,00 = 1.500,00, que es
  # superior al importe acordado (1.000,00): la base es 1.500,00.
  definition result.agreed_amount_in_money equals $1,000.00
  definition result.value_by_self_consumption_rules equals $1,200.00
  definition result.monetary_part_amount equals $500.00
  definition result.agreed_amount_is_accredited equals true
  assertion result.taxable_base = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Uno_Partial_Monetary_Sum_Is_Not_Higher:
  output result scope Iva_base_special_rules.IvaNonMonetaryConsideration

scope Test_Oracle_Iva_Base_Special_Rules_Art79Uno_Partial_Monetary_Sum_Is_Not_Higher:
  # Art. 79.uno, párrafo tercero, segunda mitad: la suma solo sustituye a la base de los párrafos
  # anteriores «siempre que dicho resultado fuere superior». Sin acreditar, la base previa es el
  # valor de los apartados tres y cuatro (1.800,00) y la suma con la parte dineraria es
  # 1.000,00 + 500,00 = 1.500,00, que no es superior: la base es 1.800,00.
  definition result.agreed_amount_in_money equals $1,000.00
  definition result.value_by_self_consumption_rules equals $1,800.00
  definition result.monetary_part_amount equals $500.00
  definition result.agreed_amount_is_accredited equals false
  assertion result.taxable_base = $1,800.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Uno_Partial_Monetary_Sum_Equals_Base:
  output result scope Iva_base_special_rules.IvaNonMonetaryConsideration

scope Test_Oracle_Iva_Base_Special_Rules_Art79Uno_Partial_Monetary_Sum_Equals_Base:
  # Art. 79.uno, párrafo tercero: «superior» es estricto, así que la igualdad deja la base en el
  # párrafo anterior. 1.000,00 + 500,00 = 1.500,00 y el valor de los apartados tres y cuatro es
  # 1.500,00: la base es 1.500,00 con las dos lecturas, y el caso fija que la igualdad no crea
  # conflicto entre los dos párrafos.
  definition result.agreed_amount_in_money equals $1,000.00
  definition result.value_by_self_consumption_rules equals $1,500.00
  definition result.monetary_part_amount equals $500.00
  definition result.agreed_amount_is_accredited equals false
  assertion result.taxable_base = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Uno_Zero_Amount:
  output result scope Iva_base_special_rules.IvaNonMonetaryConsideration

scope Test_Oracle_Iva_Base_Special_Rules_Art79Uno_Zero_Amount:
  # Frontera inferior del umbral `$0` del ticket: contraprestación no dineraria de importe cero y
  # acreditada. 0 + 0 = 0 y no hay parte dineraria: la base es $0.00.
  definition result.agreed_amount_in_money equals $0.00
  definition result.value_by_self_consumption_rules equals $0.00
  definition result.monetary_part_amount equals $0.00
  definition result.agreed_amount_is_accredited equals true
  assertion result.taxable_base = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Uno_One_Cent_Amount:
  output result scope Iva_base_special_rules.IvaNonMonetaryConsideration

scope Test_Oracle_Iva_Base_Special_Rules_Art79Uno_One_Cent_Amount:
  # Céntimo por encima del umbral `$0`: importe acordado de $0.01 sin parte dineraria. La base es
  # $0.01 y no $0.00, que es lo que distingue un importe cero de un importe no nulo.
  definition result.agreed_amount_in_money equals $0.01
  definition result.value_by_self_consumption_rules equals $0.00
  definition result.monetary_part_amount equals $0.00
  definition result.agreed_amount_is_accredited equals true
  assertion result.taxable_base = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Uno_Negative_Agreed_Amount:
  output result scope Iva_base_special_rules.IvaNonMonetaryConsideration

scope Test_Oracle_Iva_Base_Special_Rules_Art79Uno_Negative_Agreed_Amount:
  # Clase de entrada `negative_money`: importe negativo literal. El art. 79 no acota la base en
  # $0 en ningún momento (a diferencia de los arts. 20, 50 y 64 LIRPF), así que el signo se
  # conserva y la base es -$1,234.56 (ADR 003 §4.1).
  definition result.agreed_amount_in_money equals -$1,234.56
  definition result.value_by_self_consumption_rules equals $0.00
  definition result.monetary_part_amount equals $0.00
  definition result.agreed_amount_is_accredited equals true
  assertion result.taxable_base = -$1,234.56
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Uno_Negative_Agreed_With_Monetary_Part:
  output result scope Iva_base_special_rules.IvaNonMonetaryConsideration

scope Test_Oracle_Iva_Base_Special_Rules_Art79Uno_Negative_Agreed_With_Monetary_Part:
  # El párrafo tercero sobre importes con signo: -1.000,00 + 200,00 = -800,00, que es superior a
  # -1.000,00, así que la base es -$800.00. Un mínimo por la parte positiva de la base sería una
  # cifra que el art. 79 no escribe (ADR 003 §4.1).
  definition result.agreed_amount_in_money equals -$1,000.00
  definition result.value_by_self_consumption_rules equals $0.00
  definition result.monetary_part_amount equals $200.00
  definition result.agreed_amount_is_accredited equals true
  assertion result.taxable_base = -$800.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Uno_Partial_Monetary_Large_Part:
  output result scope Iva_base_special_rules.IvaNonMonetaryConsideration

scope Test_Oracle_Iva_Base_Special_Rules_Art79Uno_Partial_Monetary_Large_Part:
  # Párrafo tercero con la parte dineraria a la mitad de la no dineraria: 2.000,00 + 1.000,00 =
  # 3.000,00, superior a 2.000,00. La base no es la parte dineraria sola ni el doble del importe
  # acordado: es la suma de las dos partes.
  definition result.agreed_amount_in_money equals $2,000.00
  definition result.value_by_self_consumption_rules equals $0.00
  definition result.monetary_part_amount equals $1,000.00
  definition result.agreed_amount_is_accredited equals true
  assertion result.taxable_base = $3,000.00
```

## 5. Apartado dos: precio único y reparto en proporción al valor de mercado

| # | `single_price_amount` | `goods_market_value` | `services_market_value` | accesoria | Reparto | Cálculo a mano | bienes | servicios |
| :-- | ---: | ---: | ---: | :--- | :--- | :--- | ---: | ---: |
| 1 | 10.000,00 | 3.000,00 | 1.000,00 | sí | no rige | el párrafo segundo excluye el reparto: las dos bases son $0.00 | 0,00 | 0,00 |
| 2 | 10.000,00 | 6.000,00 | 4.000,00 | no | rige | 10.000,00 × 6/10 = 6.000,00 y 10.000,00 × 4/10 = 4.000,00 | 6.000,00 | 4.000,00 |
| 3 | 1.000,00 | 1.000,00 | 2.000,00 | no | rige | 1.000,00 ÷ 3.000,00 = 0,3333…; 1.000,00 × 0,3333… = 333,3333… | 333,33 | 666,67 |
| 4 | 0,05 | 1.000,00 | 1.000,00 | no | rige | proporción 0,50 exacta; 0,05 × 0,50 = 0,025 → mitad al alza | 0,03 | 0,03 |
| 5 | 0,00 | 0,00 | 0,00 | no | rige | suma de valores de mercado nula y precio nulo (ADR 022 §1.2) | 0,00 | 0,00 |
| 6 | 10.000,00 | 0,00 | 0,00 | no | rige | suma nula con precio positivo: error del llamador, no se reparte | 0,00 | 0,00 |
| 7 | 10.000,00 | 0,00 | 5.000,00 | no | rige | proporción de bienes 0 y de servicios 1: 10.000,00 × 1 | 0,00 | 10.000,00 |
| 8 | 0,01 | 1.000,00 | 1.000,00 | no | rige | 0,01 × 0,50 = 0,005 → mitad al alza | 0,01 | 0,01 |
| 9 | 10.000,00 | 1.000,00 | 9.000,00 | no | rige | proporciones 0,10 y 0,90 | 1.000,00 | 9.000,00 |
| 10 | 10,00 | 1,00 | 7,00 | no | rige | 10,00 × 0,125 = 1,25 y 10,00 × 0,875 = 8,75 | 1,25 | 8,75 |
| 11 | 0,07 | 1,00 | 3,00 | no | rige | 0,07 × 0,25 = 0,0175 y 0,07 × 0,75 = 0,0525 | 0,02 | 0,05 |

Los casos 3, 10 y 11 fijan el redondeo único: el cociente se arrastra exacto y se aplica una sola vez
al precio único, de modo que el caso 3 da 333,33 + 666,67 y no dos productos redondeados por
separado. Los casos 4 y 8 aíslan el medio céntimo: `0,025` y `0,005` suben a `0,03` y `0,01` (mitad
alejándose de cero), que es lo que separa el redondeo del truncamiento y del redondeo al par. Los
casos 5 y 6 son el divisor a cero: con la suma de valores de mercado en `$0.00` el reparto rige igual
y las dos bases son `$0.00`, porque el art. 79.dos no autoriza a repartir el precio por mitades, por
la parte con más valor ni por diferencia, y un precio positivo con valor de mercado total nulo es
error del llamador (ADR 022 §1.2; ADR 003 §4.4).

```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_Accessory_Excludes_Split:
  output result scope Iva_base_special_rules.IvaMixedOperationSplit

scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_Accessory_Excludes_Split:
  # Art. 79.dos, párrafo segundo: «Lo dispuesto en el párrafo anterior no se aplicará cuando dichos
  # bienes o servicios constituyan el objeto de prestaciones accesorias de otra principal sujeta al
  # impuesto». Con valores de mercado que permitirían repartir (3.000,00 y 1.000,00), el reparto no
  # rige y las dos bases son $0.00 (ADR 022 §1.3).
  definition result.single_price_amount equals $10,000.00
  definition result.goods_market_value equals $3,000.00
  definition result.services_market_value equals $1,000.00
  definition result.is_accessory_prestation_of_a_principal_operation equals true
  assertion result.split_applies = false
  assertion result.goods_taxable_base = $0.00
  assertion result.services_taxable_base = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_Simple_Split_Ten_Thousand:
  output result scope Iva_base_special_rules.IvaMixedOperationSplit

scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_Simple_Split_Ten_Thousand:
  # Art. 79.dos, párrafo primero: «la base imponible correspondiente a cada uno de ellos se
  # determinará en proporción al valor de mercado». Valor total 10.000,00: bienes 6.000,00 ÷
  # 10.000,00 = 0,60 y 10.000,00 × 0,60 = 6.000,00; servicios 4.000,00 ÷ 10.000,00 = 0,40 y
  # 10.000,00 × 0,40 = 4.000,00. La suma coincide con el precio único.
  definition result.single_price_amount equals $10,000.00
  definition result.goods_market_value equals $6,000.00
  definition result.services_market_value equals $4,000.00
  definition result.is_accessory_prestation_of_a_principal_operation equals false
  assertion result.split_applies = true
  assertion result.goods_taxable_base = $6,000.00
  assertion result.services_taxable_base = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_Thirds_Single_Rounding:
  output result scope Iva_base_special_rules.IvaMixedOperationSplit

scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_Thirds_Single_Rounding:
  # Proporción de un tercio y de dos tercios sin redondeo intermedio (ADR 003 §3.c.1): valor total
  # 3.000,00; bienes 1.000,00 ÷ 3.000,00 = 0,3333… y 1.000,00 × 0,3333… = 333,3333… → 333,33;
  # servicios 2.000,00 ÷ 3.000,00 = 0,6666… y 1.000,00 × 0,6666… = 666,6666… → 666,67. La suma de
  # las dos bases da los 1.000,00 del precio único al céntimo.
  definition result.single_price_amount equals $1,000.00
  definition result.goods_market_value equals $1,000.00
  definition result.services_market_value equals $2,000.00
  definition result.is_accessory_prestation_of_a_principal_operation equals false
  assertion result.split_applies = true
  assertion result.goods_taxable_base = $333.33
  assertion result.services_taxable_base = $666.67
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_Half_Cent_Rounds_Away_From_Zero:
  output result scope Iva_base_special_rules.IvaMixedOperationSplit

scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_Half_Cent_Rounds_Away_From_Zero:
  # Medio céntimo exacto: proporción 0,50 y precio único de $0.05, así que cada base es
  # 0,05 × 0,50 = 0,025 → $0.03 (mitad alejándose de cero, src/core/fiscal_types.catala_en.md §4).
  # El truncamiento daría $0.02 y el redondeo al par también $0.02.
  definition result.single_price_amount equals $0.05
  definition result.goods_market_value equals $1,000.00
  definition result.services_market_value equals $1,000.00
  definition result.is_accessory_prestation_of_a_principal_operation equals false
  assertion result.split_applies = true
  assertion result.goods_taxable_base = $0.03
  assertion result.services_taxable_base = $0.03
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_Zero_Market_Value_Total_Coherent:
  output result scope Iva_base_special_rules.IvaMixedOperationSplit

scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_Zero_Market_Value_Total_Coherent:
  # Clase de entrada `zero_divisor`: los dos valores de mercado a $0.00. Supuesto coherente, con el
  # precio único también nulo: el reparto sigue rigiendo (split_applies = true) y las dos bases son
  # $0.00, sin producto ni división y sin repartir el precio por otra vía (ADR 022 §1.2).
  definition result.single_price_amount equals $0.00
  definition result.goods_market_value equals $0.00
  definition result.services_market_value equals $0.00
  definition result.is_accessory_prestation_of_a_principal_operation equals false
  assertion result.split_applies = true
  assertion result.goods_taxable_base = $0.00
  assertion result.services_taxable_base = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_Zero_Market_Value_With_Price:
  output result scope Iva_base_special_rules.IvaMixedOperationSplit

scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_Zero_Market_Value_With_Price:
  # Mismo divisor a cero con precio único positivo: la proporción 0,00 ÷ 0,00 no tiene valor y el
  # módulo no reparte el precio por mitades, por la parte con más valor ni por base residual,
  # porque ninguna de las tres reglas está en el BOE (ADR 022 §1.2). Las dos bases son $0.00 y el
  # dato es error del llamador (ADR 003 §4.4), que el módulo no corrige.
  definition result.single_price_amount equals $10,000.00
  definition result.goods_market_value equals $0.00
  definition result.services_market_value equals $0.00
  definition result.is_accessory_prestation_of_a_principal_operation equals false
  assertion result.split_applies = true
  assertion result.goods_taxable_base = $0.00
  assertion result.services_taxable_base = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_Only_Services_Have_Market_Value:
  output result scope Iva_base_special_rules.IvaMixedOperationSplit

scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_Only_Services_Have_Market_Value:
  # Un solo sumando con valor de mercado: valor total 5.000,00; bienes 0,00 ÷ 5.000,00 = 0 y
  # 10.000,00 × 0 = 0,00; servicios 5.000,00 ÷ 5.000,00 = 1 y 10.000,00 × 1 = 10.000,00. Todo el
  # precio va a los servicios, que es lo que manda la proporción y no una base residual elegida.
  definition result.single_price_amount equals $10,000.00
  definition result.goods_market_value equals $0.00
  definition result.services_market_value equals $5,000.00
  definition result.is_accessory_prestation_of_a_principal_operation equals false
  assertion result.split_applies = true
  assertion result.goods_taxable_base = $0.00
  assertion result.services_taxable_base = $10,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_One_Cent_Price_Half_Share:
  output result scope Iva_base_special_rules.IvaMixedOperationSplit

scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_One_Cent_Price_Half_Share:
  # Céntimo por encima del umbral `$0`: precio único $0.01 con proporción 0,50, así que cada base
  # es 0,01 × 0,50 = 0,005 → $0.01 (mitad alejándose de cero). El truncamiento daría $0.00.
  definition result.single_price_amount equals $0.01
  definition result.goods_market_value equals $1,000.00
  definition result.services_market_value equals $1,000.00
  definition result.is_accessory_prestation_of_a_principal_operation equals false
  assertion result.split_applies = true
  assertion result.goods_taxable_base = $0.01
  assertion result.services_taxable_base = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_Tenth_And_Ninety_Percent:
  output result scope Iva_base_special_rules.IvaMixedOperationSplit

scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_Tenth_And_Ninety_Percent:
  # Proporciones 0,10 y 0,90 sobre un precio único de 10.000,00: bienes 1.000,00 y servicios
  # 9.000,00. El reparto no es por mitades ni por número de partes.
  definition result.single_price_amount equals $10,000.00
  definition result.goods_market_value equals $1,000.00
  definition result.services_market_value equals $9,000.00
  definition result.is_accessory_prestation_of_a_principal_operation equals false
  assertion result.split_applies = true
  assertion result.goods_taxable_base = $1,000.00
  assertion result.services_taxable_base = $9,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_Eighth_And_Seven_Eighths:
  output result scope Iva_base_special_rules.IvaMixedOperationSplit

scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_Eighth_And_Seven_Eighths:
  # Proporciones 1/8 = 0,125 y 7/8 = 0,875 sobre un precio único de 10,00: 10,00 × 0,125 = 1,25 y
  # 10,00 × 0,875 = 8,75, las dos exactas al céntimo.
  definition result.single_price_amount equals $10.00
  definition result.goods_market_value equals $1.00
  definition result.services_market_value equals $7.00
  definition result.is_accessory_prestation_of_a_principal_operation equals false
  assertion result.split_applies = true
  assertion result.goods_taxable_base = $1.25
  assertion result.services_taxable_base = $8.75
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_Seven_Cents_Scale:
  output result scope Iva_base_special_rules.IvaMixedOperationSplit

scope Test_Oracle_Iva_Base_Special_Rules_Art79Dos_Seven_Cents_Scale:
  # Proporciones 0,25 y 0,75 sobre un precio único de $0.07: 0,07 × 0,25 = 0,0175 → $0.02 y
  # 0,07 × 0,75 = 0,0525 → $0.05. Las dos bases se redondean una sola vez, en el último producto.
  definition result.single_price_amount equals $0.07
  definition result.goods_market_value equals $1.00
  definition result.services_market_value equals $3.00
  definition result.is_accessory_prestation_of_a_principal_operation equals false
  assertion result.split_applies = true
  assertion result.goods_taxable_base = $0.02
  assertion result.services_taxable_base = $0.05
```

## 6. Apartados tres y cuatro: base del autoconsumo y de la transferencia de bienes

Para que ninguna clase de la enumeración pueda devolver el importe de otra, los seis importes de
entrada llevan valores distintos en los cuatro primeros casos:

`acquisition_base_amount` = `$12,000.00` · `cost_of_goods_and_services_used` = `$8,000.00` ·
`personnel_expenses_amount` = `$2,500.00` · `value_at_delivery` = `$7,000.00` ·
`service_provision_cost` = `$1,000.00` · `assigned_assets_depreciation_amount` = `$250.00`.

| # | `self_consumption_class` | Regla del BOE | Cálculo a mano | Esperado |
| :-- | :--- | :--- | :--- | ---: |
| 1 | `GoodsDeliveredInTheSameStateAsAcquired` | 79.tres, regla 1.ª | la base es la de la operación de adquisición | 12.000,00 |
| 2 | `GoodsTransformedByTheTaxpayer` | 79.tres, regla 2.ª | 8.000,00 + 2.500,00 | 10.500,00 |
| 3 | `GoodsWhoseValueHasAltered` | 79.tres, regla 3.ª | el valor en el momento de la entrega | 7.000,00 |
| 4 | `Services` | 79.cuatro | 1.000,00 + 250,00 | 1.250,00 |
| 5 | `GoodsDeliveredInTheSameStateAsAcquired` | 79.tres, regla 1.ª | adquisición de $0.00: frontera inferior del umbral `$0` | 0,00 |
| 6 | `GoodsDeliveredInTheSameStateAsAcquired` | 79.tres, regla 1.ª | adquisición de $0.01: céntimo por encima del umbral | 0,01 |
| 7 | `GoodsDeliveredInTheSameStateAsAcquired` | 79.tres, regla 1.ª | adquisición de −2.500,00: el signo se conserva | −2.500,00 |
| 8 | `GoodsTransformedByTheTaxpayer` | 79.tres, regla 2.ª | coste 8.000,00 sin gastos de personal | 8.000,00 |
| 9 | `GoodsWhoseValueHasAltered` | 79.tres, regla 3.ª, párrafo final | deterioro total: valor de entrega de $0.00 | 0,00 |
| 10 | `Services` | 79.cuatro | coste 1.000,00 sin amortización de bienes cedidos | 1.000,00 |
| 11 | `Services` | 79.cuatro | solo la amortización de los bienes cedidos, 250,00 | 250,00 |

Los casos 1 a 4 son la prueba de la enumeración: los seis importes de entrada son distintos y cada
clase tiene que devolver exactamente el suyo. El caso 2 confirma que los «gastos de personal
efectuados con la misma finalidad» del art. 79.tres, regla 2.ª, **se suman** al coste de los bienes y
servicios utilizados, y el caso 4 que la «amortización de los bienes cedidos» del art. 79.cuatro
**se suma** al coste de prestación. El caso 9 aplica el párrafo final de la regla 3.ª —la presunción
de deterioro total— por la única vía que deja el contrato congelado: el valor de entrega que entrega
el llamador.

```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Tres_1_Same_State_As_Acquired:
  output result scope Iva_base_special_rules.IvaSelfConsumptionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Tres_1_Same_State_As_Acquired:
  # Art. 79.tres, regla 1.ª: «la base imponible será la que se hubiese fijado en la operación por la
  # que se adquirieron dichos bienes». Los otros cinco importes de entrada son distintos para que
  # una clase mal resuelta se vea en el resultado: la base es $12,000.00.
  definition result.self_consumption_class equals GoodsDeliveredInTheSameStateAsAcquired
  definition result.acquisition_base_amount equals $12,000.00
  definition result.cost_of_goods_and_services_used equals $8,000.00
  definition result.personnel_expenses_amount equals $2,500.00
  definition result.value_at_delivery equals $7,000.00
  definition result.service_provision_cost equals $1,000.00
  definition result.assigned_assets_depreciation_amount equals $250.00
  assertion result.taxable_base = $12,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Tres_2_Transformation_Includes_Personnel:
  output result scope Iva_base_special_rules.IvaSelfConsumptionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Tres_2_Transformation_Includes_Personnel:
  # Art. 79.tres, regla 2.ª: «la base imponible será el coste de los bienes o servicios utilizados
  # por el sujeto pasivo para la obtención de dichos bienes, incluidos los gastos de personal
  # efectuados con la misma finalidad». 8.000,00 + 2.500,00 = 10.500,00.
  definition result.self_consumption_class equals GoodsTransformedByTheTaxpayer
  definition result.acquisition_base_amount equals $12,000.00
  definition result.cost_of_goods_and_services_used equals $8,000.00
  definition result.personnel_expenses_amount equals $2,500.00
  definition result.value_at_delivery equals $7,000.00
  definition result.service_provision_cost equals $1,000.00
  definition result.assigned_assets_depreciation_amount equals $250.00
  assertion result.taxable_base = $10,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Tres_3_Value_At_Delivery:
  output result scope Iva_base_special_rules.IvaSelfConsumptionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Tres_3_Value_At_Delivery:
  # Art. 79.tres, regla 3.ª: «se considerará como base imponible el valor de los bienes en el
  # momento en que se efectúe la entrega». El importe de adquisición (12.000,00) y el coste de
  # obtención (8.000,00 + 2.500,00) quedan sustituidos por el valor en la entrega: $7,000.00.
  definition result.self_consumption_class equals GoodsWhoseValueHasAltered
  definition result.acquisition_base_amount equals $12,000.00
  definition result.cost_of_goods_and_services_used equals $8,000.00
  definition result.personnel_expenses_amount equals $2,500.00
  definition result.value_at_delivery equals $7,000.00
  definition result.service_provision_cost equals $1,000.00
  definition result.assigned_assets_depreciation_amount equals $250.00
  assertion result.taxable_base = $7,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Cuatro_Services_Includes_Depreciation:
  output result scope Iva_base_special_rules.IvaSelfConsumptionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Cuatro_Services_Includes_Depreciation:
  # Art. 79.cuatro: «se considerará como base imponible el coste de prestación de los servicios
  # incluida, en su caso, la amortización de los bienes cedidos». 1.000,00 + 250,00 = 1.250,00.
  definition result.self_consumption_class equals Services
  definition result.acquisition_base_amount equals $12,000.00
  definition result.cost_of_goods_and_services_used equals $8,000.00
  definition result.personnel_expenses_amount equals $2,500.00
  definition result.value_at_delivery equals $7,000.00
  definition result.service_provision_cost equals $1,000.00
  definition result.assigned_assets_depreciation_amount equals $250.00
  assertion result.taxable_base = $1,250.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Tres_1_Zero_Acquisition_Base:
  output result scope Iva_base_special_rules.IvaSelfConsumptionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Tres_1_Zero_Acquisition_Base:
  # Frontera inferior del umbral `$0`: bienes adquiridos sin contraprestación de adquisición
  # ($0.00). La base de la regla 1.ª es $0.00 y el resto de importes, aunque no son nulos, no
  # entran en la regla.
  definition result.self_consumption_class equals GoodsDeliveredInTheSameStateAsAcquired
  definition result.acquisition_base_amount equals $0.00
  definition result.cost_of_goods_and_services_used equals $8,000.00
  definition result.personnel_expenses_amount equals $2,500.00
  definition result.value_at_delivery equals $7,000.00
  definition result.service_provision_cost equals $1,000.00
  definition result.assigned_assets_depreciation_amount equals $250.00
  assertion result.taxable_base = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Tres_1_One_Cent_Acquisition_Base:
  output result scope Iva_base_special_rules.IvaSelfConsumptionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Tres_1_One_Cent_Acquisition_Base:
  # Céntimo por encima del umbral `$0`: base de adquisición de $0.01. La salida es $0.01.
  definition result.self_consumption_class equals GoodsDeliveredInTheSameStateAsAcquired
  definition result.acquisition_base_amount equals $0.01
  definition result.cost_of_goods_and_services_used equals $8,000.00
  definition result.personnel_expenses_amount equals $2,500.00
  definition result.value_at_delivery equals $7,000.00
  definition result.service_provision_cost equals $1,000.00
  definition result.assigned_assets_depreciation_amount equals $250.00
  assertion result.taxable_base = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Tres_1_Negative_Acquisition_Base:
  output result scope Iva_base_special_rules.IvaSelfConsumptionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Tres_1_Negative_Acquisition_Base:
  # Clase de entrada `negative_money`: base de adquisición negativa literal. El art. 79 no acota la
  # base en $0 y el signo se conserva (ADR 003 §4.1): -$2,500.00.
  definition result.self_consumption_class equals GoodsDeliveredInTheSameStateAsAcquired
  definition result.acquisition_base_amount equals -$2,500.00
  definition result.cost_of_goods_and_services_used equals $8,000.00
  definition result.personnel_expenses_amount equals $2,500.00
  definition result.value_at_delivery equals $7,000.00
  definition result.service_provision_cost equals $1,000.00
  definition result.assigned_assets_depreciation_amount equals $250.00
  assertion result.taxable_base = -$2,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Tres_2_No_Personnel_Expenses:
  output result scope Iva_base_special_rules.IvaSelfConsumptionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Tres_2_No_Personnel_Expenses:
  # Art. 79.tres, regla 2.ª, sin gastos de personal: la base es el coste de los bienes y servicios
  # utilizados, 8.000,00 + 0,00 = 8.000,00.
  definition result.self_consumption_class equals GoodsTransformedByTheTaxpayer
  definition result.acquisition_base_amount equals $12,000.00
  definition result.cost_of_goods_and_services_used equals $8,000.00
  definition result.personnel_expenses_amount equals $0.00
  definition result.value_at_delivery equals $7,000.00
  definition result.service_provision_cost equals $1,000.00
  definition result.assigned_assets_depreciation_amount equals $250.00
  assertion result.taxable_base = $8,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Tres_3_Presumed_Total_Deterioration:
  output result scope Iva_base_special_rules.IvaSelfConsumptionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Tres_3_Presumed_Total_Deterioration:
  # Art. 79.tres, regla 3.ª, párrafo final: «se presumirá que ha tenido lugar un deterioro total»
  # respecto de los bienes adquiridos por entidades sin fines lucrativos. El contrato congelado no
  # tiene campo para la naturaleza del adquirente, así que la presunción llega como valor de entrega
  # de $0.00 y la base es $0.00.
  definition result.self_consumption_class equals GoodsWhoseValueHasAltered
  definition result.acquisition_base_amount equals $12,000.00
  definition result.cost_of_goods_and_services_used equals $8,000.00
  definition result.personnel_expenses_amount equals $2,500.00
  definition result.value_at_delivery equals $0.00
  definition result.service_provision_cost equals $1,000.00
  definition result.assigned_assets_depreciation_amount equals $250.00
  assertion result.taxable_base = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Cuatro_No_Depreciation:
  output result scope Iva_base_special_rules.IvaSelfConsumptionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Cuatro_No_Depreciation:
  # Art. 79.cuatro sin bienes cedidos: el «en su caso» de la amortización la deja en $0.00 y la
  # base es el coste de prestación, 1.000,00 + 0,00 = 1.000,00.
  definition result.self_consumption_class equals Services
  definition result.acquisition_base_amount equals $12,000.00
  definition result.cost_of_goods_and_services_used equals $8,000.00
  definition result.personnel_expenses_amount equals $2,500.00
  definition result.value_at_delivery equals $7,000.00
  definition result.service_provision_cost equals $1,000.00
  definition result.assigned_assets_depreciation_amount equals $0.00
  assertion result.taxable_base = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Cuatro_Only_Depreciation:
  output result scope Iva_base_special_rules.IvaSelfConsumptionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Cuatro_Only_Depreciation:
  # Art. 79.cuatro con un coste de prestación nulo y la amortización de los bienes cedidos como
  # único sumando: 0,00 + 250,00 = 250,00. El «incluida» del precepto es una suma, no un tope.
  definition result.self_consumption_class equals Services
  definition result.acquisition_base_amount equals $12,000.00
  definition result.cost_of_goods_and_services_used equals $8,000.00
  definition result.personnel_expenses_amount equals $2,500.00
  definition result.value_at_delivery equals $7,000.00
  definition result.service_provision_cost equals $0.00
  definition result.assigned_assets_depreciation_amount equals $250.00
  assertion result.taxable_base = $250.00
```

## 7. Apartado cinco: vinculación y valor normal de mercado

Las tres condiciones del precepto, con los nombres del contrato congelado:

- Letra a): `not (recipient_has_total_deduction_right) and stipulated_below_market_value`. El
  destinatario no tiene derecho a deducir **totalmente** el impuesto y la contraprestación pactada es
  inferior «a la que correspondería en condiciones de libre competencia», que con el contrato
  congelado es el mismo `normal_market_value` (ADR 022, dudas del mismo lote, punto 2).
- Letra b): `taxpayer_applies_prorrata and not (operation_generates_right_to_deduction) and
  stipulated_below_market_value`.
- Letra c): `taxpayer_applies_prorrata and operation_generates_right_to_deduction and
  stipulated_above_market_value`.

| # | vinculadas | pactada | mercado | deducción total | prorrata | genera derecho | Condición que se cumple | regla | Esperado |
| :-- | :--- | ---: | ---: | :--- | :--- | :--- | :--- | :--- | ---: |
| 1 | no | 1.000,00 | 2.000,00 | no | no | no | ninguna: no hay vinculación | false | 1.000,00 |
| 2 | sí | 1.000,00 | 2.000,00 | no | no | no | a) | true | 2.000,00 |
| 3 | sí | 1.000,00 | 2.000,00 | sí | no | no | ninguna: la a) exige que no deduzca totalmente | false | 1.000,00 |
| 4 | sí | 2.000,00 | 2.000,00 | no | no | no | ninguna: la igualdad no es «inferior» | false | 2.000,00 |
| 5 | sí | 3.000,00 | 2.000,00 | no | no | no | ninguna: la a) exige que sea inferior | false | 3.000,00 |
| 6 | sí | 1.000,00 | 2.000,00 | sí | sí | no | b) | true | 2.000,00 |
| 7 | sí | 3.000,00 | 2.000,00 | sí | sí | no | ninguna: la b) exige que sea inferior | false | 3.000,00 |
| 8 | sí | 3.000,00 | 2.000,00 | sí | sí | sí | c) | true | 2.000,00 |
| 9 | sí | 1.000,00 | 2.000,00 | sí | sí | sí | ninguna: la c) exige que sea superior | false | 1.000,00 |
| 10 | sí | 1.000,00 | 2.000,00 | no | sí | sí | a) | true | 2.000,00 |
| 11 | sí | 2.000,00 | 2.000,00 | sí | sí | sí | ninguna: la igualdad no es «superior» | false | 2.000,00 |
| 12 | sí | 0,00 | 0,00 | no | no | no | ninguna: igualdad; frontera del umbral `$0` | false | 0,00 |
| 13 | sí | 0,01 | 0,01 | no | no | no | ninguna: igualdad en el céntimo | false | 0,01 |
| 14 | no | −1.234,56 | 2.000,00 | sí | sí | sí | ninguna: sin vinculación | false | −1.234,56 |
| 15 | sí | 1.000,00 | 2.000,00 | no | no | sí | a) | true | 2.000,00 |

Los casos 2, 6 y 8 son las tres letras por separado: el 2 solo cumple la a), el 6 solo la b) —y lo
hace con el destinatario teniendo derecho a deducir totalmente, para fijar que la b) no depende de ese
hecho— y el 8 solo la c). Los casos 3, 5, 7, 9 y 11 son el reverso de cada una: lo que la letra exige
de menos o de más deja la base en la contraprestación pactada, porque la regla de valoración
«únicamente será aplicable cuando se cumplan» los requisitos. Los casos 4 y 11 fijan que «inferior» y
«superior» son estrictos y la igualdad no activa la regla. El caso 1 fija que la vinculación es la
puerta y el 14 que, sin ella, un importe negativo atraviesa la regla con su signo.

```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Not_Linked_Stipulated_Base:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Not_Linked_Stipulated_Base:
  # Art. 79.cinco, párrafo primero: la regla del valor normal de mercado presupone «vinculación
  # entre las partes». Sin vinculación la base es la contraprestación pactada, $1,000.00, aunque
  # todas las condiciones de las letras a) a c) concurran (ADR 022, dudas del mismo lote, punto 2).
  definition result.parties_are_linked equals false
  definition result.stipulated_consideration equals $1,000.00
  definition result.normal_market_value equals $2,000.00
  definition result.recipient_has_total_deduction_right equals false
  definition result.taxpayer_applies_prorrata equals false
  definition result.operation_generates_right_to_deduction equals false
  assertion result.market_value_rule_applies = false
  assertion result.taxable_base = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Letra_A_Met:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Letra_A_Met:
  # Art. 79.cinco, letra a): «Que el destinatario de la operación no tenga derecho a deducir
  # totalmente el impuesto correspondiente a la misma y la contraprestación pactada sea inferior a
  # la que correspondería en condiciones de libre competencia». Las dos mitades se cumplen
  # (1.000,00 < 2.000,00) y la base es el valor normal de mercado, $2,000.00.
  definition result.parties_are_linked equals true
  definition result.stipulated_consideration equals $1,000.00
  definition result.normal_market_value equals $2,000.00
  definition result.recipient_has_total_deduction_right equals false
  definition result.taxpayer_applies_prorrata equals false
  definition result.operation_generates_right_to_deduction equals false
  assertion result.market_value_rule_applies = true
  assertion result.taxable_base = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Letra_A_Recipient_Deducts_Fully:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Letra_A_Recipient_Deducts_Fully:
  # Art. 79.cinco, letra a), primera mitad: si el destinatario tiene derecho a deducir totalmente el
  # impuesto, la letra no se cumple aunque la contraprestación sea inferior al valor de mercado. Sin
  # prorrata, las letras b) y c) tampoco: la base es la pactada, $1,000.00.
  definition result.parties_are_linked equals true
  definition result.stipulated_consideration equals $1,000.00
  definition result.normal_market_value equals $2,000.00
  definition result.recipient_has_total_deduction_right equals true
  definition result.taxpayer_applies_prorrata equals false
  definition result.operation_generates_right_to_deduction equals false
  assertion result.market_value_rule_applies = false
  assertion result.taxable_base = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Letra_A_Equality_Not_Inferior:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Letra_A_Equality_Not_Inferior:
  # Art. 79.cinco, letra a), segunda mitad: «sea inferior» es estricto, así que una contraprestación
  # igual al valor normal de mercado (2.000,00 = 2.000,00) no activa la regla y la base es la
  # pactada, que en este caso coincide en importe: $2,000.00.
  definition result.parties_are_linked equals true
  definition result.stipulated_consideration equals $2,000.00
  definition result.normal_market_value equals $2,000.00
  definition result.recipient_has_total_deduction_right equals false
  definition result.taxpayer_applies_prorrata equals false
  definition result.operation_generates_right_to_deduction equals false
  assertion result.market_value_rule_applies = false
  assertion result.taxable_base = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Letra_A_Above_Market:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Letra_A_Above_Market:
  # Art. 79.cinco, letra a): la contraprestación pactada (3.000,00) es superior al valor normal de
  # mercado (2.000,00), que es el supuesto contrario al que la letra describe, de modo que la regla
  # no se aplica y la base es la pactada, $3,000.00.
  definition result.parties_are_linked equals true
  definition result.stipulated_consideration equals $3,000.00
  definition result.normal_market_value equals $2,000.00
  definition result.recipient_has_total_deduction_right equals false
  definition result.taxpayer_applies_prorrata equals false
  definition result.operation_generates_right_to_deduction equals false
  assertion result.market_value_rule_applies = false
  assertion result.taxable_base = $3,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Letra_B_Met_No_Right:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Letra_B_Met_No_Right:
  # Art. 79.cinco, letra b): «Cuando el empresario profesional ... determine sus deducciones
  # aplicando la regla de prorrata y, tratándose de una operación que no genere el derecho a la
  # deducción, la contraprestación pactada sea inferior al valor normal de mercado». Con prorrata,
  # operación que no genera derecho y 1.000,00 < 2.000,00, la base es $2,000.00. El destinatario
  # tiene aquí derecho a deducir totalmente, para fijar que la letra b) no depende de ese hecho.
  definition result.parties_are_linked equals true
  definition result.stipulated_consideration equals $1,000.00
  definition result.normal_market_value equals $2,000.00
  definition result.recipient_has_total_deduction_right equals true
  definition result.taxpayer_applies_prorrata equals true
  definition result.operation_generates_right_to_deduction equals false
  assertion result.market_value_rule_applies = true
  assertion result.taxable_base = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Letra_B_Above_Market:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Letra_B_Above_Market:
  # Art. 79.cinco, letra b): la letra exige que la contraprestación sea «inferior» al valor normal
  # de mercado, no superior. Con prorrata, operación sin derecho a deducción y 3.000,00 > 2.000,00
  # la letra no se cumple; la letra c) tampoco, porque la operación no genera derecho a deducción.
  # La base es la pactada, $3,000.00.
  definition result.parties_are_linked equals true
  definition result.stipulated_consideration equals $3,000.00
  definition result.normal_market_value equals $2,000.00
  definition result.recipient_has_total_deduction_right equals true
  definition result.taxpayer_applies_prorrata equals true
  definition result.operation_generates_right_to_deduction equals false
  assertion result.market_value_rule_applies = false
  assertion result.taxable_base = $3,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Letra_C_Met_Right:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Letra_C_Met_Right:
  # Art. 79.cinco, letra c): «Cuando el empresario o profesional ... determine sus deducciones
  # aplicando la regla de prorrata y, tratándose de una operación que genere el derecho a la
  # deducción, la contraprestación pactada sea superior al valor normal de mercado». Con prorrata,
  # operación que genera derecho y 3.000,00 > 2.000,00, la base es $2,000.00.
  definition result.parties_are_linked equals true
  definition result.stipulated_consideration equals $3,000.00
  definition result.normal_market_value equals $2,000.00
  definition result.recipient_has_total_deduction_right equals true
  definition result.taxpayer_applies_prorrata equals true
  definition result.operation_generates_right_to_deduction equals true
  assertion result.market_value_rule_applies = true
  assertion result.taxable_base = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Letra_C_Below_Market:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Letra_C_Below_Market:
  # Art. 79.cinco, letra c): la letra exige que la contraprestación sea «superior» al valor normal
  # de mercado. Con prorrata, operación que genera derecho y 1.000,00 < 2.000,00 no se cumple; la
  # letra a) tampoco, porque el destinatario deduce totalmente; la b) tampoco, porque la operación
  # sí genera derecho. La base es la pactada, $1,000.00.
  definition result.parties_are_linked equals true
  definition result.stipulated_consideration equals $1,000.00
  definition result.normal_market_value equals $2,000.00
  definition result.recipient_has_total_deduction_right equals true
  definition result.taxpayer_applies_prorrata equals true
  definition result.operation_generates_right_to_deduction equals true
  assertion result.market_value_rule_applies = false
  assertion result.taxable_base = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Letra_A_Met_With_Prorrata:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Letra_A_Met_With_Prorrata:
  # Las letras se prueban una a una: aquí se cumple solo la a) —sin derecho a deducir totalmente y
  # contraprestación inferior— con prorrata y operación que genera derecho, de modo que la c) no se
  # cumple (1.000,00 no es superior a 2.000,00). La base es $2,000.00 por la letra a).
  definition result.parties_are_linked equals true
  definition result.stipulated_consideration equals $1,000.00
  definition result.normal_market_value equals $2,000.00
  definition result.recipient_has_total_deduction_right equals false
  definition result.taxpayer_applies_prorrata equals true
  definition result.operation_generates_right_to_deduction equals true
  assertion result.market_value_rule_applies = true
  assertion result.taxable_base = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Letra_C_Equality_Not_Superior:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Letra_C_Equality_Not_Superior:
  # Art. 79.cinco, letra c): «superior» es estricto. Con prorrata y operación que genera derecho,
  # una contraprestación igual al valor normal de mercado (2.000,00 = 2.000,00) no activa la regla y
  # la base es la pactada: $2,000.00.
  definition result.parties_are_linked equals true
  definition result.stipulated_consideration equals $2,000.00
  definition result.normal_market_value equals $2,000.00
  definition result.recipient_has_total_deduction_right equals true
  definition result.taxpayer_applies_prorrata equals true
  definition result.operation_generates_right_to_deduction equals true
  assertion result.market_value_rule_applies = false
  assertion result.taxable_base = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Zero_Amounts:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Zero_Amounts:
  # Frontera inferior del umbral `$0`: contraprestación y valor normal de mercado a $0.00, con
  # vinculación y sin derecho a deducir totalmente. La igualdad no es «inferior», así que la regla
  # no se aplica y la base es $0.00.
  definition result.parties_are_linked equals true
  definition result.stipulated_consideration equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.recipient_has_total_deduction_right equals false
  definition result.taxpayer_applies_prorrata equals false
  definition result.operation_generates_right_to_deduction equals false
  assertion result.market_value_rule_applies = false
  assertion result.taxable_base = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_One_Cent_Amounts:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_One_Cent_Amounts:
  # Céntimo por encima del umbral `$0`: las dos magnitudes a $0.01 y en igualdad, así que la regla
  # no se aplica y la base es la contraprestación pactada, $0.01.
  definition result.parties_are_linked equals true
  definition result.stipulated_consideration equals $0.01
  definition result.normal_market_value equals $0.01
  definition result.recipient_has_total_deduction_right equals false
  definition result.taxpayer_applies_prorrata equals false
  definition result.operation_generates_right_to_deduction equals false
  assertion result.market_value_rule_applies = false
  assertion result.taxable_base = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Negative_Not_Linked:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Cinco_Negative_Not_Linked:
  # Clase de entrada `negative_money`: contraprestación pactada negativa literal sin vinculación. La
  # base es la pactada con su signo, -$1,234.56 (ADR 003 §4.1).
  definition result.parties_are_linked equals false
  definition result.stipulated_consideration equals -$1,234.56
  definition result.normal_market_value equals $2,000.00
  definition result.recipient_has_total_deduction_right equals true
  definition result.taxpayer_applies_prorrata equals true
  definition result.operation_generates_right_to_deduction equals true
  assertion result.market_value_rule_applies = false
  assertion result.taxable_base = -$1,234.56
```

## 8. Apartados seis a nueve: operaciones de comisión en nombre propio

| # | `commission_operation_class` | Apartado | pactada | comisión | Cálculo a mano | Esperado |
| :-- | :--- | :--- | ---: | ---: | :--- | ---: |
| 1 | `GoodsFromPrincipalToCommissionAgent` | 79.seis | 10.000,00 | 500,00 | «menos el importe de la comisión»: 10.000,00 − 500,00 | 9.500,00 |
| 2 | `GoodsFromCommissionAgentToPrincipal` | 79.siete | 10.000,00 | 500,00 | «más el importe de la comisión»: 10.000,00 + 500,00 | 10.500,00 |
| 3 | `ServiceRenderedForThirdParty` | 79.ocho | 10.000,00 | 500,00 | «menos el importe de la comisión»: 10.000,00 − 500,00 | 9.500,00 |
| 4 | `ServiceAcquiredForThirdParty` | 79.nueve | 10.000,00 | 500,00 | «más el importe de la comisión»: 10.000,00 + 500,00 | 10.500,00 |
| 5 | `GoodsFromPrincipalToCommissionAgent` | 79.seis | 1.000,00 | 0,00 | comisión nula: 1.000,00 − 0,00 | 1.000,00 |
| 6 | `GoodsFromCommissionAgentToPrincipal` | 79.siete | 1.000,00 | 0,00 | comisión nula: 1.000,00 + 0,00 | 1.000,00 |
| 7 | `ServiceRenderedForThirdParty` | 79.ocho | 1.000,00 | 0,00 | comisión nula: 1.000,00 − 0,00 | 1.000,00 |
| 8 | `ServiceAcquiredForThirdParty` | 79.nueve | 1.000,00 | 0,00 | comisión nula: 1.000,00 + 0,00 | 1.000,00 |
| 9 | `GoodsFromPrincipalToCommissionAgent` | 79.seis | 1.000,00 | 1.000,00 | la comisión absorbe la contraprestación: 1.000,00 − 1.000,00 | 0,00 |
| 10 | `GoodsFromCommissionAgentToPrincipal` | 79.siete | 0,01 | 0,00 | céntimo por encima del umbral `$0` | 0,01 |
| 11 | `GoodsFromPrincipalToCommissionAgent` | 79.seis | −1.234,56 | 100,00 | el signo se conserva: −1.234,56 − 100,00 | −1.334,56 |
| 12 | `ServiceAcquiredForThirdParty` | 79.nueve | 1.000,00 | 1.000,00 | la comisión dobla la contraprestación: 1.000,00 + 1.000,00 | 2.000,00 |

Los cuatro primeros casos comparten contraprestación y comisión para que la única diferencia sea el
signo del precepto: 9.500,00 frente a 10.500,00. El caso 9 es la frontera del umbral `$0` por resta y
el 10 el céntimo por encima. Los casos 5 a 8 fijan que la comisión nula no altera la base en ninguna
de las cuatro operaciones.

```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Seis_Principal_To_Agent_Minus:
  output result scope Iva_base_special_rules.IvaCommissionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Seis_Principal_To_Agent_Minus:
  # Art. 79.seis: «En las transmisiones de bienes del comitente al comisionista en virtud de
  # contratos de comisión de venta en los que el comisionista actúe en nombre propio, la base
  # imponible estará constituida por la contraprestación convenida por el comisionista menos el
  # importe de la comisión». 10.000,00 − 500,00 = 9.500,00.
  definition result.commission_operation_class equals GoodsFromPrincipalToCommissionAgent
  definition result.consideration_agreed_by_commission_agent equals $10,000.00
  definition result.commission_amount equals $500.00
  assertion result.taxable_base = $9,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Siete_Agent_To_Principal_Plus:
  output result scope Iva_base_special_rules.IvaCommissionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Siete_Agent_To_Principal_Plus:
  # Art. 79.siete: «la base imponible estará constituida por la contraprestación convenida por el
  # comisionista más el importe de la comisión». 10.000,00 + 500,00 = 10.500,00, que es el caso
  # simétrico del apartado seis con los mismos dos importes.
  definition result.commission_operation_class equals GoodsFromCommissionAgentToPrincipal
  definition result.consideration_agreed_by_commission_agent equals $10,000.00
  definition result.commission_amount equals $500.00
  assertion result.taxable_base = $10,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Ocho_Service_Rendered_Minus:
  output result scope Iva_base_special_rules.IvaCommissionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Ocho_Service_Rendered_Minus:
  # Art. 79.ocho: «la base imponible de la operación realizada entre el comitente y el comisionista
  # estará constituida por la contraprestación del servicio concertada por el comisionista menos el
  # importe de la comisión». 10.000,00 − 500,00 = 9.500,00.
  definition result.commission_operation_class equals ServiceRenderedForThirdParty
  definition result.consideration_agreed_by_commission_agent equals $10,000.00
  definition result.commission_amount equals $500.00
  assertion result.taxable_base = $9,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Nueve_Service_Acquired_Plus:
  output result scope Iva_base_special_rules.IvaCommissionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Nueve_Service_Acquired_Plus:
  # Art. 79.nueve: «la base imponible de la operación realizada entre el comisionista y el comitente
  # estará constituida por la contraprestación del servicio convenida por el comisionista más el
  # importe de la comisión». 10.000,00 + 500,00 = 10.500,00.
  definition result.commission_operation_class equals ServiceAcquiredForThirdParty
  definition result.consideration_agreed_by_commission_agent equals $10,000.00
  definition result.commission_amount equals $500.00
  assertion result.taxable_base = $10,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Seis_Zero_Commission:
  output result scope Iva_base_special_rules.IvaCommissionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Seis_Zero_Commission:
  # Art. 79.seis con comisión nula: 1.000,00 − 0,00 = 1.000,00. La base es la contraprestación sin
  # recorte, que es la frontera del umbral `$0` en el sustraendo.
  definition result.commission_operation_class equals GoodsFromPrincipalToCommissionAgent
  definition result.consideration_agreed_by_commission_agent equals $1,000.00
  definition result.commission_amount equals $0.00
  assertion result.taxable_base = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Siete_Zero_Commission:
  output result scope Iva_base_special_rules.IvaCommissionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Siete_Zero_Commission:
  # Art. 79.siete con comisión nula: 1.000,00 + 0,00 = 1.000,00.
  definition result.commission_operation_class equals GoodsFromCommissionAgentToPrincipal
  definition result.consideration_agreed_by_commission_agent equals $1,000.00
  definition result.commission_amount equals $0.00
  assertion result.taxable_base = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Ocho_Zero_Commission:
  output result scope Iva_base_special_rules.IvaCommissionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Ocho_Zero_Commission:
  # Art. 79.ocho con comisión nula: 1.000,00 − 0,00 = 1.000,00.
  definition result.commission_operation_class equals ServiceRenderedForThirdParty
  definition result.consideration_agreed_by_commission_agent equals $1,000.00
  definition result.commission_amount equals $0.00
  assertion result.taxable_base = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Nueve_Zero_Commission:
  output result scope Iva_base_special_rules.IvaCommissionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Nueve_Zero_Commission:
  # Art. 79.nueve con comisión nula: 1.000,00 + 0,00 = 1.000,00.
  definition result.commission_operation_class equals ServiceAcquiredForThirdParty
  definition result.consideration_agreed_by_commission_agent equals $1,000.00
  definition result.commission_amount equals $0.00
  assertion result.taxable_base = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Seis_Commission_Equals_Consideration:
  output result scope Iva_base_special_rules.IvaCommissionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Seis_Commission_Equals_Consideration:
  # Art. 79.seis con la comisión igual a la contraprestación: 1.000,00 − 1.000,00 = 0,00. La base es
  # $0.00 porque el cálculo llega ahí solo, no porque el precepto la acote: el art. 79 no tiene
  # cláusula de no negatividad (ADR 003 §4.1).
  definition result.commission_operation_class equals GoodsFromPrincipalToCommissionAgent
  definition result.consideration_agreed_by_commission_agent equals $1,000.00
  definition result.commission_amount equals $1,000.00
  assertion result.taxable_base = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Siete_One_Cent_Consideration:
  output result scope Iva_base_special_rules.IvaCommissionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Siete_One_Cent_Consideration:
  # Céntimo por encima del umbral `$0` en el apartado siete: 0,01 + 0,00 = $0.01.
  definition result.commission_operation_class equals GoodsFromCommissionAgentToPrincipal
  definition result.consideration_agreed_by_commission_agent equals $0.01
  definition result.commission_amount equals $0.00
  assertion result.taxable_base = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Seis_Negative_Consideration:
  output result scope Iva_base_special_rules.IvaCommissionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Seis_Negative_Consideration:
  # Clase de entrada `negative_money`: contraprestación convenida negativa literal. El art. 79.seis
  # resta la comisión sin acotar la base en $0: −1.234,56 − 100,00 = −1.334,56 (ADR 003 §4.1).
  definition result.commission_operation_class equals GoodsFromPrincipalToCommissionAgent
  definition result.consideration_agreed_by_commission_agent equals -$1,234.56
  definition result.commission_amount equals $100.00
  assertion result.taxable_base = -$1,334.56
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Nueve_Commission_Doubles:
  output result scope Iva_base_special_rules.IvaCommissionBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Nueve_Commission_Doubles:
  # Art. 79.nueve con la comisión igual a la contraprestación: 1.000,00 + 1.000,00 = 2.000,00. El
  # apartado suma, no compensa: la base no es la contraprestación sola.
  definition result.commission_operation_class equals ServiceAcquiredForThirdParty
  definition result.consideration_agreed_by_commission_agent equals $1,000.00
  definition result.commission_amount equals $1,000.00
  assertion result.taxable_base = $2,000.00
```

## 9. Apartado diez: oro de inversión aportado por el destinatario cuya adquisición estuvo exenta

| # | emplea oro | adquisición exenta | contraprestación | valor del oro | Cálculo a mano | Esperado |
| :-- | :--- | :--- | ---: | ---: | :--- | ---: |
| 1 | sí | sí | 1.000,00 | 250,00 | 1.000,00 + 250,00 | 1.250,00 |
| 2 | no | sí | 1.000,00 | 250,00 | no se emplea oro aportado por el destinatario: 1.000,00 | 1.000,00 |
| 3 | sí | no | 1.000,00 | 250,00 | la adquisición del oro no estuvo exenta por el art. 140 bis.uno.1.º: 1.000,00 | 1.000,00 |
| 4 | no | no | 1.000,00 | 250,00 | ninguna de las dos condiciones: 1.000,00 | 1.000,00 |
| 5 | sí | sí | 1.000,00 | 0,00 | oro aportado sin valor de mercado: 1.000,00 + 0,00 | 1.000,00 |
| 6 | sí | sí | 0,00 | 100,00 | contraprestación nula: 0,00 + 100,00 | 100,00 |
| 7 | sí | sí | 0,01 | 0,00 | céntimo por encima del umbral `$0`: 0,01 + 0,00 | 0,01 |
| 8 | sí | sí | −1.234,56 | 0,00 | el signo se conserva: −1.234,56 + 0,00 | −1.234,56 |
| 9 | sí | sí | 0,00 | 0,00 | frontera inferior del umbral `$0`: 0,00 + 0,00 | 0,00 |

El precepto añade el valor de mercado del oro «al importe total de la contraprestación», y su
condición doble son el empleo del oro aportado por el destinatario y la exención de su adquisición o
importación por el art. 140 bis.uno.1.º. Los casos 2, 3 y 4 fijan que las dos condiciones son
conjuntivas: con una sola no se añade nada.

```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Diez_Exempt_Gold_Added:
  output result scope Iva_base_special_rules.IvaInvestmentGoldSuppliedBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Diez_Exempt_Gold_Added:
  # Art. 79.diez: «la base imponible resultará de añadir al importe total de la contraprestación, el
  # valor de mercado de dicho oro, determinado en la fecha de devengo del Impuesto».
  # 1.000,00 + 250,00 = 1.250,00.
  definition result.operation_uses_investment_gold_supplied_by_recipient equals true
  definition result.recipient_gold_acquisition_was_exempt equals true
  definition result.consideration_amount equals $1,000.00
  definition result.investment_gold_market_value_at_accrual equals $250.00
  assertion result.taxable_base = $1,250.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Diez_Gold_Not_Supplied_By_Recipient:
  output result scope Iva_base_special_rules.IvaInvestmentGoldSuppliedBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Diez_Gold_Not_Supplied_By_Recipient:
  # Art. 79.diez: la regla exige que «se emplee oro aportado por el destinatario de la operación».
  # Sin ese hecho, y aunque su adquisición hubiera estado exenta, no hay nada que añadir: 1.000,00.
  definition result.operation_uses_investment_gold_supplied_by_recipient equals false
  definition result.recipient_gold_acquisition_was_exempt equals true
  definition result.consideration_amount equals $1,000.00
  definition result.investment_gold_market_value_at_accrual equals $250.00
  assertion result.taxable_base = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Diez_Gold_Acquisition_Not_Exempt:
  output result scope Iva_base_special_rules.IvaInvestmentGoldSuppliedBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Diez_Gold_Acquisition_Not_Exempt:
  # Art. 79.diez: la segunda condición es «cuya adquisición o importación hubiese estado exenta por
  # aplicación de la exención prevista en el apartado uno, número 1.º del artículo 140 bis». Si no
  # estuvo exenta, el valor del oro no se añade: 1.000,00.
  definition result.operation_uses_investment_gold_supplied_by_recipient equals true
  definition result.recipient_gold_acquisition_was_exempt equals false
  definition result.consideration_amount equals $1,000.00
  definition result.investment_gold_market_value_at_accrual equals $250.00
  assertion result.taxable_base = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Diez_Neither_Condition:
  output result scope Iva_base_special_rules.IvaInvestmentGoldSuppliedBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Diez_Neither_Condition:
  # Art. 79.diez sin ninguna de las dos condiciones: la base es la contraprestación, 1.000,00.
  definition result.operation_uses_investment_gold_supplied_by_recipient equals false
  definition result.recipient_gold_acquisition_was_exempt equals false
  definition result.consideration_amount equals $1,000.00
  definition result.investment_gold_market_value_at_accrual equals $250.00
  assertion result.taxable_base = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Diez_Zero_Gold_Market_Value:
  output result scope Iva_base_special_rules.IvaInvestmentGoldSuppliedBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Diez_Zero_Gold_Market_Value:
  # Frontera del umbral `$0` en el oro aportado: valor de mercado de $0.00. 1.000,00 + 0,00 =
  # 1.000,00, que es lo mismo que no aplicar la regla con estos datos y distinto de restar o de
  # duplicar.
  definition result.operation_uses_investment_gold_supplied_by_recipient equals true
  definition result.recipient_gold_acquisition_was_exempt equals true
  definition result.consideration_amount equals $1,000.00
  definition result.investment_gold_market_value_at_accrual equals $0.00
  assertion result.taxable_base = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Diez_Zero_Consideration:
  output result scope Iva_base_special_rules.IvaInvestmentGoldSuppliedBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Diez_Zero_Consideration:
  # Frontera del umbral `$0` en la contraprestación: 0,00 + 100,00 = 100,00. La base es el valor
  # del oro aportado y no el doble ni el valor del oro menos algo.
  definition result.operation_uses_investment_gold_supplied_by_recipient equals true
  definition result.recipient_gold_acquisition_was_exempt equals true
  definition result.consideration_amount equals $0.00
  definition result.investment_gold_market_value_at_accrual equals $100.00
  assertion result.taxable_base = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Diez_One_Cent_Consideration:
  output result scope Iva_base_special_rules.IvaInvestmentGoldSuppliedBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Diez_One_Cent_Consideration:
  # Céntimo por encima del umbral `$0`: 0,01 + 0,00 = $0.01.
  definition result.operation_uses_investment_gold_supplied_by_recipient equals true
  definition result.recipient_gold_acquisition_was_exempt equals true
  definition result.consideration_amount equals $0.01
  definition result.investment_gold_market_value_at_accrual equals $0.00
  assertion result.taxable_base = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Diez_Negative_Consideration:
  output result scope Iva_base_special_rules.IvaInvestmentGoldSuppliedBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Diez_Negative_Consideration:
  # Clase de entrada `negative_money`: contraprestación negativa literal. −1.234,56 + 0,00 =
  # −1.234,56: el signo se conserva y el art. 79.diez no acota la base en $0 (ADR 003 §4.1).
  definition result.operation_uses_investment_gold_supplied_by_recipient equals true
  definition result.recipient_gold_acquisition_was_exempt equals true
  definition result.consideration_amount equals -$1,234.56
  definition result.investment_gold_market_value_at_accrual equals $0.00
  assertion result.taxable_base = -$1,234.56
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Diez_Zero_Both:
  output result scope Iva_base_special_rules.IvaInvestmentGoldSuppliedBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Diez_Zero_Both:
  # Las dos magnitudes a $0.00: 0,00 + 0,00 = $0.00. Es la frontera inferior del umbral `$0` en la
  # única base del artículo que es una suma de dos importes positivos.
  definition result.operation_uses_investment_gold_supplied_by_recipient equals true
  definition result.recipient_gold_acquisition_was_exempt equals true
  definition result.consideration_amount equals $0.00
  definition result.investment_gold_market_value_at_accrual equals $0.00
  assertion result.taxable_base = $0.00
```

## 10. Apartado once: contraprestación en moneda distinta de la española

El precepto: «se aplicará el tipo de cambio vendedor, fijado por el Banco de España, que esté vigente
en el momento del devengo». Es un solo producto, y por ADR 003 §3.c.1 y §3.d.1 se compone en `decimal`
y se convierte a `money` una sola vez.

| # | contraprestación en divisa | tipo vendedor | Cálculo exacto | Esperado |
| :-- | ---: | ---: | :--- | ---: |
| 1 | 1.000,00 | 0,92 | 1.000,00 × 0,92 = 920,00 | 920,00 |
| 2 | 1.000,00 | 1,0 | 1.000,00 × 1 = 1.000,00 | 1.000,00 |
| 3 | 1.000,01 | 0,85 | 1.000,01 × 0,85 = 850,0085 → 850,01 | 850,01 |
| 4 | 10,00 | 0,1005 | 10,00 × 0,1005 = 1,005 → mitad al alza | 1,01 |
| 5 | 1.000,00 | 0,0 | 1.000,00 × 0 = 0,00 | 0,00 |
| 6 | 0,01 | 1,0 | 0,01 × 1 = 0,01 | 0,01 |
| 7 | −1.234,56 | 1,0 | −1.234,56 × 1 = −1.234,56 | −1.234,56 |
| 8 | 999,99 | 1,2345 | 999,99 × 1,2345 = 1.234,487655 → 1.234,49 | 1.234,49 |
| 9 | 0,00 | 0,87 | 0,00 × 0,87 = 0,00 | 0,00 |
| 10 | 1.234,56 | 1,13 | 1.234,56 × 1,13 = 1.395,0528 → 1.395,05 | 1.395,05 |

Los casos 3, 4, 8 y 10 tienen fracción de céntimo: fijan que el producto se redondea una sola vez, al
céntimo más próximo y mitad alejándose de cero. El caso 4 es el que separa el redondeo del
truncamiento —`1,005` da `$1.01` y no `$1.00`— y el 8 el que prueba un tipo con cuatro decimales sin
perder precisión.

```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Once_Selling_Rate_Ninety_Two:
  output result scope Iva_base_special_rules.IvaForeignCurrencyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Once_Selling_Rate_Ninety_Two:
  # Art. 79.once: «se aplicará el tipo de cambio vendedor ... vigente en el momento del devengo».
  # 1.000,00 × 0,92 = 920,00 exactos.
  definition result.consideration_in_foreign_currency equals $1,000.00
  definition result.bank_of_spain_selling_rate_at_accrual equals 0.92
  assertion result.taxable_base = $920.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Once_Rate_One_Is_Identity:
  output result scope Iva_base_special_rules.IvaForeignCurrencyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Once_Rate_One_Is_Identity:
  # Tipo vendedor de 1,0: 1.000,00 × 1 = 1.000,00. El caso fija que el tipo multiplica; la
  # discriminación entre multiplicar y dividir la traen los casos con tipo distinto de uno.
  definition result.consideration_in_foreign_currency equals $1,000.00
  definition result.bank_of_spain_selling_rate_at_accrual equals 1.0
  assertion result.taxable_base = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Once_Fraction_Of_Cent_Rounds_Up:
  output result scope Iva_base_special_rules.IvaForeignCurrencyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Once_Fraction_Of_Cent_Rounds_Up:
  # 1.000,01 × 0,85 = 850,0085: el producto exacto se redondea una sola vez al céntimo y da
  # $850.01, no $850.00.
  definition result.consideration_in_foreign_currency equals $1,000.01
  definition result.bank_of_spain_selling_rate_at_accrual equals 0.85
  assertion result.taxable_base = $850.01
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Once_Half_Cent_Away_From_Zero:
  output result scope Iva_base_special_rules.IvaForeignCurrencyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Once_Half_Cent_Away_From_Zero:
  # Medio céntimo exacto: 10,00 × 0,1005 = 1,005 → $1.01 (mitad alejándose de cero,
  # src/core/fiscal_types.catala_en.md §4). El truncamiento y el redondeo al par darían $1.00.
  definition result.consideration_in_foreign_currency equals $10.00
  definition result.bank_of_spain_selling_rate_at_accrual equals 0.1005
  assertion result.taxable_base = $1.01
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Once_Zero_Rate:
  output result scope Iva_base_special_rules.IvaForeignCurrencyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Once_Zero_Rate:
  # Frontera del umbral `0`: tipo vendedor nulo. 1.000,00 × 0 = $0.00, sin dividir por el tipo.
  definition result.consideration_in_foreign_currency equals $1,000.00
  definition result.bank_of_spain_selling_rate_at_accrual equals 0.0
  assertion result.taxable_base = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Once_One_Cent_Consideration:
  output result scope Iva_base_special_rules.IvaForeignCurrencyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Once_One_Cent_Consideration:
  # Céntimo por encima del umbral `$0`: 0,01 × 1 = $0.01.
  definition result.consideration_in_foreign_currency equals $0.01
  definition result.bank_of_spain_selling_rate_at_accrual equals 1.0
  assertion result.taxable_base = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Once_Negative_Consideration:
  output result scope Iva_base_special_rules.IvaForeignCurrencyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Once_Negative_Consideration:
  # Clase de entrada `negative_money`: contraprestación negativa literal en divisa. −1.234,56 × 1 =
  # −1.234,56: el art. 79.once tampoco acota la base en $0 (ADR 003 §4.1).
  definition result.consideration_in_foreign_currency equals -$1,234.56
  definition result.bank_of_spain_selling_rate_at_accrual equals 1.0
  assertion result.taxable_base = -$1,234.56
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Once_Rate_With_Four_Decimals:
  output result scope Iva_base_special_rules.IvaForeignCurrencyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Once_Rate_With_Four_Decimals:
  # Tipo con cuatro decimales, que es como publica el Banco de España: 999,99 × 1,2345 =
  # 1.234,487655 → $1,234.49. La cadena no se redondea antes del último producto.
  definition result.consideration_in_foreign_currency equals $999.99
  definition result.bank_of_spain_selling_rate_at_accrual equals 1.2345
  assertion result.taxable_base = $1,234.49
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Once_Zero_Consideration:
  output result scope Iva_base_special_rules.IvaForeignCurrencyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Once_Zero_Consideration:
  # Frontera inferior del umbral `$0` en la contraprestación con un tipo no nulo: 0,00 × 0,87 =
  # $0.00.
  definition result.consideration_in_foreign_currency equals $0.00
  definition result.bank_of_spain_selling_rate_at_accrual equals 0.87
  assertion result.taxable_base = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Base_Special_Rules_Art79Once_Thirteen_Percent:
  output result scope Iva_base_special_rules.IvaForeignCurrencyBase

scope Test_Oracle_Iva_Base_Special_Rules_Art79Once_Thirteen_Percent:
  # 1.234,56 × 1,13 = 1.395,0528 → $1.395,05. Un solo producto y un solo redondeo final.
  definition result.consideration_in_foreign_currency equals $1,234.56
  definition result.bank_of_spain_selling_rate_at_accrual equals 1.13
  assertion result.taxable_base = $1,395.05
```

## 11. Clases de entrada declaradas por el ticket

El ticket declara `edge_classes: [negative_money, zero_divisor]` con `edge_classes_strict: true`. Las
dos clases están cubiertas y esta sección deja el índice para que el cruce las encuentre sin recorrer
el fichero:

- **`negative_money`** — importes negativos literales en seis apartados: `-$1,234.56` en
  `Test_Oracle_Iva_Base_Special_Rules_Art79Uno_Negative_Agreed_Amount`,
  `…_Art79Cinco_Negative_Not_Linked`, `…_Art79Seis_Negative_Consideration`,
  `…_Art79Diez_Negative_Consideration` y `…_Art79Once_Negative_Consideration`, más `-$2,500.00` en
  `…_Art79Tres_1_Negative_Acquisition_Base` y el caso `…_Art79Uno_Negative_Agreed_With_Monetary_Part`.
  El esperado de cada uno es el importe con su signo, porque el art. 79 no tiene cláusula de no
  negatividad (ADR 003 §4.1).
- **`zero_divisor`** — los dos divisores que declara `zero_divisor_fields`, `goods_market_value` y
  `services_market_value`, definidos a `$0.00` en
  `Test_Oracle_Iva_Base_Special_Rules_Art79Dos_Zero_Market_Value_Total_Coherent` (precio único
  también nulo: reparto de `$0.00` a `$0.00`),
  `…_Art79Dos_Zero_Market_Value_With_Price` (precio único positivo: error del llamador, las dos bases
  `$0.00`, ADR 022 §1.2) y `…_Art79Dos_Only_Services_Have_Market_Value` (un divisor a cero y el otro
  positivo). En los tres el módulo tiene que devolver un valor definido y no una excepción de
  ejecución.

## 12. Fronteras de los umbrales declarados

El ticket declara dos umbrales: `$0` (importe) y `0` (proporción nula). Un umbral en dinero se prueba
en `$0` y en `$0.01` —el punto inferior sería un importe negativo, que es la clase `negative_money`— y
el cero de la proporción en la suma de valores de mercado nula.

| Umbral | Punto | Caso que lo cubre | Esperado |
| :--- | :--- | :--- | :--- |
| `$0` | `$0.00` | `…_Art79Uno_Zero_Amount` | base `$0.00` |
| `$0` | `$0.01` | `…_Art79Uno_One_Cent_Amount` | base `$0.01` |
| `$0` | `$0.00` | `…_Art79Tres_1_Zero_Acquisition_Base` | base `$0.00` |
| `$0` | `$0.01` | `…_Art79Tres_1_One_Cent_Acquisition_Base` | base `$0.01` |
| `$0` | `$0.00` | `…_Art79Cinco_Zero_Amounts` | base `$0.00` |
| `$0` | `$0.01` | `…_Art79Cinco_One_Cent_Amounts` | base `$0.01` |
| `$0` | `$0.00` | `…_Art79Seis_Commission_Equals_Consideration` | base `$0.00` |
| `$0` | `$0.01` | `…_Art79Siete_One_Cent_Consideration` | base `$0.01` |
| `$0` | `$0.00` | `…_Art79Diez_Zero_Both` | base `$0.00` |
| `$0` | `$0.01` | `…_Art79Diez_One_Cent_Consideration` | base `$0.01` |
| `$0` | `$0.00` | `…_Art79Once_Zero_Consideration` | base `$0.00` |
| `$0` | `$0.01` | `…_Art79Once_One_Cent_Consideration` | base `$0.01` |
| `0` | `0` | `…_Art79Dos_Zero_Market_Value_Total_Coherent` | las dos bases `$0.00` |
| `0` | por encima | `…_Art79Dos_Only_Services_Have_Market_Value` | proporción de bienes 0 y base `$0.00` |
| `0` | tipo de cambio 0 | `…_Art79Once_Zero_Rate` | base `$0.00` |

## 13. Lo que este fichero no prueba, y por qué

- **Art. 79.doce.** La inclusión y exclusión de gastos de los apartados dos y tres del art. 78 se
  aplica **antes** de las reglas especiales: cada *scope* recibe la contraprestación ya ajustada
  (ADR 014 §9), así que el ajuste no es observable desde estas entradas y probarlo aquí sería probar
  el art. 78, que es el ticket `W4-IVA-01`.
- **Escala y «cuota íntegra».** El art. 79 no contiene ninguna escala ni tabla de tipos: fija bases,
  no cuotas. No hay tramo que cerrar ni columna del BOE que comprobar, y la escala del impuesto es de
  otro módulo.
- **Presunción de deterioro total del párrafo final de la regla 3.ª.** El contrato congelado no tiene
  campo para la naturaleza del adquirente; la presunción llega como valor de entrega, que es el caso
  `…_Art79Tres_3_Presumed_Total_Deterioration`.
- **Bienes importados de la regla 1.ª.** El párrafo segundo de la regla 1.ª («Tratándose de bienes
  importados, la base imponible será la que hubiera prevalecido para la liquidación del impuesto a la
  importación») queda subsumido en `acquisition_base_amount`: el llamador entrega el importe que
  prevaleció y el *scope* no distingue el origen del bien.
- **«Que no tengan por objeto o resultado oro de inversión» del apartado diez.** No hay campo en el
  contrato congelado; el llamador lo afirma al invocar el *scope*, que modela el supuesto en que la
  regla se aplica.
- **Las cinco letras de vinculación y las tres condiciones del apartado cinco.** La prueba es la de
  las tres condiciones que el contrato publica en `market_value_rule_applies`; los hechos de las
  letras a) a e) y el «valor normal de mercado» llegan resueltos como datos del llamador (ADR 022,
  dudas del mismo lote, punto 2; ADR 014 §9), porque ni el art. 16 del texto refundido que cita la Ley
  ni esos criterios están fijados en `sources/`.
- **Listas y fechas.** El módulo no tiene listas ni fechas en las entradas, así que las clases
  `empty_and_singleton_list` y `boundary_dates` no las declara el ticket y no se prueban.
- **Nota de la herramienta.** `scripts/check_boundaries.py` lee `test_file`/`test_files` del backlog y
  no `oracle_test_file`, de modo que la cobertura de este fichero no la comprueba ninguna herramienta
  automática (ADR 022, dudas del mismo lote, punto 4). Las fronteras están cubiertas igualmente y la
  sección 12 las indexa para la revisión a mano del cruce.




