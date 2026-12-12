> Using Bizkaia_social_security_reductions

# Tests de frontera — `Bizkaia_social_security_reductions` (W2-BI-13: arts. 70, 71 y 72 de la Norma Foral 13/2013 de Bizkaia)

Cubre los límites del art. 71.1 —5.000 euros de la letra a), 8.000 de la letra b), 4.000 de la
letra c) y 10.000 del límite conjunto de la letra d), con la «preferencia para las realizadas a
sistemas de empleo» del art. 71.1.d) y el orden del art. 71.4—, los excesos de ejercicios anteriores
del art. 71.3, el límite propio de 2.400 euros de las aportaciones a los sistemas del cónyuge o
pareja de hecho del art. 70.3 y los dos límites del art. 72.1 —8.000 euros por persona aportante y
24.250 euros de la propia persona con discapacidad y del conjunto a su favor—.

Cada umbral `u` se prueba en `u - $0.01`, `u` y `u + $0.01`, y el suelo en `$0` y `$0.01`. Los tres
primeros límites se aíslan dejando a cero las demás entradas, de modo que la frontera que se mide es
solo la del precepto. El límite conjunto de 10.000 euros se mide con contribuciones empresariales y
aportaciones de autónomos, que son los dos sistemas de empleo que lo consumen en primer lugar
(art. 71.4). Los importes esperados se calculan con el texto del BOE, sumando mínimos y remanentes,
no desde el código del módulo.

La clase de entrada `negative_money` se cubre con importes negativos en cuatro entradas distintas:
un importe negativo no es un supuesto del texto y se acota en `$0` antes de aplicar el límite
(ADR 003 §4.1).

## Casos

```catala
#[test]
declaration scope Test_BI13_Todo_Cero:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Todo_Cero:
  # Todo a $0: no hay reducción de ningún sistema (el suelo es $0).
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Aportaciones_Propias_Un_Centimo:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Aportaciones_Propias_Un_Centimo:
  # Art. 71.1.a): $0.01 de aportaciones propias se reducen íntegras.
  definition result.individual_contributions equals $0.01
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.01
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Aportaciones_Propias_Bajo_El_Limite:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Aportaciones_Propias_Bajo_El_Limite:
  # Art. 71.1.a): 4.999,99 < 5.000, se reducen íntegras.
  definition result.individual_contributions equals $4,999.99
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $4,999.99
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Aportaciones_Propias_En_El_Limite:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Aportaciones_Propias_En_El_Limite:
  # Art. 71.1.a): 5.000,00 es el límite y se reduce íntegro.
  definition result.individual_contributions equals $5,000.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $5,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Aportaciones_Propias_Sobre_El_Limite:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Aportaciones_Propias_Sobre_El_Limite:
  # Art. 71.1.a): 5.000,01 se cortan en 5.000,00.
  definition result.individual_contributions equals $5,000.01
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $5,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Contribuciones_Empresariales_Bajo_El_Limite:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Contribuciones_Empresariales_Bajo_El_Limite:
  # Art. 71.1.b): 7.999,99 se reducen íntegras.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $7,999.99
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $7,999.99
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Contribuciones_Empresariales_En_El_Limite:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Contribuciones_Empresariales_En_El_Limite:
  # Art. 71.1.b): 8.000,00 es el límite y se reduce íntegro.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $8,000.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $8,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Contribuciones_Empresariales_Sobre_El_Limite:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Contribuciones_Empresariales_Sobre_El_Limite:
  # Art. 71.1.b): 8.000,01 se cortan en 8.000,00.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $8,000.01
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $8,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Autonomos_Sistemas_De_Empleo_Bajo_El_Limite:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Autonomos_Sistemas_De_Empleo_Bajo_El_Limite:
  # Art. 71.1.c): 3.999,99 se reducen íntegras.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $3,999.99
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $3,999.99
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Autonomos_Sistemas_De_Empleo_En_El_Limite:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Autonomos_Sistemas_De_Empleo_En_El_Limite:
  # Art. 71.1.c): 4.000,00 es el límite y se reduce íntegro.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $4,000.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $4,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Autonomos_Sistemas_De_Empleo_Sobre_El_Limite:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Autonomos_Sistemas_De_Empleo_Sobre_El_Limite:
  # Art. 71.1.c): 4.000,01 se cortan en 4.000,00.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $4,000.01
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $4,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Limite_Conjunto_Bajo_El_Tope:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Limite_Conjunto_Bajo_El_Tope:
  # Art. 71.1.d): 8.000 + 1.999,99 = 9.999,99, por debajo del tope conjunto.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $8,000.00
  definition result.self_employed_employment_system_contributions equals $1,999.99
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $9,999.99
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Limite_Conjunto_En_El_Tope:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Limite_Conjunto_En_El_Tope:
  # Art. 71.1.d): 8.000 + 2.000 = 10.000,00, justo en el tope conjunto.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $8,000.00
  definition result.self_employed_employment_system_contributions equals $2,000.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $10,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Limite_Conjunto_Sobre_El_Tope:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Limite_Conjunto_Sobre_El_Tope:
  # Art. 71.1.d): 8.000 + 2.000,01 = 10.000,01 se cortan en 10.000,00.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $8,000.00
  definition result.self_employed_employment_system_contributions equals $2,000.01
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $10,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Preferencia_Sistemas_De_Empleo:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Preferencia_Sistemas_De_Empleo:
  # Art. 71.1.d) y 71.4: los 8.000 de contribuciones empresariales dejan 2.000 de remanente y la letra a) reduce solo 2.000 de sus 5.000.
  definition result.individual_contributions equals $5,000.00
  definition result.employer_contributions equals $8,000.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $10,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Letra_a_Dentro_Del_Remanente_Conjunto:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Letra_a_Dentro_Del_Remanente_Conjunto:
  # Art. 71.4: 6.000 de contribuciones empresariales dejan 4.000 de remanente y la letra a) reduce 4.000 de sus 5.000.
  definition result.individual_contributions equals $5,000.00
  definition result.employer_contributions equals $6,000.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $10,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Exceso_De_Ejercicios_Anteriores_Solo:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Exceso_De_Ejercicios_Anteriores_Solo:
  # Art. 71.3: el exceso pendiente de 3.000 se reduce en el remanente del límite conjunto.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $3,000.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $3,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Exceso_Que_Cabe_En_El_Remanente:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Exceso_Que_Cabe_En_El_Remanente:
  # Art. 71.3: 4.000 de contribuciones dejan 6.000 de remanente y el exceso de 6.000 cabe entero.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $4,000.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $6,000.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $10,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Exceso_Que_Excede_El_Remanente:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Exceso_Que_Excede_El_Remanente:
  # Art. 71.3: el exceso de 6.000,01 se corta en el remanente de 6.000.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $4,000.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $6,000.01
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $10,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Exceso_Sin_Remanente:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Exceso_Sin_Remanente:
  # Art. 71.3: con el límite conjunto agotado por 8.000 + 4.000, el exceso de 1.000 no reduce.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $8,000.00
  definition result.self_employed_employment_system_contributions equals $4,000.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $1,000.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $10,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Aportaciones_Conyuge_Bajo_El_Limite:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Aportaciones_Conyuge_Bajo_El_Limite:
  # Art. 70.3: 2.399,99 se reducen íntegras.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $2,399.99
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $2,399.99
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Aportaciones_Conyuge_En_El_Limite:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Aportaciones_Conyuge_En_El_Limite:
  # Art. 70.3: 2.400,00 es el límite y se reduce íntegro.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $2,400.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $2,400.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Aportaciones_Conyuge_Sobre_El_Limite:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Aportaciones_Conyuge_Sobre_El_Limite:
  # Art. 70.3: 2.400,01 se cortan en 2.400,00.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $2,400.01
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $2,400.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Limite_Propio_Del_Conyuge:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Limite_Propio_Del_Conyuge:
  # Art. 70.3: el límite de 2.400 es independiente del art. 71; con 5.000 de la letra a) la reducción es 7.400,00.
  definition result.individual_contributions equals $5,000.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $2,400.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $7,400.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Discapacidad_Propias_Bajo_El_Limite:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Discapacidad_Propias_Bajo_El_Limite:
  # Art. 72.1.b): 24.249,99 se reducen íntegras.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $24,249.99
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $24,249.99
```

```catala
#[test]
declaration scope Test_BI13_Discapacidad_Propias_En_El_Limite:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Discapacidad_Propias_En_El_Limite:
  # Art. 72.1.b): 24.250,00 es el límite y se reduce íntegro.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $24,250.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $24,250.00
```

```catala
#[test]
declaration scope Test_BI13_Discapacidad_Propias_Sobre_El_Limite:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Discapacidad_Propias_Sobre_El_Limite:
  # Art. 72.1.b): 24.250,01 se cortan en 24.250,00.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $24,250.01
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $24,250.00
```

```catala
#[test]
declaration scope Test_BI13_Discapacidad_Terceros_Bajo_El_Limite:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Discapacidad_Terceros_Bajo_El_Limite:
  # Art. 72.1.a): 7.999,99 por persona aportante se reducen íntegras.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $7,999.99
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $7,999.99
```

```catala
#[test]
declaration scope Test_BI13_Discapacidad_Terceros_En_El_Limite:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Discapacidad_Terceros_En_El_Limite:
  # Art. 72.1.a): 8.000,00 es el límite por aportante y se reduce íntegro.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $8,000.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $8,000.00
```

```catala
#[test]
declaration scope Test_BI13_Discapacidad_Terceros_Sobre_El_Limite:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Discapacidad_Terceros_Sobre_El_Limite:
  # Art. 72.1.a): 8.000,01 se cortan en 8.000,00.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $8,000.01
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $8,000.00
```

```catala
#[test]
declaration scope Test_BI13_Discapacidad_Conjunto_Agotado_Por_La_Propia_Persona:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Discapacidad_Conjunto_Agotado_Por_La_Propia_Persona:
  # Art. 72.1, párrafo segundo: si la propia persona con discapacidad agota los 24.250, los aportantes no reducen nada.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $8,000.00
  definition result.disability_system_own_contributions equals $24,250.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $24,250.00
```

```catala
#[test]
declaration scope Test_BI13_Discapacidad_Conjunto_Compartido:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Discapacidad_Conjunto_Compartido:
  # Art. 72.1, párrafo final: 20.000 propios dejan 4.250 de remanente y los aportantes reducen solo 4.250 de sus 8.000.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $8,000.00
  definition result.disability_system_own_contributions equals $20,000.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $24,250.00
```

```catala
#[test]
declaration scope Test_BI13_Discapacidad_Conjunto_Sin_Remanente:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Discapacidad_Conjunto_Sin_Remanente:
  # Art. 72.1: 20.000 propios y 4.000 de aportantes caben enteros en los 24.250 conjuntos.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $4,000.00
  definition result.disability_system_own_contributions equals $20,000.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $24,000.00
```

```catala
#[test]
declaration scope Test_BI13_Discapacidad_Independiente_Del_Art_71:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Discapacidad_Independiente_Del_Art_71:
  # Arts. 70 a 72: la reducción por discapacidad es una salida propia y no consume el límite conjunto del art. 71.1.d).
  definition result.individual_contributions equals $5,000.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $8,000.00
  definition result.disability_system_own_contributions equals $24,250.00
  assertion result.social_security_reduction = $5,000.00
  assertion result.disabled_person_reduction = $24,250.00
```

```catala
#[test]
declaration scope Test_BI13_Aportaciones_Propias_Negativas:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Aportaciones_Propias_Negativas:
  # Clase de entrada negative_money: un importe negativo no genera reducción (ADR 003 §4.1).
  definition result.individual_contributions equals -$1,000.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Contribuciones_Empresariales_Negativas:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Contribuciones_Empresariales_Negativas:
  # Clase de entrada negative_money en la letra b): se acota a $0 antes de aplicar el límite.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals -$2,500.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Aportaciones_De_Terceros_Negativas:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Aportaciones_De_Terceros_Negativas:
  # Clase de entrada negative_money en el art. 72.1.a): un importe negativo de los aportantes no reduce.
  definition result.individual_contributions equals $0.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals -$500.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Exceso_Negativo:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Exceso_Negativo:
  # Clase de entrada negative_money en el art. 71.3: un exceso negativo no reduce.
  definition result.individual_contributions equals $1,000.00
  definition result.employer_contributions equals $0.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals -$2,000.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $1,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_BI13_Aportaciones_Negativas_Con_Otras_Positivas:
  output result scope Bizkaia_social_security_reductions.BizkaiaSocialSecurityReduction

scope Test_BI13_Aportaciones_Negativas_Con_Otras_Positivas:
  # Un importe negativo de la letra a) no recorta la reducción de los sistemas de empleo.
  definition result.individual_contributions equals -$1,200.00
  definition result.employer_contributions equals $3,000.00
  definition result.self_employed_employment_system_contributions equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.prior_years_excess equals $0.00
  definition result.disability_system_contributions_by_third_parties equals $0.00
  definition result.disability_system_own_contributions equals $0.00
  assertion result.social_security_reduction = $3,000.00
  assertion result.disabled_person_reduction = $0.00
```
