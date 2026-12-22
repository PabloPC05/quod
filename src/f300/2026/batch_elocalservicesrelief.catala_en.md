> Module Batch_elocalservicesrelief

# F300-219

`sources/lis_27_2014/2026/BOE-A-2014-12328.md:1792-1799`

###### Artículo 34. Bonificación por prestación de servicios públicos locales.

Tendrá una bonificación del 99 por ciento la parte de cuota íntegra que corresponda a las rentas derivadas de la prestación de cualquiera de los servicios comprendidos en el apartado 2 del artículo 25 o en el apartado 1.a), b) y c) del artículo 36 de la Ley 7/1985, de 2 de abril, Reguladora de las Bases del Régimen Local, de competencias de las entidades locales territoriales, municipales y provinciales, excepto cuando se exploten por el sistema de empresa mixta o de capital íntegramente privado.

La bonificación también se aplicará cuando los servicios referidos en el párrafo anterior se presten por entidades íntegramente dependientes del Estado o de las comunidades autónomas.

### CAPÍTULO IV. Deducciones para incentivar la realización de determinadas actividades

```catala-metadata
declaration scope BatchELocalServicesRelief:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchELocalServicesRelief:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.99000000)) else $0
```
