"""Public aggregates only. Check both panels against the exact selected modules."""
import json,subprocess,sys
from plan300 import root, read, sha, Path

def report(stage):
    obj=json.loads(subprocess.check_output(["git","-C",sys.argv[1],"show",f"f1e1e96:reports/f300-{stage}.json"]))
    if (obj["revision"],obj["evidence"],obj["stage"],obj["scope"]) != ("7fba948a","mathematical",stage,"one_clause_per_article"):
        raise ValueError(stage)
    return obj["batches"]

def verify():
    dev=report("development")
    final=report("final")
    output={}
    seen=set()
    for l in "abcdef":
        hashes=root/f"hashes_{l}.txt"
        d,b=dev[l],final[l]
        if sha(hashes.read_bytes())!=d["hashes_sha256"] or d["tree"]!=b["tree"]:
            raise ValueError(l)
        rows=read(root/f"public_{l}.json")["units"]
        if len(rows)!=50 or any(x["cases"]!=x["exact"] or not x["exact"] for x in (d,b)):
            raise ValueError(l)
        counts=[0,0]
        for u,line in zip(rows,hashes.read_text().splitlines(),strict=True):
            tag,h,path=line.split()
            result=d["articles"][tag]
            if (tag!=u["id"] or u["unit"] in seen or sha(Path(path).read_bytes())!=h or
                path!="src/f300/2026/"+u["module"].lower()+".catala_en.md" or result["cases"]!=result["exact"] or not result["exact"]):
                raise ValueError(tag)
            seen.add(u["unit"])
            for i,suffix in enumerate(("","_oracle")):
                test=Path("src/f300/tests/test_"+u["module"].lower()+suffix+".catala_en.md")
                count=test.read_text().count("#[test]")
                if count<2:raise ValueError(test)
                counts[i]+=count
        if sum(x["cases"] for x in d["articles"].values())!=d["cases"]:raise ValueError(l)
        output[l]=dict(development=d["cases"],blind=b["cases"],blind_units=b["units"],coder=counts[0],oracle=counts[1])
    return output
if __name__=="__main__":print(json.dumps(verify(),indent=2))
