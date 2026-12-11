> Module Cantabria_tax_liability
> Using Fiscal_types
> Using Cantabria_scale

# Decreto Legislativo 62/2008 (Cantabria) y Ley 35/2006 (LIRPF) — arts. 56.3, 73 y 77. Cierre de la comunidad: ajuste del mínimo personal y familiar y cuota líquida autonómica

Cierre de la capa autonómica cántabra. El *scope* publica las cuatro magnitudes con las que la
comunidad entrega su cuota al Modelo 100: el ajuste del mínimo personal y familiar del art. 56.3
LIRPF, las dos cuotas íntegras del art. 73 LIRPF —la de la base liquidable general y la de la base
liquidable del ahorro— y la cuota líquida autonómica del art. 77 LIRPF, que disminuye la cuota
íntegra en el 50 por ciento de las deducciones de los apartados 2, 3, 4 y 5 del art. 68 de la misma
Ley y en el importe de las deducciones autonómicas del art. 2 del Decreto Legislativo 62/2008, con
el suelo del art. 77.2.

Texto literal copiado sin modificar de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (Ley 35/2006,
de 28 de noviembre) y de `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (Decreto Legislativo
62/2008, de 12 de junio; norma `CCAA_CANTABRIA` del `sources/MANIFEST.json`, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`). Ninguno de los artículos 56, 73 y 77 LIRPF figura entre
los preceptos con redacción de efectos 1 de enero de 2027 que enumera `sources/README.md`, y la norma
cántabra fijada no lleva anotación de 2027: la redacción de los ficheros de `2026/` es la vigente
durante el ejercicio 2026. Las notas de consolidación que cierran los artículos transcritos no forman
parte del texto articulado y no se transcriben.

La cuota íntegra autonómica no se recalcula aquí: la publican los arts. 1 de la norma cántabra y 56.2
y 73 a 76 LIRPF en `Cantabria_scale.CantabriaGrossTax` (W2-CB-01), que este *scope* invoca como
sub-*scope* con las dos bases liquidables, el mínimo personal y familiar autonómico y los dos datos
del art. 75. El ajuste del art. 56.3 lo consume
`Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11) y las tres magnitudes restantes son `input`
de `Filing_obligation_and_modelo100.Modelo100StateReturn` (W1-20).

Decisiones de modelado que la letra de los preceptos no cierra y que se aplican aquí:

1. **El ajuste del art. 56.3 es una diferencia con signo, sin recorte.** El art. 56.3 forma el mínimo
   personal y familiar con los mínimos de los arts. 57 a 60 LIRPF «incrementados o disminuidos a
   efectos de cálculo del gravamen autonómico en los importes que [...] hayan sido aprobados por la
   Comunidad Autónoma». El Decreto Legislativo 62/2008 dedica al IRPF sus artículos 1 (escala) y 2
   (deducciones) y no contiene precepto de mínimos, de modo que Cantabria no aprueba importe propio
   alguno: el llamador entrega el mismo mínimo en `regional_personal_and_family_allowance` y en
   `state_personal_and_family_allowance` y la diferencia vale `$0`. El ajuste se escribe igualmente
   como diferencia y no como la constante `$0.00`, porque el signo es el dato que el mínimo estatal
   modulado necesita y el día que la Comunidad module el mínimo solo cambia esta entrada. Los dos
   sentidos de la diferencia los fijan `Test_W2CB18_Coder_Ajuste_Cero_Art_56_3`,
   `Test_W2CB18_Coder_Ajuste_Positivo_Art_56_3` y `Test_W2CB18_Coder_Ajuste_Negativo_Art_56_3`.

2. **El 50 por ciento del art. 77.1.a) se lleva en `money`, como fija la spec congelada.** La
   `catala-metadata` del ticket declara `regional_half_of_article_68_deductions content money`, de
   modo que el porcentaje es un único producto sobre un importe legal y su redondeo es el nativo de
   `money` en Catala 1.3.2: al céntimo más próximo y el medio céntimo alejándose de cero
   (`src/core/fiscal_types.catala_en.md` §4), es decir `0,01 × 50 % = 0,005 → 0,01`. Es el mismo
   criterio con el que `State_deductions.StateNetTaxLiability` (W1-16) resta la otra mitad del mismo
   agregado, así que las dos mitades suman el total sin desviarse un céntimo (ADR 003 §3.d.1).

3. **No duplica ni adelanta el 50 por ciento estatal del art. 67.1.b).**
   `State_deductions.StateNetTaxLiability` (W1-16) resta a la cuota íntegra **estatal** el 50 por
   ciento del mismo agregado `article_68_2_to_68_5_deductions`. Este *scope* resta su mitad a la
   cuota íntegra **autonómica** y no consume ninguna salida de aquel módulo ni le pasa la suya: los
   dos reciben el importe total del llamador y cada uno aplica la mitad que el art. 67.1.b) o el
   art. 77.1.a) le atribuye. La minoración es la mitad y no el total:
   `Test_W2CB18_Coder_Cuota_Liquida_Estructura_Art_77_1` fija que 1.000,00 euros de deducciones
   restan 500,00 y no 1.000,00.

4. **El suelo del art. 77.2 se modela con `label` y `exception`.** La regla base del apartado 1 lleva
   `label regional_net_tax_liability_rule_art_77_1` y el apartado 2 la exceptúa cuando el resultado
   es negativo, igual que el art. 67.2 en `StateNetTaxLiability`. No se escribe como `Money.max` de
   la regla base ni como condición negativa de ella (AGENTS.md §1.2): el apartado 2 es un supuesto de
   hecho propio —«el resultado de las operaciones a que se refiere el apartado anterior no podrá ser
   negativo»— con su consecuencia propia.

5. **Ninguna deducción fuera de dominio puede subir la cuota líquida (ADR 003 §4.1).** Los dos
   sumandos del art. 77.1 llegan del llamador y se acotan en `$0` antes de restar: el agregado del
   art. 68.2 a 68.5, para que una mitad negativa no **aumente** la cuota, y cada elemento de
   `regional_deductions`, para que una deducción negativa no reste de las demás ni compense a las
   demás. El acotado es por sumando y no sobre el total porque el precepto suma deducciones y una
   deducción negativa no existe: el único recorte que la ley ordena sobre la cuota es el suelo del
   apartado 2. Lo fijan `Test_W2CB18_Coder_Agregado_Negativo_No_Sube_La_Cuota` y
   `Test_W2CB18_Coder_Deduccion_Autonomica_Negativa_No_Resta`.

6. **La lista `regional_deductions` entra con la incompatibilidad ya resuelta (ADR 004 §2).** El
   art. 2 del Decreto Legislativo 62/2008 declara incompatibles varias deducciones entre sí y deja la
   elección al contribuyente; el llamador aporta la lista de las que aplica —con `$0` en las que
   no— y este *scope* solo suma el importe del art. 77.1.b). El cierre no puede sumar dos
   incompatibles por su cuenta porque no conoce las circunstancias que las excluyen, y por eso el
   contrato del campo lo advierte en la `catala-metadata` congelada.

7. **Las deducciones autonómicas no se invocan como sub-*scope*.** Cada una exige los hechos de su
   artículo y su acreditación documental, así que sus importes llegan ya calculados como `list of
   money`; el art. 77.1.b) solo manda restar «el importe de las deducciones», y esa suma la hace este
   *scope* con `Money.sum` sobre céntimos exactos.

8. **Precondiciones del llamador (ADR 003 §4.4).** Las dos bases liquidables son las de los arts.
   50.1 y 50.2 LIRPF (W1-14) y la general puede llegar negativa (arts. 48.a y 50.3):
   `Cantabria_scale` la acota en el reparto del mínimo del art. 56.2 y `Fiscal_math.ProgressiveScale`
   no grava por debajo de `$0`, de modo que una base negativa da cuota cero y el suelo del art. 77.2
   deja la cuota líquida en `$0`. Un mínimo autonómico negativo, un agregado de deducciones fuera de
   contrato o una lista con importes no redondeados son errores de quien llama y no se corrigen aquí:
   el módulo solo acota lo que podría aumentar la cuota (decisión 5) y lo que la ley manda acotar
   (decisión 4).

## Artículo 56. Mínimo personal y familiar.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

## Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

## Artículo 77. Cuota líquida autonómica.

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

## El `scope` del ticket

La `catala-metadata` es la spec congelada por el Planner (`docs/wave2_backlog/cantabria.json`,
ticket `W2-CB-18`, huella
`cbeac71987621e86f3bd16f32c9ad4aa320b9f722e622a87f21b47c416d9363c`) y se reproduce aquí completa y
sin cambios.

```catala-metadata
declaration scope CantabriaTaxLiability:
  # Art. 56.3 LIRPF: el mínimo personal y familiar se incrementa o disminuye «en los importes que
  # [...] hayan sido aprobados por la Comunidad Autónoma». Cantabria no ha aprobado importes
  # propios, así que el mínimo autonómico coincide con el estatal y el ajuste del art. 56.3 es
  # cero; la salida existe para cerrar la interfaz de `Minimo_personal` (W1-11).
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Arts. 50 y 56.2 LIRPF: bases liquidables general y del ahorro (W1-14).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % ya lo resta el art. 67.1.b) a
  # la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones del art. 2 del Decreto Legislativo 62/2008 que el contribuyente
  # aplica, cada una ya con sus límites y con la incompatibilidad resuelta por quien llama.
  input regional_deductions content list of money
  internal regional_half_of_article_68_deductions content money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  gross_tax_scope scope Cantabria_scale.CantabriaGrossTax
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_net_tax_liability content money
```

```catala
scope CantabriaTaxLiability:
  # Art. 73 LIRPF: la cuota íntegra autonómica es la que calculan los arts. 1 del Decreto Legislativo
  # 62/2008 y 56.2 y 74 a 76 LIRPF en Cantabria_scale.CantabriaGrossTax (W2-CB-01), que recibe las
  # dos bases liquidables, el mínimo autonómico y los dos datos del art. 75.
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

  # Art. 73: «la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se
  # refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro,
  # respectivamente». Cada cuota se publica por separado porque el art. 80.2 LIRPF las necesita para
  # diferenciar el tipo de cada tipo de renta (ADR 003 §3.e.5).
  definition regional_general_gross_tax equals
    gross_tax_scope.regional_general_gross_tax

  definition regional_savings_gross_tax equals
    gross_tax_scope.regional_savings_gross_tax

  # Art. 56.3 LIRPF: el mínimo personal y familiar del gravamen autonómico se «incrementa o
  # disminuye» respecto del estatal en los importes que aprueba la Comunidad Autónoma. El capítulo I
  # del título I del Decreto Legislativo 62/2008 no aprueba ninguno —sus arts. 1 y 2 son escala y
  # deducciones—, así que el llamador entrega el mismo importe en las dos entradas y el ajuste vale
  # $0. El ajuste es la diferencia, con su signo y sin recorte.
  definition regional_allowance_adjustment equals
    regional_personal_and_family_allowance - state_personal_and_family_allowance

  # Art. 77.1.a): «El 50 por ciento del importe total de las deducciones previstas en los apartados
  # 2, 3, 4 y 5 del artículo 68 de esta Ley». Una deducción es una minoración: el agregado se acota
  # en $0 para que un importe fuera de dominio no la aumente (ADR 003 §4.1). El otro 50 % lo resta el
  # art. 67.1.b) a la cuota íntegra estatal (State_deductions, W1-16).
  definition regional_half_of_article_68_deductions equals
    Money.max of $0, (article_68_2_to_68_5_deductions * 50%)

  # Art. 77.1.b): «El importe de las deducciones establecidas por la Comunidad Autónoma». Cada
  # sumando se acota en $0 por la misma razón: una deducción negativa no resta de las demás ni sube
  # la cuota (ADR 003 §4.1). La lista llega con las incompatibilidades del art. 2 del Decreto
  # Legislativo 62/2008 ya resueltas por el llamador (ADR 004 §2).
  definition regional_deductions_total equals
    Money.sum of (map each amount among regional_deductions to
      (Money.max of $0, amount))

  # Art. 77.1: «disminuir la cuota íntegra autonómica en la suma de: a) [...] b) [...]». La cuota
  # íntegra que se disminuye es la del art. 73, es decir la suma de las dos cuantías, y la resta se
  # hace una sola vez sobre esa suma.
  definition regional_net_tax_liability_before_floor equals
    (regional_general_gross_tax + regional_savings_gross_tax)
      - regional_half_of_article_68_deductions
      - regional_deductions_total

  # Art. 77.1: la cuota líquida autonómica.
  label regional_net_tax_liability_rule_art_77_1
  definition regional_net_tax_liability equals
    regional_net_tax_liability_before_floor

  # Art. 77.2: «El resultado de las operaciones a que se refiere el apartado anterior no podrá ser
  # negativo». El suelo se modela como excepción del apartado 1, con su `label`, y no como una
  # condición negativa sobre la regla general (AGENTS.md §1.2).
  label non_negative_rule_art_77_2
  exception regional_net_tax_liability_rule_art_77_1
  definition regional_net_tax_liability
  under condition regional_net_tax_liability_before_floor < $0
  consequence equals $0
```
