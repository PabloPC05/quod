"""Developer cases. Not consumed by any extractor."""
from raw20 import contracts,Path
from decimal import Decimal as D, ROUND_HALF_UP
from datetime import date,timedelta

def fmt(x,t):
    if t=="date":return f"|{x}|"
    if t=="boolean":return str(bool(x)).lower()
    if t=="money":return f"${D(str(x)).quantize(D('.01'),rounding=ROUND_HALF_UP):,.2f}"
    if t=="decimal":return f"{D(str(x)):.8f}"
    return str(x)
def points(*xs,step=".01"):
    return sorted({D(0)}|{D(str(x))+k*D(step) for k in (-1,0,1) for x in xs})

def cases(i):
    if i==1:
        for x in points(2000000,3000000,5000000):
            lo,r,c=next((D(lo),D(r),D(c)) for lo,r,c in [(5000000,".50",1460000),(3000000,".40",660000),(2000000,".30",360000),(0,".18",0)] if x>lo or lo==0)
            yield dict(casino_game=True,base_amount=x),dict(applicable_rate=r,scale_gross_tax=c+(x-lo)*r)
    if i==2:
        for k,r in [(0,0),(1,".26"),(2,".106")]:
            yield dict(service_assignment=True,private_vehicle=True,vehicle_kind=k,distance=11),dict(covered=k!=0,kilometre_rate=r,allowance=D(r)*11)
    if i==3:
        for x in points(5):
            yield dict(fund_assets=100,other_debt=x,purchase_debt=20,benefit_debt=40),dict(excluded_debt=60,counted_debt=x,debt_limit=5,exceeded=x>5)
    if i==4:
        for x in points(3):
            yield dict(estate_value=100,assigned_value=x),dict(household_value=max(x,3))
        yield dict(estate_value=100,absence_proof=True),dict(household_value=0)
    if i==5:
        for x in points(350,430):
            yield dict(weight_unit=1,nominal_weight=12.5,is_bar=True,pure_gold=x,fineness=999),dict(investment_gold=350<=x<=430)
        for x in points(995):
            yield dict(weight_unit=2,nominal_weight=100,actual_weight=100,is_bar=True,fineness=x),dict(investment_gold=x>=995)
        for x in points(98,102):
            yield dict(weight_unit=2,nominal_weight=100,actual_weight=x,is_bar=True,fineness=995),dict(accepted_weight=98<=x<=102)
    if i==6:
        for day in [date(2025,12,1),date(2026,1,1)]:
            for n in [-1,0,1]:
                ref=day+timedelta(days=n)
                yield dict(birth_date="2025-01-01",reference_date=ref,regular_minutes=480,current_minutes=450,daily_base=80),dict(expired=ref>=date(2026,1,1),daily_subsidy=5 if ref<date(2026,1,1) else 0)
    if 7<=i<=12:
        start="gift_date" if i>=11 else "deceased_on"
        end=date(2026,5,5)
        for n in [-1,0,1]:
            args={start:date(2016 if i in (8,9,11) else 2021,5,5),"reference_date":end+timedelta(days=n)}
            yield args,dict(deadline=end,pending=n<0,maintained=n>=0)
            yield dict(args,owner_died=True,death_date="2026-03-01"),dict(exception_applies=True,maintained=True)
            yield dict(args,loss_kind=1,loss_date="2026-03-01"),dict(breach=True)
    if i==13:
        for x in points(50,60):
            yield dict(gross_tax=100,solidarity_tax=x,other_deductions=10),dict(suspended=True,rebate=max(0,50-x),remaining_deductions=max(0,min(10,60-x)))
    if i==14:
        for x in points(3000000):
            yield dict(habitual_residence=1,taxable_base=x),dict(reduced_base=max(0,x-3000000))
    if i==15:
        for x in points(3000):
            yield dict(game_kind=2,nonprofit=True,prize_value=x),dict(regional_exemption=x<=3000)
    if i==16:
        for x in points("150253.03"):
            yield dict(fine_amount=x),dict(council=x>D("150253.03"))
    if i==17:
        for k in [0,1,2]:
            yield dict(agreement_kind=k,premium_shift=1),dict(void_agreement=k>0)
    if i==18:
        for x in [0,1,1000]:
            yield dict(delivered=True,landfill_in_region=True,for_disposal=True,weight=x),dict(nominal_base=D(x)/1000,effective_base=0,suspended=True)
    if i==19:
        for b in [True,False]:
            yield dict(delivered=b,landfill_in_region=True,for_disposal=True),dict(suspended=True,accrued=False,taxable_event=b)
    if i==20:
        for b in [True,False]:
            yield dict(dissolved=b,dissolution_date="2026-06-30",period_start="2026-01-01",financial_close="2026-12-31"),dict(accrual_date="2026-06-30" if b else "2026-12-31")
for i,(u,_) in enumerate(contracts(),1):
    m=u["module"]
    tests=[f"> Using {m}","","```catala"]
    for j,(args,res) in enumerate(cases(i)):
        name=f"Check_{u['scope']}_{j}"
        tests.extend(["#[test]",f"declaration scope {name}:",f"  output result scope {m}.{u['scope']}",f"scope {name}:"])
        for f in u["inputs"]:
            k,t=f["name"],f["type"]
            value=args.get(k,"2026-01-01" if t=="date" else 0)
            tests.append(f"  definition result.{k} equals {fmt(value,t)}")
        for f in u["outputs"]:
            k=f["name"]
            if k in res:tests.append(f"  assertion result.{k} = {fmt(res[k],f['type'])}")
        tests.append("")
    Path("src/full20/tests/test_"+m.lower()+".catala_en.md").write_text("\n".join(tests+["```",""]))
