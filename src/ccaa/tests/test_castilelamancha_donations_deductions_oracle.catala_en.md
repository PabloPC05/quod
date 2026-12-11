> Using CastileLaMancha_donations_deductions

# Tests (Oracle) — W2-CM-08 Deducciones por donaciones: cooperación internacional, investigación y desarrollo, y patrimonio cultural (arts. 10, 11 y 11 bis)

**Oracle ciego.** Todos los valores esperados de este fichero están deducidos a mano desde el texto
legal fijado y desde la spec congelada, con la aritmética escrita al lado de cada caso, y no proceden
de ninguna ejecución del módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests:
si un caso falla, el hallazgo es que el módulo o la especificación están mal, y se escala con el
cierre JSON del ticket; **no se ajusta el caso**.

Texto fijado: `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md` (BOE-A-2014-1368, commit
`48d5294f256160c6c3bca73b014a17696f623da0`), artículos 10 (líneas 405-413), 11 (líneas 415-423) y
11 bis (líneas 425-445). Spec congelada por el Planner en `docs/wave2_backlog/castilla_la_mancha.json`,
huella `7db1405d6df870f1a7896133c1a7b7579efeea87a8b143e2c969ebb1b5062e01`.

El único apartado de ADR que nombra esta comunidad es `docs/ADR/007` §9, y trata del art. 12 bis
(deducción por residencia habitual en zonas rurales, W2-CM-10): no resuelve ninguno de los tres
artículos de este ticket y solo se cita aquí para dejar constancia de que se ha leído y descartado.

## 0. Texto de los tres preceptos (cita literal)

###### Artículo 10. Deducción por cantidades donadas para la cooperación internacional al desarrollo y a las entidades para la lucha contra la pobreza, la exclusión social y la ayuda a personas con discapacidad.

1\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica el 15 por ciento de las donaciones dinerarias efectuadas durante el período impositivo, destinadas a fundaciones, organizaciones no gubernamentales, asociaciones de ayuda a personas con discapacidad y otras entidades, siempre que estas tengan la consideración de entidades sin fines lucrativos de conformidad con lo establecido en los artículos 2 y 3 de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, que dentro de sus fines principales estén la cooperación internacional, la lucha contra la pobreza y la ayuda a personas con discapacidad y la exclusión social y que se hallen inscritas en los registros correspondientes de la Comunidad Autónoma de Castilla-La Mancha.

2\. En el caso de las fundaciones, será preciso que además de su inscripción en el Registro de Fundaciones de Castilla-La Mancha, rindan cuentas al órgano de Protectorado correspondiente y que este haya ordenado su depósito en el Registro de Fundaciones.

3\. La efectividad de la aportación efectuada deberá acreditarse mediante certificación del órgano competente de la entidad donataria.

4\. La base de la deducción a la que refieren los apartados anteriores del presente artículo, no podrá exceder del 10 por ciento de la base liquidable del contribuyente.

###### Artículo 11. Deducción por donaciones con finalidad en investigación y desarrollo científico e innovación empresarial.

1\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica del impuesto el 15 por ciento, hasta el límite del 10 por ciento de dicha cuota, de las donaciones dinerarias efectuadas durante el período impositivo a favor de cualquiera de las siguientes entidades:

a) La Administración de la Junta de Comunidades de Castilla-La Mancha y los organismos y entidades públicas dependientes de la misma cuya finalidad sea la investigación y el desarrollo científico y la innovación empresarial.

b) Las entidades sin fines lucrativos a que se refieren los artículos 2 y 3 de la Ley 49/2002, de 23 de diciembre, siempre que entre sus fines principales se encuentren la investigación y el desarrollo científico y la innovación empresarial y se hallen inscritas en los registros correspondientes de la Comunidad Autónoma de Castilla-La Mancha.

2\. La efectividad de la aportación efectuada deberá acreditarse mediante certificación de la entidad donataria.

###### Artículo 11 bis. Deducciones por donaciones de bienes culturales y contribuciones a favor de la conservación, reparación y restauración de bienes pertenecientes al patrimonio cultural de Castilla-La Mancha, y para fines culturales, incluidos en el plan de mecenazgo cultural de Castilla-La Mancha.

1\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica del impuesto, el 15% de las donaciones puras y simples efectuadas durante el período impositivo de bienes que, formando parte del patrimonio cultural de Castilla-La Mancha, se encuentren inscritos en el Inventario del Patrimonio Cultural de Castilla-La Mancha, de acuerdo con la Ley 4/2013, de 16 de mayo, de Patrimonio Cultural de Castilla-La Mancha, siempre que se realicen a favor de cualquiera de las siguientes entidades:

a) La Junta de Comunidades de Castilla-La Mancha y las Corporaciones Locales de la Región, así como las Entidades Públicas de carácter cultural dependientes de cualquiera de ellas.

b) Las universidades que desarrollen su actividad docente e investigadora en el territorio de la Región, los Centros de Investigación y los Centros Superiores de Enseñanzas Artísticas de la Región.

c) Las Entidades sin fines lucrativos reguladas en los apartados a) y b) del artículo 2 de la Ley 49/2002, de 23 de diciembre, de Régimen Fiscal de las Entidades sin Fines Lucrativos y de los Incentivos Fiscales al Mecenazgo, siempre que persistan fines de naturaleza exclusivamente cultural y se hallen inscritas en los correspondientes registros de Castilla-La Mancha.

2\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica del impuesto, el 15 por ciento de las cantidades destinadas a la conservación, reparación y restauración de bienes pertenecientes al patrimonio cultural de Castilla-La Mancha, inscritos en el Inventario del Patrimonio Cultural de Castilla-La Mancha.

3\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica del impuesto, el 15 por ciento de las cantidades donadas para fines culturales establecidos en la Ley de Mecenazgo Cultural de Castilla-La Mancha, realizadas a las entidades que se establecen en el artículo 3.1 de dicha ley, incluidos en el plan de mecenazgo cultural de Castilla-La Mancha.

4\. La suma de las bases de las deducciones establecidas en los apartados 1, 2 y 3 no podrá exceder del 10 por ciento de la base liquidable del contribuyente.

5\. Las deducciones establecidas en este artículo resultarán incompatibles con el crédito fiscal a que se refiere la Ley de Mecenazgo Cultural de Castilla-La Mancha, en tanto el referido crédito fiscal permanezca vigente.

## 1. Cómo se deducen los valores esperados

La superficie que el módulo publica son tres salidas `money`, una por `scope`; todas las magnitudes
`internal` de la spec congelada (`combined_taxable_base`, `maximum_base`, `limited_base`,
`total_bases`, `limited_bases`, `maximum_deduction`, `deduction_coefficient`,
`cultural_heritage_deduction_before_credit`) no son accesibles desde un subscope, así que se
comprueban **a través de la salida**, que es lo único que ve el consumidor.

De los tres preceptos se deducen cuatro operaciones y ningún parámetro más:

1. **El 15 por 100 de la base** (art. 10.1 «el 15 por ciento de las donaciones dinerarias»; art. 11.1
   «el 15 por ciento […] de las donaciones dinerarias»; art. 11 bis.1, 2 y 3 «el 15%», «el 15 por
   ciento», «el 15 por ciento»). La base que llega es un `money` de dos decimales y el coeficiente se
   compone en `decimal` para convertirlo a `money` una sola vez (ADR 003 §3.c.1 y §3.d.1).
2. **El tope del 10 por 100, medido sobre dos magnitudes distintas**, que es lo único que diferencia
   los tres artículos:
   - **Art. 10.4**: el tope recae sobre **la base de la deducción** («la base de la deducción […] no
     podrá exceder del 10 por ciento de la base liquidable del contribuyente»). La base liquidable es
     la suma de la general y la del ahorro, como fija el comentario de la spec congelada y como
     identifica el Manual de Renta 2025. Resultado: `15 % × min(donación; 10 % × (BL general + BL
     ahorro))`.
   - **Art. 11.1**: el tope recae sobre **la deducción** («el 15 por ciento, hasta el límite del 10 por
     ciento de dicha cuota»), y «dicha cuota» es la cuota íntegra autonómica que llega en
     `regional_gross_tax`. Resultado: `min(15 % × donación; 10 % × cuota)`. Es la diferencia capital
     con el art. 10: aquí el 10 por 100 se mide sobre la cuota y no sobre la base liquidable, y por eso
     el tope cambia de escala con el contribuyente (casos 23 a 29).
   - **Art. 11 bis.4**: el tope recae sobre **la suma de las tres bases** («la suma de las bases de las
     deducciones establecidas en los apartados 1, 2 y 3 no podrá exceder del 10 por ciento de la base
     liquidable»). Resultado: `15 % × min(A + B + P; 10 % × (BL general + BL ahorro))`. Como los tres
     tipos son el mismo 15 por 100, repartir a prorrata el recorte entre las tres bases o recortar la
     suma da exactamente la misma cifra: `15 % × (k·A + k·B + k·P) = 15 % × k·(A + B + P)`. El caso 45
     prueba que el tope es **conjunto** y no base a base (con tope por base daría `$210.00`).
3. **«Hasta el límite» y «no podrá exceder» son `≤`**: el límite pertenece al tramo que cierra, de modo
   que una base exactamente igual al tope se deduce íntegra y el exceso se pierde (ADR 003 §1.1 y
   §1.2). Ninguno de los tres artículos prevé arrastre a ejercicios siguientes, así que lo que no cabe
   desaparece (casos 10 y 45).
4. **Suelo en `$0` de la deducción** (ADR 003 §4.1, regla de las deducciones de la Oleada 2): una
   donación negativa, una base liquidable negativa o una cuota negativa son entradas fuera de dominio
   que el texto no regula, y una minoración de la cuota íntegra no puede ser negativa. Casos 14 a 17,
   32 a 34, 51, 52, 53 y 57.

**Redondeo (ADR 003 §3.d y §3.e.1).** La cadena se arrastra en `decimal` y se convierte a `money` una
sola vez, al céntimo más próximo y **mitad al alza** (alejándose de cero), nunca truncando. Los medios
céntimos no son raros aquí y este fichero los busca a propósito:

- El 15 por 100 de un importe tiene tercer decimal `5` —es decir, cae exactamente a medio céntimo—
  cuando el importe en céntimos es `≡ 10 (mod 20)`: `$0.10 → 1,5 céntimos`, `$0.30 → 4,5`, `$220.70 →
  33,105`. Casos 05, 06, 22 y 55 discriminan entre redondear (mitad al alza) y truncar.
- El 10 por 100 de un importe cae a medio céntimo cuando el importe en céntimos es `≡ 5 (mod 10)`:
  `$5,649.95 → 564,995` y `$1,234.55 → 123,455`. Casos 26 y 27 discriminan entre redondear y truncar;
  el caso 28 (`$1,234.54 → 123,454`) es el control del lado contrario.

**El redondeo del tope no desplaza ninguna cifra.** La spec congela `maximum_base` y
`maximum_deduction` como `internal money`, es decir que el tope se recorta a céntimos antes de
compararlo, mientras que la nota de redondeo del fragmento del Planner pide comparar en `decimal`
contra el 10 por 100 exacto (ADR 003 §3.a). Las dos lecturas dan **siempre** el mismo resultado, y la
razón es aritmética, no empírica: el mínimo de dos importes conmuta con un redondeo monótono, y la
diferencia entre el tope redondeado y el tope exacto es como mucho medio céntimo. Por eso los casos 13,
26 y 54 pueden fijar el valor sin elegir entre las dos lecturas, y están escritos para que pasen con
cualquiera de ellas: el caso 13 tiene el tope en `$666.665` y las tres lecturas dan `$100.00`
(`0,15 × 666,67 = 100,0005`; `0,15 × 666,66 = 99,999`; `0,15 × 666,665 = 99,99975`).

**Escala autonómica.** Este ticket **no contiene ninguna escala**: los dos umbrales del backlog
(`10 %` y `15 %`) son porcentajes, y la escala del art. 13 bis de Castilla-La Mancha se publica y se
prueba en `CastileLaMancha_scale` (W2-CM-01), donde se comprueban los tramos, el límite en el tramo
inferior y el cierre de la columna «cuota íntegra» (ADR 003 §1.2). Aquí solo se comprueba que la cuota
que se recibe en `regional_gross_tax` se usa **como cuota íntegra autonómica total** del art. 73 LIRPF
(«la suma de las cuantías resultantes de aplicar los tipos de gravamen […] a la base liquidable general
y del ahorro»), y el caso 29 reproduce una cuota realista de esa escala (`$2,207.00`, la del caso de
control del ADR 007 §9) para fijar el tope sobre un importe de magnitud de declaración.

**Fronteras de un tipo fijo.** El 15 y el 10 por 100 son tipos, no umbrales de importe, así que no
tienen `u − 0,01` / `u` / `u + 0,01` propios: lo que se mueve en un céntimo es la **base** o el **tope**
sobre los que actúan. Por eso cada frontera está probada en los dos extremos que el texto nombra:

- sobre la donación, `$999.99` / `$1,000.00` / `$1,000.05` (casos 07 a 09) y `$499.99` / `$500.00` /
  `$500.05` (casos 46 a 48);
- sobre la base liquidable, `$10,000.00` (tope `$1,000.00`, casos 07 a 10), `$5,000.00` (tope
  `$500.00`, casos 11 y 46 a 48), `$2,207.00` (tope `$220.70`, casos 12 y 55) y `$6,666.65` (tope
  `$666.665`, casos 13 y 54);
- sobre la cuota, `$10,000.00` (tope `$1,000.00`, casos 23 a 25) y `$5,649.95` / `$1,234.55` /
  `$1,234.54` (casos 26 a 28).

Con un tipo del 15 por 100, un céntimo más de base mueve la deducción como mucho `0,15` céntimos, de
modo que a la altura del tope las tres cifras de la frontera coinciden (`$150.00` en los casos 07 a
09): la discriminación no está en esos tres puntos, está en `$+0.05` sobre el tope, que es donde el
exceso ya aflora como un céntimo de deducción (casos 09, 11, 44 y 48, con su «sin tope» escrito al
lado).

**Cadena de excepciones.** Hay una sola y es la del art. 11 bis.5: las deducciones del art. 11 bis
«resultarán incompatibles con el crédito fiscal a que se refiere la Ley de Mecenazgo Cultural […], en
tanto el referido crédito fiscal permanezca vigente», de modo que el crédito **prevalece** y la
deducción cede por completo. La spec congelada la recibe como hecho del llamador
(`cultural_patronage_tax_credit_applied`) y **no declara ningún `label` ni `exception`**, así que la
prelación se comprueba por la salida: con el hecho en `true` la deducción es `$0.00` (casos 49 y 50) y
con el hecho en `false` vuelve a su importe (casos 40 a 48). No hay ninguna otra prelación en los tres
artículos: las letras a) y b) del art. 11 y las a), b) y c) del art. 11 bis no son alternativas
excluyentes sino clases de entidad que otorgan el mismo derecho, y llegan ya calificadas por el
llamador, igual que la inscripción en los registros de Castilla-La Mancha y el deber de rendir cuentas
al Protectorado del art. 10.2 (hechos acreditados, ADR 003 §4.2).

**Clases de entrada.** El ticket declara solo `negative_money`, cubierta con importes negativos
literales en los casos 14, 15, 32, 33, 34, 51 y 57. `empty_and_singleton_list` y `boundary_dates` no
pertenecen a este ticket: la interfaz congelada no recibe listas ni fechas. `zero_divisor` tampoco
está declarada, porque ninguno de los tres artículos divide por nada y el backlog deja
`zero_divisor_fields` vacío; aun así se añade la evidencia de los dos denominadores que un cociente
podría usar algún día —la base liquidable (caso 17) y la cuota (caso 30)— y los topes nulos que
producen.

## 2. Artículo 10: fronteras del suelo, del tope del 10 por 100 y de la base liquidable

### 01. Donación nula

«el 15 por ciento de las donaciones dinerarias» con donación `$0.00`: 0,15 × 0,00 = `$0.00`. El tope
del art. 10.4 es 10 % × (70.000,00 + 30.000,00) = `$10,000.00`, así que manda la donación.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Cooperacion_Donacion_Cero:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Cooperacion_Donacion_Cero:
  definition result.donations_amount equals $0.00
  definition result.general_taxable_base equals $70,000.00
  definition result.savings_taxable_base equals $30,000.00
  assertion result.development_cooperation_donations_deduction = $0.00
```

### 02. Un céntimo de donación (0,15 céntimos: redondea a cero)

0,15 × 0,01 = 0,0015 → `$0.00`. No llega a medio céntimo, así que redondeo y truncamiento coinciden y
no hace falta que actúe el suelo.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Cooperacion_Un_Centimo:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Cooperacion_Un_Centimo:
  definition result.donations_amount equals $0.01
  definition result.general_taxable_base equals $70,000.00
  definition result.savings_taxable_base equals $30,000.00
  assertion result.development_cooperation_donations_deduction = $0.00
```

### 03. Tres céntimos de donación (0,45 céntimos)

0,15 × 0,03 = 0,0045 → `$0.00`. Es el último céntimo de donación que no produce deducción: con `$0.04`
ya aparece el primer céntimo (caso 04), que es el par `$0` / `$0.01` que exige `AGENTS.md` §3.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Cooperacion_Tres_Centimos:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Cooperacion_Tres_Centimos:
  definition result.donations_amount equals $0.03
  definition result.general_taxable_base equals $70,000.00
  definition result.savings_taxable_base equals $30,000.00
  assertion result.development_cooperation_donations_deduction = $0.00
```

### 04. Cuatro céntimos de donación (el primer céntimo de deducción)

0,15 × 0,04 = 0,006 → `$0.01`.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Cooperacion_Cuatro_Centimos:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Cooperacion_Cuatro_Centimos:
  definition result.donations_amount equals $0.04
  definition result.general_taxable_base equals $70,000.00
  definition result.savings_taxable_base equals $30,000.00
  assertion result.development_cooperation_donations_deduction = $0.01
```

### 05. Diez céntimos de donación: medio céntimo exacto (1,5)

0,15 × 0,10 = 1,5 céntimos → `$0.02` redondeando mitad al alza (ADR 003 §3.d.1: se redondea, no se
trunca). Truncar daría `$0.01`.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Cooperacion_Diez_Centimos:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Cooperacion_Diez_Centimos:
  definition result.donations_amount equals $0.10
  definition result.general_taxable_base equals $70,000.00
  definition result.savings_taxable_base equals $30,000.00
  assertion result.development_cooperation_donations_deduction = $0.02
```

### 06. Treinta céntimos de donación: otro medio céntimo exacto (4,5)

0,15 × 0,30 = 4,5 céntimos → `$0.05`. Confirma que el medio céntimo del caso 05 no es un accidente de
la primera cifra significativa (truncar daría `$0.04`).

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Cooperacion_Treinta_Centimos:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Cooperacion_Treinta_Centimos:
  definition result.donations_amount equals $0.30
  definition result.general_taxable_base equals $70,000.00
  definition result.savings_taxable_base equals $30,000.00
  assertion result.development_cooperation_donations_deduction = $0.05
```

### 07. Un céntimo por debajo del tope: base liquidable 10.000,00 y donación 999,99

Tope: 10 % × 10.000,00 = `$1,000.00`. Deducción sin tope: 0,15 × 999,99 = 149,9985 → `$150.00`. El tope
no actúa.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Cooperacion_Bajo_El_Tope:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Cooperacion_Bajo_El_Tope:
  definition result.donations_amount equals $999.99
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  assertion result.development_cooperation_donations_deduction = $150.00
```

### 08. Tope exacto: donación 1.000,00

0,15 × 1.000,00 = 150,00, exactamente el 10 % de la base liquidable. «No podrá exceder» es `≤`, así que
se aplica íntegra: `$150.00` (ADR 003 §1.2).

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Cooperacion_Tope_Exacto:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Cooperacion_Tope_Exacto:
  definition result.donations_amount equals $1,000.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  assertion result.development_cooperation_donations_deduction = $150.00
```

### 09. Cinco céntimos por encima del tope: donación 1.000,05

La base de la deducción se recorta a `$1,000.00` y la deducción es `$150.00`; sin tope, 0,15 × 1.000,05
= 150,0075 sería `$150.01`. Es el primer céntimo de donación que el art. 10.4 hace desaparecer, y el
único punto de la frontera donde el tope aflora con un céntimo de diferencia.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Cooperacion_Sobre_El_Tope:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Cooperacion_Sobre_El_Tope:
  definition result.donations_amount equals $1,000.05
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  assertion result.development_cooperation_donations_deduction = $150.00
```

### 10. Donación muy por encima del tope: 2.000,00 (el exceso no se arrastra)

0,15 × 2.000,00 = `$300.00`, pero la base está topada en `$1,000.00`: `$150.00`. El art. 10 no prevé
arrastre a ejercicios siguientes, así que los `$150.00` de exceso se pierden.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Cooperacion_Exceso_Sin_Arrastre:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Cooperacion_Exceso_Sin_Arrastre:
  definition result.donations_amount equals $2,000.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  assertion result.development_cooperation_donations_deduction = $150.00
```

### 11. Tope de 500,00 con base liquidable 5.000,00 y donación 500,05

Tope: 10 % × 5.000,00 = `$500.00`; base recortada `$500.00`; 0,15 × 500,00 = `$75.00`. Sin tope,
0,15 × 500,05 = 75,0075 → `$75.01`. Fija que el tope se recalcula con la base liquidable y no es una
cifra fija.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Cooperacion_Tope_Quinientos:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Cooperacion_Tope_Quinientos:
  definition result.donations_amount equals $500.05
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.development_cooperation_donations_deduction = $75.00
```

### 12. Base liquidable solo del ahorro y medio céntimo en el tope: 220,70 × 0,15

Base liquidable general `$0.00` y del ahorro `$2,207.00`: el art. 10.4 habla de «la base liquidable del
contribuyente», sin distinguir, así que la suma es 2.207,00 y el tope 10 % × 2.207,00 = `$220.70`. La
donación (`$2,207.00`) queda topada y 0,15 × 220,70 = 33,105 → `$33.11` redondeando mitad al alza
(truncar daría `$33.10`). Sin tope la deducción habría sido 0,15 × 2.207,00 = `$331.05`.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Cooperacion_Base_Solo_Ahorro:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Cooperacion_Base_Solo_Ahorro:
  definition result.donations_amount equals $2,207.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $2,207.00
  assertion result.development_cooperation_donations_deduction = $33.11
```

### 13. Tope a medio céntimo: base liquidable 6.666,65

10 % × 6.666,65 = 666,665, que es un medio céntimo. Las tres lecturas posibles del recorte del tope
dan el mismo importe: redondeado a `$666.67` → 0,15 × 666,67 = 100,0005 → `$100.00`; truncado a
`$666.66` → 99,999 → `$100.00`; exacto 666,665 → 99,99975 → `$100.00`. El caso fija el valor esperado
sin exigir ninguna de ellas (ver §1).

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Cooperacion_Tope_Medio_Centimo:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Cooperacion_Tope_Medio_Centimo:
  definition result.donations_amount equals $10,000.00
  definition result.general_taxable_base equals $6,666.65
  definition result.savings_taxable_base equals $0.00
  assertion result.development_cooperation_donations_deduction = $100.00
```

### 14. Donación negativa: −1.000,00

0,15 × (−1.000,00) = −150,00, que una minoración de la cuota íntegra no puede ser: suelo en `$0.00`
(ADR 003 §4.1). El tope del 10 por 100 es positivo (`$1,000.00`), así que el suelo es lo único que
actúa.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Cooperacion_Donacion_Negativa:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Cooperacion_Donacion_Negativa:
  definition result.donations_amount equals -$1,000.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  assertion result.development_cooperation_donations_deduction = $0.00
```

### 15. Donación de menos un céntimo: −0,01

0,15 × (−0,01) = −0,0015, un negativo que redondeado a céntimos es cero y que el suelo deja en `$0.00`.
Es el negativo más pequeño representable: fija que el suelo no devuelve un `-0,00`.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Cooperacion_Donacion_Negativa_Minima:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Cooperacion_Donacion_Negativa_Minima:
  definition result.donations_amount equals -$0.01
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  assertion result.development_cooperation_donations_deduction = $0.00
```

### 16. Base liquidable negativa: −10.000,00 con donación positiva

Tope: 10 % × (−10.000,00) = −1.000,00; la base recortada sería negativa, así que la deducción se acota
en `$0.00` (ADR 003 §4.1). Sirve para que el suelo no se aplique solo a la donación.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Cooperacion_Base_Negativa:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Cooperacion_Base_Negativa:
  definition result.donations_amount equals $1,000.00
  definition result.general_taxable_base equals -$10,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.development_cooperation_donations_deduction = $0.00
```

### 17. Base liquidable nula: tope de cero con donación positiva

10 % × 0,00 = `$0.00`, y el tope deja la deducción en `$0.00` aunque la donación sea de 1.000,00. Es el
denominador a cero que un cociente podría usar algún día: aquí solo hay un producto, y el tope nulo no
se confunde con el suelo.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Cooperacion_Base_Cero:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Cooperacion_Base_Cero:
  definition result.donations_amount equals $1,000.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.development_cooperation_donations_deduction = $0.00
```

### 18. Escala de declaración: donación de un millón con base liquidable de 100.000,00

0,15 × 1.000.000,00 = `$150,000.00`, pero el tope es 10 % × 100.000,00 = `$10,000.00` y la deducción
`$1,500.00`. El tope no crece con la donación —es un porcentaje de la base liquidable, no de la
donación—, así que duplicar la donación no mueve la salida una vez pasado el tope.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Cooperacion_Donacion_Millon:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaDevelopmentCooperationDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Cooperacion_Donacion_Millon:
  definition result.donations_amount equals $1,000,000.00
  definition result.general_taxable_base equals $50,000.00
  definition result.savings_taxable_base equals $50,000.00
  assertion result.development_cooperation_donations_deduction = $1,500.00
```

## 3. Artículo 11: el tope se mide sobre la cuota íntegra autonómica

### 19. Donación nula con cuota de 2.207,00

0,15 × 0,00 = `$0.00`. El tope es 10 % × 2.207,00 = `$220.70`, así que manda la donación.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Investigacion_Donacion_Cero:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Investigacion_Donacion_Cero:
  definition result.donations_amount equals $0.00
  definition result.regional_gross_tax equals $2,207.00
  assertion result.research_donations_deduction = $0.00
```

### 20. Un céntimo de donación (0,15 céntimos)

0,15 × 0,01 = 0,0015 → `$0.00`.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Investigacion_Un_Centimo:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Investigacion_Un_Centimo:
  definition result.donations_amount equals $0.01
  definition result.regional_gross_tax equals $2,207.00
  assertion result.research_donations_deduction = $0.00
```

### 21. Cuatro céntimos de donación (el primer céntimo)

0,15 × 0,04 = 0,006 → `$0.01`. Con `$0.03` sería 0,0045 → `$0.00`.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Investigacion_Cuatro_Centimos:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Investigacion_Cuatro_Centimos:
  definition result.donations_amount equals $0.04
  definition result.regional_gross_tax equals $2,207.00
  assertion result.research_donations_deduction = $0.01
```

### 22. Diez céntimos de donación: medio céntimo exacto (1,5)

0,15 × 0,10 = 1,5 céntimos → `$0.02` mitad al alza (truncar daría `$0.01`).

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Investigacion_Diez_Centimos:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Investigacion_Diez_Centimos:
  definition result.donations_amount equals $0.10
  definition result.regional_gross_tax equals $2,207.00
  assertion result.research_donations_deduction = $0.02
```

### 23. Un céntimo por debajo del tope: cuota 10.000,00 y donación 6.666,60

Tope: 10 % × 10.000,00 = `$1,000.00`. Deducción: 0,15 × 6.666,60 = 999,99, exacta y por debajo del
tope: `$999.99`.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Investigacion_Bajo_El_Tope:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Investigacion_Bajo_El_Tope:
  definition result.donations_amount equals $6,666.60
  definition result.regional_gross_tax equals $10,000.00
  assertion result.research_donations_deduction = $999.99
```

### 24. Tope exacto: cuota 10.000,00 y donación 6.666,67

0,15 × 6.666,67 = 1.000,0005 → `$1,000.00`, exactamente el tope. «Hasta el límite» es `≤`: se aplica
íntegra (ADR 003 §1.2).

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Investigacion_Tope_Exacto:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Investigacion_Tope_Exacto:
  definition result.donations_amount equals $6,666.67
  definition result.regional_gross_tax equals $10,000.00
  assertion result.research_donations_deduction = $1,000.00
```

### 25. Un céntimo por encima del tope: donación 6.666,73

0,15 × 6.666,73 = 1.000,0095 → `$1,000.01`, que el tope recorta a `$1,000.00`. Es el único punto de la
frontera donde el exceso aflora como un céntimo de deducción perdido.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Investigacion_Sobre_El_Tope:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Investigacion_Sobre_El_Tope:
  definition result.donations_amount equals $6,666.73
  definition result.regional_gross_tax equals $10,000.00
  assertion result.research_donations_deduction = $1,000.00
```

### 26. Tope a medio céntimo: cuota 5.649,95 (564,995)

10 % × 5.649,95 = 564,995 → `$565.00` redondeando mitad al alza (ADR 003 §3.d.1). Con donación
10.000,00 la deducción sería `$1,500.00`, así que manda el tope: `$565.00`. Truncar daría `$564.99`, y
comparar en `decimal` contra 564,995 también acaba en `$565.00` (ver §1): el caso discrimina el
truncamiento, no el recorte del tope.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Investigacion_Tope_Medio_Centimo:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Investigacion_Tope_Medio_Centimo:
  definition result.donations_amount equals $10,000.00
  definition result.regional_gross_tax equals $5,649.95
  assertion result.research_donations_deduction = $565.00
```

### 27. Tercer decimal 5 hacia arriba: cuota 1.234,55

10 % × 1.234,55 = 123,455 → `$123.46`. Donación 1.000,00 → deducción 150,00 > tope: `$123.46`. El
truncamiento daría `$123.45`.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Investigacion_Tope_Redondea_Arriba:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Investigacion_Tope_Redondea_Arriba:
  definition result.donations_amount equals $1,000.00
  definition result.regional_gross_tax equals $1,234.55
  assertion result.research_donations_deduction = $123.46
```

### 28. Tercer decimal 4 hacia abajo: cuota 1.234,54

10 % × 1.234,54 = 123,454 → `$123.45`. Es el par del caso 27: entre 1.234,54 y 1.234,55 el tope sube
exactamente un céntimo.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Investigacion_Tope_Redondea_Abajo:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Investigacion_Tope_Redondea_Abajo:
  definition result.donations_amount equals $1,000.00
  definition result.regional_gross_tax equals $1,234.54
  assertion result.research_donations_deduction = $123.45
```

### 29. Cuota del caso de control del ADR 007 §9: 2.207,00

10 % × 2.207,00 = `$220.70`. Con donación 10.000,00 (deducción 1.500,00) manda el tope: `$220.70`. El
art. 11.1 mide el 10 por 100 sobre «dicha cuota», es decir sobre la cuota íntegra autonómica completa
del art. 73 LIRPF y no sobre una de sus dos partes; esta es la cuota del caso de control de la
deducción por residencia en zonas rurales de la misma comunidad, y sirve para fijar el tope sobre una
cifra de magnitud de declaración.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Investigacion_Tope_Cuota_Real:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Investigacion_Tope_Cuota_Real:
  definition result.donations_amount equals $10,000.00
  definition result.regional_gross_tax equals $2,207.00
  assertion result.research_donations_deduction = $220.70
```

### 30. Cuota nula con donación positiva: tope de cero

10 % × 0,00 = `$0.00` y el tope deja la deducción en `$0.00` aunque la donación sea de 1.000,00. Es el
denominador a cero de este scope: si algún día el tope se obtuviera con un cociente, el divisor sería
esta cuota.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Investigacion_Cuota_Cero:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Investigacion_Cuota_Cero:
  definition result.donations_amount equals $1,000.00
  definition result.regional_gross_tax equals $0.00
  assertion result.research_donations_deduction = $0.00
```

### 31. Cuota y donación diminutas: 0,30 y 0,40

Tope: 10 % × 0,30 = `$0.03`. Deducción: 0,15 × 0,40 = 0,06 → `$0.06`; manda el tope: `$0.03`. Fija el
importe mínimo representable del tope (tres céntimos) sin que intervenga el suelo.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Investigacion_Escala_Minima:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Investigacion_Escala_Minima:
  definition result.donations_amount equals $0.40
  definition result.regional_gross_tax equals $0.30
  assertion result.research_donations_deduction = $0.03
```

### 32. Donación negativa: −1.000,00 con cuota positiva

0,15 × (−1.000,00) = −150,00: suelo en `$0.00` (ADR 003 §4.1).

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Investigacion_Donacion_Negativa:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Investigacion_Donacion_Negativa:
  definition result.donations_amount equals -$1,000.00
  definition result.regional_gross_tax equals $2,207.00
  assertion result.research_donations_deduction = $0.00
```

### 33. Cuota negativa: −1.000,00 con donación positiva

Tope: 10 % × (−1.000,00) = −100,00; el mínimo entre la deducción (150,00) y un tope negativo es
negativo, así que la salida se acota en `$0.00`.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Investigacion_Cuota_Negativa:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Investigacion_Cuota_Negativa:
  definition result.donations_amount equals $1,000.00
  definition result.regional_gross_tax equals -$1,000.00
  assertion result.research_donations_deduction = $0.00
```

### 34. Las dos entradas negativas

Deducción −150,00 y tope −100,00: `$0.00`. El suelo cubre también el caso en que el mínimo lo impone el
tope y no la deducción.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Investigacion_Dos_Negativos:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Investigacion_Dos_Negativos:
  definition result.donations_amount equals -$1,000.00
  definition result.regional_gross_tax equals -$1,000.00
  assertion result.research_donations_deduction = $0.00
```

### 35. Donación de un millón con cuota de 2.207,00

0,15 × 1.000.000,00 = `$150,000.00` y el tope es `$220.70`: `$220.70`. El tope no crece con la
donación, así que duplicar la donación no mueve la salida.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Investigacion_Donacion_Millon:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Investigacion_Donacion_Millon:
  definition result.donations_amount equals $1,000,000.00
  definition result.regional_gross_tax equals $2,207.00
  assertion result.research_donations_deduction = $220.70
```

### 36. Cuota alta sin tope: cuota 300.000,00 y donación 100.000,00

Tope: 10 % × 300.000,00 = `$30,000.00`. Deducción: 0,15 × 100.000,00 = `$15,000.00`, por debajo del
tope: `$15,000.00`. Fija el lado contrario al caso 29: el tope solo actúa cuando es la cuota la que
aprieta.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Investigacion_Cuota_Alta:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaResearchDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Investigacion_Cuota_Alta:
  definition result.donations_amount equals $100,000.00
  definition result.regional_gross_tax equals $300,000.00
  assertion result.research_donations_deduction = $15,000.00
```

## 4. Artículo 11 bis: tope conjunto del 10 por 100 e incompatibilidad con el crédito fiscal

### 37. Las tres bases a cero

0,15 × (0,00 + 0,00 + 0,00) = `$0.00`. El tope es 10 % × (6.000,00 + 4.000,00) = `$1,000.00`.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Patrimonio_Tres_Bases_Cero:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Patrimonio_Tres_Bases_Cero:
  definition result.cultural_goods_donations_amount equals $0.00
  definition result.conservation_amounts_paid equals $0.00
  definition result.cultural_patronage_donations_amount equals $0.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $0.00
```

### 38. Cuatro céntimos en bienes culturales (el primer céntimo)

0,15 × 0,04 = 0,006 → `$0.01`. Con `$0.03` sería 0,0045 → `$0.00`.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Patrimonio_Cuatro_Centimos:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Patrimonio_Cuatro_Centimos:
  definition result.cultural_goods_donations_amount equals $0.04
  definition result.conservation_amounts_paid equals $0.00
  definition result.cultural_patronage_donations_amount equals $0.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $0.01
```

### 39. Diez céntimos en bienes culturales: medio céntimo exacto (1,5)

0,15 × 0,10 = 1,5 céntimos → `$0.02` mitad al alza (truncar daría `$0.01`).

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Patrimonio_Diez_Centimos:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Patrimonio_Diez_Centimos:
  definition result.cultural_goods_donations_amount equals $0.10
  definition result.conservation_amounts_paid equals $0.00
  definition result.cultural_patronage_donations_amount equals $0.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $0.02
```

### 40. Solo bienes culturales: art. 11 bis.1

Donación de bienes `$1,000.00`, conservación y mecenazgo a cero; base liquidable 10.000,00 y tope
`$1,000.00`. 0,15 × 1.000,00 = `$150.00`.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Patrimonio_Solo_Bienes:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Patrimonio_Solo_Bienes:
  definition result.cultural_goods_donations_amount equals $1,000.00
  definition result.conservation_amounts_paid equals $0.00
  definition result.cultural_patronage_donations_amount equals $0.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $150.00
```

### 41. Solo conservación: art. 11 bis.2

Cantidades destinadas a conservación, reparación y restauración `$1,000.00`; las otras dos bases a
cero. 0,15 × 1.000,00 = `$150.00`. Fija que el segundo apartado entra en la misma suma y con el mismo
tipo.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Patrimonio_Solo_Conservacion:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Patrimonio_Solo_Conservacion:
  definition result.cultural_goods_donations_amount equals $0.00
  definition result.conservation_amounts_paid equals $1,000.00
  definition result.cultural_patronage_donations_amount equals $0.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $150.00
```

### 42. Solo mecenazgo cultural: art. 11 bis.3

Cantidades donadas para fines culturales del plan de mecenazgo `$1,000.00`; las otras dos a cero.
0,15 × 1.000,00 = `$150.00`.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Patrimonio_Solo_Mecenazgo:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Patrimonio_Solo_Mecenazgo:
  definition result.cultural_goods_donations_amount equals $0.00
  definition result.conservation_amounts_paid equals $0.00
  definition result.cultural_patronage_donations_amount equals $1,000.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $150.00
```

### 43. Las tres bases sumando exactamente el tope: 400,00 + 300,00 + 300,00

Suma `$1,000.00` = 10 % × 10.000,00, exactamente el tope. «No podrá exceder» es `≤`: 0,15 × 1.000,00 =
`$150.00` (ADR 003 §1.2).

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Patrimonio_Suma_En_El_Tope:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Patrimonio_Suma_En_El_Tope:
  definition result.cultural_goods_donations_amount equals $400.00
  definition result.conservation_amounts_paid equals $300.00
  definition result.cultural_patronage_donations_amount equals $300.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $150.00
```

### 44. Cinco céntimos por encima del tope conjunto: 400,00 + 300,00 + 300,05

Suma `$1,000.05`, recortada a `$1,000.00` → `$150.00`. Sin tope, 0,15 × 1.000,05 = 150,0075 sería
`$150.01`: es el primer céntimo que el art. 11 bis.4 hace desaparecer.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Patrimonio_Sobre_El_Tope:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Patrimonio_Sobre_El_Tope:
  definition result.cultural_goods_donations_amount equals $400.00
  definition result.conservation_amounts_paid equals $300.00
  definition result.cultural_patronage_donations_amount equals $300.05
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $150.00
```

### 45. El tope es conjunto, no base a base: 700,00 + 700,00

Suma `$1,400.00` > tope `$1,000.00` → `$150.00`. Con un tope del 10 por 100 aplicado a cada base por
separado (cada una de 700,00 está por debajo de 1.000,00) la deducción habría sido 0,15 × 1.400,00 =
`$210.00`. El art. 11 bis.4 topa «la suma de las bases», así que el recorte alcanza a las dos.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Patrimonio_Tope_Conjunto:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Patrimonio_Tope_Conjunto:
  definition result.cultural_goods_donations_amount equals $700.00
  definition result.conservation_amounts_paid equals $700.00
  definition result.cultural_patronage_donations_amount equals $0.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $150.00
```

### 46. Un céntimo por debajo del tope de 500,00: base liquidable 5.000,00

Tope: 10 % × 5.000,00 = `$500.00`. Suma `$499.99` → 0,15 × 499,99 = 74,9985 → `$75.00`.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Patrimonio_Bajo_El_Tope:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Patrimonio_Bajo_El_Tope:
  definition result.cultural_goods_donations_amount equals $499.99
  definition result.conservation_amounts_paid equals $0.00
  definition result.cultural_patronage_donations_amount equals $0.00
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $75.00
```

### 47. Tope exacto de 500,00

Suma `$500.00` = 10 % × 5.000,00: 0,15 × 500,00 = `$75.00`, aplicado íntegro.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Patrimonio_Tope_Exacto:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Patrimonio_Tope_Exacto:
  definition result.cultural_goods_donations_amount equals $500.00
  definition result.conservation_amounts_paid equals $0.00
  definition result.cultural_patronage_donations_amount equals $0.00
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $75.00
```

### 48. Cinco céntimos por encima del tope de 500,00

Suma `$500.05`, recortada a `$500.00` → `$75.00`; sin tope, 0,15 × 500,05 = 75,0075 → `$75.01`.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Patrimonio_Cinco_Sobre_El_Tope:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Patrimonio_Cinco_Sobre_El_Tope:
  definition result.cultural_goods_donations_amount equals $500.05
  definition result.conservation_amounts_paid equals $0.00
  definition result.cultural_patronage_donations_amount equals $0.00
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $75.00
```

### 49. Crédito fiscal aplicado con bases positivas: art. 11 bis.5

Las deducciones del art. 11 bis «resultarán incompatibles con el crédito fiscal […], en tanto el
referido crédito fiscal permanezca vigente». Con el hecho en `true` la deducción cede por completo:
`$0.00`, sea cual sea la suma de bases (aquí habría sido `$150.00`).

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Patrimonio_Credito_Aplicado:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Patrimonio_Credito_Aplicado:
  definition result.cultural_goods_donations_amount equals $400.00
  definition result.conservation_amounts_paid equals $300.00
  definition result.cultural_patronage_donations_amount equals $300.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  definition result.cultural_patronage_tax_credit_applied equals true
  assertion result.cultural_heritage_donations_deduction = $0.00
```

### 50. Crédito fiscal aplicado sin ninguna base

Todo a cero y el hecho en `true`: `$0.00`. Confirma que la incompatibilidad no depende de que haya base
y que no produce un negativo ni un conflicto con el suelo.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Patrimonio_Credito_Aplicado_Sin_Base:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Patrimonio_Credito_Aplicado_Sin_Base:
  definition result.cultural_goods_donations_amount equals $0.00
  definition result.conservation_amounts_paid equals $0.00
  definition result.cultural_patronage_donations_amount equals $0.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  definition result.cultural_patronage_tax_credit_applied equals true
  assertion result.cultural_heritage_donations_deduction = $0.00
```

### 51. Donación de bienes negativa y las otras dos a cero

(−1.000,00) + 0,00 + 0,00 = −1.000,00; 0,15 × (−1.000,00) = −150,00: suelo en `$0.00` (ADR 003
§4.1). El tope es positivo, así que el suelo es lo único que actúa.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Patrimonio_Bienes_Negativos:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Patrimonio_Bienes_Negativos:
  definition result.cultural_goods_donations_amount equals -$1,000.00
  definition result.conservation_amounts_paid equals $0.00
  definition result.cultural_patronage_donations_amount equals $0.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $0.00
```

### 52. Una base negativa que compensa a las otras dos: −1.000,00 + 500,00 + 500,00

Suma algebraica 0,00 → `$0.00`. El suelo del ADR 003 §4.1 se aplica **a la deducción**, no a cada
sumando: el art. 11 bis.4 topa «la suma de las bases», así que una base negativa reduce la suma, y el
resultado negativo que podría salir de ahí es lo que se acota en `$0.00`. Es el caso que discrimina
entre las dos lecturas de la regla (con suelo por sumando la suma sería 1.000,00 y la deducción
`$150.00`); queda anotado como duda en el cierre del ticket.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Patrimonio_Base_Negativa_Compensada:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Patrimonio_Base_Negativa_Compensada:
  definition result.cultural_goods_donations_amount equals -$1,000.00
  definition result.conservation_amounts_paid equals $500.00
  definition result.cultural_patronage_donations_amount equals $500.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $0.00
```

### 53. Base liquidable negativa: −8.000,00 + 2.000,00 = −6.000,00

Tope: 10 % × (−6.000,00) = −600,00; la suma de bases (`$1,000.00`) queda recortada a un negativo y la
deducción se acota en `$0.00`. El tope se mide sobre la base liquidable del contribuyente aunque esté
compensada con una general negativa.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Patrimonio_Base_Liquidable_Negativa:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Patrimonio_Base_Liquidable_Negativa:
  definition result.cultural_goods_donations_amount equals $1,000.00
  definition result.conservation_amounts_paid equals $0.00
  definition result.cultural_patronage_donations_amount equals $0.00
  definition result.general_taxable_base equals -$8,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $0.00
```

### 54. Tope a medio céntimo: base liquidable 6.666,65

10 % × 6.666,65 = 666,665; suma de bases `$10,000.00`, recortada al tope. Las tres lecturas del recorte
dan `$100.00` (`0,15 × 666,67 = 100,0005`; `0,15 × 666,66 = 99,999`; `0,15 × 666,665 = 99,99975`), así
que el caso fija el valor sin exigir ninguna (ver §1).

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Patrimonio_Tope_Medio_Centimo:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Patrimonio_Tope_Medio_Centimo:
  definition result.cultural_goods_donations_amount equals $10,000.00
  definition result.conservation_amounts_paid equals $0.00
  definition result.cultural_patronage_donations_amount equals $0.00
  definition result.general_taxable_base equals $6,666.65
  definition result.savings_taxable_base equals $0.00
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $100.00
```

### 55. Base liquidable solo del ahorro y medio céntimo en la deducción: 220,70 × 0,15

Base general `$0.00`, del ahorro `$2,207.00` → tope 10 % × 2.207,00 = `$220.70`. Suma de bases
`$2,207.00`, recortada al tope: 0,15 × 220,70 = 33,105 → `$33.11` mitad al alza (truncar daría
`$33.10`). Sin tope habría sido `$331.05`.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Patrimonio_Base_Solo_Ahorro:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Patrimonio_Base_Solo_Ahorro:
  definition result.cultural_goods_donations_amount equals $2,207.00
  definition result.conservation_amounts_paid equals $0.00
  definition result.cultural_patronage_donations_amount equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $2,207.00
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $33.11
```

### 56. Suma por debajo del tope con las tres bases: 400,00 + 300,00 + 100,00

Suma `$800.00` < `$1,000.00`: no hay recorte y la deducción es 0,15 × 800,00 = `$120.00`. Es el lado
contrario del caso 45.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Patrimonio_Suma_Bajo_El_Tope:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Patrimonio_Suma_Bajo_El_Tope:
  definition result.cultural_goods_donations_amount equals $400.00
  definition result.conservation_amounts_paid equals $300.00
  definition result.cultural_patronage_donations_amount equals $100.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $120.00
```

### 57. Mecenazgo negativo: art. 11 bis.3 con −1.000,00

0,00 + 0,00 + (−1.000,00) = −1.000,00; 0,15 × (−1.000,00) = −150,00: suelo en `$0.00`. Cierra la clase
`negative_money` en la tercera de las bases, para que el suelo no se pruebe solo en la primera.

```catala
#[test]
declaration scope Test_CastileLaMancha_Donaciones_Patrimonio_Mecenazgo_Negativo:
  output result scope CastileLaMancha_donations_deductions.CastileLaManchaCulturalHeritageDonationsDeduction

scope Test_CastileLaMancha_Donaciones_Patrimonio_Mecenazgo_Negativo:
  definition result.cultural_goods_donations_amount equals $0.00
  definition result.conservation_amounts_paid equals $0.00
  definition result.cultural_patronage_donations_amount equals -$1,000.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  definition result.cultural_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_donations_deduction = $0.00
```

## 5. Lo que este fichero no prueba, y por qué

- **Tramos de escala autonómica**: no hay ninguno en los arts. 10, 11 y 11 bis; la escala del art. 13
  bis se prueba en `CastileLaMancha_scale` (W2-CM-01).
- **Listas y fechas**: la interfaz congelada de los tres `scope` no recibe ni `list` ni `date`, así que
  `empty_and_singleton_list` y `boundary_dates` no tienen superficie. Ningún precepto de este ticket
  tiene plazo, devengo propio ni año bisiesto.
- **`zero_divisor`**: no está declarada y los tres artículos no dividen por nada. La evidencia de los
  denominadores a cero que un cociente podría llegar a usar está en los casos 17, 30 y 37.
- **La calificación de la entidad donataria** (arts. 2 y 3 de la Ley 49/2002, inscripción en los
  registros de Castilla-La Mancha, rendición de cuentas al Protectorado del art. 10.2, certificación de
  la efectividad de la aportación de los arts. 10.3 y 11.2): son hechos acreditados del llamador
  (ADR 003 §4.2) y la interfaz congelada no los recibe, de modo que el contrato implícito es que las
  cantidades que llegan corresponden a donaciones que ya cumplen los requisitos. Queda anotado en el
  cierre del ticket.
