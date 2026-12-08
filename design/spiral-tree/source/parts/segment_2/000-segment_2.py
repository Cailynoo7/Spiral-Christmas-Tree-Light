b=part("base")
index=param("segment_index",1)
a=b.at_length(b.arc[-1]*index/b.count+.08)
c=b.at_length(b.arc[-1]*(index+1)/b.count-.08)
ca=b.at_length(b.arc[-1]*(index+1)/b.count-1.5)
cb=b.at_length(b.arc[-1]*(index+1)/b.count+b.joint_len)
male=b.tube_w-2*b.wall-2*b.joint_gap
lumen=male-2*b.wall
def block(lo,hi,size,rad):
    return loft([b.frame(lo+(hi-lo)*j/24)*RectangleRounded(size,size,rad) for j in range(25)])
outer=block(a,c,b.tube_w,b.edge_r)
collar=block(ca,cb,male,b.edge_r)
main_hole=block(a,ca,b.tube_w-2*b.wall,.3)
through_hole=block(a,cb,lumen,.3)
assert outer.is_valid and collar.is_valid
body=(outer+collar)-main_hole-through_hole
body=body.fix()
assert body.is_valid and body.volume>0 and len(body.solids())==1
body.color=srgb("#f0e7d9",.72)
t=b.frame(a).z_dir
publish("seg_02",body,"白色连续方管 2",material="petg",process="fdm",print_up=(t.X,t.Y,t.Z))
