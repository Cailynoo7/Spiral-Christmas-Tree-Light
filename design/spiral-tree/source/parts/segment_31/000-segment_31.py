# cell: segment_31
b=part("base")
index=param("segment_index",30)
a=b.bounds[index]
c=b.bounds[index+1]
# Arc-length gaps 0.16 mm leave a visible butt seam.
a=b.at_length(b.arc[-1]*index/b.count+0.08)
c=b.at_length(b.arc[-1]*(index+1)/b.count-0.08)
body=b.tube(a,c,b.tube_w,b.tube_h,b.wall)
if index < b.count-1:
    ca=b.at_length(b.arc[-1]*(index+1)/b.count-1.0)
    cb=b.at_length(b.arc[-1]*(index+1)/b.count+b.joint_len)
    sleeve=b.tube(ca,cb,b.tube_w-2*b.wall-2*b.joint_gap-0.6,b.tube_h-2*b.wall-2*b.joint_gap-0.6,b.wall)
    # Fill a short shoulder locally inside this segment to unite the sleeve.
    shoulder=b.tube(ca,c,b.tube_w,b.tube_h,2.7)
    body=body+shoulder+sleeve
else:
    cap_a=b.at_length(b.arc[-1]-1.2)
    body=body+loft([b.frame(cap_a)*RectangleRounded(b.tube_w,b.tube_h,1.8),b.frame(c)*RectangleRounded(b.tube_w,b.tube_h,1.8)])
body.color=srgb("#c52a3f",0.72)
t=b.frame(a).z_dir
publish("seg_31",body,"红管段 31",material="petg",process="fdm",print_up="+z")
