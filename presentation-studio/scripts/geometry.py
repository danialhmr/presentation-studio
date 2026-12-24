"""Inspect the actual ordered PPTX without changing it. Coordinates are in points."""
import math, posixpath, zipfile
from xml.etree import ElementTree as ET

def read_deck(path):
    with zipfile.ZipFile(path) as z:
        xml=lambda n: ET.fromstring(z.read(n))
        p=xml('ppt/presentation.xml')
        rel={t.get('Id'):t.get('Target') for t in xml('ppt/_rels/presentation.xml.rels')}
        sz=p.find('{*}sldSz')
        width,height=[int(sz.get(k))/12700 for k in ('cx','cy')]
        pages={}
        for idx,sid in enumerate(p.find('{*}sldIdLst'),1):
            target=rel[next(v for k,v in sid.attrib.items() if k.endswith('}id'))]
            root=xml(posixpath.normpath(posixpath.join('ppt',target)).lstrip('/'))
            objects={}
            for shape in root.find('{*}cSld/{*}spTree'):
                kind=shape.tag.split('}')[-1]
                if kind not in ('sp','pic','graphicFrame','cxnSp','grpSp'):continue
                nv=shape.find('./*/{*}cNvPr')
                if nv is None:continue
                oid=int(nv.get('id'))
                if oid in objects:raise ValueError(f'Duplicate ID {idx}/{oid}')
                xfrm=shape.find('{*}xfrm') if kind=='graphicFrame' else shape.find('./*/{*}xfrm')
                rect=None
                if xfrm is not None and xfrm.find('{*}off') is not None and xfrm.find('{*}ext') is not None:
                    x,y,w,h=[int(xfrm.find('{*}'+node).get(k))/12700 for node,k in [('off','x'),('off','y'),('ext','cx'),('ext','cy')]]
                    rad=math.radians(float(xfrm.get('rot',0))/60000)
                    c,s=abs(math.cos(rad)),abs(math.sin(rad))
                    rw,rh=w*c+h*s,h*c+w*s
                    rect=[round(v,3) for v in (x+(w-rw)/2,y+(h-rh)/2,rw,rh)]
                objects[oid]={'name':nv.get('name',''),'kind':kind,'bounds':rect,'hidden':nv.get('hidden') in ('true','1'),'z':len(objects)}
            pages[idx]={'objects':objects,'timeline':root.find('.//{*}timing') is not None,
                        'morph':root.find('.//{*}morph') is not None,
                        'hidden':root.get('show') in ('false','0')}
        return width,height,pages

def box(pages,n,i):
    if type(n)!=int or type(i)!=int or n not in pages or i not in pages[n]['objects']:
        raise ValueError(f'Unknown slide/object {n}/{i}')
    o=pages[n]['objects'][i]
    if o['hidden'] or not o['bounds']:raise ValueError(f'Hidden or inherited geometry {n}/{i}. Inspect in PowerPoint.')
    return o['bounds']

def center(b):
    return b[0]+b[2]/2,b[1]+b[3]/2

def inside(b,w,h,margin=0):
    x,y,a,c=b
    return min(x,y,w-x-a,h-y-c)>=margin-0.05

def number(v,lo=0,hi=1e6):
    if type(v) not in (int,float) or not math.isfinite(v) or not lo<=v<=hi:
        raise ValueError(f'Expected a number in [{lo}, {hi}] but got {v!r}')
    return v

def intent(obj,key):
    v=obj[key]
    if not isinstance(v,str) or not v.strip():raise ValueError('Missing '+key)
    return v.strip()
