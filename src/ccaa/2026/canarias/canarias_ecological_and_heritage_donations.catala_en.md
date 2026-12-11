> Module Canarias_ecological_and_heritage_donations
> Using Fiscal_types

# W2-CA-04 — Donaciones con finalidad ecológica y para el patrimonio histórico de Canarias, con sus requisitos

Las dos deducciones de la cuota íntegra autonómica canaria que gravan el mecenazgo medioambiental y
patrimonial: el 10 por 100 de las donaciones dinerarias puras y simples a las entidades públicas y
sin fines lucrativos que defienden el medio ambiente (art. 3) y el 20 por 100 de las cantidades
donadas para rehabilitar o conservar bienes del patrimonio histórico de Canarias (art. 4). Las dos
comparten los mismos dos topes —el 10 por 100 de la cuota íntegra autonómica y 150 euros por
contribuyente— y los mismos requisitos de certificación (art. 5). Cada `scope` publica su propio
importe; el reparto de la cuota entre deducciones, las incompatibilidades del capítulo y su
aplicación a la cuota líquida autonómica son del ticket de cierre de la comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (`BOC-j-2009-90008`,
commit `7951aeec6dd13c96af46133e271ba20e790e01e2`, norma de Canarias fijada en
`sources/MANIFEST.json`), líneas 128 a 140, 142 a 156 y 207 a 217: Decreto Legislativo 1/2009, de 21
de abril, por el que se aprueba el texto refundido de las disposiciones legales vigentes dictadas por
la Comunidad Autónoma de Canarias en materia de tributos cedidos. Las notas de consolidación se
reproducen tal como acompañan al articulado en el texto fijado y no forman parte de él
(`sources/README.md`). La cuota sobre la que se mide el límite es la del art. 73 de la Ley 35/2006
(`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`).

La `catala-metadata` la congeló el Planner (`docs/wave2_backlog/canarias.json`, ticket `W2-CA-04`,
huella `4e190c676f25c8ce103ff9f508a4069f918c6d5719b8e8b9b456a4b8d44eff40`) y se reproduce aquí completa
y sin cambios:

```catala-metadata
declaration scope CanariasEcologicalDonationsDeduction:
  # Art. 3.1: el 10 por 100 de las donaciones dinerarias puras y simples efectuadas a
  # entidades públicas canarias o a entidades sin fines lucrativos cuya finalidad exclusiva
  # sea la defensa del medio ambiente.
  input donation_amount content money
  # Art. 3.1 y 3.2: el importe no puede exceder del 10 % de la cuota íntegra autonómica ni
  # de 150 euros por contribuyente. En tributación conjunta cada contribuyente aplica su
  # límite individual de 150 euros y el 10 % se calcula sobre la cuota conjunta (Manual de
  # Renta 2025, «Por donaciones con finalidad ecológica»).
  input regional_gross_tax content money
  internal quota_limit content money
  internal annual_limit content money
  internal donation_deduction_before_limits content decimal
  output ecological_donations_deduction content money

declaration scope CanariasHeritageDonationsDeduction:
  # Art. 4.1: el 20 por 100 de las cantidades donadas para la rehabilitación o conservación
  # de bienes del patrimonio histórico de Canarias inscritos en el Registro Canario de
  # Bienes de Interés Cultural o incluidos en el Inventario de Bienes Muebles (art. 5 para
  # los requisitos de certificación).
  input donation_amount content money
  # Art. 4.1 y 4.2: límite del 10 % de la cuota íntegra autonómica y 150 euros por
  # contribuyente, con el mismo reparto en conjunta que la deducción ecológica.
  input regional_gross_tax content money
  internal quota_limit content money
  internal annual_limit content money
  internal donation_deduction_before_limits content decimal
  output heritage_donations_deduction content money
```

Las dos entradas del contrato de cada `scope` son:

- `donation_amount`: art. 3.1 —la donación dineraria pura y simple a una entidad de sus letras a) o
  b)— y art. 4.1 —la cantidad donada para la rehabilitación o conservación de un bien del
  patrimonio histórico canario inscrito o incluido en el Inventario de Bienes Muebles y, si es un
  edificio catalogado, entregada a una entidad de sus letras a) a c). Es el importe ya calificado:
  la naturaleza del donativo, el destino y la condición de la entidad donataria llegan acreditados
  por el llamador junto con los requisitos de certificación del art. 5.
- `regional_gross_tax`: art. 3.1 y 4.1, «el 10 por 100 de la cuota íntegra autonómica». Es la cuota
  íntegra autonómica completa del art. 73 LIRPF —la suma de las cuantías que resultan de aplicar los
  tipos de los arts. 74 y 76 a la base liquidable general y del ahorro—, no una base liquidable, ni
  una de las dos cuotas por separado, ni la cuota líquida, que es posterior a la deducción.

## Decisiones de modelado

1. **El porcentaje es un producto único sobre la donación.** Art. 3.1: «podrán deducirse el 10 por
   100 [...] del importe de las donaciones»; art. 4.1: «podrán deducirse el 20 por 100 [...] de las
   cantidades donadas». La base de la deducción es el importe donado y el módulo multiplica una sola
   vez. El producto se arrastra en `decimal` (es lo que guarda
   `donation_deduction_before_limits`) y se convierte a `money` una única vez, ya después de los dos
   topes, para que el céntimo se redondee solo al final (ADR 003 §3.c.1 y §3.d.1, `AGENTS.md` §5.4).
2. **El límite del 10 por 100 acota la deducción, no la base de la deducción.** El texto dice «con el
   límite del 10 por 100 de la cuota íntegra autonómica», no que la base de la deducción no pueda
   exceder de ese porcentaje: la donación no se recorta en la entrada y lo único que se acota es el
   importe deducible. El tope es un importe legal propio (`quota_limit`) y se compara después del
   producto, en `money` (ADR 003 §3.b).
3. **Los dos topes son acumulativos y la deducción es el menor de los tres importes.** El art. 3.2 y
   el art. 4.2 añaden un tope en euros («El importe de la deducción no podrá exceder de 150 euros»)
   que no sustituye al del apartado 1 ni se prorratea: la deducción es
   `min(porcentaje × donación, 10 % × cuota, 150 euros)`. `Money.min` sobre importes ya en `money` y
   sin `if` encadenados (ADR 003 §3.b).
4. **Los 150 euros son un tope por contribuyente, no por declaración.** El Manual de Renta 2025 lo
   explicita: en tributación conjunta cada contribuyente aplica su límite individual de 150 euros y
   el 10 por 100 se calcula sobre la cuota resultante de la tributación conjunta. El `scope` se
   invoca una vez por contribuyente y recibe la cuota que corresponda a su modalidad de tributación,
   de modo que no necesita ni el número de declarantes ni `FilingMode`: `annual_limit` es la
   constante legal `$150.00` y no se reparte entre cotitulares. Es también la lectura del art. 2.3
   del mismo texto refundido, que imputa a la unidad familiar las deducciones de cada contribuyente
   y refiere sus límites a la cuota íntegra autonómica conjunta.
5. **Suelo en `$0` en los dos topes y en la salida (ADR 003 §4.1).** Una donación negativa o una
   cuota íntegra autonómica negativa son datos fuera de dominio de quien llama (ADR 003 §4.4): una
   deducción en cuota es una minoración y no puede valer menos que cero. El recorte alcanza al
   resultado y al límite de la cuota, no a las entradas, que el módulo no toca.
6. **El módulo no divide: no hay divisor que proteger.** El ticket declara `zero_divisor_fields`
   vacío y el artículo no prorratea la deducción entre cotitulares, ni por meses, ni por miembros de
   una unidad familiar, así que no hace falta la guarda `Integer.max of (…, 1)`. Los ceros que pueden
   colapsar los dos productos —el de la donación y el de la cuota de la que sale el límite— se
   prueban en `$0` y en `$0.01`.
7. **La calificación de la entidad es un dato del llamador.** El fin de defensa y conservación del
   medio ambiente de las letras a) y b) del art. 3.1, la condición de entidad sin fines lucrativos o
   beneficiaria del mecenazgo de la Ley 49/2002 inscrita en los registros canarios, la localización y
   la inscripción del bien del art. 4.1 y la naturaleza de la entidad donataria de sus letras a) a c)
   son condiciones del expediente del contribuyente, no importes: el llamador declara en
   `donation_amount` solo las donaciones que las cumplen (ADR 003 §4.2). La condición temporal
   —donaciones «efectuadas durante el período impositivo»— viaja en el mismo hecho acreditado.
8. **El art. 5 no se comprueba: es un requisito de la base, no un cálculo.** La certificación de la
   entidad donataria con el NIF, la identificación del donante, la fecha y el destino del donativo, la
   irrevocabilidad y la aceptación, y la certificación adicional del proyecto para la deducción del
   art. 4 bis, son exigencias documentales que el llamador acredita. El art. 5 también rige la
   deducción del art. 4 bis, que se modela en el ticket `W2-CA-05`: se transcribe aquí por ser el
   bloque de requisitos de las donaciones de los arts. 3 y 4 y allí no vuelve a modelarse.
9. **Sin `label` ni `exception`.** Cada `scope` tiene una sola regla de cálculo y ninguna hipótesis
   alternativa sobre la misma salida: no hay excepciones que encadenar ni condición negativa alguna
   que silencie un `Conflict` (`AGENTS.md` §1.2). Las entradas fuera de dominio de la nota 5 se
   resuelven con el suelo en `$0`, que es aritmética de la deducción, no una excepción legal.
10. **Las dos deducciones son independientes entre sí y de la deducción estatal.** El art. 3 y el
    art. 4 no se declaran incompatibles —el legislador canario lo hace expresamente en los arts.
    4 ter.3, 14 bis.6, 15 ter.6 y 18.2 y aquí no lo hace—, y cada una lleva sus propios topes; la
    suma de ambas queda sujeta al límite de la cuota íntegra autonómica del art. 18.1, que es del
    ticket de cierre de la comunidad. El art. 68.3 LIRPF tampoco se resta: es una deducción estatal
    con su propio régimen.
11. **Ninguno de los apartados del ADR que nombran Canarias resuelve estos artículos.** El ADR 006 §3
    trata la acumulación de los arts. 16 quater y 16 quinquies sobre las cuotas de la Seguridad Social
    y el ADR 006 §5 interpreta «la base liquidable del contribuyente» del art. 4 ter.2; ninguno de
    los dos preceptos tiene encaje aquí, y los arts. 3 y 4 no nombran la base liquidable ni acumulan
    dos deducciones sobre un mismo gasto.

## Artículo 3. Deducción por donaciones con finalidad ecológica.

1\. Los contribuyentes podrán deducirse el 10 por 100, y con el límite del 10 por 100 de la cuota íntegra autonómica, del importe de las donaciones dinerarias puras y simples efectuadas durante el período impositivo a cualquiera de las siguientes instituciones:

a) Las entidades públicas dependientes de la Comunidad Autónoma de Canarias, cabildos insulares o corporaciones municipales canarias, cuya finalidad sea la defensa y conservación del medio ambiente, quedando afectos dichos recursos al desarrollo de programas de esta naturaleza.

b) Las entidades sin fines lucrativos y las entidades beneficiarias del mecenazgo, reguladas respectivamente en los artículos 2 y 16 de la Ley 49/2002, de 23 de diciembre, de Régimen Fiscal de entidades sin fines lucrativos y de incentivos fiscales al mecenazgo, siempre que su fin exclusivo sea la defensa del medio ambiente y se hallen inscritas en los correspondientes registros de la Comunidad Autónoma de Canarias.

2\. El importe de la deducción no podrá exceder de 150 euros.

- <small>Se modifica por el art. 45.1 de la Ley 4/2012, de 25 de junio. [Ref. BOE-A-2012-9282](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-9282).</small>

- <small>Esta modificación tiene efectos desde el 1 de enero de 2012, según establece la disposición final 9.2.</small>

## Artículo 4. Deducción por donaciones para la rehabilitación o conservación del patrimonio histórico de Canarias.

1\. Los contribuyentes podrán deducirse el 20 por 100, y con el límite del 10 por 100 de la cuota íntegra autonómica, de las cantidades donadas para la rehabilitación o conservación de bienes que se encuentren en el territorio de la Comunidad Autónoma de Canarias que formen parte del patrimonio histórico de Canarias y estén inscritos en el Registro Canario de Bienes de Interés Cultural o incluidos en el Inventario de Bienes Muebles a que se refiere la Ley 4/1999, de 15 de marzo, de Patrimonio Histórico de Canarias; asimismo, cuando se trate de edificios catalogados formando parte de un conjunto histórico de Canarias será preciso que esas donaciones se realicen a favor de cualquiera de las siguientes entidades:

a) Las Administraciones Públicas, así como las entidades e instituciones dependientes de las mismas.

b) La Iglesia católica y las iglesias, confesiones o comunidades religiosas que tengan acuerdos de cooperación con el Estado español.

c) Las fundaciones o asociaciones que, reuniendo los requisitos establecidos en el título II de la Ley 49/2002, de 23 de diciembre, de Régimen Fiscal de entidades sin fines lucrativos y de incentivos fiscales al mecenazgo, incluyan entre sus fines específicos, la reparación, conservación o restauración del patrimonio histórico.

2\. El importe de la deducción no podrá exceder de 150 euros.

- <small>Se modifica por el art. 45.2 de la Ley 4/2012, de 25 de junio. [Ref. BOE-A-2012-9282](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-9282).</small>

- <small>Esta modificación tiene efectos desde el 1 de enero de 2012, según establece la disposición final 9.2.</small>

## Artículo 5. Requisitos para la aplicación de las deducciones anteriores.

La aplicación por el contribuyente de las deducciones previstas en los artículos 3, 4 y 4-bis de este texto refundido exigirá el cumplimiento de los requisitos siguientes:

a) Obtener de la entidad donataria certificación en la que figure, además del número de identificación fiscal y de los datos de identificación personal del donante y de la entidad donataria, fecha y destino del donativo, y su importe, cuando este sea dinerario. Tratándose de donaciones no dinerarias, deberá acreditarse el valor de los bienes donados, mediante certificación expedida por la empresa de base tecnológica beneficiaria, así como los datos identificativos del documento público u otro documento auténtico acreditativo de la entrega del bien o derecho donado.

b) En el caso de la deducción regulada en el artículo 4-bis, cuando el destinatario de la donación sea una entidad o universidad canaria de naturaleza pública, en la certificación expedida a la que se refiere la letra anterior se le incorporará la identificación del proyecto de interés cultural, deportivo investigación o docente. Cuando el donatario tenga naturaleza privada, deberá constar una certificación adicional, expedida por la consejería competente, en la que se haga constar que el citado proyecto es de interés cultural, deportivo de investigación o docente.

c) Constar en la certificación señalada en la letra a) anterior la mención expresa de que la donación se haya efectuado de manera irrevocable y de que la misma se ha aceptado. La revocación de la donación determinará la obligación de ingresar las cuotas correspondientes a los beneficios disfrutados en el periodo impositivo del ejercicio en el que dicha revocación se produzca, sin perjuicio de los intereses de demora que procedan.

- <small>Se modifica, con efectos desde el 1 de enero de 2017, por la disposición final 8.3 de la Ley 7/2017, de 27 de diciembre. [Ref. BOE-A-2018-1684](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-1684)</small>

El art. 5 no añade ni un porcentaje ni un tope: sus tres letras son requisitos de acreditación que el
llamador incorpora al importe donado (nota 8). Cada uno de los dos artículos concede un porcentaje de
la donación con dos topes acumulativos, y el menor de los tres importes es la deducción (notas 1 a 4).

```catala
scope CanariasEcologicalDonationsDeduction:
  # Art. 3.1: «podrán deducirse el 10 por 100 [...] del importe de las donaciones». Un solo
  # producto sobre la base de la deducción (nota 1), arrastrado en `decimal` y redondeado una única
  # vez al convertirlo a `money` después de los dos topes (ADR 003 §3.c.1 y §3.d.1).
  definition donation_deduction_before_limits equals
    (decimal of donation_amount) * 10%

  # Art. 3.1: «con el límite del 10 por 100 de la cuota íntegra autonómica». La cuota es la íntegra
  # autonómica completa del art. 73 LIRPF (nota 2), el tope es un importe legal propio y se acota en
  # `$0` (ADR 003 §3.b y §4.1).
  definition quota_limit equals
    Money.max of $0, (regional_gross_tax * 10%)

  # Art. 3.2: «El importe de la deducción no podrá exceder de 150 euros», tope por contribuyente que
  # no se prorratea (nota 4).
  definition annual_limit equals
    $150.00

  # Art. 3.1 y 3.2: el menor de los tres importes legales es acumulativo (nota 3), la deducción es una
  # minoración y nunca negativa, y la conversión de la cadena `decimal` a `money` ocurre aquí, una
  # sola vez (ADR 003 §3.c.1, §3.d.1 y §4.1).
  definition ecological_donations_deduction equals
    Money.max of $0,
      (Money.min of ($1.00 * donation_deduction_before_limits),
        (Money.min of quota_limit, (annual_limit)))
```

```catala
scope CanariasHeritageDonationsDeduction:
  # Art. 4.1: «podrán deducirse el 20 por 100 [...] de las cantidades donadas». Un solo producto sobre
  # la base de la deducción (nota 1), en `decimal` y con un único redondeo al pasar a `money`
  # después de los topes (ADR 003 §3.c.1 y §3.d.1).
  definition donation_deduction_before_limits equals
    (decimal of donation_amount) * 20%

  # Art. 4.1: «con el límite del 10 por 100 de la cuota íntegra autonómica», la misma cuota íntegra
  # autonómica completa del art. 73 LIRPF que en el art. 3 (nota 2), acotada en `$0` (ADR 003 §4.1).
  definition quota_limit equals
    Money.max of $0, (regional_gross_tax * 10%)

  # Art. 4.2: «El importe de la deducción no podrá exceder de 150 euros», el mismo tope por
  # contribuyente del art. 3.2 (nota 4).
  definition annual_limit equals
    $150.00

  # Art. 4.1 y 4.2: el menor de los tres importes legales, con el suelo `$0` y una sola conversión de
  # la cadena `decimal` a `money` (ADR 003 §3.b, §3.d.1 y §4.1; notas 3 y 5).
  definition heritage_donations_deduction equals
    Money.max of $0,
      (Money.min of ($1.00 * donation_deduction_before_limits),
        (Money.min of quota_limit, (annual_limit)))
```
