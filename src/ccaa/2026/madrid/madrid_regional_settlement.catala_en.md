> Module Madrid_regional_settlement

# W2-M-18 — Cierre de la comunidad: cuota líquida autonómica y modulación del mínimo personal y familiar (arts. 73, 77 y 56.3 LIRPF)

Este módulo cierra la capa autonómica de la Comunidad de Madrid. Recibe las dos cuantías en que el
art. 73 descompone la cuota íntegra autonómica —la de la base liquidable general, que resulta de
aplicar la escala del art. 1 del Decreto Legislativo 1/2010 con la minoración del mínimo autonómico,
y la de la base liquidable del ahorro del art. 76—, las publica sin recalcularlas, las suma y
practica sobre la suma las dos minoraciones del art. 77.1: el 50 por ciento de las deducciones de los
apartados 2 a 5 del art. 68 y el importe de las deducciones autonómicas. El resultado se acota en
`$0` porque el apartado 2 del art. 77 lo manda. El módulo publica además la diferencia entre el
mínimo personal y familiar autonómico y el estatal antes de la modulación, que es el ajuste del
art. 56.3 con el que `Minimo_personal.TotalPersonalAndFamilyAllowance` reconstruye el mínimo del
gravamen autonómico.

Texto literal copiado sin modificar de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (norma
`LIRPF_35_2006` del `sources/MANIFEST.json`, commit
`688dc2066620c95c604b1d2673bcc8e1b8c5386b`, SHA-256
`37c43499c50d45cb82a18330281d91de82840cc4073a2faac854fadf1db07347`). Ninguno de los tres preceptos
figura entre los ocho que `sources/README.md` declara con redacción de efectos 1 de enero de 2027, de
modo que la redacción fijada es la vigente en el ejercicio 2026. La norma madrileña
(`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, commit
`3541f55f01fc55603cde3709eb2757139a51af09`) se cita solo de forma indirecta: su art. 1 trae la escala
de la base general y sus arts. 2 a 2 quater los importes del mínimo autonómico, y todo ello llega ya
calculado desde W2-M-01, de modo que este ticket no lo reproduce.

## Artículo 73 de la LIRPF. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

## Artículo 77 de la LIRPF. Cuota líquida autonómica.

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

- <small>Se modifica el apartado 1 por el art. 1.52 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

- <small>Se modifica el apartado 1 por el art. 27.8 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

- <small>Se modifica el apartado 1, con efectos desde el 1 de enero de 2013, por el art. 1.5 de la Ley 16/2012, de 27 de diciembre. [Ref. BOE-A-2012-15650](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-15650).</small>

- <small>Se modifica por la disposición final 2.12 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5</small>

## Artículo 56.3 de la LIRPF. Mínimo personal y familiar.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

- <small>Se modifica el apartado 3 por la disposición final 2.3 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

## 1. La cuota líquida autonómica y el ajuste del mínimo (MadridRegionalSettlement)

El *scope* es el único del módulo y hace tres cosas. Primero publica las dos cuantías del art. 73 tal
como llegan: la cuota de la base liquidable general del art. 74 —con la especialidad del art. 75— y la
cuota de la base del ahorro del art. 76, que calcula y publica `Madrid_regional_gross_tax` (W2-M-01).
Segundo, resta de su suma las dos minoraciones del art. 77.1: el 50 por ciento del importe total de las
deducciones de los apartados 2 a 5 del art. 68, del que el otro 50 por ciento minora la cuota íntegra
estatal por el art. 67.1.b), y el importe de las deducciones que la Comunidad de Madrid ha establecido
en ejercicio de las competencias de la Ley 22/2009. Tercero, publica la diferencia entre el mínimo
autonómico y el estatal, que es el ajuste con el que el art. 56.3 modula el mínimo.

Ninguna de las dos deducciones se calcula aquí. El 50 por ciento de las deducciones estatales de los
apartados 2 a 5 del art. 68 necesita el importe total ya depurado con los límites y los requisitos de
situación patrimonial de los arts. 69 y 70, que aplica quien calcula cada deducción; las deducciones
autonómicas llegan agregadas porque sus límites, sus requisitos y sus incompatibilidades internas los
resuelve quien compone la lista. Los cuatro importes que entran por los arts. 73 y 77 son, por tanto,
magnitudes legales ya calculadas, y el módulo solo las combina.

```catala-metadata
declaration scope MadridRegionalSettlement:
  # Arts. 73 y 74.1 LIRPF: cuota íntegra autonómica de cada tipo de renta, que
  # calcula Madrid_regional_gross_tax.
  input general_base_regional_gross_tax content money
  input savings_base_regional_gross_tax content money
  # Art. 56.3 LIRPF: mínimo personal y familiar autonómico y estatal.
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Art. 77.1.a) y b) LIRPF: el 50 % de las deducciones de los apartados 2 a 5
  # del art. 68 y el importe de las deducciones autonómicas.
  input article_68_2_to_68_5_deductions content money
  input total_regional_deductions content money
  internal half_of_article_68_2_to_68_5_deductions content decimal
  internal total_deductions_against_regional_gross_tax content decimal
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
  output regional_net_tax_liability content money
  output regional_allowance_adjustment content money
```

```catala
scope MadridRegionalSettlement:
  # Art. 73 LIRPF: las dos cuantías de la cuota íntegra autonómica —la de la base
  # liquidable general, que resulta de aplicar los arts. 74 y 75, y la de la base
  # liquidable del ahorro del art. 76— entran ya calculadas y este scope las
  # publica sin recalcular, porque el art. 73 solo manda sumarlas.
  definition regional_general_gross_tax equals general_base_regional_gross_tax

  definition regional_savings_gross_tax equals savings_base_regional_gross_tax

  # Art. 73 LIRPF: «La cuota íntegra autonómica del Impuesto será la suma de las
  # cuantías resultantes de aplicar los tipos de gravamen […]». Los dos sumandos
  # son importes legales ya redondeados al céntimo, así que la suma no encadena
  # redondeos (ADR 003 §3.c.2).
  definition regional_gross_tax equals
    regional_general_gross_tax + regional_savings_gross_tax

  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones
  # previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». La mitad
  # se compone en `decimal`, como fija la spec congelada, y no se redondea todavía:
  # la mitad de un importe de un céntimo es medio céntimo y ese medio céntimo entra
  # en el único redondeo de la cuota líquida (ADR 003 §3.d.1). El importe total es
  # una entrada de fuera de dominio y se acota en `$0`, porque una deducción
  # negativa aumentaría la cuota líquida en lugar de disminuir la cuota íntegra
  # (ADR 003 §4.1, regla de las deducciones).
  definition half_of_article_68_2_to_68_5_deductions equals
    (decimal of (Money.max of $0, (article_68_2_to_68_5_deductions))) * 50%

  # Art. 77.1.a) y b) LIRPF: la suma que disminuye la cuota íntegra autonómica.
  # `total_regional_deductions` llega agregada del llamador y se acota en `$0` por
  # la misma razón que la mitad anterior (ADR 003 §4.1).
  definition total_deductions_against_regional_gross_tax equals
    half_of_article_68_2_to_68_5_deductions
    + (decimal of (Money.max of $0, (total_regional_deductions)))

  # Art. 77.1 y 77.2 LIRPF: cuota líquida autonómica. Toda la resta se hace en
  # `decimal` y se convierte a `money` una sola vez con `$1.00 * …`
  # (ADR 003 §3.d.1); el suelo de `$0` es el del apartado 2, que prohíbe un
  # resultado negativo.
  definition regional_net_tax_liability equals
    Money.max of $0,
      ($1.00 * ((decimal of regional_gross_tax) - total_deductions_against_regional_gross_tax))

  # Art. 56.3 LIRPF: el mínimo personal y familiar a efectos del gravamen
  # autonómico es la suma de los mínimos de los arts. 57 a 60 «incrementados o
  # disminuidos […] en los importes […] aprobados por la Comunidad Autónoma». La
  # diferencia entre el mínimo autonómico y el estatal antes de la modulación es el
  # ajuste que `Minimo_personal.TotalPersonalAndFamilyAllowance` suma al mínimo
  # estatal para obtener el total. Conserva el signo —«incrementados o disminuidos»
  # admite las dos direcciones— y el art. 56.3 no tiene cláusula de no negatividad
  # para el ajuste (ADR 003 §4.1).
  definition regional_allowance_adjustment equals
    regional_personal_and_family_allowance - state_personal_and_family_allowance
```

## 2. Notas de modelado

1. **Art. 73 — las dos cuantías entran como datos.** `regional_general_gross_tax` y
   `regional_savings_gross_tax` son las cuotas de los arts. 74 y 76 que ya calcula
   `Madrid_regional_gross_tax` (W2-M-01) y el módulo las publica sin recalcular, que es lo único que
   el art. 73 ordena («será la suma»). Se publican por separado y no solo sumadas porque el art. 80.2
   necesita la cuota íntegra de cada tipo de renta para repartir la cuota líquida total: son las
   entradas homónimas de `Filing_obligation_and_modelo100.Modelo100StateReturn`, junto con
   `regional_net_tax_liability` (art. 79). El *scope* no recalcula ni la escala ni el reparto del
   mínimo del art. 56.2: ambos son de W2-M-01.

2. **Art. 77.1.a) — el 50 por ciento se compone en `decimal`, no en `money`.** La mitad del importe
   total de las deducciones de los apartados 2 a 5 del art. 68 no es un importe que la ley mande
   expresar al céntimo: es un factor de la magnitud final que el precepto describe («disminuir la
   cuota íntegra autonómica»), y por eso se arrastra exacta en `decimal` y entra en el único redondeo
   de la cuota líquida (ADR 003 §3.d.1). La diferencia es observable en el medio céntimo: con una
   cuota íntegra de 1.000,00 euros y un importe agregado de 0,01 euros la mitad es 0,005 y la cuota
   líquida es 1.000,00 euros (999,995 redondeado alejándose de cero), mientras que redondear la mitad
   a `money` antes daría 0,01 y 999,99 euros. Las otras dos specs congeladas de la tanda fijan la
   mitad en `money` —`State_deductions` para el art. 67.1.b) estatal (W1-16) y `Galicia_tax_liability`
   para el art. 77.1.a) gallego (W2-GA-15)—, y esa elección no se traslada aquí: la spec de este
   ticket la fija en `decimal` y el medio céntimo se conserva hasta el redondeo final. La mitad de
   esta capa es independiente de la estatal: son dos mitades legales distintas del mismo importe
   total, no dos redondeos de una sola.

3. **Art. 77.1.a) — el 50 por ciento autonómico no se adelanta ni duplica el 50 por ciento estatal.**
   El art. 67.1.b) LIRPF resta el 50 por ciento de las deducciones de los apartados 2 a 5 del art. 68
   de la cuota íntegra **estatal** (`State_deductions.StateTaxDeductions`, W1-16) y el art. 77.1.a) el
   otro 50 por ciento de la **autonómica**; las dos letras hablan del «importe total» del mismo bloque
   de deducciones, de modo que el llamador tiene que pasar a las dos capas el importe íntegro, no la
   mitad ni un importe ya minorado. Por eso `article_68_2_to_68_5_deductions` entra aquí entero y se
   multiplica aquí por el 50 por ciento: si llegara ya minorado en la mitad estatal, la deducción se
   practicaría dos veces y la cuota líquida autonómica quedaría por debajo de la legal. La aritmética
   queda fijada en la sección 3 del fichero de tests del ticket: con una cuota íntegra autonómica de
   6.000,00 euros y 1.000,00 euros
   de deducciones, la cuota líquida autonómica es 5.500,00 euros —la mitad, no la totalidad—, y el
   otro medio millar lo resta la capa estatal por su cuenta.

4. **Art. 77.1.a) — límites de los arts. 69 y 70 ya aplicados.** El precepto remite a «los límites y
   requisitos de situación patrimonial previstos en sus artículos 69 y 70»; esos límites operan sobre
   la base de cada deducción y los aplica el *scope* que la calcula, no el agregado. Re-limitar aquí un
   importe total no tendría siquiera un denominador legal: el art. 69.1 mide la base de cada deducción
   contra la base liquidable del contribuyente, no su suma.

5. **Art. 77.1.b) — las deducciones autonómicas llegan agregadas.** `total_regional_deductions` es una
   suma en `money` de deducciones ya calculadas, cada una con sus límites y con las incompatibilidades
   que el Decreto Legislativo 1/2010 resuelve internamente (sus arts. 4 a 17 bis, con los límites y
   requisitos formales del art. 18). El *scope* no decide qué deducción procede ni en qué orden se
   aplican: recibe el
   importe que el contribuyente aplica, igual que `Galicia_tax_liability` recibirá la lista de la
   suya. La suma la compone el Integrador al fusionar los módulos de deducciones de la tanda, que es
   el reparto que ya fija `docs/wave2_backlog/madrid.json` (`status: pending`).

6. **Acotado en `$0` de las dos deducciones (ADR 003 §4.1, regla de las deducciones).** Las dos
   entradas vienen de fuera de dominio y una de ellas negativa subiría la cuota líquida, que es lo
   contrario de lo que el art. 77.1 manda («disminuir la cuota íntegra»). El ADR 003 §4.1 fija que toda
   deducción en cuota es una minoración y que su importe nunca es negativo, de modo que las dos se
   acotan con `Money.max of $0, (…)` antes de usarlas. No es una excepción a la conservación del signo
   de las bases: afecta a la deducción, no a la base, y está probado con importes negativos
   (`negative_money`) en los tests del ticket.

7. **Art. 77.2 — suelo de la cuota líquida.** `Money.max of $0, (…)` es el literal del apartado 2
   («El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo») y no
   una corrección del módulo. Se aplica sobre el importe ya redondeado: el redondeo puede desplazar un
   céntimo, pero nunca deja pasar un resultado negativo.

8. **Art. 56.3 — el ajuste del mínimo es una diferencia y conserva el signo.** El mínimo del gravamen
   autonómico es la suma de los arts. 57 a 60 modulada por los importes que apruebe la Comunidad
   Autónoma; `Minimo_personal.TotalPersonalAndFamilyAllowance` publica
   `state_personal_and_family_allowance + regional_allowance_adjustment`, de modo que el ajuste tiene
   que ser `regional_personal_and_family_allowance − state_personal_and_family_allowance` para que la
   suma devuelva exactamente el mínimo autonómico. El texto dice «incrementados o disminuidos»: un
   importe negativo reduce el mínimo, y el apartado no tiene cláusula de no negatividad para la
   diferencia —la tiene para los importes del mínimo, que es otra magnitud—, así que no se acota en
   `$0` (ADR 003 §4.1: solo se acota donde la ley lo dice). Los dos sumandos son importes legales ya
   redondeados y la diferencia no encadena redondeos (ADR 003 §3.c.2).

9. **Redondeo: uno solo para la cuota líquida.** La cadena de la cuota líquida
   (`cuota íntegra − 50 % de las deducciones − deducciones autonómicas`) se hace entera en `decimal` y
   se convierte a `money` una sola vez con `$1.00 * …`, que es la regla del ADR 003 §3.d.1 y del
   `AGENTS.md` §5.4. Las otras dos operaciones con `money` del módulo —la suma del art. 73 y la
   diferencia del art. 56.3— son sumas y restas de importes legales ya redondeados al céntimo, el
   supuesto que el ADR 003 §3.c.2 admite sin conversión. `sources/` no fija ninguna regla de redondeo
   para los arts. 56.3, 73 y 77 y el módulo no inventa ninguna.

10. **Precondiciones del llamador.** Las dos cuantías del art. 73 entran ya minoradas por el mínimo
    autonómico del art. 74.1.2.º (o por la especialidad del art. 75) y no pueden ser negativas; si
    llegaran negativas, la cuota líquida se acotaría en `$0` por el apartado 2, pero el error de la
    entrada no se corrige aquí (ADR 003 §4.4: las precondiciones se documentan, no se enmascaran). El
    agregado de deducciones puede superar legítimamente la cuota íntegra: en ese caso el art. 77.2
    lleva el resultado a `$0` y la parte no aplicada no se arrastra a ningún otro ejercicio, porque el
    precepto no prevé remanente.
