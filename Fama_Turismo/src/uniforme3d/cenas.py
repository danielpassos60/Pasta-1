"""Fotografa os uniformes em 3D. Uso: python cenas.py CENA PASTA_BLEND PASTA_TX SAIDA.png [amostras] [escala]   cenas: polo camiseta cracha uso"""
import bpy,bmesh,sys,math,os,numpy as np
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
CENA,PB,TX,OUT=sys.argv[1:5];AM=int(sys.argv[5]) if len(sys.argv)>5 else 24;ESC=int(sys.argv[6]) if len(sys.argv)>6 else 50
GR=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../Identidade_08/07_Uniforme/Para_a_grafica')
tipo='camiseta' if CENA=='camiseta' else 'polo'
bpy.ops.wm.open_mainfile(filepath=f'{PB}/{tipo}.blend');sc=bpy.context.scene;col=sc.collection;bpy.data.objects.remove(bpy.data.objects['corpo'])
lin=lambda h:tuple(((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in(int(h[i:i+2],16)/255 for i in(1,3,5)))+(1,)
MAR,COR,NEV=map(lin,('#142A43','#E77B59','#DCE8F0'))
def mat(n,cor=None,img=None,rug=.8,metal=0,sheen=0,coat=0,relevo=None,trama=0,ext='EXTEND'):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;b=N['Principled BSDF'];i=b.inputs
    i['Roughness'].default_value=rug;i['Metallic'].default_value=metal;i['Sheen Weight'].default_value=sheen;i['Sheen Roughness'].default_value=.45;i['Coat Weight'].default_value=coat;i['Coat Roughness'].default_value=.06
    if cor:i['Base Color'].default_value=cor
    if img:
        x=N.new('ShaderNodeTexImage');x.image=bpy.data.images.load(img);x.interpolation='Cubic';x.extension=ext;L.new(x.outputs[0],i['Base Color'])
    nr=None
    if relevo:
        x=N.new('ShaderNodeTexImage');x.image=bpy.data.images.load(relevo);x.image.colorspace_settings.name='Non-Color';u=N.new('ShaderNodeBump');u.inputs['Strength'].default_value=.55;u.inputs['Distance'].default_value=.04;L.new(x.outputs[0],u.inputs['Height']);nr=u
    if trama:
        c=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(trama*180/80,trama,1);v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=1;v.inputs['Randomness'].default_value=.25;u=N.new('ShaderNodeBump');u.inputs['Strength'].default_value=.22;u.inputs['Distance'].default_value=.012
        L.new(c.outputs['UV'],mp.inputs[0]);L.new(mp.outputs[0],v.inputs['Vector']);L.new(v.outputs[0],u.inputs['Height'])
        if nr:L.new(nr.outputs[0],u.inputs['Normal'])
        nr=u
    if nr:L.new(nr.outputs[0],i['Normal'])
    return m
def obj(n,V,F,UV=None,m=None,liso=True):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(v) for v in V],[],F)
    if UV is not None:
        u=me.uv_layers.new(name='UV')
        for l in me.loops:u.data[l.index].uv=UV[l.vertex_index]
    o=bpy.data.objects.new(n,me);col.objects.link(o)
    if m:me.materials.append(m)
    if liso:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def grade(n,A,UV,m,esp=.0,sub=1):
    a,b=A.shape[:2];F=[(i*b+j,(i+1)*b+j,(i+1)*b+j+1,i*b+j+1) for i in range(a-1) for j in range(b-1)]
    o=obj(n,A.reshape(-1,3),F,UV.reshape(-1,2),m)
    if esp:s=o.modifiers.new('s','SOLIDIFY');s.thickness=esp;s.offset=0
    if sub:s=o.modifiers.new('d','SUBSURF');s.levels=s.render_levels=sub
    return o
def junta(os_,n):
    e=bpy.data.objects.new(n,None);col.objects.link(e)
    for o in os_:o.parent=e
    return e
partes=[]
if CENA!='cracha':
    cam=bpy.data.objects['camisa'];me=cam.data
    bm=bmesh.new();bm.from_mesh(me);uvl=bm.loops.layers.uv.active # triângulos compridos demais, fora do molde
    def comp(f):
        q=[Vector((l[uvl].uv[0]*180,l[uvl].uv[1]*80)) for l in f.loops];return max((q[k]-q[k-1]).length for k in range(3))
    bmesh.ops.delete(bm,geom=[f for f in bm.faces if comp(f)>2.3],context='FACES');print('bordas',sum(len(e.link_faces)==1 for e in bm.edges),'multi',sum(len(e.link_faces)>2 for e in bm.edges));bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    me.materials.clear();me.materials.append(mat('tecido',img=f'{TX}/{tipo}_cor.png',relevo=f'{TX}/{tipo}_relevo.png',rug=.82,sheen=.06,trama=330));me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    s=cam.modifiers.new('sm','SMOOTH');s.iterations=2;s.factor=.4;s=cam.modifiers.new('d','SUBSURF');s.levels=s.render_levels=2;s=cam.modifiers.new('s','SOLIDIFY');s.thickness=.014;s.offset=-1
    partes.append(cam);bv=BVHTree.FromPolygons([v.co for v in me.vertices],[p.vertices[:] for p in me.polygons])
    # contorno da gola
    bm=bmesh.new();bm.from_mesh(me);bor={}
    for e in bm.edges:
        if len(e.link_faces)==1:
            a,b=e.verts;bor.setdefault(a.index,[]).append(b.index);bor.setdefault(b.index,[]).append(a.index)
    bm.verts.ensure_lookup_table();gs=[i for i in bor if bm.verts[i].co.z>-.95 and abs(bm.verts[i].co.x)<1.0];Q=np.array([bm.verts[i].co[:] for i in gs])
    cg=(Q.min(0)+Q.max(0))/2;an=np.arctan2(Q[:,0]-cg[0],-(Q[:,1]-cg[1]))%(2*math.pi);Q=Q[np.argsort(an)];Q=np.roll(Q,-int(np.argmin(np.hypot(Q[:,0],(Q[:,1]-Q[:,1].min())))),0);print('gola',len(Q),Q[0],Q[len(Q)//2])
    Q=np.r_[Q,Q[:1]]
    for _ in range(3):Q[1:-1]=(Q[:-2]+2*Q[1:-1]+Q[2:])/4
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]
    n=121;t=np.linspace(0,1,n);C=np.c_[[np.interp(t*d[-1],d,Q[:,i]) for i in range(3)]].T;ce=C.mean(0)
    fora=C-ce;fora[:,2]=0;fora/=np.linalg.norm(fora,axis=1)[:,None]
    fr=np.clip(1-np.minimum(t,1-t)/.24,0,1);fr=fr*fr*(3-2*fr) # 1 na frente, 0 atrás
    def afasta(p,q,mi):
        h=bv.find_nearest(Vector(p))
        if h[0] is None:return p
        no=h[1]; 
        if no.dot(h[0]-Vector((ce[0],ce[1],h[0].z-.6)))<0:no=-no
        s=(Vector(p)-h[0]).dot(no);return np.array(p)+np.array(no)*max(0,mi-s)
    if tipo=='polo':
        im=bpy.data.images.new('gola',8,512);px=np.ones((512,8,4),'f');v=np.linspace(0,1,512);px[:]=[*MAR[:3],1]
        # a imagem é linear->srgb pelo próprio Blender
        sr=lambda c:[(12.92*x if x<=.0031308 else 1.055*x**(1/2.4)-.055) for x in c[:3]]+[1];px[:]=sr(MAR);px[(v>.915)&(v<.96)]=sr(COR);px[(v>.875)&(v<.888)]=[1,1,1,1];im.pixels.foreach_set(px.ravel());im.update()
        mg=mat('gola',rug=.85,sheen=.06);x=mg.node_tree.nodes.new('ShaderNodeTexImage');x.image=im;mg.node_tree.links.new(x.outputs[0],mg.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
        nv=17;A=np.zeros((n,nv,3));U=np.zeros((n,nv,2))
        for i in range(n):
            la=1 if t[i]<.5 else -1;pe=.30*(1-.45*fr[i]);que=.44+.22*fr[i];ab=math.radians(38+6*(1-fr[i]));base=C[i]-fora[i]*.03
            tz=np.array([la*1.,0,0])*fr[i]**3*.16
            topo=base+[0,0,pe]-fora[i]*.05*(1-fr[i])+fora[i]*-.02
            pr=[base+(topo-base)*q-np.array([0,0,.09])*(1-q)**2 for q in(0,.35,.7,.95)]+[topo+[0,0,.035]+fora[i]*.05]
            dr=fora[i]*math.sin(ab)+np.array([0,0,-math.cos(ab)])
            for j in range(1,nv-4):
                q=j/(nv-5);pr.append(topo+fora[i]*.09+[0,0,.02]+dr*que*q+tz*q)
            for j in range(5,nv):pr[j]=afasta(pr[j],None,.04+.012)
            A[i]=pr;U[i]=np.c_[np.full(nv,t[i]),np.r_[np.linspace(0,.3,5),np.linspace(.34,1,nv-5)]]
        for _ in range(3):A[1:-1,5:]=(A[:-2,5:]+2*A[1:-1,5:]+A[2:,5:])/4
        partes.append(grade('gola',A,U,mg,.018,2))
        uv=me.uv_layers[0].data;P={}
        for l in me.loops:P[l.vertex_index]=uv[l.index].uv[:]
        mb=mat('botao',cor=lin('#E9EFF4'),rug=.25,coat=.5)
        for z in(-9.9,-15.3,-20.7):
            vi=min((v for v in P if P[v][0]<.5),key=lambda v:((P[v][0]*180-45)**2+(P[v][1]*80-76-z)**2));no=me.vertices[vi].normal.copy()
            if no.y>0:no=-no
            h=bv.ray_cast(Vector((0,-9,me.vertices[vi].co.z)),Vector((0,1,0)));bpy.ops.mesh.primitive_cylinder_add(radius=.05,depth=.02,vertices=40,location=h[0]+no*.018,rotation=no.to_track_quat('Z','Y').to_euler());o=bpy.context.object;o.data.materials.append(mb);b=o.modifiers.new('b','BEVEL');b.width=.007;b.segments=3;partes.append(o)
    else:
        r_=np.r_[60:120,0:64];C,fora=C[r_],fora[r_] # emenda sobreposta atrás
        A=np.stack([C+np.array([0,0,1])*h-fora*r for h,r in((-.03,-.012),(.04,-.01),(.10,.015),(.15,.05),(.165,.066))],1);U=np.zeros((len(C),5,2));partes.append(grade('gola',A,U,mat('gola',cor=MAR,rug=.85,sheen=.2),.02,2))
        A2=np.stack([C+np.array([0,0,1])*h-fora*r for h,r in((-.03,-.03),(-.05,-.045),(-.075,-.055))],1)
        A2=np.array([[afasta(p,None,.012) for p in l] for l in A2]);partes.append(grade('frisos',A2,np.zeros((len(C),3,2)),mat('friso',cor=COR,rug=.8),.012,1))
# ------ crachá, cordão e ferragem
def carta(nome,x=0,y=0,z=0,rz=0):
    """z = topo do porta-crachá"""
    r=[];w,h=6.1*.1,10.7*.1
    cu=bpy.data.curves.new('porta','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=.016;cu.bevel_depth=.008;cu.bevel_resolution=3
    def rr(cx,cy,w,h,r_):
        p=[]
        for a0,sx,sy in((0,1,1),(90,-1,1),(180,-1,-1),(270,1,-1)):
            for a in range(0,91,10):p.append((cx+sx*(w/2-r_)+r_*math.cos(math.radians(a0+a)),cy+sy*(h/2-r_)+r_*math.sin(math.radians(a0+a))))
        s=cu.splines.new('POLY');s.points.add(len(p)-1);s.use_cyclic_u=True
        for q,(a,b) in zip(s.points,p):q.co=(a,b,0,1)
        return p
    rr(0,-h/2,w,h,.05);rr(0,-.075,.15,.036,.0179);o=bpy.data.objects.new('porta',cu);col.objects.link(o);cu.materials.append(mat('plastico',cor=lin('#F2F6F9'),rug=.28,coat=.6));o.rotation_euler=(math.pi/2,0,0);r.append(o)
    W,Hh,R=.54,.86,.034;p=[]
    for a0,sx,sy in((0,1,1),(90,-1,1),(180,-1,-1),(270,1,-1)):
        for a in range(0,91,10):p.append((sx*(W/2-R)+R*math.cos(math.radians(a0+a)),sy*(Hh/2-R)+R*math.sin(math.radians(a0+a))))
    cz=-.15-Hh/2-.015
    r.append(obj('cartao',[(a,-.0262,cz+b) for a,b in p],[tuple(range(len(p)))],[((a*100+30)/60,(b*100+46)/92) for a,b in p],mat('cartao',img=f'{GR}/cracha_{nome}_54x86mm.png',rug=.45,coat=.25),False))
    me_=mat('metal',cor=lin('#C9CED4'),rug=.22,metal=1)
    # mosquetão: argola pelo furo, giratório e presilha
    c=bpy.data.curves.new('gancho','CURVE');c.dimensions='3D';c.bevel_depth=.0135;c.bevel_resolution=6;s=c.splines.new('NURBS');K=[(0,.0,.235),(-.055,0,.2),(-.068,0,.09),(-.05,0,-.03),(0,0,-.085),(.05,0,-.03),(.068,0,.09),(.05,0,.17)];s.points.add(len(K)-1);s.use_endpoint_u=True;s.order_u=4
    for q,k_ in zip(s.points,K):q.co=(k_[1]-.0+0.0,k_[0],k_[2],1)
    c.materials.append(me_);o=bpy.data.objects.new('gancho',c);col.objects.link(o);r.append(o)
    def cil(ra,de,zz):
        bpy.ops.mesh.primitive_cylinder_add(radius=ra,depth=de,vertices=48,location=(0,0,zz));o=bpy.context.object;o.data.materials.append(me_);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));b=o.modifiers.new('b','BEVEL');b.width=.008;b.segments=3;b.limit_method='ANGLE';r.append(o)
    cil(.034,.07,.255);cil(.022,.05,.305)
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,.385));o=bpy.context.object;o.scale=(.225,.05,.12);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(me_);b=o.modifiers.new('b','BEVEL');b.width=.014;b.segments=4;r.append(o)
    e=junta(r,'cr');e.location=(x,y,z);e.rotation_euler[2]=rz;return e
mfita=lambda:mat('fita',img=f'{GR}/cordao_20x900mm.png',rug=.55,sheen=.3,ext='REPEAT')
def fita(P,Nn,m,u0=0,inv=False):
    """P: pontos do eixo; Nn: direção da largura"""
    P=np.array(P);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]/9.0+u0;q=np.array([-.5,-.25,0,.25,.5]);A=P[:,None]+np.array(Nn)[:,None]*(q*.2)[None,:,None]
    U=np.stack([np.repeat((-d if inv else d)[:,None],5,1),np.repeat((q+.5)[None] if not inv else (.5-q)[None],len(P),0)],-1);return grade('fita',A,U,m,.011,1)
def par_fitas(x,y,z,topo,ab,m,u0=0):
    for s in(1,-1):
        zs=np.linspace(z,topo,40);q=(zs-z)/(topo-z);P=np.c_[x+s*ab*q**1.1,np.full(40,y-.012*s)+.02*np.sin(q*5+s)*q,zs];T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];ro=.12*s*np.sin(q*2.6);N=np.c_[T[:,2]*np.cos(ro),np.sin(ro),-T[:,0]];fita(P[::-1] if s>0 else P,N[::-1] if s>0 else -N,m,u0+(.05 if s>0 else 0))
if CENA=='polo' or CENA=='camiseta':
    e=junta(partes,'frente');e.location=(-4.75,0,0);cop=[]
    for o in partes:
        c=o.copy();col.objects.link(c);cop.append(c)
    f=junta(cop,'costas');f.location=(4.75,0,0);f.rotation_euler[2]=math.pi
    cz,larg,RES,parede=-3.55,19.6,(2000,1050),2.6
elif CENA=='cracha':
    bpy.data.objects.remove(bpy.data.objects['camisa']);m=mfita()
    for i,(nm,rz) in enumerate((('guia_frente',.16),('coordenador_frente',-.1),('equipe_frente',.1),('verso',-.16))):
        x=(i-1.5)*1.02;carta(nm,x,0,0,rz);par_fitas(x,0,.42,2.3,.17,m,i*.031)
    cz,larg,RES,parede=.03,4.5,(2000,1130),.8
else:
    m=mfita();zf=-3.1;n=60
    for s in(1,-1):
        zs=np.linspace(-.02,zf,n);q=(zs-zs[0])/(zf-zs[0]);xs=s*(.80*(1-q)**1.05+.05);Y=[]
        for k_ in(-.1,0,.1):
            y=[]
            for x,z in zip(xs,zs):h=bv.ray_cast(Vector((x+k_,-9,z)),Vector((0,1,0)));y.append((h[0].y-.035) if h[0] else np.nan)
            y=np.array(y);v_=~np.isnan(y);y=np.interp(np.arange(n),np.arange(n)[v_],y[v_]);Y.append(y)
        ym=np.min(Y,0);fr0=min((bv.ray_cast(Vector((a,-9,b)),Vector((0,1,0)))[0] or Vector((0,9,0))).y for a in(-.32,-.16,0,.16,.32) for b in np.arange(zf-1.5,zf,.1))-.075
        ym[-1]=min(ym[-1],fr0);h=[] # envoltória: a fita estica reta sobre o peito
        for i in range(n):
            while len(h)>1 and (ym[h[-1]]-ym[h[-2]])*(i-h[-2])>=(ym[i]-ym[h[-2]])*(h[-1]-h[-2]):h.pop()
            h.append(i)
        ym=np.interp(range(n),h,ym[h]);P=np.c_[xs,ym-.012*(s>0),zs];T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]
        inc=np.convolve(np.pad((Y[2]-Y[0])/.2*(1-q)**2,4,'edge'),np.ones(9)/9,'valid')*.7;N=np.c_[-T[:,2],inc,T[:,0]];N/=np.linalg.norm(N,axis=1)[:,None]
        fr_=1;fita(P if s>0 else P[::-1],(N if s>0 else -N[::-1]),m,.012);yf=ym[-1]
    carta('guia_frente',0,yf-.02,zf-.40,.05);e=junta(partes,'frente');cz,larg,RES,parede=-2.35,6.6,(1500,1500),2.6
# ------ estúdio
mp=mat('parede',cor=lin('#E6EEF4') if CENA!='camiseta' else lin('#CFDEE9'),rug=.95);o=obj('parede',[(-60,parede,-60),(60,parede,-60),(60,parede,60),(-60,parede,60)],[(0,1,2,3)],None,mp,False)
k=larg/19.6
def luz(p,t,en,ta,cor=(1,1,1)):
    l=bpy.data.lights.new('l','AREA');l.size=ta*k;l.energy=en*k*k;l.color=cor;o=bpy.data.objects.new('l',l);o.location=Vector(p)*k+Vector((0,0,cz));o.rotation_euler=(Vector((t[0]*k,0,cz))-o.location).to_track_quat('-Z','Y').to_euler();col.objects.link(o)
luz((-13,-15,11),(0,),3000,8,(1,.985,.96));luz((14,-12,3),(1,),650,9,(.93,.97,1));luz((0,-9,15),(0,),600,6)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.9,.95,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.2
c=bpy.data.cameras.new('c');c.lens=110;c.sensor_width=36;co=bpy.data.objects.new('c',c);D=larg*110/36;co.location=(0,-D,cz+D*.02);co.rotation_euler=(Vector((0,0,cz))-co.location).to_track_quat('-Z','Y').to_euler();col.objects.link(co);sc.camera=co
r=sc.render;r.engine='CYCLES';sc.cycles.samples=AM;sc.cycles.use_adaptive_sampling=True;sc.cycles.use_denoising=True;sc.cycles.max_bounces=6;r.resolution_x,r.resolution_y=RES;r.resolution_percentage=ESC;sc.view_settings.view_transform='Standard';r.filepath=OUT;r.use_persistent_data=True
bpy.ops.render.render(write_still=True)
