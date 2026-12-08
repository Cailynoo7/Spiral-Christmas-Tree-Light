# cell: root
b=part("base")
root_d=b.stem_d
bore_d=b.stem_bore
root_gap=param("root_clearance",0.3)
z0=b.base_h-b.root_attach_depth
z1=b.base_h+b.stem_step
body=Pos(0,0,z0)*extrude(RectangleRounded(root_d,root_d,b.edge_r)-RectangleRounded(bore_d,bore_d,.3),z1-z0)
flange=Pos(0,0,b.base_h)*extrude(RectangleRounded(b.root_flange_side,b.root_flange_side,2*b.scale)-RectangleRounded(bore_d,bore_d,.3),b.root_flange_t)
sleeve=Pos(0,0,z1-1)*extrude(RectangleRounded(bore_d-2*root_gap,bore_d-2*root_gap,.6)-RectangleRounded(6.4,6.4,.3),b.joint_len+1)
shoulder=Pos(0,0,z1-1)*extrude(RectangleRounded(root_d,root_d,b.edge_r)-RectangleRounded(6.4,6.4,.3),1)
body=body+flange+shoulder+sleeve
assert len(body.solids())==1
body.color=srgb("#c52a3f",.72)
publish("root",body,"红色方形树干 下",material="petg",process="fdm",print_up="+z")
