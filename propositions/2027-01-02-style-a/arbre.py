"""Lecture des balises d'une planche, avec leur place dans l'arbre (styles en ligne)."""
import re,json
VIDES={"meta","link","br","img","input","hr","source","path","rect","circle","line","polyline","polygon","ellipse","use","stop"}
TAG=re.compile(r"<(/?)([a-zA-Z][\w-]*)((?:\s+[^\s=<>/\"']+(?:\s*=\s*(?:\"[^\"]*\"|'[^']*'|[^\s>]+))?)*)\s*(/?)>")
ATT=re.compile(r"([^\s=]+)\s*=\s*\"([^\"]*)\"")
def styl(t):
    d={}
    for p in re.split(r";(?![^(]*\))",t):
        if ":" in p:
            k,v=p.split(":",1); d[k.strip()]=v.strip()
    return d
class N:
    def __init__(s,tag,a,deb,fin,par): s.tag=tag; s.a=a; s.deb=deb; s.fin=fin; s.par=par; s.enf=[]; s.st=styl(a.get("style","")); s.clos=None
    def anc(s):
        p=s.par
        while p: yield p; p=p.par
    def desc(s):
        for e in s.enf:
            yield e; yield from e.desc()
def corps(src):
    i=src.index("</helmet>") if "</helmet>" in src else src.index("<body")
    m=re.search(r"<script[^>]*(data-dc-script|type=\"text/x-dc\")",src[i:]); j=src.index("</x-dc>") if "</x-dc>" in src else len(src)
    return i,j
def arbre(src):
    i,j=corps(src); r=N("racine",{},i,i,None); cur=r
    for m in TAG.finditer(src,i,j):
        f,t,a,auto=m.groups(); t=t.lower()
        if f:
            n=cur
            while n.par and n.tag!=t: n=n.par
            if n.par: n.clos=m.start(); cur=n.par
            continue
        n=N(t,dict(ATT.findall(a)),m.start(),m.end(),cur); cur.enf.append(n)
        if not auto and t not in VIDES: cur=n
    return r
def pages():
    c=json.load(open("canvas.json")); return c
