b=part("base")
tip=part("segment_32")
diameter=param("ball_diameter_mm",36)
wall=param("ball_wall_mm",1.2)
insertion=param("trimmed_tip_insertion_mm",6)
gap=param("contour_fit_clearance_mm",.3)
end=tip.end_point
end_plane=tip.end_frame
t=end_plane.z_dir
center=end+t*(diameter/2-insertion)
def contour(u):
 w=b.tube_w+(b.tip_end_side-b.tube_w)*(u-tip.a)/(1-tip.a)
 return b.frame(u)*RectangleRounded(w+2*gap,w+2*gap,b.edge_r+gap)
cut_us=[tip.a+(tip.end_u-tip.a)*j/36 for j in range(37)]
contour_cutter=loft([contour(u) for u in cut_us])
shell=Pos(center)*Sphere(diameter/2)-Pos(center)*Sphere(diameter/2-wall)
body=(shell-contour_cutter).fix()
assert len(body.solids())==1
body.color=srgb("#f0e7d9",.72)
publish("top_ball",body,"v3贴合原尖端的空心球",material="petg",process="fdm",print_up="-y")
print("Contour fit gap",gap,"Ball top",center.Z+diameter/2)
