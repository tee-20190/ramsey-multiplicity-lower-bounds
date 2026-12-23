"""Negative controls: damaged certificates must be rejected for the intended reason.

    python controls.py GROUP      with GROUP one of asymptotic, scalar, flags7, flags8

Each control copies one data file to a temporary folder, changes a few integers, and runs the unchanged programs on the copy.
A rejection counts only if the exit code is 1 and the error output contains the text given here for this control and program.
For the asymptotic programs, whose error texts are general, this text is the source line of the failed test.
Two controls expect more than a rejection:
* flags7 "boundary case" leaves a valid certificate whose smallest gap is 0. It is refused only by the comparison of the
  minimum with the value stated in the paper.
* flags8 "repeated class": recount8.py generates the graphs and does not read the list in the data, so it must still accept.
These are tests of the listed changes only.
"""
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

FINITE=Path(__file__).resolve().parent.parent
PSD='matrix not positive semidefinite'
PSD8='matrix not shown to be positive semidefinite'
POINT='pointwise inequality fails'
SCALAR='scalar inequality not proved'
POLY='polynomial inequality not proved'
STATED='minimum differs from the stated value'
ACCEPT=None

# --- order seven flag data

def not_psd(d):
    """A diagonal entry becomes negative."""
    d['claims']['57']['squares'][0][2][0][0]=-1

def add_constant(d,c):
    """Add c times the all-ones matrix to the block of row 37 with one root. The matrix stays positive semidefinite."""
    block=next(b for b in d['claims']['37']['squares'] if b[0]==1)
    block[2]=[[x+c for x in row] for row in block[2]]

def boundary_case(d):
    """The smallest gap 5040*292806303083 becomes 0, so the certificate is still valid."""
    add_constant(d,292806303083)

def past_the_boundary(d):
    """One unit more: the smallest gap is negative."""
    add_constant(d,292806303084)

def missing_block(d):
    del d['claims']['47']['squares'][1]

def wrong_target(d):
    d['claims']['37']['target'][-1]+=1

def repeated_graph(d):
    """Graph 501 is replaced by graph 500, together with its targets."""
    d['graphs'][501]=d['graphs'][500]
    for claim in d['claims'].values():
        claim['target'][501]=claim['target'][500]

# --- order eight flag data

def octic_pointwise(d):
    """A diagonal orbit value of the row R_5+B_7 grows. The matrix stays positive semidefinite."""
    d['blocks'][-1][2][9][0]+=10**18

def octic_indefinite(d):
    """A diagonal orbit value becomes 1, too small for its row."""
    d['blocks'][-1][2][8][0]=1

def octic_repeated_class(d):
    d['graphs'][5000]=d['graphs'][5001]

# --- seven-cliques

def panel_value(d):
    """The number b on the first panel changes from 2/100 to 1."""
    d['b'][0]=100

def seven_target(d):
    d['target']=2260

# --- weighted rows

def first_target(d):
    """Ordinary row 1, one percent more."""
    d[0][3]=d[0][3]*101//100

def last_target(d):
    """Mixed row 124, one percent more."""
    d[-1][3]=d[-1][3]*101//100

def table_entry(d):
    """The second intercept in the left table of the first mixed row is halved."""
    row=next(r for r in d if len(r)==9)
    row[7][1][2]//=2

def short_table(d):
    """The left table of the first mixed row ends before the end of the interval."""
    row=next(r for r in d if len(r)==9)
    row[7][-1][0]=4999

# --- exchange criterion

def share_zero(d):
    """Order nine, the share on the seventh segment becomes 0."""
    d[1][-1][6][1]=0

def merged_segments(d):
    """Order eight, five segments are merged with the following one."""
    del d[0][-1][4:9]

def last_segment(d):
    del d[2][-1][-1]

# --- asymptotic certificate

def price(d):
    """Cell 200, first blue price three percent lower."""
    d['cells'][200][2][0][0]=d['cells'][200][2][0][0]*97//100

def weight(d):
    """Cell 100, weight ten percent lower."""
    d['cells'][100][1]=d['cells'][100][1]*9//10

def no_red_cost(d):
    """The red cost is removed on forty intervals."""
    d['q'][600:640]=[0]*40

def pair(change,stem,text,second=0):
    """The same change for verify_STEM.py and recount_STEM.py."""
    return change,{f'verify_{stem}.py':text,f'recount_{stem}.py':text if second==0 else second}

def seven(change,text,second=0):
    return change,{'verify7.py':text,'recount7.py':text if second==0 else second}

def eight(change,text,second=0):
    return change,{'verify8.py':text,'recount8.py':text if second==0 else second}

# group: list of (folder, data file, other files that the programs read, controls)
GROUPS={
 'flags7':[(FINITE/'flags','flags7.json',[],[
    seven(not_psd,PSD),
    seven(boundary_case,STATED),
    seven(past_the_boundary,POINT),
    seven(missing_block,POINT),
    seven(wrong_target,'wrong target'),
    seven(repeated_graph,'the list of graphs is not complete','a class is listed twice')])],
 'flags8':[(FINITE/'flags','flags8.json',[],[
    eight(octic_pointwise,POINT),
    eight(octic_indefinite,PSD8),
    eight(octic_repeated_class,'a class is listed twice',ACCEPT)])],
 'scalar':[
    (FINITE/'seven','seven.json',[],[
        pair(panel_value,'seven',SCALAR),
        pair(seven_target,'seven',SCALAR)]),
    (FINITE/'weighted','weights.json',[],[
        pair(first_target,'weighted',POLY),
        pair(last_target,'weighted',POLY),
        pair(table_entry,'weighted',POLY),
        pair(short_table,'weighted','table does not cover the interval')]),
    (FINITE/'exchange','exchange.json',['weighted/weights.json'],[
        pair(share_zero,'exchange',SCALAR),
        pair(merged_segments,'exchange',SCALAR),
        pair(last_segment,'exchange','segments do not cover the interval')])],
 'asymptotic':[(FINITE.parent/'asymptotic','witness.json',[],[
    pair(price,'profile','check(b>kl/w+lg(1/u)-(1-v)*(1-u))','ensure(top+w*log_bound(1/u)<w*(b+(1-u)*(1-v)))'),
    pair(weight,'blue','need(margin>0)','demand(area(lines)<base)'),
    pair(no_red_cost,'red','need(left>=8*A*t*(w*b[u]*A+B*t*K[u]))','red profile')])]}

def run(folder,data,others,change,expected):
    obj=json.loads((folder/data).read_bytes())
    before=json.dumps(obj)
    change(obj)
    after=json.dumps(obj)
    if before==after:
        raise SystemExit(f'FAIL {change.__name__} changes nothing')
    with TemporaryDirectory() as tmp:
        work=Path(tmp,folder.name)
        work.mkdir()
        (work/data).write_text(after,encoding='ascii')
        for name in others:
            copy=Path(tmp,name)
            copy.parent.mkdir(exist_ok=True)
            copy.write_bytes((folder.parent/name).read_bytes())
        for program,text in expected.items():
            (work/program).write_bytes((folder/program).read_bytes())
            done=subprocess.run([sys.executable,'-E','-s','-S','-B',program],cwd=work,capture_output=True)
            out,err=(b.decode('utf-8','replace').strip() for b in (done.stdout,done.stderr))
            if text is ACCEPT:
                good=done.returncode==0 and not err and out.splitlines()[-1].startswith('PASS')
            else:
                good=done.returncode==1 and text in err and not any(x.startswith('PASS') for x in out.splitlines())
            if not good:
                raise SystemExit(f'FAIL {change.__name__} {program}: exit code {done.returncode}\n{out[-500:]}\n{err[-900:]}')
            print('accepted, as expected' if text is ACCEPT else 'rejected',f'{folder.name}/{program}: {change.__name__}',
                  '' if text is ACCEPT else f'({text})',flush=True)
    return len(expected)

def main():
    if len(sys.argv)!=2 or sys.argv[1] not in GROUPS:
        raise SystemExit('usage: controls.py '+'|'.join(GROUPS))
    count=sum(run(folder,data,others,change,expected)
              for folder,data,others,controls in GROUPS[sys.argv[1]] for change,expected in controls)
    print(f'PASS controls {sys.argv[1]}: {count} program runs on damaged data ended as expected')

if __name__=='__main__':
    main()
