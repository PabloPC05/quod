"""Synthetic operator check with two limits and an age gate."""
from engine import *
import tempfile
body="El 12,5 % sobre 400 euros con límite de 30 euros y edad inferior a 40 años."
ir=dict(status="partial",rate="12,5",rate_quote="El 12,5 %",base_cap="400",base_cap_quote="sobre 400 euros",
        benefit_cap="30",benefit_cap_quote="límite de 30 euros",evidence=[],
        guards=[dict(fact="completed_age",operator="<",value="40",quote="inferior a 40 años")])
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/"sample.catala_en.md"
    render(body,"ir",json.dumps(ir),Path(d))
    p.write_text((Path(d)/"candidate.catala_en.md").read_text())
    for age,tax in ((39,"30.00"),(40,"0.00")):
        x=subprocess.check_output(["catala","interpret","-s","Benefit","--input",
            json.dumps(dict(base_amount=700,completed_age=age,net_wealth=0)),p],text=True)
        assert "$"+tax in x,x
for invalid in ("12","13"):
    try:transpile(body,dict(ir,rate=invalid))
    except ValueError:continue
    raise AssertionError(invalid)
