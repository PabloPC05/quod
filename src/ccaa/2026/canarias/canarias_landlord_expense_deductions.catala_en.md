> Module Canarias_landlord_expense_deductions
> Using Fiscal_types

# Decreto Legislativo 1/2009 (Canarias) — Artículos 15 ter y 15 quater. Deducciones del arrendador: adecuación del inmueble arrendado y primas de seguros de impago

Las dos deducciones de la cuota íntegra autonómica canaria que recaen sobre el arrendamiento de una
vivienda desde el lado del arrendador: la del art. 15 ter, por los gastos de reparación, conservación
y adecuación del inmueble para el arrendamiento, y la del art. 15 quater, por las primas de seguros de
crédito que cubren el impago de las rentas. Las dos usan un tope de 150 euros, pero la unidad que lo
agota es distinta: por inmueble arrendado en el art. 15 ter, por contribuyente en el art. 15 quater.

Texto literal copiado sin modificar de `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (norma
`CCAA_CANARIAS` del `sources/MANIFEST.json`, `BOC-j-2009-90008`, commit
`7951aeec6dd13c96af46133e271ba20e790e01e2`, SHA-256
`b71d656a2249fa546705f1b0e20709211922f93bef955e91dd2bcbbc985d4d05`, líneas 617 a 639 y 641 a 655).
Se omiten las notas `<small>` de consolidación —las cuatro del art. 15 ter y la del art. 15 quater—:
son comentarios del editor y no texto articulado, y su forma de cita Markdown (`> <small>…`) choca con
la directiva `>` con que Catala marca el módulo y sus dependencias, igual que en
`Aragon_adoption_and_first_child_deductions`. El cuerpo de los dos artículos se copia byte a byte y es
el vigente en 2026. El fichero fijado no contiene ninguna redacción con efectos 1 de enero de 2027 (cero
coincidencias de «2027»; `AGENTS.md` §5.10).

Decisiones de modelado que la letra de los dos artículos no cierra y que se aplican aquí:

1. **El tope de 150 euros del art. 15 ter es por inmueble y se aplica antes del prorrateo.** El
   apartado 3 fija «el límite máximo de deducción ... por inmueble arrendado» y, en el párrafo
   siguiente, manda prorratear «su importe» —el de esa deducción ya acotada— «en función del
   porcentaje de participación en la propiedad o usufructo». La cadena es
   `min(10 % × gastos, 150) × cuota`, de modo que las partes de una misma finca nunca suman más de
   150 euros. Es el mismo patrón con el que `Galicia_empty_dwelling_deductions` prorratea su cuantía
   por vivienda, y es el que fija `docs/wave2_backlog/canarias.json` en sus `rounding_notes` del
   ticket `W2-CA-09`.
2. **Un solo redondeo para toda la lista (AGENTS.md §5.4 y ADR 003 §3.c.1 y §3.d).** El porcentaje,
   el tope y el prorrateo de cada inmueble se arrastran en `decimal` y la conversión a `money` es
   única, sobre la suma de la lista. Redondear por inmueble y sumar después daría 99,99 euros donde la
   cadena exacta da 100,00 con tres fincas de un tercio: lo fija el test
   `Test_W2CA09_Art15Ter_Redondeo_Unico_En_La_Suma`.
3. **Suelo `$0` en cada sumando (ADR 003 §4.1).** El importe de cada inmueble se acota en `0.0` antes
   de sumarse, de modo que unos gastos negativos —dato fuera de dominio del llamador, ADR 003 §4.4—
   no rebajan la deducción de otra finca. La suma de sumandos no negativos ya no necesita segundo
   suelo.
4. **La cuota de participación se acota en `[0, 1]` (ADR 003 §3.e.2).** Una cuota de 1,5 es el 100 %
   de la finca y una cuota negativa el 0 %: el factor de prorrateo se blinda en el módulo aunque el
   llamador ya lo entregue acotado.
5. **La base del art. 15 ter son las cantidades justificadas con factura** (apartado 2), es decir, el
   importe de los gastos del apartado 1: reparación y conservación, formalización de contratos de
   arrendamiento, primas de seguros por daños e impagos y certificados de eficiencia energética. El
   *scope* recibe esa base ya depurada y no clasifica gastos.
6. **Los requisitos de los apartados 4 y 5 del art. 15 ter son hechos del llamador** (ADR 003 §4.2 y
   §4.4): que el arrendamiento sea de los previstos en el art. 2 de la Ley 29/1994 y que el
   contribuyente declare el NIF del prestador de los servicios y su importe anual. La spec congelada
   no tiene campo para ellos y el módulo no los comprueba.
7. **Los requisitos a) a d) del art. 15 quater también son hechos del llamador**: duración del
   contrato de un año o más con un mismo arrendatario, fianza depositada ante el órgano competente de
   la Comunidad Autónoma de Canarias, rentas declaradas como rendimientos del capital inmobiliario y
   arrendador al corriente de sus obligaciones con el arrendatario y la referencia catastral
   identificados. Solo la letra e) —el importe mensual del arrendamiento— tiene campo en la spec y es
   la única que el módulo compara.
8. **«No sea superior a 800 euros» es `<=` (ADR 003 §1.1) y es una condición, no un tope del importe.**
   Con 800,01 euros de renta mensual no hay deducción aunque las primas sean altas. El tope de 150
   euros del art. 15 quater, en cambio, se aplica con `Money.min` sobre el producto ya expresado en
   euros (ADR 003 §3.b), después de una conversión a `money` que es única (ADR 003 §3.c.1).
9. **La incompatibilidad del art. 15 ter.6 la resuelve el llamador (ADR 004 §2).** Los dos artículos
   son incompatibles «sobre las mismas cantidades» y cada *scope* calcula su propia deducción: el
   llamador aporta `$0` en la que no aplica y el cierre de la comunidad lo documenta. La spec
   congelada no tiene campo compartido con el que el módulo pudiera declararla.
10. **Ninguna condición negativa (AGENTS.md §1.2).** La regla general de los dos *scope* es «sin el
    requisito no hay deducción» y el derecho entra como `exception` con la condición positiva
    completa; ningún `not` esquiva un `Conflict`.

## La `catala-metadata` congelada por el Planner

Es la de `docs/wave2_backlog/canarias.json`, ticket `W2-CA-09`, huella
`ab22dfbc689ec8a36d06740bc31a242ef72eee8e5e57900de1da4b18deff5375`, reproducida aquí completa y sin
cambios. No se modifica sin pasar por el Planner (`AGENTS.md` §5.1 y §5.8).

```catala-metadata
declaration structure CanariasRentedPropertyExpense:
  # Art. 15 ter.1: gastos de reparación y conservación, gastos de formalización de contratos,
  # primas de seguros por daños e impagos y gastos de certificados de eficiencia energética.
  data deductible_expenses content money
  # Art. 15 ter.3: «su importe se prorrateará entre ellos en función del porcentaje de
  # participación en la propiedad o usufructo del inmueble».
  data ownership_share content decimal

declaration scope CanariasRentalPropertyPreparationDeduction:
  # Art. 15 ter: el 10 % de las cantidades satisfechas, con un límite de 150 euros por
  # inmueble arrendado, tanto en tributación individual como en conjunta.
  input rented_properties content list of CanariasRentedPropertyExpense
  internal property_deductions content list of decimal
  output rental_property_preparation_deduction content money

declaration scope CanariasRentDefaultInsuranceDeduction:
  # Art. 15 quater: el 75 % de las primas de seguros de crédito que cubran el impago de las
  # rentas del arrendamiento de una vivienda, con un máximo de 150 euros anuales por
  # contribuyente.
  input insurance_premiums content money
  # Art. 15 quater.e): «Que el importe mensual del arrendamiento no sea superior a 800 euros».
  input monthly_rent content money
  internal monthly_rent_limit_met content boolean
  internal deduction_before_limit content decimal
  output rent_default_insurance_deduction content money
```

###### Artículo 15 ter. Deducción por gastos derivados de la adecuación de un inmueble con destino al arrendamiento como vivienda habitual.

1\. Los contribuyentes podrán deducir el 10 % de las cantidades satisfechas en el periodo impositivo de los gastos de reparación y conservación, así como cualquier otro necesario para que un inmueble se encuentre en condiciones de ser arrendado, gastos de formalización de contratos de arrendamiento, gastos de primas de seguros por daños e impagos y los gastos necesarios para la obtención de certificados de eficiencia energética.

2\. La base de esta deducción estará constituida por las cantidades justificadas con factura, que deberá cumplir todas las condiciones establecidas en el Reglamento por el que se regulan las obligaciones de facturación aprobado por el Real Decreto 1619/2012, de 30 de noviembre. La factura recibida por el contribuyente deberá conservarse durante el plazo de prescripción.

3\. El límite máximo de deducción es de 150 euros tanto en tributación individual como en tributación conjunta, por inmueble arrendado.

Cuando dos o más contribuyentes tengan derecho a esta deducción, su importe se prorrateará entre ellos en función del porcentaje de participación en la propiedad o usufructo del inmueble.

4\. La deducción solo resultará aplicable a los arrendamientos de vivienda previstos en el artículo 2 de la Ley 29/1994, de 24 de noviembre, de arrendamientos urbanos.

5\. En caso de incurrir en gastos de reparación y conservación del inmueble, la aplicación de la presente deducción queda condicionada a la declaración por parte del contribuyente del número de identificación fiscal del prestador de los servicios y de su importe anual.

6\. La presente deducción es incompatible con la deducción por gastos en primas de seguros de crédito para cubrir impagos de rentas de arrendamientos de vivienda regulada en el artículo 15 quater del presente texto refundido, no pudiendo aplicarse sobre las mismas cantidades ambas deducciones.

El apartado 1 fija el 10 por ciento y la base —los gastos de reparación y conservación, los de
formalización de contratos, las primas de seguros por daños e impagos y los certificados de eficiencia
energética—, el apartado 2 exige factura, el apartado 3 el tope de 150 euros por inmueble y su
prorrateo entre cotitulares, y los apartados 4 a 6 son requisitos y una incompatibilidad del llamador
(notas 5, 6 y 9). La lista llega del llamador con una entrada por inmueble arrendado y la suma es la
deducción del contribuyente.

```catala
scope CanariasRentalPropertyPreparationDeduction:
  # Art. 15 ter.1 y 15 ter.3: el 10 % de los gastos con factura, acotado en el tope de 150 euros
  # por inmueble arrendado y prorrateado después entre los contribuyentes con derecho «en función
  # del porcentaje de participación en la propiedad o usufructo del inmueble» (nota 1). La cuota se
  # acota en `[0, 1]` porque es el factor de prorrateo (ADR 003 §3.e.2 y nota 4) y cada sumando se
  # acota en `0.0` para que unos gastos negativos no rebajen la deducción de otra finca (ADR 003
  # §4.1 y nota 3). La cadena entera se arrastra en `decimal`: el tope se compara en euros exactos
  # (ADR 003 §3.b) y todavía no hay ninguna conversión a `money` (ADR 003 §3.d).
  definition property_deductions equals
    map each rented_property among rented_properties to
      Decimal.max of 0.0,
        ((Decimal.min of
            (10% * (decimal of rented_property.deductible_expenses)),
            150.00)
         * (Decimal.min of 1.0, (Decimal.max of rented_property.ownership_share, 0.0)))

  # Art. 15 ter: la deducción es la suma de los importes de los inmuebles arrendados, con un solo
  # redondeo al céntimo (AGENTS.md §5.4 y ADR 003 §3.c.1 y §3.d). Una lista vacía —ningún inmueble
  # arrendado— da $0.00 sin regla aparte, y el tope del apartado 3 es por inmueble, así que dos
  # fincas pueden sumar más de 150 euros.
  label rental_property_preparation_deduction_art_15_ter
  definition rental_property_preparation_deduction equals
    $1.00 * (Decimal.sum of property_deductions)
```

###### Artículo 15 quater. Deducción autonómica por gastos en primas de seguros de crédito para cubrir impagos de rentas de arrendamientos de vivienda.

Se establece una deducción del 75% de los gastos satisfechos por el contribuyente durante el ejercicio en concepto de primas de seguros de crédito que cubran total o parcialmente el impago de las rentas a las que el contribuyente tenga derecho por razón del arrendamiento de un bien inmueble, situado en Canarias, a un tercero destinado a vivienda, con un máximo de 150 euros anuales, siempre y cuando se cumplan los siguientes requisitos:

a) Que la duración del contrato de arrendamiento de vivienda con un mismo arrendatario sea igual o superior a un año.

b) Que se haya constituido el depósito de la fianza a la que se refiere el artículo 36.1 de la Ley 29/1994, de 24 de noviembre, de arrendamientos urbanos, a favor del órgano competente de la Administración de la Comunidad Autónoma de Canarias.

c) Que el contribuyente declare en el impuesto sobre la renta de las personas físicas el rendimiento derivado de las rentas del arrendamiento de la vivienda como rendimientos del capital inmobiliario.

d) Que el arrendador esté al corriente de sus obligaciones fiscales e identifique en sus declaraciones de IRPF al arrendatario y el número de referencia catastral del bien arrendado.

e) Que el importe mensual del arrendamiento no sea superior a 800 euros.

El párrafo único fija el 75 por ciento de las primas y el tope de 150 euros anuales, y las letras a) a
d) son requisitos del llamador (nota 7); la letra e) —el importe mensual del arrendamiento— es la
única condición que el módulo compara (notas 8 y 10).

```catala
scope CanariasRentDefaultInsuranceDeduction:
  # Art. 15 quater.e): «Que el importe mensual del arrendamiento no sea superior a 800 euros».
  # «No sea superior» es `<=` (ADR 003 §1.1): 800,00 euros cumplen el requisito y 800,01 no. La
  # comparación entre importes es exacta en `money` (ADR 003 §3.b).
  definition monthly_rent_limit_met equals monthly_rent <= $800.00

  # Art. 15 quater: «Se establece una deducción del 75%». El porcentaje se compone en `decimal`
  # sobre las primas y el tope de 150 euros se aplica después, sobre el producto ya expresado en
  # euros, con un solo redondeo (ADR 003 §3.b, §3.c.1 y nota 8).
  definition deduction_before_limit equals 75% * (decimal of insurance_premiums)

  # Art. 15 quater: sin el requisito de la letra e) —renta mensual por encima de 800 euros— no hay
  # deducción. La regla no niega ninguna otra y no hay ningún `Conflict` que silenciar (AGENTS.md
  # §1.2 y nota 10).
  label no_right_to_rent_default_insurance_deduction_art_15_quater
  definition rent_default_insurance_deduction equals $0

  # Art. 15 quater: con el requisito de la letra e) cumplido, la deducción es el 75 % de las primas
  # con el máximo de 150 euros anuales por contribuyente. La conversión a `money` es única y el tope
  # se aplica sobre ese importe (ADR 003 §3.c.1 y §3.b); el suelo `$0` deja no negativa una deducción
  # en cuota cuyas primas pudieran llegar negativas (ADR 003 §4.1).
  label rent_default_insurance_deduction_art_15_quater
  exception no_right_to_rent_default_insurance_deduction_art_15_quater
  definition rent_default_insurance_deduction
  under condition monthly_rent_limit_met
  consequence equals
    Money.max of $0,
      (Money.min of $150.00, ($1.00 * deduction_before_limit))
```
