import bpy,sys,math,mathutils
a=sys.argv[sys.argv.index('--')+1:]; src,out=a[0],a[1]; vistas=a[2].split(',')
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=src)
s=bpy.context.scene; s.render.engine='BLENDER_WORKBENCH'; s.display.shading.light='FLAT' if 'flat' in a else 'STUDIO'; s.display.shading.color_type='TEXTURE'
s.view_settings.view_transform='Standard'
s.render.resolution_x,s.render.resolution_y=int(__import__('os').environ.get('RW','900')),int(int(__import__('os').environ.get('RW','900'))*.8); s.world=bpy.data.worlds.new('w'); s.display.shading.background_type='VIEWPORT'; s.display.shading.background_color=(.35,.5,.6)
c=bpy.data.cameras.new('c');c.type='ORTHO';o=bpy.data.objects.new('c',c);s.collection.objects.link(o);s.camera=o
mn=[1e9]*3;mx=[-1e9]*3
for ob in bpy.data.objects:
  if ob.type=='MESH':
    for v in ob.bound_box:
      w=ob.matrix_world@mathutils.Vector(v)
      for i in range(3):mn[i]=min(mn[i],w[i]);mx[i]=max(mx[i],w[i])
ce=mathutils.Vector([(p+q)/2 for p,q in zip(mn,mx)]);print('CAJA',mn,mx);c.ortho_scale=1.05*max(q-p for p,q in zip(mn,mx))
for v in vistas:
  az,el=map(float,v.split('/'));az=math.radians(az);el=math.radians(el)
  d=mathutils.Vector((math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)));o.location=ce+d*5;o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
  s.render.filepath=f'{out}_{v.replace("/","_")}.png';bpy.ops.render.render(write_still=True)
