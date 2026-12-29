> Using Isd_asturias_tariff
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-AS-10 · Pruebas del Coder

## IsdAsturiasInheritanceScale

El intérprete debe rechazar este caso por aserción al ejecutar el scope `As10RejectNegativeBase`.

```catala
declaration scope As10RejectNegativeBase:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10RejectNegativeBase:
  definition result.reduced_taxable_base equals -$0.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
```

```catala
#[test]
declaration scope As10General0At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General0At:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope As10General0Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General0Above:
  definition result.reduced_taxable_base equals $0.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope As10General8000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General8000Below:
  definition result.reduced_taxable_base equals $7,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $7,999.99
  assertion result.gross_tax = $612.00
```

```catala
#[test]
declaration scope As10General8000At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General8000At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $8,000.00
  assertion result.gross_tax = $612.00
```

```catala
#[test]
declaration scope As10General8000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General8000Above:
  definition result.reduced_taxable_base equals $8,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $8,000.01
  assertion result.gross_tax = $612.00
```

```catala
#[test]
declaration scope As10General16000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General16000Below:
  definition result.reduced_taxable_base equals $15,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $15,999.99
  assertion result.gross_tax = $1,292.00
```

```catala
#[test]
declaration scope As10General16000At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General16000At:
  definition result.reduced_taxable_base equals $16,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $16,000.00
  assertion result.gross_tax = $1,292.00
```

```catala
#[test]
declaration scope As10General16000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General16000Above:
  definition result.reduced_taxable_base equals $16,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $16,000.01
  assertion result.gross_tax = $1,292.00
```

```catala
#[test]
declaration scope As10General24000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General24000Below:
  definition result.reduced_taxable_base equals $23,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $23,999.99
  assertion result.gross_tax = $2,040.00
```

```catala
#[test]
declaration scope As10General24000At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General24000At:
  definition result.reduced_taxable_base equals $24,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $24,000.00
  assertion result.gross_tax = $2,040.00
```

```catala
#[test]
declaration scope As10General24000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General24000Above:
  definition result.reduced_taxable_base equals $24,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $24,000.01
  assertion result.gross_tax = $2,040.00
```

```catala
#[test]
declaration scope As10General32000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General32000Below:
  definition result.reduced_taxable_base equals $31,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $31,999.99
  assertion result.gross_tax = $2,856.00
```

```catala
#[test]
declaration scope As10General32000At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General32000At:
  definition result.reduced_taxable_base equals $32,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $32,000.00
  assertion result.gross_tax = $2,856.00
```

```catala
#[test]
declaration scope As10General32000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General32000Above:
  definition result.reduced_taxable_base equals $32,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $32,000.01
  assertion result.gross_tax = $2,856.00
```

```catala
#[test]
declaration scope As10General40000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General40000Below:
  definition result.reduced_taxable_base equals $39,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $39,999.99
  assertion result.gross_tax = $3,740.00
```

```catala
#[test]
declaration scope As10General40000At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General40000At:
  definition result.reduced_taxable_base equals $40,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $40,000.00
  assertion result.gross_tax = $3,740.00
```

```catala
#[test]
declaration scope As10General40000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General40000Above:
  definition result.reduced_taxable_base equals $40,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $40,000.01
  assertion result.gross_tax = $3,740.00
```

```catala
#[test]
declaration scope As10General48000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General48000Below:
  definition result.reduced_taxable_base equals $47,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $47,999.99
  assertion result.gross_tax = $4,692.00
```

```catala
#[test]
declaration scope As10General48000At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General48000At:
  definition result.reduced_taxable_base equals $48,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $48,000.00
  assertion result.gross_tax = $4,692.00
```

```catala
#[test]
declaration scope As10General48000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General48000Above:
  definition result.reduced_taxable_base equals $48,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $48,000.01
  assertion result.gross_tax = $4,692.00
```

```catala
#[test]
declaration scope As10General56000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General56000Below:
  definition result.reduced_taxable_base equals $55,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $55,999.99
  assertion result.gross_tax = $5,712.00
```

```catala
#[test]
declaration scope As10General56000At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General56000At:
  definition result.reduced_taxable_base equals $56,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $56,000.00
  assertion result.gross_tax = $5,712.00
```

```catala
#[test]
declaration scope As10General56000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General56000Above:
  definition result.reduced_taxable_base equals $56,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $56,000.01
  assertion result.gross_tax = $5,712.00
```

```catala
#[test]
declaration scope As10General64000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General64000Below:
  definition result.reduced_taxable_base equals $63,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $63,999.99
  assertion result.gross_tax = $6,800.00
```

```catala
#[test]
declaration scope As10General64000At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General64000At:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $64,000.00
  assertion result.gross_tax = $6,800.00
```

```catala
#[test]
declaration scope As10General64000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General64000Above:
  definition result.reduced_taxable_base equals $64,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $64,000.01
  assertion result.gross_tax = $6,800.00
```

```catala
#[test]
declaration scope As10General72000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General72000Below:
  definition result.reduced_taxable_base equals $71,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $71,999.99
  assertion result.gross_tax = $7,956.00
```

```catala
#[test]
declaration scope As10General72000At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General72000At:
  definition result.reduced_taxable_base equals $72,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $72,000.00
  assertion result.gross_tax = $7,956.00
```

```catala
#[test]
declaration scope As10General72000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General72000Above:
  definition result.reduced_taxable_base equals $72,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $72,000.01
  assertion result.gross_tax = $7,956.00
```

```catala
#[test]
declaration scope As10General80000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General80000Below:
  definition result.reduced_taxable_base equals $79,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $79,999.99
  assertion result.gross_tax = $9,180.00
```

```catala
#[test]
declaration scope As10General80000At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General80000At:
  definition result.reduced_taxable_base equals $80,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $80,000.00
  assertion result.gross_tax = $9,180.00
```

```catala
#[test]
declaration scope As10General80000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General80000Above:
  definition result.reduced_taxable_base equals $80,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $80,000.01
  assertion result.gross_tax = $9,180.00
```

```catala
#[test]
declaration scope As10General120000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General120000Below:
  definition result.reduced_taxable_base equals $119,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $119,999.99
  assertion result.gross_tax = $15,640.00
```

```catala
#[test]
declaration scope As10General120000At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General120000At:
  definition result.reduced_taxable_base equals $120,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $120,000.00
  assertion result.gross_tax = $15,640.00
```

```catala
#[test]
declaration scope As10General120000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General120000Above:
  definition result.reduced_taxable_base equals $120,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $120,000.01
  assertion result.gross_tax = $15,640.00
```

```catala
#[test]
declaration scope As10General160000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General160000Below:
  definition result.reduced_taxable_base equals $159,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $159,999.99
  assertion result.gross_tax = $23,120.00
```

```catala
#[test]
declaration scope As10General160000At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General160000At:
  definition result.reduced_taxable_base equals $160,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $160,000.00
  assertion result.gross_tax = $23,120.00
```

```catala
#[test]
declaration scope As10General160000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General160000Above:
  definition result.reduced_taxable_base equals $160,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $160,000.01
  assertion result.gross_tax = $23,120.00
```

```catala
#[test]
declaration scope As10General240000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General240000Below:
  definition result.reduced_taxable_base equals $239,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $239,999.99
  assertion result.gross_tax = $40,120.00
```

```catala
#[test]
declaration scope As10General240000At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General240000At:
  definition result.reduced_taxable_base equals $240,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $240,000.00
  assertion result.gross_tax = $40,120.00
```

```catala
#[test]
declaration scope As10General240000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General240000Above:
  definition result.reduced_taxable_base equals $240,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $240,000.01
  assertion result.gross_tax = $40,120.00
```

```catala
#[test]
declaration scope As10General400000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General400000Below:
  definition result.reduced_taxable_base equals $399,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $399,999.99
  assertion result.gross_tax = $80,920.00
```

```catala
#[test]
declaration scope As10General400000At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General400000At:
  definition result.reduced_taxable_base equals $400,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $400,000.00
  assertion result.gross_tax = $80,920.00
```

```catala
#[test]
declaration scope As10General400000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General400000Above:
  definition result.reduced_taxable_base equals $400,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $400,000.01
  assertion result.gross_tax = $80,920.00
```

```catala
#[test]
declaration scope As10General800000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General800000Below:
  definition result.reduced_taxable_base equals $799,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $799,999.99
  assertion result.gross_tax = $205,920.00
```

```catala
#[test]
declaration scope As10General800000At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General800000At:
  definition result.reduced_taxable_base equals $800,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $800,000.00
  assertion result.gross_tax = $205,920.00
```

```catala
#[test]
declaration scope As10General800000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10General800000Above:
  definition result.reduced_taxable_base equals $800,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.theoretical_taxable_base = $800,000.01
  assertion result.gross_tax = $205,920.00
```

```catala
#[test]
declaration scope As10GeneralLast:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10GeneralLast:
  definition result.reduced_taxable_base equals $801,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupIV
  assertion result.theoretical_taxable_base = $801,000.00
  assertion result.gross_tax = $206,285.00
```

```catala
#[test]
declaration scope As10Inheritance0At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10Inheritance0At:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope As10Inheritance0Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10Inheritance0Above:
  definition result.reduced_taxable_base equals $0.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope As10Inheritance56000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10Inheritance56000Below:
  definition result.reduced_taxable_base equals $55,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $55,999.99
  assertion result.gross_tax = $11,900.00
```

```catala
#[test]
declaration scope As10Inheritance56000At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10Inheritance56000At:
  definition result.reduced_taxable_base equals $56,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $56,000.00
  assertion result.gross_tax = $11,900.00
```

```catala
#[test]
declaration scope As10Inheritance56000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10Inheritance56000Above:
  definition result.reduced_taxable_base equals $56,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $56,000.01
  assertion result.gross_tax = $11,900.00
```

```catala
#[test]
declaration scope As10Inheritance216000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10Inheritance216000Below:
  definition result.reduced_taxable_base equals $215,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $215,999.99
  assertion result.gross_tax = $52,700.00
```

```catala
#[test]
declaration scope As10Inheritance216000At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10Inheritance216000At:
  definition result.reduced_taxable_base equals $216,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $216,000.00
  assertion result.gross_tax = $52,700.00
```

```catala
#[test]
declaration scope As10Inheritance216000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10Inheritance216000Above:
  definition result.reduced_taxable_base equals $216,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $216,000.01
  assertion result.gross_tax = $52,700.00
```

```catala
#[test]
declaration scope As10Inheritance616000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10Inheritance616000Below:
  definition result.reduced_taxable_base equals $615,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $615,999.99
  assertion result.gross_tax = $177,700.00
```

```catala
#[test]
declaration scope As10Inheritance616000At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10Inheritance616000At:
  definition result.reduced_taxable_base equals $616,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $616,000.00
  assertion result.gross_tax = $177,700.00
```

```catala
#[test]
declaration scope As10Inheritance616000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10Inheritance616000Above:
  definition result.reduced_taxable_base equals $616,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $616,000.01
  assertion result.gross_tax = $177,700.00
```

```catala
#[test]
declaration scope As10InheritanceLast:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10InheritanceLast:
  definition result.reduced_taxable_base equals $610,000.00
  definition result.accumulated_previous_taxable_bases equals $7,000.00
  definition result.relationship_group equals GroupI
  assertion result.theoretical_taxable_base = $617,000.00
  assertion result.gross_tax = $178,065.00
```

```catala
#[test]
declaration scope As10InheritanceAccumulated:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10InheritanceAccumulated:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.accumulated_previous_taxable_bases equals $6,000.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $56,000.00
  assertion result.gross_tax = $11,900.00
```

El expediente aporta las bases computables. Para el devengo de 30 de junio de 2026,
los tres supuestos corresponden a una entrega de 6.000 € el 29 o 30 de junio
o el 1 de julio de 2022. El segundo coincide con el cuarto aniversario.

```catala
#[test]
declaration scope As10FourYears20220629:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10FourYears20220629:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $50,000.00
  assertion result.gross_tax = $10,625.00
```

```catala
#[test]
declaration scope As10FourYears20220630:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10FourYears20220630:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.accumulated_previous_taxable_bases equals $6,000.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $56,000.00
  assertion result.gross_tax = $11,900.00
```

```catala
#[test]
declaration scope As10FourYears20220701:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceScale

scope As10FourYears20220701:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.accumulated_previous_taxable_bases equals $6,000.00
  definition result.relationship_group equals GroupII
  assertion result.theoretical_taxable_base = $56,000.00
  assertion result.gross_tax = $11,900.00
```

## IsdAsturiasInheritanceTariff

```catala
#[test]
declaration scope As10WealthZero:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope As10WealthZero:
  definition result.reduced_taxable_base equals $100.00
  definition result.theoretical_taxable_base equals $400.00
  definition result.gross_tax equals $100.00
  definition result.state_coefficient equals 1.05
  definition result.state_excess_reduction equals $5.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  assertion result.multiplier_coefficient = 0.0
  assertion result.current_tax_exact = 0.0
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope As10Wealth40267811Below:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope As10Wealth40267811Below:
  definition result.reduced_taxable_base equals $100.00
  definition result.theoretical_taxable_base equals $400.00
  definition result.gross_tax equals $100.00
  definition result.state_coefficient equals 1.05
  definition result.state_excess_reduction equals $5.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $402,678.10
  assertion result.multiplier_coefficient = 0%
  assertion result.current_tax_exact = 0.0
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope As10Wealth40267811At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope As10Wealth40267811At:
  definition result.reduced_taxable_base equals $100.00
  definition result.theoretical_taxable_base equals $400.00
  definition result.gross_tax equals $100.00
  definition result.state_coefficient equals 1.05
  definition result.state_excess_reduction equals $5.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $402,678.11
  assertion result.multiplier_coefficient = 0%
  assertion result.current_tax_exact = 0.0
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope As10Wealth40267811Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope As10Wealth40267811Above:
  definition result.reduced_taxable_base equals $100.00
  definition result.theoretical_taxable_base equals $400.00
  definition result.gross_tax equals $100.00
  definition result.state_coefficient equals 1.05
  definition result.state_excess_reduction equals $5.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $402,678.12
  assertion result.multiplier_coefficient = 2%
  assertion result.current_tax_exact = 0.5
  assertion result.tax_liability = $0.50
```

```catala
#[test]
declaration scope As10Wealth200738043Below:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope As10Wealth200738043Below:
  definition result.reduced_taxable_base equals $100.00
  definition result.theoretical_taxable_base equals $400.00
  definition result.gross_tax equals $100.00
  definition result.state_coefficient equals 1.05
  definition result.state_excess_reduction equals $5.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,007,380.42
  assertion result.multiplier_coefficient = 2%
  assertion result.current_tax_exact = 0.5
  assertion result.tax_liability = $0.50
```

```catala
#[test]
declaration scope As10Wealth200738043At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope As10Wealth200738043At:
  definition result.reduced_taxable_base equals $100.00
  definition result.theoretical_taxable_base equals $400.00
  definition result.gross_tax equals $100.00
  definition result.state_coefficient equals 1.05
  definition result.state_excess_reduction equals $5.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,007,380.43
  assertion result.multiplier_coefficient = 2%
  assertion result.current_tax_exact = 0.5
  assertion result.tax_liability = $0.50
```

```catala
#[test]
declaration scope As10Wealth200738043Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope As10Wealth200738043Above:
  definition result.reduced_taxable_base equals $100.00
  definition result.theoretical_taxable_base equals $400.00
  definition result.gross_tax equals $100.00
  definition result.state_coefficient equals 1.05
  definition result.state_excess_reduction equals $5.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,007,380.44
  assertion result.multiplier_coefficient = 3%
  assertion result.current_tax_exact = 0.75
  assertion result.tax_liability = $0.75
```

```catala
#[test]
declaration scope As10Wealth402077098Below:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope As10Wealth402077098Below:
  definition result.reduced_taxable_base equals $100.00
  definition result.theoretical_taxable_base equals $400.00
  definition result.gross_tax equals $100.00
  definition result.state_coefficient equals 1.05
  definition result.state_excess_reduction equals $5.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,770.97
  assertion result.multiplier_coefficient = 3%
  assertion result.current_tax_exact = 0.75
  assertion result.tax_liability = $0.75
```

```catala
#[test]
declaration scope As10Wealth402077098At:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope As10Wealth402077098At:
  definition result.reduced_taxable_base equals $100.00
  definition result.theoretical_taxable_base equals $400.00
  definition result.gross_tax equals $100.00
  definition result.state_coefficient equals 1.05
  definition result.state_excess_reduction equals $5.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,770.98
  assertion result.multiplier_coefficient = 3%
  assertion result.current_tax_exact = 0.75
  assertion result.tax_liability = $0.75
```

```catala
#[test]
declaration scope As10Wealth402077098Above:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope As10Wealth402077098Above:
  definition result.reduced_taxable_base equals $100.00
  definition result.theoretical_taxable_base equals $400.00
  definition result.gross_tax equals $100.00
  definition result.state_coefficient equals 1.05
  definition result.state_excess_reduction equals $5.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,770.99
  assertion result.multiplier_coefficient = 4%
  assertion result.current_tax_exact = 1.0
  assertion result.tax_liability = $1.00
```

```catala
#[test]
declaration scope As10StateInheritance:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope As10StateInheritance:
  definition result.reduced_taxable_base equals $100.00
  definition result.theoretical_taxable_base equals $400.00
  definition result.gross_tax equals $100.00
  definition result.state_coefficient equals 1.05
  definition result.state_excess_reduction equals $5.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.current_tax_exact = 25.0
  assertion result.tax_liability = $25.00
```

```catala
#[test]
declaration scope As10ZeroInheritance:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope As10ZeroInheritance:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  definition result.state_coefficient equals 1.05
  definition result.state_excess_reduction equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.current_tax_exact = 0.0
  assertion result.tax_liability = $0.00
```

El intérprete debe rechazar este caso por aserción al ejecutar el scope `As10RejectZeroTheoretical`.

```catala
declaration scope As10RejectZeroTheoretical:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope As10RejectZeroTheoretical:
  definition result.reduced_taxable_base equals $100.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $100.00
  definition result.state_coefficient equals 1.05
  definition result.state_excess_reduction equals $5.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
```

```catala
#[test]
declaration scope As10InheritanceExact:
  output result scope Isd_asturias_tariff.IsdAsturiasInheritanceTariff

scope As10InheritanceExact:
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $2.00
  definition result.gross_tax equals $0.01
  definition result.state_coefficient equals 1.05
  definition result.state_excess_reduction equals $0.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.current_tax_exact = 0.00525
  assertion result.tax_liability = $0.01
```

## IsdAsturiasDonationScale

```catala
#[test]
declaration scope As10Donation0At:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10Donation0At:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope As10Donation0Above:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10Donation0Above:
  definition result.reduced_taxable_base equals $0.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope As10Donation150000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10Donation150000Below:
  definition result.reduced_taxable_base equals $149,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $149,999.99
  assertion result.gross_tax = $3,000.00
```

```catala
#[test]
declaration scope As10Donation150000At:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10Donation150000At:
  definition result.reduced_taxable_base equals $150,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $150,000.00
  assertion result.gross_tax = $3,000.00
```

```catala
#[test]
declaration scope As10Donation150000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10Donation150000Above:
  definition result.reduced_taxable_base equals $150,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $150,000.01
  assertion result.gross_tax = $3,000.00
```

```catala
#[test]
declaration scope As10Donation300000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10Donation300000Below:
  definition result.reduced_taxable_base equals $299,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $299,999.99
  assertion result.gross_tax = $25,500.00
```

```catala
#[test]
declaration scope As10Donation300000At:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10Donation300000At:
  definition result.reduced_taxable_base equals $300,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $300,000.00
  assertion result.gross_tax = $25,500.00
```

```catala
#[test]
declaration scope As10Donation300000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10Donation300000Above:
  definition result.reduced_taxable_base equals $300,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $300,000.01
  assertion result.gross_tax = $25,500.00
```

```catala
#[test]
declaration scope As10Donation450000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10Donation450000Below:
  definition result.reduced_taxable_base equals $449,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $449,999.99
  assertion result.gross_tax = $63,000.00
```

```catala
#[test]
declaration scope As10Donation450000At:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10Donation450000At:
  definition result.reduced_taxable_base equals $450,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $450,000.00
  assertion result.gross_tax = $63,000.00
```

```catala
#[test]
declaration scope As10Donation450000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10Donation450000Above:
  definition result.reduced_taxable_base equals $450,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $450,000.01
  assertion result.gross_tax = $63,000.00
```

```catala
#[test]
declaration scope As10Donation600000Below:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10Donation600000Below:
  definition result.reduced_taxable_base equals $599,999.99
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $599,999.99
  assertion result.gross_tax = $108,000.00
```

```catala
#[test]
declaration scope As10Donation600000At:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10Donation600000At:
  definition result.reduced_taxable_base equals $600,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $600,000.00
  assertion result.gross_tax = $108,000.00
```

```catala
#[test]
declaration scope As10Donation600000Above:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10Donation600000Above:
  definition result.reduced_taxable_base equals $600,000.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $600,000.01
  assertion result.gross_tax = $108,000.00
```

```catala
#[test]
declaration scope As10DonationLast:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10DonationLast:
  definition result.reduced_taxable_base equals $601,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupI
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $601,000.00
  assertion result.gross_tax = $108,365.00
```

```catala
#[test]
declaration scope As10GiftWealthBelow:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10GiftWealthBelow:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.accumulated_previous_taxable_bases equals $6,000.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.10
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $14,000.00
  assertion result.theoretical_taxable_base = $30,000.00
  assertion result.gross_tax = $600.00
```

```catala
#[test]
declaration scope As10GiftWealthAt:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10GiftWealthAt:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.accumulated_previous_taxable_bases equals $6,000.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $14,000.00
  assertion result.theoretical_taxable_base = $30,000.00
  assertion result.gross_tax = $600.00
```

```catala
#[test]
declaration scope As10GiftWealthAbove:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10GiftWealthAbove:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.accumulated_previous_taxable_bases equals $6,000.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $402,678.12
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $14,000.00
  assertion result.theoretical_taxable_base = $16,000.00
  assertion result.gross_tax = $1,292.00
```

```catala
#[test]
declaration scope As10NonCash:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10NonCash:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.accumulated_previous_taxable_bases equals $6,000.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals false
  definition result.source_and_delivery_proven equals false
  definition result.additional_decennial_bases equals $14,000.00
  assertion result.theoretical_taxable_base = $30,000.00
  assertion result.gross_tax = $600.00
```

```catala
#[test]
declaration scope As10NoProof:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10NoProof:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.accumulated_previous_taxable_bases equals $6,000.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals false
  definition result.additional_decennial_bases equals $14,000.00
  assertion result.theoretical_taxable_base = $16,000.00
  assertion result.gross_tax = $1,292.00
```

```catala
#[test]
declaration scope As10LateDocument:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10LateDocument:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.accumulated_previous_taxable_bases equals $6,000.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals false
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $14,000.00
  assertion result.theoretical_taxable_base = $16,000.00
  assertion result.gross_tax = $1,292.00
```

```catala
#[test]
declaration scope As10OtherGroup:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10OtherGroup:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.accumulated_previous_taxable_bases equals $6,000.00
  definition result.relationship_group equals GroupIII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $14,000.00
  assertion result.theoretical_taxable_base = $16,000.00
  assertion result.gross_tax = $1,292.00
```

El intérprete debe rechazar este caso por aserción al ejecutar el scope `As10RejectNegativeHistory`.

```catala
declaration scope As10RejectNegativeHistory:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10RejectNegativeHistory:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.accumulated_previous_taxable_bases equals $6,000.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals -$0.01
```

La entrega actual es de 10.000 € el 30 de junio de 2026. El expediente clasifica
la anterior de 6.000 € por fecha. En la tarifa general solo interviene el trienio.
En la especial la entrega pasa al agregado adicional al salir del trienio
y se excluye al rebasar los diez años.

```catala
#[test]
declaration scope As10SpecialHistory20230629:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10SpecialHistory20230629:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $6,000.00
  assertion result.theoretical_taxable_base = $16,000.00
  assertion result.gross_tax = $320.00
```

```catala
#[test]
declaration scope As10GeneralHistory20230629:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10GeneralHistory20230629:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals false
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $6,000.00
  assertion result.theoretical_taxable_base = $10,000.00
  assertion result.gross_tax = $782.00
```

```catala
#[test]
declaration scope As10SpecialHistory20230630:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10SpecialHistory20230630:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.accumulated_previous_taxable_bases equals $6,000.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $16,000.00
  assertion result.gross_tax = $320.00
```

```catala
#[test]
declaration scope As10GeneralHistory20230630:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10GeneralHistory20230630:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.accumulated_previous_taxable_bases equals $6,000.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals false
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $16,000.00
  assertion result.gross_tax = $1,292.00
```

```catala
#[test]
declaration scope As10SpecialHistory20230701:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10SpecialHistory20230701:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.accumulated_previous_taxable_bases equals $6,000.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $16,000.00
  assertion result.gross_tax = $320.00
```

```catala
#[test]
declaration scope As10GeneralHistory20230701:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10GeneralHistory20230701:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.accumulated_previous_taxable_bases equals $6,000.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals false
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $16,000.00
  assertion result.gross_tax = $1,292.00
```

```catala
#[test]
declaration scope As10SpecialHistory20160629:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10SpecialHistory20160629:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $0.00
  assertion result.theoretical_taxable_base = $10,000.00
  assertion result.gross_tax = $200.00
```

```catala
#[test]
declaration scope As10SpecialHistory20160630:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10SpecialHistory20160630:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $6,000.00
  assertion result.theoretical_taxable_base = $16,000.00
  assertion result.gross_tax = $320.00
```

```catala
#[test]
declaration scope As10SpecialHistory20160701:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationScale

scope As10SpecialHistory20160701:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document_in_time equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.cash_or_article_12_assets equals true
  definition result.source_and_delivery_proven equals true
  definition result.additional_decennial_bases equals $6,000.00
  assertion result.theoretical_taxable_base = $16,000.00
  assertion result.gross_tax = $320.00
```

## IsdAsturiasDonationTariff

```catala
#[test]
declaration scope As10GiftState:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationTariff

scope As10GiftState:
  definition result.reduced_taxable_base equals $100.00
  definition result.theoretical_taxable_base equals $400.00
  definition result.gross_tax equals $100.00
  definition result.state_coefficient equals 1.05
  definition result.state_excess_reduction equals $5.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.current_tax_exact = 25.0
  assertion result.tax_liability = $25.00
```

```catala
#[test]
declaration scope As10GiftZero:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationTariff

scope As10GiftZero:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  definition result.state_coefficient equals 1.05
  definition result.state_excess_reduction equals $0.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.current_tax_exact = 0.0
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope As10ExcessFloor:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationTariff

scope As10ExcessFloor:
  definition result.reduced_taxable_base equals $100.00
  definition result.theoretical_taxable_base equals $400.00
  definition result.gross_tax equals $100.00
  definition result.state_coefficient equals 1.05
  definition result.state_excess_reduction equals $110.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.current_tax_exact = 0.0
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope As10FractionalGift:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationTariff

scope As10FractionalGift:
  definition result.reduced_taxable_base equals $2.00
  definition result.theoretical_taxable_base equals $5.00
  definition result.gross_tax equals $0.01
  definition result.state_coefficient equals 1.05
  definition result.state_excess_reduction equals $0.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.current_tax_exact = 0.0042
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope As10GiftThird:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationTariff

scope As10GiftThird:
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1.00
  definition result.state_coefficient equals 1.05
  definition result.state_excess_reduction equals $0.05
  assertion result.multiplier_coefficient = 1.05
  assertion result.current_tax_exact = 1.0 / 3.0
  assertion result.tax_liability = $0.33
```

## IsdAsturiasDonationSettlement

```catala
#[test]
declaration scope As10SettlementHalfCent:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationSettlement

scope As10SettlementHalfCent:
  definition result.current_tax_exact equals 10.005
  definition result.state_deductions equals $1.00
  assertion result.net_tax = $9.01
```

```catala
#[test]
declaration scope As10SettlementExhausted:
  output result scope Isd_asturias_tariff.IsdAsturiasDonationSettlement

scope As10SettlementExhausted:
  definition result.current_tax_exact equals 10.005
  definition result.state_deductions equals $11.00
  assertion result.net_tax = $0.00
```
