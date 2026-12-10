# Matriz de cobertura normativa — LIRPF (Ley 35/2006, 2026)

Estados: `pendiente` | `en_curso` | `auditado` | `validado_aeat` | `no_computacional`

| Norma | Artículo | Descripción | Módulo Catala | Estado | Golden AEAT | Notas |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| LIRPF | Art. 4.2 y 4.3 | Ámbito de aplicación y regímenes forales | `src/core/fiscal_types.catala_en.md` | `en_curso` | 0 | Enumeraciones de territorio (ADR 001) |
| LIRPF | Art. 12 | Período impositivo y devengo (regla general) | `src/core/fiscal_types.catala_en.md` | `en_curso` | 0 | `TaxPeriod`: período = año natural y devengo 31-12 |
| LIRPF | Art. 13 | Período impositivo inferior al año natural | `src/core/fiscal_types.catala_en.md` | `en_curso` | 0 | `TaxPeriod`: excepción por fallecimiento |
| LIRPF | Art. 17 | Rendimientos íntegros del trabajo | — | `pendiente` | 0 | Fase 1 |
| LIRPF | Art. 19 | Rendimiento neto y gastos deducibles | — | `pendiente` | 0 | Fase 1 |
| LIRPF | Art. 20 | Reducción por rendimientos del trabajo | — | `pendiente` | 0 | Fase 1 |
| LIRPF | Art. 48 | Base imponible general | — | `pendiente` | 0 | Fase 1 |
| LIRPF | Art. 50 | Base liquidable general y del ahorro | — | `pendiente` | 0 | Fase 1 |
| LIRPF | Art. 57 | Mínimo del contribuyente | `src/lirpf/2026/minimo_personal.catala_en.md` | `en_curso` | 1 | Pendiente `clerk` + texto literal BOE; 1A debe tomar la edad de `CompletedAge` con `TaxPeriod.accrual_date` |
| LIRPF | Art. 61.3.ª | Circunstancias personales a la fecha de devengo | `src/core/fiscal_types.catala_en.md` | `en_curso` | 0 | `CompletedAge`; el resto del art. 61 corresponde a 1C |
| LIRPF | Art. 63 | Escala general del impuesto (estatal) | — | `pendiente` | 0 | Fase 1 |
