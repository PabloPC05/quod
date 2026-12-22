> Module Raw_household

# R20-04

###### Artículo 15. Ajuar doméstico.

El ajuar doméstico formará parte de la masa hereditaria y se valorará en el tres por ciento del importe del caudal relicto del causante, salvo que los interesados asignen a este ajuar un valor superior o prueben fehacientemente su inexistencia o que su valor es inferior al que resulte de la aplicación del referido porcentaje.

    > <small>Se modifica por la disposición adicional 3 de la Ley 19/1991, de 6 de junio. [Ref. BOE-A-1991-14392](https://www.boe.es/buscar/doc.php?id=BOE-A-1991-14392)</small>

#### Sección 3.ª Normas especiales para transmisiones lucrativas «inter vivos»

```catala-metadata
declaration scope RawHousehold:
  input estate_value content money
  input assigned_value content money
  input absence_proof content boolean
  input valuation_proof content boolean
  input appraisal content money
  output presumed_value content money
  output household_value content money
  output needs_review content boolean

```

```catala
scope RawHousehold:
  definition presumed_value equals $1.00 * ((decimal of estate_value) * 0.03000000)
  definition needs_review equals (absence_proof and valuation_proof and appraisal > $0) or (assigned_value > presumed_value and (absence_proof or (valuation_proof and appraisal < presumed_value)))
  label ordinary_household_value
  definition household_value equals Money.max of (assigned_value, presumed_value)
  exception ordinary_household_value
  definition household_value under condition needs_review or absence_proof or (valuation_proof and appraisal < presumed_value)
  consequence equals if needs_review or absence_proof then $0 else appraisal
```
