# Frozen v1 geometry restored from the v1 source archive.
# Independent variant; retain the original world coordinates and never fit it together with the v3 tip.
import math
overall_height=param("overall_height_mm",300)
scale=overall_height/360.5586710846502
base_d=110*scale
base_h=24*scale
tree_r=100*scale
rise=275*scale
start_z=85*scale
turns=param("turns",4.25)
first_rise=60*scale
tube_w=16*scale
tube_h=tube_w
phase_deg=param("spiral_phase_deg",90)
edge_r=.6*scale
wall=param("tube_wall",1.2)
joint_len=param("joint_length",5)
joint_gap=param("joint_clearance",.3)
stem_d=tube_w
stem_bore=max(10*scale,9.4)
stem_step=12*scale
count=32
terminal_pitch=86.72881858841839*scale
initial_pitch=18*scale
blend_lift=42*scale
transition_pitch=66*scale
intro_fraction=param("stem_blend_fraction",.12)
tip_end_side=4*scale
root_flange_side=24*scale
root_flange_t=2*scale
root_attach_depth=3*scale
def coil_point(v):
    q=turns*v
    angle=2*math.pi*q+math.radians(phase_deg)
    if q<=1:
        end_slope=(.82/(turns-1))/.18
        g=(3-end_slope)*q*q+(end_slope-2)*q*q*q
        radius=tree_r*(1-.18*g)
        z=initial_pitch*q+(3*first_rise-2*initial_pitch-transition_pitch)*q*q+(initial_pitch+transition_pitch-2*first_rise)*q*q*q
    else:
        s=(q-1)/(turns-1)
        radius=tree_r*.82*(1-s)
        remaining=rise-first_rise
        a=transition_pitch*(turns-1)/remaining
        b=terminal_pitch*(turns-1)/remaining
        z=first_rise+remaining*(a*s+(3-2*a-b)*s*s+(a+b-2)*s*s*s)
    return Vector(radius*math.cos(angle),radius*math.sin(angle),start_z+z)
def coil_frame(v):
    eps=.000001
    tang=(coil_point(min(1,v+eps))-coil_point(max(0,v-eps))).normalized()
    return Plane(origin=coil_point(v),x_dir=Vector(tang.Y,-tang.X,0).normalized(),z_dir=tang)
blend_start=Vector(0,0,base_h+2*stem_step)
blend_end=coil_point(0)
blend_controls=[blend_start,blend_start+Vector(0,0,blend_lift),blend_end-coil_frame(0).z_dir*(70*scale),blend_end]
def intro_point(t):
    return blend_controls[0]*(1-t)**3+blend_controls[1]*3*t*(1-t)**2+blend_controls[2]*3*t*t*(1-t)+blend_controls[3]*t**3
def intro_tangent(t):
    return ((blend_controls[1]-blend_controls[0])*3*(1-t)**2+(blend_controls[2]-blend_controls[1])*6*(1-t)*t+(blend_controls[3]-blend_controls[2])*3*t*t).normalized()
def rotate_vec(v,k,angle):
    return v*math.cos(angle)+k.cross(v)*math.sin(angle)+k*k.dot(v)*(1-math.cos(angle))
assert all(intro_tangent(j/128).Z>0 for j in range(129)), 'Stem-to-coil blend must rise continuously'
intro_axes=[Vector(1,0,0)]
prev_t=intro_tangent(0)
for j in range(1,129):
    tt=intro_tangent(j/128)
    axis=prev_t.cross(tt)
    xx=intro_axes[-1]
    if axis.length>1e-10:
        xx=rotate_vec(xx,axis.normalized(),math.acos(max(-1,min(1,prev_t.dot(tt)))))
    xx=(xx-tt*xx.dot(tt)).normalized()
    intro_axes.append(xx)
    prev_t=tt
target_x=coil_frame(0).x_dir
end_t=intro_tangent(1)
end_x=intro_axes[-1]
roll=math.atan2(end_t.dot(end_x.cross(target_x)),end_x.dot(target_x))
def intro_frame(t):
    jj=min(127,int(t*128))
    f=t*128-jj
    xx=intro_axes[jj]*(1-f)+intro_axes[jj+1]*f
    tt=intro_tangent(t)
    xx=(xx-tt*xx.dot(tt)).normalized()
    xx=rotate_vec(xx,tt,roll*t*t*(3-2*t))
    return Plane(origin=intro_point(t),x_dir=xx,z_dir=tt)
def point(u):
    if u<intro_fraction:
        return intro_point(u/intro_fraction)
    return coil_point((u-intro_fraction)/(1-intro_fraction))
def frame(u):
    if u<intro_fraction:
        return intro_frame(u/intro_fraction)
    return coil_frame((u-intro_fraction)/(1-intro_fraction))
samples=[point(i/3000) for i in range(3001)]
arc=[0.]
for i in range(3000):
    arc.append(arc[-1]+(samples[i+1]-samples[i]).length)
def at_length(s):
    import bisect
    j=min(3000,max(1,bisect.bisect_left(arc,s)))
    return (j-1+(s-arc[j-1])/(arc[j]-arc[j-1]))/3000
bounds=[at_length(arc[-1]*i/count) for i in range(count+1)]
def tube(a,b,w,h,thick,closed=False):
    us=[a+(b-a)*j/24 for j in range(25)]
    out=loft([frame(u)*RectangleRounded(w,h,edge_r) for u in us])
    inside=loft([frame(u)*RectangleRounded(w-2*thick,h-2*thick,.3) for u in us])
    return (out-inside).fix()



# cell: segment_32
# cell: segment_32
index=param("segment_index",31)
tip_d=tip_end_side
a=at_length(arc[-1]*31/count+.08)
c=1.0
def section(u,inside=False):
    f=(u-a)/(c-a)
    w=tube_w+(tip_d-tube_w)*f
    h=tube_h+(tip_d-tube_h)*f
    if inside: w-=2*wall; h-=2*wall
    return frame(u)*RectangleRounded(w,h,.3 if inside else edge_r)
outer=loft([section(a+(c-a)*j/36) for j in range(37)])
end_inner=at_length(arc[-1]-1.5)
inside=loft([section(a+(end_inner-a)*j/36,True) for j in range(37)])
body=outer-inside
assert len(body.solids())==1
body.color=srgb("#f0e7d9",.72)
t=frame(a).z_dir
publish("tip_v1_original",body,"v1 原版完整尖端",material="petg",process="fdm",print_up=(t.X,t.Y,t.Z))

