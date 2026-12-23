"""Ônibus em 3D com a arte da plotagem aplicada (medidas reais, em metros).
Uso: python3 onibus3d.py CENA SAIDA [largura] [altura] [amostras] [quadro_ini quadro_fim]
CENAS: gira (volta de câmera, 96 quadros) lado (parado, de perfil) perto (site e WhatsApp) tras frente estrada (pôr do sol, 40 quadros)"""
import bpy,bmesh,sys,math,os,time
from mathutils import Vector
CENA,OUT=sys.argv[1:3];n=[int(a) for a in sys.argv[3:]];W,H,AM=(n+[1080,1080,16][len(n):])[:3] if len(n)<3 else n[:3];QS=n[3:5]
AQ=os.path.dirname(os.path.abspath(__file__));RZ=os.path.normpath(AQ+'/../..');PT=RZ+'/Identidade_08/05_Plotagem_Onibus/onibus_'
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;col=sc.collection
lin=lambda h:tuple(((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in(int(h[i:i+2],16)/255 for i in(1,3,5)))+(1,)
def mat(n,cor=None,rug=.4,coat=0,metal=0,img=None,emi=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree;i=N.nodes['Principled BSDF'].inputs;i['Roughness'].default_value=rug;i['Coat Weight'].default_value=coat;i['Coat Roughness'].default_value=.04;i['Metallic'].default_value=metal
    if cor:i['Base Color'].default_value=lin(cor)
    if img:
        x=N.nodes.new('ShaderNodeTexImage');x.image=bpy.data.images.load(img);x.interpolation='Cubic';N.links.new(x.outputs[0],i['Base Color'])
        if emi:N.links.new(x.outputs[0],i['Emission Color']);i['Emission Strength'].default_value=emi;i['Base Color'].default_value=(0,0,0,1)
    elif emi:i['Emission Color'].default_value=lin(cor);i['Emission Strength'].default_value=emi
    return m
def objeto(n,V,F,ms=(),liso=False):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(v) for v in V],[],F);o=bpy.data.objects.new(n,me);col.objects.link(o)
    for m in ms:me.materials.append(m)
    if liso:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
X=lambda mm:mm/1000-7;Z=lambda mm:(3800-mm)/1000;L=2.55/2
# contorno lateral da lataria (mesmo desenho da plotagem)
def q(a,b,c,n=10):return[((1-t)**2*a[0]+2*(1-t)*t*b[0]+t*t*c[0],(1-t)**2*a[1]+2*(1-t)*t*b[1]+t*t*c[1]) for t in(k/n for k in range(n+1))]
P=q((100,520),(100,250),(370,250))+q((13300,250),(13850,250),(13900,900),16)+q((13935,3180),(13950,3450),(13680,3450))+q((370,3450),(100,3450),(100,3180))
P=[p for k,p in enumerate(P) if k==0 or math.dist(p,P[k-1])>5];K=len(P)
B=.17;PR=mat('lado_d',rug=.28,coat=1,img=PT+'lateral_direita.png'),mat('lado_e',rug=.28,coat=1,img=PT+'lateral_esquerda.png'),mat('frente',rug=.28,coat=1,img=PT+'frente.png'),mat('tras',rug=.28,coat=1,img=PT+'traseira.png'),mat('teto','#F6F8FA',.3,1)
bm=bmesh.new();a=[bm.verts.new((X(x),-L,Z(y))) for x,y in P];b=[bm.verts.new((X(x),L,Z(y))) for x,y in P]
fa=bm.faces.new(a);fb=bm.faces.new(b[::-1]);[bm.faces.new((a[k],b[k],b[(k+1)%K],a[(k+1)%K])) for k in range(K)]
bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bmesh.ops.bevel(bm,geom=list({e for f in(fa,fb) for e in f.edges}),offset=B,segments=7,profile=.5,affect='EDGES')
bmesh.ops.recalc_face_normals(bm,faces=bm.faces);uv=bm.loops.layers.uv.new('UV');vv=lambda z:1-((3800-z*1000)-130)/3720
for f in bm.faces:
    N=f.normal;f.smooth=len(f.verts)<=4
    if abs(N.y)>.62 or(abs(N.y)>.3 and abs(N.x)<.35 and N.z<.55):s=0 if N.y<0 else 1
    elif N.x>.35:s=2
    elif N.x<-.35:s=3
    else:s=4
    f.material_index=s
    for l in f.loops:
        c=l.vert.co;u=(c.x+7)/14
        l[uv].uv=(u,vv(c.z)) if s==0 else(1-u,vv(c.z)) if s==1 else((c.y+L)/(2*L),vv(c.z)) if s==2 else((L-c.y)/(2*L),vv(c.z)) if s==3 else(0,0)
me=bpy.data.meshes.new('corpo');bm.to_mesh(me);bm.free();corpo=bpy.data.objects.new('corpo',me);col.objects.link(corpo);[me.materials.append(m) for m in PR]
VID=mat('vidro','#0D1B2B',.03,1);PRE=mat('preto','#15181C',.55);PNEU=mat('pneu','#17191C',.8);ARO=mat('aro','#C9D2DA',.25,.3,.85);CUB=mat('cubo','#7D8994',.3,0,.8)
def painel(V,y,e=.012):  # vidro saliente, com borda
    s=1 if y>0 else -1;o=objeto('vidro',[(X(x),y+s*e,Z(z)) for x,z in V],[tuple(range(len(V)))[::s*1]],[VID]);o.modifiers.new('s','SOLIDIFY').thickness=.02;return o
arred=lambda x0,y0,x1,y1,r:[(cx+r*math.cos(math.radians(t)),cy+r*math.sin(math.radians(t))) for cx,cy,i in((x1-r,y0+r,270),(x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180)) for t in range(i,i+91,15)]
ed=[300]+list(range(1993,12800,1550))+[12950]
for y in(-L,L):
    for x0,x1 in zip(ed,ed[1:]):painel(arred(x0+12,480,x1-12,1600,60),y)
    painel([(13090,480)]+q((13480,480),(13740,560),(13800,1100),8)+[(13815,1890),(13090,1890)],y)
painel(arred(12440,1700,12960,2600,30),-L)
def torno(perf,m,x,y,lado,seg=56):
    V=[(X(x)+r*math.cos(2*math.pi*j/seg),y+lado*d,Z(3300)+r*math.sin(2*math.pi*j/seg)) for r,d in perf for j in range(seg)];return objeto('roda',V,[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(len(perf)-1) for j in range(seg)],[m],True)
for x in(2300,3600,11650):
    for s in(-1,1):
        y=s*L;torno([(.3,-.3),(.47,-.3),(.5,-.27),(.5,.03),(.485,.06),(.44,.075),(.33,.06),(.3,.03),(.3,-.3)],PNEU,x,y,s);torno([(.31,.05),(.3,.055),(.275,.03),(.24,-.03),(.12,-.03),(.11,.04),(.09,.055),(.001,.055)],ARO,x,y,s)
        for k in range(10):
            t=2*math.pi*k/10;bpy.ops.mesh.primitive_uv_sphere_add(radius=.018,segments=10,ring_count=6,location=(X(x)+.185*math.cos(t),y-s*.022,Z(3300)+.185*math.sin(t)));bpy.context.object.data.materials.append(CUB)
def caixa(c,d,m,r=.04):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c);o=bpy.context.object;o.scale=d;bpy.ops.object.transform_apply(scale=True);b=o.modifiers.new('b','BEVEL');b.width=r;b.segments=4;o.data.materials.append(m);return o
for s in(-1,1):caixa((7.13,s*1.2,2.78),(.16,.24,.5),PRE,.05);caixa((6.98,s*1.17,3.08),(.36,.06,.06),PRE,.02)
caixa((-.5,0,Z(230)),(2.6,1.7,.2),mat('ar','#E8EDF1',.35,.6),.08)
caixa((0,0,.38),(13,2.2,.3),PRE)
def luz(loc,tam,f,alvo=(0,0,1.5),cor=(1,1,1),ty=None):
    l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.size=tam;l.size_y=ty or tam;l.energy=f;l.color=cor;o=bpy.data.objects.new('l',l);col.objects.link(o);o.location=loc;o.rotation_euler=(Vector(alvo)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;WN=w.node_tree;bg=WN.nodes['Background']
def ceu(cores,f):
    t=WN.nodes.new('ShaderNodeTexCoord');s=WN.nodes.new('ShaderNodeSeparateXYZ');r=WN.nodes.new('ShaderNodeValToRGB');m=WN.nodes.new('ShaderNodeMapRange');m.inputs[1].default_value=-1;WN.links.new(t.outputs['Generated'],s.inputs[0]);WN.links.new(s.outputs[2],m.inputs[0]);WN.links.new(m.outputs[0],r.inputs[0]);WN.links.new(r.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=f
    e=r.color_ramp.elements
    while len(e)<len(cores):e.new(.5)
    for k,(p,c) in enumerate(cores):e[k].position=p;e[k].color=lin(c)
cam=bpy.data.cameras.new('c');CO=bpy.data.objects.new('c',cam);col.objects.link(CO);sc.camera=CO
def mira(de,para,lente):CO.location=de;CO.rotation_euler=(Vector(para)-Vector(de)).to_track_quat('-Z','Y').to_euler();cam.lens=lente
def chao(m,sombra=False):
    bpy.ops.mesh.primitive_plane_add(size=400);o=bpy.context.object;o.data.materials.append(m);o.is_shadow_catcher=sombra;return o
suave=lambda t:t*t*(3-2*t)
if CENA=='estrada':
    ceu([(0,'#2A2430'),(.49,'#E8875A'),(.54,'#FFC27A'),(.66,'#7C8FB8'),(1,'#27406B')],.75)
    m=mat('asfalto','#34363B',.62);N=m.node_tree;t=N.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=900;b=N.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.35;b.inputs['Distance'].default_value=.02;N.links.new(t.outputs[0],b.inputs['Height']);N.links.new(b.outputs[0],N.nodes['Principled BSDF'].inputs['Normal']);chao(m)
    fx=mat('faixa','#F1E9D8',.6)
    for k in range(-14,26):o=objeto('fx',[(k*4,-2.75,.004),(k*4+2.2,-2.75,.004),(k*4+2.2,-2.6,.004),(k*4,-2.6,.004)],[(0,1,2,3)],[fx])
    objeto('bd',[(-90,2.6,.004),(140,2.6,.004),(140,2.75,.004),(-90,2.75,.004)],[(0,1,2,3)],[fx])
    D=Vector((-.777,.629,0));LA=Vector((.629,.777,0));Cc=Vector((14,-10,0))+D*150;w2=195
    f=objeto('fundo',[Cc-LA*w2+Vector((0,0,-6)),Cc+LA*w2+Vector((0,0,-6)),Cc+LA*w2+Vector((0,0,150)),Cc-LA*w2+Vector((0,0,150))],[(0,1,2,3)],[mat('foto',img=RZ+'/Videos_Instagram/fonte/fotos_hd/prado.jpg',emi=.9,rug=1)]);u=f.data.uv_layers.new(name='UV')
    for l,c in zip(u.data,((0,.485),(1,.485),(1,1),(0,1))):l.uv=c
    f.visible_shadow=False;luz((-40,60,16),20,20000,cor=(1,.62,.34));luz((14,-16,12),12,2600,cor=(.8,.88,1))
    for s in(-1,1):caixa((6.955,s*.92,.86),(.05,.4,.16),mat('farol','#FFF3D6',emi=9),.02)
    CENAS=lambda f:mira((14.6-1.2*suave(f/39),-10.6+.9*suave(f/39),1.55),(2.3,0,2.9),25.5);TOT=40
else:
    ceu([(0,'#8FA3B5'),(.49,'#7E93A6'),(.53,'#F4F8FB'),(.7,'#B9CBDA'),(1,'#7F97AE')],.5);chao(mat('ch','#FFFFFF',.5),True)
    luz((0,-15,10),13,1150,ty=3);luz((14,-7,8),5,700);luz((-13,9,8),7,650);luz((0,14,10),13,900,ty=3);luz((0,0,13),13,500,ty=3);TOT=1
    if CENA=='gira':
        TOT=96
        def CENAS(f):t=f/95;a=math.radians(28-262*suave(t));r=22;mira((r*math.cos(a),r*math.sin(a),4.2-1.0*math.sin(math.pi*t)),(0,0,1.62),50)
    else:CENAS=lambda f:{'lado':lambda:mira((0,-60,2.2),(0,0,1.9),142),'perto':lambda:mira((2.3,-8.2,1.25),(.75,-L,1.0),36),'tras':lambda:mira((-15.5,-11,3.6),(-2.2,0,1.7),48),'frente':lambda:mira((16,-10.5,2.4),(2.4,0,1.75),46)}[CENA]()
r=sc.render;r.engine='CYCLES';r.resolution_x=W;r.resolution_y=H;r.film_transparent=CENA!='estrada';r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA';r.threads_mode='FIXED';r.threads=4;r.use_persistent_data=True
y=sc.cycles;y.samples=AM;y.use_denoising=True;y.max_bounces=5;y.use_adaptive_sampling=True;y.adaptive_threshold=.04;sc.view_settings.view_transform='Standard';sc.view_settings.exposure=-.15 if CENA!='estrada' else 0
T=time.time()
for f in(range(QS[0],QS[1]+1) if QS else range(TOT)):
    CENAS(f);r.filepath=OUT if OUT.endswith('.png') else f'{OUT}/{f:03d}.png'
    if TOT>1 and os.path.exists(r.filepath) and not OUT.endswith('.png'):continue
    bpy.ops.render.render(write_still=True);print(CENA,f,round(time.time()-T),'s',flush=True)
