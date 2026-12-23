"""Readable tables of the 124 weighted rows, made from weights.json.

    python table.py                  check that weights.csv and segments.csv agree with weights.json
    python table.py --write FOLDER   write the two files to FOLDER

weights.csv has one line for each row R_p + g B_q >= T. The columns T, K, L are rounded down to eight significant digits,
and the column T_times_1e45 is exact. segments.csv lists the entries of the two tables of each mixed row, with exact integers.
The files are for reading only. The programs that prove the rows use weights.json.
"""
import csv
import io
import json
import sys
from pathlib import Path

HERE=Path(__file__).resolve().parent

def decimal(n,e):
    """n/10^e, rounded down to eight significant digits."""
    if n==0:
        return '0'
    s=str(n)
    digits=(s+'0'*8)[:8]
    return f'{digits[0]}.{digits[1:]}e{len(s)-1-e}'

def fixed(n,e):
    """n/10^e exactly, for n >= 0."""
    s=str(n).rjust(e+1,'0')
    return (s[:-e]+'.'+s[-e:]).rstrip('0').rstrip('.')

def text(lines):
    out=io.StringIO()
    csv.writer(out,lineterminator='\n').writerows(lines)
    return out.getvalue()

def tables():
    rows=json.loads((HERE/'weights.json').read_text(encoding='utf-8'))
    if len(rows)!=124:
        raise ValueError('wrong number of rows')
    main=[['row','kind','p','q','g','T','h','k','K','L','left_segments','right_segments','T_times_1e45']]
    parts=[['row','p','q','g','table','entry','n','share_times_1e12','intercept_times_1e45']]
    for i,(p,q,g,t,*e) in enumerate(rows,1):
        gg=fixed(g,2)
        if len(e)==2:
            main.append([i,'ordinary',p,q,gg,decimal(t,45),*e,'','','','',t])
            continue
        h,K,L,left,right=e
        main.append([i,'mixed',p,q,gg,decimal(t,45),h,h,decimal(K,12),decimal(L,45),len(left),len(right),t])
        for name,data in [('left',left),('right',right)]:
            for j,entry in enumerate(data,1):
                n,a,b=entry
                parts.append([i,p,q,gg,name,j,n,a,b])
    return {'weights.csv':text(main),'segments.csv':text(parts)}

made=tables()
if len(sys.argv)==3 and sys.argv[1]=='--write':
    for name,s in made.items():
        Path(sys.argv[2],name).write_bytes(s.encode('ascii'))
    print('written:',', '.join(made))
elif len(sys.argv)==1:
    for name,s in made.items():
        if (HERE/name).read_bytes()!=s.encode('ascii'):
            raise ValueError(name+' does not agree with weights.json')
    print('PASS weights.csv and segments.csv agree with the 124 rows of weights.json')
else:
    raise SystemExit('usage: table.py [--write FOLDER]')
