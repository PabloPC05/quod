"""Generate first drafts without loading the oracle. Persist each response immediately."""
import concurrent.futures
from engine import *
def items():
    for row in json.loads((HERE/"cohort.json").read_text())["units"]:
        body=(HERE/"articles"/(row["id"]+".md")).read_bytes()
        assert digest(body)==row["article_sha256"]
        for method in (("direct","ir") if int(row["id"][1:])%2 else ("ir","direct")):
            yield row["id"],method,body.decode()

def turn(root,item,n=1,feedback=""):
    key,method,body=item
    folder=root/key/f"{method}-{n}"
    folder.mkdir(parents=True)
    start=time.monotonic()
    stage="transport"
    try:
        raw=ask(body,method,feedback,folder)
        if "failure" in raw:
            raise ValueError(raw["failure"])
        stage="rejected"
        status=render(body,method,raw["answer"],folder)
        result=dict(status=status)
    except Exception as exc:
        result=dict(status=stage,error=str(exc)[:500])
    result.update(seconds=time.monotonic()-start)
    save(folder/"generation.json",result)
    print(key,method,n,result["status"],round(result["seconds"],1),flush=True)
    return result

if __name__=="__main__":
    root=Path(sys.argv[1]).resolve()
    root.mkdir()
    start=time.time()
    save(root/"start.json",{"start":start})
    with concurrent.futures.ThreadPoolExecutor(5) as pool:
        list(pool.map(lambda item:turn(root,item),items()))
    save(root/"initial.json",{"elapsed":time.time()-start})
