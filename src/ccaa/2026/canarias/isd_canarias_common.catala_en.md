> Module Isd_canarias_common
> Using Isd_state_tariff_and_tax

# W8-CA-01 · ISD 2026 · Canarias · Derechos, comunidad matrimonial y equiparaciones

## `sources/ccaa/2026/canarias/BOC-j-2009-90008.md:1123-1141`

###### Artículo 24 bis. Disposiciones comunes a las reducciones establecidas en la presente sección.

1\. Las reducciones establecidas en los artículos 21, 22, 22 bis, 22 ter, 23, 23 bis y 24 del presente texto refundido serán de aplicación tanto en caso de adquisición de la plena propiedad o de la nuda propiedad como en caso de adquisición de cualquier otro derecho sobre los bienes o derechos afectados.

2\. Los porcentajes de reducción establecidos por los citados artículos se aplicarán sobre el importe resultante de haber deducido del valor de los bienes o derechos que son objeto de la reducción el importe de las cargas o gravámenes y deudas que establecen, respectivamente, los artículos 12 y 13 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones.

3\. Las reducciones a las que se refieren los citados artículos, si los bienes o derechos que son objeto de la reducción han formado parte de la sociedad de gananciales regulada en el artículo 1.344 del Código civil o de otros regímenes económicos matrimoniales análogos, y con independencia de las adjudicaciones concretas que resulten de la liquidación del régimen económico matrimonial, sólo pueden afectar a la mitad del valor de cada bien o derecho adquirido, o a la parte que corresponda en razón de la participación del causante en la comunidad matrimonial.

4\. En el caso de no cumplirse el requisito de permanencia al que se refieren los artículos 22, 22 bis, 22 ter, 23 y 23 bis del presente texto refundido, deberá pagarse la parte del impuesto que se hubiese dejado de ingresar como consecuencia de la reducción practicada y los intereses de demora.

5\. A los efectos de las reducciones establecidas en la presente Sección, se establecen las equiparaciones siguientes:

a) Las personas sujetas a un acogimiento familiar permanente o preadoptivo se equipararán a los adoptados.

b) Las personas que realicen un acogimiento familiar permanente o preadoptivo se equipararán a los adoptantes.

Se entiende por acogimiento familiar permanente o preadoptivo el constituido con arreglo a la legislación aplicable.

Estas equiparaciones regirán también respecto de la aplicación de los coeficientes multiplicadores a que se refiere el artículo 22 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones.

## `sources/ccaa/2026/canarias/BOC-j-2009-90008.md:1810-1814`

###### Artículo 41. Equiparación a cónyuges.

1\. Los miembros de las parejas de hecho tienen la asimilación a los cónyuges, con respecto al Impuesto sobre Sucesiones y Donaciones, el Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados y a las deducciones autonómicas del Impuesto sobre la Renta de las Personas Físicas. Lo anterior no será de aplicación a la tributación conjunta respecto al tramo autonómico del Impuesto sobre la Renta de las Personas Físicas. Los efectos de esta asimilación sólo se producirán con relación a las materias que, en el ejercicio de las competencias normativas delegadas por el Estado, hayan sido dictadas por la Comunidad Autónoma de Canarias.

2\. La acreditación de la condición de pareja de hecho puede realizarse, a los efectos de lo dispuesto en el apartado 1 anterior, por cualquier medio de prueba admitido en Derecho.

```catala-metadata
declaration scope IsdCanariasNetRight:
  input right_value content money
  input deductible_charges content money
  input deductible_debts content money
  input matrimonial_share content decimal
  input individual_acquisition_value content money
  output reduction_base content money

declaration scope IsdCanariasRelationship:
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input completed_age content integer
  input proven_partner content boolean
  input foster_child content boolean
  input foster_parent content boolean
  output effective_relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  output equivalent_spouse content boolean
  output equivalent_adopted_child content boolean
  output equivalent_adopter content boolean
```

```catala
scope IsdCanariasNetRight:
  assertion right_value >= $0 and individual_acquisition_value >= $0
  assertion deductible_charges >= $0 and deductible_debts >= $0
  assertion matrimonial_share >= 0.0 and matrimonial_share <= 1.0

  definition reduction_base equals
    let net equals (decimal of right_value) - (decimal of deductible_charges)
                  - (decimal of deductible_debts) in
    money of (Decimal.min of (decimal of individual_acquisition_value),
      ((Decimal.max of 0.0, net) * matrimonial_share))

scope IsdCanariasRelationship:
  assertion completed_age >= 0
  assertion relationship_group != GroupI or completed_age < 21
  assertion not (foster_child and foster_parent)
  assertion not (proven_partner and (foster_child or foster_parent))

  definition equivalent_spouse equals proven_partner
  definition equivalent_adopted_child equals foster_child
  definition equivalent_adopter equals foster_parent

  label original_group
  definition effective_relationship_group equals relationship_group

  exception original_group
  definition effective_relationship_group
  under condition proven_partner or foster_parent or foster_child
  consequence equals if foster_child and completed_age < 21 then GroupI else GroupII
```
