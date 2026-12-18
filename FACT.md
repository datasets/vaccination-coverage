# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
r=list(csv.DictReader(open('data/vaccination-coverage.csv')))
g=lambda v,y:[x['coverage_pct'] for x in r if x['vaccine']==v and x['area_code']=='GLOBAL' and x['year']==str(y)]
print({v:(g(v,2000),g(v,2010),g(v,2021),g(v,2025)) for v in ('MCV1','MCV2','DTP3','PCV3','HPV')})
print(min(int(x['coverage_pct']) for x in r if x['vaccine']=='MCV1' and x['area_code']=='GLOBAL' and x['year']>='2010'), max(int(x['coverage_pct']) for x in r if x['vaccine']=='MCV1' and x['area_code']=='GLOBAL' and x['year']>='2010'))
print(len(r), sum(1 for x in r if x['coverage_pct']==''), len({x['area_code'] for x in r if x['area_type']=='country'}))
PY
```

Expected: MCV1 71 (2000), 84 (2010), 81 (2021), 84 (2025); range 2010-2025 81-86. MCV2 41 (2010), 77 (2025). DTP3 85 (2025). PCV3 10 (2010) -> 71 (2025). HPV 4 (2010) -> 33 (2025). 51,922 rows, 1,257 empty, 195 countries. "About 95% with two doses" is WHO's stated measles elimination threshold (outside claim).
