import csv
from pathlib import Path
root=Path(__file__).resolve().parent
thresholds=[1e-6,1e-4,1e-6,1e-6]
expected={'experiment1':(600,600,600),'experiment2':(60,60,60),'manual':(780,780,780),'automatic':(680,680,680),'graded':(3927,3867,3627)}
for name, counts in expected.items():
 rows=list(csv.DictReader((root/(name+'.csv')).open()))
 for mult,target in zip([.1,1,10],counts):
  detected=controls=alarms=failures=0
  for r in rows:
   control=r.get('fault',r.get('mutant'))=='Control'
   controls+=control
   if r['execution_ok']!='TRUE':
    failures+=1;continue
   alarm=any(float(r[k])>t*mult for k,t in zip(['objective_error','EBV_error','PEV_error','REL_error'],thresholds))
   if mult==1: assert alarm==(r.get('primary_alarm',r.get('D3_alarm'))=='TRUE')
   alarms+=control and alarm; detected+=(not control) and alarm
  assert detected==target and alarms==0
  print(name,mult,len(rows),controls,detected,failures,alarms)
