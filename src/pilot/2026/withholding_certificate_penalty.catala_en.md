> Module Withholding_certificate_penalty

# WithholdingCertificatePenalty

## LGT_58_2003 (BOE-A-2003-23186)

###### Artículo 206. Infracción por incumplir la obligación de entregar el certificado de retenciones o ingresos a cuenta.

1\. Constituye infracción tributaria el incumplimiento de la obligación de entregar el certificado de retenciones o ingresos a cuenta practicados a los obligados tributarios perceptores de las rentas sujetas a retención o ingreso a cuenta.

La infracción prevista en este artículo será leve.

2\. La sanción consistirá en multa pecuniaria fija de 150 euros.

## Alcance técnico

Perceptor de rentas. subject_income acredita renta sujeta a retención o ingreso a cuenta. Indicadores de retención o ingreso a cuenta practicados. certificate_not_delivered indica falta de entrega del certificado. Determinar infracción, calificación leve e importe nominal de multa, sin reducciones. Si no procede, devolver falso en ambos indicadores y multa cero. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno.

```catala-metadata
declaration scope WithholdingCertificatePenalty:
  input subject_income content boolean
  input withholding_practised content boolean
  input payment_on_account_practised content boolean
  input certificate_not_delivered content boolean
  output infringement content boolean
  output minor_offence content boolean
  output fine content money
```

```catala
scope WithholdingCertificatePenalty:
  definition infringement equals subject_income and (withholding_practised or payment_on_account_practised) and certificate_not_delivered
  definition minor_offence equals infringement
  definition fine equals if infringement then $150.00 else $0.00
```
