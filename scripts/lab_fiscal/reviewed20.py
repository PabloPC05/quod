"""Reviewed second pass. Keep the two original attempts unchanged."""
from grammar20 import body,dec,num,re

def review(u,raw,t,impl):
    a,d=body(raw),body(t)
    def grab(pat,s=a):
        match=re.search(pat,s,re.I)
        if not match:raise ValueError(pat)
        return match.groups()
    if isinstance(impl,dict):
        if "scale_gross_tax" in impl:
            impl["scale_gross_tax"]=impl["scale_gross_tax"].replace("(decimal of base_amount,","((decimal of base_amount),")
        return impl
    if "ajuar doméstico" in a:
        rate,=grab(r"valorará en el (\w+) por ciento del importe del caudal")
        grab(r"salvo .*valor superior .*inexistencia .*valor es inferior")
        return dict(presumed_value=f"$1.00 * ((decimal of estate_value) * {num(rate)/100:.8f})",
                    needs_review="(absence_proof and valuation_proof and appraisal > $0) or (assigned_value > presumed_value and (absence_proof or (valuation_proof and appraisal < presumed_value)))",
                    household_value=("Money.max of (assigned_value, presumed_value)","needs_review or absence_proof or (valuation_proof and appraisal < presumed_value)","if needs_review or absence_proof then $0 else appraisal"))
    if "mercados de lingotes" in a:
        weight,low,high,tolerance=grab(r"de ([\d,]+) kilogramos.*entre (\d+) y (\d+) onzas.*más de un (\d+) por 100")
        purity,=grab(r"lingotes o láminas de oro de ley igual o superior a (\d+) milésimas",d)
        labels=["kilogramo","gramo","onza","tael","tola"]
        rows=re.findall(r"\| ([\d,]+) \| (kilogramo|gramo|onza|tael|tola)s?\. \|",d)
        if set(labels)!=set(k for _,k in rows):raise ValueError("annex")
        listed=" or ".join(f"(weight_unit = {labels.index(k)+1} and nominal_weight = {dec(q)})" for q,k in rows)
        return dict(listed_weight=listed,
                    accepted_weight=(f"listed_weight and actual_weight >= nominal_weight * {1-num(tolerance)/100:.8f} and actual_weight <= nominal_weight * {1+num(tolerance)/100:.8f}",f"weight_unit = 1 and nominal_weight = {dec(weight)}",f"is_bar and pure_gold >= {dec(low)} and pure_gold <= {dec(high)}"),
                    investment_gold=f"accepted_weight and fineness >= {dec(purity)}")
    if "cuidado de lactante" in a:
        rate,end=grab(r"equivalente al (\d+) por ciento .*en proporción .*cumpla (\w+) meses")
        start,=grab(r"desde que cumpla (\w+) meses",d)
        return dict(expired=f"reference_date >= (Date.add_round_down of birth_date, {int(num(end))} month)",
                    needs_review=f"reference_date < (Date.add_round_down of birth_date, {int(num(start))} month) or regular_minutes <= 0 or current_minutes > regular_minutes",
                    daily_subsidy=f"if needs_review or expired then $0 else $1.00 * ((decimal of daily_base) * {num(rate)/100:.8f} * (decimal of (regular_minutes - current_minutes)) / (decimal of regular_minutes))")
    if "cuota íntegra del impuesto" in a:
        rate,=grab(r"bonificación del (\d+) %")
        grab(r"agotase .*?otras deducciones",d)
        grab(r"suspendid[oa]",d)
        return dict(suspended="true",ordinary_rebate=f"$1.00 * ((decimal of gross_tax) * {num(rate)/100:.8f})",
                    rebate=("ordinary_rebate","suspended","Money.max of ($0, ordinary_rebate - solidarity_tax)"),
                    remaining_deductions=("other_deductions","suspended and solidarity_tax > ordinary_rebate","Money.max of ($0, other_deductions - (solidarity_tax - ordinary_rebate))"))
    if "nulo todo pacto" in a:
        grab(r"individual o colectivo.*prima o parte de cuota .*alterar las bases de cotización")
        return dict(payment_invalid="agreement_kind > 0 and (premium_shift > $0 or contribution_shift > $0)",
                    base_invalid="agreement_kind > 0 and base_clause and agreed_base != recorded_base",
                    void_agreement="payment_invalid or base_invalid")
    if "último día del período impositivo" in a:
        grab(r"ejercicio económico.*extinga.*extranjero.*no sujeción.*tipo de gravamen.*régimen tributario distinto",d)
        length,=grab(r"no excederá de (\d+) meses",d)
        expr=f"let cap_date equals (Date.add_round_down of period_start, {length} month) - 1 day in\n    let close_date equals if financial_close < cap_date then financial_close else cap_date in\n    "
        dates=[("dissolved","dissolution_date"),("moved_abroad","move_date"),("(form_changed and not still_subject) or (legal_change and (old_rate != new_rate or old_regime != new_regime))","change_date")]
        prev="close_date"
        for i,(cond,event) in enumerate(dates):
            expr+=f"let stop_{i} equals if ({cond}) and {event} < {prev} then {event} else {prev} in\n    "
            prev=f"stop_{i}"
        return dict(period_end=expr+prev,accrual_date="period_end")
    raise ValueError(u["id"])
