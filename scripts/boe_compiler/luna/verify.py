"""Verify retained evidence without contacting any model."""
import json
from pathlib import Path
from experiment import digest, schema, transpile, validate

root=Path(__file__).parent/"evidence"
summary=json.loads((root/"control/summary.json").read_text())
assert len(summary["rows"])==12
for row in summary["rows"]:
    article=root/"evaluation"/row["region"]
    source=json.loads((article/"source.json").read_text())
    body=(article/"article.md").read_text()
    raw=Path(source["local_path"]).read_bytes()
    assert digest(raw)==source["sha256"] and digest(body.encode())==source["article_sha256"]
    assert body in raw.decode()
    folder=article/(row["method"]+"-"+str(row["attempt"]))
    turn=json.loads((folder/"turn.json").read_text())
    assert turn["prompt"].endswith(body)
    assert turn["usage"]=={key:row[key] for key in ("tokens_in","tokens_out")}
    code=turn["answer"]
    if row["method"]=="ir":
        ir=json.loads(code)
        validate(ir,schema)
        try:
            model,code=transpile(body,ir)
        except ValueError as exc:
            assert str(exc)==row["rejection"] and not (folder/"candidate.catala_en.md").exists()
            continue
    assert (folder/"candidate.catala_en.md").read_text()==body+"\n\n"+code+"\n"
    assert all(c["exit"]!=0 for c in json.loads((folder/"checks.json").read_text()).values())
    control=root/"control"/(article.name+"-"+folder.name)
    checks=json.loads((control/"checks.json").read_text())
    assert row["replay"]=={k:v["exit"] for k,v in checks.items()}
    for c in checks.values():
        assert c["cases"]==len(json.loads((article/"oracle.json").read_text()))
        assert bool(c["exit"]) or "100 %" in c["tail"]
print("12 turns verified")
