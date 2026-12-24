"""Compile instructional intent into PowerPoint cues and a rehearsal sheet."""
import argparse,sys,json,re
from pathlib import Path
from geometry import read_deck,box,center,inside,intent,number

def crosses(p,q,obstacle,rx,ry):
    # Clip the path against the obstacle expanded by the moving object's half-size.
    x,y,w,h=obstacle
    lo,hi=0.,1.
    for a,b,left,right in [(p[0],q[0],x-rx,x+w+rx),(p[1],q[1],y-ry,y+h+ry)]:
        if a==b:
            if not left<a<right:return False
        else:
            t,u=sorted(((left-a)/(b-a),(right-a)/(b-a)))
            lo=max(lo,t);hi=min(hi,u)
    return lo<hi

def compile_plan(src,data):
    w,h,pages=read_deck(src)
    out={'morph':[],'animations':[]}
    lines=[];last=0;bound={}
    def bind(n,i,tag):
        prev=bound.setdefault((n,i),tag)
        if prev!=tag:raise ValueError(f'Conflicting object identity {n}/{i}')
        for k,o in pages[n]['objects'].items():
            if k!=i and (o['name'].casefold()=='!!'+tag or bound.get((n,k))==tag):
                raise ValueError(f'Duplicate identity {n}/{tag}')
            if k==i and o['name'].startswith('!!') and o['name']!='!!'+tag:
                raise ValueError(f'Existing identity {n}/{i}')
    for scene in data['scenes']:
        n=scene['slide']
        if type(n)!=int or n<=last or n not in pages or pages[n]['hidden']:
            raise ValueError('Use distinct, increasing visible slide numbers')
        last=n
        lines.append(f"\n{n}   {intent(scene,'goal')}\n{intent(scene,'before')} → {intent(scene,'after')}")
        fixed=set(scene.get('fixed',[]))
        avoid=scene.get('protect',[])
        obstacles=[box(pages,n,k) for k in avoid]
        for i in fixed:box(pages,n,i)
        def route(coords,rw,rh):
            for x,y in coords:
                if not inside([x-rw,y-rh,2*rw,2*rh],w,h):raise ValueError(f'{n}: path leaves slide')
            for a,b in zip(coords,coords[1:]):
                if a==b:raise ValueError(f'{n}: repeated point')
                for key,ob in zip(avoid,obstacles):
                    if crosses(a,b,ob,rw,rh):raise ValueError(f'{n}: path crosses protected object {key}')
        m=scene.get('transition')
        targets=set()
        if m:
            if n<2 or pages[n-1]['hidden'] or not m['pairs']:raise ValueError(f'{n}: invalid Morph boundary')
            duration=number(m['seconds'],.05,60)
            lines.append(f"  Morph {duration}s   {intent(m,'why')}")
            pairs=[]
            for pair in m['pairs']:
                a,b=pair['fromId'],pair['toId']
                left=box(pages,n-1,a);right=box(pages,n,b)
                tag=intent(pair,'tag')
                if not re.fullmatch('[a-z0-9_-]{1,55}',tag):raise ValueError('Use lowercase tags')
                if b in targets or b in fixed or b in avoid:raise ValueError(f'{n}/{b}: conflicting target')
                kind=pages[n]['objects'][b]['kind']
                if kind=='graphicFrame' or kind!=pages[n-1]['objects'][a]['kind']:raise ValueError(f'{n}: incompatible pair')
                if left==right and not pair.get('visualChange','').strip():raise ValueError(f'{n}/{b}: unchanged geometry needs visualChange')
                if not inside(left,w,h) or not inside(right,w,h):raise ValueError(f'{n}: off-canvas Morph')
                if center(left)!=center(right):
                    route([center(left),center(right)],max(left[2],right[2])/2,max(left[3],right[3])/2)
                elif any(crosses(center(left),center(right),o,max(left[2],right[2])/2,max(left[3],right[3])/2) for o in obstacles):
                    raise ValueError(f'{n}: resize overlaps protected region')
                bind(n-1,a,tag);bind(n,b,tag);targets.add(b)
                pairs.append(dict(fromId=a,toId=b,tag=tag))
                lines.append(f'    {tag}  {left} → {right}')
            out['morph'].append(dict(to=n,seconds=duration,pairs=pairs))
        cues=scene.get('cues',[])
        if cues and pages[n]['timeline'] and not scene.get('appendReason','').strip():
            raise ValueError(f'{n}: inspect existing timeline and explain appendReason')
        if not cues and not m:lines.append('  Hold')
        seen=set();click=0;start=end=0
        for c in cues:
            i=c['id'];b=box(pages,n,i)
            fx=c['effect'];tr=c['trigger']
            if fx not in ('appear','fade','zoom','wipe','move') or tr not in ('click','with','after'):
                raise ValueError(f'{n}: unknown effect or trigger')
            if i in fixed or i in avoid or (i in targets and fx!='move') or (i,fx=='move') in seen or (i,True) in seen:
                raise ValueError(f'{n}/{i}: conflicting cue')
            seen.add((i,fx=='move'))
            delay=number(c.get('delay',0),0,60)
            sec=0 if fx=='appear' else number(c['seconds'],.05,60)
            if tr=='click':
                click+=1;start=end=0
                lines.append(f"  Click {click}   {intent(c,'prompt')}")
            start=(start if tr=='with' else end)+delay
            end=start+sec
            action=dict(slide=n,id=i,effect=fx,trigger=tr,seconds=sec,delay=delay)
            details=''
            if fx=='move':
                waypoints=c['via']
                if not waypoints:raise ValueError('Missing path')
                origin=center(b);coords=[origin]
                for target in waypoints:
                    if type(target)==int:coords.append(center(box(pages,n,target)))
                    elif isinstance(target,list) and len(target)==2:coords.append(tuple(number(x) for x in target))
                    else:raise ValueError('Waypoint needs an object ID or [x,y]')
                route(coords,b[2]/2,b[3]/2)
                action['points']=[dict(dx=x-origin[0],dy=y-origin[1]) for x,y in coords[1:]]
                details='  '+str(coords)
            lines.append(f"    {start:.2f}–{end:.2f}s  {tr}  {fx} #{i}   {intent(c,'why')}{details}")
            out['animations'].append(action)
    if not lines:raise ValueError('Empty storyboard')
    return out,'\n'.join(lines)+'\n'

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source');parser.add_argument('story');parser.add_argument('output')
    args=parser.parse_args()
    try:
        recipe,script=compile_plan(args.source,json.loads(Path(args.story).read_text(encoding='utf-8-sig')))
        dest=Path(args.output);sheet=dest.with_suffix('.cues.txt')
        if dest.suffix.lower()!='.json' or dest.exists() or sheet.exists():raise ValueError('Choose an unused .json output and .cues.txt companion')
        with dest.open('x',encoding='utf-8') as f:json.dump(recipe,f,ensure_ascii=False,indent=2)
        with sheet.open('x',encoding='utf-8') as f:f.write(script)
        print(script)
    except (ValueError,KeyError,TypeError) as e:sys.exit('Check storyboard: '+str(e))
