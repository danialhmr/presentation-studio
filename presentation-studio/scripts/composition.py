"""Read-only geometric checks for an explicit slide composition."""
import sys,json,argparse,itertools
from geometry import read_deck,inside,box,center,intent,number
from pathlib import Path

def inspect_scene(w,h,pages,scene):
    n=scene['slide']
    goal=intent(scene,'goal')
    main=scene['focus']
    order=scene['order']
    if not order or main not in order or len(set(order))!=len(order):
        raise ValueError(f'{n}: focus must be in the unique reading order')
    margin=number(scene.get('margin',0))
    gap=number(scene.get('gap',0))
    tolerance=number(scene.get('tolerance',2))
    boxes={i:box(pages,n,i) for i in order}
    roles=scene['roles']
    for i in order:intent(roles,str(i))
    allow=set()
    for item in scene.get('overlays',[]):
        a,b=item['front'],item['back']
        intent(item,'reason')
        if a==b or a not in boxes or b not in boxes:raise ValueError('Bad overlay IDs')
        allow.add(frozenset((a,b)))
    issues=[]
    for item in scene.get('overlays',[]):
        a,b=item['front'],item['back']
        if pages[n]['objects'][a]['z']<=pages[n]['objects'][b]['z']:issues.append(f'{a} should be above {b}')
    for i,b in boxes.items():
        if not inside(b,w,h):issues.append(f'{i}: beyond slide')
        elif not inside(b,w,h,margin):issues.append(f'{i}: inside protected margin')
    for a,b in itertools.combinations(order,2):
        if frozenset((a,b)) in allow:continue
        x,y,r,s=boxes[a]
        u,v,k,l=boxes[b]
        dx=max(u-x-r,x-u-k)
        dy=max(v-y-s,y-v-l)
        if max(dx,dy)<-0.05:
            issues.append(f'{a}/{b}: overlap, separate by {min(-dx,-dy)+gap:.1f} pt on the nearest axis')
        elif max(dx,dy)<gap-0.05:issues.append(f'{a}/{b}: clearance below {gap} pt')
    for group in scene.get('align',[]):
        axis=group['edge']
        coords=[]
        for i in group['ids']:
            x,y,r,s=boxes[i]
            coords.append(dict(left=x,right=x+r,top=y,bottom=y+s,cx=x+r/2,cy=y+s/2)[axis])
        if len(coords)<2:raise ValueError('Alignment needs two or more IDs')
        drift=max(coords)-min(coords)
        if drift>tolerance:issues.append(f"{group['ids']}: {axis} drift {drift:.1f} pt")
    for row in scene.get('sequences',[]):
        ids=row['ids']
        direction=row['direction']
        axis,sign={'rtl':(0,-1),'ltr':(0,1),'down':(1,1)}[direction]
        centers=[sign*center(boxes[i])[axis] for i in ids]
        gaps=[]
        for j,(a,b) in enumerate(zip(ids,ids[1:])):
            distance=centers[j+1]-centers[j]
            if distance<=0:issues.append(f'{a}/{b}: order conflicts with {direction}')
            gaps.append(distance-(boxes[a][2+axis]+boxes[b][2+axis])/2)
        if len(gaps)>1 and row.get('equalGap') and max(gaps)-min(gaps)>tolerance:
            issues.append(f'{ids}: gap spread {max(gaps)-min(gaps):.1f} pt')
    return dict(slide=n,goal=goal,focus=main,flow=order,issues=issues)

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('source')
    cli.add_argument('plan',nargs='?')
    cli.add_argument('--slide',type=int)
    a=cli.parse_args()
    w,h,pages=read_deck(a.source)
    if not a.plan:
        print(json.dumps(dict(width=w,height=h,slides=pages if a.slide is None else {a.slide:pages[a.slide]}),ensure_ascii=False))
        return 0
    scenes=json.loads(Path(a.plan).read_text(encoding='utf-8-sig'))['scenes']
    if not scenes or a.slide is not None:raise ValueError('Provide scenes, and use --slide only for inspection')
    result=[inspect_scene(w,h,pages,s) for s in scenes]
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return int(any(r['issues'] for r in result))

if __name__=='__main__':
    try:sys.exit(main())
    except (ValueError,KeyError,TypeError) as e:sys.exit('Check plan: '+str(e))
