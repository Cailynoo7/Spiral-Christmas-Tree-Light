# cell: stem_white
# cell: stem_white
b=part("base")
gap=param("stem_seam_gap",.2)
z0=b.base_h+b.stem_step+gap/2
z1=b.base_h+2*b.stem_step
body=Pos(0,0,z0)*extrude(RectangleRounded(b.stem_d,b.stem_d,b.edge_r)-RectangleRounded(b.stem_bore,b.stem_bore,.3),b.stem_step-gap)
extra_gap=param("blend_extra_clearance",.2)
male=b.tube_w-2*b.wall-2*b.joint_gap-2*extra_gap
male_inner=male-2*b.wall
sleeve=Pos(0,0,z1-1)*extrude(RectangleRounded(male,male,.6)-RectangleRounded(male_inner,male_inner,.3),b.joint_len+1)
body=body+sleeve
assert len(body.solids())==1
assert body.volume>0
body.color=srgb("#f0e7d9",.72)
publish("stem_white",body,"白色方形树干",material="petg",process="fdm",print_up="+z")
