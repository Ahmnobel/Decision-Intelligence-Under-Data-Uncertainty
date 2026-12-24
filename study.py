"""Vintage-aware audit of Australian mean dwelling price changes. Python 3.10+."""
import csv
import json
from pathlib import Path
from statistics import median, mean

ROOT = Path(__file__).resolve().parent
REGIONS = 'NSW VIC QLD SA WA TAS NT ACT AUSTRALIA'.split()
QUARTERS = [f'{i//4}Q{i%4+1}' for i in range(2022*4+2,2026*4+3)]


def load():
    data = {}
    with (ROOT/'vintages.csv').open(newline='') as file:
        for row in csv.DictReader(file):
            key = row['vintage'], row['region']
            if key in data:
                raise ValueError(f'Duplicate {key}')
            levels = [int(row[f'{k}_aud']) for k in ['lag2','lag1','current']]
            if any(v <= 0 or v % 100 for v in levels):
                raise ValueError(f'Invalid price {key}')
            data[key] = levels
    if set(data) != {(q,r) for q in QUARTERS for r in REGIONS}:
        raise ValueError('Incomplete panel or unexpected key')
    return data


def compare(q, region, a, b, c, d):
    # a,b are the prior and current quarter in the original publication.
    # c,d are the same quarters in the next publication.
    return dict(quarter=q, region=region, prior_first=a, current_first=b,
                prior_next=c, current_next=d, first_pct=100*(b-a)/a,
                next_pct=100*(d-c)/c, current_revision=d-b, prior_revision=c-a,
                change_revision=(d-c)-(b-a), reversal=int((b-a)*(d-c)<0))


def pairs(data):
    return [compare(q,r,*data[q,r][1:],*data[n,r][:2])
            for q,n in zip(QUARTERS,QUARTERS[1:]) for r in REGIONS]


def report(rows):
    sub = [r for r in rows if r['region']!='AUSTRALIA']
    def stats(label, group):
        count = sum(r['reversal'] for r in group)
        return f'{label}: {count}/{len(group)} ({100*count/len(group):.1f}%)' if group else label+' no calls'
    out = [stats('Eight jurisdictions',sub)]
    for region in REGIONS:
        out.append(stats(region,[r for r in rows if r['region']==region]))
    out.append('Median absolute growth revision (pp): %.3f' % median(abs(r['first_pct']-r['next_pct']) for r in sub))
    out.append('Exact zero changes (either release): '+str(sum(0 in (r['first_pct'],r['next_pct']) for r in sub)))
    for threshold in [0,.25,.5,1,1.5,2,3]:
        out.append(stats(f'Absolute initial change > {threshold}%', [r for r in sub if abs(r['first_pct'])>threshold]))
    for key in ['quarter','region']:
        rates = [mean(r['reversal'] for r in sub if r[key]!=v) for v in set(r[key] for r in sub)]
        out.append(f'Omit one {key}: {min(rates):.1%} to {max(rates):.1%}')
    groups = [[r for r in rows if r['quarter']==q] for q in QUARTERS[:-1]]
    out.append('Quarters with local reversal and unchanged national direction: '+str(sum(
        any(r['reversal'] for r in g[:-1]) and g[-1]['first_pct']*g[-1]['next_pct']>0 for g in groups)))
    return '\n'.join(out)


def build():
    rows = pairs(load())
    with (ROOT/'comparisons.csv').open('w',newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    summary = report(rows)
    (ROOT/'results.txt').write_text(summary+'\n', encoding='utf8')
    template = (ROOT/'explorer.template.html').read_text(encoding='utf8')
    (ROOT/'index.html').write_text(template.replace('/*DATA*/[]',json.dumps(rows)),encoding='utf8')
    print(summary)


if __name__ == '__main__':
    build()
