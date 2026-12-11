> Module Andalucia_company_investment_deduction
> Using Fiscal_types

# W2-AN-09 — Deducción por inversión en acciones y participaciones sociales de constitución o ampliación de capital

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/andalucia.json`, ticket `W2-AN-09`; artículos: Andalucía 20). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `221a885905d3daff382ff2c0a85934c4a0ddb15dc421e12b54803d702584f5a4`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AndaluciaCompanyInvestmentDeduction:
  # Art. 20.1: «una deducción en la cuota íntegra autonómica del impuesto sobre la renta de las
  # personas físicas del 20% de las cantidades invertidas durante el ejercicio en la adquisición
  # de acciones o participaciones sociales como consecuencia de acuerdos de constitución de
  # sociedades o de ampliación de capital», en sociedades anónimas, anónimas laborales, de
  # responsabilidad limitada, limitadas laborales o cooperativas.
  # Art. 20.2: «En todo caso, el límite de deducción aplicable será de 4.000 euros anuales».
  input general_investment_base content money
  # Art. 20.4: «La deducción prevista en este artículo, con los mismos requisitos de los
  # apartados anteriores, será del 50%, con un límite de 12.000 euros, en el caso de sociedades
  # creadas o participadas por universidades o centros de investigación». El límite de 12.000
  # euros es independiente del de 4.000 euros del apartado 2 (ADR 005 §1).
  input university_or_research_center_investment_base content money
  # Art. 20.3 a) a e): participación no superior al 40 por ciento del capital o de los derechos
  # de voto, mantenimiento de tres años, ausencia de funciones ejecutivas o de dirección,
  # escritura pública y domicilio y actividad económica en Andalucía con la plantilla exigida:
  # hechos acreditados del llamador (ADR 003 §4.2).
  input requirements_met content boolean
  # Los dos sumandos se arrastran en `decimal`, cada uno con su tope, y se convierten a `money`
  # una sola vez en la salida (ADR 003 §3.d.1 y ADR 005 §1).
  internal general_deduction content decimal
  internal university_or_research_center_deduction content decimal
  output company_investment_deduction content money
```
