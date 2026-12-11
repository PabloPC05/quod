> Module Canarias_tax_liability
> Using Fiscal_types
> Using Canarias_scale
> Using Canarias_deduction_limits
> Using Canarias_home_works_deductions

# Ley 35/2006 (LIRPF), arts. 56.3, 73 y 77, y Decreto Legislativo 1/2009 (Canarias), arts. 14 quater, 18 y 18 quater. Cierre de la comunidad: cuota líquida autonómica y modulación del mínimo personal y familiar

Cierre de la capa autonómica canaria. El *scope* publica las cinco magnitudes con las que la
comunidad entrega su cuota al Modelo 100: el ajuste del mínimo personal y familiar del art. 56.3
LIRPF —la diferencia entre el mínimo autonómico del art. 18 quater del Decreto Legislativo 1/2009 y
el mínimo estatal antes de la modulación—, las dos cuotas íntegras del art. 73 LIRPF, su suma y la
cuota líquida autonómica del art. 77 LIRPF, que disminuye la cuota íntegra en el 50 por ciento de las
deducciones de los apartados 2, 3, 4 y 5 del art. 68 y en el importe de las deducciones autonómicas
del capítulo, con el suelo del art. 77.2.

Texto literal copiado sin modificar de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (Ley 35/2006,
de 28 de noviembre, texto consolidado fijado en `sources/MANIFEST.json`) y de
`sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (Decreto Legislativo 1/2009, de 21 de abril, por el
que se aprueba el Texto Refundido de las disposiciones legales vigentes dictadas por la Comunidad
Autónoma de Canarias en materia de tributos cedidos, commit
`7951aeec6dd13c96af46133e271ba20e790e01e2`). Ninguno de los artículos 56, 73 y 77 LIRPF figura entre
los preceptos con redacción de efectos 1 de enero de 2027 que enumera `sources/README.md`, y la norma
canaria fijada está consolidada a 1 de enero de 2026 sin redacción de 2027 que aislar: el texto de
`2026/` es el vigente durante el ejercicio 2026. Las notas de consolidación `<small>` que cierran los
artículos se transcriben como viñetas, sin entrar en el modelo: no forman parte del texto articulado
y una línea que empieza por `>` es una directiva de módulo en el modo literario de Catala.

La cuota íntegra autonómica no se recalcula aquí: la publican los arts. 18 bis, 56.2 y 73 a 76 LIRPF
en `Canarias_scale.CanariasGrossTax` (W2-CA-01), que este *scope* invoca como sub-*scope* con las dos
bases liquidables, el mínimo autonómico y los dos datos del art. 75. Los dos límites del capítulo los
aplican sus módulos: el 15 por 100 del art. 14 quater sobre las deducciones de los arts. 6, 14, 14 bis
y 14 ter, `Canarias_home_works_deductions.CanariasHousingDeductionsCap` (W2-CA-07), y el tope de la
cuota íntegra del art. 18.1 sobre la suma de las deducciones del capítulo,
`Canarias_deduction_limits.CanariasDeductionsTotalLimit` (W2-CA-03). El ajuste del art. 56.3 lo
consume `Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11) y las cuatro magnitudes de cuota son
`input` de `Filing_obligation_and_modelo100.Modelo100StateReturn` (W1-20).

Decisiones de modelado que la letra de los preceptos no cierra y que se aplican aquí:

1. **El ajuste del art. 56.3 es una diferencia con signo, sin recorte.** El art. 56.3 forma el mínimo
   personal y familiar con los mínimos de los arts. 57 a 60 LIRPF «incrementados o disminuidos a
   efectos de cálculo del gravamen autonómico en los importes que [...] hayan sido aprobados por la
   Comunidad Autónoma», y el art. 18 quater del Decreto Legislativo 1/2009 es esa aprobación: fija
   las cuantías canarias en lugar de las estatales. El ajuste es
   `regional_personal_and_family_allowance − state_personal_and_family_allowance` y no se acota a
   `$0`, porque el precepto admite el aumento y la disminución y el signo es el dato que el mínimo
   estatal modulado necesita.

2. **El 50 por ciento del art. 77.1.a) se compone en `decimal` y se convierte a `money` una sola
   vez.** El porcentaje es un único producto sobre un importe legal y la spec congelada lleva su
   resultado en `money`; la composición en `decimal` deja el producto exacto y el único redondeo es la
   conversión final (ADR 003 §3.c.1, §3.d.1 y `rounding_notes` del ticket), al céntimo más próximo y
   el medio céntimo alejándose de cero (`src/core/fiscal_types.catala_en.md` §4): `0,01 × 50 % =
   0,005 → 0,01`. El otro 50 por ciento lo resta el art. 67.1.b) a la cuota íntegra estatal
   (`State_deductions`, W1-16); los dos *scope* reciben el agregado del llamador y cada uno aplica la
   mitad de su precepto.

3. **La cuota líquida disminuye la cuota íntegra completa del art. 73, no cada cuota por separado.**
   El art. 77.1 manda disminuir «la cuota íntegra autonómica», que el art. 73 define como la suma de
   las dos cuantías, así que la resta se hace una sola vez sobre `regional_gross_tax` y no sobre la
   cuota de cada tipo de renta. Las dos cuotas por tipo se publican porque las necesita el art. 80.2
   (ADR 003 §3.e.5).

4. **El suelo del art. 77.2 se modela con `label` y `exception`.** La regla base del apartado 1 lleva
   `label regional_net_tax_liability_rule_art_77_1` y el apartado 2 la exceptúa cuando el resultado es
   negativo, igual que el art. 67.2 en `StateNetTaxLiability` y que los cierres de Andalucía
   (`W2-AN-12`) y Galicia (`W2-GA-15`). No se escribe como condición negativa de la regla base
   (`AGENTS.md` §1.2): el apartado 2 es un supuesto de hecho propio —«el resultado [...] no podrá ser
   negativo»— con su consecuencia propia, cero.

5. **El tope del art. 18.1 recae sobre la lista completa del capítulo y el 50 por ciento del art. 68
   queda fuera.** El art. 18.1 limita «la suma de las deducciones previstas en este capítulo», es
   decir, las autonómicas —las cuatro del art. 14 quater ya recortadas por su propio límite conjunto
   del 15 por 100 y el resto de deducciones del capítulo—, y no las deducciones estatales del art. 68,
   que el art. 77.1.a) minora por su propio precepto. Por eso `regional_deductions` se compone con las
   deducciones ya aplicadas de la vivienda más `other_regional_deductions`, y el 50 por ciento del
   art. 68 resta después, sin pasar por el tope; el único límite que le queda es el suelo del
   apartado 2.

6. **La lista de deducciones entra con las incompatibilidades resueltas (ADR 004 §2 y ADR 006 §3).**
   Las deducciones autonómicas canarias son incompatibles entre sí en varios supuestos —arts. 4 ter.3,
   14 bis.6, 15 ter.6 y 18.2— y la elección es del contribuyente; el llamador aporta la lista de las
   que aplica, con `$0` en las que no y con los importes ya repartidos cuando la ley prorratea. El
   cierre no puede elegir entre incompatibles por su cuenta porque no conoce las circunstancias que
   las excluyen. El art. 18.2 recorta a las deducciones sobre «un mismo bien» y el ADR 006 §3 resuelve
   que las cuotas de la Seguridad Social de la empleada del hogar no lo son: las dos deducciones de
   los arts. 16 quater.4 y 16 quinquies son compatibles y cada una llega aquí con su propio tope.

7. **Ninguna deducción fuera de dominio puede subir la cuota (ADR 003 §4.1).** El agregado del art. 68
   se acota en `$0` antes del 50 por ciento, para que un importe negativo no **aumente** la cuota. Los
   dos topes del capítulo acotan cada sumando por su cuenta en sus módulos —el 15 por 100 del art. 14
   quater y el art. 18.1 acotan en `$0` el límite y cada deducción—, de modo que este *scope* no
   repite el acotado de la lista: la suma que resta de la cuota llega ya aplicada.

8. **Precondiciones del llamador (ADR 003 §4.4).** Las dos bases liquidables son las de los arts. 50.1
   y 50.2 LIRPF (W1-14) y la general puede llegar negativa (arts. 48.a y 50.3): `Canarias_scale` la
   acota en el reparto del mínimo del art. 56.2 y `Fiscal_math.ProgressiveScale` no grava por debajo de
   `$0`, de modo que una base negativa da cuota cero y el suelo del art. 77.2 deja la cuota líquida en
   `$0`. Un mínimo autonómico negativo o un agregado de deducciones fuera de contrato son errores de
   quien llama y no se corrigen aquí: el módulo solo acota lo que la ley manda acotar.

## Artículo 56. Mínimo personal y familiar (LIRPF)

1\. El mínimo personal y familiar constituye la parte de la base liquidable que, por destinarse a satisfacer las necesidades básicas personales y familiares del contribuyente, no se somete a tributación por este Impuesto.

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

- <small>Se modifica el apartado 3 por la disposición final 2.3 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

## Artículo 73. Cuota íntegra autonómica (LIRPF)

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

## Artículo 77. Cuota líquida autonómica (LIRPF)

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

- <small>Se modifica el apartado 1 por el art. 1.52 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

- <small>Se modifica el apartado 1 por el art. 27.8 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

- <small>Se modifica el apartado 1, con efectos desde el 1 de enero de 2013, por el art. 1.5 de la Ley 16/2012, de 27 de diciembre. [Ref. BOE-A-2012-15650](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-15650).</small>

- <small>Se modifica por la disposición final 2.12 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5</small>

## Artículo 18 quater. Mínimo del contribuyente y por descendientes, ascendientes y discapacidad (Canarias)

Uno. Mínimo del contribuyente.

Para el cálculo del gravamen autonómico de la Comunidad Autónoma de Canarias se aplicarán los siguientes importes de mínimo del contribuyente en sustitución de los establecidos en el artículo 57 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio:

a) El mínimo del contribuyente será, con carácter general, de 5.606 euros anuales.

b) Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.162 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.414 euros anuales.

Dos. Mínimo por descendientes.

Para el cálculo del gravamen autonómico de la Comunidad Autónoma de Canarias se aplicarán los siguientes importes de mínimo por descendientes en sustitución de los establecidos en el artículo 58 de la Ley 35/2006, de 28 de noviembre:

a) 2.424 euros anuales por el primer descendiente que genere derecho a la aplicación del mínimo por descendientes.

b) 2.727 euros anuales por el segundo.

c) 4.040 euros anuales por el tercero.

d) 4.545 euros anuales por el cuarto y siguientes.

Cuando el descendiente sea menor de 3 años, la cuantía que corresponda al mínimo por descendientes, de las indicadas en este artículo, se aumentará en 2.828 euros anuales.

Tres. Mínimo por ascendientes.

Para el cálculo del gravamen autonómico de la Comunidad Autónoma de Canarias se aplicarán los siguientes importes de mínimo por ascendientes en sustitución de los establecidos en el artículo 59 de la Ley 35/2006, de 28 de noviembre:

a) 1.162 euros anuales por cada ascendiente que genere derecho a la aplicación del mínimo por ascendientes.

b) Cuando el ascendiente sea mayor de 75 años, el mínimo a que se refiere la letra anterior se aumentará en 1.414 euros anuales.

Cuatro. Mínimo por discapacidad.

Para el cálculo del gravamen autonómico de la Comunidad Autónoma de Canarias se aplicarán los siguientes importes de mínimo por discapacidad en sustitución de los establecidos en el artículo 60 de la Ley 35/2006, de 28 de noviembre:

a) El mínimo por discapacidad del contribuyente será de 3.030 euros anuales cuando sea una persona que acredite un grado de discapacidad igual o superior al 33 % y 9.090 euros anuales cuando sea una persona con discapacidad y acredite un grado de discapacidad igual o superior al 65 %.

b) Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.030 euros anuales cuando acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 %.

c) El mínimo por discapacidad de ascendientes o descendientes será de 3.030 euros anuales por cada uno de los descendientes o ascendientes que generen derecho a la aplicación del mínimo al que se refieren los artículos 58 y 59 de la Ley 35/2006, de 28 de noviembre, que sean personas con discapacidad, cualquiera que sea su edad. El mínimo será de 9.090 euros anuales, por cada uno de ellos que acrediten un grado de discapacidad igual o superior al 65 %.

d) Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.030 euros anuales por cada ascendiente o descendiente que acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 %.

- <small>Se añade, con efectos desde el 1 de enero de 2024, por la disposición final 10.24 de la Ley 5/2024, de 26 de diciembre. [Ref. BOE-A-2025-4913](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-4913)</small>

- <small>Redactado conforme al apartado tercero de la corrección de errores publicada en el BOC núm. 38, de 24 de febrero de 2025. [Ref. BOE-A-2025-5521](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-5521)</small>

## Artículo 18. Límites (Canarias)

1\. La suma de las deducciones previstas en este capítulo aplicadas sobre la cuota íntegra autonómica en ningún caso podrá superar el importe de la misma.

2\. Sobre un mismo bien, por parte de un mismo contribuyente, no se podrá aplicar más de una de las deducciones previstas en el presente capítulo.

3\. Las bases de las deducciones a la cuota íntegra autonómica reguladas en el presente texto refundido, se minorarán en el importe de las ayudas concedidas por las Administraciones Públicas en el periodo impositivo de que se trate, que cubran la totalidad o parte de los gastos que dan derecho a la deducción.

Lo establecido en este apartado será aplicable cuando la ayuda tenga la consideración de renta exenta a los efectos del Impuesto sobre la Renta de las Personas Físicas.

- <small>Se modifica, con efectos desde el 1 de enero de 2024, por el art. 1.4 del Decreto-ley 1/2025, de 3 de febrero. [Ref. BOE-A-2025-7592](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-7592)</small>

- <small>Se modifica, con efectos desde el 1 de enero de 2024, por la disposición final 10.22 de la Ley 5/2024, de 26 de diciembre. [Ref. BOE-A-2025-4913](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-4913)</small>

- <small>Se modifica por el art. 45.11 de la Ley 4/2012, de 25 de junio. [Ref. BOE-A-2012-9282](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-9282).</small>

- <small>Esta modificación tiene efectos desde el 1 de enero de 2012, según establece la disposición final 9.2.</small>

## Artículo 14 quater. Límite en las deducciones de los artículos 6, 14, 14-bis y 14-ter (Canarias)

El importe de las deducciones previstas en los artículos 6, 14, 14-bis y 14-ter del presente texto refundido no podrá superar el 15 por 100 de la cuota íntegra autonómica.

- <small>Se añade, con efectos desde el 1 de enero de 2017, por la disposición final 8.12 de la Ley 7/2017, de 27 de diciembre. [Ref. BOE-A-2018-1684](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-1684)</small>

## El `scope` del ticket

La `catala-metadata` es la spec congelada por el Planner (`docs/wave2_backlog/canarias.json`, ticket
`W2-CA-18`, huella `31317c5bf536c64c3dbcb4b3fb4827379c38a70a575b26d05d8ad17e40e1d7d5`) y se reproduce
aquí completa y sin cambios, con los tres sub-*scope* que el esqueleto traía comentados.

```catala-metadata
declaration scope CanariasTaxLiability:
  # Art. 56.3 LIRPF y art. 18 quater: mínimo personal y familiar autonómico y mínimo estatal
  # antes de la modulación; su diferencia es el ajuste del art. 56.3.
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Arts. 50 y 56.2 LIRPF: bases liquidables general y del ahorro (W1-14).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en
  # los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % ya lo resta el art.
  # 67.1.b) a la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 14 quater: deducciones de los arts. 6, 14, 14 bis y 14 ter, en ese orden, con sus
  # propios límites ya aplicados por sus módulos.
  input housing_deductions content list of money
  # Art. 77.1.b) LIRPF: el resto de deducciones autonómicas del capítulo I del título II que
  # el contribuyente aplica, cada una con sus límites y con las incompatibilidades resueltas
  # por quien llama.
  input other_regional_deductions content list of money
  internal regional_half_of_article_68_deductions content money
  internal applied_housing_deductions_total content money
  internal regional_deductions content list of money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  gross_tax_scope scope Canarias_scale.CanariasGrossTax
  housing_cap_scope scope Canarias_home_works_deductions.CanariasHousingDeductionsCap
  total_limit_scope scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
  output regional_net_tax_liability content money
```

```catala
scope CanariasTaxLiability:
  # Art. 73 LIRPF: la cuota íntegra autonómica es la que calculan los arts. 18 bis, 56.2 y 73 a 76
  # LIRPF en Canarias_scale.CanariasGrossTax (W2-CA-01), que recibe las dos bases liquidables, el
  # mínimo autonómico del art. 18 quater y los dos datos del art. 75.
  definition gross_tax_scope.general_taxable_base equals
    general_taxable_base
  definition gross_tax_scope.savings_taxable_base equals
    savings_taxable_base
  definition gross_tax_scope.regional_personal_and_family_allowance equals
    regional_personal_and_family_allowance
  definition gross_tax_scope.food_annuities_to_children equals
    food_annuities_to_children
  definition gross_tax_scope.children_entitled_to_descendants_allowance equals
    children_entitled_to_descendants_allowance

  # Art. 73: «la suma de las cuantías resultantes de aplicar los tipos de gravamen [...] a la base
  # liquidable general y del ahorro, respectivamente». Cada cuota se publica por separado porque el
  # art. 80.2 LIRPF las necesita para diferenciar el tipo de cada tipo de renta (ADR 003 §3.e.5).
  definition regional_general_gross_tax equals
    gross_tax_scope.regional_general_gross_tax

  definition regional_savings_gross_tax equals
    gross_tax_scope.regional_savings_gross_tax

  # Art. 73: la cuota íntegra autonómica es la suma de las dos cuantías; la del módulo de la escala
  # ya es esa suma y aquí no se recalcula.
  definition regional_gross_tax equals
    gross_tax_scope.regional_gross_tax

  # Art. 56.3 LIRPF y art. 18 quater: el mínimo personal y familiar del gravamen autonómico se
  # «incrementa o disminuye» respecto del estatal en los importes que aprueba la Comunidad Autónoma.
  # El ajuste es la diferencia, con su signo y sin recorte.
  definition regional_allowance_adjustment equals
    regional_personal_and_family_allowance - state_personal_and_family_allowance

  # Art. 77.1.a): «El 50 por ciento del importe total de las deducciones previstas en los apartados
  # 2, 3, 4 y 5 del artículo 68 de esta Ley». El producto se compone en `decimal` y se convierte a
  # `money` una sola vez (ADR 003 §3.c.1 y §3.d.1). Una deducción es una minoración: el agregado se
  # acota en $0 para que un importe fuera de dominio no la aumente (ADR 003 §4.1).
  definition regional_half_of_article_68_deductions equals
    Money.max of $0,
      ($1.00 * (50% * (decimal of article_68_2_to_68_5_deductions)))

  # Art. 14 quater: el límite conjunto del 15 por 100 de la cuota íntegra autonómica sobre las
  # deducciones de los arts. 6, 14, 14 bis y 14 ter lo aplica
  # Canarias_home_works_deductions.CanariasHousingDeductionsCap (W2-CA-07), con el reparto a prorrata
  # del ADR 006 §4. Aquí solo se le entregan la lista y la cuota íntegra.
  definition housing_cap_scope.housing_deductions equals
    housing_deductions
  definition housing_cap_scope.regional_gross_tax equals
    regional_gross_tax

  # Art. 14 quater: el importe que se aplica contra la cuota es la suma de las cuatro deducciones ya
  # recortadas por el tope del 15 por 100.
  definition applied_housing_deductions_total equals
    housing_cap_scope.applied_housing_deductions_total

  # Art. 18.1 y art. 77.1.b): la lista completa del capítulo, en el orden de los arts. 6, 14, 14 bis y
  # 14 ter —ya aplicados por su propio límite conjunto— y el resto de deducciones autonómicas que el
  # contribuyente aplica. Las deducciones estatales del art. 68 no entran en esta lista: el art. 18.1
  # limita «las deducciones previstas en este capítulo» (nota 5).
  definition regional_deductions equals
    (housing_cap_scope.applied_housing_deductions ++ other_regional_deductions)

  # Art. 18.1: «La suma de las deducciones previstas en este capítulo aplicadas sobre la cuota íntegra
  # autonómica en ningún caso podrá superar el importe de la misma». El tope lo aplica
  # Canarias_deduction_limits.CanariasDeductionsTotalLimit (W2-CA-03) sobre la lista completa.
  definition total_limit_scope.regional_deductions equals
    regional_deductions
  definition total_limit_scope.regional_gross_tax equals
    regional_gross_tax

  # Art. 18.1: el importe que de verdad se resta de la cuota es la suma de la lista si cabe y la cuota
  # íntegra si no cabe.
  definition regional_deductions_total equals
    total_limit_scope.applied_regional_deductions_total

  # Art. 77.1: «disminuir la cuota íntegra autonómica en la suma de: a) [...] b) [...]».
  definition regional_net_tax_liability_before_floor equals
    regional_gross_tax
      - regional_half_of_article_68_deductions
      - regional_deductions_total

  # Art. 77.1: la cuota líquida autonómica.
  label regional_net_tax_liability_rule_art_77_1
  definition regional_net_tax_liability equals
    regional_net_tax_liability_before_floor

  # Art. 77.2: «El resultado de las operaciones a que se refiere el apartado anterior no podrá ser
  # negativo».
  label non_negative_rule_art_77_2
  exception regional_net_tax_liability_rule_art_77_1
  definition regional_net_tax_liability
  under condition regional_net_tax_liability_before_floor < $0
  consequence equals $0
```

## Notas de modelado

1. **Contratos de los tres sub-*scope*.** `gross_tax_scope` recibe las cinco entradas de
   `Canarias_scale.CanariasGrossTax`: las dos bases liquidables (W1-14), el mínimo autonómico
   (W2-CA-02) y los dos datos del art. 75 LIRPF; no se le pasa el mínimo estatal, porque el art. 56.3
   no modula el mínimo que grava la escala autonómica, solo explica la diferencia entre las dos
   cuantías. `housing_cap_scope` recibe la lista del art. 14 quater y la cuota íntegra del art. 73, que
   es la base del 15 por 100. `total_limit_scope` recibe la lista completa del capítulo y la misma
   cuota íntegra, que es el techo del art. 18.1. Los tres se alimentan de `regional_gross_tax`, la
   suma del art. 73, de modo que la resta del art. 77.1 se hace una sola vez sobre la cuota completa.

2. **Redondeo (ADR 003 §3.c.2, §3.d.1 y `AGENTS.md` §5.4).** Las cuotas íntegras y el ajuste son
   sumas y restas de importes legales que la escala ya devuelve al céntimo; el 50 por ciento es un
   único producto compuesto en `decimal` con un solo redondeo en la conversión a `money`; y la suma de
   la lista del capítulo la hacen los módulos del 15 por 100 y del art. 18.1 sobre céntimos ya
   redondeados. No hay ninguna otra cadena con dos productos o divisiones que arrastrar.

3. **Frontera de `$0` del art. 77.2.** El suelo se prueba en `$0.00` exacto
   (`Test_W2CA18_Coder_Suelo_Cero_Art_77_2`), un céntimo por encima
   (`Test_W2CA18_Coder_Suelo_Cero_Un_Centimo_Por_Encima`) y un céntimo por debajo
   (`Test_W2CA18_Coder_Suelo_Cero_Por_Debajo`); el punto inferior negativo no es una cuota líquida,
   sino el supuesto que el apartado 2 recorta.

4. **Frontera del 15 por 100 del art. 14 quater.** Con una cuota íntegra autonómica de 900,00 euros el
   límite son 135,00 euros y el bloque de la vivienda se prueba en 134,99, 135,00 y 135,01
   (`Test_W2CA18_Coder_Limite_15_Por_Ciento_*`): por debajo y en el límite se aplica lo declarado y un
   céntimo por encima el tope lo recorta a 135,00.

5. **Clases de entrada del ticket.** `negative_money`: el agregado del art. 68, las deducciones
   autonómicas y la base liquidable general se prueban negativos. `empty_and_singleton_list`: las dos
   listas se prueban vacías y con un solo importe. `zero_divisor`: la base liquidable general se prueba
   en `$0.00` y en `$0.01`, que son los dos puntos del divisor del art. 56.2 y del tipo medio del
   art. 74.2.

6. **Medio céntimo del art. 77.1.a).** `0,01 × 50 % = 0,005` se redondea a `$0.01` —alejándose de
   cero—, de modo que una deducción de un céntimo minora la cuota en un céntimo y no en cero
   (`Test_W2CA18_Coder_Medio_Centimo_Art_77_1_a`); `0,05 × 50 % = 0,025` da `$0.03` y no `$0.02`
   (`Test_W2CA18_Coder_Medio_Centimo_Al_Alza_Art_77_1_a`), que es la frontera que distingue el
   redondeo de `money` del redondeo al par.

7. **El 50 por ciento del art. 68 no pasa por el tope del art. 18.1.** El art. 18.1 limita las
   deducciones del capítulo canario y el art. 68 es una deducción estatal que el art. 77.1.a) minora
   por su propio precepto: una mitad que supere la cuota íntegra no la recorta el art. 18.1, la acota
   el suelo del art. 77.2 (`Test_W2CA18_Coder_Mitad_Art_68_Fuera_Del_Tope_Art_18_1`).

8. **Art. 75 encadenado.** El dato de las anualidades por alimentos entra al sub-*scope* de la escala
   y la especialidad se dispara allí, no aquí: `Test_W2CA18_Coder_Anualidades_Art_75` fija la cuota
   de 1.703,10 euros que resulta de aplicar la escala a las anualidades y al resto de la base con la
   minoración del mínimo incrementado en 1.980 euros, frente a los 1.970,75 de la regla general que
   fija `Test_W2CA18_Coder_Hijos_Con_Minimo_Desactivan_El_Art_75`.

9. **Salidas.** Las cinco salidas son la interfaz de la comunidad: las cuatro de cuota son `input` de
   `Filing_obligation_and_modelo100.Modelo100StateReturn` (W1-20) y el ajuste lo es de
   `Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11). El resto de los campos son `internal` y
   no se exportan.
