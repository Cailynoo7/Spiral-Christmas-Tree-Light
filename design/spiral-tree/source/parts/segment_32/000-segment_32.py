# cell: segment_32
# cell: segment_32
# cell: segment_32
b=part("base")
index=param("segment_index",31)
tip_d=b.tip_end_side
a=b.at_length(b.arc[-1]*31/b.count+.08)
c=1.0
def section(u,inside=False):
    f=(u-a)/(c-a)
    w=b.tube_w+(tip_d-b.tube_w)*f
    h=b.tube_h+(tip_d-b.tube_h)*f
    if inside: w-=2*b.wall; h-=2*b.wall
    return b.frame(u)*RectangleRounded(w,h,.3 if inside else b.edge_r)
trim_length=param("hidden_tip_trim_mm",12)
end_u=b.at_length(b.arc[-1]-trim_length)
end_point=b.point(end_u)
end_frame=b.frame(end_u)
end_side=b.tube_w+(tip_d-b.tube_w)*(end_u-a)/(1-a)
outer=loft([section(a+(end_u-a)*j/36) for j in range(37)])
end_inner=end_u
inside=loft([section(a+(end_inner-a)*j/36,True) for j in range(37)])
body=(outer-inside).fix()
assert end_side-2*b.wall>=3.9
assert len(body.solids())==1
body.color=srgb("#f0e7d9",.72)
t=b.frame(a).z_dir
publish("seg_32",body,"v2原收尖截短贯通末段",material="petg",process="fdm",print_up=(t.X,t.Y,t.Z))