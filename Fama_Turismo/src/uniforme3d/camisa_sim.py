"""Costura e veste a camisa em 3D (simulação de tecido). Uso: python camisa_sim.py polo|camiseta SAIDA.blend
Medidas em cm viram decímetros no Blender (1 unidade = 10 cm)."""
import bpy,bmesh,sys,math,numpy as np
from shapely.geometry import Polygon,Point
from shapely.prepared import prep
from scipy.spatial import Delaunay
tipo,saida=sys.argv[1],sys.argv[2];E=.1
def bez(p,n=60):
    t=np.linspace(0,1,n)[:,None];p=np.array(p,float)
    return (1-t)**3*p[0]+3*(1-t)**2*t*p[1]+3*(1-t)*t*t*p[2]+t**3*p[3]
def amostra(l,passo):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(l,axis=0),axis=1))];n=max(2,int(round(d[-1]/passo))+1);s=np.linspace(0,d[-1],n)
    return np.c_[np.interp(s,d,l[:,0]),np.interp(s,d,l[:,1])]
# metade direita (x>0), z para cima, gola em z=0. A costura é igual na frente e nas costas.
G=8.6 if tipo=='polo' else 9.2
ombro=bez([(G,-.4),(13,-2),(18,-3.8),(22.5,-5.6)]);manga=np.r_[bez([(22.5,-5.6),(25,-6.7),(27,-8.4),(29,-10.4)]),[[41,-22]]]
punho=np.array([[41,-22],[31.1,-33.2]]);baixo=np.r_[[[31.1,-33.2]],bez([(28.6,-29.6),(26.6,-26.6),(25.9,-26),(25.8,-29.5)],20)];lado=bez([(25.8,-29.5),(25.3,-45),(25.2,-60),(26.2,-73)])
P=1.05
seg=[amostra(np.array(s,float),P) for s in (np.r_[ombro,manga[1:]],punho,np.r_[baixo,lado[1:]])]
def painel(frente):
    fundo=7.8 if frente else 1.6
    gola=amostra(bez([(0,-fundo),(G*.62,-fundo),(G*.98,-fundo*.62),(G,-.4)]),P);barra=amostra(np.array([[26.2,-73],[0,-73.6]]),P)
    m=[('g',gola[:-1]),('o',seg[0][:-1]),('p',seg[1][:-1]),('l',seg[2][:-1]),('b',barra)]
    pts=[];tag=[]
    for k,s in m:
        for i,q in enumerate(s):pts.append(q);tag.append(k+str(i))
    pts=np.array(pts);esq=pts[1:-1][::-1].copy();esq[:,0]*=-1;te=['-'+t for t in tag[1:-1][::-1]]
    B=np.r_[pts,esq];T=tag+te;pol=Polygon(B);pp=prep(pol.buffer(-P*.55))
    xs=np.arange(-42,42,P);ys=np.arange(-74.5,1,P*.866);I=[(x+(j%2)*P/2,y) for j,y in enumerate(ys) for x in xs if pp.contains(Point(x+(j%2)*P/2,y))]
    A=np.r_[B,np.array(I)];D=Delaunay(A).simplices;ce=A[D].mean(1);pb=prep(pol.buffer(.01));D=D[[pb.contains(Point(*c)) for c in ce]]
    D=D[np.linalg.norm(A[D]-A[np.roll(D,1,1)],axis=2).max(1)<2.3];a=A[D];ar=(a[:,1,0]-a[:,0,0])*(a[:,2,1]-a[:,0,1])-(a[:,2,0]-a[:,0,0])*(a[:,1,1]-a[:,0,1]);D=D[abs(ar)>1e-4];ar=ar[abs(ar)>1e-4];D[ar<0]=D[ar<0][:,::-1]
    return A,D,{t:i for i,t in enumerate(T)}
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;col=sc.collection
# manequim
el=[]
def esf(c,r):el.append((c,r))
def cap(a,b,ra,rb,ach=1,n=26):
    for t in np.linspace(0,1,n):esf(tuple(np.array(a)*(1-t)+np.array(b)*t),((ra*(1-t)+rb*t),(ra*(1-t)+rb*t)*ach,(ra*(1-t)+rb*t)))
bm=bmesh.new()
for z,rx,ry,yo in [(-9,17,9.5,.5),(-14,18.6,11.4,0),(-20,19.2,12.4,-.4),(-27,18.9,12.2,-.3),(-35,18,11.4,0),(-44,17.2,10.9,.2),(-53,17.6,11.2,.2),(-62,18.6,11.8,.3),(-71,19.2,12,.4),(-80,19.2,12,.4)]:esf((0,yo,z),(rx,ry,9))
cap((0,1,-2),(0,.5,10),6.2,5.8);
for s in(1,-1):cap((s*4,1,-4.4),(s*18.6,.6,-10),5,5);cap((s*18.6,.6,-10.6),(s*43,-.4,-35.5),4.9,4.0)
for c,r in el:
    m=bpy.context;bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1,matrix=__import__('mathutils').Matrix.Translation([v*E for v in c])@__import__('mathutils').Matrix.Diagonal([v*E for v in r]+[1]))
me=bpy.data.meshes.new('corpo');bm.to_mesh(me);corpo=bpy.data.objects.new('corpo',me);col.objects.link(corpo)
r=corpo.modifiers.new('r','REMESH');r.mode='VOXEL';r.voxel_size=.1;s=corpo.modifiers.new('s','SMOOTH');s.iterations=60;s.factor=.7
dg=bpy.context.evaluated_depsgraph_get();novo=bpy.data.meshes.new_from_object(corpo.evaluated_get(dg));corpo.modifiers.clear();corpo.data=novo
corpo.modifiers.new('c','COLLISION');corpo.collision.thickness_outer=.03;corpo.collision.cloth_friction=6
# painéis
V=[];F=[];S=[];UV=[];lado_=[];N=[]
for k,fr in enumerate((True,False)):
    A,D,T=painel(fr);o=len(V)
    for x,z in A:V.append((x*E,(-1.5 if fr else 1.5),z*E));UV.append((x,z,k))
    F+=[tuple(int(i)+o for i in (d if fr else d[::-1])) for d in D];N.append((T,o))
for t in N[0][0]:
    b=t.lstrip('-');g0=b=='o0' 
    if b[0] in 'ol' or g0 or b=='p0' or (b=='b0'):S.append((N[0][0][t]+N[0][1],N[1][0][t]+N[1][1]))
me=bpy.data.meshes.new('camisa');me.from_pydata(V,S,F);uv=me.uv_layers.new(name='UV')
for l in me.loops:
    x,z,k=UV[l.vertex_index];uv.data[l.index].uv=((x+45)/180+k*.5,(z+76)/80)
ob=bpy.data.objects.new('camisa',me);col.objects.link(ob)
c=ob.modifiers.new('cloth','CLOTH');q=c.settings;q.quality=8;q.mass=.25;q.tension_stiffness=28;q.compression_stiffness=18;q.shear_stiffness=9;q.bending_stiffness=1.4;q.tension_damping=12;q.compression_damping=12;q.shear_damping=8;q.air_damping=2.2
q.use_sewing_springs=True;q.sewing_force_max=60
k=c.collision_settings;k.distance_min=.03;k.collision_quality=3;k.use_self_collision=False;k.self_distance_min=.025;k.friction=6
sc.gravity=(0,0,-9.8);FR=int(sys.argv[3]) if len(sys.argv)>3 else 150;c.point_cache.frame_end=FR;sc.frame_end=FR
sc.gravity=(0,0,0)
for f,g in ((1,0),(FR*.45,0),(FR*.6,-6),(FR,-6)):sc.gravity[2]=g;sc.keyframe_insert('gravity',index=2,frame=f)
for f in range(1,FR+1):sc.frame_set(f)
dg=bpy.context.evaluated_depsgraph_get();res=bpy.data.meshes.new_from_object(ob.evaluated_get(dg));ob.modifiers.clear();ob.data=res
bm=bmesh.new();bm.from_mesh(res);bm.verts.ensure_lookup_table();mp={}
gap=max((bm.verts[a].co-bm.verts[b].co).length for a,b in S);print('folga costura',round(gap*10,2),'cm')
bmesh.ops.delete(bm,geom=[e for e in bm.edges if not e.link_faces],context='EDGES_FACES') if 0 else None
for e in [e for e in bm.edges if not e.link_faces]:bm.edges.remove(e)
for a,b in S:
    m=(bm.verts[a].co+bm.verts[b].co)/2;bm.verts[a].co=m;bm.verts[b].co=m;mp[bm.verts[b]]=bm.verts[a]
bmesh.ops.weld_verts(bm,targetmap=mp);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(res);bm.free()
bpy.ops.wm.save_as_mainfile(filepath=saida)
z=np.array([v.co[:] for v in res.vertices])*10;print(len(z),z.min(0).round(1),z.max(0).round(1))
