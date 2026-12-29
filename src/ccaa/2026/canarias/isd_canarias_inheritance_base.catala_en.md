> Module Isd_canarias_inheritance_base

# W8-CA-08 · ISD 2026 · Canarias · Sucesiones · selección por porción y cierre

## `sources/ccaa/2026/canarias/BOC-j-2009-90008.md:885-915`

###### Artículo 19. Base liquidable.

1\. En los términos previstos en el artículo 48 de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, en las adquisiciones mortis causa sujetas al Impuesto sobre Sucesiones y Donaciones cuyo rendimiento se entienda producido en el territorio de la Comunidad Autónoma de Canarias, la base liquidable del Impuesto estará constituida por el resultado de aplicar en la base imponible las reducciones que se establecen en la presente sección, que sustituyen a las reducciones análogas aprobadas por la normativa estatal, así como las que tienen carácter de propias de la Comunidad Autónoma de Canarias.

2\. Las reducciones establecidas en los artículos citados a continuación mejoran las reducciones análogas del Estado:

– Artículo 20: Reducción por parentesco (sustituye a la establecida en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones).

– Artículo 20 bis: Reducción por discapacidad (sustituye a la establecida en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones).

– Artículo 21: Reducción por seguros de vida (sustituye a la establecida en el artículo 20.2.b) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones).

– Artículo 22: Reducción por la adquisición de una empresa individual o de un negocio profesional (sustituye a la establecida en el artículo 20.2.c) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones).

– Artículo 22 bis: Reducción por la adquisición de participaciones en entidades (sustituye a la establecida en el artículo 20.2.c) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones).

– Artículo 22 ter: Reducción por la adquisición de la vivienda habitual del causante (sustituye a la establecida en el artículo 20.2.c) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones).

– Artículo 23: Reducción por la adquisición de bienes de integrantes del patrimonio Histórico o Cultural (sustituye a la establecida en el artículo 20.2.c) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones).

– Artículo 24: Reducción por sobreimposición decenal (sustituye a la establecida en el artículo 20.3 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones).

3\. Las reducciones establecidas en los artículos citados a continuación tienen la consideración de reducciones propias de la Comunidad Autónoma de Canarias:

– Artículo 20 ter: Reducción por edad.

– Artículo 23 bis: Reducción por la adquisición de bienes del patrimonio Natural.

4\. No puede aplicarse en ningún caso sobre un mismo bien, o sobre la misma porción de un bien, más de una de las reducciones que se establecen en la presente Sección, ni pueden añadirse a la reducción que se aplique otros beneficios fiscales establecidos precisamente en consideración a la naturaleza del bien bonificado. Lo anterior ha de entenderse sin perjuicio de las compatibilidades entre reducciones que expresamente se establecen en los artículos siguientes.

5\. No obstante lo anterior, siempre serán de aplicación las reducciones establecidas en la normativa estatal reguladora del Impuesto cuando las mismas determinen unas condiciones más favorables para el obligado tributario.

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

```catala-metadata
declaration scope IsdCanariasAssetChoice:
  input regional_asset_reduction content money
  input state_asset_reduction content money
  input state_preferred_on_tie content boolean
  input other_nature_benefit_claimed content boolean
  output selected_asset_reduction content money

declaration scope IsdCanariasInheritanceBase:
  input taxable_base content money
  input relationship_reduction content money
  input selected_personal_reduction content money
  input life_insurance_reduction content money
  input selected_asset_reductions content money
  input successive_transfer_reductions content money
  input other_compatible_reductions content money
  output reduced_taxable_base content money
```

```catala
scope IsdCanariasAssetChoice:
  assertion regional_asset_reduction >= $0 and state_asset_reduction >= $0

  label single_benefit
  definition selected_asset_reduction equals
    if state_asset_reduction > regional_asset_reduction or
       (state_asset_reduction = regional_asset_reduction and state_preferred_on_tie)
    then state_asset_reduction else regional_asset_reduction

  exception single_benefit
  definition selected_asset_reduction
  under condition other_nature_benefit_claimed
  consequence equals $0

scope IsdCanariasInheritanceBase:
  assertion relationship_reduction >= $0 and selected_personal_reduction >= $0
  assertion life_insurance_reduction >= $0 and selected_asset_reductions >= $0
  assertion successive_transfer_reductions >= $0 and other_compatible_reductions >= $0

  definition reduced_taxable_base equals
    money of (Decimal.max of 0.0,
      ((decimal of taxable_base) - (decimal of relationship_reduction)
       - (decimal of selected_personal_reduction) - (decimal of life_insurance_reduction)
       - (decimal of selected_asset_reductions) - (decimal of successive_transfer_reductions)
       - (decimal of other_compatible_reductions)))
```
