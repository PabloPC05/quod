"""Conservative templates dispatched on operative language, never on IDs or expected outputs."""
import re
from decimal import Decimal as D
from raw20 import root,contracts,metadata,text,digest,Path,json,time
numbers="cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce".split()
def num(s):
    return D(numbers.index(s)) if s in numbers else D(s.replace(".","").replace(",","."))
def dec(s):
    return format(num(s),".8f")
def eur(s):
    return f"${num(s):,.2f}"
def body(t):
    return " ".join(x for x in t.splitlines() if x and not x.startswith(("#",">","Dependencia")))
def grammar(article,all_text):
    a=body(article)
    d=body(all_text)
    def grab(pat,s=a):
        match=re.search(pat,s,re.I)
        if not match:raise ValueError(pat)
        return match.groups()
    if "Porción de la BI" in a and "escala de tarifas" in a:
        rows=re.findall(r"\| ([\d.,]+) y ([\d.,]+) \| ([\d.,]+) por 100 \|",a)
        end,last=grab(r"Más de ([\d.,]+) \| ([\d.,]+) por 100")
        if not rows or rows[-1][1]!=end:raise ValueError("table")
        rate=f"{num(last)/100:.8f}"
        for _,high,r in reversed(rows):
            rate=f"if base_amount <= {eur(high)} then {num(r)/100:.8f} else ({rate})"
        terms=[]
        prev=D(0)
        for low,high,r in rows:
            if num(low)!=(prev+D(".01") if prev else prev) or num(high)<=prev:raise ValueError("gap")
            terms.append(f"(Decimal.max of (0.0, (Decimal.min of (decimal of base_amount, {dec(high)})) - {prev:.2f})) * {num(r)/100:.8f}")
            prev=num(high)
        terms.append(f"(Decimal.max of (0.0, (decimal of base_amount) - {prev:.2f})) * {num(last)/100:.8f}")
        return dict(applicable_rate=f"if casino_game then ({rate}) else 0.0",scale_gross_tax="if casino_game then $1.00 * ("+" + ".join(terms)+") else $0")
    if "vehículo particular en comisión de servicio" in a:
        rates=dict((kind,dec(q)) for q,kind in re.findall(r"([\d,]+) euros por kilómetro recorrido por el uso de (\w+)",a))
        if set(rates)!={"automóviles","motocicletas"}:raise ValueError("vehicle")
        return dict(covered="service_assignment and private_vehicle and (vehicle_kind = 1 or vehicle_kind = 2)",
                    kilometre_rate=f"if covered then (if vehicle_kind = 1 then {rates['automóviles']} else {rates['motocicletas']}) else 0.0",
                    allowance="$1.00 * (distance * kilometre_rate)")
    if "obligaciones frente a tercero" in a:
        r,=grab(r"no podrán exceder .*?del ([\d,]+) por ciento del activo")
        grab(r"No se tendrán en cuenta .*adquisición .*hasta la liquidación .*beneficiarios hasta .*pago")
        return dict(excluded_debt="(if purchase_settled then $0 else purchase_debt) + (if benefit_paid then $0 else benefit_debt)",
                    counted_debt="other_debt + purchase_debt + benefit_debt - excluded_debt",
                    debt_limit=f"$1.00 * ((decimal of fund_assets) * {num(r)/100:.8f})",
                    exceeded=f"(decimal of counted_debt) > (decimal of fund_assets) * {num(r)/100:.8f}")
    if "mínimo exento" in a:
        q,=grab(r"obligación personal .*residen habitualmente en las Illes Balears .*importe de ([\d.]+) de euros")
        return dict(applicable="habitual_residence = 1",exempt_minimum=f"if applicable then {eur(q)} else $0",reduced_base="Money.max of ($0, taxable_base - exempt_minimum)")
    if "Quedan exentos" in a:
        q,=grab(r"normativa estatal .*rifas y tómbolas .*sin fines lucrativos .*no exceda de ([\d.,]+) euros")
        return dict(regional_exemption=f"(game_kind = 1 or game_kind = 2) and nonprofit and prize_value <= {eur(q)}",needs_review="not regional_exemption")
    if "Las multas de hasta" in a:
        q,q2=grab(r"hasta ([\d.,]+) euros .*Organismos competentes .*superior a ([\d.,]+) euros .*Consejo")
        if q!=q2:raise ValueError("gap")
        return dict(executive_body=f"fine_amount <= {eur(q)}",council=f"fine_amount > {eur(q)}")
    if "peso de los residuos" in a or "entrega de residuos" in a:
        y,=grab(r"Desde el 1 de enero de (\d+) quedan suspendidas .*?eliminación de residuos",d)
        facts=dict(suspended=f"(Date.get_year of delivery_date) >= {y}",taxable_event="landfill_in_region and for_disposal and delivered")
        if "toneladas métricas" in a:
            facts.update(nominal_base="if taxable_event then weight / 1000.0 else 0.0",effective_base=("nominal_base","suspended","0.0"))
        else:
            facts.update(accrued=("taxable_event","suspended","false"),accrual_date="delivery_date",accrual_second="delivery_second")
        return facts
    if "durante los" in a and "mantenimiento" in a:
        length,=grab(r"durante los (\w+) años siguientes")
        grab(r"salvo que .*?fallezca")
        grab(r"actos de disposición .*?operaciones societarias .*?minoración sustancial",d)
        grab(r"expropiación forzosa.*?resolución judicial .*?disposición legal .*?fuerza mayor",d)
        origin="deceased_on" if "muerte del causante" in a else "gift_date"
        transfer=""
        if "a título gratuito" in a:
            grab("Generalitat .*?ente local territorial")
            transfer=" or (loss_kind = 1 and gratuitous and (recipient = 1 or recipient = 2))"
        died="(owner_died and death_date <= reference_date and death_date <= deadline)"
        loss="(loss_kind > 0 and loss_date <= reference_date and loss_date <= deadline)"
        risk="(transaction_kind > 0 and substantial_risk and transaction_date <= reference_date and transaction_date <= deadline)"
        exempt=f"({loss} and (loss_kind >= 2{transfer}))"
        ordinary=f"({loss} and loss_kind = 1)"
        if transfer:ordinary=f"({ordinary} and not (gratuitous and (recipient = 1 or recipient = 2)))"
        review=f"reference_date < {origin} or (owner_died and death_date < {origin}) or (loss_kind > 0 and loss_date < {origin}) or (transaction_kind > 0 and transaction_date < {origin}) or ({died} and (({ordinary} and loss_date <= death_date) or ({risk} and transaction_date <= death_date))) or ({exempt} and {risk} and transaction_date <= loss_date)"
        return dict(deadline=f"Date.add_round_down of {origin}, {int(num(length))} year", needs_review=review,
                    exception_applies=(f"{died} or {exempt}","needs_review","false"),
                    breach=(f"{ordinary} or {risk}","exception_applies or needs_review","false"),
                    pending=("reference_date < deadline","needs_review or breach or exception_applies","false"),
                    maintained=("reference_date >= deadline or exception_applies","needs_review or breach","false"))
    raise ValueError("unsupported")
