"""Mascote da Fama Turismo: a malinha de pelúcia, com pelo 3D de verdade.
Uso: python3 mascote.py POSE SAIDA.png [largura] [amostras] [fecha] [v1-4]  |  python3 mascote.py anima PASTA [largura] [amostras] grava o aceno falando, em 24 quadros   poses: veja POSES no fim"""
import bpy,sys,math,random,time
from mathutils import Vector,Matrix,Euler
T0=time.time();POSE,OUT=sys.argv[1:3];LARG=int(sys.argv[3]) if len(sys.argv)>3 else 500;AM=int(sys.argv[4]) if len(sys.argv)>4 else 32;PISCA='fecha' in sys.argv;VER=next((a[1:] for a in sys.argv if a[0]=='v' and a[1:].isdigit()),'3')
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;col=sc.collection
lin=lambda h:tuple(((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in(int(h[i:i+2],16)/255 for i in(1,3,5)))+(1,)
AZUL,CORAL,BRANCO,PRETO,NEV,PALHA=map(lin,('#1D4A80','#F0764F','#FFFFFF','#0A0C10','#DCE8F0','#E3B873'))
def mat(n,cor,rug=.5,coat=0,sheen=0,metal=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;i=m.node_tree.nodes['Principled BSDF'].inputs;i['Base Color'].default_value=cor;i['Roughness'].default_value=rug;i['Coat Weight'].default_value=coat;i['Sheen Weight'].default_value=sheen;i['Metallic'].default_value=metal;return m
def matpelo(n,cor,claro=1.0):
    """pelo: cor com pequena variação fio a fio e ponta mais clara"""
    m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=.62;b.inputs['Sheen Weight'].default_value=.6;b.inputs['Sheen Roughness'].default_value=.4;b.inputs['Specular IOR Level'].default_value=.25
    h=N.new('ShaderNodeHairInfo');r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=tuple(c*.78 for c in cor[:3])+(1,);r.color_ramp.elements[1].color=tuple(min(1,c*1.5*claro+.03) for c in cor[:3])+(1,)
    v=N.new('ShaderNodeHueSaturation');mr=N.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=.8;mr.inputs['To Max'].default_value=1.2
    L.new(h.outputs['Intercept'],r.inputs[0]);L.new(h.outputs['Random'],mr.inputs[0]);L.new(mr.outputs[0],v.inputs['Value']);L.new(r.outputs[0],v.inputs['Color']);L.new(v.outputs[0],b.inputs['Base Color']);return m
VERSOES={ # corpo, alça e braços, rodinhas, avião, bochechas, medidas (x,y,z,quadrado), pelo, olhos
'1':dict(corpo='#1F4F8C',braco='#1F4F8C',roda='#FF7A50',aviao='#FF7A50',boch='#FF7A50',dim=(1.02,.62,1.12,3.1),pelo=.095,olho='grande'),
'2':dict(corpo='#F4F7FA',braco='#1D4478',roda='#1D4478',aviao='#FF7A50',boch='#FFA184',dim=(1.06,.72,1.08,2.6),pelo=.15,olho='conta'),
'3':dict(corpo='#FA7350',braco='#1D4478',roda='#1D4478',aviao='#F7FAFC',boch='#FF5E6E',dim=(.98,.62,1.16,3.6),pelo=.085,olho='grande'),
'4':dict(corpo='#6FAEE0',braco='#6FAEE0',roda='#FF7A50',aviao='#FFFFFF',boch='#FF9474',dim=(1.2,.8,.98,2.45),pelo=.13,olho='conta')}
E_=VERSOES[VER];P_CORPO,P_BRACO,P_RODA,P_AVIAO,P_BOCH=[matpelo('pelo_'+k,lin(E_[k]),.72 if E_[k][1]=='F' and E_[k][3]=='F' else 1) for k in('corpo','braco','roda','aviao','boch')]
OLHO,ESCL,TUBO=mat('olho',PRETO,.05,1),mat('esclera',lin('#F8FAFC'),.12,1),mat('traco',PRETO,.25,.6)
def novo(n,V,F,m=None,sub=0,liso=True):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(v) for v in V],[],F);me.update();o=bpy.data.objects.new(n,me);col.objects.link(o)
    if m:me.materials.append(m)
    if liso:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if sub:s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=sub
    return o
def esfera(n,r=1,m=None,seg=48,exp=2.0,esc=(1,1,1),t=(0,0,0),rot=(0,0,0)):
    """superelipsoide: exp 2 = bola, maior = mais quadradinha"""
    V,F=[],[];R=seg//2;f=lambda c:math.copysign(abs(c)**(2/exp),c)
    for i in range(R+1):
        a=-math.pi/2+math.pi*i/R
        for j in range(seg):
            b=2*math.pi*j/seg;V.append((r*esc[0]*f(math.cos(a))*f(math.cos(b)),r*esc[1]*f(math.cos(a))*f(math.sin(b)),r*esc[2]*f(math.sin(a))))
    for i in range(R):
        for j in range(seg):
            q=[i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j]
            F.append(q)
    o=novo(n,V,F,m);w=o.modifiers.new('w','WELD');w.merge_threshold=1e-4;o.location=t;o.rotation_euler=rot;return o
def curva(n,P,r,m,fecha=False,res=24,tipo='BEZIER'):
    c=bpy.data.curves.new(n,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=8;c.resolution_u=res;c.use_fill_caps=True;s=c.splines.new('BEZIER');s.bezier_points.add(len(P)-1);s.use_cyclic_u=fecha
    for b,p in zip(s.bezier_points,P):b.co=p;b.handle_left_type=b.handle_right_type='AUTO'
    c.materials.append(m);o=bpy.data.objects.new(n,c);col.objects.link(o)
    for p in(P[0],P[-1]) if not fecha else():
        esfera(n+'_p',r,m,16,t=p).parent=o
    return o
def malha(o):
    dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));n=bpy.data.objects.new(o.name+'_m',me);n.matrix_world=o.matrix_world.copy();col.objects.link(n)
    for c in list(o.children):bpy.data.objects.remove(c)
    bpy.data.objects.remove(o);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));return n
DENS=float(next((a[1:] for a in sys.argv if a[0]=='d' and a[1:2] in '0123'),1.5)) if len(sys.argv)>3 else 1.5
def pelo(o,m,comp=.085,n=60000,sem=1,raio=.0036,grupo=None):
    """cobre a peça com pelúcia: fios curtos, em tufos, com leve cacho"""
    me=o.data;me.materials.clear();me.materials.append(m);o.modifiers.new('pelo','PARTICLE_SYSTEM');ps=o.particle_systems[0];s=ps.settings;ps.seed=sem;s.type='HAIR';s.count=int(n*DENS/6);s.hair_length=comp;s.hair_step=4;s.render_step=4;s.display_step=3
    s.emit_from='FACE';s.use_emit_random=True;s.distribution='RAND';s.use_modifier_stack=True;s.child_type='INTERPOLATED';s.rendered_child_count=6;s.child_percent=6
    s.clump_factor=.45;s.clump_shape=.2;s.roughness_1=.012;s.roughness_1_size=.4;s.roughness_2=.028;s.roughness_2_size=.6;s.roughness_endpoint=.03;s.length_random=.35;s.child_length=1;s.kink='CURL';s.kink_amplitude=.008;s.kink_frequency=2.2
    s.root_radius=raio/.01*1;s.tip_radius=raio*.25/.01;s.radius_scale=.01;s.shape=.2;s.normal_factor=.0;s.brownian_factor=.02;s.effector_weights.gravity=.0
    if grupo:ps.vertex_group_density=grupo
    return o
# ---------- corpo da malinha (frente = -Y)
LX,LY,LZ,EXP=E_['dim']
raiz=bpy.data.objects.new('raiz',None);col.objects.link(raiz)
def filho(o,p=None):o.parent=p or raiz;return o
corpo=esfera('corpo',1,None,96,EXP,(LX,LY,LZ));_r=corpo.modifiers.new('r','REMESH');_r.mode='VOXEL';_r.voxel_size=.05;_s=corpo.modifiers.new('s','SMOOTH');_s.iterations=6;corpo=filho(malha(corpo))
def frente(x,z,fora=0):
    """ponto na superfície da frente"""
    k=1-min(.999,abs(z/LZ)**EXP);r=k**(1/EXP);q=max(0,r**EXP-abs(x/LX)**EXP);return Vector((x,-LY*q**(1/EXP)-fora,z))
def normal(x,z):
    e=.01;a=frente(x+e,z)-frente(x-e,z);b=frente(x,z+e)-frente(x,z-e);return a.cross(b).normalized()
def vira(o,x,z,fora=0,gira=0):
    n=normal(x,z);o.matrix_local=Matrix.Translation(frente(x,z)+n*fora)@n.to_track_quat('-Y','Z').to_matrix().to_4x4()@Matrix.Rotation(gira,4,'Y');return o
def monta(p):
    g=corpo.vertex_groups.new(name='d');OL=[(-.3,.34*LZ),(.3,.34*LZ)];fo=E_['pelo']-.095
    g.add(range(len(corpo.data.vertices)),1,'REPLACE')
    pelo(corpo,P_CORPO,E_['pelo'],170000,3)
    # alça, com pelo
    al=malha(curva('alca',[(-.4,0,LZ-.17),(-.41,0,LZ+.24),(-.26,0,LZ+.43),(0,0,LZ+.46),(.26,0,LZ+.43),(.41,0,LZ+.24),(.4,0,LZ-.17)],.105,P_BRACO));filho(al);pelo(al,P_BRACO,.06,30000,4)
    # rodinhas de pelúcia
    for x in(-.52,.52):
        for y in(-.2,.24):
            r=filho(esfera('roda',.235,None,32,2.2,(1,.92,.86),(x,y,-LZ-.08)));pelo(r,P_RODA,.055,14000,5)
    aviao(p)
    if p.get('extra'):EXTRAS[p['extra']]()
    # bracinhos
    for lado,b in((-1,p.get('be','baixo')),(1,p.get('bd','baixo'))):braco(lado,b)
    depois(p)
    # rosto
    ol=p.get('olhos','abertos')
    for k,(x,z) in enumerate(OL if p.get('extra')!='praia' else []):
        tipo=ol if isinstance(ol,str) else ol[k]
        if PISCA and tipo=='abertos':tipo='feliz'
        if tipo=='abertos' and E_['olho']=='conta':
            q=vira(filho(esfera('pup',.125,OLHO,48,2,(1,.5,1.22))),x,z,.075+fo)
            filho(esfera('b1',.04,BRI,24,2,(1,.4,1),(-.035,-.058,.062)),q);filho(esfera('b2',.018,BRI,16,2,(1,.4,1),(.045,-.058,-.05)),q)
        elif tipo=='abertos':
            e=vira(filho(esfera('escl',.205,ESCL,48,2,(1,.42,1.12))),x,z,.075+fo)
            dx,dz=p.get('olhar',(.0,.0));q=filho(esfera('pup',.142,OLHO,48,2,(1,.42,1.1),(dx*.06-(.02 if x>0 else -.02),-.05,dz*.06-.005)),e)
            filho(esfera('b1',.042,BRI,24,2,(1,.4,1),(-.045,-.055,.055)),q);filho(esfera('b2',.02,BRI,16,2,(1,.4,1),(.045,-.06,-.05)),q)
        else:
            s=1 if tipo=='feliz' else -1;w=.155;P=[(-w,0,-.05*s),(-w*.55,-.01,.045*s),(0,-.015,.075*s),(w*.55,-.01,.045*s),(w,0,-.05*s)];vira(filho(curva('fech',P,.027,TUBO)),x,z,.115+fo)
    # bochechas
    for x in(-.6,.6):
        b=vira(filho(esfera('boch',.125,None,24,2,(1.15,.3,.8))),x*LX/1.02,.08,.045+fo);pelo(b,P_BOCH,.045,6000,8)
    boca=p.get('boca','sorriso')
    by=-.07 if p.get('extra')=='praia' else 0
    if boca=='sorriso':vira(filho(curva('boca',[(-.13,.005,.035),(-.07,-.01,-.03),(0,-.015,-.052),(.07,-.01,-.03),(.13,.005,.035)],.022,TUBO)),0,.13,.11+fo)
    elif boca=='aberta':
        a=vira(filho(esfera('boca',.15,mat('dentro',lin('#4A1220'),.35),40,2.2,(1,.32,.85))),0,.1+by,.07+fo);filho(esfera('ling',.09,mat('lingua',lin('#F0705F'),.3,.4),24,2,(1.1,.4,.6),(0,-.028,-.055)),a)
    elif boca=='o':vira(filho(esfera('boca',.065,mat('dentro',lin('#4A1220'),.35),24,2,(1,.4,1.15))),0,.11,.09+fo)
AV='M29 0C29 -2.8 26.5 -3.6 23 -3.6H8L-7 -23H-13.5L-4 -3.6H-18L-23.5 -11H-28.5L-25.5 0L-28.5 11H-23.5L-18 3.6H-4L-13.5 23H-7L8 3.6H23C26.5 3.6 29 2.8 29 0Z'
def aviao(p):
    """o avião da logo, em feltro fofinho, no peito"""
    c=bpy.data.curves.new('av','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=.02;c.bevel_depth=.022;c.bevel_resolution=4;s=c.splines.new('POLY');Q=[(29,0),(28,-2.4),(23,-3.6),(8,-3.6),(-7,-23),(-13.5,-23),(-4,-3.6),(-18,-3.6),(-23.5,-11),(-28.5,-11),(-25.5,0),(-28.5,11),(-23.5,11),(-18,3.6),(-4,3.6),(-13.5,23),(-7,23),(8,3.6),(23,3.6),(28,2.4)]
    s.points.add(len(Q)-1);s.use_cyclic_u=True;e=.0118
    for a,(x,y) in zip(s.points,Q):a.co=(x*e,-y*e,0,1)
    o=bpy.data.objects.new('av',c);col.objects.link(o);m=malha(o);m.modifiers.new('r','REMESH').mode='VOXEL';m.modifiers['r'].voxel_size=.012;m=malha(m)
    b=filho(bpy.data.objects.new('avb',None));col.objects.link(b);vira(b,0,-.41*LZ,E_['pelo']*.9);m.parent=b;m.matrix_local=Matrix.Rotation(-math.radians(38),4,'Y')@Matrix.Rotation(math.pi/2,4,'X');pelo(m,P_AVIAO,.03,34000,9,.0034)
MAOS={}
def braco(l,tipo):
    B={'baixo':[(.93,-.1,-.12),(1.16,-.22,-.3),(1.2,-.36,-.5)],'aceno':[(.93,-.06,.05),(1.26,-.18,.22),(1.36,-.26,.62)],'alto':[(.9,-.02,.2),(1.18,-.08,.6),(1.2,-.12,1.0)],'cintura':[(.93,-.1,-.1),(1.3,-.2,-.22),(1.06,-.52,-.42)],'segura':[(.93,-.16,-.12),(1.18,-.5,-.26),(1.0,-.88,-.12)],'boca':[(.93,-.16,-.1),(1.08,-.6,-.16),(.62,-.92,.0)],'aponta':[(.93,-.1,0),(1.28,-.2,.06),(1.62,-.28,.2)]}[tipo]
    P=[(l*(x*LX/1.02),y,z) for x,y,z in B];a=malha(curva('braco',P,.125,P_BRACO));filho(a);pelo(a,P_BRACO,.07,24000,6);m=filho(esfera('mao',.165,None,32,2,(1,1,1),P[-1]));pelo(m,P_BRACO,.07,16000,7);MAOS[l]=Vector(P[-1])
import os
RZ=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../..')
def matimg(arq,rug=.35):
    m=mat('img',BRANCO,rug,.3);N=m.node_tree;x=N.nodes.new('ShaderNodeTexImage');x.image=bpy.data.images.load(arq);N.links.new(x.outputs[0],N.nodes['Principled BSDF'].inputs['Base Color']);return m
def placa(w,h,esp,arq,cor,raio=.04):
    """cartão ou celular: caixa arredondada com a imagem na frente (frente = -Y)"""
    e=bpy.data.objects.new('placa',None);col.objects.link(e)
    b=novo('cx',[(x*w/2,y*esp/2,z*h/2) for x in(-1,1) for y in(-1,1) for z in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],mat('cx',lin(cor),.3,.5),liso=False);v=b.modifiers.new('b','BEVEL');v.width=raio;v.segments=5;v.limit_method='ANGLE';b.parent=e
    g=raio*.45;P=novo('im',[(-w/2+g,-esp/2-.003,-h/2+g),(w/2-g,-esp/2-.003,-h/2+g),(w/2-g,-esp/2-.003,h/2-g),(-w/2+g,-esp/2-.003,h/2-g)],[(0,1,2,3)],matimg(arq),liso=False);u=P.data.uv_layers.new(name='UV')
    for l,c in zip(u.data,((0,0),(1,0),(1,1),(0,1))):l.uv=c
    P.parent=e;return e
def disco(perfil,m,n='d',seg=72):
    """peça de revolução a partir de um perfil (raio,altura)"""
    V=[(r*math.cos(2*math.pi*j/seg),r*math.sin(2*math.pi*j/seg),z) for r,z in perfil for j in range(seg)];k=len(perfil);return novo(n,V,[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(k-1) for j in range(seg)]+[tuple(range((k-1)*seg,k*seg))],m)
def x_oculos():
    a=mat('arm',BRANCO,.18,1);v=mat('lente',lin('#0E2136'),.04,1);z=.34*LZ
    for x in(-.31,.31):
        q=vira(filho(esfera('aro',.31,a,64,2.5,(1,.16,.76))),x,z+.05,.16);filho(esfera('len',.262,v,64,2.5,(1,.2,.73),(0,-.018,0)),q)
    vira(filho(curva('ponte',[(-.09,0,.05),(0,-.02,.08),(.09,0,.05)],.03,a)),0,z+.05,.19)
def x_chapeu():
    m=mat('palha',PALHA,.75,0,.3);N=m.node_tree;t=N.nodes.new('ShaderNodeTexCoord');w=N.nodes.new('ShaderNodeTexWave');w.wave_type='RINGS';w.rings_direction='Z';w.inputs['Scale'].default_value=9;w.inputs['Distortion'].default_value=.6;b=N.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.9;b.inputs['Distance'].default_value=.02
    c=N.nodes.new('ShaderNodeValToRGB');c.color_ramp.elements[0].color=lin('#C48A45');c.color_ramp.elements[1].color=lin('#F2CF92');L=N.links.new;L(t.outputs['Object'],w.inputs[0]);L(w.outputs[1],b.inputs['Height']);L(b.outputs[0],N.nodes['Principled BSDF'].inputs['Normal']);L(w.outputs[1],c.inputs[0]);L(c.outputs[0],N.nodes['Principled BSDF'].inputs['Base Color'])
    e=filho(bpy.data.objects.new('ch',None));col.objects.link(e);h=disco([(.46,-.02),(.84,-.085),(.87,-.06),(.84,-.045),(.47,.03),(.44,.2),(.39,.36),(.27,.44),(.1,.455),(.02,.45)],m);h.parent=e;f=disco([(.475,.02),(.482,.05),(.465,.13),(.445,.14)],mat('fita',lin('#1D4478'),.5,.2));f.data.polygons[-1].hide_render if 0 else 0;f.parent=e
    e.location=(-.52,-.1,LZ+.0);e.rotation_euler=(math.radians(14),math.radians(-27),0)
def x_quepe():
    a,pv,d=mat('qp',lin('#16365F'),.7,0,.5),mat('aba',lin('#0B1626'),.12,1),mat('our',lin('#F5C15A'),.25,.5,0,.6);e=filho(bpy.data.objects.new('qp',None));col.objects.link(e)
    disco([(.42,0),(.43,.16),(.6,.31),(.6,.37),(.5,.42),(.2,.45),(.02,.45)],a).parent=e;disco([(.43,.03),(.445,.05),(.445,.13),(.43,.15)],mat('fx',CORAL,.4,.3)).parent=e
    esfera('aba',.4,pv,48,2,(1.04,.8,.09),(0,-.27,.0),(math.radians(16),0,0)).parent=e;esfera('ins',.075,d,24,2,(1,.4,1.1),(0,-.545,.27),(math.radians(-25),0,0)).parent=e
    e.location=(0,-.1,LZ+.02);e.scale=(1.06,1.06,1.06)
def namao(o,l,d=(0,0,0),r=(0,0,0)):filho(o);o.location=MAOS[l]+Vector(d);o.rotation_euler=[math.radians(v) for v in r]
def depois(p):
    x=p.get('mao')
    if x=='cartao':namao(placa(1.12,.53,.03,RZ+'/Identidade_08/09_Cartoes_de_Viagem/Imagens/03_porto_seguro_frente.jpg','#FFFFFF',.03),1,(.12,-.2,.12),(0,-10,12))
    if x=='celular':namao(placa(.62,1.3,.09,RZ+'/src/video_socios/build/t/home_cel.png','#0E1722',.085),1,(.02,-.2,.26),(0,8,16))
EXTRAS={'praia':lambda:(x_oculos(),x_chapeu()),'quepe':x_quepe}
BRI=mat('brilho',BRANCO,.1);BRI.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=BRANCO;BRI.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.2
# ---------- luz, câmera e render
def luz(n,loc,tam,forca,cor=(1,1,1),alvo=(0,0,.1)):
    l=bpy.data.lights.new(n,'AREA');l.size=tam;l.energy=forca;l.color=cor;o=bpy.data.objects.new(n,l);col.objects.link(o);o.location=loc;o.rotation_euler=(Vector(alvo)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def fotografa(p,grava=True):
    luz('chave',(-3.4,-4.2,4.6),2.6,420,(1,.97,.93));luz('preench',(4.4,-3.4,1.6),3.5,150,(.86,.93,1));luz('contra',(2.6,3.6,3.8),2,520,(1,.9,.82));luz('contra2',(-3.4,3.2,2.4),2,330,(.8,.9,1))
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.82,.9,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.75
    raiz.rotation_euler=Euler([math.radians(v) for v in p.get('gira',(0,0,0))])
    c=bpy.data.cameras.new('c');c.lens=85;o=bpy.data.objects.new('c',c);col.objects.link(o);alvo=Vector(p.get('alvo',(0,0,.16)));o.location=alvo+Vector((0,-p.get('dist',9.6),.55));o.rotation_euler=(alvo-o.location).to_track_quat('-Z','Y').to_euler();sc.camera=o
    r=sc.render;r.engine='CYCLES';r.resolution_x=LARG;r.resolution_y=int(LARG*p.get('prop',1.12));r.film_transparent=True;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA';r.filepath=OUT;r.threads_mode='FIXED';r.threads=4
    y=sc.cycles;y.samples=AM;y.use_denoising=True;y.max_bounces=5;y.transparent_max_bounces=6;y.use_adaptive_sampling=True;y.adaptive_threshold=.03
    sc.cycles_curves.shape='RIBBONS';sc.cycles_curves.subdivisions=2
    sc.view_settings.view_transform='AgX' if 0 else 'Standard';sc.view_settings.exposure=.18
    if grava:bpy.ops.render.render(write_still=True)
POSES={
'oi':dict(bd='aceno',be='cintura',gira=(0,3,-8),boca='aberta'),
'praia':dict(bd='aceno',be='cintura',gira=(0,-3,8),boca='aberta',extra='praia',alvo=(0,0,.25),dist=10.4),
'verao':dict(bd='aponta',be='cintura',gira=(0,3,-12),boca='aberta',extra='praia',alvo=(.2,0,.25),dist=10.4),
'embarque':dict(bd='segura',be='baixo',gira=(0,3,-10),mao='cartao',alvo=(.1,0,.16)),
'celular':dict(bd='segura',be='baixo',gira=(0,-2,-8),mao='celular',olhar=(1,-.6),alvo=(.1,0,.16)),
'comemora':dict(bd='alto',be='alto',gira=(0,4,6),boca='aberta',olhos='feliz'),
'pisca':dict(bd='aceno',be='cintura',gira=(0,-5,9),olhos=('abertos','feliz')),
'dorme':dict(gira=(0,-9,8),olhos='dorme',boca='o'),
'pensa':dict(bd='boca',be='cintura',gira=(0,4,-8),olhar=(-1,1.3),boca='o'),
'aponta':dict(bd='aponta',be='cintura',gira=(0,3,-12),boca='aberta',olhar=(1,.3),alvo=(.2,0,.16)),
'motorista':dict(bd='aceno',be='cintura',gira=(0,-3,8),extra='quepe',alvo=(0,0,.12),dist=10)}
def anima():
    """aceno falando: 24 quadros a 15 por segundo, em ciclo"""
    p=dict(POSES['oi'],gira=(0,0,-6));monta(p);ab=[o for o in bpy.data.objects if o.name.startswith(('boca','ling'))]
    fecho=[vira(filho(curva('riso',[(-.13,.005,.035),(-.07,-.01,-.03),(0,-.015,-.052),(.07,-.01,-.03),(.13,.005,.035)],.022,TUBO)),0,.13,.11)];fecho+=fecho[0].children
    olhos=[o for o in bpy.data.objects if o.name.startswith(('escl','pup','b1','b2'))];fe=[]
    for x in(-.3,.3):
        w=.155;c=vira(filho(curva('fe',[(-w,0,-.05),(-w*.55,-.01,.045),(0,-.015,.075),(w*.55,-.01,.045),(w,0,-.05)],.027,TUBO)),x,.34*LZ,.115);fe+=[c,*c.children]
    omb=filho(bpy.data.objects.new('ombro',None));col.objects.link(omb);omb.location=(.93*LX/1.02,-.06,.05);bpy.context.view_layer.update()
    for o in list(raiz.children):
        if o.name.startswith(('braco','mao')) and (o.matrix_world@o.data.vertices[0].co).x>.5:o.parent=omb;o.matrix_parent_inverse=omb.matrix_basis.inverted()
    fotografa(p,False);FALA=[1,1,0,1,1,1,0,0,1,1,0,1,1,0,0,1,1,1,0,1,1,0,0,0]
    for f in range(24):
        a=2*math.pi*f/24;omb.rotation_euler=(0,math.radians(-6+17*math.sin(2*a)),0);raiz.rotation_euler=(0,math.radians(3.2*math.sin(a)),math.radians(-6+3*math.sin(a+1)));raiz.location.z=.035*abs(math.sin(2*a));e=1+.012*math.sin(4*a);raiz.scale=(1/e,1/e,e)
        for o in ab:o.hide_render=not FALA[f]
        for o in fecho:o.hide_render=bool(FALA[f])
        for o in olhos:o.hide_render=f in(17,18)
        for o in fe:o.hide_render=f not in(17,18)
        sc.render.filepath=f'{OUT}/{f:02d}.png'
        if not os.path.exists(sc.render.filepath):bpy.ops.render.render(write_still=True);print('quadro',f,round(time.time()-T0),'s',flush=True)
if __name__=='__main__':
    if POSE=='anima':anima();sys.exit()
    p=POSES[POSE];monta(p);fotografa(p);print(POSE,'ok',round(time.time()-T0),'s')
