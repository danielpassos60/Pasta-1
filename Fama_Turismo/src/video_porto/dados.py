import json,corte
A={l.split()[0]:" ".join(l.split()[2:]) for l in open("clipes.txt")}
u=lambda p:sorted({A[c[0]] for c in corte.C if c[0][0]==p},key=str.lower)
T=corte.tempos();b={}
for a,z,k,n in T:b.setdefault(k,[a,z])[1]=z
d={"blocos":b,"total":T[-1][1],"f1":u("r"),"f2":u("i"),"f3":u("p")}
open("build/dados.js","w").write("const D="+json.dumps(d,ensure_ascii=False));json.dump(d,open("build/tempos.json","w"));print(d)
