"""Fotos de estúdio da polo do coordenador (retrato 4:5). Uso: python camisa_cenas.py PASTA_BLEND PASTA_TX PASTA_SAIDA AMOSTRAS LARGURA cena1 cena2 ..."""
import sys,os,time
A=os.path.dirname(os.path.abspath(__file__));PB,TX,SA,AM,LG=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]);QUAIS=sys.argv[6:]
sys.argv=['cenas.py','polo',PB,TX,'x']
F=open(A+'/cenas.py').read().split('# ------ crachá, cordão e ferragem')[0].replace("f'{TX}/{tipo}_cor.png'","f'{TX}/coordenador_cor.png'").replace("f'{TX}/{tipo}_relevo.png'","f'{TX}/coordenador_relevo.png'").replace('__file__',repr(A+'/cenas.py'))
exec(F)
# passa a ferro a região da estampa: a dobra embaixo do braço entortava o @ do Instagram
V=np.array([v.co[:] for v in me.vertices]);viz=[[] for _ in V]
for e in me.edges:viz[e.vertices[0]].append(e.vertices[1]);viz[e.vertices[1]].append(e.vertices[0])
rampa=lambda x,a,b:np.clip((x-a)/(b-a),0,1)
peso=(V[:,1]>.2)*rampa(-V[:,2],1.0,1.6)*rampa(V[:,2],-4.6,-3.6)*rampa(-abs(V[:,0]),-2.3,-1.7);ids=np.where(peso>0)[0]
for _ in range(90):
    n_=V.copy()
    for i in ids:n_[i]=V[i]+(V[viz[i]].mean(0)-V[i])*peso[i]*.6
    V=n_
for i in ids:me.vertices[i].co=V[i]
me.update()
pe=junta(partes,'frente')
par_=[o for o in partes]
def copia(n):
    r=[]
    for o in par_:c=o.copy();col.objects.link(c);r.append(c)
    return junta(r,n)
p2=copia('segunda');GR2=[o for o in col.objects if o.parent==p2]
# nome: (fundo, [(x,y,rotação)], alvo(x,z), largura do quadro, azimute, elevação)
C={
'capa':('#E77B59',[(0,0,180+16)],(0,-2.75),10.6,0,2),
'dupla':('#DCE8F0',[(-2.55,1.5,-14),(2.35,-1.6,180+14)],(-.05,-2.9),13.6,0,3),
'larga':('#DCE8F0',[(-4.7,0,-10),(4.7,0,180+8)],(0,-3.55),19.8,0,2),
'frente':('#DCE8F0',[(0,0,12)],(0,-2.85),10.4,0,2),
'costas':('#DCE8F0',[(0,0,180)],(0,-2.85),10.4,0,1),
'peito':('#DCE8F0',[(0,0,-14)],(1.0,-1.35),2.7,0,2),
'funcao':('#DCE8F0',[(0,0,180+18)],(.05,-1.75),4.3,0,-2),
'insta':('#DCE8F0',[(0,0,180-16)],(-.02,-2.35),3.3,0,4),
'gola':('#DCE8F0',[(0,0,-24)],(0,-.35),3.7,0,16),
'punho':('#DCE8F0',[(0,0,-34)],(2.65,-1.95),2.9,0,6),
}
l_=[]
def luz(p,t,en,ta,k,cz,cor=(1,1,1)):
    l=bpy.data.lights.new('l','AREA');l.size=ta*k;l.energy=en*k*k;l.color=cor;o=bpy.data.objects.new('l',l);o.location=Vector(p)*k+Vector((0,0,cz));o.rotation_euler=(Vector((t[0]*k,0,cz))-o.location).to_track_quat('-Z','Y').to_euler();col.objects.link(o)
for p,en,ta,co in(((-11,-15,11),3300,6,(1,.985,.955)),((14,-9,2),900,8,(.92,.97,1)),((-15,-1.5,3),700,5,(1,1,1)),((0,-7,15),500,6,(1,1,1))):luz(p,(0,),en,ta,.62,-3.5,co)
mp=mat('parede',cor=lin('#DCE8F0'),rug=.95);obj('parede',[(-60,4.2,-60),(60,4.2,-60),(60,4.2,60),(-60,4.2,60)],[(0,1,2,3)],None,mp,False)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.9,.95,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.32
c=bpy.data.cameras.new('c');c.lens=100;c.sensor_fit='HORIZONTAL';c.sensor_width=36;co=bpy.data.objects.new('c',c);col.objects.link(co);sc.camera=co
r=sc.render;r.engine='CYCLES';sc.cycles.samples=AM;sc.cycles.use_adaptive_sampling=True;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;r.resolution_x=LG;r.resolution_y=LG*5//4;sc.view_settings.view_transform='Standard';r.use_persistent_data=True
for n in QUAIS:
    f,ps,(tx_,tz),lar,az,el=C[n];t0=time.time()
    mp.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=lin(f)
    for e,q in zip((pe,p2),ps):e.location=(q[0],q[1],0);e.rotation_euler[2]=math.radians(q[2])
    for o in GR2:o.hide_render=len(ps)<2
    D=lar*100/36;a,b=math.radians(az),math.radians(el);al=Vector((tx_,-1.3 if lar<6 else 0,tz));co.location=al+Vector((math.sin(a)*math.cos(b),-math.cos(a)*math.cos(b),math.sin(b)))*D;co.rotation_euler=(al-co.location).to_track_quat('-Z','Y').to_euler()
    c.dof.use_dof=lar<6;c.dof.focus_distance=D-.05;c.dof.aperture_fstop=.9 if lar<6 else 8
    r.resolution_x,r.resolution_y=(LG*3//2,LG*63//80) if n=='larga' else (LG,LG*5//4)
    r.filepath=f'{SA}/{n}.png';bpy.ops.render.render(write_still=True);print('CENA',n,round(time.time()-t0),'s',flush=True)
