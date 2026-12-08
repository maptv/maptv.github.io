# Render suppl/human.blend from directly above as a transparent PNG (suppl/human_top.png)
# for suppl/human_axes.R. Run from the project root:
#   blender -b suppl/human.blend --python suppl/human_top.py
# The .blend file is not modified: the camera and light exist only for this render.
# The render covers 1.6 m in 1600 px (1 px = 1 mm). The image corners and the shoulder and
# fingertip positions go to suppl/human_top.csv, which suppl/human_axes.R reads.
import math
import os

import bpy

out = os.path.join(os.path.dirname(bpy.data.filepath), "human_top.png")
s = bpy.context.scene

# Bounding box of the posed (deformed) mesh
dg = bpy.context.evaluated_depsgraph_get()
ev = bpy.data.objects["Human"].evaluated_get(dg)
ws = [ev.matrix_world @ v.co for v in ev.to_mesh().vertices]
lo = [min(w[i] for w in ws) for i in range(3)]
hi = [max(w[i] for w in ws) for i in range(3)]

# Orthographic camera looking straight down, +y (the direction the right arm points) up
size = 1.6  # metres covered by the square image
cx, cy = 0.0, (lo[1] + hi[1]) / 2
cam = bpy.data.objects.new("TopCam", bpy.data.cameras.new("TopCam"))
cam.data.type = 'ORTHO'
cam.data.ortho_scale = size
cam.location = (cx, cy, hi[2] + 1)
cam.rotation_euler = (0, 0, 0)
s.collection.objects.link(cam)
s.camera = cam

# Soft, nearly overhead sun plus bright ambient light, so the body has few dark shadows
sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", 'SUN'))
sun.data.energy = 3.5
sun.data.angle = math.radians(30)
sun.rotation_euler = (math.radians(8), math.radians(-5), 0)
s.collection.objects.link(sun)
if s.world is None:
    s.world = bpy.data.worlds.new("World")
s.world.use_nodes = True
s.world.node_tree.nodes["Background"].inputs[1].default_value = 1.2

r = s.render
r.resolution_x = r.resolution_y = 1600
r.resolution_percentage = 100
r.film_transparent = True
r.image_settings.file_format = 'PNG'
r.image_settings.color_mode = 'RGBA'
r.filepath = out
bpy.ops.render.render(write_still=True)

# Positions in Blender metres for suppl/human_axes.R: image corners, shoulder, fingertip
rig = bpy.data.objects["Human.rig"]
rows = [("lower_left", cx - size / 2, cy - size / 2),
        ("upper_right", cx + size / 2, cy + size / 2)]
for key, name, end in (("shoulder", "upperarm01.R", "head"),   # shoulder joint
                       ("tip", "finger3-3.R", "tail")):          # middle fingertip
    p = rig.matrix_world @ getattr(rig.pose.bones[name], end)
    rows.append((key, p.x, p.y))
with open(os.path.splitext(out)[0] + ".csv", "w") as f:
    f.write("point,x,y\n")
    for key, x, y in rows:
        f.write(f"{key},{x:.5f},{y:.5f}\n")
        print(key, round(x, 4), round(y, 4))
