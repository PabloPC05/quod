"""Nonnegative domain properties on the actual Python modules built by clerk test."""
import importlib
import inspect
import os
import sys
from random import Random
from pathlib import Path
import pytest
from plan300 import root, read, sha

build=Path("_build").resolve()
sys.path[:0]=[str(build/"libcatala/python"),str(build/"src/f300/tests/python")]
cases=[]
for l in "abcdef":
    hashes={line.split()[0]:line.split()[1:] for line in (root/f"hashes_{l}.txt").read_text().splitlines()}
    for u,p in zip(read(root/f"public_{l}.json")["units"],read(root/f"{l}.json"),strict=True):
        cases.append(pytest.param(u,p["kind"],*hashes[u["id"]],id=u["id"]))

@pytest.mark.parametrize("u,kind,digest,path",cases)
def test_clause(u,kind,digest,path):
    assert os.environ["QUOD_FUZZ_PROFILE"]=="fast"
    assert sha(Path(path).read_bytes())==digest
    module=u["module"]
    m=importlib.import_module("test_"+module.lower()+"."+module)
    (fn,)=[obj for _,obj in inspect.getmembers(m,inspect.isfunction) if obj.__module__==m.__name__]
    arg=getattr(m,u["scope"]+"In")
    out=u["outputs"][0]
    def run(x,on):
        kwargs={"conditions_met_in":m.Bool(on)}
        if kind!="fixed":
            field=u["inputs"][0]
            if field["type"]=="decimal":
                val=m.Decimal(f"{x//100}.{x%100:02d}")
            elif field["type"]=="integer":
                val=m.Integer(x)
            else:
                val=m.Money(x)
            kwargs[field["name"]+"_in"]=val
        result=getattr(fn(arg(**kwargs)),out["name"])
        return bool(result) if out["type"]=="boolean" else int(result)
    rng=Random(u["id"])
    for _ in range(200):
        x=rng.randrange(10**rng.randrange(1,11))
        assert not run(x,False)
        before,after=run(x,True),run(x+1,True)
        if kind=="fixed":
            assert before==after>0
        elif kind=="cap":
            assert 0<=before<=x and before<=after<=before+1
        elif kind in ("lt","le"):
            assert before>=after
        else:
            assert 0<=before<=after
