> Using Ss_autonomo_societario

# Tests (Oracle) — W4-SS-07 Autónomo societario: control efectivo, rendimientos computables y base mínima del grupo 7

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md` §2,
fila 4, y §5.2). Si un caso falla, el hallazgo es que la implementación (o la especificación congelada)
no reproduce el BOE, y se escala con el cierre JSON sin tocar la cifra del caso.

Texto fijado: `sources/lgss_8_2015/2026/BOE-A-2015-11724.md` (BOE-A-2015-11724, commit
`0ad8e3af910bb20bcf78c74380661288b1ebd12b`), **artículo 305** (líneas 5557–5583), **artículo 305.2.b)**
(líneas 5565–5575), **presunciones 1.º a 3.º del art. 305.2.b)** (líneas 5569–5573), **art. 308.1.c)
regla 1.ª, párrafo quinto** (línea 5663) y **art. 308.1.a) regla 4.ª** (líneas 5639–5641). La interfaz
que se prueba es la `catala-metadata` congelada por el Planner en `docs/wave4_backlog/cotizaciones.json`
(main `81591076`), huella `530b299f80e342ec6d7c3ed605d011693e350b6b810ec433b535d0b7473beb0d`, que este
Oracle ha recomputado sobre la cadena del fragmento antes de escribir un solo caso.

Las seis decisiones del contrato legal congelado que este fichero discrimina: las cinco primeras vienen del
arbitraje de `docs/ADR/036-arbitraje-ss07-autonomo-societario.md` (§1.1 a §1.6 y §2.2) y la sexta del
recongelado de la base definitiva del art. 308.1.a) regla 4.ª (ADR 046):

1. **La tercera parte es la fracción exacta 1/3**, no el 33,33 por ciento truncado: 32,33 %, 33,00 % y
   33,33 % quedan por debajo; 33,34 % la alcanza.
2. **El 49,99 por ciento sí está comprendido** (`3 × 0,4999 = 1,4997 ≥ 1`): el tercio ya se cumple, y la
   mitad no es presunción, así que a 50,00 % basta por sí sola.
3. **Las presunciones 1.º a 3.º son *iuris tantum***: su hecho negativo es la entrada
   `presumptions_rebutted`. La mitad del capital («en todo caso») y la prueba de la Administración
   (párrafo final) **no** se destruyen con ella.
4. **Los dos sumandos del art. 308.1.c) se acumulan con su signo**: `−$100,00 + $1.000,00 = $900,00` y
   `−$500,00 − $100,00 = −$600,00`.
5. **Todo caso de control define `presumptions_rebutted`**, en `false` cuando no se prueba nada en
   contrario: es una entrada obligatoria del *scope* congelado.
6. **Una base elegida negativa no es una base**: es un dato fuera de dominio del llamador, no un supuesto
   regulado. El `scope` la declara `ChosenBaseOutOfDomain` y publica `definitive_base = Absent`, tanto con
   cota aplicable como sin ella; no la eleva al mínimo del grupo 7 ni la convierte en `$0.00` (§5.K).

El art. 305.2.e) (socios trabajadores de sociedades laborales) se prueba solo en la parte que comparte
umbral con la letra b) —el 50 por ciento—, porque el contrato congelado no recibe el carácter de
sociedad laboral ni la acreditación de que el control exige personas ajenas a la familia. Los arts.
305.1 y 305.2.a), c), d), f) y g) se citan y no se prueban: el llamador entrega ya resuelto el hecho
del encuadramiento.

## 0. Texto de partida (cita literal)

```text
b) Quienes ejerzan las funciones de dirección y gerencia que conlleva el desempeño del cargo de consejero o administrador, o presten otros servicios para una sociedad de capital, a título lucrativo y de forma habitual, personal y directa, siempre que posean el control efectivo, directo o indirecto, de aquella. Se entenderá, en todo caso, que se produce tal circunstancia, cuando las acciones o participaciones del trabajador supongan, al menos, la mitad del capital social.

Se presumirá, salvo prueba en contrario, que el trabajador posee el control efectivo de la sociedad cuando concurra alguna de las siguientes circunstancias:

1.º Que, al menos, la mitad del capital de la sociedad para la que preste sus servicios esté distribuido entre socios con los que conviva y a quienes se encuentre unido por vínculo conyugal o de parentesco por consanguinidad, afinidad o adopción, hasta el segundo grado.

2.º Que su participación en el capital social sea igual o superior a la tercera parte del mismo.

3.º Que su participación en el capital social sea igual o superior a la cuarta parte del mismo, si tiene atribuidas funciones de dirección y gerencia de la sociedad.

En los supuestos en que no concurran las circunstancias anteriores, la Administración podrá demostrar, por cualquier medio de prueba, que el trabajador dispone del control efectivo de la sociedad.
```

Art. 308.1.c) regla 1.ª, párrafo quinto (`sources/lgss_8_2015/2026/BOE-A-2015-11724.md:5663`), en lo
que este ticket computa: para los autónomos del art. 305.2.b) «se computarán … la totalidad de los
rendimientos íntegros, dinerarios o en especie, derivados de la participación en los fondos propios de
aquellas entidades en las que reúna, en la fecha de devengo del Impuesto sobre Sociedades, una
participación igual o superior al 33 % del capital social o teniendo la condición de administrador, una
participación igual o superior al 25 %, así como la totalidad de los rendimientos de trabajo derivados
de su actividad en dichas entidades».

Art. 308.1.a) regla 4.ª (líneas 5639–5641), literal:

```text
4.ª Los familiares de las personas trabajadoras por cuenta propia o autónomas incluidas en este régimen especial al amparo de lo establecido en el artículo 305.2.k), así como las personas trabajadoras por cuenta propia o autónomas incluidas en este régimen especial al amparo de lo establecido en las letras b) y e) del artículo 305.2 de esta ley no podrán elegir una base de cotización mensual inferior a aquella que determine la correspondiente Ley de Presupuestos Generales del Estado como base de cotización mínima para contingencias comunes para los trabajadores incluidos en el Régimen General de la Seguridad Social del grupo de cotización 7. A tal efecto, en el procedimiento de regularización a que se refiere el apartado c) del presente artículo, la base de cotización definitiva no podrá ser inferior a dicha base mínima.

Para la aplicación de esta base de cotización mínima bastará con haber figurado noventa días en alta en este régimen especial, en cualquiera de los supuestos contemplados en las referidas letras, durante el período a regularizar al que se refiere la letra c).
```

## 1. Contrato congelado: qué entrada sostiene cada precepto

| Precepto | Magnitud del texto | Entrada del `scope` | Lectura adoptada |
| :--- | :--- | :--- | :--- |
| 305.2.b), párr. 1.º | «ejerzan las funciones de dirección y gerencia … o presten otros servicios para una sociedad de capital, a título lucrativo y de forma habitual, personal y directa» | — (premisa) | Precondición del llamador: el *scope* se invoca sobre quien ya presta servicios o ejerce funciones para la sociedad (ADR 003 §4.4 y ADR 036 §1.4) |
| 305.2.b), párr. 1.º | «las acciones o participaciones del trabajador supongan, al menos, la mitad del capital social» | `capital_share` | fracción en `[0, 1]` (ADR 003 §3.e.2); se cumple con `>= 50%`, y **no** la alcanza la prueba en contrario |
| 305.2.b), presunción 1.º | «al menos, la mitad del capital … distribuido entre socios con los que conviva y a quienes se encuentre unido por vínculo conyugal o de parentesco … hasta el segundo grado» | `family_holds_at_least_half_of_the_capital` | hecho ya resuelto por el llamador; es presunción, luego cae con `presumptions_rebutted` |
| 305.2.b), presunción 2.º | «participación … igual o superior a la tercera parte» | `capital_share` | `capital_share * 3.0 >= 100%`: la fracción exacta, no el 33 % ni el 33,33 % |
| 305.2.b), presunción 3.º | «igual o superior a la cuarta parte …, si tiene atribuidas funciones de dirección y gerencia» | `capital_share`, `performs_direction_and_management_functions` | `>= 25% and performs_direction_and_management_functions`; las dos condiciones son del precepto, no una excepción de modelado |
| 305.2.b), párr. 2.º | «Se presumirá, salvo prueba en contrario» | `presumptions_rebutted` | hecho negativo de las presunciones 1.º a 3.º; **no** alcanza a la mitad del capital ni al párrafo final |
| 305.2.b), párr. final | «la Administración podrá demostrar, por cualquier medio de prueba, que el trabajador dispone del control efectivo» | `administration_proves_effective_control` | hecho del llamador: la prueba no es calculable, y opera aunque las presunciones estén destruidas |
| 308.1.c) regla 1.ª, párr. 5.º | «participación igual o superior al 33 % del capital social» | `capital_share` | `>= 33%` |
| 308.1.c) regla 1.ª, párr. 5.º | «teniendo la condición de administrador, una participación igual o superior al 25 %» | `capital_share`, `is_director` | `is_director and capital_share >= 25%` |
| 308.1.c) regla 1.ª, párr. 5.º | «la totalidad de los rendimientos íntegros … derivados de la participación en los fondos propios» | `equity_profit_distributions` | importe íntegro del llamador, sin gastos deducibles (el precepto dice «íntegros») y con su signo |
| 308.1.c) regla 1.ª, párr. 5.º | «así como la totalidad de los rendimientos de trabajo derivados de su actividad en dichas entidades» | `work_income_from_the_entity` | «dichas entidades» remite a las del umbral: la condición del 33/25 % limita los dos sumandos |
| 308.1.a) regla 4.ª | «no podrán elegir una base de cotización mensual inferior a aquella que determine la correspondiente Ley de Presupuestos Generales del Estado» | `general_regime_group_7_minimum_base` | importe que fija la LPGE, no fijado en `sources/`: entra como dato del llamador |
| 308.1.a) regla 4.ª | «bastará con haber figurado noventa días en alta … durante el período a regularizar» | `days_registered_in_special_regime` | `>= 90`; por debajo, la cota no opera |
| 308.1.a) regla 4.ª | «la base de cotización definitiva no podrá ser inferior a dicha base mínima» | `chosen_contribution_base`, `minimum_contribution_base`, `definitive_base_status`, `definitive_base` | `definitive_base` es el máximo de la elegida y del mínimo publicado cuando los dos datos son válidos y el requisito de los noventa días se cumple; si no, el estado nombra el dato fuera de dominio o la falta de cota (`ChosenBaseOutOfDomain`, `DaysOutOfDomain`, `Group7MinimumOutOfDomain`, `Group7MinimumNotApplicableInsufficientDays`) y las cuantías quedan `Absent`, salvo la base elegida determinada sin cota (ADR 046 y ADR 052) |

## 2. Las tres reglas que se contrastan, con el cálculo a la vista

Escritas como las describe el texto, sin mirar la implementación:

```text
# SsCorporateAutonomoControlTest — art. 305.2.b)

control = (capital_share >= 50%)                                                     «en todo caso», no es presunción
       or (not presumptions_rebutted and family_holds_at_least_half_of_the_capital)   presunción 1.º
       or (not presumptions_rebutted and 3 × capital_share >= 1.0)                    presunción 2.º
       or (not presumptions_rebutted and capital_share >= 25%
           and performs_direction_and_management_functions)                           presunción 3.º
       or administration_proves_effective_control                                     párrafo final
```

```text
# SsCorporateAutonomoComputableIncome — art. 308.1.c) regla 1.ª, párrafo quinto

participación_computable = (capital_share >= 33%) or (is_director and capital_share >= 25%)
computable_income        = participación_computable
                             ? equity_profit_distributions + work_income_from_the_entity
                             : $0.00
```

```text
# SsCorporateAutonomoContributionFloor — art. 308.1.a) regla 4.ª

noventa_dias                = days_registered_in_special_regime >= 90
minimum_contribution_base   = noventa_dias
                                ? max($0.00, general_regime_group_7_minimum_base)    el mínimo publicado se acota en $0
                                : $0.00                                              «no hay cota que aplicar» (ADR 036 §1.6)
chosen_base_fuera_de_dominio
                            = chosen_contribution_base < $0.00                       dato fuera de dominio del llamador

definitive_base_status      = chosen_base_fuera_de_dominio
                                ? ChosenBaseOutOfDomain
                                : minimum_contribution_base > $0.00
                                    ? BaseDeterminedWithGroup7Minimum     el mínimo era aplicable; no dice si
                                    : BaseDeterminedWithoutGroup7Minimum  llegó a elevar la base
definitive_base             = chosen_base_fuera_de_dominio
                                ? Absent                                             ni la cota ni un $0.00 lo tapan
                                : Present content
                                    max(chosen_contribution_base, minimum_contribution_base)
```

Las seis lecturas que este fichero discrimina y que no son obvias al leer los preceptos:

1. **La tercera parte no es el 33 por ciento ni el 33,33 por ciento.** `1/3 = 0,3333…`; el 33 % (0,33),
   el 33,33 % (0,3333) y el 32,33 % quedan por debajo (`Share_At_33_Percent`,
   `Share_Just_Below_Third` y `Share_Third_Minus_One_Hundredth` esperan `false`), mientras que el mismo
   33 % **sí** cumple el umbral del art. 308.1.c) (`Income_At_33_Percent` espera `$1,500.00`). Son dos
   umbrales distintos con el mismo número aparente y este fichero los separa en los dos sentidos.
2. **A 49,99 % el socio está comprendido.** `3 × 0,4999 = 1,4997 >= 1`: la tercera parte ya se cumple,
   así que `Share_Just_Below_Half` espera `true`. Lo que discrimina en la frontera de la mitad es que la
   mitad no es presunción: a 50,00 % basta por sí sola (`Share_At_Half`) y a 49,99 % hace falta el
   tercio, que aquí se cumple; con las presunciones destruidas el mismo 49,99 % sale del RETA
   (`Share_Just_Below_Half_Presumptions_Rebuted` espera `false`), que es lo que prueba que el caso no se
   sostiene sobre la mitad.
3. **La prueba en contrario destruye las presunciones 1.º a 3.º, no la mitad ni el párrafo final.**
   `Share_Thirty_Four_Percent_With_Direction_Presumptions_Rebuted` (34 %, con funciones, presunciones
   destruidas) espera `false` pese a cumplir el tercio y la cuarta parte;
   `Share_At_Half_Presumptions_Rebuted` (50 %) espera `true`; `Share_Sixty_Percent_Presumptions_Rebuted`
   (60 %) espera `true`; y `Share_Thirty_Four_Percent_Rebuted_Administration_Proof` espera `true` porque
   la Administración prueba el control por cualquier medio de prueba, que es una vía distinta de las
   presunciones.
4. **La cuarta parte exige las funciones.** Con el 25 % exacto y sin funciones de dirección y gerencia no
   hay presunción (`Share_At_Quarter_Without_Direction` espera `false`); con las funciones, sí
   (`Share_At_Quarter_With_Direction` espera `true`). El precepto une las dos condiciones con «si tiene
   atribuidas», no las ofrece como alternativas.
5. **Los noventa días son el interruptor de la cota, no un descuento proporcional.** Con 89 días la cota
   no opera y la base definitiva es la elegida (`Floor_Days_89_Chosen_Below` espera `$1,000.00`); con 90,
   la base sube a la del grupo 7 (`Floor_Days_90_Chosen_Below` espera `$1,380.00`). El texto dice «bastará
   con haber figurado noventa días en alta», no «en proporción a los días».
6. **Una base elegida negativa es un dato fuera de dominio, no una base.** El contrato recongelado no la
   acota a `$0.00` ni la eleva al mínimo del grupo 7: publica `ChosenBaseOutOfDomain` y
   `definitive_base = Absent`, con cota aplicable (`Floor_Chosen_Negative`,
   `Floor_Chosen_Minus_One_Cent_With_Floor`) y sin ella (`Floor_Chosen_Negative_No_Floor`,
   `Floor_Chosen_Minus_One_Cent_No_Floor`), y también cuando las dos entradas están fuera de dominio
   (`Floor_Chosen_Negative_And_Negative_Group_7_Base`). Publicar `$1,380.00` —o un `$0.00`— a partir de una
   base negativa fabricaría una cotización válida sobre un dato inválido (ADR 003 §4.1 y §4.4).

## 3. Fronteras de los umbrales del ticket

Umbrales declarados en el backlog: **50 %**, **la tercera parte**, **la cuarta parte**, **33 %**, **25 %**
y **90 días**. El texto usa «al menos» y «igual o superior a» en todos los porcentajes —`>=`, con el valor
exacto dentro (ADR 003 §1.1)— y «bastará con haber figurado noventa días» en el plazo —`>= 90`—:

| Umbral | `u − 0.01` | `u` | `u + 0.01` | Precepto y lectura |
| :--- | :--- | :--- | :--- | :--- |
| 50 % (mitad del capital) | 49,99 % → **sí**, por la tercera parte (`3 × 0,4999 = 1,4997`) | 50,00 % → **sí** | 50,01 % → sí | 305.2.b) párr. 1.º, «al menos, la mitad» |
| 1/3 (tercera parte) | 33,33 % → no (`0,9999 < 1`) ; 32,33 % (`1/3 − 0,01`) → no sin funciones, **sí** con ellas (cuarta parte) | 1/3 = 0,3333… (no representable en decimal finito: el caso se lleva a 33,33 % y 33,34 %) | 33,34 % → **sí** (`1,0002 >= 1`) ; 34,33 % (`1/3 + 0,01`) → sí | 305.2.b) presunciones 2.º y 3.º |
| 25 % (cuarta parte, con funciones) | 24,99 % → no | 25,00 % → **sí** | 25,01 % → sí | 305.2.b) presunción 3.º |
| 33 % (art. 308.1.c) | 32,99 % → no | 33,00 % → **sí** | 33,01 % → sí | 308.1.c) regla 1.ª, párr. 5.º |
| 25 % (art. 308.1.c), con administrador) | 24,99 % → no | 25,00 % → **sí** | 25,01 % → sí | 308.1.c) regla 1.ª, párr. 5.º |
| 90 días | 89 → no | 90 → **sí** | 91 → sí | 308.1.a) regla 4.ª, «bastará con haber figurado» |

**La tercera parte no tiene valor exacto en decimal finito.** `1/3 = 0,3333…` no es un decimal, así que
el contrato la compara multiplicando por 3 en `decimal` y no materializando la fracción. La frontera se
prueba con los dos decimales que la rodean —`33,33 %` por debajo y `33,34 %` por encima—, con el 33 %
exacto, que es el discriminante frente al 33 % del art. 308.1.c), y con los dos desplazamientos
`1/3 − 0,01` y `1/3 + 0,01`, materializados en 32,33 % y 34,33 % por el lado que conserva el signo de la
comparación. En 32,33 % el caso se prueba **dos veces**, sin funciones y con ellas, porque 0,3233 supera
la cuarta parte: sin funciones queda fuera del RETA (`Share_Third_Minus_One_Hundredth`) y con funciones
entra por la presunción 3.º (`Share_Third_Minus_One_Hundredth_With_Direction`), de modo que el par aísla
la causa.

Los umbrales del art. 308.1.c) comparten el número 25 % con la cuarta parte del art. 305.2.b), pero allí
la condición es acumulativa con `is_director`; los casos `Income_At_25_Not_Director` y
`Share_At_Quarter_Without_Direction` prueban los dos lados del mismo número con las dos reglas.

El suelo de la base del grupo 7 se prueba además en su punto de cruce sobre el eje de la base elegida:
`$1,379.99` (por debajo, sube a `$1,380.00`), `$1,380.00` (igual, se queda) y `$1,380.01` (por encima, se
respeta). El importe de la base mínima del grupo 7 lo fija la Ley de Presupuestos Generales del Estado y
no está en `sources/`: aquí se usa `$1,380.00` como valor de trabajo del llamador, y los casos se han
construido con él, no con una cifra legal.

## 4. Clases de entrada obligatorias

### 4.1 `negative_money`

Un importe negativo literal `-$100.00` y `-$500.00`, solo y junto a un importe positivo, en los tres
`scope` del ticket. **En `SsCorporateAutonomoComputableIncome`** el signo se conserva salvo que el precepto
mande acotar a `$0`, y el art. 308 no lo manda —computa «rendimientos íntegros», que pueden ser negativos
cuando la participación devuelve pérdidas—: por eso los casos negativos esperan la suma algebraica y no un
suelo por sumando, `-$100.00 + $1,000.00 = $900.00` (ADR 036 §1.5).
**En `SsCorporateAutonomoContributionFloor`** un importe negativo solo puede entrar por dos vías, y ambas
son datos fuera de dominio del llamador: el mínimo del grupo 7, que se acota en `$0.00` y por tanto no hay
cota (`Floor_Negative_Group_7_Base`, ADR 036 §1.6), y la base elegida, que **no** se acota ni se eleva al
mínimo —publicar `$1,380.00`, o un `$0.00`, a partir de una base negativa fabricaría una cotización válida
sobre un dato inválido (ADR 003 §4.1 y §4.4)—: se declara `ChosenBaseOutOfDomain` con
`definitive_base = Absent` y el `minimum_contribution_base` se publica igual, porque solo depende de los
días y del mínimo del grupo 7 (`Floor_Chosen_Negative` y `Floor_Chosen_Minus_One_Cent_With_Floor` con cota
aplicable; `Floor_Chosen_Negative_No_Floor` y `Floor_Chosen_Minus_One_Cent_No_Floor` sin ella;
`Floor_Chosen_Negative_And_Negative_Group_7_Base` con las dos entradas fuera de dominio).

Las demás clases (`zero_divisor`, `empty_and_singleton_list`, `boundary_dates`) no las declara este
ticket: los tres `scope` reciben escalares y un entero, no listas ni fechas. El cero sí se prueba como
evidencia de blindaje aunque no se exija: `days_registered_in_special_regime = 0`, base elegida `$0.00`
y base del grupo 7 `$0.00`.

## 5. Los escenarios

### 5.A La mitad del capital del art. 305.2.b), párrafo primero, y su independencia de la prueba en contrario

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Just_Below_Half:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Just_Below_Half:
  # 49,99 % < 50 %, pero 3 × 0,4999 = 1,4997 >= 1: la tercera parte (presunción 2.º, no destruida) ya
  # comprende al socio. Ni las funciones ni la presunción 1.º ni la prueba hacen falta → dentro del RETA.
  definition result.capital_share equals 49.99%
  definition result.performs_direction_and_management_functions equals false
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = true
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Just_Below_Half_Presumptions_Rebuted:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Just_Below_Half_Presumptions_Rebuted:
  # El mismo 49,99 % con la prueba en contrario: destruida la presunción 2.º, no queda ninguna causa —
  # no llega a la mitad, no tiene funciones, no hay presunción 1.º y nadie prueba el control → fuera.
  definition result.capital_share equals 49.99%
  definition result.performs_direction_and_management_functions equals false
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals true
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = false
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_At_Half:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_At_Half:
  # «Se entenderá, en todo caso, que se produce tal circunstancia»: 50,00 % basta por sí solo, con los
  # demás hechos en falso y sin funciones de dirección y gerencia.
  definition result.capital_share equals 50%
  definition result.performs_direction_and_management_functions equals false
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = true
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_At_Half_Presumptions_Rebuted:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_At_Half_Presumptions_Rebuted:
  # La mitad del párrafo primero no es presunción —dice «se entenderá, en todo caso», no «se presumirá,
  # salvo prueba en contrario»—, así que la prueba en contrario no la alcanza → dentro del RETA.
  definition result.capital_share equals 50%
  definition result.performs_direction_and_management_functions equals false
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals true
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = true
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Just_Above_Half:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Just_Above_Half:
  # 50,01 % > 50 % → control en todo caso.
  definition result.capital_share equals 50.01%
  definition result.performs_direction_and_management_functions equals false
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = true
```

### 5.B La tercera parte del art. 305.2.b), presunción 2.º

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_At_33_Percent:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_At_33_Percent:
  # El caso que separa los dos umbrales del ticket: 33 % = 0,33 y 3 × 0,33 = 0,99 < 1, así que NO cumple
  # «igual o superior a la tercera parte» → fuera del RETA. El mismo 33 % sí cumple el art. 308.1.c)
  # (caso Income_At_33_Percent).
  definition result.capital_share equals 33%
  definition result.performs_direction_and_management_functions equals false
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = false
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Just_Below_Third:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Just_Below_Third:
  # 33,33 % = 0,3333 y 3 × 0,3333 = 0,9999 < 1 → todavía por debajo de la tercera parte → fuera del RETA.
  definition result.capital_share equals 33.33%
  definition result.performs_direction_and_management_functions equals false
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = false
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Just_Above_Third:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Just_Above_Third:
  # 33,34 % = 0,3334 y 3 × 0,3334 = 1,0002 >= 1 → presunción 2.º cumplida → dentro del RETA. Las
  # funciones de dirección y gerencia no hacen falta para la tercera parte.
  definition result.capital_share equals 33.34%
  definition result.performs_direction_and_management_functions equals false
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = true
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Third_Minus_One_Hundredth:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Third_Minus_One_Hundredth:
  # El punto `1/3 − 0,01` = 0,3233…, aquí 32,33 % (0,3233) por defecto: 3 × 0,3233 = 0,9699 < 1 →
  # por debajo de la tercera parte y de la mitad. SIN funciones de dirección y gerencia tampoco alcanza
  # la cuarta parte, porque 0,3233 > 0,25 pero el precepto exige las funciones («si tiene atribuidas»),
  # así que no opera ninguna presunción → fuera del RETA. Con funciones entra (caso siguiente).
  definition result.capital_share equals 32.33%
  definition result.performs_direction_and_management_functions equals false
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = false
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Third_Minus_One_Hundredth_With_Direction:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Third_Minus_One_Hundredth_With_Direction:
  # El mismo 32,33 % con funciones de dirección y gerencia: no llega a la tercera parte (0,3233 < 0,3333…)
  # pero sí a la cuarta (0,3233 >= 0,25) y la letra 3.º pide justamente esa función → presunción 3.º
  # cumplida → dentro del RETA. El par con el caso anterior fija que a 32,33 % lo que decide no es la
  # participación, sino la función.
  definition result.capital_share equals 32.33%
  definition result.performs_direction_and_management_functions equals true
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = true
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Third_Plus_One_Hundredth:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Third_Plus_One_Hundredth:
  # El punto `1/3 + 0,01` = 0,3433…, aquí 34,33 % (0,3433) por defecto: 3 × 0,3433 = 1,0299 >= 1 →
  # presunción 2.º cumplida, sin funciones ni prueba → dentro. Las funciones van en `true` solo para
  # probar que no son la causa de la inclusión.
  definition result.capital_share equals 34.33%
  definition result.performs_direction_and_management_functions equals true
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = true
```

### 5.C La prueba en contrario del art. 305.2.b), párrafo segundo, sobre la tercera y la cuarta parte

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Thirty_Four_Percent_With_Direction:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Thirty_Four_Percent_With_Direction:
  # 34 % con funciones y sin prueba en contrario: 3 × 0,34 = 1,02 >= 1 (tercera parte) y
  # 4 × 0,34 = 1,36 >= 1 (cuarta parte con funciones), las dos presunciones intactas → dentro del RETA.
  # Es el hermano del caso siguiente, que destruye las dos.
  definition result.capital_share equals 34%
  definition result.performs_direction_and_management_functions equals true
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = true
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Thirty_Four_Percent_With_Direction_Presumptions_Rebuted:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Thirty_Four_Percent_With_Direction_Presumptions_Rebuted:
  # El mismo 34 % con funciones, pero con la prueba en contrario: 3 × 0,34 = 1,02 >= 1 y
  # 4 × 0,34 = 1,36 >= 1, y sin embargo las dos presunciones están destruidas («se presumirá, salvo
  # prueba en contrario»). No llega a la mitad y nadie prueba el control → fuera del RETA.
  # Una implementación que ignore `presumptions_rebutted` devuelve `true` y falla este caso.
  definition result.capital_share equals 34%
  definition result.performs_direction_and_management_functions equals true
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals true
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = false
```

### 5.D La cuarta parte del art. 305.2.b), presunción 3.º, con y sin funciones

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Just_Below_Quarter_With_Direction:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Just_Below_Quarter_With_Direction:
  # 24,99 % < 25 %: las funciones de dirección y gerencia no suplen la participación → fuera.
  definition result.capital_share equals 24.99%
  definition result.performs_direction_and_management_functions equals true
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = false
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_At_Quarter_With_Direction:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_At_Quarter_With_Direction:
  # 25,00 % con funciones de dirección y gerencia: «igual o superior a la cuarta parte …, si tiene
  # atribuidas funciones» → presunción 3.º cumplida → dentro.
  definition result.capital_share equals 25%
  definition result.performs_direction_and_management_functions equals true
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = true
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_At_Quarter_With_Direction_Presumptions_Rebuted:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_At_Quarter_With_Direction_Presumptions_Rebuted:
  # El mismo 25,00 % con funciones, con la presunción 3.º destruida: 0,25 < 0,3333… y no hay otra causa
  # → fuera del RETA. Aísla la presunción de la cuarta parte de la sola concurrencia del hecho.
  definition result.capital_share equals 25%
  definition result.performs_direction_and_management_functions equals true
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals true
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = false
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_At_Quarter_Without_Direction:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_At_Quarter_Without_Direction:
  # El discriminante de la presunción 3.º: el mismo 25,00 % SIN funciones de dirección y gerencia no
  # cumple el precepto (no llega a la tercera parte y no hay prueba de la Administración) → fuera.
  definition result.capital_share equals 25%
  definition result.performs_direction_and_management_functions equals false
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = false
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Just_Above_Quarter_With_Direction:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Just_Above_Quarter_With_Direction:
  # 25,01 % con funciones → presunción 3.º cumplida.
  definition result.capital_share equals 25.01%
  definition result.performs_direction_and_management_functions equals true
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = true
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Just_Above_Quarter_Without_Direction:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Just_Above_Quarter_Without_Direction:
  # 25,01 % sin funciones sigue por debajo de la tercera parte y sin prueba → fuera.
  definition result.capital_share equals 25.01%
  definition result.performs_direction_and_management_functions equals false
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = false
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Thirty_Percent_With_Direction:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Thirty_Percent_With_Direction:
  # 30,00 % está por encima de la cuarta parte y por debajo de la tercera: con funciones, dentro.
  definition result.capital_share equals 30%
  definition result.performs_direction_and_management_functions equals true
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = true
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Tenth_With_Direction:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Tenth_With_Direction:
  # 10,00 % con funciones: por debajo de la cuarta parte, ninguna presunción → fuera. Las funciones
  # no son una causa de inclusión por sí solas.
  definition result.capital_share equals 10%
  definition result.performs_direction_and_management_functions equals true
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = false
```

### 5.E Presunción 1.º, prueba de la Administración y concurrencia de causas

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Zero_Family_Half:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Zero_Family_Half:
  # Presunción 1.º: «al menos, la mitad del capital … distribuido entre socios con los que conviva y a
  # quienes se encuentre unido por vínculo conyugal o de parentesco … hasta el segundo grado». El hecho
  # lo entrega el llamador y la participación propia es irrelevante → dentro.
  definition result.capital_share equals 0%
  definition result.performs_direction_and_management_functions equals false
  definition result.family_holds_at_least_half_of_the_capital equals true
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = true
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Twenty_Family_Half:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Twenty_Family_Half:
  # 20,00 % con el capital repartido entre socios convivientes y parientes hasta el segundo grado: la
  # presunción 1.º opera sin llegar a la tercera parte ni a la cuarta → dentro.
  definition result.capital_share equals 20%
  definition result.performs_direction_and_management_functions equals false
  definition result.family_holds_at_least_half_of_the_capital equals true
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = true
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Zero_Family_Half_Presumptions_Rebuted:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Zero_Family_Half_Presumptions_Rebuted:
  # La presunción 1.º también es «salvo prueba en contrario»: el hecho del capital repartido entre
  # convivientes y parientes, destruido, no comprende a nadie → fuera del RETA.
  definition result.capital_share equals 0%
  definition result.performs_direction_and_management_functions equals false
  definition result.family_holds_at_least_half_of_the_capital equals true
  definition result.presumptions_rebutted equals true
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = false
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Zero_Administration_Proof:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Zero_Administration_Proof:
  # «En los supuestos en que no concurran las circunstancias anteriores, la Administración podrá
  # demostrar … que el trabajador dispone del control efectivo»: sin participación y sin presunciones,
  # la prueba basta → dentro.
  definition result.capital_share equals 0%
  definition result.performs_direction_and_management_functions equals false
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals true
  assertion result.compulsorily_included_in_reta = true
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Zero_No_Grounds:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Zero_No_Grounds:
  # Sin participación, sin presunciones y sin prueba: la premisa subjetiva del precepto no basta para
  # quedar comprendido → fuera.
  definition result.capital_share equals 0%
  definition result.performs_direction_and_management_functions equals false
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = false
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Half_All_Grounds_Concur:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Half_All_Grounds_Concur:
  # Las cinco causas de la letra b) concurren a la vez (50 %, funciones, presunción 1.º, prueba de la
  # Administración). El precepto no ordena prelación entre ellas y la consecuencia es la misma: la
  # cadena de `label`/`exception` no puede saltar por `Conflict` → dentro.
  definition result.capital_share equals 50%
  definition result.performs_direction_and_management_functions equals true
  definition result.family_holds_at_least_half_of_the_capital equals true
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals true
  assertion result.compulsorily_included_in_reta = true
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Thirty_Four_Percent_Rebuted_Administration_Proof:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Thirty_Four_Percent_Rebuted_Administration_Proof:
  # 34 % con las presunciones destruidas y la Administración probando el control: el párrafo final es
  # una vía propia, ajena al «salvo prueba en contrario» del párrafo segundo, y opera aunque las
  # presunciones 1.º a 3.º hayan caído → dentro del RETA.
  definition result.capital_share equals 34%
  definition result.performs_direction_and_management_functions equals true
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals true
  definition result.administration_proves_effective_control equals true
  assertion result.compulsorily_included_in_reta = true
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Sixty_Percent_Presumptions_Rebuted:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Sixty_Percent_Presumptions_Rebuted:
  # 60 % con la prueba en contrario: 0,60 >= 0,50 y la mitad no es presunción —«se entenderá, en todo
  # caso»—, así que la inclusión no depende de ninguna presunción destruible → dentro del RETA.
  definition result.capital_share equals 60%
  definition result.performs_direction_and_management_functions equals false
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals true
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = true
```

### 5.F La participación acotada en `[0, 1]` (ADR 003 §3.e.2)

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Above_One:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Above_One:
  # 120 % es una cuota de titularidad fuera de dominio: se acota a 1 en `[0, 1]` y, con o sin
  # acotación, supera la mitad del capital → dentro.
  definition result.capital_share equals 120%
  definition result.performs_direction_and_management_functions equals false
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = true
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Share_Negative:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoControlTest
scope Test_Oracle_Lgss_W4SS07_Share_Negative:
  # −10 % se acota a 0 y no llega a ninguna presunción → fuera.
  definition result.capital_share equals -10%
  definition result.performs_direction_and_management_functions equals true
  definition result.family_holds_at_least_half_of_the_capital equals false
  definition result.presumptions_rebutted equals false
  definition result.administration_proves_effective_control equals false
  assertion result.compulsorily_included_in_reta = false
```

### 5.G Art. 308.1.c) regla 1.ª: la frontera del 33 por ciento

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Income_At_33_Percent:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome
scope Test_Oracle_Lgss_W4SS07_Income_At_33_Percent:
  # 33,00 % es «igual o superior al 33 %» → se computan los dos sumandos:
  # 500,00 de rendimientos de la participación + 1.000,00 de rendimientos de trabajo = 1.500,00.
  definition result.capital_share equals 33%
  definition result.is_director equals false
  definition result.equity_profit_distributions equals $500.00
  definition result.work_income_from_the_entity equals $1,000.00
  assertion result.computable_income = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Income_Just_Below_33:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome
scope Test_Oracle_Lgss_W4SS07_Income_Just_Below_33:
  # 32,99 % < 33 % y sin la condición de administrador: no hay participación computable y los
  # rendimientos de trabajo de la entidad tampoco se computan («dichas entidades») → 0,00.
  definition result.capital_share equals 32.99%
  definition result.is_director equals false
  definition result.equity_profit_distributions equals $500.00
  definition result.work_income_from_the_entity equals $1,000.00
  assertion result.computable_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Income_Just_Above_33:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome
scope Test_Oracle_Lgss_W4SS07_Income_Just_Above_33:
  # 33,01 % > 33 % → 500,00 + 1.000,00 = 1.500,00.
  definition result.capital_share equals 33.01%
  definition result.is_director equals false
  definition result.equity_profit_distributions equals $500.00
  definition result.work_income_from_the_entity equals $1,000.00
  assertion result.computable_income = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Income_Thirty_Percent_Not_Director:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome
scope Test_Oracle_Lgss_W4SS07_Income_Thirty_Percent_Not_Director:
  # 30,00 % ni llega al 33 % ni tiene la condición de administrador: los dos sumandos se quedan
  # fuera, aunque 30 % supere la cuarta parte del art. 305.2.b) → 0,00.
  definition result.capital_share equals 30%
  definition result.is_director equals false
  definition result.equity_profit_distributions equals $500.00
  definition result.work_income_from_the_entity equals $1,000.00
  assertion result.computable_income = $0.00
```

### 5.H Art. 308.1.c) regla 1.ª: la frontera del 25 por ciento con la condición de administrador

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Income_Just_Below_25_Director:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome
scope Test_Oracle_Lgss_W4SS07_Income_Just_Below_25_Director:
  # 24,99 % con la condición de administrador: por debajo del 25 % no hay cómputo → 0,00.
  definition result.capital_share equals 24.99%
  definition result.is_director equals true
  definition result.equity_profit_distributions equals $500.00
  definition result.work_income_from_the_entity equals $1,000.00
  assertion result.computable_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Income_At_25_Director:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome
scope Test_Oracle_Lgss_W4SS07_Income_At_25_Director:
  # 25,00 % «teniendo la condición de administrador» → 500,00 + 1.000,00 = 1.500,00.
  definition result.capital_share equals 25%
  definition result.is_director equals true
  definition result.equity_profit_distributions equals $500.00
  definition result.work_income_from_the_entity equals $1,000.00
  assertion result.computable_income = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Income_At_25_Not_Director:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome
scope Test_Oracle_Lgss_W4SS07_Income_At_25_Not_Director:
  # El discriminante del 25 %: el mismo 25,00 % SIN la condición de administrador no llega al 33 %
  # → 0,00.
  definition result.capital_share equals 25%
  definition result.is_director equals false
  definition result.equity_profit_distributions equals $500.00
  definition result.work_income_from_the_entity equals $1,000.00
  assertion result.computable_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Income_Just_Above_25_Director:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome
scope Test_Oracle_Lgss_W4SS07_Income_Just_Above_25_Director:
  # 25,01 % con la condición de administrador → 1.500,00.
  definition result.capital_share equals 25.01%
  definition result.is_director equals true
  definition result.equity_profit_distributions equals $500.00
  definition result.work_income_from_the_entity equals $1,000.00
  assertion result.computable_income = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Income_Just_Above_25_Not_Director:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome
scope Test_Oracle_Lgss_W4SS07_Income_Just_Above_25_Not_Director:
  # 25,01 % sin la condición de administrador: sigue por debajo del 33 % → 0,00.
  definition result.capital_share equals 25.01%
  definition result.is_director equals false
  definition result.equity_profit_distributions equals $500.00
  definition result.work_income_from_the_entity equals $1,000.00
  assertion result.computable_income = $0.00
```

### 5.I Art. 308.1.c): importes, cero y signo

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Income_Zero_Amounts_Met:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome
scope Test_Oracle_Lgss_W4SS07_Income_Zero_Amounts_Met:
  # 40 % cumple el umbral y los dos sumandos son cero: 0,00 + 0,00 = 0,00.
  definition result.capital_share equals 40%
  definition result.is_director equals false
  definition result.equity_profit_distributions equals $0.00
  definition result.work_income_from_the_entity equals $0.00
  assertion result.computable_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Income_Zero_Amounts_Not_Met:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome
scope Test_Oracle_Lgss_W4SS07_Income_Zero_Amounts_Not_Met:
  # 10 % no cumple el umbral y no hay importes: 0,00 por las dos vías.
  definition result.capital_share equals 10%
  definition result.is_director equals false
  definition result.equity_profit_distributions equals $0.00
  definition result.work_income_from_the_entity equals $0.00
  assertion result.computable_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Income_One_Cent:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome
scope Test_Oracle_Lgss_W4SS07_Income_One_Cent:
  # 34 % cumple el umbral y el primer céntimo de rendimiento de trabajo se computa íntegro:
  # 0,00 + 0,01 = 0,01.
  definition result.capital_share equals 34%
  definition result.is_director equals false
  definition result.equity_profit_distributions equals $0.00
  definition result.work_income_from_the_entity equals $0.01
  assertion result.computable_income = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Income_Negative_Equity_Positive_Work:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome
scope Test_Oracle_Lgss_W4SS07_Income_Negative_Equity_Positive_Work:
  # Los dos sumandos se acumulan con su signo: −100,00 de rendimientos de la participación +
  # 1.000,00 de trabajo = 900,00. (Un suelo por sumando daría 0,00 + 1.000,00 = 1.000,00.)
  definition result.capital_share equals 40%
  definition result.is_director equals false
  definition result.equity_profit_distributions equals -$100.00
  definition result.work_income_from_the_entity equals $1,000.00
  assertion result.computable_income = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Income_Negative_Both:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome
scope Test_Oracle_Lgss_W4SS07_Income_Negative_Both:
  # Los dos sumandos negativos: −500,00 + (−100,00) = −600,00. El art. 308 computa «rendimientos
  # íntegros» y no fija un suelo, así que el resultado se conserva con signo.
  definition result.capital_share equals 40%
  definition result.is_director equals false
  definition result.equity_profit_distributions equals -$500.00
  definition result.work_income_from_the_entity equals -$100.00
  assertion result.computable_income = -$600.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Income_Negative_Not_Met:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome
scope Test_Oracle_Lgss_W4SS07_Income_Negative_Not_Met:
  # Sin umbral, los rendimientos negativos tampoco se computan: 0,00, no −200,00.
  definition result.capital_share equals 10%
  definition result.is_director equals false
  definition result.equity_profit_distributions equals -$100.00
  definition result.work_income_from_the_entity equals -$100.00
  assertion result.computable_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Income_Large_Amounts:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome
scope Test_Oracle_Lgss_W4SS07_Income_Large_Amounts:
  # 60 % cumple el umbral: 123.456,78 + 98.765,43 = 222.222,21, sin redondeo de ningún tipo
  # (suma exacta de importes en `money`).
  definition result.capital_share equals 60%
  definition result.is_director equals false
  definition result.equity_profit_distributions equals $123,456.78
  definition result.work_income_from_the_entity equals $98,765.43
  assertion result.computable_income = $222,222.21
```

### 5.J Art. 308.1.a) regla 4.ª: la frontera de los noventa días

Contrato recongelado por el ADR 052 sobre el del ADR 046: las dos cuantías son opcionales
(`minimum_contribution_base` y `definitive_base`, ambas `optional of money`) y `definitive_base_status`
(`SsDefinitiveBaseStatus`) declara el caso. La cota se publica solo cuando existe: con noventa días o más
del párrafo segundo (`:5641`) y una base mínima positiva, `Present content` del mínimo; con menos de
noventa días no hay cota que publicar y queda `Absent` —no un `$0.00` que se leería como mínimo legal—;
con la base mínima no positiva y el requisito cumplido, el dato está fuera de dominio y también `Absent`.
El importe de referencia del mínimo del grupo 7 sigue siendo `$1,380.00`, dato de trabajo del llamador:
la cifra la fija la Ley de Presupuestos Generales del Estado y no está en `sources/`. Las aserciones sobre
la enumeración usan el constructor sin prefijo, como el resto de los ficheros de tests de la flota; las
del opcional, `Present content …` y `Absent`.

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Floor_Days_89_Chosen_Below:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor
scope Test_Oracle_Lgss_W4SS07_Floor_Days_89_Chosen_Below:
  # 89 días < 90: el párrafo segundo no se cumple, la regla 4.ª no aplica cota y `minimum_contribution_base`
  # queda `Absent`. La base definitiva es la elegida: 1.000,00. El estado nombra la razón: el mínimo del
  # grupo 7 no es aplicable por días insuficientes (ADR 052).
  definition result.general_regime_group_7_minimum_base equals $1,380.00
  definition result.days_registered_in_special_regime equals 89
  definition result.chosen_contribution_base equals $1,000.00
  assertion result.minimum_contribution_base = Absent
  assertion result.definitive_base_status = Group7MinimumNotApplicableInsufficientDays
  assertion result.definitive_base = Present content $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Floor_Days_90_Chosen_Below:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor
scope Test_Oracle_Lgss_W4SS07_Floor_Days_90_Chosen_Below:
  # 90 días: «bastará con haber figurado noventa días en alta» → la cota opera. Cota = 1.380,00 y base
  # definitiva = max(1.000,00; 1.380,00) = 1.380,00, con mínimo del grupo 7.
  definition result.general_regime_group_7_minimum_base equals $1,380.00
  definition result.days_registered_in_special_regime equals 90
  definition result.chosen_contribution_base equals $1,000.00
  assertion result.minimum_contribution_base = Present content $1,380.00
  assertion result.definitive_base_status = BaseDeterminedWithGroup7Minimum
  assertion result.definitive_base = Present content $1,380.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Floor_Days_91_Chosen_Below:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor
scope Test_Oracle_Lgss_W4SS07_Floor_Days_91_Chosen_Below:
  # 91 días > 90: idéntico a 90. Cota = 1.380,00 y base = max(1.000,00; 1.380,00) = 1.380,00, con
  # mínimo del grupo 7.
  definition result.general_regime_group_7_minimum_base equals $1,380.00
  definition result.days_registered_in_special_regime equals 91
  definition result.chosen_contribution_base equals $1,000.00
  assertion result.minimum_contribution_base = Present content $1,380.00
  assertion result.definitive_base_status = BaseDeterminedWithGroup7Minimum
  assertion result.definitive_base = Present content $1,380.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Floor_Days_Zero_Chosen_Below:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor
scope Test_Oracle_Lgss_W4SS07_Floor_Days_Zero_Chosen_Below:
  # 0 días en alta: el interruptor de los noventa días está cerrado y el `scope` no divide por nada.
  # No hay cota que publicar (`Absent`) y la base definitiva es la elegida: 1.000,00.
  definition result.general_regime_group_7_minimum_base equals $1,380.00
  definition result.days_registered_in_special_regime equals 0
  definition result.chosen_contribution_base equals $1,000.00
  assertion result.minimum_contribution_base = Absent
  assertion result.definitive_base_status = Group7MinimumNotApplicableInsufficientDays
  assertion result.definitive_base = Present content $1,000.00
```

### 5.K Art. 308.1.a) regla 4.ª: el cruce de la base elegida con la del grupo 7 y la base elegida fuera de dominio

Primer bloque: la base elegida es un dato válido (`>= $0.00`) y se cruza con el mínimo del grupo 7. La
base definitiva es `Present content` del máximo de las dos; el estado dice si el mínimo del grupo 7 era
aplicable (noventa días o más **y** mínimo positivo), **no** si la cota llegó a elevar la base: a
`$1,380.01` la cota era aplicable y aun así la base se queda en la elegida.

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_One_Cent_Below:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor
scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_One_Cent_Below:
  # 1.379,99 < 1.380,00 → «la base de cotización definitiva no podrá ser inferior a dicha base mínima»:
  # max(1.379,99; 1.380,00) = 1.380,00. Cota aplicable (1.380,00 > 0,00).
  definition result.general_regime_group_7_minimum_base equals $1,380.00
  definition result.days_registered_in_special_regime equals 90
  definition result.chosen_contribution_base equals $1,379.99
  assertion result.minimum_contribution_base = Present content $1,380.00
  assertion result.definitive_base_status = BaseDeterminedWithGroup7Minimum
  assertion result.definitive_base = Present content $1,380.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_At_Threshold:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor
scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_At_Threshold:
  # Base elegida igual a la mínima: 1.380,00 no es inferior a 1.380,00 → max(1.380,00; 1.380,00) =
  # 1.380,00, con mínimo del grupo 7 aplicable.
  definition result.general_regime_group_7_minimum_base equals $1,380.00
  definition result.days_registered_in_special_regime equals 90
  definition result.chosen_contribution_base equals $1,380.00
  assertion result.minimum_contribution_base = Present content $1,380.00
  assertion result.definitive_base_status = BaseDeterminedWithGroup7Minimum
  assertion result.definitive_base = Present content $1,380.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_One_Cent_Above:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor
scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_One_Cent_Above:
  # 1.380,01 > 1.380,00 → la base elegida se respeta: max(1.380,01; 1.380,00) = 1.380,01. La cota se
  # publica (1.380,00) y era aplicable, aunque no elevara la base.
  definition result.general_regime_group_7_minimum_base equals $1,380.00
  definition result.days_registered_in_special_regime equals 90
  definition result.chosen_contribution_base equals $1,380.01
  assertion result.minimum_contribution_base = Present content $1,380.00
  assertion result.definitive_base_status = BaseDeterminedWithGroup7Minimum
  assertion result.definitive_base = Present content $1,380.01
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_Zero:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor
scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_Zero:
  # Base elegida 0,00 con 90 días: es un dato válido (no es negativa) y la cota la eleva:
  # max(0,00; 1.380,00) = 1.380,00, con mínimo del grupo 7 aplicable.
  definition result.general_regime_group_7_minimum_base equals $1,380.00
  definition result.days_registered_in_special_regime equals 90
  definition result.chosen_contribution_base equals $0.00
  assertion result.minimum_contribution_base = Present content $1,380.00
  assertion result.definitive_base_status = BaseDeterminedWithGroup7Minimum
  assertion result.definitive_base = Present content $1,380.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_One_Cent:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor
scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_One_Cent:
  # Primer céntimo de base elegida con 90 días: max(0,01; 1.380,00) = 1.380,00, con mínimo del grupo 7
  # aplicable.
  definition result.general_regime_group_7_minimum_base equals $1,380.00
  definition result.days_registered_in_special_regime equals 90
  definition result.chosen_contribution_base equals $0.01
  assertion result.minimum_contribution_base = Present content $1,380.00
  assertion result.definitive_base_status = BaseDeterminedWithGroup7Minimum
  assertion result.definitive_base = Present content $1,380.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_Zero_No_Floor:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor
scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_Zero_No_Floor:
  # Sin noventa días y base elegida 0,00: no hay cota (`minimum_contribution_base` = `Absent`). El 0,00
  # se publica como base determinada (la elegida era válida), porque no hay cota que aplicar.
  definition result.general_regime_group_7_minimum_base equals $1,380.00
  definition result.days_registered_in_special_regime equals 89
  definition result.chosen_contribution_base equals $0.00
  assertion result.minimum_contribution_base = Absent
  assertion result.definitive_base_status = Group7MinimumNotApplicableInsufficientDays
  assertion result.definitive_base = Present content $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_Above_No_Floor:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor
scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_Above_No_Floor:
  # 89 días y base elegida por encima de la mínima: 1.500,00, sin mínimo del grupo 7. La cota queda
  # `Absent` porque no hay cota que aplicar, no porque el mínimo sea cero.
  definition result.general_regime_group_7_minimum_base equals $1,380.00
  definition result.days_registered_in_special_regime equals 89
  definition result.chosen_contribution_base equals $1,500.00
  assertion result.minimum_contribution_base = Absent
  assertion result.definitive_base_status = Group7MinimumNotApplicableInsufficientDays
  assertion result.definitive_base = Present content $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_Above_With_Floor:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor
scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_Above_With_Floor:
  # 360 días y base elegida por encima: la cota se publica (1.380,00) y
  # max(1.500,00; 1.380,00) = 1.500,00. El estado NO dice que la cota no elevara la base.
  definition result.general_regime_group_7_minimum_base equals $1,380.00
  definition result.days_registered_in_special_regime equals 360
  definition result.chosen_contribution_base equals $1,500.00
  assertion result.minimum_contribution_base = Present content $1,380.00
  assertion result.definitive_base_status = BaseDeterminedWithGroup7Minimum
  assertion result.definitive_base = Present content $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Floor_Zero_Group_7_Base:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor
scope Test_Oracle_Lgss_W4SS07_Floor_Zero_Group_7_Base:
  # Base mínima del grupo 7 en 0,00 con 90 días: el requisito de los noventa días la hace aplicable y una
  # base mínima legal no puede ser 0,00, así que es un dato fuera de dominio. `Group7MinimumOutOfDomain`
  # y las dos cuantías `Absent`: no se publica ni 0,00 como mínimo ni 1.000,00 como base definitiva.
  definition result.general_regime_group_7_minimum_base equals $0.00
  definition result.days_registered_in_special_regime equals 90
  definition result.chosen_contribution_base equals $1,000.00
  assertion result.minimum_contribution_base = Absent
  assertion result.definitive_base_status = Group7MinimumOutOfDomain
  assertion result.definitive_base = Absent
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Floor_Negative_Group_7_Base:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor
scope Test_Oracle_Lgss_W4SS07_Floor_Negative_Group_7_Base:
  # Mínimo del grupo 7 negativo: −500,00 es un dato fuera de dominio del llamador (la LPGE nunca fija un
  # mínimo negativo) y no se acota en $0,00 (ADR 052). `Group7MinimumOutOfDomain` y las dos cuantías
  # `Absent`: no se publica ni 0,00 como mínimo ni 1.000,00 como base definitiva.
  definition result.general_regime_group_7_minimum_base equals -$500.00
  definition result.days_registered_in_special_regime equals 90
  definition result.chosen_contribution_base equals $1,000.00
  assertion result.minimum_contribution_base = Absent
  assertion result.definitive_base_status = Group7MinimumOutOfDomain
  assertion result.definitive_base = Absent
```

Segundo bloque: la base elegida **negativa**. No es una base, es un dato fuera de dominio del
llamador: el `scope` no la acota, no la eleva a la cota del grupo 7 y no la convierte en `$0.00`;
publica `ChosenBaseOutOfDomain` y `Absent`, tanto con cota aplicable como sin ella, porque publicar el
mínimo (o un cero) a partir de una base negativa fabricaría una cotización válida sobre un dato inválido
(ADR 003 §4.1 y §4.4). `minimum_contribution_base` sigue dependiendo solo de los días y del mínimo del
grupo 7, de modo que se publica cuando la cota existe y queda `Absent` cuando no (ADR 052).

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_Negative:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor
scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_Negative:
  # Base elegida −500,00 con 360 días, cota aplicable 1.380,00. max(−500,00; 1.380,00) sería
  # 1.380,00, pero una base negativa no es una base: ChosenBaseOutOfDomain y definitiva Absent.
  definition result.general_regime_group_7_minimum_base equals $1,380.00
  definition result.days_registered_in_special_regime equals 360
  definition result.chosen_contribution_base equals -$500.00
  assertion result.minimum_contribution_base = Present content $1,380.00
  assertion result.definitive_base_status = ChosenBaseOutOfDomain
  assertion result.definitive_base = Absent
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_Negative_No_Floor:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor
scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_Negative_No_Floor:
  # Base elegida −500,00 con 89 días y sin cota: tampoco se publica −500,00 ni se acota a 0,00;
  # ChosenBaseOutOfDomain y definitiva Absent. La cota no existe: `Absent`.
  definition result.general_regime_group_7_minimum_base equals $1,380.00
  definition result.days_registered_in_special_regime equals 89
  definition result.chosen_contribution_base equals -$500.00
  assertion result.minimum_contribution_base = Absent
  assertion result.definitive_base_status = ChosenBaseOutOfDomain
  assertion result.definitive_base = Absent
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_Minus_One_Cent_With_Floor:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor
scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_Minus_One_Cent_With_Floor:
  # Una base elegida negativa de un céntimo, −0,01, es tan fuera de dominio como −500,00: con 90 días y
  # cota 1.380,00 → ChosenBaseOutOfDomain y definitiva Absent (no 1.380,00).
  definition result.general_regime_group_7_minimum_base equals $1,380.00
  definition result.days_registered_in_special_regime equals 90
  definition result.chosen_contribution_base equals -$0.01
  assertion result.minimum_contribution_base = Present content $1,380.00
  assertion result.definitive_base_status = ChosenBaseOutOfDomain
  assertion result.definitive_base = Absent
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_Minus_One_Cent_No_Floor:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor
scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_Minus_One_Cent_No_Floor:
  # Y sin cota: una base de cero euros sería una cotización fabricada, así que con 89 días también
  # ChosenBaseOutOfDomain y definitiva Absent.
  definition result.general_regime_group_7_minimum_base equals $1,380.00
  definition result.days_registered_in_special_regime equals 89
  definition result.chosen_contribution_base equals -$0.01
  assertion result.minimum_contribution_base = Absent
  assertion result.definitive_base_status = ChosenBaseOutOfDomain
  assertion result.definitive_base = Absent
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Floor_Negative_Days:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor
scope Test_Oracle_Lgss_W4SS07_Floor_Negative_Days:
  # Días en alta negativos (−1): el precepto cuenta días en alta y una cifra negativa no es un cómputo.
  # Es un dato fuera de dominio del llamador: `DaysOutOfDomain` y las dos cuantías `Absent`, sin publicar
  # la base elegida como si el requisito de los noventa días se hubiera evaluado (ADR 052).
  definition result.general_regime_group_7_minimum_base equals $1,380.00
  definition result.days_registered_in_special_regime equals -1
  definition result.chosen_contribution_base equals $1,000.00
  assertion result.minimum_contribution_base = Absent
  assertion result.definitive_base_status = DaysOutOfDomain
  assertion result.definitive_base = Absent
```

```catala
#[test]
declaration scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_Negative_And_Negative_Group_7_Base:
  output result scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor
scope Test_Oracle_Lgss_W4SS07_Floor_Chosen_Negative_And_Negative_Group_7_Base:
  # Los dos datos fuera de dominio a la vez: mínimo del grupo 7 −500,00 (no se acota: queda `Absent`) y
  # base elegida −0,01. El estado de la base elegida manda (`ChosenBaseOutOfDomain`) y la definitiva es
  # `Absent`: el dato inválido del mínimo no sanea el de la base ni al contrario.
  definition result.general_regime_group_7_minimum_base equals -$500.00
  definition result.days_registered_in_special_regime equals 90
  definition result.chosen_contribution_base equals -$0.01
  assertion result.minimum_contribution_base = Absent
  assertion result.definitive_base_status = ChosenBaseOutOfDomain
  assertion result.definitive_base = Absent
```

## 6. Resumen de los casos y su cálculo a mano

### 6.1 `SsCorporateAutonomoControlTest` (art. 305.2.b)

Los cinco hechos van escritos en cada caso; `presumptions_rebutted` en `false` salvo donde el nombre lo
dice.

| Caso | Participación | Funciones | Presunción 1.º | Prueba en contrario | Prueba de la Admón. | Regla que decide | Esperado |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Share_Just_Below_Half` | 49,99 % | no | no | no | no | `3 × 0,4999 = 1,4997 ≥ 1` → presunción 2.º | `true` |
| `Share_Just_Below_Half_Presumptions_Rebuted` | 49,99 % | no | no | **sí** | no | tercio destruido y mitad no alcanzada | `false` |
| `Share_At_Half` | 50,00 % | no | no | no | no | «en todo caso», la mitad | `true` |
| `Share_At_Half_Presumptions_Rebuted` | 50,00 % | no | no | **sí** | no | la mitad no es presunción | `true` |
| `Share_Just_Above_Half` | 50,01 % | no | no | no | no | «al menos, la mitad» | `true` |
| `Share_At_33_Percent` | 33,00 % | no | no | no | no | `3 × 0,33 = 0,99 < 1` | `false` |
| `Share_Just_Below_Third` | 33,33 % | no | no | no | no | `3 × 0,3333 = 0,9999 < 1` | `false` |
| `Share_Just_Above_Third` | 33,34 % | no | no | no | no | presunción 2.º (`1,0002 ≥ 1`) | `true` |
| `Share_Third_Minus_One_Hundredth` | 32,33 % | no | no | no | no | `0,9699 < 1` y cuarta parte sin funciones | `false` |
| `Share_Third_Minus_One_Hundredth_With_Direction` | 32,33 % | **sí** | no | no | no | presunción 3.º (`0,3233 ≥ 0,25`) | `true` |
| `Share_Third_Plus_One_Hundredth` | 34,33 % | sí | no | no | no | presunción 2.º (`1,0299 ≥ 1`) | `true` |
| `Share_Thirty_Four_Percent_With_Direction` | 34,00 % | sí | no | no | no | presunciones 2.º y 3.º intactas | `true` |
| `Share_Thirty_Four_Percent_With_Direction_Presumptions_Rebuted` | 34,00 % | sí | no | **sí** | no | `1,02 ≥ 1` y `1,36 ≥ 1`, pero destruidas | `false` |
| `Share_Just_Below_Quarter_With_Direction` | 24,99 % | sí | no | no | no | ni cuarta parte ni tercera | `false` |
| `Share_At_Quarter_With_Direction` | 25,00 % | sí | no | no | no | presunción 3.º | `true` |
| `Share_At_Quarter_With_Direction_Presumptions_Rebuted` | 25,00 % | sí | no | **sí** | no | `0,25 < 0,3333…` y presunción 3.º destruida | `false` |
| `Share_At_Quarter_Without_Direction` | 25,00 % | no | no | no | no | presunción 3.º incompleta | `false` |
| `Share_Just_Above_Quarter_With_Direction` | 25,01 % | sí | no | no | no | presunción 3.º | `true` |
| `Share_Just_Above_Quarter_Without_Direction` | 25,01 % | no | no | no | no | presunción 3.º incompleta | `false` |
| `Share_Thirty_Percent_With_Direction` | 30,00 % | sí | no | no | no | presunción 3.º | `true` |
| `Share_Tenth_With_Direction` | 10,00 % | sí | no | no | no | ninguna | `false` |
| `Share_Zero_Family_Half` | 0 % | no | **sí** | no | no | presunción 1.º | `true` |
| `Share_Twenty_Family_Half` | 20 % | no | **sí** | no | no | presunción 1.º | `true` |
| `Share_Zero_Family_Half_Presumptions_Rebuted` | 0 % | no | **sí** | **sí** | no | presunción 1.º destruida | `false` |
| `Share_Zero_Administration_Proof` | 0 % | no | no | no | **sí** | párrafo final | `true` |
| `Share_Zero_No_Grounds` | 0 % | no | no | no | no | ninguna | `false` |
| `Share_Half_All_Grounds_Concur` | 50 % | sí | sí | no | sí | las cinco a la vez, sin prelación | `true` |
| `Share_Thirty_Four_Percent_Rebuted_Administration_Proof` | 34 % | sí | no | **sí** | **sí** | párrafo final, ajeno a la presunción | `true` |
| `Share_Sixty_Percent_Presumptions_Rebuted` | 60 % | no | no | **sí** | no | «en todo caso» (`0,60 ≥ 0,50`) | `true` |
| `Share_Above_One` | 120 % | no | no | no | no | acotado a 1 → mitad | `true` |
| `Share_Negative` | −10 % | sí | no | no | no | acotado a 0 → ninguna | `false` |

### 6.2 `SsCorporateAutonomoComputableIncome` (art. 308.1.c regla 1.ª, párr. 5.º)

| Caso | Participación / administrador | Sumandos | Cálculo | Esperado |
| :--- | :--- | :--- | :--- | :--- |
| `Income_At_33_Percent` | 33,00 % / no | 500,00 + 1.000,00 | umbral sí | `$1,500.00` |
| `Income_Just_Below_33` | 32,99 % / no | 500,00 + 1.000,00 | umbral no | `$0.00` |
| `Income_Just_Above_33` | 33,01 % / no | 500,00 + 1.000,00 | umbral sí | `$1,500.00` |
| `Income_Thirty_Percent_Not_Director` | 30,00 % / no | 500,00 + 1.000,00 | umbral no | `$0.00` |
| `Income_Just_Below_25_Director` | 24,99 % / sí | 500,00 + 1.000,00 | umbral no | `$0.00` |
| `Income_At_25_Director` | 25,00 % / sí | 500,00 + 1.000,00 | umbral sí | `$1,500.00` |
| `Income_At_25_Not_Director` | 25,00 % / no | 500,00 + 1.000,00 | umbral no | `$0.00` |
| `Income_Just_Above_25_Director` | 25,01 % / sí | 500,00 + 1.000,00 | umbral sí | `$1,500.00` |
| `Income_Just_Above_25_Not_Director` | 25,01 % / no | 500,00 + 1.000,00 | umbral no | `$0.00` |
| `Income_Zero_Amounts_Met` | 40,00 % / no | 0,00 + 0,00 | 0,00 | `$0.00` |
| `Income_Zero_Amounts_Not_Met` | 10,00 % / no | 0,00 + 0,00 | umbral no | `$0.00` |
| `Income_One_Cent` | 34,00 % / no | 0,00 + 0,01 | 0,00 + 0,01 | `$0.01` |
| `Income_Negative_Equity_Positive_Work` | 40,00 % / no | −100,00 + 1.000,00 | signo conservado | `$900.00` |
| `Income_Negative_Both` | 40,00 % / no | −500,00 − 100,00 | signo conservado | `-$600.00` |
| `Income_Negative_Not_Met` | 10,00 % / no | −100,00 − 100,00 | umbral no | `$0.00` |
| `Income_Large_Amounts` | 60,00 % / no | 123.456,78 + 98.765,43 | suma exacta | `$222,222.21` |

### 6.3 `SsCorporateAutonomoContributionFloor` (art. 308.1.a regla 4.ª)

Base mínima del grupo 7 de trabajo: `$1,380.00` (dato del llamador, no fijado en `sources/`). Contrato
recongelado (ADR 046): tres salidas — `minimum_contribution_base`, `definitive_base_status` y
`definitive_base` (`optional of money`). **19 casos y 57 aserciones** en 5.J y 5.K (tres aserciones por
caso).

Fórmulas del contrato recongelado por el ADR 052, escritas como las describe el texto: ninguna cuantía se
publica si el dato del llamador está fuera de dominio, y la cota solo existe con el requisito de los
noventa días cumplido y una base mínima positiva.

```text
days_registered_in_special_regime < 0  → status = DaysOutOfDomain
                                         minimum = Absent, definitive_base = Absent

chosen_contribution_base < $0.00       → status = ChosenBaseOutOfDomain
                                         minimum = (90 días o más y mínimo positivo) ? Present mínimo : Absent
                                         definitive_base = Absent

90 días o más y mínimo <= $0.00        → status = Group7MinimumOutOfDomain
                                         minimum = Absent, definitive_base = Absent

90 días o más y mínimo > $0.00         → status = BaseDeterminedWithGroup7Minimum
                                         minimum = Present mínimo
                                         definitive_base = Present max(chosen, mínimo)

0 a 89 días                            → status = Group7MinimumNotApplicableInsufficientDays
                                         minimum = Absent
                                         definitive_base = Present chosen
```

- **Frontera de los noventa días (`>= 90`: «bastará con haber figurado noventa días en alta», `:5641`):**
  `Floor_Days_89_Chosen_Below` (89 días, elegida 1.000,00) → cota `Absent`,
  `Group7MinimumNotApplicableInsufficientDays`, `Present content $1,000.00`.

- **Frontera en el valor exacto:** `Floor_Days_90_Chosen_Below` (90 días, elegida 1.000,00) → cota
  `$1,380.00`, `BaseDeterminedWithGroup7Minimum`, `Present content $1,380.00`:
  `max(1.000,00; 1.380,00) = 1.380,00`.

- **Frontera por encima:** `Floor_Days_91_Chosen_Below` (91 días, elegida 1.000,00) → cota `$1,380.00`,
  `BaseDeterminedWithGroup7Minimum`, `Present content $1,380.00`.

- **Cero días:** `Floor_Days_Zero_Chosen_Below` (0 días, elegida 1.000,00) → cota `Absent`,
  `Group7MinimumNotApplicableInsufficientDays`, `Present content $1,000.00`.

- **Días negativos:** `Floor_Negative_Days` (−1 día, elegida 1.000,00) → `DaysOutOfDomain` y las dos
  cuantías `Absent`: un número negativo de días en alta no es un requisito incumplido sino un dato fuera
  de dominio, y no se publica la base elegida como si el requisito se hubiera evaluado.

- **Cruce por debajo del mínimo, `u − 0,01`:** `Floor_Chosen_One_Cent_Below` (90 días, elegida 1.379,99) →
  cota `$1,380.00`, `BaseDeterminedWithGroup7Minimum`, `Present content $1,380.00`.

- **Cruce en el mínimo, `u`:** `Floor_Chosen_At_Threshold` (90 días, elegida 1.380,00) → cota `$1,380.00`,
  `BaseDeterminedWithGroup7Minimum`, `Present content $1,380.00`.

- **Cruce por encima del mínimo, `u + 0,01`:** `Floor_Chosen_One_Cent_Above` (90 días, elegida 1.380,01) →
  cota `$1,380.00`, `BaseDeterminedWithGroup7Minimum`, `Present content $1,380.01`. **Este caso fija que el
  estado no dice si la cota elevó la base:** la cota era aplicable y no la elevó.

- **Base elegida `$0.00` con cota:** `Floor_Chosen_Zero` (90 días, elegida 0,00) → cota `$1,380.00`,
  `BaseDeterminedWithGroup7Minimum`, `Present content $1,380.00`. El cero es un dato válido: se eleva.

- **Base elegida `$0.00` sin cota:** `Floor_Chosen_Zero_No_Floor` (89 días, elegida 0,00) → cota `Absent`,
  `Group7MinimumNotApplicableInsufficientDays`, `Present content $0.00`.

- **Primer céntimo de base elegida con cota:** `Floor_Chosen_One_Cent` (90 días, elegida 0,01) → cota
  `$1,380.00`, `BaseDeterminedWithGroup7Minimum`, `Present content $1,380.00`.

- **Elegida por encima y sin cota:** `Floor_Chosen_Above_No_Floor` (89 días, elegida 1.500,00) → cota
  `Absent`, `Group7MinimumNotApplicableInsufficientDays`, `Present content $1,500.00`.

- **Elegida por encima con cota:** `Floor_Chosen_Above_With_Floor` (360 días, elegida 1.500,00) → cota
  `$1,380.00`, `BaseDeterminedWithGroup7Minimum`, `Present content $1,500.00`.

- **Mínimo del grupo 7 en `$0.00`:** `Floor_Zero_Group_7_Base` (90 días, elegida 1.000,00) → una base
  mínima legal no puede ser 0,00 cuando el requisito la hace aplicable: `Group7MinimumOutOfDomain`, cota
  `Absent` y definitiva `Absent`. No se publica `$1,000.00` como si no hubiera cota.

- **Mínimo del grupo 7 negativo (dato fuera de dominio del llamador):** `Floor_Negative_Group_7_Base`
  (90 días, mínimo −500,00, elegida 1.000,00) → `Group7MinimumOutOfDomain`, cota `Absent` y definitiva
  `Absent`. Ya no se acota en `$0.00` (ADR 052).

- **Base elegida negativa con cota aplicable:** `Floor_Chosen_Negative` (360 días, mínimo 1.380,00, elegida
  −500,00) → cota `$1,380.00`, `ChosenBaseOutOfDomain`, `Absent`. `max(−500,00; 1.380,00) = 1.380,00` **no**
  se publica: una base negativa no es una base (ADR 003 §4.1 y §4.4).

- **Base elegida negativa sin cota:** `Floor_Chosen_Negative_No_Floor` (89 días, mínimo 1.380,00, elegida
  −500,00) → cota `Absent`, `ChosenBaseOutOfDomain`, `Absent`. No se publica ni `-$500.00` ni `$0.00`.

- **Base elegida negativa de un céntimo con cota:** `Floor_Chosen_Minus_One_Cent_With_Floor` (90 días,
  mínimo 1.380,00, elegida −0,01) → cota `$1,380.00`, `ChosenBaseOutOfDomain`, `Absent`. El signo basta:
  `−0,01 < 0,00` es tan fuera de dominio como `−500,00`.

- **Base elegida negativa de un céntimo sin cota:** `Floor_Chosen_Minus_One_Cent_No_Floor` (89 días, mínimo
  1.380,00, elegida −0,01) → cota `Absent`, `ChosenBaseOutOfDomain`, `Absent`.

- **Los dos datos fuera de dominio a la vez:** `Floor_Chosen_Negative_And_Negative_Group_7_Base` (90 días,
  mínimo −500,00, elegida −0,01) → `ChosenBaseOutOfDomain`, cota `Absent` y definitiva `Absent`. El mínimo
  inválido no sanea la base elegida ni al contrario.

- **Resumen de los cambios de lectura frente al fichero histórico:** (i) `definitive_base_floored_at_group_7`,
  que siempre era un `money`, pasa a `definitive_base`, un opcional, y en los casos históricos válidos vale
  `Present content` del mismo importe que antes —salvo `Floor_Chosen_Negative`, que pasa a `Absent`—;
  (ii) cada caso añade la aserción del estado, que ya no depende de si el mínimo publicado es `> $0.00` sino
  del dato que decide; (iii) `minimum_contribution_base` pasa a opcional y deja de valer `$0.00` sin cota; y
  (iv) los casos con mínimo del grupo 7 no positivo cambian de una base determinada a `Absent`, que es la
  corrección de ADR 052.

## 7. Dudas que este fichero deja abiertas

Se detallan en `docs/ticket_reports/W4-SS-07__oracle.json` (`open_doubts`). En resumen:

- **D1.** El art. 305.2.e) comparte con la letra b) el umbral del 50 por ciento, pero su cláusula «salvo
  que acrediten que el ejercicio del control efectivo de la sociedad requiere el concurso de personas
  ajenas a las relaciones familiares» no tiene entrada en el contrato congelado: no se prueban esos
  supuestos, solo la parte que comparte umbral.
- **D2.** Las tres presunciones caen con una sola entrada, `presumptions_rebutted`. El texto no dice si
  la prueba en contrario se produce presunción a presunción o en bloque; el contrato congelado la modela
  en bloque y este fichero lo prueba así. Si alguna vez hiciera falta destruir solo la tercera parte,
  habría que recongelar la `catala-metadata` con una entrada por presunción.
- **D3.** El 49,99 % comprende al socio por la presunción 2.º y no por la mitad; con la prueba en
  contrario sale del RETA. Queda anotado porque la frontera de la mitad se lee mal si no se tiene a la
  vez la tercera parte a la vista.
- **D4.** La premisa subjetiva del art. 305.2.b) («ejerzan las funciones … o presten otros servicios … a
  título lucrativo y de forma habitual, personal y directa») no es una entrada del `scope`: se lee como
  precondición del llamador (ADR 003 §4.4 y ADR 036 §1.4). Bajo esa lectura `Share_At_Half` afirma la
  inclusión de un socio que solo tiene el 50 % del capital, sin que el `scope` pueda comprobar el resto
  del supuesto.
- **D5.** (Cerrada por el Integrador.) El módulo de `src/lgss/2026/` no declaraba `presumptions_rebutted`
  en la base del Oracle, así que la comprobación de este fichero no se pudo ejecutar en la entrega del
  Oracle. Fusionadas las dos ramas, el fichero integrado pasa 119/119 en los cuatro backends (interpret,
  OCaml, Python y C) sobre los tres `scope` del ticket, con los 19 casos de la regla 4.ª y sus 57
  aserciones sin tocar: el cálculo ciego y la implementación coinciden.
- **D6.** (Cerrada por el ADR 052.) `minimum_contribution_base` es opcional y solo se publica cuando la
  cota existe. Con la base elegida fuera de dominio y el requisito de los noventa días cumplido, la cota
  sigue publicándose —depende solo de los días y del mínimo—, de modo que un consumidor que lea únicamente
  ese importe no ve que la base elegida era inválida; solo lo ve quien mire `definitive_base_status` y
  desenvuelva `definitive_base`. La pertenencia de la base elegida al tramo de cotización no la certifica
  el `scope`: la acredita el llamador y la exige el consumidor.
- **D7.** (Cerrada por el ADR 052.) El mínimo del grupo 7 no positivo ya no se acota en `$0.00`: con el
  requisito de los noventa días cumplido se publica `Group7MinimumOutOfDomain` y las cuantías quedan
  `Absent`. `Floor_Negative_Group_7_Base` y `Floor_Zero_Group_7_Base` lo prueban. Queda abierta, en cambio,
  la falta de entrada para el máximo del tramo: el `scope` no puede certificar la pertenencia al tramo y esa
  acreditación es del llamador y del consumidor.
- **D10.** «Cota aplicable» se lee, en los casos de base elegida negativa, como el disparo literal de los
  noventa días (`days_registered_in_special_regime >= 90`), no como «la cota habría elevado la base». De ahí
  que `Floor_Chosen_Negative` (360 días, donde el máximo daría justo `$1,380.00`) cuente como «con cota» y
  `Floor_Chosen_Negative_No_Floor` (89 días) como «sin cota».
