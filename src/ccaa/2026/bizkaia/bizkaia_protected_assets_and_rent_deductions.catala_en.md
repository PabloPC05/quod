> Module Bizkaia_protected_assets_and_rent_deductions
> Using Fiscal_types

# W2-BI-22 — Deducción por aportaciones al patrimonio protegido y por alquiler de vivienda habitual (arts. 85 y 86)

Texto legal literal copiado sin modificar de `sources/ccaa/2026/bizkaia/NF-13-2013.md` (norma fijada `CCAA_BIZKAIA`, SHA-256 `0079e9ef0f2d882a8f90ec22b3b33e12fd23d22e8d893f80d5e4c1b3a9badabe`).

## Catala metadata congelada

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
  label no_right_to_protected_assets_deduction
  definition protected_assets_deduction equals $0
  label protected_assets_deduction
  exception no_right_to_protected_assets_deduction
  definition protected_assets_deduction under condition true consequence equals
    Money.min of $3,000.00, ($1.00 * (30% * decimal of (Money.max of $0, contributions_to_protected_assets)))

scope BizkaiaPrimaryResidenceRentDeduction:
  label no_right_to_primary_residence_rent_deduction
  definition rent_deduction equals $0
  label rent_deduction
  exception no_right_to_primary_residence_rent_deduction
  definition rent_deduction under condition general_taxable_base + savings_taxable_base <= $68,000.00 consequence equals
    Money.min of (if belongs_to_an_increased_percentage_collective or taxpayer_age < 36 or disability_level = AtLeast65 then $2,800.00 else $1,600.00), Money.max of $0, ($1.00 * ((if belongs_to_an_increased_percentage_collective or taxpayer_age < 36 or disability_level = AtLeast65 then 35% else 20%) * decimal of (Money.max of $0, (amounts_paid_for_rent - exempt_subsidies_for_rent)) * judicially_shared_proration_coefficient))
```

## Texto literal

Artículo 85. Deducción por aportaciones realizadas al patrimonio protegido de la persona con discapacidad.

1. Los y las contribuyentes podrán aplicar una deducción del 30 por 100, con el límite anual máximo de 3.000 euros, por las aportaciones al patrimonio protegido de la persona con discapacidad, regulado en la Ley 41/2003, de 18 de noviembre, de protección patrimonial de las personas con discapacidad y de modificación del Código Civil, de la Ley de Enjuiciamiento Civil y de la Normativa Tributaria con esta finalidad.

2. La deducción a que se refiere el apartado anterior se podrá aplicar por las siguientes personas contribuyentes:

a) Aquéllas que tengan con la persona con discapacidad una relación de parentesco en línea directa o colateral, hasta el cuarto grado inclusive.

b) El o la cónyuge o pareja de hecho de la persona con discapacidad.

c) Aquéllas que estén vinculadas con la persona con discapacidad por razones de tutela o acogimiento o quienes, en el marco de lo dispuesto en el Título XI del Código Civil, ejerzan respecto de la misma la curatela con facultades de representación.

En ningún caso darán derecho a la aplicación de esta deducción las aportaciones efectuadas por la propia persona con discapacidad titular del patrimonio protegido.

3. Tratándose de aportaciones no dinerarias se tomará como importe de la aportación el que resulte de lo previsto en el artículo 21 de la Norma Foral 4/2019, de 20 de marzo, de Régimen Fiscal de las Entidades sin fines lucrativos y de los Incentivos Fiscales al Mecenazgo.

4. Las adquisiciones de bienes y derechos que correspondan a las aportaciones al patrimonio protegido de la persona con discapacidad a que se refiere el presente artículo, estarán exentas en el Impuesto sobre Sucesiones y Donaciones.

CAPÍTULO IV DEDUCCIONES POR VIVIENDA

Artículo 86. Deducción por alquiler de vivienda habitual.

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
