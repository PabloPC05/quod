> Using Isd_asturias_tariff
> Using Isd_state_tariff_and_tax
> Using Fiscal_math

# W8-AS-10 · ISD 2026 · Principado de Asturias · Tres tarifas y coeficiente sucesorio

Oracle independiente. BOE-A-2015-945, 21, 22. ADR 083 §§1, 2 y 4.

Se contrastan las tres tablas completas, sus cuotas iniciales y el tipo de cada tramo. La ampliación decenal solo entra en la donación especial y el coeficiente autonómico solo en la sucesión del grupo I.

## Artículo 21.1 · sucesión general del grupo III

En cada inicio de tramo, un céntimo a cada lado varía la cuota en menos de medio céntimo. La prueba interior añade 100 € para distinguir el tipo marginal.

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral0At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral0At_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.regional_scale_brackets = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 7.65% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $8,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 8.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $16,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 9.35% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $24,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 10.20% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $32,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 11.05% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $40,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 11.90% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $48,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 12.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $56,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 13.60% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $64,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 14.45% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $72,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 15.30% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $80,000.00 -- bracket_width: Present content $40,000.00 -- applicable_rate: 16.15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $120,000.00 -- bracket_width: Present content $40,000.00 -- applicable_rate: 18.70% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $160,000.00 -- bracket_width: Present content $80,000.00 -- applicable_rate: 21.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $240,000.00 -- bracket_width: Present content $160,000.00 -- applicable_rate: 25.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $400,000.00 -- bracket_width: Present content $400,000.00 -- applicable_rate: 31.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $800,000.00 -- bracket_width: Absent -- applicable_rate: 36.50% }
  ]
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral0Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral0Above_Oracle:
  definition result.reduced_taxable_base equals $0.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral0Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral0Inside_Oracle:
  definition result.reduced_taxable_base equals $100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $100.00
  assertion result.gross_tax = $7.65
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral8000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral8000Below_Oracle:
  definition result.reduced_taxable_base equals $7,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $7,999.99
  assertion result.gross_tax = $612.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral8000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral8000At_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $8,000.00
  assertion result.gross_tax = $612.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral8000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral8000Above_Oracle:
  definition result.reduced_taxable_base equals $8,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $8,000.01
  assertion result.gross_tax = $612.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral8000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral8000Inside_Oracle:
  definition result.reduced_taxable_base equals $8,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $8,100.00
  assertion result.gross_tax = $620.50
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral16000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral16000Below_Oracle:
  definition result.reduced_taxable_base equals $15,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $15,999.99
  assertion result.gross_tax = $1,292.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral16000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral16000At_Oracle:
  definition result.reduced_taxable_base equals $16,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $16,000.00
  assertion result.gross_tax = $1,292.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral16000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral16000Above_Oracle:
  definition result.reduced_taxable_base equals $16,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $16,000.01
  assertion result.gross_tax = $1,292.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral16000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral16000Inside_Oracle:
  definition result.reduced_taxable_base equals $16,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $16,100.00
  assertion result.gross_tax = $1,301.35
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral24000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral24000Below_Oracle:
  definition result.reduced_taxable_base equals $23,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $23,999.99
  assertion result.gross_tax = $2,040.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral24000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral24000At_Oracle:
  definition result.reduced_taxable_base equals $24,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $24,000.00
  assertion result.gross_tax = $2,040.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral24000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral24000Above_Oracle:
  definition result.reduced_taxable_base equals $24,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $24,000.01
  assertion result.gross_tax = $2,040.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral24000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral24000Inside_Oracle:
  definition result.reduced_taxable_base equals $24,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $24,100.00
  assertion result.gross_tax = $2,050.20
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral32000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral32000Below_Oracle:
  definition result.reduced_taxable_base equals $31,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $31,999.99
  assertion result.gross_tax = $2,856.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral32000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral32000At_Oracle:
  definition result.reduced_taxable_base equals $32,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $32,000.00
  assertion result.gross_tax = $2,856.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral32000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral32000Above_Oracle:
  definition result.reduced_taxable_base equals $32,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $32,000.01
  assertion result.gross_tax = $2,856.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral32000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral32000Inside_Oracle:
  definition result.reduced_taxable_base equals $32,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $32,100.00
  assertion result.gross_tax = $2,867.05
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral40000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral40000Below_Oracle:
  definition result.reduced_taxable_base equals $39,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $39,999.99
  assertion result.gross_tax = $3,740.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral40000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral40000At_Oracle:
  definition result.reduced_taxable_base equals $40,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $40,000.00
  assertion result.gross_tax = $3,740.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral40000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral40000Above_Oracle:
  definition result.reduced_taxable_base equals $40,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $40,000.01
  assertion result.gross_tax = $3,740.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral40000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral40000Inside_Oracle:
  definition result.reduced_taxable_base equals $40,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $40,100.00
  assertion result.gross_tax = $3,751.90
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral48000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral48000Below_Oracle:
  definition result.reduced_taxable_base equals $47,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $47,999.99
  assertion result.gross_tax = $4,692.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral48000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral48000At_Oracle:
  definition result.reduced_taxable_base equals $48,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $48,000.00
  assertion result.gross_tax = $4,692.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral48000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral48000Above_Oracle:
  definition result.reduced_taxable_base equals $48,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $48,000.01
  assertion result.gross_tax = $4,692.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral48000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral48000Inside_Oracle:
  definition result.reduced_taxable_base equals $48,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $48,100.00
  assertion result.gross_tax = $4,704.75
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral56000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral56000Below_Oracle:
  definition result.reduced_taxable_base equals $55,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $55,999.99
  assertion result.gross_tax = $5,712.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral56000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral56000At_Oracle:
  definition result.reduced_taxable_base equals $56,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $56,000.00
  assertion result.gross_tax = $5,712.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral56000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral56000Above_Oracle:
  definition result.reduced_taxable_base equals $56,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $56,000.01
  assertion result.gross_tax = $5,712.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral56000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral56000Inside_Oracle:
  definition result.reduced_taxable_base equals $56,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $56,100.00
  assertion result.gross_tax = $5,725.60
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral64000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral64000Below_Oracle:
  definition result.reduced_taxable_base equals $63,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $63,999.99
  assertion result.gross_tax = $6,800.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral64000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral64000At_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $64,000.00
  assertion result.gross_tax = $6,800.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral64000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral64000Above_Oracle:
  definition result.reduced_taxable_base equals $64,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $64,000.01
  assertion result.gross_tax = $6,800.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral64000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral64000Inside_Oracle:
  definition result.reduced_taxable_base equals $64,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $64,100.00
  assertion result.gross_tax = $6,814.45
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral72000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral72000Below_Oracle:
  definition result.reduced_taxable_base equals $71,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $71,999.99
  assertion result.gross_tax = $7,956.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral72000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral72000At_Oracle:
  definition result.reduced_taxable_base equals $72,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $72,000.00
  assertion result.gross_tax = $7,956.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral72000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral72000Above_Oracle:
  definition result.reduced_taxable_base equals $72,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $72,000.01
  assertion result.gross_tax = $7,956.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral72000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral72000Inside_Oracle:
  definition result.reduced_taxable_base equals $72,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $72,100.00
  assertion result.gross_tax = $7,971.30
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral80000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral80000Below_Oracle:
  definition result.reduced_taxable_base equals $79,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $79,999.99
  assertion result.gross_tax = $9,180.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral80000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral80000At_Oracle:
  definition result.reduced_taxable_base equals $80,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $80,000.00
  assertion result.gross_tax = $9,180.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral80000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral80000Above_Oracle:
  definition result.reduced_taxable_base equals $80,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $80,000.01
  assertion result.gross_tax = $9,180.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral80000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral80000Inside_Oracle:
  definition result.reduced_taxable_base equals $80,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $80,100.00
  assertion result.gross_tax = $9,196.15
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral120000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral120000Below_Oracle:
  definition result.reduced_taxable_base equals $119,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $119,999.99
  assertion result.gross_tax = $15,640.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral120000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral120000At_Oracle:
  definition result.reduced_taxable_base equals $120,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $120,000.00
  assertion result.gross_tax = $15,640.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral120000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral120000Above_Oracle:
  definition result.reduced_taxable_base equals $120,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $120,000.01
  assertion result.gross_tax = $15,640.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral120000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral120000Inside_Oracle:
  definition result.reduced_taxable_base equals $120,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $120,100.00
  assertion result.gross_tax = $15,658.70
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral160000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral160000Below_Oracle:
  definition result.reduced_taxable_base equals $159,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $159,999.99
  assertion result.gross_tax = $23,120.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral160000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral160000At_Oracle:
  definition result.reduced_taxable_base equals $160,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $160,000.00
  assertion result.gross_tax = $23,120.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral160000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral160000Above_Oracle:
  definition result.reduced_taxable_base equals $160,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $160,000.01
  assertion result.gross_tax = $23,120.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral160000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral160000Inside_Oracle:
  definition result.reduced_taxable_base equals $160,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $160,100.00
  assertion result.gross_tax = $23,141.25
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral240000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral240000Below_Oracle:
  definition result.reduced_taxable_base equals $239,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $239,999.99
  assertion result.gross_tax = $40,120.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral240000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral240000At_Oracle:
  definition result.reduced_taxable_base equals $240,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $240,000.00
  assertion result.gross_tax = $40,120.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral240000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral240000Above_Oracle:
  definition result.reduced_taxable_base equals $240,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $240,000.01
  assertion result.gross_tax = $40,120.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral240000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral240000Inside_Oracle:
  definition result.reduced_taxable_base equals $240,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $240,100.00
  assertion result.gross_tax = $40,145.50
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral400000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral400000Below_Oracle:
  definition result.reduced_taxable_base equals $399,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $399,999.99
  assertion result.gross_tax = $80,920.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral400000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral400000At_Oracle:
  definition result.reduced_taxable_base equals $400,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $400,000.00
  assertion result.gross_tax = $80,920.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral400000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral400000Above_Oracle:
  definition result.reduced_taxable_base equals $400,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $400,000.01
  assertion result.gross_tax = $80,920.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral400000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral400000Inside_Oracle:
  definition result.reduced_taxable_base equals $400,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $400,100.00
  assertion result.gross_tax = $80,951.25
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral800000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral800000Below_Oracle:
  definition result.reduced_taxable_base equals $799,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $799,999.99
  assertion result.gross_tax = $205,920.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral800000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral800000At_Oracle:
  definition result.reduced_taxable_base equals $800,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $800,000.00
  assertion result.gross_tax = $205,920.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral800000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral800000Above_Oracle:
  definition result.reduced_taxable_base equals $800,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $800,000.01
  assertion result.gross_tax = $205,920.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGeneral800000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGeneral800000Inside_Oracle:
  definition result.reduced_taxable_base equals $800,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $800,100.00
  assertion result.gross_tax = $205,956.50
```

## Artículo 21.2 · sucesión de los grupos I y II

En cada inicio de tramo, un céntimo a cada lado varía la cuota en menos de medio céntimo. La prueba interior añade 100 € para distinguir el tipo marginal.

```catala
#[test]
declaration scope Test_W8AS10_EstateSpecial0At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateSpecial0At_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.regional_scale_brackets = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $56,000.00 -- applicable_rate: 21.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $56,000.00 -- bracket_width: Present content $160,000.00 -- applicable_rate: 25.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $216,000.00 -- bracket_width: Present content $400,000.00 -- applicable_rate: 31.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $616,000.00 -- bracket_width: Absent -- applicable_rate: 36.50% }
  ]
```

```catala
#[test]
declaration scope Test_W8AS10_EstateSpecial0Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateSpecial0Above_Oracle:
  definition result.reduced_taxable_base equals $0.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateSpecial0Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateSpecial0Inside_Oracle:
  definition result.reduced_taxable_base equals $100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $100.00
  assertion result.gross_tax = $21.25
```

```catala
#[test]
declaration scope Test_W8AS10_EstateSpecial56000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateSpecial56000Below_Oracle:
  definition result.reduced_taxable_base equals $55,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $55,999.99
  assertion result.gross_tax = $11,900.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateSpecial56000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateSpecial56000At_Oracle:
  definition result.reduced_taxable_base equals $56,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $56,000.00
  assertion result.gross_tax = $11,900.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateSpecial56000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateSpecial56000Above_Oracle:
  definition result.reduced_taxable_base equals $56,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $56,000.01
  assertion result.gross_tax = $11,900.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateSpecial56000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateSpecial56000Inside_Oracle:
  definition result.reduced_taxable_base equals $56,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $56,100.00
  assertion result.gross_tax = $11,925.50
```

```catala
#[test]
declaration scope Test_W8AS10_EstateSpecial216000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateSpecial216000Below_Oracle:
  definition result.reduced_taxable_base equals $215,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $215,999.99
  assertion result.gross_tax = $52,700.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateSpecial216000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateSpecial216000At_Oracle:
  definition result.reduced_taxable_base equals $216,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $216,000.00
  assertion result.gross_tax = $52,700.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateSpecial216000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateSpecial216000Above_Oracle:
  definition result.reduced_taxable_base equals $216,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $216,000.01
  assertion result.gross_tax = $52,700.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateSpecial216000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateSpecial216000Inside_Oracle:
  definition result.reduced_taxable_base equals $216,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $216,100.00
  assertion result.gross_tax = $52,731.25
```

```catala
#[test]
declaration scope Test_W8AS10_EstateSpecial616000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateSpecial616000Below_Oracle:
  definition result.reduced_taxable_base equals $615,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $615,999.99
  assertion result.gross_tax = $177,700.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateSpecial616000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateSpecial616000At_Oracle:
  definition result.reduced_taxable_base equals $616,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $616,000.00
  assertion result.gross_tax = $177,700.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateSpecial616000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateSpecial616000Above_Oracle:
  definition result.reduced_taxable_base equals $616,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $616,000.01
  assertion result.gross_tax = $177,700.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateSpecial616000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateSpecial616000Inside_Oracle:
  definition result.reduced_taxable_base equals $616,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $616,100.00
  assertion result.gross_tax = $177,736.50
```

```catala
#[test]
declaration scope Test_W8AS10_EstateChild_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateChild_Oracle:
  definition result.reduced_taxable_base equals $56,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupI
  assertion result.theoretical_taxable_base = $56,000.00
  assertion result.gross_tax = $11,900.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateGroupIV_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateGroupIV_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  assertion result.theoretical_taxable_base = $8,000.00
  assertion result.gross_tax = $612.00
```

El llamador entrega las bases acumulables ya depuradas por pareja. Para el devengo de 30 de junio de 2026 se separan el aniversario y sus vecinos.

```catala
#[test]
declaration scope Test_W8AS10_FourYearsOutside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_FourYearsOutside_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals if |2022-06-29| >= |2022-06-30| then $8,000.00 else $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $8,000.00
  assertion result.gross_tax = $612.00
```

```catala
#[test]
declaration scope Test_W8AS10_FourYearsAt_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_FourYearsAt_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals if |2022-06-30| >= |2022-06-30| then $8,000.00 else $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $16,000.00
  assertion result.gross_tax = $1,292.00
```

```catala
#[test]
declaration scope Test_W8AS10_FourYearsInside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_FourYearsInside_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals if |2022-07-01| >= |2022-06-30| then $8,000.00 else $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $16,000.00
  assertion result.gross_tax = $1,292.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateAccumulated_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope Test_W8AS10_EstateAccumulated_Oracle:
  definition result.reduced_taxable_base equals $56,000.00
  definition result.accumulated_previous_taxable_bases equals $160,000.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $216,000.00
  assertion result.gross_tax = $52,700.00
```

## Artículo 22 · patrimonio previo y cuota actual de la sucesión

```catala
#[test]
declaration scope Test_W8AS10_Wealth0_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope Test_W8AS10_Wealth0_Oracle:
  definition result.reduced_taxable_base equals $56,000.00
  definition result.theoretical_taxable_base equals $56,000.00
  definition result.gross_tax equals $11,900.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.state_coefficient equals 1.0
  definition result.state_excess_reduction equals $0.00
  assertion result.multiplier_coefficient = 0.0
  assertion result.current_tax_exact = 0.0
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W8AS10_Wealth402678_1_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope Test_W8AS10_Wealth402678_1_Oracle:
  definition result.reduced_taxable_base equals $56,000.00
  definition result.theoretical_taxable_base equals $56,000.00
  definition result.gross_tax equals $11,900.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $402,678.10
  definition result.state_coefficient equals 1.0
  definition result.state_excess_reduction equals $0.00
  assertion result.multiplier_coefficient = 0.0
  assertion result.current_tax_exact = 0.0
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W8AS10_Wealth402678_11_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope Test_W8AS10_Wealth402678_11_Oracle:
  definition result.reduced_taxable_base equals $56,000.00
  definition result.theoretical_taxable_base equals $56,000.00
  definition result.gross_tax equals $11,900.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $402,678.11
  definition result.state_coefficient equals 1.0
  definition result.state_excess_reduction equals $0.00
  assertion result.multiplier_coefficient = 0.0
  assertion result.current_tax_exact = 0.0
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W8AS10_Wealth402678_12_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope Test_W8AS10_Wealth402678_12_Oracle:
  definition result.reduced_taxable_base equals $56,000.00
  definition result.theoretical_taxable_base equals $56,000.00
  definition result.gross_tax equals $11,900.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $402,678.12
  definition result.state_coefficient equals 1.0
  definition result.state_excess_reduction equals $0.00
  assertion result.multiplier_coefficient = 0.02
  assertion result.current_tax_exact = 238.0
  assertion result.tax_liability = $238.00
```

```catala
#[test]
declaration scope Test_W8AS10_Wealth2007380_42_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope Test_W8AS10_Wealth2007380_42_Oracle:
  definition result.reduced_taxable_base equals $56,000.00
  definition result.theoretical_taxable_base equals $56,000.00
  definition result.gross_tax equals $11,900.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,007,380.42
  definition result.state_coefficient equals 1.0
  definition result.state_excess_reduction equals $0.00
  assertion result.multiplier_coefficient = 0.02
  assertion result.current_tax_exact = 238.0
  assertion result.tax_liability = $238.00
```

```catala
#[test]
declaration scope Test_W8AS10_Wealth2007380_43_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope Test_W8AS10_Wealth2007380_43_Oracle:
  definition result.reduced_taxable_base equals $56,000.00
  definition result.theoretical_taxable_base equals $56,000.00
  definition result.gross_tax equals $11,900.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,007,380.43
  definition result.state_coefficient equals 1.0
  definition result.state_excess_reduction equals $0.00
  assertion result.multiplier_coefficient = 0.02
  assertion result.current_tax_exact = 238.0
  assertion result.tax_liability = $238.00
```

```catala
#[test]
declaration scope Test_W8AS10_Wealth2007380_44_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope Test_W8AS10_Wealth2007380_44_Oracle:
  definition result.reduced_taxable_base equals $56,000.00
  definition result.theoretical_taxable_base equals $56,000.00
  definition result.gross_tax equals $11,900.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,007,380.44
  definition result.state_coefficient equals 1.0
  definition result.state_excess_reduction equals $0.00
  assertion result.multiplier_coefficient = 0.03
  assertion result.current_tax_exact = 357.0
  assertion result.tax_liability = $357.00
```

```catala
#[test]
declaration scope Test_W8AS10_Wealth4020770_97_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope Test_W8AS10_Wealth4020770_97_Oracle:
  definition result.reduced_taxable_base equals $56,000.00
  definition result.theoretical_taxable_base equals $56,000.00
  definition result.gross_tax equals $11,900.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,770.97
  definition result.state_coefficient equals 1.0
  definition result.state_excess_reduction equals $0.00
  assertion result.multiplier_coefficient = 0.03
  assertion result.current_tax_exact = 357.0
  assertion result.tax_liability = $357.00
```

```catala
#[test]
declaration scope Test_W8AS10_Wealth4020770_98_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope Test_W8AS10_Wealth4020770_98_Oracle:
  definition result.reduced_taxable_base equals $56,000.00
  definition result.theoretical_taxable_base equals $56,000.00
  definition result.gross_tax equals $11,900.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,770.98
  definition result.state_coefficient equals 1.0
  definition result.state_excess_reduction equals $0.00
  assertion result.multiplier_coefficient = 0.03
  assertion result.current_tax_exact = 357.0
  assertion result.tax_liability = $357.00
```

```catala
#[test]
declaration scope Test_W8AS10_Wealth4020770_99_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope Test_W8AS10_Wealth4020770_99_Oracle:
  definition result.reduced_taxable_base equals $56,000.00
  definition result.theoretical_taxable_base equals $56,000.00
  definition result.gross_tax equals $11,900.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,770.99
  definition result.state_coefficient equals 1.0
  definition result.state_excess_reduction equals $0.00
  assertion result.multiplier_coefficient = 0.04
  assertion result.current_tax_exact = 476.0
  assertion result.tax_liability = $476.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateProrated_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope Test_W8AS10_EstateProrated_Oracle:
  # 11.900 × 0,03 × 14.000 / 56.000.
  definition result.reduced_taxable_base equals $14,000.00
  definition result.theoretical_taxable_base equals $56,000.00
  definition result.gross_tax equals $11,900.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $3,000,000.00
  definition result.state_coefficient equals 1.0
  definition result.state_excess_reduction equals $0.00
  assertion result.multiplier_coefficient = 0.03
  assertion result.current_tax_exact = 89.25
  assertion result.tax_liability = $89.25
```

```catala
#[test]
declaration scope Test_W8AS10_EstateZeroDivisor_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope Test_W8AS10_EstateZeroDivisor_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.state_coefficient equals 1.0
  definition result.state_excess_reduction equals $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.current_tax_exact = 0.0
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateOnlyPrior_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope Test_W8AS10_EstateOnlyPrior_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $56,000.00
  definition result.gross_tax equals $11,900.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $500,000.00
  definition result.state_coefficient equals 1.0
  definition result.state_excess_reduction equals $0.00
  assertion result.multiplier_coefficient = 0.02
  assertion result.current_tax_exact = 0.0
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W8AS10_EstateStateExcess_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope Test_W8AS10_EstateStateExcess_Oracle:
  # (11.900 × 1,05 − 594,99) / 2. El grupo II conserva el exceso estatal.
  definition result.reduced_taxable_base equals $28,000.00
  definition result.theoretical_taxable_base equals $56,000.00
  definition result.gross_tax equals $11,900.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $402,678.12
  definition result.state_coefficient equals 1.05
  definition result.state_excess_reduction equals $594.99
  assertion result.multiplier_coefficient = 1.05
  assertion result.current_tax_exact = 5950.005
  assertion result.tax_liability = $5,950.01
```

```catala
#[test]
declaration scope Test_W8AS10_EstateStatePrecision_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope Test_W8AS10_EstateStatePrecision_Oracle:
  # 612 × 1,5882 / 4 = 242,9946. Redondear antes del reparto daría 243.
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.gross_tax equals $612.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.state_coefficient equals 1.5882
  definition result.state_excess_reduction equals $0.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.current_tax_exact = 242.9946
  assertion result.tax_liability = $242.99
```

## Artículo 21.1 · donación general del grupo IV

En cada inicio de tramo, un céntimo a cada lado varía la cuota en menos de medio céntimo. La prueba interior añade 100 € para distinguir el tipo marginal.

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral0At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral0At_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.regional_scale_brackets = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 7.65% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $8,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 8.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $16,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 9.35% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $24,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 10.20% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $32,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 11.05% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $40,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 11.90% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $48,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 12.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $56,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 13.60% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $64,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 14.45% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $72,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 15.30% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $80,000.00 -- bracket_width: Present content $40,000.00 -- applicable_rate: 16.15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $120,000.00 -- bracket_width: Present content $40,000.00 -- applicable_rate: 18.70% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $160,000.00 -- bracket_width: Present content $80,000.00 -- applicable_rate: 21.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $240,000.00 -- bracket_width: Present content $160,000.00 -- applicable_rate: 25.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $400,000.00 -- bracket_width: Present content $400,000.00 -- applicable_rate: 31.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $800,000.00 -- bracket_width: Absent -- applicable_rate: 36.50% }
  ]
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral0Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral0Above_Oracle:
  definition result.reduced_taxable_base equals $0.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral0Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral0Inside_Oracle:
  definition result.reduced_taxable_base equals $100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.gross_tax = $7.65
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral8000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral8000Below_Oracle:
  definition result.reduced_taxable_base equals $7,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $7,999.99
  assertion result.gross_tax = $612.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral8000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral8000At_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $8,000.00
  assertion result.gross_tax = $612.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral8000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral8000Above_Oracle:
  definition result.reduced_taxable_base equals $8,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $8,000.01
  assertion result.gross_tax = $612.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral8000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral8000Inside_Oracle:
  definition result.reduced_taxable_base equals $8,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $8,100.00
  assertion result.gross_tax = $620.50
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral16000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral16000Below_Oracle:
  definition result.reduced_taxable_base equals $15,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $15,999.99
  assertion result.gross_tax = $1,292.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral16000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral16000At_Oracle:
  definition result.reduced_taxable_base equals $16,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $16,000.00
  assertion result.gross_tax = $1,292.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral16000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral16000Above_Oracle:
  definition result.reduced_taxable_base equals $16,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $16,000.01
  assertion result.gross_tax = $1,292.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral16000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral16000Inside_Oracle:
  definition result.reduced_taxable_base equals $16,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $16,100.00
  assertion result.gross_tax = $1,301.35
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral24000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral24000Below_Oracle:
  definition result.reduced_taxable_base equals $23,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $23,999.99
  assertion result.gross_tax = $2,040.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral24000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral24000At_Oracle:
  definition result.reduced_taxable_base equals $24,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $24,000.00
  assertion result.gross_tax = $2,040.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral24000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral24000Above_Oracle:
  definition result.reduced_taxable_base equals $24,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $24,000.01
  assertion result.gross_tax = $2,040.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral24000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral24000Inside_Oracle:
  definition result.reduced_taxable_base equals $24,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $24,100.00
  assertion result.gross_tax = $2,050.20
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral32000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral32000Below_Oracle:
  definition result.reduced_taxable_base equals $31,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $31,999.99
  assertion result.gross_tax = $2,856.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral32000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral32000At_Oracle:
  definition result.reduced_taxable_base equals $32,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $32,000.00
  assertion result.gross_tax = $2,856.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral32000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral32000Above_Oracle:
  definition result.reduced_taxable_base equals $32,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $32,000.01
  assertion result.gross_tax = $2,856.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral32000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral32000Inside_Oracle:
  definition result.reduced_taxable_base equals $32,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $32,100.00
  assertion result.gross_tax = $2,867.05
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral40000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral40000Below_Oracle:
  definition result.reduced_taxable_base equals $39,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $39,999.99
  assertion result.gross_tax = $3,740.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral40000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral40000At_Oracle:
  definition result.reduced_taxable_base equals $40,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $40,000.00
  assertion result.gross_tax = $3,740.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral40000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral40000Above_Oracle:
  definition result.reduced_taxable_base equals $40,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $40,000.01
  assertion result.gross_tax = $3,740.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral40000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral40000Inside_Oracle:
  definition result.reduced_taxable_base equals $40,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $40,100.00
  assertion result.gross_tax = $3,751.90
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral48000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral48000Below_Oracle:
  definition result.reduced_taxable_base equals $47,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $47,999.99
  assertion result.gross_tax = $4,692.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral48000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral48000At_Oracle:
  definition result.reduced_taxable_base equals $48,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $48,000.00
  assertion result.gross_tax = $4,692.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral48000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral48000Above_Oracle:
  definition result.reduced_taxable_base equals $48,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $48,000.01
  assertion result.gross_tax = $4,692.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral48000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral48000Inside_Oracle:
  definition result.reduced_taxable_base equals $48,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $48,100.00
  assertion result.gross_tax = $4,704.75
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral56000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral56000Below_Oracle:
  definition result.reduced_taxable_base equals $55,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $55,999.99
  assertion result.gross_tax = $5,712.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral56000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral56000At_Oracle:
  definition result.reduced_taxable_base equals $56,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $56,000.00
  assertion result.gross_tax = $5,712.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral56000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral56000Above_Oracle:
  definition result.reduced_taxable_base equals $56,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $56,000.01
  assertion result.gross_tax = $5,712.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral56000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral56000Inside_Oracle:
  definition result.reduced_taxable_base equals $56,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $56,100.00
  assertion result.gross_tax = $5,725.60
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral64000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral64000Below_Oracle:
  definition result.reduced_taxable_base equals $63,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $63,999.99
  assertion result.gross_tax = $6,800.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral64000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral64000At_Oracle:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $64,000.00
  assertion result.gross_tax = $6,800.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral64000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral64000Above_Oracle:
  definition result.reduced_taxable_base equals $64,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $64,000.01
  assertion result.gross_tax = $6,800.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral64000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral64000Inside_Oracle:
  definition result.reduced_taxable_base equals $64,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $64,100.00
  assertion result.gross_tax = $6,814.45
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral72000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral72000Below_Oracle:
  definition result.reduced_taxable_base equals $71,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $71,999.99
  assertion result.gross_tax = $7,956.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral72000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral72000At_Oracle:
  definition result.reduced_taxable_base equals $72,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $72,000.00
  assertion result.gross_tax = $7,956.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral72000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral72000Above_Oracle:
  definition result.reduced_taxable_base equals $72,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $72,000.01
  assertion result.gross_tax = $7,956.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral72000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral72000Inside_Oracle:
  definition result.reduced_taxable_base equals $72,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $72,100.00
  assertion result.gross_tax = $7,971.30
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral80000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral80000Below_Oracle:
  definition result.reduced_taxable_base equals $79,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $79,999.99
  assertion result.gross_tax = $9,180.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral80000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral80000At_Oracle:
  definition result.reduced_taxable_base equals $80,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $80,000.00
  assertion result.gross_tax = $9,180.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral80000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral80000Above_Oracle:
  definition result.reduced_taxable_base equals $80,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $80,000.01
  assertion result.gross_tax = $9,180.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral80000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral80000Inside_Oracle:
  definition result.reduced_taxable_base equals $80,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $80,100.00
  assertion result.gross_tax = $9,196.15
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral120000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral120000Below_Oracle:
  definition result.reduced_taxable_base equals $119,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $119,999.99
  assertion result.gross_tax = $15,640.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral120000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral120000At_Oracle:
  definition result.reduced_taxable_base equals $120,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $120,000.00
  assertion result.gross_tax = $15,640.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral120000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral120000Above_Oracle:
  definition result.reduced_taxable_base equals $120,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $120,000.01
  assertion result.gross_tax = $15,640.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral120000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral120000Inside_Oracle:
  definition result.reduced_taxable_base equals $120,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $120,100.00
  assertion result.gross_tax = $15,658.70
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral160000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral160000Below_Oracle:
  definition result.reduced_taxable_base equals $159,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $159,999.99
  assertion result.gross_tax = $23,120.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral160000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral160000At_Oracle:
  definition result.reduced_taxable_base equals $160,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $160,000.00
  assertion result.gross_tax = $23,120.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral160000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral160000Above_Oracle:
  definition result.reduced_taxable_base equals $160,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $160,000.01
  assertion result.gross_tax = $23,120.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral160000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral160000Inside_Oracle:
  definition result.reduced_taxable_base equals $160,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $160,100.00
  assertion result.gross_tax = $23,141.25
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral240000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral240000Below_Oracle:
  definition result.reduced_taxable_base equals $239,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $239,999.99
  assertion result.gross_tax = $40,120.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral240000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral240000At_Oracle:
  definition result.reduced_taxable_base equals $240,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $240,000.00
  assertion result.gross_tax = $40,120.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral240000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral240000Above_Oracle:
  definition result.reduced_taxable_base equals $240,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $240,000.01
  assertion result.gross_tax = $40,120.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral240000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral240000Inside_Oracle:
  definition result.reduced_taxable_base equals $240,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $240,100.00
  assertion result.gross_tax = $40,145.50
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral400000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral400000Below_Oracle:
  definition result.reduced_taxable_base equals $399,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $399,999.99
  assertion result.gross_tax = $80,920.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral400000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral400000At_Oracle:
  definition result.reduced_taxable_base equals $400,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $400,000.00
  assertion result.gross_tax = $80,920.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral400000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral400000Above_Oracle:
  definition result.reduced_taxable_base equals $400,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $400,000.01
  assertion result.gross_tax = $80,920.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral400000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral400000Inside_Oracle:
  definition result.reduced_taxable_base equals $400,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $400,100.00
  assertion result.gross_tax = $80,951.25
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral800000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral800000Below_Oracle:
  definition result.reduced_taxable_base equals $799,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $799,999.99
  assertion result.gross_tax = $205,920.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral800000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral800000At_Oracle:
  definition result.reduced_taxable_base equals $800,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $800,000.00
  assertion result.gross_tax = $205,920.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral800000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral800000Above_Oracle:
  definition result.reduced_taxable_base equals $800,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $800,000.01
  assertion result.gross_tax = $205,920.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGeneral800000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGeneral800000Inside_Oracle:
  definition result.reduced_taxable_base equals $800,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $800,100.00
  assertion result.gross_tax = $205,956.50
```

## Artículo 21.3 · tarifa especial y acumulación decenal

En cada inicio de tramo, un céntimo a cada lado varía la cuota en menos de medio céntimo. La prueba interior añade 100 € para distinguir el tipo marginal.

```catala
#[test]
declaration scope Test_W8AS10_GiftSpecial0At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftSpecial0At_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.regional_scale_brackets = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $150,000.00 -- applicable_rate: 2.00% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $150,000.00 -- bracket_width: Present content $150,000.00 -- applicable_rate: 15.00% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Present content $150,000.00 -- applicable_rate: 25.00% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $450,000.00 -- bracket_width: Present content $150,000.00 -- applicable_rate: 30.00% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $600,000.00 -- bracket_width: Absent -- applicable_rate: 36.50% }
  ]
```

```catala
#[test]
declaration scope Test_W8AS10_GiftSpecial0Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftSpecial0Above_Oracle:
  definition result.reduced_taxable_base equals $0.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftSpecial0Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftSpecial0Inside_Oracle:
  definition result.reduced_taxable_base equals $100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.gross_tax = $2.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftSpecial150000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftSpecial150000Below_Oracle:
  definition result.reduced_taxable_base equals $149,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $149,999.99
  assertion result.gross_tax = $3,000.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftSpecial150000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftSpecial150000At_Oracle:
  definition result.reduced_taxable_base equals $150,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $150,000.00
  assertion result.gross_tax = $3,000.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftSpecial150000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftSpecial150000Above_Oracle:
  definition result.reduced_taxable_base equals $150,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $150,000.01
  assertion result.gross_tax = $3,000.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftSpecial150000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftSpecial150000Inside_Oracle:
  definition result.reduced_taxable_base equals $150,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $150,100.00
  assertion result.gross_tax = $3,015.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftSpecial300000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftSpecial300000Below_Oracle:
  definition result.reduced_taxable_base equals $299,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $299,999.99
  assertion result.gross_tax = $25,500.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftSpecial300000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftSpecial300000At_Oracle:
  definition result.reduced_taxable_base equals $300,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $300,000.00
  assertion result.gross_tax = $25,500.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftSpecial300000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftSpecial300000Above_Oracle:
  definition result.reduced_taxable_base equals $300,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $300,000.01
  assertion result.gross_tax = $25,500.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftSpecial300000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftSpecial300000Inside_Oracle:
  definition result.reduced_taxable_base equals $300,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $300,100.00
  assertion result.gross_tax = $25,525.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftSpecial450000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftSpecial450000Below_Oracle:
  definition result.reduced_taxable_base equals $449,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $449,999.99
  assertion result.gross_tax = $63,000.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftSpecial450000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftSpecial450000At_Oracle:
  definition result.reduced_taxable_base equals $450,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $450,000.00
  assertion result.gross_tax = $63,000.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftSpecial450000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftSpecial450000Above_Oracle:
  definition result.reduced_taxable_base equals $450,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $450,000.01
  assertion result.gross_tax = $63,000.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftSpecial450000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftSpecial450000Inside_Oracle:
  definition result.reduced_taxable_base equals $450,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $450,100.00
  assertion result.gross_tax = $63,030.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftSpecial600000Below_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftSpecial600000Below_Oracle:
  definition result.reduced_taxable_base equals $599,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $599,999.99
  assertion result.gross_tax = $108,000.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftSpecial600000At_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftSpecial600000At_Oracle:
  definition result.reduced_taxable_base equals $600,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $600,000.00
  assertion result.gross_tax = $108,000.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftSpecial600000Above_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftSpecial600000Above_Oracle:
  definition result.reduced_taxable_base equals $600,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $600,000.01
  assertion result.gross_tax = $108,000.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftSpecial600000Inside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftSpecial600000Inside_Oracle:
  definition result.reduced_taxable_base equals $600,100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $600,100.00
  assertion result.gross_tax = $108,036.50
```

```catala
#[test]
declaration scope Test_W8AS10_GiftChild_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftChild_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupI
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $8,000.00
  assertion result.gross_tax = $160.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftGroupIII_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftGroupIII_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $150,000.00
  assertion result.theoretical_taxable_base = $8,000.00
  assertion result.gross_tax = $612.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftLateDocument_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftLateDocument_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals false
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $150,000.00
  assertion result.theoretical_taxable_base = $8,000.00
  assertion result.gross_tax = $612.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftNoProof_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftNoProof_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals false
  definition result.additional_decennial_bases equals $150,000.00
  assertion result.theoretical_taxable_base = $8,000.00
  assertion result.gross_tax = $612.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftOtherAsset_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftOtherAsset_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals false
  definition result.source_and_delivery_proven equals false
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $8,000.00
  assertion result.gross_tax = $160.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftWealthZero_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftWealthZero_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $8,000.00
  assertion result.gross_tax = $160.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftWealthBelow_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftWealthBelow_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.10
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $8,000.00
  assertion result.gross_tax = $160.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftWealthAt_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftWealthAt_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $8,000.00
  assertion result.gross_tax = $160.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftWealthAbove_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GiftWealthAbove_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.12
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $8,000.00
  assertion result.gross_tax = $612.00
```

```catala
#[test]
declaration scope Test_W8AS10_ThreeAndTen_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_ThreeAndTen_Oracle:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.accumulated_previous_taxable_bases equals $50,000.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $150,000.00
  assertion result.theoretical_taxable_base = $300,000.00
  assertion result.gross_tax = $25,500.00
```

```catala
#[test]
declaration scope Test_W8AS10_GeneralThreeOnly_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_GeneralThreeOnly_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals $8,000.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals false
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $150,000.00
  assertion result.theoretical_taxable_base = $16,000.00
  assertion result.gross_tax = $1,292.00
```

Para una entrega el 30 de junio de 2026, la vía general solo acumula el trienio. La ampliación de la tarifa especial excluye los importes ya incluidos en él.

```catala
#[test]
declaration scope Test_W8AS10_ThreeYearsOutside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_ThreeYearsOutside_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals if |2023-06-29| >= |2023-06-30| then $8,000.00 else $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals false
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $8,000.00
  assertion result.gross_tax = $612.00
```

```catala
#[test]
declaration scope Test_W8AS10_ThreeYearsAt_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_ThreeYearsAt_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals if |2023-06-30| >= |2023-06-30| then $8,000.00 else $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals false
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $16,000.00
  assertion result.gross_tax = $1,292.00
```

```catala
#[test]
declaration scope Test_W8AS10_ThreeYearsInside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_ThreeYearsInside_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals if |2023-07-01| >= |2023-06-30| then $8,000.00 else $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals false
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $16,000.00
  assertion result.gross_tax = $1,292.00
```

```catala
#[test]
declaration scope Test_W8AS10_TenYearsOutside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_TenYearsOutside_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals if |2016-06-29| >= |2016-06-30| then $142,000.00 else $0.00
  assertion result.theoretical_taxable_base = $8,000.00
  assertion result.gross_tax = $160.00
```

```catala
#[test]
declaration scope Test_W8AS10_TenYearsAt_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_TenYearsAt_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals if |2016-06-30| >= |2016-06-30| then $142,000.00 else $0.00
  assertion result.theoretical_taxable_base = $150,000.00
  assertion result.gross_tax = $3,000.00
```

```catala
#[test]
declaration scope Test_W8AS10_TenYearsInside_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope Test_W8AS10_TenYearsInside_Oracle:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals if |2016-07-01| >= |2016-06-30| then $142,000.00 else $0.00
  assertion result.theoretical_taxable_base = $150,000.00
  assertion result.gross_tax = $3,000.00
```

## Artículo 22.2 · multiplicador estatal y reparto en donación

```catala
#[test]
declaration scope Test_W8AS10_GiftZeroDivisor_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationTariff

scope Test_W8AS10_GiftZeroDivisor_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  definition result.state_coefficient equals 1.0
  definition result.state_excess_reduction equals $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.current_tax_exact = 0.0
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftOnlyPrior_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationTariff

scope Test_W8AS10_GiftOnlyPrior_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $150,000.00
  definition result.gross_tax equals $3,000.00
  definition result.state_coefficient equals 1.0
  definition result.state_excess_reduction equals $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.current_tax_exact = 0.0
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftFull_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationTariff

scope Test_W8AS10_GiftFull_Oracle:
  definition result.reduced_taxable_base equals $150,000.00
  definition result.theoretical_taxable_base equals $150,000.00
  definition result.gross_tax equals $3,000.00
  definition result.state_coefficient equals 1.0
  definition result.state_excess_reduction equals $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.current_tax_exact = 3000.0
  assertion result.tax_liability = $3,000.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftDecennial_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationTariff

scope Test_W8AS10_GiftDecennial_Oracle:
  # 25.500 × 100.000 / 300.000.
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $300,000.00
  definition result.gross_tax equals $25,500.00
  definition result.state_coefficient equals 1.0
  definition result.state_excess_reduction equals $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.current_tax_exact = 8500.0
  assertion result.tax_liability = $8,500.00
```

```catala
#[test]
declaration scope Test_W8AS10_GiftStateExcess_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationTariff

scope Test_W8AS10_GiftStateExcess_Oracle:
  # Tarifa general. (612 × 1,05 − 0,59) / 2 = 321,005.
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.gross_tax equals $612.00
  definition result.state_coefficient equals 1.05
  definition result.state_excess_reduction equals $0.59
  assertion result.multiplier_coefficient = 1.05
  assertion result.current_tax_exact = 321.005
  assertion result.tax_liability = $321.01
```

```catala
#[test]
declaration scope Test_W8AS10_GiftStatePrecision_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationTariff

scope Test_W8AS10_GiftStatePrecision_Oracle:
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.gross_tax equals $612.00
  definition result.state_coefficient equals 1.5882
  definition result.state_excess_reduction equals $0.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.current_tax_exact = 242.9946
  assertion result.tax_liability = $242.99
```

## Liquidación de donaciones · deducciones estatales y suelo cero

```catala
#[test]
declaration scope Test_W8AS10_NetZero_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationSettlement

scope Test_W8AS10_NetZero_Oracle:
  definition result.current_tax_exact equals 0.0
  definition result.state_deductions equals $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AS10_NetCent_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationSettlement

scope Test_W8AS10_NetCent_Oracle:
  definition result.current_tax_exact equals 0.01
  definition result.state_deductions equals $0.00
  assertion result.net_tax = $0.01
```

```catala
#[test]
declaration scope Test_W8AS10_NetBefore_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationSettlement

scope Test_W8AS10_NetBefore_Oracle:
  definition result.current_tax_exact equals 100.00
  definition result.state_deductions equals $99.99
  assertion result.net_tax = $0.01
```

```catala
#[test]
declaration scope Test_W8AS10_NetAt_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationSettlement

scope Test_W8AS10_NetAt_Oracle:
  definition result.current_tax_exact equals 100.00
  definition result.state_deductions equals $100.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AS10_NetNegative_Oracle:
  internal deductions content money
  output result scope Isd_asturias_tariff.IsdAsturiasDonationSettlement

scope Test_W8AS10_NetNegative_Oracle:
  # La cuota de 100 queda un céntimo por debajo de las deducciones.
  definition deductions equals $100.01
  definition result.current_tax_exact equals 100.00
  definition result.state_deductions equals deductions
  assertion result.net_tax = $0.00
  assertion ($100.00 - deductions) = -$0.01
```

```catala
#[test]
declaration scope Test_W8AS10_NetHalfCent_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationSettlement

scope Test_W8AS10_NetHalfCent_Oracle:
  definition result.current_tax_exact equals 321.005
  definition result.state_deductions equals $321.00
  assertion result.net_tax = $0.01
```

```catala
#[test]
declaration scope Test_W8AS10_NetSubCent_Oracle:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationSettlement

scope Test_W8AS10_NetSubCent_Oracle:
  definition result.current_tax_exact equals 242.9946
  definition result.state_deductions equals $242.99
  assertion result.net_tax = $0.00
```

## Donación acumulada · de la escala al neto

La base actual de 2.000 y los 6.000 anteriores llevan al inicio del segundo
tramo general. La cuota íntegra de 612 da 971,9784 al aplicar el coeficiente
del grupo III. Al adquirente le corresponde una cuarta parte, 242,9946.
Tras deducir 42,99 quedan 200,0046, que se presentan como 200,00.

```catala
#[test]
declaration scope Test_W8AS10_GiftSettlement_Oracle:
  output scale scope Isd_asturias_tariff.IsdAsturiasDonationScale
  output tariff scope Isd_asturias_tariff.IsdAsturiasDonationTariff
  output result scope Isd_asturias_tariff.IsdAsturiasDonationSettlement

scope Test_W8AS10_GiftSettlement_Oracle:
  definition scale.reduced_taxable_base equals $2,000.00
  definition scale.accumulated_previous_taxable_bases equals $6,000.00
  definition scale.relationship_group equals GroupIII
  definition scale.public_document_in_time equals true
  definition scale.wealth_excluding_home equals $0.00
  definition scale.cash_or_article_12_assets equals true
  definition scale.source_and_delivery_proven equals true
  definition scale.additional_decennial_bases equals $10,000.00
  definition tariff.reduced_taxable_base equals $2,000.00
  definition tariff.theoretical_taxable_base equals scale.theoretical_taxable_base
  definition tariff.gross_tax equals scale.gross_tax
  definition tariff.state_coefficient equals 1.5882
  definition tariff.state_excess_reduction equals $0.00
  definition result.current_tax_exact equals tariff.current_tax_exact
  definition result.state_deductions equals $42.99
  assertion scale.theoretical_taxable_base = $8,000.00
  assertion scale.gross_tax = $612.00
  assertion tariff.multiplier_coefficient = 1.5882
  assertion tariff.current_tax_exact = 242.9946
  assertion tariff.tax_liability = $242.99
  assertion result.net_tax = $200.00
```
