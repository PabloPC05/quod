"""Verificación local de los artefactos publicados. No requiere checkout de Quod."""
from pathlib import Path
import csv, json, hashlib
root=Path(__file__).resolve().parent
def read(name):
    return json.loads((root/name).read_text())
def events(name):
    return [json.loads(row) for row in (root/name).read_text().splitlines()]
def hashed(folder,key):
    obj=read(f"{folder}/{key}.json")
    raw=json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
    assert hashlib.sha256(raw).hexdigest()==key
    return obj

def audit():
    if not __debug__:
        raise RuntimeError("Usa python3 sin -O")
    population=read("cohort.json")
    ids={u["unit"] for u in population["units"]}
    assert len(ids)==len(population["units"])==20
    attempts={a["attempt_id"]:a for a in read("attempts.json")}
    assert len(attempts)==len(read("attempts.json"))
    seen=set()
    integrated=set()
    first=set()
    head=read("versions.json")["base"]
    for phase in read("versions.json")["runs"]:
        log=events(phase+".jsonl")
        assert log[-1]["command"]=="drain"
        for event in log:
            for r in event.get("results",[]):
                uid=r["unit_id"]
                assert uid in ids and uid not in integrated
                aid=r["attempt_id"]
                a=attempts[aid]
                assert a["unit_id"]==uid and a["log"]==phase and aid not in seen
                seen.add(aid)
                if phase=="live" and not any(attempts[k]["unit_id"]==uid for k in seen-{aid}) and r["ok"]:
                    first.add(uid)
                if not r["ok"]:
                    assert "integration" not in r and a["outcome"]!="ok"
                    continue
                assert a["outcome"]=="ok"
                h=r["manifest_hash"]
                manifest=hashed("manifests",h)
                gate=hashed("gates",manifest.pop("gate_ref"))
                assert gate==manifest and gate["unit_id"]==uid and gate["base_sha"]==head
                assert gate["tools_sha"]==read("versions.json")["tools"]
                assert gate["checks"]==r["gate"]["checks"]
                assert [c["name"] for c in gate["checks"]]==["changes","scope_contract","repo_check","contracts","typecheck","selective_tests"]
                assert all(c["applicable"] and c["status"]=="pass" for c in gate["checks"])
                assert gate["obligations"][uid]["completeness"]=="complete"
                assert r["integration"]["final_state"]=="FORMALIZED"
                head=gate["candidate_sha"]
                assert head==r["integration"]["integrated_sha"]==r["candidate_sha"]
                integrated.add(uid)
        assert log[-1]["head"]==head and log[-1]["formalized"]==len(integrated)
        if phase=="live":
            automatic=set(integrated)
            print("Primer intento",len(first),"automático",len(automatic),"total",len(ids))
            print("Supera ambos umbrales",len(first)>=population["initial_pass_required"] and len(automatic)>=population["automatic_pass_required"])
    assert seen==set(attempts)
    for replay,original in read("versions.json")["replays"].items():
        rows=events(replay+".jsonl")
        assert [r["command"] for r in rows]==["sync-corpus","drain"]
        assert rows[0]["units_created"]==0 and rows[-1]==events(original+".jsonl")[-1]
    units=list(csv.DictReader((root/"units.csv").open()))
    assert len(units)==20 and {r["unit"] for r in units}==ids
    for row in units:
        uid=row["unit"]
        assert (uid in first)==(row["initial"]=="True")
        assert (uid in automatic)==(row["automatic"]=="True")
        assert (uid in integrated)==(row["state"]=="FORMALIZED")
        sample=[a for a in attempts.values() if a["unit_id"]==uid and a["log"]=="live"]
        assert int(row["baseline_ms"])==sum(a["duration_ms"] for a in sample)
    summary=read("summary.json")
    assert (summary["initial"],summary["automatic"],summary["complete"])==(len(first),len(automatic),len(integrated))
    assert summary["head"]==head
    assert summary["passed"]==(len(first)>=population["initial_pass_required"] and len(automatic)>=population["automatic_pass_required"])
    print("Cierre",len(integrated),"integraciones",head)
    assert integrated==ids
if __name__=="__main__":
    audit()
