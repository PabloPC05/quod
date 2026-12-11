> Module Extremadura_tax_liability
> Using Fiscal_types

# Ley 35/2006 (LIRPF), arts. 73 y 77, y Decreto Legislativo 1/2018 (Extremadura), art. 12.2. Cierre de la comunidad: cuota líquida autonómica

Cierre de la capa autonómica extremeña. El *scope* publica la cuota líquida autonómica del art. 77
LIRPF: la cuota íntegra autonómica del art. 73 —la suma de las cuantías que resultan de aplicar los
tipos de gravamen a la base liquidable general y a la del ahorro, que calcula `Extremadura_scale`
(W2-EX-01)— minorada en el 50 por ciento del importe total de las deducciones de los apartados 2, 3,
4 y 5 del art. 68 LIRPF (art. 77.1.a) y en el importe de las deducciones autonómicas del capítulo I
del título I del texto refundido (art. 77.1.b), con el suelo del art. 77.2 LIRPF y del art. 12.2 del
texto refundido extremeño: la parte autonómica de la cuota líquida no puede ser negativa y, cuando la
suma de las deducciones la supera, es igual a cero.

Texto literal copiado sin modificar de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (Ley 35/2006,
de 28 de noviembre, texto consolidado fijado en `sources/MANIFEST.json`) y de
`sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (Decreto Legislativo 1/2018, de 10 de abril, por el
que se aprueba el texto refundido de las disposiciones legales de la Comunidad Autónoma de Extremadura
en materia de tributos cedidos por el Estado; norma `CCAA_EXTREMADURA` del `sources/MANIFEST.json`,
commit `63d32a0bcea7b274aeb235759cbe7879c99d2eb1`), en las líneas que fija el ticket: 2630 a 2632 y
2704 a 2716 para los arts. 73 y 77 LIRPF y 693 a 703 para el art. 12 del texto refundido. Ninguno de
los artículos 73 y 77 LIRPF figura entre los preceptos con redacción de efectos 1 de enero de 2027 que
enumera `sources/README.md`, y el art. 12 extremeño lleva la última modificación con efectos 1 de enero
de 2022: el texto de `2026/` es el vigente durante el ejercicio 2026. Las notas de consolidación de los
dos preceptos no forman parte del texto articulado y se transcriben como citas, sin entrar en el
modelo.

La cuota íntegra autonómica no se recalcula aquí: la publican los arts. 1, 2 y 73 a 76 LIRPF en
`Extremadura_scale.ExtremaduraGrossTax` (W2-EX-01), que este *scope* recibe ya calculada, cuota a
cuota, en sus dos entradas `regional_general_gross_tax` y `regional_savings_gross_tax`. Las
deducciones autonómicas del art. 77.1.b) llegan sumadas por el llamador como `list of money`, cada una
con sus límites y con las incompatibilidades del art. 12.1 del texto refundido ya resueltas. La salida
`regional_net_tax_liability` es el `input` homónimo de
`Filing_obligation_and_modelo100.Modelo100StateReturn` (W1-20).

Decisiones de modelado que la letra de los preceptos no cierra y que se aplican aquí:

1. **La suma del art. 73 es interna porque el art. 77.1 minora la cuota íntegra entera.** El precepto
   disminuye la cuota íntegra autonómica «en la suma de» los dos importes del apartado 1, no cada una
   de las dos cuotas por separado, así que `regional_gross_tax` se compone una sola vez con las dos
   entradas y la resta se hace contra esa suma. Las dos cuotas siguen siendo entradas de este *scope*
   y no se recalculan aquí: son las que publica la escala del art. 1 del texto refundido y del art. 76
   LIRPF.

2. **El 50 por ciento del art. 77.1.a) se lleva en `money`, como fija la spec congelada.** La
   `catala-metadata` del ticket declara `regional_half_of_article_68_deductions content money`, de modo
   que el porcentaje es un único producto sobre un importe legal y su redondeo es el nativo de `money`
   en Catala 1.3.2: al céntimo más próximo y el medio céntimo alejándose de cero
   (`src/core/fiscal_types.catala_en.md` §4), es decir `0,01 × 50 % = 0,005 → 0,01` y
   `0,05 × 50 % = 0,025 → 0,03`. Con un solo factor no hay cadena que arrastrar en `decimal`, y el
   módulo no encadena ninguna otra operación sobre ese importe (ADR 003 §3.c.1 y §3.d.1,
   `AGENTS.md` §5.4).

3. **No duplica ni adelanta el 50 por ciento estatal del art. 67.1.b).**
   `State_deductions.StateNetTaxLiability` (W1-16) resta a la cuota íntegra **estatal** el 50 por
   ciento del mismo agregado `article_68_2_to_68_5_deductions`. Este *scope* resta su mitad a la cuota
   íntegra **autonómica** y no consume ninguna salida de aquel módulo ni le pasa la suya: los dos
   reciben el importe total del llamador y cada uno aplica la mitad que su precepto le atribuye.

4. **El suelo se modela con `label` y `exception`, y el art. 12.2 no añade un segundo supuesto.** La
   regla del apartado 1 lleva su `label` y el apartado 2 la exceptúa cuando el resultado es negativo,
   igual que el art. 67.2 en `StateNetTaxLiability`. El art. 12.2 del texto refundido repite el mismo
   mandato para la parte autonómica de la cuota líquida y su segundo párrafo describe la misma
   consecuencia —cero—, no un supuesto distinto; modelarlo como una segunda `exception` hermana haría
   saltar `Conflict` en el único caso en que las dos concurren (`AGENTS.md` §1.2, ADR 003 §4.3).

5. **Cada sumando se acota en `$0` y el total no se acota otra vez.** La mitad del agregado del art. 68
   y cada elemento de `regional_deductions` pasan por `Money.max of $0, (…)` para que un importe fuera
   de dominio no aumente la cuota, y el total de la lista no se recorta por separado porque una
   deducción negativa ya no existe después del acotado de sus sumandos. El único recorte que la ley
   ordena sobre la cuota es el del apartado 2 (ADR 003 §4.1).

6. **Las incompatibilidades las resuelve el llamador (ADR 004 §2).** El art. 12.1 del texto refundido
   declara incompatible la aplicación de las deducciones de los arts. 8 y 11 quater con la del art. 11
   bis, y el art. 77.1.b) remite a las deducciones «establecidas por la Comunidad Autónoma» sin
   ordenar ninguna prelación. El *scope* recibe la lista de las que el contribuyente aplica, con
   `$0.00` en las que no, y solo suma su importe: no puede elegir entre incompatibles porque no conoce
   las circunstancias que las excluyen.

7. **Extremadura no tiene mínimo autonómico propio y este cierre no publica ajuste.** El mínimo
   personal y familiar del art. 56.3 que consume la escala coincide con el estatal, así que no hay
   diferencia que publicar como hace el cierre de las comunidades con mínimo propio (Galicia, Madrid,
   Andalucía) y la `catala-metadata` congelada no declara esa salida.

8. **Los datos fuera de contrato no se corrigen (ADR 003 §4.4).** Una cuota íntegra negativa, un
   agregado del art. 68 negativo o una lista con importes no redondeados son errores de quien llama: el
   *scope* solo acota lo que podría aumentar la cuota (decisión 5) y lo que la ley manda acotar
   (decisión 4), sin reconstruir ningún dato.

## Texto literal

###### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

###### Artículo 77. Cuota líquida autonómica.

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

<small>Se modifica el apartado 1 por el art. 1.52 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

<small>Se modifica el apartado 1 por el art. 27.8 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

###### Artículo 12. Incompatibilidades e importe máximo de las deducciones.

1\. La aplicación de las deducciones previstas en los artículos 8 y 11 quater anteriores no podrá simultanearse con la regulada en el artículo 11 bis de esta Ley.

2\. Una vez aplicadas las deducciones recogidas en los artículos anteriores y las establecidas por la normativa del Estado que procedan, la parte autonómica de la cuota líquida no podrá ser negativa.

Si la suma de las deducciones arrojara una cantidad superior a la parte autonómica de la cuota líquida, ésa última será igual a cero.

<small>Se modifica por el art. 45.4 de la Ley 5/2022, de 25 de noviembre. [Ref. BOE-A-2022-21019#a4-7](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-21019)</small>

<small>Este artículo será de aplicación a los hechos imponibles que se devenguen a partir del 1 de enero de 2022, según establece la disposición final 4.2 de la citada Ley.</small>

## El `scope` del ticket

La `catala-metadata` es la spec congelada por el Planner (`docs/wave2_backlog/extremadura.json`, ticket
`W2-EX-16`, huella `bf971514540dee9bdfba4cc3b1b8d4de61c7014a23934af9958d067d23fdf2b7`) y se reproduce
aquí completa y sin cambios.

```catala-metadata
declaration scope ExtremaduraTaxLiability:
  # Art. 73 LIRPF: cuota íntegra autonómica de la base liquidable general y de la del ahorro, que
  # publica Extremadura_scale (W2-EX-01) con la escala del art. 1 y la del art. 76 LIRPF.
  input regional_general_gross_tax content money
  input regional_savings_gross_tax content money
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % ya lo resta el art. 67.1.b)
  # a la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones autonómicas del capítulo I del título I del texto refundido
  # que el contribuyente aplica, cada una ya con sus límites y con las incompatibilidades
  # resueltas por quien llama.
  input regional_deductions content list of money
  internal regional_gross_tax content money
  internal regional_half_of_article_68_deductions content money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  # Art. 77.2 LIRPF y art. 12.2 del texto refundido: la parte autonómica de la cuota líquida no
  # puede ser negativa.
  output regional_net_tax_liability content money
```

```catala
scope ExtremaduraTaxLiability:
  # Art. 73 LIRPF: «la suma de las cuantías resultantes de aplicar los tipos de gravamen [...] a la
  # base liquidable general y del ahorro, respectivamente». Las dos cuotas llegan calculadas por
  # Extremadura_scale (W2-EX-01) y el art. 77.1 minora la cuota íntegra entera, no cuota a cuota, de
  # modo que la suma se compone aquí una sola vez.
  definition regional_gross_tax equals
    regional_general_gross_tax + regional_savings_gross_tax

  # Art. 77.1.a): «El 50 por ciento del importe total de las deducciones previstas en los apartados
  # 2, 3, 4 y 5 del artículo 68 de esta Ley». Una deducción es una minoración: el agregado se acota
  # en $0 para que un importe fuera de dominio no la aumente (ADR 003 §4.1). El otro 50 % lo resta
  # el art. 67.1.b) a la cuota íntegra estatal (State_deductions, W1-16).
  definition regional_half_of_article_68_deductions equals
    Money.max of $0, (article_68_2_to_68_5_deductions * 50%)

  # Art. 77.1.b): «El importe de las deducciones establecidas por la Comunidad Autónoma». Cada
  # sumando se acota en $0 por la misma razón: una deducción negativa no resta de las demás ni sube
  # la cuota (ADR 003 §4.1). La lista llega con las incompatibilidades del art. 12.1 del texto
  # refundido ya resueltas por el llamador (ADR 004 §2).
  definition regional_deductions_total equals
    Money.sum of (map each amount among regional_deductions to
      (Money.max of $0, amount))

  # Art. 77.1: «disminuir la cuota íntegra autonómica en la suma de: a) [...] b) [...]».
  definition regional_net_tax_liability_before_floor equals
    regional_gross_tax
      - regional_half_of_article_68_deductions
      - regional_deductions_total

  # Art. 77.1: la cuota líquida autonómica.
  label regional_net_tax_liability_rule_art_77_1
  definition regional_net_tax_liability equals
    regional_net_tax_liability_before_floor

  # Art. 77.2 LIRPF: «El resultado de las operaciones a que se refiere el apartado anterior no podrá
  # ser negativo», y art. 12.2 del texto refundido extremeño: la parte autonómica de la cuota líquida
  # no podrá ser negativa y, «si la suma de las deducciones arrojara una cantidad superior a la parte
  # autonómica de la cuota líquida, ésa última será igual a cero». Los dos preceptos describen el
  # mismo supuesto y la misma consecuencia, así que hay una sola excepción.
  label non_negative_rule_art_77_2
  exception regional_net_tax_liability_rule_art_77_1
  definition regional_net_tax_liability
  under condition regional_net_tax_liability_before_floor < $0
  consequence equals $0
```

## Notas de modelado

1. **Redondeo (ADR 003 §3.d.1 y `AGENTS.md` §5.4).** Las dos cuotas íntegras son sumandos que
   `Extremadura_scale` devuelve al céntimo y la suma del art. 73 y las dos restas del art. 77.1 son
   exactas sobre céntimos; el 50 por ciento es un único producto sobre un importe legal y la suma de
   `regional_deductions` también es exacta porque sus elementos son céntimos ya redondeados. No hay
   ninguna cadena con dos productos o divisiones que arrastrar en `decimal`, y por eso el módulo no
   convierte nada a `decimal`.

2. **Frontera de `$0` del art. 77.2.** El suelo se prueba en el `$0,00` exacto
   (`Test_W2EX16_Coder_Suelo_Cero_Art_77_2`), un céntimo por encima
   (`Test_W2EX16_Coder_Suelo_Cero_Un_Centimo_Por_Encima`) y un céntimo por debajo
   (`Test_W2EX16_Coder_Suelo_Cero_Por_Debajo`); el punto inferior negativo no es una cuota líquida, sino
   el supuesto que el apartado 2 y el art. 12.2 recortan, y el test comprueba que los dos preceptos dan
   el mismo cero.

3. **Medio céntimo del art. 77.1.a).** `0,01 × 50 % = 0,005` se redondea a `$0.01` —alejándose de
   cero—, de modo que una deducción de un céntimo minora la cuota
   (`Test_W2EX16_Coder_Medio_Centimo_Art_77_1_a`); `0,05 × 50 % = 0,025` da `$0.03` y no `$0.02`
   (`Test_W2EX16_Coder_Medio_Centimo_Al_Alza_Art_77_1_a`), que es la frontera que distingue el redondeo
   de `money` del redondeo al par.

4. **Clases de entrada del ticket.** `negative_money`: el agregado del art. 68, las deducciones
   autonómicas y una cuota íntegra se prueban negativos, y en los tres casos el acotado por sumando y el
   suelo del apartado 2 dan el resultado que la ley permite.
   `empty_and_singleton_list`: `regional_deductions` se prueba vacía
   (`Test_W2EX16_Coder_Cuota_Liquida_Solo_Base_Ahorro`) y con un solo importe
   (`Test_W2EX16_Coder_Cuota_Liquida_Estructura_Art_77_1`), los dos extremos de su recorrido.

5. **El art. 77.1.a) remite a los arts. 69 y 70 LIRPF y este *scope* no los modela.** El precepto
   incorpora por referencia «los límites y requisitos de situación patrimonial previstos en sus
   artículos 69 y 70» para las deducciones del art. 68.2 a 68.5, y la `catala-metadata` congelada no
   declara entradas para la base de la deducción por inversión en vivienda habitual ni para el
   patrimonio del contribuyente: el llamador entrega el agregado ya limitado. Modelarlo aquí exigiría
   entradas nuevas en la spec congelada, que no corresponden al Coder; queda abierto en el cierre del
   ticket.

6. **Salidas.** `regional_net_tax_liability` es la interfaz de la comunidad: es el `input` homónimo de
   `Filing_obligation_and_modelo100.Modelo100StateReturn` (W1-20). Los cuatro campos `internal` —la
   suma del art. 73, la mitad del art. 68, la suma de las deducciones autonómicas y el resultado antes
   del suelo— no se exportan.
