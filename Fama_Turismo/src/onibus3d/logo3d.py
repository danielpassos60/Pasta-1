"""A mala da logo em 3D, girando. Uso: python3 logo3d.py PASTA [lado] [amostras] [quadros...]"""
import bpy,sys,math,os
from mathutils import Vector,Matrix
OUT=sys.argv[1];L=int(sys.argv[2]) if len(sys.argv)>2 else 900;AM=int(sys.argv[3]) if len(sys.argv)>3 else 16;TOT=60;QS=[int(a) for a in sys.argv[4:]] or range(TOT)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;col=sc.collection
lin=lambda h:tuple(((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in(int(h[i:i+2],16)/255 for i in(1,3,5)))+(1,)
def mat(n,c,r=.3,coat=.8):
    m=bpy.data.materials.new(n);m.use_nodes=True;i=m.node_tree.nodes['Principled BSDF'].inputs;i['Base Color'].default_value=lin(c);i['Roughness'].default_value=r;i['Coat Weight'].default_value=coat;i['Coat Roughness'].default_value=.08;return m
MAR,COR,BR=mat('m','#16304E'),mat('c','#EE7450',.35),mat('b','#FFFFFF',.35);S=.03;raiz=bpy.data.objects.new('r',None);col.objects.link(raiz)
def peca(pts,m,prof,bis,y=0,furos=(),mw=None,eng=0):
    """contorno (coordenadas do SVG da logo) extrudado com borda arredondada"""
    c=bpy.data.curves.new('p','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=prof;c.bevel_depth=bis;c.bevel_resolution=6;c.offset=eng-bis
    for P in[pts,*furos]:
        s=c.splines.new('POLY');s.points.add(len(P)-1);s.use_cyclic_u=True
        for a,(x,z) in zip(s.points,P):a.co=((x-56)*S,-(z-58)*S,0,1)
    c.materials.append(m);o=bpy.data.objects.new('p',c);col.objects.link(o);o.parent=raiz;o.rotation_euler=(math.pi/2,0,0);o.location=(0,y,0);return o
def rr(x0,y0,x1,y1,r,n=10):return[(cx+r*math.cos(a),cy+r*math.sin(a)) for cx,cy,i in((x1-r,y0+r,-90),(x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180)) for a in(math.radians(i+90*k/n) for k in range(n+1))]
peca(rr(28,28,84,98,13),MAR,.3,.1)
peca([(42,31),(42,14)]+[(50-8*math.cos(a),14-8*math.sin(a)) for a in(k*math.pi/16 for k in range(1,9))]+[(62+8*math.sin(a),14-8*math.cos(a)) for a in(k*math.pi/16 for k in range(9))]+[(70,31),(63,31),(63,15),(61,13),(51,13),(49,15),(49,31)],MAR,.07,.03)
for x in(39,73):peca([(x+5.5*math.cos(k*math.pi/18),103.5+5.5*math.sin(k*math.pi/18)) for k in range(36)],MAR,.2,.05)
Q=[(29,0),(28,-2.4),(23,-3.6),(8,-3.6),(-7,-23),(-13.5,-23),(-4,-3.6),(-18,-3.6),(-23.5,-11),(-28.5,-11),(-25.5,0),(-28.5,11),(-23.5,11),(-18,3.6),(-4,3.6),(-13.5,23),(-7,23),(8,3.6),(23,3.6),(28,2.4)];g=math.radians(-38)
A=[(58+.8*(x*math.cos(g)-y*math.sin(g)),60+.8*(x*math.sin(g)+y*math.cos(g))) for x,y in Q]
for s in(-1,1):
    peca(A if s<0 else A,BR,.03,.025,s*.42,eng=.075);peca(A,COR,.06,.03,s*.47,eng=.012)
    for k in range(3):
        t=k/2;x=(1-t)**2*33+2*(1-t)*t*38+t*t*44-.0;z=(1-t)**2*90+2*(1-t)*t*82+t*t*76
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.07,location=((x-56)*S,s*.41,-(z-58)*S));o=bpy.context.object;o.scale.y=.5;o.data.materials.append(BR);o.parent=raiz;bpy.ops.object.shade_smooth()
def luz(loc,t,f,c=(1,1,1)):
    l=bpy.data.lights.new('l','AREA');l.size=t;l.energy=f;l.color=c;o=bpy.data.objects.new('l',l);col.objects.link(o);o.location=loc;o.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler()
luz((-4,-6,5),3,520);luz((5,-4,1),2.5,260,(.85,.92,1));luz((3,5,4),3,420,(1,.88,.8));luz((0,-7,-3),4,90)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.75,.85,.95,1);b.inputs[1].default_value=.55
c=bpy.data.cameras.new('c');c.lens=80;o=bpy.data.objects.new('c',c);col.objects.link(o);sc.camera=o;o.location=(0,-9.6,.5);o.rotation_euler=(Vector((0,0,.02))-o.location).to_track_quat('-Z','Y').to_euler()
r=sc.render;r.engine='CYCLES';r.resolution_x=r.resolution_y=L;r.film_transparent=True;r.image_settings.color_mode='RGBA';r.threads_mode='FIXED';r.threads=4;y=sc.cycles;y.samples=AM;y.use_denoising=True;y.max_bounces=4;sc.view_settings.view_transform='Standard'
for f in QS:
    t=f/(TOT-1);e=1-(1-t)**3;raiz.rotation_euler=(math.radians(8*(1-e)),0,math.radians(-300*(1-e)-14*(1-0)*(1 if 0 else 1)+0));raiz.rotation_euler.z=math.radians(-330*(1-e)-16);r.filepath=f'{OUT}/{f:03d}.png'
    if not os.path.exists(r.filepath) or len(QS)<5:bpy.ops.render.render(write_still=True);print('logo',f,'s',flush=True)
