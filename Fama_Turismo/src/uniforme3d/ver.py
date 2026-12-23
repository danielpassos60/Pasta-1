import bpy,sys,math
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]);s=bpy.context.scene;bpy.data.objects['corpo'].hide_render=True;o=bpy.data.objects['camisa'];o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
s.render.engine='BLENDER_WORKBENCH' if 0 else 'CYCLES';s.cycles.samples=12;s.cycles.use_denoising=True
m=bpy.data.materials.new('m');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.35,.4,.5,1);o.data.materials.clear();o.data.materials.append(m)
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=.35
o2=o.copy();s.collection.objects.link(o2);o.location.x=-4.4;o2.location.x=4.4;o2.rotation_euler.z=math.pi
l=bpy.data.lights.new('l','AREA');l.size=6;l.energy=2600;lo=bpy.data.objects.new('l',l);lo.location=(-9,-14,8);s.collection.objects.link(lo)
from mathutils import Vector
lo.rotation_euler=(Vector((0,0,-4))-lo.location).to_track_quat('-Z','Y').to_euler()
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=17;co=bpy.data.objects.new('c',c);co.location=(0,-40,-3.7);co.rotation_euler=(math.pi/2,0,0);s.collection.objects.link(co);s.camera=co
s.render.resolution_x=1300;s.render.resolution_y=640;s.render.filepath=sys.argv[2];s.view_settings.view_transform='Standard';bpy.ops.render.render(write_still=True)
