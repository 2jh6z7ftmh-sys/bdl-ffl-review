import csv
SRC="../../../Claude Memory/data/games_1990_2026.csv"
def load():
  rows=list(csv.DictReader(open(SRC)))+list(csv.DictReader(open("wk10_12.csv")))
  for r in rows:
    for k in ('owner_a','owner_b'):
      if r[k]=='Chewy' and int(r['year'])<=2002: r[k]='Chad'
  rows.sort(key=lambda r:(int(r['year']),int(r['week'])))
  return rows
def series(rows,a,b):
  out=[]
  for r in rows:
    if {r['owner_a'],r['owner_b']}!={a,b}: continue
    sa=float(r['score_a']);sb=float(r['score_b'])
    if r['owner_a']!=a: sa,sb=sb,sa
    o='W' if sa>sb else 'L' if sa<sb else 'T'
    out.append(dict(y=int(r['year']),w=int(r['week']),t=r['type'],o=o,a=sa,b=sb,ph=r['placeholder']=='1'))
  return out
