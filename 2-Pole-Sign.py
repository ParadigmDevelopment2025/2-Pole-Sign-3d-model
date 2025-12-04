import bpy

# ================================
# CONFIG — Adjust these values
# ================================
sign_width = 2.0
sign_height = 1.0
sign_thickness = 0.05

post_height = 2.5
post_width = 0.1
post_spacing = sign_width * 0.8
sign_elevation = 1.5

# ================================
# CREATE SIGN BOARD
# ================================
bpy.ops.mesh.primitive_cube_add(
    size=1,
    location=(0, 0, sign_elevation + sign_height / 2)
)
sign = bpy.context.object
sign.scale = (sign_width / 2, sign_thickness / 2, sign_height / 2)
sign.name = "RoadSign_Board"

# ================================
# CREATE LEFT POST
# ================================
left_x = -post_spacing / 2
bpy.ops.mesh.primitive_cube_add(
    size=1,
    location=(left_x, 0, post_height / 2)
)
post_left = bpy.context.object
post_left.scale = (post_width / 2, post_width / 2, post_height / 2)
post_left.name = "RoadSign_Post_Left"

# ================================
# CREATE RIGHT POST
# ================================
right_x = post_spacing / 2
bpy.ops.mesh.primitive_cube_add(
    size=1,
    location=(right_x, 0, post_height / 2)
)
post_right = bpy.context.object
post_right.scale = (post_width / 2, post_width / 2, post_height / 2)
post_right.name = "RoadSign_Post_Right"

print("2-post road sign successfully created!")
