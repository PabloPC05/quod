> Module Bizkaia_protected_assets_and_rent_deductions
> Using Fiscal_types

# W2-BI-22 — Deducción por aportaciones al patrimonio protegido y por alquiler de vivienda habitual (arts. 85 y 86)

El art. 85 de la Norma Foral 13/2013 de Bizkaia deduce el 30 por 100 de las aportaciones al
patrimonio protegido de la persona con discapacidad, con el límite anual máximo de 3.000 euros, y
el art. 86 deduce el 20 por 100 de las cantidades satisfechas por el alquiler de la vivienda
habitual —el 35 por 100 para los colectivos de su apartado 2—, con el límite de 1.600 o 2.800 euros
anuales, previa resta de las subvenciones exentas (apartado 3) y con el requisito de base
liquidable general y del ahorro de 68.000 euros o menos (apartado 8). El *scope* publica las dos
deducciones; su aplicación a la cuota líquida autonómica y su suma con el resto de deducciones
bizcaínas son de otro ticket.

Texto literal copiado sin modificar de `sources/ccaa/2026/bizkaia/NF-13-2013.md` (norma
`CCAA_BIZKAIA` del `sources/MANIFEST.json`, texto derivado del PDF oficial consolidado a
2026-01-01, SHA-256 2b7cc6bf5473…, ADR 008), líneas 2418 a 2468: los artículos 85 y 86 de la Norma
Foral 13/2013, de 5 de diciembre, del Impuesto sobre la Renta de las Personas Físicas.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **El límite de 3.000 euros del art. 85.1 es anual y por contribuyente aportante.** El precepto
   lo llama «límite anual máximo» y no lo prorratea entre varias personas, así que se aplica entero
   a la aportación de cada declarante con `Money.min`. La `catala-metadata` congelada no lleva
   cotitulares para este *scope* y el artículo no los menciona.
2. **Los sujetos del art. 85.2 y la exclusión de su párrafo final son precondiciones del
   llamador.** El parentesco en línea directa o colateral hasta el cuarto grado, el cónyuge o pareja
   de hecho, la tutela, el acogimiento o la curatela con facultades de representación no tienen
   campo en la interfaz congelada, y tampoco lo tiene la exclusión de «las aportaciones efectuadas
   por la propia persona con discapacidad titular del patrimonio protegido». Quien invoca el
   *scope* solo lo hace cuando concurre uno de los títulos del apartado 2 y la aportación no la
   hace la propia persona titular (ADR 003 §4.2 y §4.4).
3. **Las aportaciones no dinerarias llegan valoradas.** El art. 85.3 remite el importe de la
   aportación no dineraria al art. 21 de la Norma Foral 4/2019, que no está en `sources/`, de modo
   que `contributions_to_protected_assets` es el valor ya determinado por el llamador con esa norma
   (ADR 003 §4.2).
4. **El art. 85.4 no tiene importe.** La exención en el Impuesto sobre Sucesiones y Donaciones de
   las adquisiciones que correspondan a las aportaciones no altera la deducción del Impuesto sobre
   la Renta y no se modela: no hay magnitud que calcular.
5. **El porcentaje y el límite del art. 86 dependen del colectivo, y el requisito es una
   disyunción.** El apartado 2 enumera cinco letras —familia numerosa, unidades familiares B) y C)
   del art. 98.1, menores de 36 años, discapacidad del 65 % o dependencia, y víctimas de violencia
   doméstica o de género—. La interfaz congelada transporta la pertenencia a los colectivos que el
   llamador acredita en un booleano y deja dentro del *scope* las dos condiciones que sí tienen
   campo propio: «una edad inferior a 36 años» es `taxpayer_age < 36` —el que los cumple queda
   fuera— y «un grado igual o superior al 65 %» es `Fiscal_types.DisabilityLevel.AtLeast65` (el
   grado entre el 33 % y el 65 % no abre el porcentaje incrementado). Las tres se unen con `or`,
   nunca con excepciones hermanas.
6. **El apartado 3 resta las subvenciones antes del porcentaje.** «De las cantidades satisfechas se
   restará el importe de las subvenciones [...] que resulten exentas» deja una base que no puede ser
   negativa: las cantidades satisfechas netas se acotan en `$0` antes de aplicar el porcentaje
   (ADR 003 §4.1).
7. **El requisito del apartado 8 es una excepción del devengo, no un dato del cálculo.** «Iguales o
   inferiores a 68.000 euros» es `<=` (ADR 003 §1.1): el umbral exacto conserva el derecho y un
   céntimo más lo quita, en la base liquidable general y en la del ahorro por separado. Sin el
   requisito no hay deducción, así que la regla general vale `$0` y la excepción encadena el
   cálculo completo (AGENTS.md §1.2).
8. **El apartado 6 reparte las cantidades satisfechas, no el límite.** «La deducción se prorrateará
   entre ellos y se practicará en la declaración de cada uno en la proporción que corresponda, con
   el porcentaje y el límite establecidos en el párrafo primero de los apartados 1 y 2 [...] según
   corresponda a cada uno de ellos»: el coeficiente se aplica a las cantidades satisfechas y cada
   contribuyente acota después con su límite íntegro de 1.600 o 2.800 euros. Es la lectura que
   congela la spec y la duda D-15 la deja abierta para el ADR del territorio. El coeficiente se
   acota en `[0, 1]` (ADR 003 §3.e.2) para que una fracción fuera de dominio no multiplique el
   importe legal.
9. **El apartado 5 (tributación conjunta) lo resuelve el llamador.** Cuando conviven personas con y
   sin derecho al porcentaje incrementado, «se aplicará el porcentaje y límite previsto en dicho
   apartado» una sola vez por declaración, sin multiplicar el límite por el número de miembros: el
   booleano de colectivo agregado y el coeficiente de reparto llegan ya resueltos.
10. **Los cánones y rentas sociales del apartado 7 y la fecha de devengo del apartado 4 son del
    llamador.** Las cantidades asimiladas a las satisfechas por alquiler —con sus exclusiones— se
    entregan dentro de `amounts_paid_for_rent`, y `taxpayer_age` es la edad cumplida a la fecha de
    devengo del Impuesto (art. 61.3.ª LIRPF y ADR 002), que es la situación que manda el apartado 4.
11. **Un solo redondeo por deducción (ADR 003 §3.d.1).** El porcentaje, el coeficiente de reparto y
    la base se componen enteros en `decimal` y se convierten a `money` una única vez con `$1.00 * …`;
    el tope y el suelo son importes legales en `money` y no encadenan productos. Ningún intermedio
    del cálculo es un `internal … content money`.
12. **Ningún apartado de los ADR menciona los artículos 85 y 86.** Las convenciones aplicadas son
    las transversales del ADR 003 (§1.1 para las desigualdades, §3.d para el redondeo, §3.e.2 para
    la fracción de reparto, §4.1 para el suelo, §4.2 y §4.4 para los datos del llamador) y la fuente
    foral del ADR 008.

## Artículo 85. Deducción por aportaciones realizadas al patrimonio protegido de la persona con discapacidad.

1. Los y las contribuyentes podrán aplicar una deducción del 30 por 100, con el límite anual máximo de 3.000 euros, por las aportaciones al patrimonio protegido de la persona con discapacidad, regulado en la Ley 41/2003, de 18 de noviembre, de protección patrimonial de las personas con discapacidad y de modificación del Código Civil, de la Ley de Enjuiciamiento Civil y de la Normativa Tributaria con esta finalidad.

2. La deducción a que se refiere el apartado anterior se podrá aplicar por las siguientes personas contribuyentes:

a) Aquéllas que tengan con la persona con discapacidad una relación de parentesco en línea directa o colateral, hasta el cuarto grado inclusive.

b) El o la cónyuge o pareja de hecho de la persona con discapacidad.

c) Aquéllas que estén vinculadas con la persona con discapacidad por razones de tutela o acogimiento o quienes, en el marco de lo dispuesto en el Título XI del Código Civil, ejerzan respecto de la misma la curatela con facultades de representación.

En ningún caso darán derecho a la aplicación de esta deducción las aportaciones efectuadas por la propia persona con discapacidad titular del patrimonio protegido.

3. Tratándose de aportaciones no dinerarias se tomará como importe de la aportación el que resulte de lo previsto en el artículo 21 de la Norma Foral 4/2019, de 20 de marzo, de Régimen Fiscal de las Entidades sin fines lucrativos y de los Incentivos Fiscales al Mecenazgo.

4. Las adquisiciones de bienes y derechos que correspondan a las aportaciones al patrimonio protegido de la persona con discapacidad a que se refiere el presente artículo, estarán exentas en el Impuesto sobre Sucesiones y Donaciones.

CAPÍTULO IV DEDUCCIONES POR VIVIENDA

## Artículo 86. Deducción por alquiler de vivienda habitual.

1. Los y las contribuyentes no incluidos en los colectivos a que se refiere el apartado 2 de este artículo y que satisfagan durante el período impositivo cantidades por el alquiler de su vivienda habitual, podrán aplicar una deducción del 20 por ciento de las cantidades satisfechas en el período impositivo, con un límite de deducción de 1.600 euros anuales.

2. Podrán aplicar una deducción del 35 por ciento de las cantidades satisfechas en el período impositivo, con un límite de deducción de 2.800 euros anuales:

a) Las personas contribuyentes que sean titulares de familia numerosa.

b) Las personas contribuyentes que formen parte de una unidad familiar a la que se refieren las letras B) y C) del artículo 98.1 de esta Norma Foral.

c) Las personas contribuyentes que tengan una edad inferior a 36 años.

d) Las personas contribuyentes que tengan reconocida una discapacidad con un grado igual o superior al 65 % o tengan reconocidos alguno de los grados de dependencia, de acuerdo con lo previsto en el Real Decreto 174/2011, de 11 de febrero, por el que se aprueba el baremo de valoración de la situación de dependencia establecido por la Ley 39/2006, de 14 de diciembre, de Promoción de la Autonomía Personal y Atención a las personas en situación de dependencia, así como quienes convivan con los anteriores,

e) Las personas contribuyentes que tengan la consideración de víctimas de violencia doméstica o de género acreditada en los términos que reglamentariamente se establezcan.

3. A efectos del cálculo de la deducción prevista en los apartados anteriores, de las cantidades satisfechas se restará el importe de las subvenciones que el o la contribuyente hubiere, en su caso, recibido para el alquiler de vivienda que resulten exentas en aplicación de la normativa reguladora de este impuesto.

4. A los efectos de lo dispuesto en este Capítulo, para la determinación de las situaciones referidas en el apartado 2 anterior, se atenderá a la situación existente a la fecha de devengo del Impuesto.

5. En el supuesto de que se opte por la tributación conjunta, cuando existan varias personas con derecho a aplicar la deducción que cumplan los requisitos para la aplicación del porcentaje incrementado de deducción previsto en el apartado 2 anterior y otras que no los cumplan, se aplicará el porcentaje y límite previsto en dicho apartado.

6. En los supuestos en los que, por decisión judicial, se hubiera establecido la obligación de pagar el alquiler de la vivienda familiar a cargo exclusivo del o de la contribuyente, éste tendrá derecho a practicar en su declaración la deducción a que se refiere este artículo. Si tal obligación correspondiera a ambos contribuyentes, la deducción se prorrateará entre ellos y se practicará en la declaración de cada uno en la proporción que corresponda, con el porcentaje y el límite establecidos en el párrafo primero de los apartados 1 y 2 de este artículo según corresponda a cada uno de ellos.

7. A los efectos de lo dispuesto en los apartados anteriores, se asimilarán a las cantidades satisfechas por el alquiler de vivienda habitual, los cánones o rentas sociales abonados por las viviendas en régimen de cesión de uso, que tengan la consideración de vivienda habitual, por los socios y socias de cooperativas de vivienda u otras formas asociativas, o por los asociados de asociaciones sin ánimo de lucro, siempre y cuando no se presten servicios complementarios propios de la industria hotelera, tales como los de restaurante, limpieza, lavado de ropa u otros análogos, o servicios de asistencia social o sanitarios.

No obstante, no se asimilarán a las cantidades satisfechas por el alquiler de vivienda habitual, los cánones o rentas sociales abonados por las viviendas en régimen de cesión de uso, que tengan la consideración de vivienda habitual, que incorporen un derecho de opción de compra o cláusula de transferencia de la propiedad, así como aquellos otros abonados por los socios y socias de cooperativas de vivienda u otras formas asociativas, o por los asociados de asociaciones sin ánimo de lucro, en los que no se cumplan todas las condiciones previstas en la Disposición adicional tercera de la Ley 3/2015, de 18 de junio, de Vivienda.

En caso de promociones de viviendas de protección pública realizadas mediante la constitución de un derecho de superficie sobre terrenos propiedad de una Administración pública, el carácter indefinido del derecho de uso se entenderá cumplido cuando la duración del derecho de uso de los asociados sea acorde a la duración del derecho de superficie citado.

8. La aplicación de la deducción prevista en este artículo requerirá que el o la contribuyente tenga una base liquidable general y, en su caso, una base liquidable del ahorro, iguales o inferiores a 68.000 euros.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-22`,
huella `551e31d684d59fc02f4bbcbd51fd15a3ab33c888c4ca31b89a96309ebda84fd9`), sin sub-scopes y sin
cambios.

```catala-metadata
declaration scope BizkaiaProtectedAssetsDeduction:
  # Art. 85: 30 % de las aportaciones al patrimonio protegido de la persona con discapacidad,
  # con el límite anual máximo de 3.000 euros.
  input contributions_to_protected_assets content money
  output protected_assets_deduction content money

declaration scope BizkaiaPrimaryResidenceRentDeduction:
  # Art. 86: 20 % con 1.600 euros de límite, o 35 % con 2.800 para los colectivos del apartado 2,
  # con el requisito de base liquidable del apartado 8 y la resta de subvenciones del apartado 3.
  # Art. 86.6: lo que se reparte es la deducción, pero el precepto mantiene «el porcentaje y el
  # límite ... según corresponda a cada uno de ellos»: el coeficiente se aplica a las cantidades
  # satisfechas y cada contribuyente acota después con su límite íntegro (duda D-15).
  input amounts_paid_for_rent content money
  input exempt_subsidies_for_rent content money
  input belongs_to_an_increased_percentage_collective content boolean
  input taxpayer_age content integer
  input disability_level content Fiscal_types.DisabilityLevel
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 86.6: proporción de las cantidades satisfechas que corresponde a cada contribuyente.
  input judicially_shared_proration_coefficient content decimal
  output rent_deduction content money
```

## Implementación

```catala
scope BizkaiaProtectedAssetsDeduction:
  # Art. 85.1: «una deducción del 30 por 100, con el límite anual máximo de 3.000 euros, por las
  # aportaciones al patrimonio protegido». El porcentaje se compone en `decimal` y se convierte a
  # `money` una sola vez; el límite es el importe legal en `money` que el precepto nombra y el suelo
  # en `$0` impide que una aportación negativa del llamador genere una deducción negativa (notas 1,
  # 11 y 12; ADR 003 §3.d.1 y §4.1). El límite es anual y por contribuyente aportante: el artículo
  # no lo prorratea (nota 1).
  definition protected_assets_deduction equals
    Money.max of $0, (Money.min of $3,000.00, ($1.00 * (decimal of contributions_to_protected_assets * 30%)))
```

```catala
scope BizkaiaPrimaryResidenceRentDeduction:
  # Art. 86.8: sin base liquidable general y del ahorro «iguales o inferiores a 68.000 euros» no hay
  # deducción. «Iguales o inferiores» es `<=` (ADR 003 §1.1), así que el umbral exacto conserva el
  # derecho y un céntimo más lo quita.
  label no_right_to_rent_deduction_art_86_8
  definition rent_deduction equals $0

  # Arts. 86.1, 86.2, 86.3 y 86.6: el porcentaje del apartado 1 o del apartado 2 sobre las
  # cantidades satisfechas minoradas en las subvenciones exentas del apartado 3, con el límite de
  # 1.600 o 2.800 euros anuales, repartidas las cantidades por el coeficiente del apartado 6.
  label rent_deduction_art_86
  exception no_right_to_rent_deduction_art_86_8
  definition rent_deduction
  under condition
    general_taxable_base <= $68,000.00
    and savings_taxable_base <= $68,000.00
  consequence equals
    # Art. 86.2: familia numerosa, unidades familiares B) y C) del art. 98.1, dependencia y víctimas
    # de violencia doméstica o de género llegan acreditados en el booleano del llamador; las letras
    # c) y d) —«una edad inferior a 36 años» y «un grado igual o superior al 65 %»— se resuelven
    # aquí. Basta una de las cinco, así que se unen con `or` (nota 5).
    let increased_percentage_group equals
      belongs_to_an_increased_percentage_collective
      or taxpayer_age < 36
      or disability_level = AtLeast65
    in
    # Arts. 86.1 y 86.2: el 35 por ciento con límite de 2.800 euros anuales para los colectivos del
    # apartado 2 y el 20 por ciento con límite de 1.600 euros para el resto.
    let applicable_percentage equals (if increased_percentage_group then 35% else 20%) in
    let annual_deduction_limit equals
      (if increased_percentage_group then $2,800.00 else $1,600.00)
    in
    # Art. 86.3: «de las cantidades satisfechas se restará el importe de las subvenciones [...] que
    # resulten exentas». La base neta no puede ser negativa (nota 6 y ADR 003 §4.1).
    let non_subsidised_amounts equals
      Money.max of $0, (amounts_paid_for_rent - exempt_subsidies_for_rent)
    in
    # Art. 86.6: la proporción que corresponde a cada contribuyente, acotada en `[0, 1]` para que
    # una fracción fuera de dominio no multiplique el importe legal (nota 8 y ADR 003 §3.e.2).
    let shared_coefficient equals
      Decimal.max of 0.0, (Decimal.min of 1.0, judicially_shared_proration_coefficient)
    in
    # La cadena entera —base neta, porcentaje y coeficiente de reparto— se compone en `decimal` y se
    # convierte a `money` una sola vez; el tope de 1.600 o 2.800 euros se aplica íntegro en la
    # declaración de cada contribuyente, sin prorratearlo (notas 8 y 11; ADR 003 §3.d.1). El suelo
    # en `0.0` impide una deducción negativa (ADR 003 §4.1).
    $1.00 * (Decimal.max of
               (0.0, Decimal.min of
                       ((decimal of annual_deduction_limit),
                        ((decimal of non_subsidised_amounts) * applicable_percentage * shared_coefficient))))
```
