"""Run with Python 3 to rebuild the LaTeX comparison rows from reported Dice percentages."""
import csv
from decimal import Decimal as D
from pathlib import Path
root=Path(__file__).resolve().parent
with (root/'sequence_scores.csv').open() as f:
 rows=list(csv.reader(f))[1:]
out=[]
for name,key,year,tab,*v in rows:
 x=list(map(D,v))
 assert len(x)==9 and all(0<=n<=100 for n in x)
 diff=[x[i%3]-x[i] for i in range(3,9)]
 assert diff[0]>diff[1]>diff[2] and diff[5]>diff[3]
 print(name,*diff)
 out.append(' & '.join([name+' ~'+chr(92)+'cite{'+key+'}',year]+v[:3]+['$'+str(n)+'$' for n in diff])+' '+chr(92)*2)
with (root/'dice.csv').open() as f:
 data=dict((r[0],list(map(D,r[1:]))) for r in list(csv.reader(f))[1:])
assert sum([data[k] for k in ('F + T1c + T1 + T2','F + T1 + T2','T1c + T1 + T2')],[])==list(map(D,rows[1][4:]))
(root/'rows.tex').write_text(chr(10).join(out)+chr(10))
