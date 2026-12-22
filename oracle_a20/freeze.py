"""Construye únicamente pruebas de contrato desde la selección pública y el BOE fijado."""
from decimal import Decimal as D, ROUND_HALF_UP
import json,sys,re
from pathlib import Path
from hashlib import sha256
root=Path(__file__).resolve().parent
contract=Path(sys.argv[1]).read_bytes()
assert sha256(contract).hexdigest()=='27c36a116c87f2769f22665d09802d489df524773da08191f0c986f90fc6ac21'
def cents(n):
 return int(D(n.replace('.','').replace(',','.'))*100) if n not in ('','-') else 0
def rounded(n,d=10000):
 return (2*n+d)//(2*d)
def lit(x,t):
 if t=='money':return f'${x//100}.{x%100:02}'
 if t=='decimal':return f'{x//10000}.{x%10000:04}'
 return str(x).lower()
def case(*xs):
 name=f"Oracle_{u['scope']}_{len(cases)+1}"
 lines=['#[test]',f'declaration scope {name}:',f"  output result scope {u['module']}.{u['scope']}",'',f'scope {name}:']
 for i,(x,f) in enumerate(zip(xs,u['inputs']+u['outputs'],strict=True)):
  a,b=('definition','equals') if i<len(u['inputs']) else ('assertion','=')
  lines.append(f"  {a} result.{f['name']} {b} {lit(x,f['type'])}")
 cases.append('\n'.join(lines))
for j,u in enumerate(json.loads(contract)['units'],1):
 s=(root.parent/u['source']).read_bytes()
 assert sha256(s).hexdigest()==u['source_sha256']
 a,b=u['lines']
 body='\n'.join(s.decode().splitlines()[a-1:b]).strip()
 assert body==u['text']
 cases=[]
 if j==19:continue
 if j in [1,2,3,4,6,7,8]:
  rows=[]
  for line in body.splitlines():
   if re.match(r'^\| (?:\d|- )',line):
    lo,q,_,rate=map(str.strip,line.strip('|').split('|'))
    rows.append((cents(lo),cents(q),cents(rate)))
  assert len(rows)=={1:11,2:8,3:5,4:16,6:8,7:16,8:8}[j]
  for i,(lo,q,r) in enumerate(rows):
   if i:
    prev,charge,rate=rows[i-1]
    case(lo-1,charge+rounded((lo-prev-1)*rate))
   for excess in [0,1,12345]:
    case(lo+excess,q+rounded(excess*r))
 elif j==5:
  for age,g,red in [(0,1,50000),(16,1,50000),(17,1,50000),(18,1,43750),(19,1,37500),(20,1,31250),(21,2,25000),(22,2,25000)]:
   case(1,0,age,g,red*100)
  for rel,d,g,red in [(2,0,2,25000),(3,0,2,25000),(4,2,3,8000),(4,3,3,8000),(4,4,4,1000),(4,5,4,1000),(5,0,3,8000),(6,0,3,8000),(7,0,4,1000)]:
   case(rel,d,30,g,red*100)
 elif j in [9,10,11,12]:
  low,high={9:(72000,400000),10:(125000,225000),11:(275000,650000),12:(48000,300000)}[j]
  def disability(acq,k,d,kin,p,amount):
   case(acq,k,d,kin,*([p] if j==12 else []),amount*100,amount*100+kin)
  disability(1,0,0,0,True,0)
  for k in (1,2,3):
   mid=high if k==2 and j==12 else low
   for d,amt in [(0,0),(3200,0),(3299,0),(3300,mid),(3301,mid),(3400,mid),(6400,mid),(6499,mid),(6500,high),(6501,high),(6600,high),(10000,high)]:
    disability(1,k,d,2500000 if k==1 else 0,True,amt)
   disability(2,k,6500,0,True,0)
   if j==12:disability(1,k,6500,2500000,False,0)
 elif j in [13,20]:
  bounds=[50000000,200000000,400000000] if j==13 else [40267811,200738043,402077098]
  grid=[0]+[v+delta for v in bounds for delta in [-1,0,1,2]]
  for w in grid:
   band=sum(w>v for v in bounds)
   if j==13:
    for group,r in enumerate([ [10000,11000,11500,12000][band]]*2+[15882,20000],1):
     case(12345,w,group,rounded(12345*r))
   else:
    r=[0,200,300,400][band]
    case(1,1,w,[10000,10500,11000,12000][band],12345,r,rounded(12345*r))
  if j==13:case(0,0,3,0)
  else:
   for acq,g,r in [(1,2,10000),(1,3,15882),(1,4,20000),(2,1,10000),(2,2,10000),(2,3,15882),(2,4,20000)]:
    case(acq,g,0,r,12345,r,rounded(12345*r))
 elif j==14:
  for x in [0,1,49,50,51,1234567]:
   case(x,100,rounded(x,100))
  case(10000,150,150)
 elif j==15:
  for args in [(0,2500,0,0,0),(10000,2500,0,0,2500),(10000,2500,2,0,2501),(10003,2500,0,1,2501),(10000,2500,0,10000,0),(20000,2000,0,0,4000)]:
   case(*args)
 elif j in [16,17]:
  for args in [(0,0,0,0,0),(10000,0,0,10000,10000),(10000,10000,0,0,0),(10000,0,10000,10000,0),(10000,1999,8001,8001,0),(10000,1999,8000,8001,1),(10000,1999,1500,8001,6501)]:
   case(*args)
 elif j==18:
  for r in range(1,5):
   for doc,obj,other in [(1,1,0),(2,2,4)]:
    case(True,doc,obj,r,other,12350,30,100,154)
  for args in [(False,1,1,1,0),(True,3,1,1,0),(True,1,3,1,0),(True,1,1,0,0),(True,1,1,5,0)]+[(True,1,1,1,v) for v in (1,2,3)]:
   case(*args,12350,30,0,30)
  case(True,1,1,1,0,0,30,100,30)
 assert cases
 path=root/f"test_{u['module'].lower()}_oracle.catala_en.md"
 path.write_text(f"> Using {u['module']}\n\n```catala\n"+'\n\n'.join(cases)+'\n```\n')
 print(u['id'],len(cases))
