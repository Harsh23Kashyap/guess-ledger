"""Independent finite target-set construction; no analytical bound import."""
import itertools,json
from study import bounds, compatible
from pathlib import Path
checked=0
for n in range(1,9):
 universe=set(range(n))
 sets=[set(i for i in range(n) if mask&(1<<i)) for mask in range(1<<n)]
 for endpoint in (4,12):
  for count in range(n+1):
   observed=[s for s in sets if len(s)==count]
   for budget in range(1,13):
    attainable=set()
    for at_endpoint in observed:
     for at_budget in sets:
      valid=(at_budget<=at_endpoint if budget<endpoint else at_endpoint<=at_budget if budget>endpoint else at_budget==at_endpoint)
      if valid:attainable.add(len(at_budget))
    expected=set(range(0,count+1)) if budget<endpoint else set(range(count,n+1)) if budget>endpoint else {count}
    assert attainable==expected,(n,count,endpoint,budget)
    assert bounds(n,count,endpoint,budget)==(min(attainable),max(attainable))
    checked+=1
p=Path('results/results.json');d=json.loads(p.read_text());assert d['control']['compatible_success_counts']==[16];assert d['mnemonic']['compatible_success_counts']==[6]
print(checked,'target-set feasibility checks passed; rounded count reconstruction checked separately.')
